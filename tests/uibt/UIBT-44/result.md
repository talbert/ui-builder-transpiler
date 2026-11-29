# UIBT-44 Controller and preset

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t44`. `sys_ux_macroponent.data` holds one Form controller: `definition` = `{"id":"029f04e053610110ac9bddeeff7b1294","type":"CONTROLLER"}`, `elementId` `record`, `preset` = `{"id":"c22a5b134fb2351043475c11b1ce0ba8"}`, `readEvaluationMode` `EAGER`, `dependencies` `{}`, 12 `inputValues` as literals (`inputTable` "incident", `inputSysId` 9d385017c611228701d22104cc95c371 = INC0000002, `isMappedToAppShell` false, `shouldSuppressGlobalEvents` true; the rest empty strings or false). The input set copies a real page ("CMDB Lite default").
Components: a plain Heading; a Heading with `propertyValues` = `{}` and `preset` = `{"controllerElementId":"record","disabledEventTargetIds":[],"id":"e61aa04af8f8f7b18abc73e3f61ab4e8"}` (preset "Record title"); a Heading bound to `DATA_OUTPUT_BINDING` `["record","inputs","inputTable"]`.

## R: `/now/uibm-tc2/t44`
The page shows "UIBM T44 Controller and preset", then "Network file shares access issue" (the preset heading: the primary header value of INC0000002 is its short description), then "Input table: incident". No console error.

## B
Data resources panel lists "Form Controller". "Record title" > panel shows "Preset used: Record title", "Controller: Form Controller"; Label is the pill `record ... displayValue (Network file...)`, and the preset values are locked with an edit icon. No repair prompt.

## Deviations from the chapter
None (sections 8.4.4, 8.5.4, 4.4.8). A controller works with literal inputs and no route parameters. A controller gives its inputs back under `inputs`.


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
| `sys_ux_screen_type` | `613eff923142c4925941572453751cad` | UIBM T44 Controller and preset |
| `sys_ux_app_route` | `0989cc56aeeeb1a90a3a4426648ffc42` | UIBM T44 Controller and preset |
| `sys_ux_macroponent` | `99f8638d492e57b5c60eb4d4b243b453` | UIBM T44 Controller and preset default |
| `sys_ux_screen` | `75199ae1648a7460c36463f87f16ae4f` | UIBM T44 Controller and preset default |
| `sys_uib_screen_test_values` | `5675c079d2afe738f27eca8d70a0d01d` |  |
