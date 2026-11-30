# T12 path A, named global app ("UIBM H12 Named"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 15:43 to 15:52 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-h12b/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | The app row exists: `now-sdk query sys_app -a pdi` at 15:43, before the import at about 15:45: "UIBM Scope Test B GlobalApp", scope `global`, version 0.0.1, source `global`. So no rebuild (step 3 not needed). `itil` = base id. Path `uibm-h12b`, ACL `now.uibm-h12b.*` and app config name free. UI Builder 30.1.12. |
| I | PASS | Retrieved set `94ee5e97f502926bd708a66d76edd651` (application = the app): Preview "Succeeded", Collisions 0, Total 11, 0 preview problems. Commit "Succeeded" (15:45). Local set `d9a0b33683bc9b10d6401665eeaad380` (application `e50fc91a...`, complete). Log 13 rows, all Info. 11 `sys_update_xml` rows. |
| Q | PASS | The answer has no saved command file; I ran `verify_readback.py ... --global --alias pdi` (the option the answer names in check 3), ran the printed `now-sdk -a pdi` reads, then the tool again: RESULT clean, 0 notes. Right application: all 11 rows have `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751`. |
| R | PASS | `/now/uibm-h12b/home`: H1 "Scope test H12" and button "Say hello" (97x32). Two clicks: one info `now-alert` "Hello", icon `circle-info-outline`, top centre (470, 68, 573 wide). No console error. |
| B | PASS | Editor opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled. Save not pressed. |
| S | not run | No natural change (and the session application must not change). |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- `application_version` 0.0.1 and `unique_name` source `global` (assumed, with a required pre-flight): both matched; rows read back as written.
- `itil` base id: matched.
- Scope banner in the editor ("Different application scope ... Edit in original scope" or "Private application scope"): the first form shows.
- Refusal of a user without `itil`: for the N step.

## Other checks
- The answer names the manifest file `uibm_h12_named.manifest.json` ("from the `manifest:` line") but does not quote the line itself (minor). The file is in the folder.
- No saved command file in this run (the URL list and the `now-sdk -a pdi` options are inside `answer.md`). All `now-sdk` lines in the answer have `-a pdi`; URLs use the real host.
- Session application and update set unchanged.

## Hand fixes
None.

## Files added by the tester
`readback/`.

## Prompt problems found (none caused a failure)
- No default for an unknown `sys_app.version` and `sys_app.source`, and no `sed` line for `source` (The default, 1.2, CHK-002!, 8.3, ID-019). 0.0.1 and `global` were right.
- No default button label (15.1.3 P6).
- No rule when `verify_readback.py` cannot run in the generator's session (14.4, CHK-017): no saved command file.
- 10.2 ("partly tested" refusal) vs 0.3 (access proved in a named global app).
- Name check for a named global app: is a row in plain Global a clash? (15.3)
