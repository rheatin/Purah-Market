#!/usr/bin/env python3
"""Validate catalog.json, local .purahtheme files, SHA-256 digests, and size caps."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_THEME_BYTES = 2 * 1024 * 1024
RAW_PREFIX = "https://raw.githubusercontent.com/rheatin/Purah-Market/main/"
REQUIRED_THEME_FIELDS = {"id", "name", "author", "version", "dark", "light", "geometry", "typography"}


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    catalog_path = ROOT / "catalog.json"
    if not catalog_path.is_file():
        fail("catalog.json is missing")

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if catalog.get("schemaVersion") != 1:
        fail(f"Expected schemaVersion == 1, got {catalog.get('schemaVersion')}")

    seen_theme_ids = set()
    themes = catalog.get("themes", [])
    if not isinstance(themes, list):
        fail("catalog.themes must be a list")

    for entry in themes:
        tid = entry.get("id", "").strip()
        if not tid:
            fail(f"Theme entry missing id: {entry}")
        if tid in seen_theme_ids:
            fail(f"Duplicate theme id: {tid}")
        seen_theme_ids.add(tid)

        url = entry.get("downloadUrl", "")
        if not url.startswith("https://"):
            fail(f"Theme {tid} downloadUrl must use https://: {url}")

        if url.startswith(RAW_PREFIX):
            rel = url[len(RAW_PREFIX):]
            local_file = ROOT / rel
            if not local_file.is_file():
                fail(f"Theme {tid} references missing file {rel}")
            raw_bytes = local_file.read_bytes()
            if len(raw_bytes) > MAX_THEME_BYTES:
                fail(f"Theme {tid} exceeds 2 MB limit ({len(raw_bytes)} bytes)")
            digest = hashlib.sha256(raw_bytes).hexdigest()
            expected = (entry.get("sha256") or "").lower().strip()
            if expected != digest:
                fail(f"Theme {tid} sha256 mismatch: catalog={expected} actual={digest}")
            pack = json.loads(raw_bytes.decode("utf-8"))
            missing = REQUIRED_THEME_FIELDS - set(pack.keys())
            if missing:
                fail(f"Theme {tid} missing required fields: {sorted(missing)}")
            if pack.get("id") != tid:
                fail(f"Theme {tid} file id mismatch: {pack.get('id')}")

    seen_plugin_ids = set()
    plugins = catalog.get("plugins", [])
    if not isinstance(plugins, list):
        fail("catalog.plugins must be a list")
    for entry in plugins:
        pid = entry.get("id", "").strip()
        if not pid:
            fail(f"Plugin entry missing id: {entry}")
        if pid in seen_plugin_ids:
            fail(f"Duplicate plugin id: {pid}")
        seen_plugin_ids.add(pid)

    print(f"OK: validated {len(themes)} themes and {len(plugins)} plugins in catalog.json")


if __name__ == "__main__":
    main()
