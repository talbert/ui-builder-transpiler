# T9 path C (Fluent, scope x_906694_uibm_l9), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: theme part pass, access part not run)

Tester run 2026-12-25, 00:57 to 01:24 Denver. dev435256, admin. Project folder `project/`, SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Steps 2 and 3: scope, app name, path and ACL `x.906694.uibm-l9.*` free; `itil` one row; company code 906694; 2 shell theme rows. No rename. |
| I | PASS | `new-scope-id` gave `e76fe2302dcddabbd1a2f5eeeb8ef39f`. Build "completed successfully", no ERROR line, "the install deletes nothing", 14 files, `check_page.py` RESULT clean. Install 01:08: "Installation completed", rollback context `27b7d9fa83911f50d6401665eeaad307`. `syslog` "Duplicate entry": no rows. `sys_metadata` of the app: 14 rows, as the answer says. |
| Q | PASS | 11 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 1 note, RESULT clean. The note is V02 on the ACL role row (`747cfaedbee44c8d9eda75e9162ec229`, role `itil`); the answer says it is normal. `parent_app` empty, `root_macroponent` Portal App Shell. |
| R | PASS | `/x/906694/uibm-l9/home` at 01:15, first load: H1 "Themed page" at x 16, y 72; button "Button" at x 16, y 142, 80 x 32, class `-primary`, background `rgb(0, 121, 107)` = #00796B. Header bar 1070 x 56, `rgb(38, 50, 56)` = #263238, no visible text in it. A real click and a real Return key do nothing, as the answer says. No console error. |
| B | PASS | The answer's editor URL opened at the first load (20 s). No repair prompt. Tree: Body > Heading 1, Button 1. Red badge "1" and the banner "Different application scope. The page is in UIBM L9 Fluent.", Save off, all as the answer says. Editor console not read. |
| S | not run | |
| N | theme part PASS, access part not run | Shell theme rows and shell colors unchanged (table in `../A/result.md`). Access: the last step, alone. |

## Commands and the alias
Every command that reaches the instance ran with `-a pdi`. The build line of the answer has no `-a`, and I ran it as written. That is not what the test rules ask (`-a pdi` on every command). The `build` help of SDK 4.14.3 lists no alias option, and its log shows only a local build.

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Prompt problems found
None. The two problems of round 1 (no edge space, badge not named) are gone.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
App "UIBM L9 Fluent" `e76fe2302dcddabbd1a2f5eeeb8ef39f` with 14 rows, and the rollback context. No incident touched.

## Files added
In `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `metadata.json`, `readback.sh`, `readback/`, `dist/`, `target/`, `.now/`, `package-lock.json`; `now.config.json` now holds the real scopeId. `node_modules` deleted.
