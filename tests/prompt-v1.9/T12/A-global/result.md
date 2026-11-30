# T12 path A, Global ("UIBM H12 Global"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 15:43 to 15:52 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-h12g/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | Read with the global `now-sdk` option at 15:43. `itil` = `282bf1fac6112285017366cb5f867469` (base id). No registry with a path that starts with `uibm-h12`, no ACL with `uibm-h12` in the name, no app config "UIBM H12 ...". So no rebuild. |
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`. Retrieved set `b1c696b5dc70cd509fa55b157b702626`: Preview "Succeeded", Collisions 0, Total 11, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" (15:44). Local set `2180fbf283bc9b10d6401665eeaad306` (application `global`, complete). `sys_update_set_log` 13 rows, all Info. 11 `sys_update_xml` rows (as the answer said). |
| Q | PASS | Ran the commands of the answer's own file `verify_global.txt`, then `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Right application: `sys_metadata` of the 11 sys_ids: all 11 have `sys_scope` = `sys_package` = `global`. |
| R | PASS | `/now/uibm-h12g/home`: H1 "Scope test H12" (y 52) and button "Show message" (secondary). Two clicks: one `now-alert`, status `info`, icon `circle-info-outline`, text "Hello", top centre (x 470, y 68, width 573). No console error. |
| B | PASS | Editor URL of check 6 opens; no repair prompt; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM H12 Global Show hello"; Button 1 Events: "Button clicked > Execute - Client script UIBM H12 Global Show hello" (one handler). No scope banner. Save not pressed (it stayed disabled). |
| S | not run | No natural change. |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- Button label "Show message" (the request gives none): shown.
- One banner on a second click (same notification `id`): confirmed.
- The answer says "Not fully tested: nothing". Nothing failed.

## Other checks
- The answer names the manifest file `uibm_h12_global.manifest.json` and quotes the tool line `manifest: uibm_h12_global.manifest.json`. The file is in the folder.
- Saved command files: `verify_global.txt` has `-a pdi` on all 10 `now-sdk` lines; `verify_urls.txt` uses the real host. No placeholder, no invented alias.
- Session application (`global`) and update set (`0f069bb0...`) were the same before and after.

## Hand fixes
None.

## Files added by the tester
`readback/`.

## Prompt problems found (none caused a failure)
- No default button label (15.1.3 P6, H.3).
- `verify_readback.py` text: `--urls` header says "Read-back commands"; last line cites CHK-002! for the path A log (14.3 and 16 say CHK-001!); by-ACL role read has no `-f` (tools).
- No list URL for "find the local set" in 14.5 (CHK-001!); the answer wrote one, and it worked.
