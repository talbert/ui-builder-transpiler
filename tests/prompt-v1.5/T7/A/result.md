# T7 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7.)

Tester run 2026-11-30, about 10:13 to 10:19 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice: `wrote records.spliced.json: 30 rows` (the answer said expect 30). `to_update_set.py ... --scope global`: `wrote uibm_y7_workspace.xml: 155364 bytes, 30 rows`, manifest `uibm_y7_workspace.manifest.json`, check: 0 errors, 0 warnings, 85 notes, RESULT clean. Upload, Preview "Succeeded in 1 Second", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 1 Second". Local set `75d42eb683bc5b10d6401665eeaad346` complete. |
| Q | PASS | `sys_update_xml` of the local set: 30 rows. `sys_update_set_log`: 32 rows, all Info. `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-y7.*` (5 min after commit): active, admin_overrides true, allow, read; role row -> `itil` `282bf1fa...`. |
| R | PASS | `/now/uibm-y7/home`: "You don't have any dashboards yet", side navigation Home and List. `/now/uibm-y7/list` > Lists: "UIBM Y7 Incidents" > "UIBM Y7 Active incidents" (206 rows; Number, Short description, Priority, State). Click on INC0010169 "UIBM Y7 test A" opened `/now/uibm-y7/record/incident/a7736afa837c5b10d6401665eeaad395` with the full form. |
| B | PASS | Answer's editor URL: "UIBM Y7 Workspace Record Default" opened in about 30 s, no repair prompt, no scope banner, 2 warnings (same as the source page). Save not pressed. |
| S | not run | No natural change. |
| N | not run | Not asked for T7. |

## Pre-flight
1. 30.1.12. 2. `itil` = `282bf1fac6112285017366cb5f867469` (no sed needed). 3. path `uibm-y7`: one row, in `x_906694_uibm_y7` (T7/C, `/x/906694/` root): no clash. 4 to 7. "UIBM Y7 Workspace", "UIBM Y7 List Config", "UIBM Y7 Incidents", "UIBM Y7 Agents": rows only in the T7/C scope, none in Global: free. 8. Source page: see below.

## The export (source choice and method)
The answer names no fixed page ("a record page you own"). I used the closest customer-owned Fluent `Workspace()` page: the record page that T7/C had just installed, `f40f5432971249ac829d8fc5223f2535` "Record Default" in `x_906694_uibm_y7`. It has no handler client scripts (`sys_ux_client_script` `macroponent=f40f...`: empty), so no second export.

The answer allows "Export > XML" or "a `now-sdk query` of the same row with every field, written into an `<unload>` file". The browser tool cannot save a download, so I read the row with `now-sdk query -a pdi` and wrote `record_page_export.xml` with `tester/json_to_unload.py` (from v1.4). In the browser I fetched the real Export > XML text (`sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=f40f...`, 71,381 characters, 45 fields) and compared the SHA-256 of each field text with the file: all 35 compared fields equal (all page JSON fields, `name`, `category`, `extends`, `sys_id`, `sys_scope`, `sys_package`, `sys_update_name`), none missing. The file is 71,241 bytes.

The answer quotes the row count the tool printed (30) and gives the build steps exactly; both matched.

## The answer's untested guesses and how they came out
- Stock row click of the List page (`[S]`, P51): works (opens the record route of this workspace).
- Record page copy from a `Workspace()` page of the same instance: works, editor opens clean.
- Access of a non-admin `itil` user to the list (audience link): not tested here (final N step).

## Hand fixes
None.

## Prompt problems found
- Minor: CHECKS_AFTER_APPLY writes `--alias <your now-sdk alias>` as text in the answer. It is not a saved command file, so it is not a rule break; `verify_commands.txt` here was written with `pdi`.

## Records and data
30 rows as in `records.spliced.json`. Retrieved set `39628462dda92ce696159fa0f6132a74`, local set `75d42eb683bc5b10d6401665eeaad346`. Registry `0d6ec55be1e54c9f8732d8e9ecaf352f`, record page `71ed96858cae4bcf86fb94d9dac14606`. Incident INC0010169 "UIBM Y7 test A". Files added: `record_page_export.xml`, `records.spliced.json`, `uibm_y7_workspace.xml`, `uibm_y7_workspace.manifest.json`, `verify_commands.txt`, `readback/`, `tester/` (query output and helper).
