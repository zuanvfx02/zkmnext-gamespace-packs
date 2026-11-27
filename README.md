# ZKMNEXT GameSpace Packs

Extra content for **ZKMNEXT GameSpace**, downloaded separately so the app itself stays small.
Nothing here is required: install only what you want.

[⬇ Download packs](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases/latest) ·
[GameSpace app](https://github.com/zuanvfx02/zkmnext-gamespace) ·
[Translate the app](Language/README.md) ·
[Licenses](#licenses)

---

## What is in this repository?

| Folder / file | What it is |
| --- | --- |
| **[Releases](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases)** | The installable packs (ZIP files). Always download packs from here. |
| [`Language/`](Language/README.md) | App translations (interface languages), including community translations. |
| [`INSTALL.md`](INSTALL.md) | Step-by-step install guide for every pack type. |
| [`COMMUNITY.md`](COMMUNITY.md) | Rules for fan-made and community packs. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to send a translation or report a problem. |
| `release-plan*.json`, `tools/` | Maintainer files that build the release catalog. You do not need them to use packs. |

> GitHub's **Source code (zip / tar.gz)** buttons download these repository files, **not** installable packs.

## Pack types

| Type | What you get | Where to import it in the app |
| --- | --- | --- |
| **Virtual Character** | ZEA or ZEA Mini: artwork, expressions, skins and equipment | Virtual Character → Packs / Archive → Import ZIP |
| **Companion Bundle** | One character + 39 voiced MTP dialogs in one spoken language | MTP Studio → Packs → Import ZIP |
| **MTP voice** | Voice clips for MTP dialogs in one spoken language | MTP Studio → Packs → Import ZIP |
| **Music** | Background music tracks for the Music library | Settings → Packs (or Packs → Install from file) |
| **Language** | The app's interface text in another language | Settings → Language → Download languages (or Import language) |

Newer app builds can also download and install packs directly from **Settings → Packs → Download packs**.

## Available packs

### Music

| ZIP | Contents |
| --- | --- |
| `ZKMNEXT-Music-1.0.0.zip` (≈ 9.8 MiB) | 5 original looping tracks: Console Home, Chill Lobby, Night Ops, Neon Drift, Sky Letter (wordless synthesized vocal) |

Installing adds the tracks to the app's Music library; uninstalling the pack removes them again. Published in the next release.

### v1.1.0 · Companion Bundles

| Character | 🇮🇩 Indonesian | 🇬🇧 English | 🇯🇵 Japanese | 🇨🇳 Mandarin |
| --- | --- | --- | --- | --- |
| **ZEA Mini** (≈ 5.7 MiB each) | `ZEA-Mini-Companion-ID-1.1.0.zip` | `…-EN-1.1.0.zip` | `…-JP-1.1.0.zip` | `…-CN-1.1.0.zip` |
| **ZEA Regular** (≈ 12.9 MiB each) | `ZEA-Regular-Companion-ID-1.1.0.zip` | `…-EN-1.1.0.zip` | `…-JP-1.1.0.zip` | `…-CN-1.1.0.zip` |

Pick **one** character and **one** spoken language. Requires an app build with the Companion Overlay update.

### v1.0.0 · Separate packs

| ZIP | Type | Contents |
| --- | --- | --- |
| `Zea-Void-1.0.0.zip` | Virtual Character | Regular ZEA Void |
| `Zea-Void-Mini-1.0.0.zip` | Virtual Character | ZEA Mini (chibi) |
| `ZEA-MTP-ID-1.0.0.zip` | MTP voice | Indonesian speech |
| `ZEA-MTP-EN-1.0.0.zip` | MTP voice | English speech |
| `ZEA-MTP-JP-1.0.0.zip` | MTP voice | Japanese speech |
| `ZEA-MTP-CN-1.0.0.zip` | MTP voice | Mandarin Chinese speech |

The voice language is the **spoken audio**, not the app's interface language. The voices are synthetic (text-to-speech), not a human voice actor; see [NOTICE.md](NOTICE.md).

## Quick start

1. Open **[Releases](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases/latest)** and expand **Assets**.
2. Download only the ZIP you want. Keep it as a ZIP; do not extract it.
3. Import it in the app (see the table above, or [INSTALL.md](INSTALL.md) for details).

Before replacing your own work: a character import replaces a character with the same ID, and MTP imports add dialogs (importing twice can create duplicates). Export your custom work first.

## Translations

The app's English text can be exported, translated and imported again. Finished translations live in [`Language/`](Language/README.md) with the translator's name, so everyone can download their language and the translator is credited.

Want to translate GameSpace into your language? Read **[Language/README.md](Language/README.md)**. No programming needed.

## Official, modified and community packs

**Official** means the exact ZIP is listed in this repository's release catalog (`packs.json`) and its SHA-256 matches. The app shows **MATCHES OFFICIAL CATALOG** for such a file and **UNVERIFIED** for any other file (a modified, fan-made, older or unlisted pack). A name or an "official" label inside a ZIP does not make it official. See [COMMUNITY.md](COMMUNITY.md).

## In-app updates

- **CHECK UPDATES** reads the latest stable release of this repository.
- `packs.json` lists every pack's ID, type, version, file name, size and SHA-256.
- Downloads are verified (exact size and SHA-256) before they are installed or saved.
- No GitHub account or token is used. Drafts and prereleases are ignored.

## Licenses

- Original **ZEA** assets: source-available for **noncommercial** use under the [ZKMNEXT ZEA Asset License v1.0](LICENSE). You may use, modify and share them noncommercially with credit; you may not sell them.
- **Translations** in `Language/`: see the permission and credit terms in [Language/README.md](Language/README.md).
- Catalog tools in `tools/`: [MIT](tools/LICENSE).
- The GameSpace **app** has its own license; nothing here changes it. Third-party credits: [NOTICE.md](NOTICE.md).

## For maintainers

Building the catalog and publishing a release: [RELEASING.md](RELEASING.md).
