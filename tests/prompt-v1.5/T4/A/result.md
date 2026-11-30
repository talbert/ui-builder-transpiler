# T4 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 10:04 to 10:10 Denver. dev435256, UI Builder 30.1.12, admin. The browser session stayed on application scope Global and update set "Default [Global]" the whole time; I did not change them.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload of `uibm_y4_create.xml` made retrieved set `2222060fd88ff9783757b15a0afff546` (state loaded). Preview: "Succeeded in 2 Seconds", Collisions 0, Inserted 17, Total 17, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set `9af2a23a837c5b10d6401665eeaad350` (complete): 17 `sys_update_xml` rows; `sys_update_set_log` 19 rows, all Info, no Error. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` (commands run, then the tool again): 0 errors, 0 warnings, 0 notes, RESULT clean. Check 5: `now.uibm-y4.*` active `read` `ux_route`, broker ACL `2f4aaa40d6fb4b9499ce5c34cc5e8183` active `execute` `ux_data_broker`, both `allow`, `admin_overrides` true; two `sys_security_acl_role` rows, both `itil` (`282bf1fac6112285017366cb5f867469`). |
| R | PASS | `/now/uibm-y4/home` shows "New incident" (126x32). Click opens the modal "New incident": `now-input` 486x50 (inner text box 468x30) with "Short description" and the required mark, Save button 65x32. Typed "UIBM Y4 test A", clicked Save directly (no click outside first): the modal closed and the message "Incident INC0010168 was created." showed (white, outlined). `incident` read-back: INC0010168, "UIBM Y4 test A", created by admin. No console error. |
| B | PASS | Editor URL of check 9 (registry / route sys_id / screen) opened with no repair prompt. Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its own slot nodes end, start, label-end, label-inline, caret, label-start) and Button 2; Body > Button 1. No extra group node. Data resource "UIBM Y4 Create Incident 1", client scripts "UIBM Y4 Create Save" and "Show result". 1 warning: "This data broker is not eligible for early evaluation" (Performance), normal for a mutating broker. Save stayed grey; I did not save. |
| S | not run | No natural change for this test. |
| N | PASS | Empty Save: red message "Type a short description first.", the modal stays open, no incident made (the only "UIBM Y4" incident from this run is INC0010168). |

## Pre-flight (all as the answer expects)
1. `sys_scope` `sn_ui_builder` version `30.1.12`.
2. `itil` = `282bf1fac6112285017366cb5f867469` (same as in the file; no rebuild).
3. to 6. No registry with path `uibm-y4`, no broker `api_name` "global.UIBM Y4 Create Incident", no app config "UIBM Y4 Create", no `sys_ux_event` `UIBM_Y4_OPEN_MODAL` / `UIBM_Y4_CLOSE_MODAL`.
7. All 5 components are there (Button, Input, Custom, Page Template, Workspace App Shell).
All queries with `now-sdk query -a pdi`. Easy to follow.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Data entry of the mutating broker and its `DATA_OP_SUCCEEDED` mapping in A.1/A.3 form, `EXPLICIT` | Works: the message with the number shows and the modal closes. |
| Input `VALUE_SET` on blur is set before Save runs | Works: a direct Save click after typing created the incident. |
| Custom modal node from PV1-T4 | Works: field and Save are visible and sized. |
| `status` `success` = neutral outlined message | Seen: white message with a dark outline. I did not look closely at the icon. |
| `sys_ux_event` rows with only the Section 7.6 fields | Import clean, and both events fire (open and close). |
| Broker does not check the "UIBM Y4" prefix | True by design; not tested further (test-data rule). |
| Save as an `itil`-only user (check 10) | Not run: testers do not impersonate in this rerun. The broker `execute` ACL and the route ACL are in place (Q). |

## Hand fixes
None.

## Prompt problems found
None in this run. Small note: the answer has no saved command file, so CHK-017 (alias in saved files) does not apply; its check 4 tells the user to write the alias.

## Records left on the instance
The 17 rows of `records.json` (sys_ids as written), retrieved set `2222060fd88ff9783757b15a0afff546`, local set `9af2a23a837c5b10d6401665eeaad350`, incident INC0010168 ("UIBM Y4 test A"). Added `readback/` in this folder.
