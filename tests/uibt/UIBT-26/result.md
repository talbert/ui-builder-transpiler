# UIBT-26: Data resource operation

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type f830c7724a0e0a73a975b9d3e5c951ed, route 0ce2d5f56ed687ea2ad1d58602b98619, macroponent (see records.json), screen 8fcf7ef44d94f5b2a1bb70d5c7d5ce98; one `incident` created by the test: INC0010093, sys_id 58c1110283f49310d6401665eeaad3d5, short_description "UIBM T26 test record".

## Runtime (check R)
`/now/uibm-tb1/t26` shows "T26 records: 0". One click on "Create" (`DATABROKER_OP` `EXECUTE` on Create Record, `EXPLICIT`) created exactly one incident; the heading stayed at 0. One click on "Refresh" (`DATABROKER_OP` `REFRESH` on Look Up Records) gave "T26 records: 1". Network: POST `/api/now/uxf/databroker/exec` 200 and POST `/api/now/graphql` 200. No console error. Nothing was written on page load, and nothing when UI Builder rendered the page (still 1 record at the end).

## UI Builder (check B)
Opens with no repair prompt. Data panel: "Create Record 1" and "Look Up Records 1". Button create: "Button clicked" > "EXECUTE - Data resource: Create Record 1"; the handler form shows Table Incident and Field Values with 1 condition. The issues badge shows 1 warning (category Performance): "This data broker is not eligible for early evaluation with its current configuration...". Open wrote nothing.

## Deviations from the chapter and new facts
- The Create Record entry was written with the three `inputValues` that real rows have (`table` and `templateFields` = "", `useSetDisplayValue` = null), not with empty `inputValues` as chapter 4 section 4.6.3 says ("have no inputs"). Real rows on the instance carry these three keys. The empty form was not tested.
- The `EXECUTE` payload is a `MAP_CONTAINER` with `table`, `templateFields` (an encoded query `field=value`) and `useSetDisplayValue`.
- 18.6.3 advises a refresh on the "Operation succeeded" event of the writing data resource. Confirmed in part: the count does not update by itself after EXECUTE; it needs a REFRESH.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-26"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
