# UIBT-29: Formula values

Status: **PASS (one finding on LEN)** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: R, B ran (Q too). I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: route 95c2ab0af6d6babbe4789b432aa410a1, screen 66f75af8ce5fc17a46e03a34ec83e8fd (others in records.json).

## Runtime (check R)
`/now/uibm-tb1/t29`, state `name` = "abc", `flag` = true, `items` = [1,2,3]. `CONCAT` works. `IF(flag, ...)` shows "IF says yes", after the toggle "IF says no". `isHidden` with `BINARY` `EQUAL` (flag = true) hides the heading at load and shows it after the toggle. `isHidden` with `UNARY` `NOT` shows the heading at load and hides it after the toggle. The toggle itself is a `UNARY` `NOT` inside a `MAP_CONTAINER` payload. `LEN`: `LEN(items)` gives 3, but `LEN(name)` gives 0 and `LEN("abcd")` gives 0. The path binding `STATE_BINDING ["name","length"]` gives 3. A component that was hidden at load is not in the DOM; a component hidden later stays in the DOM and is not visible. No console error.

## UI Builder (check B)
Opens with no repair prompt. Heading len label: `CONCAT(Len: , LEN(name))`. Heading if label: `IF(flag, IF says yes, IF says no)`. Heading bin > Hide component: `(flag = true)`. Heading un > Hide component: `NOT(flag)`. Open wrote nothing.

## Deviations from the chapter and new facts
- Chapter 4 section 4.3.3 lists `LEN` with "one value" and says the operators were not tested. Result: `LEN` counts the items of an array. For a string it returns 0. For the length of a string use the address path `[..., "length"]`.
- A state parameter with `fieldType`/`valueType` `json` and an array as `initialValue` works.
- The page was first written without the three extra LEN headings, then PATCHed once (Table API).

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-29"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
