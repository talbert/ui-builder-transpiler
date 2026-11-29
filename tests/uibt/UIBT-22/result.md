# UIBT-22: Client state parameter and state binding

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type c5196a74aa52a3c1a7d8e9f5e30c5d86, route 1ab7f27cf6c1c02315bb65b29454d365, macroponent 477a8acd7867af29d208b7d40fecab88, screen 97adfb34150218635475461f24e139a2, test values 22d0fbb6afde31ea8757f038d1508267.

## Runtime (check R)
`/now/uibm-tb1/t22` shows "hello state" (a plain `STATE_BINDING` on `label`) and "Count: 5" (`CONCAT` with a number state). No console error.

## UI Builder (check B)
Opens with no repair prompt. Tree: Body > Heading 1, Heading 2. The dialog "Edit client state parameters" lists `message` (String, "hello state") and `count` (Number, 5). Open wrote nothing.

## Deviations from the chapter and new facts
- None. The seven-key `state_properties` entry of 18.6.3 works for `string` and `number`.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-22"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
