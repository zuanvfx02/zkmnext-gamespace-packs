# Publishing v1.0.0 and later releases

## Repository setup

Create `zuanvfx02/zkmnext-gamespace-packs`, then upload the contents of this repository starter. Do not replace the GameSpace application's license with this asset license.

Store documentation and publishing tools in Git. Store downloadable character and voice ZIPs as GitHub Release assets. The separate supplied `release-v1.0.0` directory contains the initial upload assets; it does not need to be committed to Git.

## Build the catalog

Python 3 is required; no third-party packages are needed.

```sh
python3 tools/build_catalog.py --assets ../release-v1.0.0 --version 1.0.0
```

The tool reads `release-plan.json`, validates that each named ZIP exists and has its required root manifest, then creates `packs.json` and `SHA256SUMS.txt` from the actual bytes. It does not edit the ZIPs or invent placeholder checksums. When a pack changes, use a new version and regenerate the catalog. Keep IDs stable for the same pack, and use distinct IDs for separate community variants.

The release tag must be `v` plus the catalog version. The catalog schema is version `1`. Each entry contains `id`, `kind` (`character` or `mtp`), `name`, individual `version`, `origin` (`official`), `filename`, lowercase `sha256` and `bytes`. The app resolves URLs from the actual release assets rather than trusting a URL embedded in a catalog.

Only list assets deliberately published by this official repository. Do not add an unreviewed submission merely because its internal author field says "official".

## Publish on GitHub

1. Open the packs repository's **Releases → Draft a new release**.
2. Set the tag to **v1.0.0**, and the title to **ZKMNEXT GameSpace Packs 1.0.0**.
3. Attach the six individual pack ZIPs from `release-v1.0.0`, plus `packs.json`, `SHA256SUMS.txt`, `LICENSE` and `NOTICE.md`.
4. Describe the character packs, spoken languages, compatibility and any changes.
5. Publish as a normal stable release, with **Set as the latest release** enabled. Leave prerelease disabled.

Upload individual assets. Do not upload only the outer release-assets bundle: the app requires `packs.json` and each referenced ZIP to be separate release attachments.

## Verify

Open the latest-release URL while signed out. Confirm all files are publicly downloadable. On the updated app, use **CHECK UPDATES**, save a ZIP, and use **VERIFY ZIP** to confirm the catalog match. Then import it through the appropriate existing importer.

For later releases, update `release-plan.json`, generate the catalog with the new version, and publish under the matching tag. Republishing changed bytes under an existing version is discouraged. Keep older releases for users who need them.

The updater accepts ZIPs up to 64 MiB, up to 100 catalog entries, and simple ASCII ZIP filenames. It checks exact release filenames, sizes, SHA-256 values, catalog schema and release tag. Every file listed in a release catalog must also be attached to that same release, including unchanged packs you wish to keep listed.

This starter prepares the files; it does not create a GitHub repository, upload assets or publish a release automatically.

## Companion Bundle release v1.1.0

Use the separate release plan for the eight Regular/Mini and language combinations:

```sh
python3 tools/build_catalog.py --assets ../release-v1.1.0 --version 1.1.0 --plan release-plan-1.1.0.json
```

Publish tag `v1.1.0` with its eight ZIP assets and its generated catalog, checksums, license and notice. Bundle entries use kind `mtp` and require the Companion Overlay app source update. Keep v1.0.0 available separately.
