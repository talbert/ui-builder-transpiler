# T7 path A (update set XML), result

Tester run 2026-11-29, about 10:38 to 10:50 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | **FAIL** | The answer's user step 2 cannot be done as written: an Export > XML file is not read by `fill_inputs.py`. Hand fix needed (see below). After the hand fix: preview 0 problems, commit OK, 30 rows, `sys_update_set_log` 32 Info rows, 0 errors. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, RESULT clean (30 rows). |
| R | PASS | Workspace opens, list shows active incidents, row click opens the record page with the form. |
| B | PASS | Experience page: Global, Workspace App Shell, Roles `itil`. Record page opens in the editor, no repair prompt, 2 warnings (same as the source page). The first open took about 90 s of "Loading..."; the second open about 40 s. |
| S | not run | S ran on T9/A for path A. |
| N | not run | not asked for T7. |

## User steps required by the answer
1. Pre-flight: version 30.1.12; no Global `uibm-p7` registry (the T7/C row in `x_906694_uibm_p7` exists); `itil` = `282bf1fac6112285017366cb5f867469`. Easy.
2. `fill_inputs.py --itil <id>`: easy, instructions enough.
3. Record page export (the answer's default: the record page of T7/C "UIBM P7 Fluent", a customer-owned `Workspace()` page): screen query found `c84841a22f6048ad81f8aa96e50ea084`. The answer says "context menu Export > XML". That export (`sys_ux_macroponent_list.do?UNL&...`, checked in the browser: `<unload><sys_ux_macroponent action="INSERT_OR_UPDATE">...`) is a plain record file. The tester made the same file from a `now-sdk query` read (`record-page-export.xml` in this folder; helper `tester/json_to_unload.py`), because the browser tool could not hand back 71 KB.
   `python3 -I fill_inputs.py --itil ... --record-page-export record-page-export.xml` printed `# 0 records` and `found 0 page rows in the export; pass --record-page-sys-id` and stopped. **The instructions were not enough**: `fill_inputs.py` calls `prompt/tools/xml_to_records.py`, which reads only `sys_update_xml` rows (update set format). Getting an update set export of the page would need the page in an update set, which means changing the current update set.

## Hand fixes needed
1. Wrap the exported record in one `sys_update_xml` row (`tester/unload_to_us.py`), then run `fill_inputs.py` on that file. It copied the page under `5cad2d4032544739aaf98b959cf44906`, listed 91 other sys_ids it names, and rebuilt `uibm-p7.xml` (30 rows).
2. The answer says the check "must end with RESULT: clean". It ended **RESULT: errors** (11 errors, 14 warnings, 27 notes). All findings are in the copied stock page: 9 x P11 "flat styles map" (LAY-001!), 1 x P13 (LAY-006!), 1 x P24 SCR-001! "client script 42016290641e0210f877c81ba0271c7c is not in the given script rows" (that id is not a `sys_ux_client_script` row; it is named in `propertyValues.initiallyCollapsed.script` of the stock page and the page works). The script's own STOP test for page client scripts did not catch this form. I imported anyway to learn more; the page works, so these are false positives of the checker on a real `Workspace()` page.

## What I saw
- Import: retrieved set "UIBM P7 Workspace" loaded; Preview "Succeeded", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 2 Seconds"; local set complete; 30 `sys_update_xml` rows; log 32 rows, all Info.
- `sys_security_acl` `now.uibm-p7.*` read back as written (active, admin_overrides, allow; role `itil`).
- Runtime `/now/uibm-p7/home`: "You don't have any dashboards yet"; Home and List. List > Lists > "UIBM P7 Active incidents": 139 rows (one more active incident was made by another tester meanwhile). Click on INC0010104 opened `/now/uibm-p7/record/incident/77fdfe56833c5710d6401665eeaad342` with the full form; no console error. Later (after other runs) the home tab title read "Dashboard not found" once; not followed up.
- Same `path` `uibm-p7` in Global and in `x_906694_uibm_p7`: no clash at import, at runtime or in UI Builder.

## sys_ids created
All rows of `records.json` (30, ids as written), plus:
| What | sys_id |
|---|---|
| sys_remote_update_set | `d08d8100b2086ce967ac8c8402f4cd0e` |
| sys_update_set (local) | `00b1ed268330d710d6401665eeaad35c` |
| registry / app config / record page | `423a705e15d04037a3ad1b4413f28075` / `8758493d0c244878b75ce247405387ea` / `5cad2d4032544739aaf98b959cf44906` |

## Files changed in this folder
`records.json` and `uibm-p7.xml` were rewritten by `fill_inputs.py` (that is the answer's design). Added: `record-page-export.xml` (Export > XML form), `tester/` (helpers).
