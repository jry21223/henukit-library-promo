# 版本与取舍

对照日期 2026-12-14。以学生端为范围。以下均为可复核入口，分支可能继续变化。

| 证据 | 取用范围 |
|---|---|
| [资料库](https://henukit.cn/library) | 直接观察首屏、加载后数据、筛选前后、卡片悬停、切站弹窗和 Esc 返回。以该页为单模块默认 |
| [首页](https://henukit.cn/) 和 [刷题](https://henukit.cn/practice) | 总品牌首屏、字标与橙色入口、滚动档案卡、分栏图板、未登录状态 |
| [HENU-Kit](https://github.com/jry21223/HENU-Kit) | 公开入口、Keep In Touch、产品关系与学生身份 |
| [HENU-Kit-DEV](https://github.com/jry21223/HENU-Kit-DEV) | 下列实现路径均相对此项目。优先用当前 Portal 学生端 |
| [Design System v2.1](https://github.com/jry21223/HENU-Kit-DEV/blob/main/docs/product/DESIGN_SYSTEM.md) | 通则、身份、语义色、可读性、交互基线、适用范围 |
| [设计变量](https://github.com/jry21223/HENU-Kit-DEV/tree/main/packages/design-tokens) | tokens.json 与 tokens.css 管理主题角色、间距与基础时长 |
| [Portal](https://github.com/jry21223/HENU-Kit-DEV/tree/main/apps/portal/src) | app/globals.css、theme.css、fonts.ts、library/page-client.tsx，components 内的 hero、site-hero、navbar、sub-site-nav、section-*、library、ui、data-state、footer，lib/library/material-format.ts 与 lib/motion-capability.ts |
| [期末复习](https://github.com/jry21223/HENU-Final-Review)、[校园助手](https://github.com/jry21223/HENU_Assistant)、[校园网](https://github.com/jry21223/HENU-Autologin) | 只取项目任务与用语。公开资料同步至资料库。独立应用、工具文档、标志图片与运营后台不定义 Portal 样式 |

## 发生冲突时

先用用户明确指定的载体与内容。相同视觉角色以线上成品和对应组件为准，语义色、可读性和品牌身份按共享规范。通用规范未涉及的画幅、图形和尺寸才采用跨媒介推导。

| 容易误用的通用参数 | 资料库取值 |
|---|---|
| tokens.css 内容宽度 72rem | Portal 的 site 为 1440px，内边距 20 / 32 |
| 控件、卡片、展示区通用半径 4px | 资料卡、筛选、按钮、图板是直角。4px 仅供一般衍生组件 |
| H1 档 40–48，手机 32–36 | 资料库标题为 72 / 36，实测桌面 72px、行高 72px、字距 −1.8px。资料卡标题 16 |
| 通用 raised 为白色 | 资料卡正文和模块弹窗延续纸白 |
| 通用时长 120 / 200 / 800ms | UI 按钮 150ms，首屏按组件时序。资料册翻开 600–900ms 仅属专门展示场景 |
| 早期整屏吸附规则 | 当前 globals.css 保留原生滚动。普通列表和手机都不劫持滚轮或触摸 |
| 导航序号 01 / 02 | 资料库栏目 01 对图版 FIG.02，刷题栏目 02 对知识结构 FIG.01，题库内部章节又从 01 开始 |
| 旧图标或仓库封面 | 正式独立 Logo 在 v2.1 仍未冻结。使用现网文字组合，不自行宣称新标志为正式版 |

桌面观察锚点：1348 CSS px 宽，页头含底线 57px，主栏左缘 32，右板起点 674，文案最大宽度 448。视觉骨架与源码一致。响应式、动效参数从组件读取。印刷母版、SVG 生成器、组件演示及英文图注扩展为衍生设计。不要称为校方 VI 或正式发布的模板。

## 更新方式

当用户指定新版时，重新对照线上样式、共享 tokens、对应 TSX 的状态和断点。检查入口是否更名、栏目编号及图号是否变化。只修改对应角色的规则。同步更改 CSS、生成器和示例后，对同一内容重新生成横竖两版，检查退化。
