#!/usr/bin/env python3
"""
Generate per-feature Magisk modules from a feature list.

The stock floating_feature.xml (system/etc/floating_feature.xml) is the master
file. Each module flips ONE <SEC_FLOATING_FEATURE_...> entry to the desired
value and ships a minimal XML. Coupled features declare `depends` so Magisk
interlocks them.

Feature list format (TSV, one per line):
    FEATURE  <feature-name>  <new-value>  [depends]  [apk-dest]  [perms-file]

Columns (tab-separated):
    <feature-name>  an existing <SEC_FLOATING_FEATURE_...> entry (or a name to add)
    <new-value>     desired value, e.g. <![CDATA[TRUE]]>
    [depends]       optional parent module id -> interlock (abort if parent missing)
    [apk-dest]      optional system path the base APK must be placed at,
                    e.g. system/priv-app/AppLock/AppLock.apk
                    Writes an .apk.expected marker at that path (no binary shipped).
    [perms-file]    optional path to a privapp-permissions .xml under imports/perms/
                    to copy into the module at system/etc/permissions/

The generator:
  1. Reads the stock XML to confirm each FEATURE entry exists.
  2. Emits modules/<id>/ per feature with the entry overridden to new-value.
  3. If `depends` is set, writes DEPENDS into module.prop so the installer
     aborts unless the parent module is installed (interlock).
  4. Optionally writes the expected base-APK marker and copies a permissions XML.

Usage:
    ./generate_modules.py features.tsv                 # uses modules/floating-feature-base/system/etc/floating_feature.xml as stock
    ./generate_modules.py features.tsv stock.xml
    ./generate_modules.py features.tsv stock.xml outdir
"""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

def slugify(name: str) -> str:
    return name.replace("SEC_FLOATING_FEATURE_", "").lower().replace("_", "-")

def load_stock(path: str) -> str:
    if not os.path.isfile(path):
        sys.exit(f"[error] stock floating_feature.xml not found: {path}")
    return open(path, encoding="utf-8").read()

def verify_feature(stock: str, name: str) -> None:
    if name not in stock:
        sys.exit(f"[error] feature '{name}' not present in stock floating_feature.xml. Add it to the stock file first.")

def module_prop(mid: str, name: str, version_code: int, depends: str) -> str:
    dep_line = f"depends={depends}\n" if depends else ""
    return (f"id={mid}\n"
            f"name={name}\n"
            f"version=v1.0\n"
            f"versionCode={version_code}\n"
            f"author=my-a15-modes\n"
            f"description={name} (One UI 7 feature flag override for Galaxy A15)\n"
            f"minMagisk=24000\n"
            f"{dep_line}")

def make_module(mid: str, name: str, new_value: str, depends: str,
                apk_dest: str, perms_file: str, root: str, outdir: str) -> str:
    base = os.path.join(outdir, mid)
    os.makedirs(os.path.join(base, "system", "etc"), exist_ok=True)
    # The module ships only the entry being overridden, wrapped in the set tag.
    xml = (f'<?xml version="1.0" encoding="utf-8"?>\n'
           f'<!-- {name} override. Generated from stock. -->\n'
           f'<SEC_FLOATING_FEATURE_SET>\n'
           f'    <{name}>{new_value}</{name}>\n'
           f'</SEC_FLOATING_FEATURE_SET>\n')
    open(os.path.join(base, "system", "etc", "floating_feature.xml"),
         "w", encoding="utf-8").write(xml)

    # Base APK marker: document the expected system path (no binary shipped).
    if apk_dest:
        apk_path = os.path.normpath(apk_dest)
        dest = os.path.join(base, apk_path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest + ".expected", "w", encoding="utf-8").write(
            f"Place the base APK at system/{apk_path} (Magisk overlays it).\n")

    # privapp-permissions XML (copied verbatim into system/etc/permissions/).
    if perms_file:
        src = os.path.join(root, "imports", "perms", perms_file)
        if not os.path.isfile(src):
            sys.exit(f"[error] permissions file not found: {src}")
        perms_dest = os.path.join(base, "system", "etc", "permissions", perms_file)
        os.makedirs(os.path.dirname(perms_dest), exist_ok=True)
        open(perms_dest, "w", encoding="utf-8").write(
            open(src, encoding="utf-8").read())

    open(os.path.join(base, "module.prop"), "w",
         encoding="utf-8").write(module_prop(mid, name, 1, depends))
    if depends:
        customize = ("#!/system/bin/sh\n"
                     "# Interlock (dependency) check.\n"
                     f"[ -d /data/adb/modules/{depends} ] 2>/dev/null || \\\n"
                     f"    abort \"This module requires the '{depends}' module to be installed first.\"\n")
        open(os.path.join(base, "customize.sh"), "w",
             encoding="utf-8").write(customize)
    return os.path.join(base, "module.prop")

def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    feat_file = sys.argv[1]
    stock_file = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        ROOT, "modules", "floating-feature-base", "system", "etc", "floating_feature.xml")
    outdir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ROOT, "modules")

    stock = load_stock(stock_file)

    for line in open(feat_file, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0].upper() != "FEATURE" or len(parts) < 3:
            sys.exit(f"[error] bad line: {line!r}")
        name = parts[1]
        new_value = parts[2]
        depends = parts[3] if len(parts) > 3 else ""
        apk_dest = parts[4] if len(parts) > 4 else ""
        perms_file = parts[5] if len(parts) > 5 else ""
        verify_feature(stock, name)
        mid = slugify(name)
        out = make_module(mid, name, new_value, depends, apk_dest, perms_file,
                          ROOT, outdir)
        extra = []
        if depends:
            extra.append(f"interlocked with {depends}")
        if apk_dest:
            extra.append(f"apk@{apk_dest}")
        if perms_file:
            extra.append(f"perms:{perms_file}")
        suffix = f" ({', '.join(extra)})" if extra else ""
        print(f"[ok] {name} -> {mid}{suffix}")

if __name__ == "__main__":
    main()
