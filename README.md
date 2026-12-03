# Purah Market

Official themes & plugins marketplace registry for **[Project Purah](https://github.com/rheatin/Purah)** (macOS magnetic edge rails).

Purah reads [`catalog.json`](./catalog.json) directly from this repository (with automatic mirror fallback for users in mainland China) and verifies SHA-256 digests before importing downloaded themes.

---

## Official Example Theme

| ID | Name | Style | File |
| :--- | :--- | :--- | :--- |
| `obsidian-mono` | **Obsidian Mono** *(Example)* | Anodized CNC metal monochrome with milled tactile wells | [`themes/obsidian-mono.purahtheme`](./themes/obsidian-mono.purahtheme) |

*(Built into Purah by default: **Liquid Native**, **Sheikah Slate**, **Daylight Paper**, and **Tactile Studio**.)*

---

## Submitting a Theme or Plugin

1. Fork this repository.
2. Add your validated Track 1 `.purahtheme` JSON file under `themes/<your-theme-id>.purahtheme` (max 2 MB), or host your plugin release asset over HTTPS.
3. Compute its SHA-256 digest (`shasum -a 256 themes/<your-theme-id>.purahtheme`) and add an entry to [`catalog.json`](./catalog.json).
4. Run the validator locally before opening a PR:
   ```bash
   python3 scripts/validate_catalog.py
   ```

See Purah's [Theme Development Guide](https://github.com/rheatin/Purah/blob/main/docs/THEME_DEVELOPMENT_GUIDE_EN.md) and [Plugin Development Guide](https://github.com/rheatin/Purah/blob/main/docs/PLUGIN_DEVELOPMENT_GUIDE_EN.md) for SDK and schema details.
