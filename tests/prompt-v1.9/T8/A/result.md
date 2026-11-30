# T8 path A (update set XML), result

**Status: PASS (with N)** (I, Q, R, B, N pass; S not run)

Tester run 2026-11-30, about 15:44 to 15:50 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Step 2: `splice_record_page.py records.json --export export -o records.spliced.json`: "copied page d01b6448... -> 003ce94c117f4f309f085244700a35d9 (UIBM H8 Workspace Record Default) from plain records; 0 client script row(s)", **"wrote records.spliced.json: 32 rows"**; 67 other sys_ids named. Step 3: **"wrote uibm_h8_workspace.xml: 159743 bytes, 32 rows"**, manifest, check 0 errors, 0 warnings, 85 notes, RESULT clean. The answer said 32 rows with no copied scripts: true. Upload, Preview "Succeeded", Collisions 0, Total 32, 0 preview problems; Commit "Succeeded in 17 Seconds". |
| Q | PASS | Local set `2dd0737683bc9b10d6401665eeaad312` (complete): 32 `sys_update_xml` rows; log 34 rows, all Info. `verify_readback.py records.spliced.json readback --alias pdi`: 18 reads, then 0 errors, 0 warnings, 0 notes, RESULT clean (includes the ACL, action config, assignment, link row, form action, layout, layout item and its link row). |
| R | PASS | `/now/uibm-h8/record/incident/d38febfa837c9b10d6401665eeaad343` (INC0010208 "UIBM H8 test A"): "Save" and "UIBM H8 Ping". Click: info message "Ping". `/now/uibm-h8/list`: "No lists available" (no list menu, as the answer said). |
| B | PASS | Answer's editor URL `.../cb3b0080c3bc4dc680ff3baf0b32fdae/08045bc3563444229f45282408711872/441098b608624436bf748cc3acfa6ba8`: "UIBM H8 Record Default" opened in about 30 s, no repair prompt, 2 warnings. Not saved. |
| S | not run | No natural change. |
| N | PASS | INC0010209 "Other H8 test" in `/now/uibm-h8`: only Save. INC0010208 in the T7/A workspace `/now/uibm-h7`: only Save. INC0010208 in Service Operations Workspace: Save, Create incident task, Assign to me, Resolve; no Ping. INC0010208 in the T8/C workspace `/x/906694/uibm-h8`: exactly one "UIBM H8 Ping" (the T8/C one), so the T8/A button does not leak there. |

## Pre-flight
Read as `npx now-sdk query ... -a pdi` (the answer's list URLs, same queries). UI Builder 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469`; path `uibm-h8`: one row in the T8/C app (an `x_` app, the answer says "no clash"); ACL `now.uibm-h8.*`: empty; app config and action config names: empty; `action_name` `uibm_h8_ping`: one row, scope T8/C app, `experience_restricted` true (the answer says "no clash"); incident layouts: 23 rows, none with our action config. Log: `tester/preflight.log`.

## Record page export (step 1)
The answer's candidate read (`sys_ux_app_route` `route_type=record^nameENDSWITHRecord Default`) works: 44 rows. I chose the T8/C record page `d01b644877c94d3c802590bc6dd616ae` (route "Record Default" in "UIBM H8 Fluent", as the task says). Client script list: empty. Export built from a `now-sdk query -a pdi` read with `tester/json_to_unload.py` (70,891 bytes; no browser download). Tester method, not a hand fix.

## The answer's untested guesses and how they came out
- Path A field lists of `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config` and `sys_ux_form_action_layout` taken from the path C template: import clean, Q clean, button works.
- `use_layout_items_only` = false: Save still shows next to Ping. TRUE.
- `action_attributes` as empty text: works.
- No `listConfigId` (WSP-033): `/list` says "No lists available". TRUE.

## Hand fixes
None.

## Prompt problems found
None that blocks. Small: the check of `to_update_set.py` says only "notes, not errors"; fine.

## Records left
The 32 rows; retrieved set `b6e81b8a2b01c1e204c400160e5224ca`, local set `2dd0737683bc9b10d6401665eeaad312`. Registry `cb3b0080c3bc4dc680ff3baf0b32fdae`, page `003ce94c117f4f309f085244700a35d9`, action config `1e47e8260684466f841fd72172ac62cd`, assignment `f91df75aa8fe42a28aae8db29837f469`. Test incident INC0010208 "UIBM H8 test A" (`d38febfa837c9b10d6401665eeaad343`), made by Table API, not changed. Files added: `export/record_page.xml`, `records.spliced.json`, `uibm_h8_workspace.xml`, `uibm_h8_workspace.manifest.json`, `readback/`, `tester/`. The session's current application and update set were not changed.
