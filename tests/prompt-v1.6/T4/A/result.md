# T4 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 11:40 to 11:48 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in a new Chrome tab of my own (closed at the end). The session's current application and update set were Global and "Default [Global]" the whole time; I did not change them. No impersonation.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Preview: Succeeded, 0 rows in `sys_update_preview_problem`, Collisions 0, Total 18. Commit: "Succeeded in 1 Second". Local set "UIBM M4 Create" `6ff8f67a83709b10d6401665eeaad317`, state complete, 18 `sys_update_xml` rows, `sys_update_set_log` 20 rows, all Info (no Error, no "Duplicate entry"). |
| Q | PASS | `readback_commands.sh` run as written (with `-a pdi`), then `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `now.uibm-m4.*` (`bbe60008...`): active, read, `ux_route`, admin_overrides true, decision_type allow, role `itil`. Broker ACL `9f1be599...`: active, execute, `ux_data_broker`, role `itil`. |
| R | PASS | `/now/uibm-m4/home`: heading "UIBM M4 Create" and button "New incident". Click: modal "New incident" with "Short description" (`now-input` 486x50) and Save (`now-button` host 486x32). Typed "UIBM M4 test A", Save: the modal closed and the message "Incident INC0010176 was created." showed. `now-sdk query incident` shows INC0010176, "UIBM M4 test A", created by admin. Console: two errors from the platform `shell-bundle.jsdbx` ("Cannot set properties of null (setting 'textContent')"), not from the page scripts; see note 1. |
| B | PASS | Editor URL of check 7, read-only. The first open stayed on "Loading..." for more than 2.5 minutes (many testers had UI Builder open at the same time); after one reload it opened in about 30 s. No repair prompt. Tree: Overlays > Modals > Custom modal 1 > Input 1 (its slot nodes) and Button 2; Body > Heading 1, Button 1. No extra group node. Data resource "UIBM M4 Create incident 1", 3 client scripts. 1 warning: "This data broker is not eligible for early evaluation ..." (Performance), normal for an explicit mutating broker. Save off. I did not press Save. |
| S | not run | No natural change. |
| N | PASS | Empty Save: red message "Type a short description first, then click outside the field and press Save."; the modal stays open. No incident with an empty short description was made today. |

## Pre-flight (step 0, all read-only, all `-a pdi`)
1. UI Builder version 30.1.12.
2. `itil` = `282bf1fac6112285017366cb5f867469` (as written; no rebuild).
3. No `uibm-m4` registry row.
4. No broker `api_name` "global.UIBM M4 Create incident".
5. No app config "UIBM M4 Create" in Global.
6. No page events `UIBM_M4_OPEN_MODAL` / `UIBM_M4_CLOSE_MODAL`.
7. The 4 components exist (Heading, Button, Input, Custom).
All steps were clear and easy.

## Saved command files
`readback_commands.sh`: every command has `-a pdi`. No placeholder, no invented alias.

## The answer's untested guesses, and how they came out
- Broker script with `GlideRecord` plus `canCreate()`: works for admin (INC0010176). Not tested as an `itil`-only user (no impersonation in this rerun).
- `DATA_OP_FAILED` mapping and the red failure message: not triggered, still untested.
- Input `VALUE_SET` on blur, then a direct Save click: works (the state was set before the Save script).
- Modal closes after `DATA_OP_SUCCEEDED`: yes.
- Old text in the Input on the next open: not checked.
- `success` message: neutral, outlined (as the answer said).

## Hand fixes
None.

## Notes
1. The two console errors come from the platform header bundle (`shell-bundle.jsdbx` through `ui-core-analytics-bundle.jsdbx`), at 11:44:14 and 11:44:18, around the Save. The header's update set pill was red at that time. The page itself worked. The path C page in the same tab gave no console error. The answer says "No console error"; I do not count these as a page fault.
2. Save size: 486x32 is the `now-button` host box (as in v1.4; v1.5 gave the inner button 65x32). Not 0x0.

## Prompt problems found
- Minor, Section 14 (CHECKS_AFTER_APPLY, run time): "No console error" does not say how to treat errors from the platform shell bundles (`shell-bundle`, `ui-core-analytics-bundle`). Suggest: judge only errors from the page's own scripts and components.
- Not a prompt problem: the first editor open can hang on "Loading..." under load; one reload helps. Could be one line in 14.3/14.4.

## Records made
The 18 rows of `records.json` (ids as written). Retrieved set `b99cfe505f81d6c15efaf83fb94d8029`, local set `6ff8f67a83709b10d6401665eeaad317`. Incident INC0010176 ("UIBM M4 test A"). Added `readback/` in this folder.
