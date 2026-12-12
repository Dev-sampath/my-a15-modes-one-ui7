# Data to collect from the A:0\SAMSUNG\ALEX archive

Hand this prompt to your agent(s). They are to READ the archived Samsung Galaxy A15
folder `A:\0\SAMSUNG\ALEX` and produce ONE consolidated text/markdown report plus the
raw config files. DO NOT upload raw APKs — only text listings and the small config files.

## Deliverables

Produce a single folder `ALEX-EXPORT/` containing:

### 1. `00_README_AGENT.md` — what you found (top-level summary)
- Short description of the folder structure of `A:\0\SAMSUNG\ALEX`.
- Any notes/README the user left, quoting them verbatim.

### 2. `manifest.txt` — full inventory (TEXT, not binaries)
Run inside the archive and paste output:
```cmd
dir /s /b
```
Keep every line. Do not truncate. This gives me the tree of all files incl. APKs.

### 3. `apk-inventory.csv` — APK details (comma-separated, one per row)
For EACH `.apk` in the archive, extract:
```
folder_path | apk_filename | apk_size_bytes | package_name | version_name | version_code
```
Get `package_name`/`version` by reading `AndroidManifest.xml` (e.g. `aapt dump badging <file.apk`).
Keep the path so I can see which folder (e.g. `priv-app/app/...`) each APK belongs to.

### 4. `working-notes.md` — what the user knows worked
List every feature/service the user's notes say they "got working", and every one they
"could not get working" or "worked but conflicted with another". Copy any hand-written
notes about which APKs+flags were paired together.

### 5. Raw config files (copy verbatim, full content, no edits)
- `floating_feature.xml`  (the real, FULL stock/edited copy)
- any `*.prop`, `*.rc`, `*.xml` under `system/`, `system/etc/`, `vendor/`, `framework/`
- any `feature` / `featureset` files you find
- any existing Magisk module folders or zip the user already made

### 6. `device-info.txt` — device/firmware identity
From build props if present, else from notes:
- Model (SM-A155F, SM-A155N, ...)
- Android level (15?) and One UI version (7?)
- Build number / firmware version (GVA...XX...) if present

## Rules
- NEVER upload raw APK binaries. File listing + metadata only.
- If a file is too large to share as text, record its path, size, and first 50 lines.
- Preserve the archive's original folder names exactly.
- If something (e.g. `floating_feature.xml`) appears in more than one place, include ALL copies with their paths.

## Output to deliver
Zip `ALEX-EXPORT/` (it is all text + small configs, so it will be a few KB/MB)
and place it where your teammate can attach it for import into the project workspace,
or push it to the existing GitHub repo `Dev-sampath/my-a15-modes-one-ui7`.
