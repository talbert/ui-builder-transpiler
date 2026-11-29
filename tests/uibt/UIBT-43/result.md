# UIBT-43 Conditional event target

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t43`. State `gated` (number, 0) and `enabled` (boolean, false). Button "Run gated": one `CLIENT_SCRIPT` target (adds 1 to `gated`) with `conditional` = `{"type":"BINARY","operation":{"left":{"type":"STATE_BINDING","binding":{"address":["enabled"]}},"operator":"EQUAL","right":{"type":"JSON_LITERAL","value":true}}}`. Button "Enable": a script sets `enabled` to true.

## R: `/now/uibm-tc2/t43`
"Gated runs: 0" -> two clicks on "Run gated" -> still 0 -> click "Enable" -> click "Run gated" -> 1 -> one more click -> 2. No console error.

## B
"Button gated" > Events: "Button clicked" > "Execute - Client script" > "UIBM T43 Gated count" with the badge "Conditional". Client scripts panel lists both scripts. No repair prompt.

## Deviations from the chapter
None (section 6.10.7).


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
| `sys_ux_screen_type` | `dbff7120e4302c8d5cbad10ee753d45d` | UIBM T43 Conditional target |
| `sys_ux_app_route` | `c75cf3df6d3ecff8e692282783bebe6b` | UIBM T43 Conditional target |
| `sys_ux_macroponent` | `e58fedcd89a333041d747ae57f62c194` | UIBM T43 Conditional target default |
| `sys_ux_screen` | `a9e43bf698227222c60126de2cd4a753` | UIBM T43 Conditional target default |
| `sys_uib_screen_test_values` | `f8ec54e04c59dbde00fd6b05d4fd80b6` |  |
| `sys_ux_client_script` | `9fd57dce25b92b3e6d5284185e23e17a` | UIBM T43 Gated count |
| `sys_ux_client_script` | `c3b471a7ef70e722427c9fc8d4e59503` | UIBM T43 Enable |
