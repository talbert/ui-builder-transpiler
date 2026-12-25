# T12 path A, named global app ("UIBM K12 Named"), result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-24, 23:26 to 23:51 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-k12b/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | The answer's own reads at 23:27. App row: "UIBM Scope Test B GlobalApp", scope `global`, version 0.0.1, source `global`. `itil` = `282bf1fac6112285017366cb5f867469`. No path, ACL `now.uibm-k12b.*` or app config clash. No rebuild. |
| I | PASS | Uploaded by the answer's direct link. Retrieved set `765690a68f9dc22c57958984fd816c22`: Preview "Succeeded", Collisions 0, Total 11, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" (23:31:35). Local set `3681c53a839ddb50d6401665eeaad38c` (complete). `sys_update_set_log`: 13 Info, 0 Error. 11 `sys_update_xml` rows. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. All 11 rows have `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751`. ACL active, read, allow, `admin_overrides` true; one role row, `itil`. |
| R | PASS | H1 "Scope test K12" (x 0, y 52) and primary button "Show message" (136x32, y 106). Two real clicks gave one info `now-alert` "Hello", icon `circle-info-outline`, top centre (x 453, y 68, 550x58, window 1456 wide). A real click on its X removed it. No console error. |
| B | PASS | The answer's editor URL opens with no repair prompt. Tree: Body > Heading 1, Button 1; one client script. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled. Save not pressed. The Events tab of the button was not opened. |
| S | not run | As planned. |
| N | not run | Access of an `itil` user and of a user without `itil`: final impersonation step. |

## The answer's untested points, and what happened
- App version 0.0.1 and source `global` (the answer's best values): both matched, so no rebuild.
- `itil` base-system sys_id: matched.
- One banner on a second press while it shows: confirmed.

## Hand fixes
None.

## Method notes
- The answer's paths point to the generator's folder. I used the same files in this run folder (identical by `diff`) and the tools in `prompt/tools` (same source as the generator's copy).

## Files added by the tester
`readback/`, `result.md`.

## Prompt problems found (none caused a failure)
- The page has no padding: heading and button touch the left edge, and the heading touches the header. Cosmetic.
- The answer's file paths are the generator's absolute paths; a user must change them.
- The app version and `sys_app.source` stay guesses for an app that the user only names. The required pre-flight covers it.
