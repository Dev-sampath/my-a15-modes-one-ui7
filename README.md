# my-a15-modes-one-ui7

Magisk modules that **enable and enhance One UI 7 features** on the **Samsung Galaxy A15** (SM-A155F / SM-A155 variants).

> ⚠️ **Archived reference project.** No complete apps are shipped here — only feature/service *enablement* files (boot properties, `floating_feature.xml` flags, permissions, base-APK placements) delivered as small, modular Magisk modules.

---

## Table of contents

- [What this is](#what-this-is)
- [Target device](#target-device)
- [Repository layout](#repository-layout)
- [Feature modules](#feature-modules)
- [Requirements](#requirements)
- [Installation](#installation)
- [Building](#building)
- [Adding a new feature](#adding-a-new-feature)
- [Known limitations](#known-limitations)
- [License](#license)

## What this is

Instead of one huge module, this project delivers **small, focused Magisk modules**. Each module enables one specific One UI 7 feature/service on the A15. Related modules are **interlocked** (they declare a `depends`), so Magisk installs them in the right order or aborts cleanly.

The approach: get a stock One UI 7 feature running via **flags and configs first**, and only then add the base APK a service needs. That APK is placed (not bundled) so the module stays tiny and reversible.

Interlock rule: features that must ship together either declare `depends` on each other, or are merged into one module.

## Target device

| Property           | Value                                                       |
|--------------------|-------------------------------------------------------------|
| Model              | SM-A155F (a15)                                              |
| Android            | 15 (SDK 35)                                                 |
| One UI             | 7 (`ro.build.version.oneui=70000`)                          |
| Build              | A155FXXS7CYG1 (2025-07-24)                                  |
| Platform           | MediaTek MT6789 (arm64-v8a)                                  |
| Fingerprint        | `samsung/a15nsxx/a15:15/AP3A.240905.015.A2/A155FXXS7CYG1:user/release-keys` |

This work was reconstructed from an archived A15 firmware/feature archive
(the blueprints — `floating_feature.xml` variants, APK manifests, prop fixes —
are kept under [`imports/`](imports/)).

## Repository layout

```
├── README.md                 # this file
├── LICENSE                   # CC0 1.0
├── build_modules.sh          # packages modules/<id> -> dist/<id>.zip
├── generate_modules.py       # features.tsv -> one module per feature
├── features.tsv              # the active per-feature spec (edit this)
├── features.example.tsv      # format example
├── AGENT_PROMPT.md           # how the archive export was collected
├── imports/                  # raw/verbatim reference material from the archive
└── modules/                  # one folder per Magisk module
    └── <module_id>/
        ├── module.prop       # Magisk metadata
        ├── customize.sh      # optional install-time logic (e.g. interlock)
        ├── system.prop       # optional boot property flags
        ├── post-fs-data.sh   # optional post-fs hooks (e.g. mounts)
        └── system/           # overlaid under /system
```

## Feature modules

Modules are **one feature each**; interlocked features declare their parent.

### Hand-built service modules

| Module                | Carries |
|-----------------------|---------|
| `system-prop-fixes`   | Boot property repairs: Smart View HDCP (`wlan.wfd.hdcp`), S-Health TIMA (`ro.config.tima`), Bixby model spoof `SM-S921B`, disables ASKS (`ro.build.official.release=false`) |
| `bixby-wakeup`        | `post-fs-data.sh` optics mount + expected `BixbyWakeup.apk` base |
| `floating-feature-base` | Reference `floating_feature.xml` — also the generator's master stock file |
| `_template`           | Copy-me starter for new modules |

### Generated GENAI / Bixby / system flag modules (from `features.tsv`)

| Module (id)                            | Flag (GENAI / BIXBY / …)         | Base APK expected       | Depends on |
|----------------------------------------|----------------------------------|-------------------------|------------|
| `genai-support-object-eraser`          | GENAI `OBJECT_ERASER`            | `priv-app/SmartCapture` | —          |
| `genai-support-style-transfer`         | GENAI `STYLE_TRANSFER`           | —                       | `genai-support-object-eraser` |
| `genai-support-image-clipper`          | GENAI `IMAGE_CLIPPER`            | `priv-app/PhotoEditor_AIFull` | —    |
| `genai-support-reflection-eraser`      | GENAI `REFLECTION_ERASER`        | —                       | `genai-support-image-clipper` |
| `genai-support-shadow-eraser`          | GENAI `SHADOW_ERASER`            | —                       | `genai-support-image-clipper` |
| `genai-support-spot-fixer`             | GENAI `SPOT_FIXER`               | `priv-app/PhotoRemasterService` | — |
| `genai-support-smart-lasso`            | GENAI `SMART_LASSO`              | —                       | `genai-support-spot-fixer` |
| `genai-support-offline-languagemodel`  | GENAI `OFFLINE_LANGUAGEMODEL`    | `priv-app/AICore`       | —          |
| `bixby-support-long-key-service`       | BIXBY `LONG_KEY_SERVICE`         | `app/BixbyWakeup`       | —          |
| `bixby-config-custom-firmware`         | BIXBY `CONFIG_CUSTOM_FIRMWARE`   | —                       | `bixby-support-long-key-service` |
| `graphics-support-captured-blur`       | GRAPHICS `CAPTURED_BLUR`         | —                       | —          |
| `framework-support-smooth-scroll`      | FRAMEWORK `SMOOTH_SCROLL`        | —                       | —          |

> **Why APKs aren't bundled:** the archive's base APKs are large, licensing-bound,
> and may not be One UI 7-matched, so they aren't shipped inside modules. Instead,
> each module drops an `.apk.expected` marker at the system path where you place the
> real APK; Magisk overlays it at boot. Drop the matching APK there to activate the service.

## Requirements

- **Magisk** 24.0+ (latest stable recommended)
- **Samsung Galaxy A15**, Android 15 / One UI 7 firmware

## Installation

1. Build the module zip(s) — see [Building](#building).
2. Copy the `.zip`(s) to the device.
3. In the **Magisk app → Modules → Install from storage**, pick each zip.
4. Reboot.

Removal: disable/remove the module in Magisk and reboot.

Interlocked modules install in order automatically; if a parent is missing, the
child's `customize.sh` aborts with a clear message.

## Building

Build every module (zips land in `dist/`):

```sh
./build_modules.sh
```

Build a single one:

```sh
./build_modules.sh modules/<module_id>
```

## Adding a new feature

Samsung One UI keeps most feature switches in `/system/etc/floating_feature.xml`
as `<SEC_FLOATING_FEATURE_...>` entries. Edits are applied systemless via Magisk.

1. Edit `features.tsv`. Each line, tab-separated:

   ```
   FEATURE  <feature-name>  <new-value>  [depends]  [apk-dest]  [perms-file]
   ```

   - `depends` → interlock (child aborts if parent module missing)
   - `apk-dest` → writes an `.apk.expected` marker at the system path
   - `perms-file` → copies a privapp-permissions XML into `system/etc/permissions/`

   See `features.example.tsv` for the format.

2. Generate the module(s) and build:

   ```sh
   ./generate_modules.py features.tsv
   ./build_modules.sh
   ```

The generator validates every feature name against the master
`modules/floating-feature-base/system/etc/floating_feature.xml`, so a typo stops
you before it can reach a device.

## Known limitations

- `package_name` / `version` in the APK inventory are **best-effort string scans**
  (no `aapt` was available) — treat as unverified.
- `PhotoEditor_Mid.apk` is **0 bytes / corrupt** in the archive.
- The source mod targeted **One UI 6.1 (M23)**; the A15 is One UI 7. Some flags
  (e.g. `DYN_RESOLUTION_CONTROL=WQHD`) may be invalid on the A15 panel — another
  reason modules are one-feature-each and independently removable.
- `vendor/build.prop` in the archive reports an Android 12 base (older) than
  the system's Android 15 — flags were validated against the system partition.

## License

This repository is released under [CC0 1.0 Universal](LICENSE).
