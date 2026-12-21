# AI大眼萌 · 个人主页（Cyril）

单文件个人展示网站，参考 huasheng.ai 的编辑杂志风格，以暖纸底、衬线大标题、墨绿与橙红撞色组织内容。对外的统一身份是 **AI大眼萌（Cyril）**，定位：**项目管理 × AI 实践 × 信息安全**。

## 文件说明

- `index.html`：最终站点，UTF-8，CSS 与原生 JS 全部内联，无构建步骤；发布版图片引用平台挂载点 URL。
- `assets/`：本地压缩后的图片源文件；`site-award.jpg` 与 `site-sheshan-talk.jpg` 已用「AI大眼萌」姓名牌覆盖真实姓名；`site-opening-2026.jpg` 为 2026.11 开幕式现场合影，`wechat-qr.jpg` 为微信公众号「AI大眼萌」二维码。
- `data/12_全量发表文章.json`：公众号后台导出的全量发表记录（93 条），供文章清单脚本使用。
- `scripts/prepare_assets.py`：用 Pillow 从本地年度总结素材目录裁切、调暖色、压缩生成 `assets/`，并处理奖牌与胸牌的姓名隐私；运行前通过参数或环境变量 `PERSONAL_ASSETS_DIR` 指定原始素材目录。
- `scripts/update_writing_archive.py`：读取 `data/12_全量发表文章.json`，在 `index.html` 的 `WRITING_ARCHIVE_START / END` 标记区间生成「全部文章清单」，同步篇数（当前 89 篇）；也可通过参数或环境变量 `WRITING_ARCHIVE_JSON` 指定其他导出文件。

## 页面结构

固定顶栏与滚动进度 → 首屏人物主视觉 → 资质跑马灯 → 01 关于我 → 02 证书与能力 → 03 能力罗盘（Tab）→ 04 持续在场（2026 / 2025 时间轴）→ 05 现场（可筛选相册 + 灯箱）→ 06 公众号写作（数据、代表作、精选文章、全部文章清单）→ 07 联系（公开联系方式、轻量名片、复制简介）→ 页脚。

## 公开身份与联系方式

- 统一署名：AI大眼萌；英文名：Cyril。
- 公开邮箱：506199758@qq.com
- GitHub：https://github.com/caoxiaoye
- CSDN：https://blog.csdn.net/caoxiaoye
- 微信公众号：AI大眼萌

## 内容口径

- 资质：信息系统项目管理师、人工智能训练师（高级技师 / 一级）、PMP、信息安全工程师、ISC2 CC、英语 CET-6、法语 CFT4（保留用户原始写法）、腾讯云架构师技术同盟 · 上海理事。
- 2025 年经历取自个人《2025年度总结》；2026 年证书与活动取自个人 2026 年度总结的证书、照片与文件名信息。
- 写作数据取自 `data/12_全量发表文章.json`（2026.12 导出）：93 条记录、78 篇原创、累计阅读 90,483、分享 10,644。文章清单合并了 3 条后台截断的重复摘要、隐去 1 条「无法查看」的无效记录，按年份收录 89 篇可访问文章（2026 年 27 篇、2025 年 30 篇、2024 年 32 篇）。
- 隐私：不公开真实姓名、工作单位、党内身份；含身份证号与人像的《人工智能一级证书》不展示原件；奖牌与胸牌照片中的真实姓名已替换为公开身份；未提供微信号，仅展示公众号名称。

## 视觉与交互

- 色板：暖纸底 `#fbf7ed`、墨色 `#1f231e`、橙红 `#cb471d`、墨绿 `#223e33`。
- 字体：Noto Serif SC / Noto Sans SC / Playfair Display / JetBrains Mono，经 `miaoda.feishu.cn` 自托管镜像加载，均带系统字体回退。
- 交互：滚动显现、能力 Tab（支持方向键）、相册筛选、灯箱（前后切换、Esc、触屏滑动）、移动端菜单、复制个人简介、回到顶部、文章清单折叠展开；文章与社交链接在新标签页打开；`prefers-reduced-motion` 下关闭动效；附打印样式。

## 本地检查与发布

- 使用 html 技能的 `shot.py`（Chrome CDP）跑桌面 1440×900 与移动 390×844：脚本语法、标签完整性、控制台错误、图片加载、横向溢出、滚动显现节点、Tab / 筛选 / 灯箱 / 移动菜单等均通过。
- 重新发布：按 html 技能流程，在项目目录执行 `lark-cli apps +deploy --file-path ./index.html --app-id app_17mc3kmjzcs`，再轮询 `+release-get` 至 `finished`。

## 后续修改提示

- 图片：替换 `assets/` 下同名 JPG 后，重新上传取得挂载点 URL，再更新 `index.html` 中对应 `<img src>`；灯箱的标题与说明存在于 HTML 的 `data-*` 属性中。
- 文章清单：更新 `12_全量发表文章.json` 后运行 `python scripts/update_writing_archive.py`；精选卡片与顶部统计数字为手写内容，需一并核对。
- 公众号头像/二维码：如需在写作区展示，可加入素材并在 `scripts/prepare_assets.py` 中登记后上传。