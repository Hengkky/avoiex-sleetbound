#!/usr/bin/env python3
"""Merge the visual Avoiex settings into DMS without replacing widget layout."""

from __future__ import annotations

import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OVERLAY = ROOT / "configs/dms/settings-overlay.json"
SETTINGS = Path(os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/.config/dms/settings.json"))


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    if not SETTINGS.is_file():
        print(f"DMS settings not found: {SETTINGS}", file=sys.stderr)
        return 1

    current = load_json(SETTINGS)
    overlay_text = OVERLAY.read_text(encoding="utf-8").replace("__HOME__", str(Path.home()))
    overlay = json.loads(overlay_text)

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = SETTINGS.with_name(f"{SETTINGS.name}.before-avoiex-{stamp}")
    backup.write_bytes(SETTINGS.read_bytes())
    current.update(overlay)

    SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=SETTINGS.parent, delete=False
    ) as handle:
        json.dump(current, handle, indent=2)
        handle.write("\n")
        temporary = Path(handle.name)

    temporary.replace(SETTINGS)
    print(f"Merged Avoiex settings into {SETTINGS}")
    print(f"Backup: {backup}")
    print("Restart DMS manually when ready: dms restart")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
