# -*- coding: utf-8 -*-
"""从公众号后台导出的文章 JSON 生成「全部文章清单」，写入 index.html 的标记区间。

用法：python scripts/update_writing_archive.py [文章JSON路径]
数据源默认读取 data/12_全量发表文章.json，也可用参数或环境变量 WRITING_ARCHIVE_JSON 指定。
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SRC = ROOT / "data" / "12_全量发表文章.json"
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ.get("WRITING_ARCHIVE_JSON") or DEFAULT_SRC)
INDEX = ROOT / "index.html"
START = "<!-- WRITING_ARCHIVE_START -->"
END = "<!-- WRITING_ARCHIVE_END -->"


def clean_title(raw: str) -> str:
    title = raw.replace("\xa0", " ")
    title = re.sub(r"\s+", " ", title).strip()
    title = re.sub(r"：\s+", "：", title)
    return title


def parse_date(raw: str) -> tuple[int, str]:
    raw = raw.strip()
    m = re.match(r"^(\d{4})年(\d{1,2})月(\d{1,2})日$", raw)
    if m:
        year, month, day = (int(x) for x in m.groups())
        return year, f"{year}.{month:02d}.{day:02d}"
    m = re.match(r"^(\d{1,2})月(\d{1,2})日$", raw)
    if m:
        month, day = (int(x) for x in m.groups())
        return 2026, f"2026.{month:02d}.{day:02d}"
    # 公众号后台最近文章显示为「昨天 22:52」「星期日 13:32」
    return 2026, "2026.12"


def main() -> None:
    records = json.loads(SRC.read_text(encoding="utf-8-sig"))
    cleaned = []
    for r in records:
        title = clean_title(r.get("title", ""))
        link = (r.get("link") or "").strip()
        if not title or not link or title == "无法查看":
            continue
        year, date = parse_date(r.get("publish_date_raw", ""))
        cleaned.append({"title": title, "link": link, "year": year, "date": date})

    # 合并后台导出时被截断的重复摘要：只保留更完整的那一条
    titles = {c["title"] for c in cleaned}
    kept = []
    for c in cleaned:
        t = c["title"]
        if any(other != t and other.startswith(t) for other in titles):
            continue
        kept.append(c)

    by_year: "OrderedDict[int, list[dict]]" = OrderedDict()
    for c in kept:
        by_year.setdefault(c["year"], []).append(c)

    blocks = []
    for year in sorted(by_year, reverse=True):
        items = by_year[year]
        lis = []
        for item in items:
            lis.append(
                '<li><a href="{href}" target="_blank" rel="noopener noreferrer">{title}</a></li>'.format(
                    href=html.escape(item["link"], quote=True),
                    title=html.escape(item["title"]),
                )
            )
        blocks.append(
            '<div class="wa-year">\n'
            f'  <h4>{year} <span>{len(items)} 篇</span></h4>\n'
            '  <ol>\n    ' + "\n    ".join(lis) + "\n  </ol>\n"
            '</div>'
        )

    body = (
        '<p class="wa-note">按年份排列，点击标题可跳转到公众号原文；后台导出中重复的截断摘要已合并，1 条失效记录已隐去。'
        f'当前可访问清单共 {len(kept)} 篇。</p>\n'
        + "\n".join(blocks)
    )

    text = INDEX.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("index.html 中缺少 WRITING_ARCHIVE 标记，请先添加占位标记")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    text = head + START + "\n" + body + "\n" + END + tail
    # 同步目录摘要里的篇数
    text = re.sub(
        r'(<span class="wa-count" id="waCount">)[^<]*(</span>)',
        rf"\g<1>{len(kept)} 篇 · {min(by_year)}—{max(by_year)}\g<2>",
        text,
    )
    INDEX.write_text(text, encoding="utf-8")
    print(f"文章清单已更新：{len(kept)} 篇（原始记录 {len(records)} 条）")
    for year in sorted(by_year, reverse=True):
        print(f"  {year}: {len(by_year[year])} 篇")


if __name__ == "__main__":
    main()