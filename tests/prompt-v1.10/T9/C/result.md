# T9 path C (Fluent), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: theme part pass, access part not run)

Tester run 2026-12-24, 23:13 to 23:28 Denver. dev435256, admin. Project folder `project/`, SDK 4.14.3 (from `package.json`).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Steps 2 and 3: `sys_app` and `sys_scope` for `x_906694_uibm_k9` / "UIBM K9 Fluent" empty; path `uibm-k9` empty; ACL `x.906694.uibm-k9.*` empty; `itil` found; 2 shell theme rows. No rename. |
| I | PASS | `npm install`; `npm run new-scope-id` gave `16996b69b3846d4b742e9381963374d1`; build "completed successfully", no ERROR line, "the install deletes nothing", 14 files, `check_page.py` RESULT clean. Install at 23:24: "Installation completed", rollback context `bedfb8fa835ddb50d6401665eeaad3ce`. `syslog` "Duplicate entry": no rows. `sys_metadata` in the app: 14 rows, as the answer says. |
| Q | PASS | 11 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 1 note, RESULT clean. The note is V02 on the ACL role row (`35538f8ac51c4213be9754c25bcc28af`, role `itil` `282bf1fa...`); the answer says it is normal. Registry `parent_app` empty, `root_macroponent` Portal App Shell. |
| R | PASS (note) | `/x/906694/uibm-k9/home` at 23:26: H1 "Themed page"; one button "Button" (80 x 32, class `-primary`), background `rgb(0, 121, 107)` = #00796B. Header bar 1456 x 56, background `rgb(38, 50, 56)` = #263238. A real click does nothing, as the answer says. No console error. Page shown within 10 s of the first load. Note: heading and button touch the left edge of the window (x 0, no padding). |
| B | PASS (note) | The answer's editor URL opened at the first load (20 s). No repair prompt. Tree: Body > Heading 1, Button 1. Banner "Different application scope. The page is in UIBM K9 Fluent.", Save off, as the answer says. Red error badge "1" on the same page content as T9/A, where it reads "Buttons need at least one event to work."; I did not open the badge here. The answer does not warn about it. |
| S | not run | |
| N | theme part PASS, access part not run | Shell theme rows and shell colors the same after the install (table in `../A/result.md`). Step 8 (users with and without `itil`) needs impersonation; PLAN.md does not list T9 for the final N step. |

## Commands and the alias
Every `now-sdk` command of the answer that reaches the instance has `-a pdi`. The build line has none (it works offline). I added `-a pdi` to it, as the test rules say.

## Hand fixes
None. I corrected the path to `prompt/tools` for this folder, as the answer tells the user to do.

## Prompt problems found
The same two as in `../A/result.md` (error badge not mentioned; no page padding). None made a letter fail.

## sys_ids created
App "UIBM K9 Fluent" `16996b69b3846d4b742e9381963374d1` with 14 rows, and the rollback context. No incident changed.

## Files added
In `project/`: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback_commands.sh`; `now.config.json` now holds the real scopeId. `node_modules` deleted.
