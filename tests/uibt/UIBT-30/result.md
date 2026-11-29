# UIBT-30: Scripted property

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: route a827a806cdb9e4825572ea16734a801f, screen 1e21d2a589ddf8c4cd866111c644daa2, client script b7cd20a8e76eb03c75c450dd1aea6af9 (`type` = `transform`).

## Runtime (check R)
`/now/uibm-tb1/t30` shows "Scripted: WORLD". The label is a `CLIENT_TRANSFORM_SCRIPT` with `scriptSysId` (five-key form, `apiVersion` 2.0.0, `inlineScript` null). No console error.

## UI Builder (check B)
Opens with no repair prompt. Heading 1 > Label shows the script pill with the preview "Scripted: WORLD". A click opens "Use script to define Label" with our `evaluateProperty({api, helpers})` code from the row. The transform script is not listed under Client scripts. Open wrote nothing.

## Deviations from the chapter and new facts
- 18.6.3 says the name of the row is `<elementId>/<property>`. Our row is named "UIBM T30 heading_1/label" (prefix rule of the brief). It ran and opened in the editor, so the name is not a key. What the editor does with the name on a Save was not tested.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-30"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
