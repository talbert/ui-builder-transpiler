# T4 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 00:31 to 00:39 Denver. dev435256, UI Builder 30.1.12, admin. The header showed "Application scope: Global" and "Update set: Default [Global]" the whole time; this run did not change them.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 17. Commit OK. Local set "UIBM W4 Create" `f420a47283f81b10d6401665eeaad306` state complete, 17 `sys_update_xml` rows, `sys_update_set_log` 19 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback` (read with `--alias pdi`): 0 errors, 0 warnings, 0 notes, RESULT clean. ACL check 4: both ACLs active, `admin_overrides` true, `decision_type` allow, names `now.uibm-w4.*` (read) and `0064fdeaf8a9490ab9fb40c5f8551370` (execute). |
| R | PASS | `/now/uibm-w4/home`: one button "New incident", no console error. The click opens the modal "New incident". Modal body: `input_1` 486x50 px, `button_2` (Save) 486x32 px (getBoundingClientRect). "UIBM W4 test A" + Save: the modal closes, the message "Incident INC0010153 was created." shows (outlined, neutral). INC0010153 has that short description. |
| B | PASS | Editor URL from check 7 opens. No repair prompt. Tree: Body > Button 1; Overlays > Modals > Custom modal 1 > Input 1 (with its slots) and Button 2; no extra group node. 1 warning: "This data broker is not eligible for early evaluation ..." (Performance) on "UIBM W4 Create Incident 1". Save stays disabled. Experience page: Application scope Global, App shell Workspace App Shell, Roles `itil`. Note: the first open hung on "Loading..." for more than 2 minutes; a reload opened it in about 30 s (many testers used the instance at the same time). |
| S | not run | No natural change in the editor. |
| N | PASS | Save with an empty field: red message "Type a short description first.", the modal stays open, no incident (no incident with an empty short description was made today). |

## Pre-flight
1. `itil` = `282bf1fac6112285017366cb5f867469` (as expected, no rebuild).
2. No registry with path `uibm-w4` (no row at all).
3. No broker named "UIBM W4 ..." (`sys_ux_data_broker_transform`).
4. No app config "UIBM W4 ...".
5. UI Builder 30.1.12.
All checks were easy; the instructions were enough.

## The answer's untested guesses, and what happened
- Broker script with `GlideRecord`, `canCreate()` and a test of `insert()`: works (INC0010153).
- `sys_ux_event` rows with the six fields only: import clean, both events fire (open and close).
- Input `label` and `required` values: label "Short description" and a required mark show.
- `VALUE_SET` on blur: a click on Save after typing works; the state is set first.
- Modal closes after `DATA_OP_SUCCEEDED`: yes. `ok: false` from the server was not tested (the browser check stops empty text first).
- `success` message: outlined, neutral, as said.
- Input keeps its text after Save: not checked.
- Check 8 (access by impersonation) and check 10 (S): not run (rule: no impersonation in the shared session).

## Hand fixes
None.

## Prompt problems found
None in this run. The editor URL in check 7 uses the route sys_id (the v1.1 problem T4-2 is fixed in the answer).

## Records made
Retrieved set `0aa12edf5961388a6e3977721c19d3fa`, local set `f420a47283f81b10d6401665eeaad306`, the 17 rows of `records.json` (ids as written), incident INC0010153 ("UIBM W4 test A"). Added `readback/` in this folder.
