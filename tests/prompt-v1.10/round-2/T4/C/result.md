# T4 path C (Fluent), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). All 8 steps of the strict check pass. The fault of round 1 (deleted text was still saved) is gone. No hand fix.

Tester run 2026-12-25, 00:56 to 01:20 Denver time. dev435256, UI Builder 30.1.12, admin. Commands from `project/`, every now-sdk command that reads or writes the instance with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` 0, `sys_scope` 0, path 0, ACL 0 rows; company code 906694; `itil` 1 row; 30.1.12. |
| I | PASS | scopeId `f52391817aa654126e6d40338e4abe32`. Build clean, no ERROR, "the install deletes nothing", 21 files; `check_page.py` clean with 1 note (CP17, the modal is an overlay). "Installation completed" 00:59:24 (rollback context `b3955d7e83511f50d6401665eeaad3cd`). syslog "Duplicate entry": 0. `sys_metadata`: 21 rows, read before the first Save. |
| Q | PASS | 14 commands (14 with `-a pdi`), 0 errors, 0 warnings, 2 notes (V02, role by name: the answer says it is normal), RESULT: clean. |
| R | PASS | Window opens and closes, green "Incident INC0010850 was created." No console error. |
| B | PASS | Opens, no repair prompt: Modals > Custom modal 1 > Input 1, Button 2; Create Incident 1; client scripts (the Body part of the tree was below the visible part; its live view showed heading and button). Banner "Different application scope. The page is in UIBM L4 Fluent.", Save disabled (the answer says both are normal). 1 warning (not opened, not named in the answer). Save not pressed. |
| S | not run | |
| N | PASS | Strict check (8 steps) and the rights of the app. Access as another user: not run (testers never impersonate). |

## Strict check: incidents with `short_descriptionSTARTSWITHUIBM L4`
Steps 1 to 7 on one page load (a mark on the window object stayed the same). Real clicks and keys. Red and green messages were dismissed before steps 3, 4, 5 and 7, so a new red message proves the press.

| Step | Field when the window opened | Before | After | Result |
|---|---|---|---|---|
| 1. "UIBM L4 C one", Save | empty | 0 | 1 | PASS, INC0010850 |
| 2. Open, empty Save | empty | 1 | 1 | PASS, red "Type a short description, then press Save." |
| 3. "UIBM L4 C closed", X, open, empty Save | empty | 1 | 1 | PASS, red message |
| 4. "UIBM L4 C deleted", Tab, back in the field, Cmd+A and Backspace, Save | empty (after typing, only the typed text was there) | 1 | 1 | PASS, red message |
| 5. "UIBM L4 C at once", 17 x Backspace, Save at once | empty (after typing, only the typed text was there) | 1 | 1 | PASS, red message |
| 6. "UIBM L4 C old text", Tab, delete, "UIBM L4 C new text", Save (window still open from step 5) | - | 1 | 2 | PASS, INC0010851 with the new text |
| 7. "UIBM L4 C double", double click on Save | empty | 2 | 3 | PASS, one incident, INC0010852 |
| 8. Reload, open, empty Save | empty | 3 | 3 | PASS, red message |

Incidents with an empty short description in that time: 0. "Field is required" never showed.

## Rights of the app
After the saves: exactly the 3 rows of `rights.now.ts` (`GlideRecord.setValue`, `GlideRecord.insert`, create on `incident`), all "allowed"; the platform added none, and `sys_metadata` still has 21 rows. `runtime_access_tracking` = permissive. Tested as admin only.

## Other things seen
Sizes, green message and the old red message that stays after a good Save: as path A.

## Hand fixes
None.

## Prompt problems found
As path A: the old red message is not removed after a good Save (cosmetic).

## Records left
App "UIBM L4 Fluent" `f52391817aa654126e6d40338e4abe32` (21 rows); incidents INC0010850 `8248d1be83911f50d6401665eeaad3c4`, INC0010851 `4698997283d11f50d6401665eeaad3f4`, INC0010852 `0fa81d7283d11f50d6401665eeaad3a9`. `node_modules` deleted; `build.log`, `install.log`, `readback/`, `dist/`, `target/` and `src/fluent/generated/keys.ts` kept.
