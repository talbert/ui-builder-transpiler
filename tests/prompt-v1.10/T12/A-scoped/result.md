# T12 path A, scoped app ("UIBM K12 Scoped"), result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-24, 23:26 to 23:51 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-k12a/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | The answer's own reads at 23:27. App row: "UIBM Scope Test A", scope `x_906694_uibm_a`, version 0.0.1. `itil` = `282bf1fac6112285017366cb5f867469`. No path, ACL `x.906694.uibm-k12a.*` or app config clash. No rebuild. |
| I | PASS | Uploaded by the answer's direct link. Retrieved set `7de548c14a9124a4634637a237370a7f`: Preview "Succeeded", Collisions 0, Total 11, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" (23:31:11). Local set `3071413a839ddb50d6401665eeaad3de` (complete). `sys_update_set_log`: 13 Info, 0 Error. 11 `sys_update_xml` rows. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi --global`: 0 errors, 0 warnings, 0 notes, RESULT clean. All 11 rows have `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c`. ACL active, read, allow, `admin_overrides` true; one role row, `itil`. |
| R | PASS | H1 "Scope test K12" (x 0, y 52) and primary button "Show message" (136x32, y 106). Two real clicks gave one info `now-alert` "Hello", icon `circle-info-outline`, top centre (x 453, y 68, 550x58, window 1456 wide). A real click on its X removed it. No console error. |
| B | PASS | The answer's editor URL opens with no repair prompt. Tree: Body > Heading 1, Button 1; one client script. Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; Save disabled. Save not pressed. The Events tab of the button was not opened. |
| S | not run | As planned. |
| N | not run | Access of an `itil` user and of a user without `itil`: final impersonation step. |

## The answer's untested points, and what happened
- App version 0.0.1 (the answer's best value): matched, so no rebuild.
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
- The app version stays a guess for an app that the user only names. The required pre-flight covers it.
