# T7 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 13:28 to 13:37 Denver time. dev435256, UI Builder 30.1.12, admin session in Chrome.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice and write worked on the plain Export > XML file (see below). Upload, Preview: "Succeeded", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 2 Seconds". Local set `9ff15ff283f49b10d6401665eeaad3e4` (complete): 30 `sys_update_xml` rows (the number `to_update_set.py` printed), log 32 rows, all Info. |
| Q | PASS | `verify_readback.py records.spliced.json readback --global --alias pdi` (the answer's A9 alternative; this Mac has a global now-sdk): 15 commands, all with `-a pdi`; second run: 0 errors, 0 warnings, 0 notes, RESULT clean. The ACL role row was read by its ACL. |
| R | PASS | `/now/uibm-n7/list`, tab Lists: category "UIBM N7 Incidents", list "UIBM N7 Active incidents", 223 rows (= active incidents on the instance; 250 in all). Click on INC0010187 "UIBM N7 test A": `/now/uibm-n7/record/incident/cb305ff683b49b10d6401665eeaad3fc` opened in a tab with the full form and Save. Like T7/C, the page first opened on the "My Lists" tab. |
| B | PASS | `/now/builder/ui/edit/experience/51ea91ee70d442d481772fe3f7aadc59/ab088ea612ff4a69bf2a7ec5af6eacea/0161fdab78124a2db90c07eb6a2542aa`: page "UIBM N7 Record Default", Global, no scope banner, no repair prompt, 2 warnings, content tree complete. Open in about 30 s. No Save. |
| S | not run | No natural change. |
| N | not run | Not asked for T7. Access: final N step. |

## Pre-flight (step 1)
I read the same queries with `now-sdk query -a pdi` instead of list URLs (A9 alternative). 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (so step 3 not needed); registry path `uibm-n7`: only the T7/C row under `x_906694_uibm_n7` (no clash, as the answer says); app config "UIBM N7 Workspace" in Global: none (only the T7/C row in its own scope); list menu "UIBM N7 List Config" in Global: none; category "UIBM N7 Incidents": only the T7/C row (other scope); audience "UIBM N7 Audience": none.

## Step 2: the source page
The answer does not name a source page; it says to choose a record page of a workspace you own. I chose the record page that T7/C had just installed: `sys_ux_macroponent` `824486b7c19847beb861ca8af16ca0a6` "Record Default" in "UIBM N7 Fluent" (the answer's route query `route_type=record^nameENDSWITHRecord Default` finds 36 routes on the instance). Its `sys_ux_client_script` list is empty, so no script export.
Export > XML (right-click the column header) on `sys_ux_macroponent_list.do?sysparm_query=sys_id=824486b7c19847beb861ca8af16ca0a6`: the "Export Complete" dialog, then Download. Chrome kept the file as a pending download (71,381 bytes, a complete `<unload>` with one `sys_ux_macroponent`); I copied it to `export/record_page.xml`. This is a browser detail, not a fault of the answer.

## Step 4: splice and write
- `splice_record_page.py records.json --export export -o records.spliced.json`: "copied page 824486b7... -> 45b6a983... (UIBM N7 Record Default) from plain records; 0 client script row(s)", **"wrote records.spliced.json: 30 rows"**. The answer said "n is 30" without scripts: correct. The page names 67 other sys_ids (same instance).
- `to_update_set.py records.spliced.json -o uibm_n7_workspace.xml --name "UIBM N7 Workspace"`: "wrote uibm_n7_workspace.xml: 154978 bytes, 30 rows", manifest written, check 0 errors, 0 warnings, 85 notes, RESULT clean.
- The steps in the answer were complete; I needed nothing that the answer did not give. (In v1.0 this step failed: the tool could not read an Export > XML file.)

## The answer's untested guesses and how they came out
- Three changes from template A.4 (`chrome_tab.newTabMenu` `[]`, `chrome_toolbar.required_translations` with Home and List only, screen `event_mappings` `[]` on all 4 screens): import clean, read back clean, runtime and editor fine. The "+" menu was not opened.
- Audience `api_name` `global.UIBM N7 Audience`: read back as written.
- Same path `uibm-n7` in Global and in `x_906694_uibm_n7`: no clash at import, runtime or editor.

## Prompt problems found
None in this run. Small note: the answer's pre-flight and checks are list URLs with `<instance>`; the tester must fill the host (the request did not give it).

## Records left on the instance
The 30 rows of `records.spliced.json` (registry `51ea91ee70d442d481772fe3f7aadc59`, app config `7097a13f00bb4c518a6fda8bcf5e5dc8`, page `45b6a9836fe74283aaa83d0322f30e3f`). Retrieved set `f4364695cbdd0991644e33a00f92c4d1`, local set `9ff15ff283f49b10d6401665eeaad3e4`. Incident INC0010187 "UIBM N7 test A".
Files added: `export/record_page.xml`, `records.spliced.json`, `uibm_n7_workspace.xml`, `uibm_n7_workspace.manifest.json`, `readback/`, `rb_cmds.txt`.
