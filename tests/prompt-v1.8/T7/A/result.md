# T7 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7)

Tester run 2026-11-30, about 14:30 to 14:41 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice and writer worked. Upload, Preview: "Succeeded in 2 Seconds", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 2 Seconds". Local set `d3f0a73283f89b10d6401665eeaad3ed` (complete): 30 `sys_update_xml` rows (the number `to_update_set.py` printed), log 32 rows, all Info (answer: "2 rows more"). |
| Q | PASS | `verify_readback.py records.spliced.json readback --global --alias pdi`: printed 15 commands, all with `-a pdi`; after the reads: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-j7/list`, tab "Lists": "UIBM J7 Incidents" > "UIBM J7 Active incidents"; list "UIBM J7 Incidents - UIBM J7 Active incidents" (236), columns Number, Short description, Priority, State. Click on INC0010199 opened `/now/uibm-j7/record/incident/ee3f1ffe83789b10d6401665eeaad399` with the full form and Save. |
| B | PASS | Editor URL of the answer opened "UIBM J7 Workspace Record Default", Global, no repair prompt, 2 warnings (same as the source page). Not saved. |
| S | not run | No natural change. |
| N | not run | Not asked for T7. |

## Pre-flight
No global `now-sdk` on this Mac, so I ran the answer's `now-sdk` reads with `npx now-sdk ... -a pdi` from the T7/C project (same commands). 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (no sed needed); path `uibm-j7`: only the T7/C row in `x_906694_uibm_j7` (no clash, the answer says so); ACL `now.uibm-j7.*`: empty; app config, list menu, category in Global: empty; audience "UIBM J7 Agents": only the T7/C row (other scope), no Global row.

## Record page export (WSP-032)
The answer does not name a source page; it says to pick a customer-owned workspace record page. I chose the record page that T7/C had just installed: `sys_ux_macroponent` `0089e5dd4baf4fdaa0f9aa738ddc0403` (record route `986f2740...`, screen `ee49b8a3...`, app config `8d1f7f78...`, scope "UIBM J7 Fluent"). Its `sys_ux_client_script` list is empty.
Rule of this run: no browser Export > XML. I built `record_page_export.xml` (70,891 bytes) from a `now-sdk query sys_ux_macroponent -a pdi` read of that row (all page JSON fields plus `name`, `category`, `extends`, `sys_scope`, `sys_package`, `sys_update_name`, `sys_class_name`) with `tester/json_to_unload.py` (the helper of v1.4 to v1.6). This is a tester method, not a hand fix.
- `splice_record_page.py records.json --export record_page_export.xml -o records.spliced.json`: "copied page 0089e5dd... -> f04ddf13... (UIBM J7 Workspace Record Default) from plain records; 0 client script row(s)", **"wrote records.spliced.json: 30 rows"**; 67 other sys_ids named.
- `to_update_set.py`: **"wrote uibm_j7_workspace.xml: 155485 bytes, 30 rows"**, manifest written, 0 errors, 0 warnings, 85 notes, RESULT clean.
- The answer said "it should be 30, plus 1 per client script row": correct (30). The build steps were complete.

## The answer's untested guesses and how they came out
- `chrome_tab` with an empty `newTabMenu`: imports and the workspace opens; no error seen.
- Audience with role `itil` only: the admin sees the list.

## Hand fixes
None.

## Prompt problems found
- Small: the answer gives `now-sdk` reads only for a global `now-sdk` (A9 not answered). Running them with `npx` from any Fluent project also works; the answer could say so (Section 14.1).
- The list page opened on "My Lists" (another tester's list); one click on "Lists" was needed. Not a fault of the output.

## Records left
The 30 rows, retrieved set `12f3ea9badfe74b3542ac280fa60cf4b`, local set `d3f0a73283f89b10d6401665eeaad3ed`. Registry `4ed299d4f9244ef191d533313e4125fe`, page `f04ddf1383554ae79184d59c6038dcd7`. Files added: `record_page_export.xml`, `records.spliced.json`, `uibm_j7_workspace.xml`, `uibm_j7_workspace.manifest.json`, `readback/`, `tester/`.
