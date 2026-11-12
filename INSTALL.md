# ZEA Companion Overlay update

## Install the app source update

`GameSpaceApp_CompanionOverlay_Update.zip` is a small source update for the previously supplied `GameSpaceApp_ZE2_v43f_PackUpdates.zip` project. Extract it over that project's parent directory, keeping the `GameSpaceApp/` folder structure, then build the app using the project's normal Android/native build process. This ZIP is source code, not an installable APK. The complete updated source is supplied separately.

An existing APK does not gain the new importer or overlay just by downloading a pack.

## Import one character and voice language

Choose Regular or Mini and one spoken language. Each Companion Bundle installs one character and 39 shared voice clips/dialogs through a single MTP import:

1. Export your custom character/dialogs before replacing an existing character ID.
2. Open **MTP Studio → Packs → IMPORT ZIP** and select the intact Companion Bundle ZIP.
3. Keep MTP **Dialog voices** enabled and adjust its voice volume.
4. Enable the MTP plugin for your game and its floating M button. Grant Android's overlay permission if required.
5. Launch the game, open the floating **M** menu, and choose **CHARACTER ON**.
6. Tap the character's head, body or feet; repeated taps have their own reaction. Drag the **MOVE** handle to reposition it. Use **CHARACTER OFF** or **HIDE** to remove it.

The MTP Playback page also provides an **In-game character** switch. Normal character room and Handheld touch/chat reactions use the same imported voice bindings. Voice language changes audio; supplied dialog text remains Indonesian. These are synthetic voices and scripted dialogue, not human actors or free-form AI chat. The existing renderer supports 2D sprites; 3D models are not supported by this update.

Only the small rectangular overlay window takes touches; this includes transparent space inside that rectangle. Outside touches go to the game. The character hides outside the active game, when locked/screen-off, and behind GameSpace panels/previews. Character audio stops when hidden.

Old MTP ZIPs still import. Reimport previously installed voice collections to acquire event bindings, then remove unwanted earlier copies yourself. Imports add dialogs, with the existing 200-dialog total limit. Choose a preferred language; the most recently imported exact recording wins. Missing recordings stay silent. A voice must match the character ID, event and displayed sentence.

## Individual bundle downloads

| Character | Indonesian | English | Japanese | Mandarin |
| --- | --- | --- | --- | --- |
| Mini (5.6–5.8 MiB each) | [ID](/workspace/gamespace_companion/release-v1.1.0/ZEA-Mini-Companion-ID-1.1.0.zip) | [EN](/workspace/gamespace_companion/release-v1.1.0/ZEA-Mini-Companion-EN-1.1.0.zip) | [JP](/workspace/gamespace_companion/release-v1.1.0/ZEA-Mini-Companion-JP-1.1.0.zip) | [CN](/workspace/gamespace_companion/release-v1.1.0/ZEA-Mini-Companion-CN-1.1.0.zip) |
| Regular (12.7–13.0 MiB each) | [ID](/workspace/gamespace_companion/release-v1.1.0/ZEA-Regular-Companion-ID-1.1.0.zip) | [EN](/workspace/gamespace_companion/release-v1.1.0/ZEA-Regular-Companion-EN-1.1.0.zip) | [JP](/workspace/gamespace_companion/release-v1.1.0/ZEA-Regular-Companion-JP-1.1.0.zip) | [CN](/workspace/gamespace_companion/release-v1.1.0/ZEA-Regular-Companion-CN-1.1.0.zip) |

The local links above are delivery links for this conversation, not public GitHub URLs. For publication, upload the eight individual ZIPs, `packs.json`, `SHA256SUMS.txt`, `LICENSE` and `NOTICE.md` as separate assets on stable release **v1.1.0** of `zuanvfx02/zkmnext-gamespace-packs`. The repository starter includes the updated release plan and catalog tool. No repository or release has been published automatically.
