# UIBT-40 Translated text

**Status: PASS**

Letters run: Q, B, S. R also run. I not run.

## What was built
Route `t40`. A Heading with a `TRANSLATION_LITERAL` label and a Button with a `TRANSLATION_LITERAL` label. On purpose we sent an incomplete `required_translations`: only the heading message.

## Q
The insert built the list again. It came back with both messages, each with `"code": ""`:
`[{"message":"UIBM T40 translated button","code":"","comment":""},{"message":"UIBM T40 translated heading","code":"","comment":""}]`.
So the business rule "Extract translations from UX Macroponent" runs on a Table API insert and does not trust the value that was sent.

## R: `/now/uibm-tc2/t40`
Both texts show. No console error.

## B
Opens with no repair prompt. Heading 1 > Configure > Label shows "Translatable turned on". The toolbar shows a red badge "Errors (1)": "Buttons need at least one event to work." (Button 1, tag "Functionality"). This is an editor check of 30.1.12; the Button of this page has no event mapping.

## S
The Save button is off while the page has no change. We deleted Button 1, pressed Undo (the button came back) and pressed Save. The error badge did not stop the save.
Differences after the save:
- `sys_ux_macroponent.bundles`: empty -> `[]`. `sys_mod_count` 0 -> 1.
- `sys_ux_screen.event_mappings`: empty -> `[]`. `sys_mod_count` 0 -> 1.
- One new `sys_uib_screen_test_values` row e0d6514e83389310d6401665eeaad3eb with `macroponent` = the page, empty `screen`, `macroponent_config` = `{}` (the row we had sent, with `screen` set, stayed).
- `composition`, `layout`, `required_translations`, `data`, `state_properties`, `internal_event_mappings`: no change at all, not even in the text. No `align` key was added to the Heading.
The page still renders after the save.

## Deviations from the chapter
- Section 18.6.3 says "A generator must write the list itself." For a Table API insert this is not needed: the rule builds the list. (For an update set commit the earlier import tests still say that rules do not run.)
- Section 18.2.1 / question 11 lists what the first Save adds (`preset: null`, `align`, `code`, sorted keys). Here the insert had already sorted the keys and added `code`, our nodes already had `preset: null`, and this save added no `align`.
- New: the Save also writes `sys_ux_screen.event_mappings` = `[]`.


## How it was run (same for the whole batch C-editor2)
- Date 2026-11-27 (about 20:15 to 20:45 Denver). Instance dev435256, user admin, Global scope, UI Builder 30.1.12.
- Records: Table API POST from a classic page tab (`fetch('/api/now/table/<table>')` with `X-UserToken`). The exact bodies are in `records.json` of this folder (one object per record: `table`, `body`). The generator that made them is `tests/uibt/_experience-uibm-tc2/gen.py`.
- Experience: "UIBM T-C Editor 2", path `uibm-tc2`, `sys_ux_app_config` b4abae9e900481da874226be01eee981, `sys_ux_page_registry` 48a3d5ca43b317c94924234a06f31f04 (bodies in `tests/uibt/_experience-uibm-tc2/records.json`). One route per test.
- Each page is a copy of the rows of "UIBM Gen C" (set C): `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values`.
- Route ACL not created (the insert needs an elevated role). Only admin opened the pages.
- I not run (no update set import). F not run.

## Fields the instance changed on insert (same on every page of the batch)
- `sys_ux_macroponent.composition`, `.state_properties`, `.internal_event_mappings` and `sys_ux_screen.event_mappings`: same JSON, but stored again with the keys of every object in alphabetical order and an indent of four spaces.
- `sys_ux_macroponent.required_translations`: built again by the business rule. Each entry got `"code": ""` (key order `message`, `code`, `comment`).
- `sys_ux_screen.sys_domain` = `global`, `sys_domain_path` = `/` (not sent).
- All other sent fields came back as sent. All 61 + 4 POSTs gave HTTP 201 with the sys_id that the body named.

## UI Builder wrote nothing on open
After all B checks, every row of the batch still had `sys_mod_count` = 0 (apart from the two pages that were saved on purpose in UIBT-40 and UIBT-41). No page property row and no test values row was added.
Editor URL: `/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>`.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_screen_type` | `3eb4e4af32c317b42b25e574ba0cd96f` | UIBM T40 Translated text |
| `sys_ux_app_route` | `13401d772ee8ea8cc086e64515b560ab` | UIBM T40 Translated text |
| `sys_ux_macroponent` | `355b03d3fc1de6b5abf00af70bb32406` | UIBM T40 Translated text default |
| `sys_ux_screen` | `9bcb25cef4f32332fbdf7bdfb410df55` | UIBM T40 Translated text default |
| `sys_uib_screen_test_values` | `f88c63d30462a9f9d86b4c9cab6d1198` |  |
