# UIBT-20: Components with literal properties

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B, S ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type 7cf9fd14f41c7ce7c8b8e65db367ba24, route e37b33b292415f3996254c71b4c9b0a3, macroponent 79d94fef677589ed0db961b4509637dc, screen 25cab58e813f81b31655bc04e2543327, test values 9ef23100064bd7e7ea3d09cfb7cdc26b (ours) and 60921d4683f49310d6401665eeaad330 (inserted by the Save).

## Runtime (check R)
`/now/uibm-tb1/t20` shows the heading "UIBM T20 literal heading" and the button "T20 Button". The button element has `variant` = `primary` and `size` = `md`. No console error.

## UI Builder (check B)
Opens with no repair prompt. Content tree: Body > Heading 1, Button 1. Button 1 Configure: Label "T20 Button", Variant Primary, Size Medium. The new issues badge (30.1.12) shows 1 error: "Buttons need at least one event to work." (category Functionality). It is a lint message, not a load fault. Open alone wrote nothing.

## Save (check S)
- Save is disabled on a page that was only opened. It became enabled after a component was selected. A click on the X of the issue card is a real edit ("Button 1 issue dismissal edited" in the undo list). I undid it, so the undo list was empty, and then pressed Save.
- Diff after the Save: `sys_ux_macroponent.bundles` empty -> `[]`; `sys_ux_screen.event_mappings` empty -> `[]`; `sys_mod_count` 0 -> 1 on both rows; one new `sys_uib_screen_test_values` row with `macroponent` = the page, empty `screen`, `macroponent_config` = `{}`.
- `composition` stayed byte for byte the same. No `preset` key was added to the 13-key nodes. `layout`, `data`, `state_properties`, `internal_event_mappings`, `required_translations` did not change. The experience rows and the three page properties did not change.
- Runtime after the Save: same result.
## Deviations from the chapter and new facts
- 18.6.3 says the first Save adds `"preset": null` to a node that lacks it. Here it did not (after the undo). Test UIBT-32 shows the rule: the Save rewrites only a node that the editor touched (selected).
- 18.6.2 says the first Save writes `[]` to `data`, `state_properties` and `bundles` and `{}` to `internal_event_mappings`. Confirmed for `bundles`; we had already sent the others. New: the Save also writes `[]` to `sys_ux_screen.event_mappings`.
- 18.6.3 says the first Save adds `"code": ""` to `required_translations`. On this instance the insert already does it (business rule), so the Save changed nothing there.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-20"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
