# T12 path C, Fluent ("UIBM K12 Fluent"), result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-24, 23:26 to 23:51 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.
SDK 4.14.3 (project).

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-k12/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | Before `new-scope-id`: scope and name free (`sys_app` and `sys_scope` empty), path `uibm-k12` and ACL `x.906694.uibm-k12.*` free, one `itil` row, company code 906694. Output in `project/preflight.log`. |
| I | PASS | `npm install`, `new-scope-id` (`063072cbb8cd322106bd6a10cc50a580`), build: no ERROR line, no DELETE, 13 files, `check_page.py` clean. `install -a pdi` at 23:29:11: "Installation completed", rollback context `200109f2839ddb50d6401665eeaad344`. `syslog` "Duplicate entry" for this app: empty. |
| Q | PASS | `sys_metadata` of the app: 13 rows, as the answer said, all with `sys_package` = the app. `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note V02 (role row under the `Acl()` sys_id `364cc528049f4ef2b0b9b67d4117c702`, bound to `itil`), as predicted. |
| R | PASS | H1 "Scope test K12" (x 0, y 52) and primary button "Show message" (136x32, y 106). Two real clicks gave one info `now-alert` "Hello", icon `circle-info-outline`, top centre (x 453, y 68, 550x58, window 1456 wide). A real click on its X removed it. No console error. |
| B | PASS | The answer's editor URL opens with no repair prompt. Tree: Body > Heading 1, Button 1; one client script. Banner "Different application scope. The page is in UIBM K12 Fluent."; Save disabled, not pressed. The Events tab of the button was not opened. |
| S | not run | Path C. |
| N | not run | Final impersonation step. |

## The answer's untested points, and what happened
- "Your build gives the same count" (13): confirmed.
- The branch for a taken scope was not needed.

## Hand fixes
None.

## Files added by the tester
`result.md`; in `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `rb_cmds.txt`, `readback/`, `dist/`, `target/`, `.now/`, `package-lock.json`, `src/fluent/generated/keys.ts`, and the `scopeId`. `node_modules` deleted.

## Prompt problems found (none caused a failure)
- The page has no padding (cosmetic), as on path A.
- The answer's file paths are the generator's absolute paths.
