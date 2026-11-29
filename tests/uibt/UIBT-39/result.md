# UIBT-39 Client script include

**Status: PASS (Global case only)**

Letters run: Q, B, R. I not run. The two-scope case of question 28 was not run (batch list: Global only).

## What was built
Route `t39`. A `sys_ux_client_script_include` row "UIBM T39 Utils" (`api_name` `global.UIBM T39 Utils`, `access` `package_private`, `script_api_version` `2.0.0`) whose `include` function returns `{shout}`. A `sys_ux_client_script` with `includes` = the include sys_id; its code calls `imports['global.UIBM T39 Utils']()` and sets the state `msg`. A Button runs the script.

## R: `/now/uibm-tc2/t39`
"Result: none" -> click "Call include" -> "Result: INCLUDE WORKS!". No console error.

## Q
`api_name` came back as sent (`global.UIBM T39 Utils`, with spaces). `includes` came back as sent.

## B
Button 1 > Events: "Button clicked" > "Execute - Client script" > "UIBM T39 Use include". The script dialog ("Edit client script") has the tab "Client script includes" and lists "UIBM T39 Utils".

## Deviations from the chapter
None (section 6.7.3). An api name with spaces works as an `imports[...]` key. Question 28 stays open.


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
| `sys_ux_client_script_include` | `5008765757855809da1844c2761e948c` | UIBM T39 Utils |
| `sys_ux_screen_type` | `c34a488a81ad9e412c03a250458505c0` | UIBM T39 Include |
| `sys_ux_app_route` | `c32fd952eeda4c646350fb0234631edc` | UIBM T39 Include |
| `sys_ux_macroponent` | `efee661bafe99ae4b0ff5e343af9b85c` | UIBM T39 Include default |
| `sys_ux_screen` | `f0299236e2a74758d114056451cc3e9c` | UIBM T39 Include default |
| `sys_uib_screen_test_values` | `4ccdb4721659a277fee41dac495203a2` |  |
| `sys_ux_client_script` | `9bb31a9b46d08a42801dd64494a60ffb` | UIBM T39 Use include |
