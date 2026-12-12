#!/usr/bin/env bash
# Build Magisk module zip(s) from modules/<id>/ source directories.
#
# Creates a zip per module in dist/. Each zip is a valid Magisk module:
#   - module.prop at the zip root
#   - customize.sh / post-fs-data.sh / system/ preserved as-is
#
# Usage:
#   ./build_modules.sh                # build every module
#   ./build_modules.sh modules/xyz    # build only one module
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$ROOT/modules"
DIST_DIR="$ROOT/dist"

# Zip via python3 so the script works even when the system `zip` is absent.
make_zip() {
    python3 - "$1" "$2" <<'PY'
import sys, zipfile, os
src, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for f in files:
            if f.startswith('.'):
                continue
            full = os.path.join(root, f)
            arc = os.path.relpath(full, src)
            z.write(full, arc)
            z.filelist[-1].external_attr = (0o755 << 16) if os.access(full, os.X_OK) else (0o644 << 16)
PY
}

build_module() {
    local dir="$1"
    local id
    id="$(basename "$dir")"
    # Sanitise: module ids must be filesystem/zip-safe.
    id="$(printf '%s' "$id" | tr -cd 'A-Za-z0-9._-')"
    local dist_zip="$DIST_DIR/$id.zip"

    if [[ ! -f "$dir/module.prop" ]]; then
        echo "[skip] $id (missing module.prop)"
        return
    fi

    mkdir -p "$DIST_DIR"
    make_zip "$dir" "$dist_zip"
    echo "[built] $dist_zip"
}

if [[ $# -ge 1 ]]; then
    for arg in "$@"; do
        build_module "$arg"
    done
else
    for dir in "$SRC_DIR"/*/; do
        [[ -d "$dir" ]] || continue
        build_module "$dir"
    done
fi

echo "Done. Modules are in $DIST_DIR/"
