# T12 path A, named global app ("UIBM J12 Named"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 14:31 to 14:45 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-j12b/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | The app row exists (checked with `now-sdk query sys_app -a pdi` at 14:31, before the import at about 14:33): "UIBM Scope Test B GlobalApp", scope `global`, version 0.0.1, source `global`. So no rebuild was needed. `itil` = base id. Path `uibm-j12b`, ACL `now.uibm-j12b.*` and the app config name are free. UI Builder 30.1.12. |
| I | PASS | Preview: Collisions 0, 0 preview problems. Commit OK. Retrieved set `a93319e20f4000f661c40c3b9dfd4521` (application = the app); local set `b95067fa83b89b10d6401665eeaad39c` (application `e50fc91a...`, complete). Log 13 rows, all Info. 11 `sys_update_xml` rows. |
| Q | PASS | `verify_readback.py --global --alias pdi` after `readback_commands_global.sh`: RESULT clean, 0 notes. Answer check 5 (`sys_metadata` with the app and the 11 sys_ids): all 11 rows have `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` (right application). ACL `02fe2d6f...`: active, admin_overrides, allow, read, ux_route; one role row `itil`. |
| R | PASS | Heading "Scope test J12" (H1) and button "Say hello" (97x32). Two clicks: one info banner "Hello", icon `circle-info-outline`, dismiss button, top centre. No console error. |
| B | PASS | Editor opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled. Save not pressed. |
| S | not run | No natural change (and the session application must not change). |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- `application_version` 0.0.1 and `unique_name` source `global` (assumed, with a required pre-flight): both matched; rows read back as written.
- Run-time refusal of a user with no `itil` (`[PARTLY_TESTED]`): for the N step.
- UI Builder lists the experience under the app (ID-026): the editor banner names the app, as predicted.

## Other checks
- The answer names the manifest file and quotes the tool line `manifest: uibm_j12_named.manifest.json`; the file is in the folder.
- `readback_commands_global.sh`: `-a pdi` on all 10 lines; no placeholder or invented alias. URL file uses the real host.
- Session application and update set unchanged.

## Hand fixes
None.

## Files added by the tester
`readback/`.
