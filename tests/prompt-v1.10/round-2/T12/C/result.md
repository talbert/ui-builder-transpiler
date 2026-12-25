# T12 path C, Fluent ("UIBM L12 Fluent"), round 2, result

Status: **PASS** (pre-flight, I, Q, R, B pass; S not run; N not run).
Tester run 2026-12-25, 00:57 to 01:24 Denver. dev435256, admin. SDK 4.14.3.

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-l12/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope, app name, path `uibm-l12` and ACL `x.906694.uibm-l12.*` free; `itil` one row; company code 906694. No rename. |
| I | PASS | `new-scope-id` gave `fc0c70d1c947596ff9e3a9ee63e959f7`. Build: no ERROR line, "the install deletes nothing", 13 files, `check_page.py` RESULT clean. Install 01:01: "Installation completed", rollback context `02065dfe83511f50d6401665eeaad37e`. `syslog` "Duplicate entry": no rows. `sys_metadata` of the app: 13 rows, as the answer says. |
| Q | PASS | 10 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 1 note, RESULT clean. The note is V02 on the role row (`1b6036222883443cad43c92066d2cc1f`, bound to `itil`); the answer says it is normal. |
| R | PASS | `/x/906694/uibm-l12/home` at 01:19, first load: H1 "Scope test L12" at x 16, y 68; button "Show message" at x 16, y 138, 136 x 32, primary. Real clicks show the banner. The banner is one info `now-alert` "Hello", icon `circle-info-outline`, light blue, top centre (x 337, y 68, 396 x 58, window 1070 wide). A second press while it shows: still one banner. A real click on its X removes it (0 left). A real Return key on the button shows it too. No console error. |
| B | PASS | The answer's editor URL opened at the first load (20 s). No repair prompt, no error badge. Tree: Body > Heading 1, Button 1; one client script. Banner "Different application scope. The page is in UIBM L12 Fluent.", Save off, as the answer says. Editor console and Events tab not opened. |
| S | not run | |
| N | not run | Access of a user with and without `itil`: the last step. |

## Commands and the alias
Every command that reaches the instance ran with `-a pdi`. The build line of the answer has no `-a`, and I ran it as written. That is not what the test rules ask (`-a pdi` on every command). The `build` help of SDK 4.14.3 lists no alias option, and its log shows only a local build.

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Method note
For the key test I set the focus on the button with a script in the page and then pressed a real Return key.

## Prompt problems found
None. The branch for a taken scope (`x_906694_uib_l12_2`) was not needed, so it is still not tested.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
App "UIBM L12 Fluent" `fc0c70d1c947596ff9e3a9ee63e959f7` with 13 rows, and the rollback context. No incident touched.

## Files added
In `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `metadata.json`, `readback.sh`, `readback/`, `dist/`, `target/`, `.now/`, `package-lock.json`; `now.config.json` now holds the real scopeId. `node_modules` deleted.
