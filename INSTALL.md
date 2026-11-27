# Installing packs

Download packs only from **[Releases](https://github.com/zuanvfx02/zkmnext-gamespace-packs/releases/latest)** → **Assets**.
Keep each ZIP intact (do not extract it). Downloading a pack does not change an app that lacks the matching feature:
update the app first if a menu below is missing.

## Fastest way: inside the app

**Settings → Packs → Download packs** lists the official packs. Pick one (choose parts if it is split); the app downloads it,
checks its SHA-256 and installs it. **Import ZIP** installs a pack file you already have. An **Update** pill appears when a
newer release of an installed pack exists; **Downloads** shows what is installed, with Uninstall.

## Companion Bundle (character + voiced dialogs)

Choose Regular or Mini and **one** spoken language.

1. Export your own character/dialogs first if you customised a character with the same ID.
2. **MTP Studio → Packs → IMPORT ZIP**, select the Companion Bundle ZIP.
3. Keep MTP **Dialog voices** on and set the voice volume.
4. Turn on the MTP plugin for your game and its floating **M** button (allow display over other apps if asked).
5. In the game, open the floating **M** menu → **CHARACTER ON**.
6. Tap the character's head, body or feet for reactions; drag **MOVE** to reposition; **CHARACTER OFF** or **HIDE** removes it.

Notes:
- Voice language changes the audio; the supplied dialog text stays Indonesian.
- Voices are synthetic text-to-speech with scripted lines, not a human actor or free-form AI chat. 2D characters only.
- Only the character's small window takes touches; the rest of the screen stays with the game. The character hides
  outside the game, on lock/screen-off and behind GameSpace panels.
- Imports add dialogs (up to 200 in total). Remove older copies yourself if you reinstall.

| Character | Indonesian | English | Japanese | Mandarin |
| --- | --- | --- | --- | --- |
| Mini (≈ 5.7 MiB) | `ZEA-Mini-Companion-ID-1.1.0.zip` | `ZEA-Mini-Companion-EN-1.1.0.zip` | `ZEA-Mini-Companion-JP-1.1.0.zip` | `ZEA-Mini-Companion-CN-1.1.0.zip` |
| Regular (≈ 12.9 MiB) | `ZEA-Regular-Companion-ID-1.1.0.zip` | `ZEA-Regular-Companion-EN-1.1.0.zip` | `ZEA-Regular-Companion-JP-1.1.0.zip` | `ZEA-Regular-Companion-CN-1.1.0.zip` |

## Virtual Character (v1.0.0)

**Virtual Character → Packs / Archive → Import ZIP**, select `Zea-Void-1.0.0.zip` or `Zea-Void-Mini-1.0.0.zip`.
A character with the same ID is replaced, so export your customised version first.

## MTP voice (v1.0.0)

**MTP Studio → Packs → Import Pack**, select one `ZEA-MTP-xx-1.0.0.zip`. Preview the clips in **Voices** and enable the
dialogs you want. Four regular-ZEA cheer dialogs start enabled; disable them before enabling the Mini ones if you only
want Mini's voice. These voice ZIPs play through MTP only.

## Music

**Settings → Packs → Download packs → Music**, or **Import ZIP** with `ZKMNEXT-Music-1.0.0.zip`. The tracks are added to
the **Music** library (play them from the Music menu or the floating music dot). **Downloads → Uninstall** removes the
tracks again; your own songs are never touched.

## Language

**Settings → Language → Download languages** lists the translations in [`Language/`](Language/README.md) with their
translator, country, app version and how much is translated; tap **Get**. Or download a file yourself and use
**Settings → Language → Import language**. The app checks the whole file first and changes nothing if something is wrong.

## Checking that a file is official

In the pack's **Official pack updates** section, **VERIFY ZIP** compares your file with the latest catalog:
**MATCHES OFFICIAL CATALOG** = identical to the official release; **UNVERIFIED** = anything else (modified, fan-made,
older or unlisted). See [COMMUNITY.md](COMMUNITY.md).
