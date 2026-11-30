# T4 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 01:37 to 01:45 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in a new Chrome tab of my own (closed at the end). The session's current application and update set were Global and "Default [Global]" the whole time. I did not change them. No impersonation.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM X4 Create" `3b89857e241979c67fcae6f6717904ee`: Preview "Succeeded", Collisions 0, Total 17, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `442f20ba83bc1b10d6401665eeaad3ab` (Global, complete): 17 `sys_update_xml` rows; `sys_update_set_log` has 19 rows, all Info, no Error. This is the count the answer gave. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `now.uibm-x4.*` (`59a2bd885d404c1387c4df3385de45b4`): active, `read`, type `ux_route`, `decision_type` allow, role `itil`. Broker ACL `b264ecc7df514693aef4293225be602b`: name = broker sys_id, `execute`, type `ux_data_broker`, role `itil`. Broker `api_name` `global.UIBM X4 Create Incident`, `mutates_server_data` true. |
| R | PASS | `/now/uibm-x4/home` shows the button "New incident". Click: modal "New incident" with "Short description *" and "Save". Sizes (getBoundingClientRect through the shadow roots): `input_1` 486x50 (inner input 468x30), `button_2` 486x32 (inner Save 65x32). Typed "UIBM X4 test A", clicked Save: the modal closed and the message "Incident INC0010158 was created." showed (outlined, not green). The table has INC0010158, "UIBM X4 test A", created by admin at 01:41 Denver. Console: one exception at 01:41:35 from `uxab/shell-bundle.jsdbx` ("Cannot set properties of null (setting 'textContent')"); it is in the shell bundle, not in the page scripts, and the page worked. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen) opened with no repair prompt. Tree: Body with Button 1 "New incident"; Overlays > Modals > Custom modal 1 > Input 1 (its own slots end, start, label-end, label-inline, caret, label-start) and Button 2. No extra group node named after a child. Data resource "UIBM X4 Create Incident 1", client scripts "UIBM X4 Create Save" and "UIBM X4 Create Show result". Issues badge: 1 warning, "This data broker is not eligible for early evaluation ..." (Performance) on the broker resource; this is the notice DATA-016 expects for an `EXPLICIT` resource. Save stayed off. Note: the first open stayed a blank white page for about 90 s (many testers were loading the editor at the same time); a reload opened it in under 30 s. I did not press Save. |
| S | not run | No natural editor change for this test. |
| N | PASS | Save with an empty field: the red message "Type a short description first." showed and the modal stayed open. Read of `incident` created today with short description starting "UIBM X4" or empty: only INC0010158 (and later INC0010164 from path C). The empty Save made no incident. |

## Pre-flight (all read-only, `now-sdk query -a pdi`)
1. `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file; APPLY_STEPS step 0 not needed).
2. `sn_ui_builder` version 30.1.12.
3. `sys_ux_page_registry` path `uibm-x4`: no row.
4. `sys_ux_data_broker` `api_name` `global.UIBM X4 Create Incident`: no row.
5. `sys_ux_app_config` "UIBM X4 Create": no row.
6. `sys_ux_event` `UIBM_X4_OPEN_MODAL`, `UIBM_X4_CLOSE_MODAL`: no row.
7. Components Button, Input, Custom: 3 rows.
All as the answer expected. The instructions were enough.

## The answer's untested guesses, and how they came out
- Input node with `label` (`TRANSLATION_LITERAL`) and `required` (`JSON_LITERAL` true): works. The label shows with the required mark.
- `NOW_INPUT#VALUE_SET` fires on blur: a click on Save after typing blurred the field first, and the state was set before the Save script ran. Works.
- Success message `status` `success`: neutral outlined box, not green. As the answer said.
- Modal closes on every `DATA_OP_SUCCEEDED`, also on `ok: false`: not tested (the broker never answered `ok: false` here; the empty case stops in the client script).
- No handler for a failed data operation: not tested (no failure happened).
- Non-admin `itil` write (DATA-028) and the `canvas_user` "Access Denied" check (CHECKS step 9): not run, because testers may not impersonate. The final impersonation step of the plan does not cover T4.
- `sys_ux_event` rows with `event_name`, `label`, `description`, `props` `[]`, `required_translations` `[]`, `schema_version`: import clean, read back clean, and both events fire (the modal opens and closes).
- Custom modal `9c2e3b0978b3250ef3081204f151026a` with `overrides.layout.version` 3.1.0: renders its children.
- "Open the modal again: the field keeps the last text": not checked.

## Hand fixes
None.

## Prompt problems found
None that changed the result. Small points:
- CHECKS step 9 (impersonation) cannot be done by a tester in a shared admin session; this is a test-plan limit, not a prompt error (Section 14.3).
- The answer does not name the editor warning "not eligible for early evaluation" that an `EXPLICIT` writing broker gives in UI Builder. DATA-016 covers it for read resources; Section 14.3 (editor check) could say that this warning is expected for a writing broker too.

## Records left on the instance
The 17 rows of `records.json` (ids as written), retrieved set `3b89857e241979c67fcae6f6717904ee`, local set `442f20ba83bc1b10d6401665eeaad3ab`, incident INC0010158 (`698f203e83bc1b10d6401665eeaad3e1`, "UIBM X4 test A"). Added in this folder: `readback/`.
