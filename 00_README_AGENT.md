# ALEX-EXPORT — Samsung Galaxy A15 (SM-A155F) One UI 7 inventory

Source folder: `A:\0\SAMSUNG\ALEX`
Exported: 2026-12-12
Agent: OpenCode (this session)

## Contents
- `00_README_AGENT.md` — this file (folder structure summary + notes, verbatim)
- `manifest.txt` — full recursive tree (`dir /s /b` equivalent), untruncated, 321 lines
- `apk-inventory.csv` — one row per .apk found (19 APKs). Columns: folder | filename | size_bytes | package_name | version_name | version_code
- `working-notes.md` — working / not-working / conflicts + quoted APK<->flag pairings
- `device-info.txt` — model (SM-A155F), Android level, One UI 7, build/firmware number
- `raw_configs/` — verbatim text configs (70 files), original folder names preserved

## raw_configs/ contents (mirrors source paths)
- `floating_feature.xml` (top-level, 8 total copies across cccccc/, "floating feature xml by deapseek aaaaa"/, xxnnmmll\{2ais21ui7d,3,aislopxmld,m23,workingaigalary}/)
- `AISlop\` — system\build.prop, vendor\build.prop, system\etc\floating_feature.xml, vendor\etc\floating_feature.xml
- `v2\` — permissions\privapp-permissions-*.xml (10), ailasso/inpainting/objectremoval/reflectionremoval/shadowremoval/style_transfer db\*.info
- `X\M23-Hidden_Mods_A14_1_FULL\` — module.prop, system.prop, post-fs-data.sh, update.json, META-INF\...\updater-script, cscfeature.xml, camera-feature.xml, service-feature.xml, system\etc\floating_feature.xml, floating_feature_lite.xml, permissions\privapp-permissions-*.xml (10), db\*.info files, vendor\etc\midas\midas_config.json, midas_enhancedocumentscan configs, portrait_data jsons

## Rules observed
- NO raw APK binaries included (19 APKs listed in apk-inventory.csv only, not copied).
- NO raw .zip binaries included (Galaxy ai .zip ~291 MB, M23-Hidden_Mods_A14_1_FULL.zip, AISlop.zip, Galaxy ai v1.zip listed in manifest only).
- Original folder names preserved (including spaces).
- Raw configs copied verbatim, never edited.
- `cscfeature.xml` is compiled/binary XML (not human-readable text).
- `PhotoEditor_Mid.apk` is 0 bytes / not a valid zip (corrupt stub).

## APK package/version caveat
`aapt` is NOT installed on this machine. `package_name`/`version_name` in apk-inventory.csv were extracted via a best-effort string scan of the binary AndroidManifest.xml and are NOT reliable. `version_code` requires `aapt dump badging` and is unavailable here. Treat package_name as unverified.

## Delivery note
This environment cannot attach a ZIP file or push to GitHub. The export lives at `A:\ALEX-EXPORT\`.
To zip: `7z a ALEX-EXPORT.zip A:\ALEX-EXPORT\*`  (or Windows "Send to > Compressed folder").
To publish: push to github.com/Dev-sampath/my-a15-modes-one-ui7 yourself (no credentials available in this session).
