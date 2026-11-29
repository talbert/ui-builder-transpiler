# UIBT-37 Page-level handlers

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t37`. `sys_ux_macroponent.internal_event_mappings` = `{"MACROPONENT_READY":[<CLIENT_SCRIPT target>]}` (target with no mapping wrapper, same eight keys as a component target). One `sys_ux_client_script` that sets the client state parameter `readyMsg`. A Heading shows "Status: " + `readyMsg` (start value "not run").

## R: `/now/uibm-tc2/t37`
The page shows "Status: UIBM T37 page ready handler ran" right after load. No console error.

## B
Body > Events > "Page event mappings": "Page ready" > "Execute - Client script" > "UIBM T37 On page ready". (The editor also lists an empty "Page error" mapping on every page.) Client scripts panel lists the script. No repair prompt.

## Deviations from the chapter
None (sections 6.10.8 and 18.6.3).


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
| `sys_ux_screen_type` | `cc9a04071cdcce40f207e7c812623ef8` | UIBM T37 Page ready |
| `sys_ux_app_route` | `6217280a5e272aa66e9a73c5c6eebe45` | UIBM T37 Page ready |
| `sys_ux_macroponent` | `e9c230a566814c0b79addf8514c499b5` | UIBM T37 Page ready default |
| `sys_ux_screen` | `14a35086fe1473a16376a9d6f0432708` | UIBM T37 Page ready default |
| `sys_uib_screen_test_values` | `80bfd6a1be455710d1b08cad012e97f6` |  |
| `sys_ux_client_script` | `3bb259497a1e4b22c3c7667c14112d50` | UIBM T37 On page ready |
