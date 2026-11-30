# T12 path A, Global ("UIBM J12 Global"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 14:31 to 14:45 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi` (global `now-sdk`).

Page URL (for the N step): https://dev435256.service-now.com/now/uibm-j12g/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | 0.1 version 30.1.12; 0.2 `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild); 0.3 path `uibm-j12g` free; 0.4 ACL `now.uibm-j12g.*` free; 0.5 app config name free. |
| I | PASS | Upload, Preview: Collisions 0, Total 11, 0 rows in `sys_update_preview_problem`. Commit OK. Retrieved set `8abb63ae3093dc7c798f53a2f854dc31`; local set `c01027f683b89b10d6401665eeaad385` (application `global`, complete). `sys_update_set_log`: 13 rows, all Info. `sys_update_xml`: 11 rows (as the answer says). |
| Q | PASS | `verify_readback.py ... --global --alias pdi` after the 10 commands of `readback_commands.txt`: 0 errors, 0 warnings, 0 notes, RESULT clean. All rows `sys_scope` = `sys_package` = `global`. ACL `e2c0df36...`: active, admin_overrides, allow, read, ux_route; one role row `itil`. |
| R | PASS | Heading "Scope test J12" (H1, 1512x30) and button "Show message". Two clicks: one `now-alert`, status `info`, icon `circle-info-outline`, text "Hello", dismiss button, at the top centre (x 470, y 68, width 573). No console error. |
| B | PASS | Editor URL of the answer (registry / route / screen sys_ids) opens; no repair prompt; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM J12 Global Show hello" listed; no scope banner. Save not pressed. Only the "Did you know? responsive" tip shows (not touched). |
| S | not run | No natural change. |
| N | later | Final impersonation step (`itil` only user and `canvas_user` only user). |

## The answer's untested guesses, and what happened
- Base-system `itil` sys_id: matched; no rebuild.
- Path and ACL name free: yes.
- Second click gives one banner (same `id`): confirmed.
- Button label "Show message" (the request gives none): shows as written.

## Other checks
- The answer names the manifest file `uibm_j12_global.manifest.json` (the tool's `manifest:` file); the file is in the folder. The answer quotes only the tool's `wrote ...` line, not the `manifest:` line itself (minor).
- `readback_commands.txt`: `-a pdi` on all 10 `now-sdk` lines; no placeholder, no invented alias. `readback_urls.txt`: real host `dev435256.service-now.com`.
- Session: current application `global` and update set `0f069bb0...` were the same before and after.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. See `../../results-T12.md`.

## Files added by the tester
`readback/` (the read-back JSON files).
