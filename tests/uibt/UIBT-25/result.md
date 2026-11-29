# UIBT-25: Platform data resource, eager

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type c6ebac9b48d9b2f739521b8540d79af9, route 771f917cc63cfaeeeff1bbf0d5a8fa89, macroponent 63d7e2ad4f73d97dff09f3f1169dbd01, screen 59badf240c2138b98681e39e0e14296b, test values ba7861fdc5572e3c8fb1ef485435583a.

## Runtime (check R)
`/now/uibm-tb1/t25` shows "Rows: 3", "First (index number): INC0010092" and "First (index string): INC0010092". So `DATA_OUTPUT_BINDING` reads `[id,"results","length"]` and `[id,"results",0,"number","displayValue"]`; the index works as the number `0` and as the string `"0"`. No console error.

## UI Builder (check B)
Opens with no repair prompt. The canvas shows the three headings with live data. Data panel: "Look Up Records 1" (COMPOSITE, id `look_up_records_1`, Immediately (eager), Table Incident, return fields Number and Short description, order by Updated desc, results (3)). Heading 1 label shows the formula `CONCAT(Rows: , @look_up_records_1...)`. Open wrote nothing.

## Deviations from the chapter and new facts
- None. The data entry of 18.6.3 works as printed. New fact: a field of a result row is read with the path `results/<index>/<field>/displayValue`.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-25"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
