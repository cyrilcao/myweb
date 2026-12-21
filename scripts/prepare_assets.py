# -*- coding: utf-8 -*-
"""将个人资料照片裁切、调色并压缩为网站使用的 Web 素材。

用法：python scripts/prepare_assets.py <原始素材目录>
也可通过环境变量 PERSONAL_ASSETS_DIR 指定原始素材目录。
"""
import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

_src = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PERSONAL_ASSETS_DIR", "")
if not _src:
    raise SystemExit("请通过参数或环境变量 PERSONAL_ASSETS_DIR 指定原始素材目录")
SRC = Path(_src)
OUT = Path(__file__).resolve().parent.parent / "assets"
FONTS = Path(r"C:\Windows\Fonts")
OUT.mkdir(parents=True, exist_ok=True)


def save_jpeg(img: Image.Image, name: str, quality: int = 84) -> None:
    path = OUT / name
    img.convert("RGB").save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    print(f"{name}: {img.size[0]}x{img.size[1]}  {path.stat().st_size / 1024:.0f} KB")


def warm_grade(img: Image.Image) -> Image.Image:
    """轻微暖调与低饱和，贴近纸张与胶片的编辑感。"""
    graded = ImageEnhance.Color(img).enhance(0.76)
    graded = ImageEnhance.Contrast(graded).enhance(1.05)
    graded = ImageEnhance.Brightness(graded).enhance(1.015)
    warm = Image.new("RGB", graded.size, (247, 232, 210))
    return Image.blend(graded.convert("RGB"), warm, 0.07)


# 1) 首页人物主视觉：从会议现场照裁出 4:5 竖幅，避开左下/右下角的水印
hero_src = Image.open(SRC / "微信图片_20260805165346_12_125.jpg").convert("RGB")
hero = hero_src.crop((160, 55, 969, 1066)).resize((900, 1125), Image.Resampling.LANCZOS)
save_jpeg(warm_grade(hero), "hero-portrait.jpg", quality=86)

def privacy_patch(img: Image.Image, box, text: str, font_name: str, font_size: int, color, fill, outline=None) -> Image.Image:
    """用圆角姓名牌覆盖照片里的真实姓名，统一显示公开身份「AI大眼萌」。"""
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=12, fill=fill, outline=outline, width=1)
    font = ImageFont.truetype(str(FONTS / font_name), font_size)
    draw.text(((x0 + x1) / 2, (y0 + y1) / 2 - 1), text, font=font, fill=color, anchor="mm")
    return img


# 2) 现场相册
specs = [
    ("佘山交流1.jpg", "site-sheshan-talk.jpg", (1400, 933), None, 84),
    ("佘山交流3.jpg", "site-sheshan-forest.jpg", (1300, 866), None, 84),
    ("佘山交流4.jpg", "site-sheshan-group.jpg", (1400, 933), None, 84),
    ("mantle1.jpg", "site-mantle-portrait.jpg", (1300, 867), None, 84),
    ("mantle3.jpg", "site-mantle-hall.jpg", (1400, 933), None, 84),
]
for src_name, out_name, size, crop, quality in specs:
    img = Image.open(SRC / src_name).convert("RGB")
    if crop:
        img = img.crop(crop)
    img = img.resize(size, Image.Resampling.LANCZOS)
    if out_name == "site-sheshan-talk.jpg":
        # 胸牌上的真实姓名替换为公开身份「AI大眼萌」
        img = privacy_patch(
            img, (690, 740, 814, 802), "AI大眼萌", "msyhbd.ttc", 25,
            color=(36, 126, 166), fill=(215, 240, 249), outline=(150, 204, 224),
        )
    save_jpeg(img, out_name, quality=quality)

# 3) 荣誉奖牌：裁成 4:5；用邻近金色底补片覆盖真实姓名，再写上公开身份
award = Image.open(SRC / "2025年职业技能大赛三等奖.jpg").convert("RGB")
award = award.crop((0, 135, 1080, 1485)).resize((900, 1125), Image.Resampling.LANCZOS)
award = privacy_patch(
    award, (338, 812, 562, 896), "AI大眼萌", "simhei.ttf", 34,
    color=(43, 32, 12), fill=(184, 148, 53), outline=(126, 97, 32),
)
save_jpeg(award, "site-award.jpg", quality=85)