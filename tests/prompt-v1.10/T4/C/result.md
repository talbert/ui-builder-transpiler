# T4 path C (Fluent), result

**Status: PARTIAL.** Pre-flight, I, Q, R, B pass, and the strict 4-step check of PLAN.md passes. **N fails** on the answer's own check 6, second case, in the same way as path A: deleted text is still saved. No hand fix.

Tester run 2026-12-24, 23:07 to 23:31 Denver time. dev435256, UI Builder 30.1.12, admin. Commands from `project/`, every now-sdk command that reads or writes the instance with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` 0, `sys_scope` 0, path 0, ACL 0 rows; company code 906694; 3 components. `itil` and 30.1.12 were read in the T3 and T4/A pre-flights a moment before, not again here. |
| I | PASS | scopeId `6d0cce984c6fb6c4873aac8d21029aa7`. Build clean, no ERROR, no deletes, 21 files; `check_page.py` clean with 1 note (CP17, the modal is an overlay). "Installation completed" 23:12:19 (rollback context `901d347a831ddb50d6401665eeaad38d`). syslog "Duplicate entry": 0. `sys_metadata`: 21 rows. |
| Q | PASS | 14 commands (14 with `-a pdi`), 0 errors, 0 warnings, 2 notes (V02, role by name: the answer says it is normal), RESULT: clean. |
| R | PASS (note) | Same sizes as path A; "Incident INC0010841 was created."; modal closes. Success message has no success color. No console error. |
| B | PASS (note) | Opens, no repair prompt, tree as path A, 1 warning (not opened). Banner "Different application scope. The page is in UIBM K4 Fluent." (the answer says it is normal). Save not pressed. |
| S | not run | |
| N | **FAIL** | Strict 4 steps, double click and app rights pass; **deleted text fails**. Access as another user: not run (testers never impersonate). |

## Counts of incidents (`short_descriptionSTARTSWITHUIBM K4`; 3 are from path A)

| Step | Field when the modal opened | Before | After | Result |
|---|---|---|---|---|
| 1. "UIBM K4 C first", Save | empty | 3 | 4 | PASS, INC0010841 |
| 2. Same page load, open, empty Save | empty | 4 | 4 | PASS, red message |
| 3. Type "UIBM K4 C closed", X, open, empty Save | empty | 4 | 4 | PASS, new red message |
| Extra. Type "UIBM K4 C deleted", click outside, delete the text, click outside, Save | empty | 4 | **5** | **FAIL, INC0010842 "UIBM K4 C deleted"**, although the field said "Field is required" |
| 4. Reload, open, empty Save | empty | 5 | 5 | PASS, red message |
| Extra. "UIBM K4 double C", double click on Save | empty | 5 | 6 | PASS, one incident (INC0010843) |

## Cause of the failure
As path A (events read there): a `required` Input that the user empties sends `INVALID_SET` and `INPUT`, but no `VALUE_SET`, so the state keeps the old text. The fault is in the **prompt** (Section 7.6, P43, STATE-006!). See `../A/result.md`.

## Rights of the app (check 9)
After the saves: exactly the 3 rows of `rights.now.ts` (`GlideRecord.setValue`, `GlideRecord.insert`, create on `incident`), all "allowed"; the platform added none. `runtime_access_tracking` = permissive. So the "create on `incident`" guess of the answer was enough here. Tested as admin only.

## Other things seen
The success color and the page padding: as path A.

## Hand fixes
None.

## Records left
App "UIBM K4 Fluent" `6d0cce984c6fb6c4873aac8d21029aa7` (21 rows); incidents INC0010841, INC0010842, INC0010843. `node_modules` deleted; `build.log`, `install.log`, `readback/`, `dist/` and `src/fluent/generated/keys.ts` kept.
