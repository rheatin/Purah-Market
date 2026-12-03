# Purah Market

**[Project Purah](https://github.com/rheatin/Purah)** 官方主题与插件分发市场仓库。

Purah 客户端会直接拉取本仓库根目录的 [`catalog.json`](./catalog.json)（中国大陆网络自动走 `ReleaseMirror` 镜像容灾），并在导入主题前校验下载内容的 SHA-256 摘要。

---

## 官方主题列表

| ID | 名称 | 风格简介 | 文件 |
| :--- | :--- | :--- | :--- |
| `obsidian-mono` | **Obsidian Mono** | 阳极氧化 CNC 金属单色风格与铣削凹槽质感 | [`themes/obsidian-mono.purahtheme`](./themes/obsidian-mono.purahtheme) |
| `daylight-paper` | **Daylight Paper** | 暖色棉纸肌理、凸版按键与衬线排版 | [`themes/daylight-paper.purahtheme`](./themes/daylight-paper.purahtheme) |
| `tactile-studio` | **Tactile Studio** | 哑光工业弹性体、柔和拟物浮雕与博朗点缀色 | [`themes/tactile-studio.purahtheme`](./themes/tactile-studio.purahtheme) |

*（Purah 主程序默认内置：**Liquid Native** 与 **Sheikah Slate**。）*

---

## 投稿主题或插件

1. Fork 本仓库。
2. 将你的 Track 1 `.purahtheme` JSON 文件放到 `themes/<theme-id>.purahtheme`（不超过 2 MB），或将插件发布产物托管在 HTTPS 链接上。
3. 计算 SHA-256（`shasum -a 256 themes/<theme-id>.purahtheme`）并在 [`catalog.json`](./catalog.json) 中新增条目。
4. 提交 PR 前在本地运行校验脚本：
   ```bash
   python3 scripts/validate_catalog.py
   ```

完整开发文档请参阅 Purah 主仓的 [主题开发指南](https://github.com/rheatin/Purah/blob/main/docs/THEME_DEVELOPMENT_GUIDE.md) 与 [插件开发指南](https://github.com/rheatin/Purah/blob/main/docs/PLUGIN_DEVELOPMENT_GUIDE.md)。
