# UIBT-28: Data resource events

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type (see records.json), route ce8dad4dd4b1ceb0295894140ec4de43, screen d0b8193450056694014ceee51f15635b, client script a8333fac6a123a4124fc0abf11d310c2 ("UIBM T28 Fetch done").

## Runtime (check R)
`/now/uibm-tb1/t28` shows "Fetch: fetch succeeded". The state starts as "waiting"; the client script on `sn_uxf.DATA_FETCH_SUCCEEDED` of the data resource set it. No console error.

## UI Builder (check B)
Opens with no repair prompt. Data resource "Look Up Records 1" > Events: "Data Fetch Succeeded" > "Execute - Client script: UIBM T28 Fetch done". The client script is listed under Client scripts. Open wrote nothing.

## Deviations from the chapter and new facts
- None. The mapping wrapper inside `data[].eventMappings` is the same eight-key wrapper as on a component.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-28"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
