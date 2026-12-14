# HENU Kit 资料库宣传片

面向视频号的三条 1080 × 1920 竖屏 MP4。有原创配乐，静音也能看懂。

| 成片 | 时长 | 剪法 |
| --- | ---: | --- |
| [Reveal](masters/HENU-Kit-Reveal.mp4) | 16 秒 | 推荐。书脊翻出真题和讲义封面，再回到资料库 |
| [Spines](masters/HENU-Kit-Spines-11s.mp4) | 11 秒 | 开场直接给真题，橙线转场，节奏最快 |
| [Editorial](masters/HENU-Kit-Editorial-14s.mp4) | 14 秒 | 答题纸翻成讲义，保留原海报的版式 |

**[下载完整制作包](https://github.com/usernameisnotavaliablee/henukit-library-promo/archive/refs/heads/main.zip)**。包含逐帧动画源、声音合成源、三条 WAV、原海报参考、书脊 SVG、设计规范、随附字体与 OFL 许可、母版与校验值。

## 复现

克隆后进入仓库根目录，装有 Docker 的 Linux/macOS 可运行：

```bash
docker build -t henukit-promo .
docker run --rm -v "$PWD:/work" henukit-promo all
```

也可在 Debian 13 环境安装 FFmpeg、Noto Sans CJK、fontconfig、Cairo、FreeType，再装 `requirements.txt` 并执行 `bash render.sh all`；单独选 `hero`、`short` 或 `editorial` 也可以。新成片输出到 `rendered/`，不会覆盖 `masters/`。用 `python check.py rendered/*.mp4` 全片解码和导出抽帧图。用 `sha256sum -c SHA256SUMS` 核对原母版和音轨；重渲染的二进制校验值可能受编解码器和字体库版本影响。

品牌参考：[henukit-design · 72ab8b6](https://github.com/usernameisnotavaliablee/henukit-design/tree/72ab8b6e93c42b31507cf3c39cde41dc686e861e)。资料库入口：[henukit.cn/library](https://henukit.cn/library)。

学生自主运营 · 非河南大学官方项目。

三条成片均已从源码重新渲染并全片解码；在本次 FFmpeg 7.1.6 / Debian 环境下，重渲染出的三条 MP4 均与母版 SHA-256 一致。非 Docker 验证使用 `PYTHON` 默认的 Python 3.12（Pillow 13.0.0、NumPy 2.3.5、SciPy 1.17.0、CFFI 2.1.1），以及 `CAIRO_PYTHON=/usr/bin/python3`（Python 3.13.5、PyCairo 1.27.0）。容器配方提供另一种安装方式。
