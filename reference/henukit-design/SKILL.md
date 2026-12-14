---
name: henukit-design
description: 为 HENU Kit、HENU-Kit、henukit.cn、河大工具箱及其学生端模块制作或审校视觉物料与 UI。用户提到「按资料库风格」「Jerry 的 Kit 设计」「HENU Kit 瑞士风」「保持河大工具箱视觉一致」时使用。适用于海报、展板、公众号封面、小红书、社群长图、幻灯片、活动页、产品界面、组件、交互与动效。也可在明确要求借用此风格时迁移到其他品牌。
---

# HENU Kit 视觉与交互设计

先想学生看完能做什么。让标题说出任务，细小的等宽字负责定位，一幅工程线稿解释任务中的对象或动作。给大标题和图之间留出安静区域。优先交付可直接使用的成品。

## 开始前

1. 从请求和已有素材提取载体、成品尺寸、受众、一个主动作、真实入口、署名。未指定尺寸时，社交海报用 1080 × 1440，演示用 1920 × 1080。缺数据就删去该数字或改写成可核实的能力。禁止把样例统计、日期或链接当现况。
2. 读 [视觉与图形](references/identity.md)。制作平面与演示时读 [跨媒介编排](references/campaign.md)，做界面或动态物料时读 [组件与行为](references/interface.md)。核对现网、更新或区分同名项目时查 [基准与差异](references/baseline.md)。
3. 选母版。资料库及单模块用「左文右图」或竖版「上文下图」。总品牌用大写 HENUKIT 与中文次标题、铺满的淡网格。信息密集时用左对齐索引与通栏细线。整组物料固定左缘、栏目编号、字体、线条比例、页脚和一个动作。仅替换文案、图形和信息密度。
4. 先灰度排出主次，再加橙。纸白 #F2F0EA，墨 #161513，线为墨色 14%。亮橙 #FF4D00 用于色块、短线与字标，纸上橙字 #BB3800，焦点 #D84300。标题 Space Grotesk 700 配中文黑体，说明用中文系统字体，英文编号 IBM Plex Mono。只拉开拉丁字母和编号的字距。
5. HENU Kit 对外物料保留「学生自主运营 · 非河南大学官方项目」。借风格做别的品牌时换回目标品牌的真实名称、标志、链接和署名，移除 henukit、®、栏目编号、项目声明和站点入口等专属内容。不要把这套规范套给所有河南大学项目。

## 可直接调用的资源

- [kit.css](assets/kit.css) 是独立网页的颜色、字体、组件和动效样式。复制时带上同级 fonts 目录，给 body 加 hk 类。需要组件结构与可操作示例时看 [guide.html](assets/guide.html)，用 `python3 scripts/build_guide.py -o /tmp/guide.html` 生成独立手册，模板本身含待填充字段。已有 Portal 内优先用项目组件与共享 token，避免引入第二份全局 CSS。
- [icons.svg](assets/icons.svg) 提供 9 个可内联符号。六种 240 × 160 线稿见 [library](assets/library.svg)、[practice](assets/practice.svg)、[food](assets/food.svg)、[campus](assets/campus.svg)、[career](assets/career.svg)、[brand](assets/brand.svg)。在新主题中按对象重新构图。
- [compose.py](scripts/compose.py) 用 Python 3 标准库输出可编辑 SVG 或含西文字体的单文件 HTML。以下路径相对本技能目录，成品请写到任务工作区。竖线指定断行，标题每行最多约 9 个汉字，说明每行 23 个，各至多两行。长文另排版，不强塞进模板。

```bash
python3 scripts/compose.py --module library --format poster --title '期末复习|先找真题' --copy '打开资料库，选好科目，再筛选「往年真题」。' -o /tmp/example.svg
python3 scripts/compose.py --module practice --format slide --title '复习到哪了？' --copy '在题库里选一门课，开始练习。' -o /tmp/example.html
```

用 --module 选择六种同名图形及对应网址。用 --format 选择 poster、story、square、slide、banner、a3。用 --url 覆盖公开短网址。生成器默认输出 HENU Kit 联署，跨品牌任务需另改字标、文案和页脚。源稿可按需更改，交付前渲染复查。不要把模板当作唯一构图。

## 交付前逐项检查

- 把画面缩到手机预览，三秒能读出主题、下一步和入口。遮去字标，仍能从编号、留白、主图和用色辨认出系列。对齐所有左缘，逐行检查中文标点、孤字、时间地点和域名。扫二维码验证终点。
- 确认只有一处主操作，浅底小字有足够对比，图号和模块号各自正确。数字有来源，图例不会被误当真实数据。排除大圆角、无关标签、彩色渐变、重阴影、无意义的十字与装饰数据。
- 网页至少核对 390 和 1440 宽、键盘、触控、减少动态及空错状态。印刷核对尺寸、字体、边缘和出血。交付用户要求的格式，说明实际采用的尺寸、替代字体和未验证项。
