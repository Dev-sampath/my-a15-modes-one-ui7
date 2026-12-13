# Working-notes — Samsung A15 ALEX inventory

Everything recorded as working, not-working, or conflict. APK<->flag pairings are quoted.

## Working (readable text configs extracted verbatim)
- All 8 floating_feature.xml copies are plain XML and readable.
- `X\M23-Hidden_Mods_A14_1_FULL\module.prop`: id=m23mods, name="M23 Hidden Mods", version=v3.0, versionCode=3.0.0, author=mrsiri. Description: "This module adds mods to OneUI 6.1."
- `X\...\system.prop`: forces ro.product.model=SM-S921B (S24) across system/vendor/odm; disables ASKS (ro.build.official.release=false); repairs Smart View (wlan.wfd.hdcp=disable) and S-Health (ro.config.tima=0).
- `X\...\post-fs-data.sh`: `MODDIR=${0%/*}` then `mount --bind $MODDIR/optics_new /optics`.
- `X\...\update.json`: version v3.0.0, versionCode 300, zipUrl -> Aflaungos/M23-Hidden-Mods A14_1 release.
- 10 privapp-permissions xmls under both `v2\permissions\` and `X\...\system\etc\permissions\` (applock, bixby.agent/wakeup, lool, photoremasterservice, sm.devicesecurity_v6/tcm_v6, sm_cn, wallpaper.live, sec.android.app.firewall).
- Device info read from `AISlop\system\build.prop` + `vendor\build.prop`.

## Not-working / limitations
- `aapt` is NOT installed on this machine -> APK package_name/version_name/version_code are best-effort string-scan results from the binary AndroidManifest.xml; NOT reliable. `version_code` unavailable.
- `PhotoEditor_Mid.apk` is 0 bytes / not a valid zip (corrupt stub) -> manifest cannot be read.
- `cscfeature.xml` (X\...\optics_new\configs\carriers\single\ZTO\conf\system\cscfeature.xml) is compiled/binary XML, not human-readable text.
- `Galaxy ai .zip` (~291 MB) and the three module zips are binary; NOT copied (no raw binaries rule).
- The first `dir /s /b` display was truncated; `manifest.txt` was regenerated programmatically (321 lines, untruncated).
- An `AISlop\` folder exists that did not appear in the truncated first listing; it is included in the export.

## Conflicts / inconsistencies
- `system\build.prop` reports Android 15 / SDK 35 / One UI 7 (A155FXXS7CYG1, security patch 2025-07-01).
- `vendor\build.prop` reports release=12 / SDK 31 (older base SP1A.210812.016) with the same incremental A155FXXS7CYG1 -> vendor partition appears to be an older base build than system.
- `module.prop` says the module "adds mods to OneUI 6.1" but the device is One UI 7 -> version mismatch; may not apply cleanly.

## APK <-> flag pairings (quoted)
- "BixbyWakeup.apk" <-> `post-fs-data.sh`: `mount --bind $MODDIR/optics_new /optics` (optics/camera pipeline)
- "SmartCapture.apk" <-> floating_feature.xml: `SEC_FLOATING_FEATURE_GENAI_SUPPORT_OBJECT_ERASER=TRUE`, `SEC_FLOATING_FEATURE_GENAI_SUPPORT_STYLE_TRANSFER=TRUE`
- "PhotoEditor_AIFull.apk" <-> floating_feature.xml: `SEC_FLOATING_FEATURE_GENAI_SUPPORT_IMAGE_CLIPPER=TRUE`, reflection eraser TRUE, shadow eraser TRUE
- "PhotoRemasterService.apk" <-> floating_feature.xml: `SEC_FLOATING_FEATURE_GENAI_SUPPORT_SPOT_FIXER=TRUE`, `SEC_FLOATING_FEATURE_GENAI_SUPPORT_STYLE_TRANSFER=TRUE`
- "AppLock.apk" <-> `privapp-permissions-com.samsung.android.applock.xml`
- "Bixby.apk" / "BixbyInterpreter.apk" <-> `privapp-permissions-com.samsung.android.bixby.agent.xml`, `privapp-permissions-com.samsung.android.bixby.wakeup.xml`
- "Firewall.apk" <-> `privapp-permissions-com.sec.android.app.firewall.xml`
- "SmartManager_v5.apk" / "SmartManager_v6_DeviceSecurity.apk" <-> `privapp-permissions-com.samsung.android.sm.devicesecurity_v6.xml`, `privapp-permissions-com.samsung.android.sm.devicesecurity.tcm_v6.xml`
- "TencentWifiSecurity.apk" <-> `privapp-permissions-com.sec.android.app.firewall.xml`
- "SpriteWallpaper.apk" <-> `privapp-permissions-com.samsung.android.wallpaper.live.xml`
- "AICore.apk" (AISlop) <-> floating_feature.xml: `SEC_FLOATING_FEATURE_GENAI_SUPPORT_OFFLINE_LANGUAGEMODEL=TRUE`
