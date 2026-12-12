# my-a15-modes-one-ui7

Magisk modules that enable and enhance **One UI 7** features and services on the **Samsung Galaxy A15** (SM-A155F / SM-A155 variants).

> ⚠️ Work in progress. No complete apps are shipped yet — only feature/service *enablement* flags (boot properties, feature configs, sysconfig) as modular Magisk modules.

---

## What this is

Instead of shipping one huge app, this project delivers **small, focused Magisk modules**. Each module enables or improves one specific feature/service of One UI 7 on the A15. Related modules can be **interlocked** (declared dependencies) or combined into a single module when they are tightly coupled.

The goal is to get stock One UI 7 features running first (via flags and configs), then — only after every module works — build the complete standalone apps that the modules later rely on.

## Module layout

Every module lives in `modules/<module_id>/` and is built into a flashable `.zip`.

A module is a standard Magisk module and contains at minimum:

```
modules/<module_id>/
├── module.prop          # Magisk module metadata
├── customize.sh         # (optional) pre-install logic
├── system/
│   ├── build.prop       # runtime property flags (or via system.prop)
│   └── etc/…            # feature configs / sysconfig / permissions
└── post-fs-data.sh      # (optional) property injection
```

## Feature modules

| Module               | Feature enabled                               | Depends on | Status |
|----------------------|-----------------------------------------------|------------|--------|
| `_template`          | Copy-me starter for new modules               | —          | example |

*(Feature modules are added here as their enablement flags are discovered and tested on-device. The table above currently only lists the starter template.)*

> Modules marked **interlocked** share a parent module so their enablement state stays consistent (e.g. a service plus its settings panel).

## Requirements

- **Magisk** 24.0+ (recommend latest stable)
- **Samsung Galaxy A15**, Android 15 / One UI 7 firmware

## Installation

1. Build the module zip(s) — see [Building](#building).
2. Copy the `.zip` to the device.
3. Open the **Magisk app → Modules → Install from storage**, pick the zip.
4. Reboot. Confirm the module is active in Magisk.

Removal: just disable/remove the module in Magisk and reboot.

## Building

Run the build script to package every module:

```sh
./build_modules.sh
```

Each module produces `dist/<module_id>.zip`. To build a single module:

```sh
./build_modules.sh modules/<module_id>
```

## Development notes

- **No apps yet.** These modules only toggle built-in feature flags. Do not expect full app UIs until the app-stage modules arrive.
- **Feature discovery:** the `system/etc/featureset/` and device `build.prop` paths are where One UI 7 flags live on A15 firmware. Enable a flag, test on-device, then commit the module.

### Working with floating_feature.xml flags

Samsung One UI keeps most feature switches in `/system/etc/floating_feature.xml` as
`<SEC_FLOATING_FEATURE_...>` entries. This project overrides them systemless via Magisk.

The full stock copy is `modules/floating-feature-base/system/etc/floating_feature.xml`
(paste the real stock file from firmware/archive over the placeholder, keeping all entries).

To generate one module **per feature** (with optional interlock `depends`), edit
`features.tsv` (see `features.example.tsv`) then run:

```sh
./generate_modules.py features.tsv
```

This writes a module under `modules/<feature-id>/` for each line, flipping that single
entry to the value you chose. If a line has a `depends` column, the generated module
aborts install when the parent module is missing (interlock). Build all modules with:

```sh
./build_modules.sh
```
- Keep modules **one feature each**. If two features must ship together, declare the dependency so Magisk handles the interlock automatically.

## License

This repository is released under [CC0 1.0 Universal](LICENSE).
