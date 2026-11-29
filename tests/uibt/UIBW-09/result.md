# UIBW-09: emoji in Stylized text

**Status: PASS.** Letters Q, R, B. S not run. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Experience "UIBM TW09" (`/now/uibm-tw09/home`), a copy of "UIBM Gen C" made with `../_S-web/mk.py` and changed with `build.py` (13 rows, `records.json`, Table API). The page has two Stylized text nodes (definition `4335ba6dca80378f7ba7a67cd6667bec`, tag `now-stylized-text`):
- `stylized_text_1`: `text` = `TRANSLATION_LITERAL` with the message "Literal emoji: 😀 🚀 ❤️ 👨‍👩‍👧 end" (two 4-byte emoji, one with a variation selector, one joined family emoji).
- `stylized_text_2`: `text` = `STATE_BINDING` to the state `emo`; the client script "UIBM TW09 emoji" runs `api.setState('emo', 'From script: 😀 🎉 👨‍👩‍👧 end')`.

| Check | Result |
|---|---|
| Q | `sys_ux_macroponent.composition` and `required_translations` read back with every emoji intact (Table API). The script row holds the emoji too. |
| R | Runtime shows "Literal emoji: 😀 🚀 ❤️ 👨‍👩‍👧 end". After a click on "Emoji" the second text shows "From script: 😀 🎉 👨‍👩‍👧 end". No console error. |
| B | Editor opens with no repair prompt; the stage shows the literal text with the emoji; the tree has Stylized text 1 and 2. |

Not done: typing an emoji into the property field in the editor, and a Save in UI Builder (letter S). So a loss on the editor's own save path is not ruled out.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the emoji report" (ch18 18.13.12 UIBW-09) | On this instance emoji survive the Table API write, the database, the editor stage, the runtime and `api.setState`. | partly (no editor Save) |

sys_ids: `ids.json` (rows copied from Gen C) and `script-ids.json` (four more client scripts). Page macroponent `51976b549e7da127e4d578c383ddf4cb`, registry `f675ddfc2b61d5923c8ef398dc5b8e69`.
