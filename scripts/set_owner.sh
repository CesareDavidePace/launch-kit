#!/usr/bin/env sh
# Replace the OWNER placeholder with your GitHub username or organization.
# Usage:  sh scripts/set_owner.sh your-username
set -eu
[ $# -eq 1 ] || { echo "usage: sh scripts/set_owner.sh <github-username>"; exit 1; }
python3 - "$1" <<'PY'
import pathlib, sys
owner = sys.argv[1]
for p in pathlib.Path(".").rglob("*"):
    if not p.is_file() or {".git", "_site"} & set(p.parts) or p.name == "set_owner.sh":
        continue
    try:
        text = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    if "OWNER" in text:
        p.write_text(text.replace("OWNER", owner), encoding="utf-8")
        print("updated", p)
PY
