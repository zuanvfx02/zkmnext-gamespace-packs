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

The release tag must be `v` plus the catalog version. The catalog schema is version `1`. Each entry contains `id`, `kind` (`character`, `mtp`, `music` or `barrage`; older app builds understand only `character` and `mtp`), `name`, individual `version`, `origin` (`official`), `filename`, lowercase `sha256` and `bytes`. The app resolves URLs from the actual release assets rather than trusting a URL embedded in a catalog.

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

## Music packs

A music pack is a ZIP with `music.json` at the root plus the audio files it lists (MP3/OGG/M4A/AAC/FLAC/WAV/OPUS,
lower-case simple names, up to 40 tracks, 24 MiB per track, 64 MiB in total). A `README.txt` is allowed and ignored.

```json
{"schema": 1, "id": "zkmnext-music", "name": "ZKMNEXT Music", "version": "1.0.0", "author": "ZuanVFX02",
 "tracks": [{"file": "01-console-home.mp3", "title": "Console Home", "artist": "ZKMNEXT"}]}
```

The app adds the tracks to the Music library on install and removes them again on uninstall. To publish the first one:

```sh
python3 tools/build_catalog.py --assets ../release-music --version 1.2.0 --plan release-plan-music-1.0.0.json
```

Attach `ZKMNEXT-Music-1.0.0.zip`, `packs.json`, `SHA256SUMS.txt`, `LICENSE` and `NOTICE.md` to the release (tag `v1.2.0`
in this example; use your next version). **Settings → Packs → Download packs** lists every release, so older releases
stay installable. The per-page **CHECK UPDATES** buttons (Virtual Character, MTP Studio) read only the *latest*
release's `packs.json`; if you want those to keep showing characters/MTP, put their entries in the same plan as the
music entry and attach those ZIPs to the same release.

## Language files

Translations are plain files in `Language/` (in Git, not release assets). To accept one:

1. Check it: `python3 tools/check_language.py Language/xx.xml --credits` (must print `OK`).
2. Import it once in the app to look at the screens.
3. Merge the Pull Request (or add the file from an issue yourself), add the printed row to `Language/TRANSLATORS.md`
   and the language table in `Language/README.md`.
4. Regenerate the in-app list and commit it with the file: `python3 tools/build_language_index.py`
   (`--check` tells you when it is out of date). The app's **Download languages** reads `Language/index.json` from the
   `main` branch and only accepts a file whose size and SHA-256 match it, so a file changed without a new index is refused.

When the app's English text changes, replace `Language/en.xml` with the app's exported template and raise its `app_version`.
