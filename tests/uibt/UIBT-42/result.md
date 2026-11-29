# UIBT-42 Responsive layout

**Status: PASS**

Letters run: Q, B, R at two widths. I not run.

## What was built
Route `t42`. `form_factors` = `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}`. `layout.default`: flex with `flex-direction` `row` and two Headings. `layout.queries[0]`: `queryId` `custom_ff_1`, flex with `flex-direction` `column` and the same two items. The label of the first Heading is a `CLIENT_RESPONSIVE_QUERY`: default "UIBM T42 wide value", `custom_ff_1` "UIBM T42 narrow value".

## R: `/now/uibm-tc2/t42`
- Width 1800 px: both headings in one row (x 0 and x 218, same y); parent `flex-direction` `row`; text "UIBM T42 wide value".
- Width 606 px (real tab viewport) and width 500 px (same-origin iframe): headings stacked (y 52 and y 106); parent `flex-direction` `column`; text "UIBM T42 narrow value".
- So both the layout query and the property query switch at the 640 px form factor.

## About the resize tool
The first `resize_window` call (520 x 800) seemed to do nothing: `innerWidth` stayed 1800. Some minutes later the same tab was 606 x 657, and later calls could not make it wide again. Other tabs stayed 1800 wide. We used the narrow tab for the 606 px check, then closed it. The 500 px check used an iframe. Setting a CSS width of 500 px on the page host elements in a wide window did not switch the layout, so that trick proves nothing about `"reference":"macroponent"`.

## B
Opens with no repair prompt. Tree: Body > Heading a, Heading b. Stage (1304 px): one row. Heading a > Label shows "UIBM T42 wide value" with a breakpoint icon. The breakpoint menu lists: "Default (Primary) 1281px and up", "Medium (1280px) 1280px and below", "Custom (640px) 640px and below", "Small (500px) 500px and below". So `custom_ff_1` shows as "Custom (640px)".

## Deviations from the chapter
None (sections 18.6.2, 4.3.5, 4.12.4). New facts: the editor names two built-in breakpoints, Medium 1280 px and Small 500 px. We did not prove that these are `now_medium` and `now_small`.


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
| `sys_ux_screen_type` | `57eb71fb7dbe78ba228643c6ae9d46ab` | UIBM T42 Responsive |
| `sys_ux_app_route` | `bdc92edf55ca9970d8d214e0f090b464` | UIBM T42 Responsive |
| `sys_ux_macroponent` | `72797ab10bc00b4981fde9c27ecd82f2` | UIBM T42 Responsive default |
| `sys_ux_screen` | `cf37982abdc7addb93fe409e5313a876` | UIBM T42 Responsive default |
| `sys_uib_screen_test_values` | `9f9a743cb22aea6e05b9fa44fc4e5d11` |  |
