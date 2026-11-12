# ZKMNEXT GameSpace Packs

Official downloadable packs for **ZKMNEXT GameSpace**, featuring **ZEA**, the project's original anime companion, and ZEA Mini.

This repository contains pack documentation, release metadata and publishing tools. Installable packs are distributed as separate ZIP assets in **GitHub Releases**. The GameSpace application is distributed separately.

[Download packs](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases/latest) · [GameSpace](https://github.com/zuanvfx02/zkmnext-gamespace) · [License](LICENSE)

> Initial release: **v1.0.0**. The download link becomes available after the maintainer publishes that release. Until then, an unavailable release does not mean your app or local packs are broken.

## Companion bundles — v1.1.0

The updated app supports one **Companion Bundle ZIP** containing a Regular or Mini character and 39 MTP voice dialogs for one spoken language (ID, EN, JP or CN). Import it once through **MTP Studio → Packs → IMPORT ZIP**. Mini bundles are about 5.6–5.8 MiB; Regular bundles are about 12.7–13.0 MiB.

Enable the MTP plugin in a game, open the floating **M** menu and switch **CHARACTER ON**. Touches and available chat events play matching recordings. The same audio serves MTP and character reactions. **VOICE ON/OFF** and voice volume apply to both.

This requires the Companion Overlay app source update. It uses the existing 2D sprite renderer and scripted dialogue; no 3D renderer or free-form AI conversation is included. A recording plays only when character ID, event and displayed text match.

Bundle imports can replace matching character IDs and add dialogs. Export custom work first. Choose one preferred voice language; the most recently imported matching recording is used. Reimport old voice packs to acquire bindings, and remove old copies yourself to avoid duplicates.

Move the character with its MOVE handle. It hides outside the active game, on lock/screen-off and behind GameSpace panels/previews. Its small rectangular window receives touches; the rest of the game remains outside that window. Use **CHARACTER OFF** or **HIDE** to remove it.

The first ZIP entry is `companion.json`, followed by `mtp.zip` and the numbered character ZIPs it lists. Current downloads provide one character per bundle. Use MTP's importer for these bundles, rather than Virtual Character's ordinary character ZIP importer.

## Separate packs — v1.0.0

| ZIP asset | Type | Contents |
| --- | --- | --- |
| `Zea-Void-1.0.0.zip` | Virtual Character | Regular ZEA Void character, expressions, skins and equipment |
| `Zea-Void-Mini-1.0.0.zip` | Virtual Character | ZEA Mini / chibi character, expressions, skins and equipment |
| `ZEA-MTP-ID-1.0.0.zip` | MTP voice | Indonesian speech for regular ZEA and ZEA Mini |
| `ZEA-MTP-EN-1.0.0.zip` | MTP voice | English speech for regular ZEA and ZEA Mini |
| `ZEA-MTP-JP-1.0.0.zip` | MTP voice | Japanese speech for regular ZEA and ZEA Mini |
| `ZEA-MTP-CN-1.0.0.zip` | MTP voice | Mandarin Chinese speech for regular ZEA and ZEA Mini |

Character and MTP ZIPs are separate. You can download a character without downloading every voice pack. Voice language describes the **spoken audio**, not the app's interface language. The supplied MTP display text remains Indonesian.

The voices are locally rendered synthetic voices with an anime-inspired presentation, not recordings of a human voice actor. Each voice ZIP contains 78 MP3 clips: 39 for regular ZEA and 39 for ZEA Mini. See [NOTICE.md](NOTICE.md) for sources and credits.

## Download and import

1. Open [Releases](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases).
2. Expand **Assets** and download the specific character or MTP ZIP you want.
3. Keep the ZIP intact when using the pack importer.
4. For a character, open **Virtual Character → Packs / Archive → Import ZIP**. Labels may vary by app version.
5. Choose your preferred voice language and open **MTP Studio → Packs → Import Pack**. Preview clips in **Voices** and enable the dialogs you want.

GitHub's automatic **Source code (zip)** and **Source code (tar.gz)** downloads contain repository files. They are not installable character or MTP packs. `packs.json` is update metadata, not an importable pack.

### Before replacing your own work

Character imports replace an existing character with the same pack ID. Export your customized version first. MTP imports add dialogs; importing the same collection again can create duplicates. Remove older dialogs yourself if you decide to replace them.

The supplied MTP collection initially enables four regular-ZEA cheer dialogs. Other clips are available for preview and manual configuration. Disable the regular cheer dialogs before enabling the Mini equivalents if you only want Mini's voice.

**Compatibility:** these voice ZIPs play through MTP. The supplied character format does not bind voice clips to character touches automatically. Downloading a voice ZIP does not add that runtime behavior.

## In-app release checks

The accompanying GameSpace source update adds **Official pack updates** to both the Virtual Character pack shelf and MTP's Packs tab:

- **CHECK UPDATES** requests the latest stable release from `zuanvfx02/zkmnext-gamespace-packs`.
- A `packs.json` asset lists pack IDs, types, individual versions, ZIP filenames, sizes and SHA-256 checksums.
- **DOWNLOAD ZIP** downloads the selected asset, verifies its exact size and SHA-256, then saves it to a location you choose. Import it using the existing pack importer.
- **VERIFY ZIP** compares a ZIP you select with the latest catalog for the current pack type.
- **RELEASES** opens the repository's release page.

These controls require an app build containing the pack updater. Existing installed app versions do not gain it just because this repository is published.

Checks are manual. Downloads do not install or overwrite anything automatically. The updater displays catalog versions; it does not track the installed version of every imported MTP collection or merge modified dialogs. It uses no GitHub account or token. Network access is needed to check and download; imported media plays locally.

The initial catalog is `1.0.0`, published under tag `v1.0.0`. Future stable releases use the same format. Drafts and prereleases are excluded from the latest-stable check. GitHub rate limits and unavailable releases are reported in the app.

## Official, modified and fan-made packs

**Official** means the exact ZIP is listed in the configured official repository's release catalog and its bytes match that catalog. A name, character ID, author field or an `official` label inside a community ZIP does not establish this status.

A matching ZIP is shown as **MATCHES OFFICIAL CATALOG** with its version. A different ZIP is **UNVERIFIED**. That result can mean a modified pack, fan-made pack, older official version or an unlisted file; it does not establish authorship or imply malicious content.

SHA-256 detects a difference from the catalog. It is not an independent publisher signature: trust still depends on control of the official GitHub repository and HTTPS. The app does not upload your selected ZIP when checking it; it hashes that file locally.

Community packs remain importable through the existing local importers. Label your modifications clearly, credit the source and avoid presenting your version as an official release. Independent characters remain their creators' work and need their own license. See [COMMUNITY.md](COMMUNITY.md).

## License

Original ZEA assets owned by ZKMNEXT are **source-available for noncommercial use** under the [ZKMNEXT ZEA Asset License v1.0](LICENSE):

- You may use, study, modify and redistribute covered assets for noncommercial purposes.
- Keep the license, copyright notice, attribution and a clear description of modifications.
- You may not sell original or modified covered ZEA assets, charge for access, or use them commercially without separate written permission.
- Original ZEA ownership remains with its copyright holder. A fan-made derivative does not become an official release.

This is not an OSI-approved open-source license. It does not relicense GameSpace application code, independently created community characters, third-party software, fonts, models or other material you do not own. Their respective terms continue to apply. See [NOTICE.md](NOTICE.md).

The catalog-building tool is separately licensed under MIT in [tools/LICENSE](tools/LICENSE).

## Publishing releases

Maintainers: see [RELEASING.md](RELEASING.md) for building a real catalog, checksums and the `v1.0.0` release. Do not publish placeholder hashes or upload the release bundle itself as an installable pack.
