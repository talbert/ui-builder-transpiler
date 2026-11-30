# T9 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N: theme part only).

Tester run 2026-11-30, about 11:41 to 11:49 Denver. dev435256, UI Builder 30.1.12, admin. In `T9/C/project`: `npm install`, `to_fluent.py` (as the steps say), `npx now-sdk build`, `npx now-sdk install -a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `to_fluent.py` wrote the same `.now.ts` as the one in the folder (byte for byte), page checks clean. Build (SDK 4.14.3) "Build completed successfully", no ERROR, no `author_elective_update` folder, 14 files in `dist/app/update`; `xml_to_records.py` + `check_page.py` on the build: 14 records, 0/0/0. Install 11:45:10 to 11:45:22: "Installation completed", rollback context `ceb9ba3283b09b10d6401665eeaad34e`. `syslog` "Duplicate entry" in the last 15 minutes: 0 rows. `sys_metadata` in scope `7bb06751a8344e14957b5992a73351af`: 14 rows (as the answer says). |
| Q | PASS | `verify_commands.txt` (11 commands, each with `-a pdi`), then `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is on the instance as `3c9769fedffc4718be0ec540e6353599`, bound to `itil` `282bf1fac6112285017366cb5f867469`; expected, the answer says so). RESULT clean. Registry `61d7c78463354b309f393d27bc1c2755`: `parent_app` empty, `root_macroponent` `1e3d29d9ff9c321033b2ffffffffffa2`. ACL `d281e19d245446058656b2350d1d6fc1` `x.906694.uibm-m9.*`: active, read, allow, admin_overrides true. |
| R | PASS | `/x/906694/uibm-m9/home`, title "UIBM M9 Themed Home \| UIBM M9 Themed \| ServiceNow" (the first read after 6 s was still empty: shared load; the read at 15 s was full). Heading "Themed page" (1512 x 30). Button "Primary action" (`now-button -primary`) background `rgb(0, 121, 107)`, text white (132 x 32). `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)`. Root `--now-color--primary-1` = `0, 121, 107`. No console error. No Unified Navigation frame, as the answer said. |
| B | PASS (note) | Answer's editor URL. First load: "Loading..." for about 90 s (shared load; other testers had 4 editor tabs open). Second load: opened, no repair prompt; tree Body > Heading 1, Button 1, no extra group node; canvas shows "Themed page" and the teal "Primary action". Linter 1 error (same "Buttons need at least one event" kind as A). Save not pressed. |
| S | not run | No natural change. Editor banner on path C: "Different application scope. The page is in UIBM M9 Fluent." with a button "Edit in original scope"; Save is disabled; "Add content" is greyed. |
| N | PASS (theme part) | Shell theme unchanged (see `results-T9.md` table). Access by impersonation (check 9) is left to the final N step. |

## Pre-flight (all as the answer expects)
Step 0: `sys_app` scope `x_906694_uibm_m9` or name "UIBM M9 Fluent": 0 rows; `sys_scope` `x_906694_uibm_m9`: 0 rows. So both free. Pre-flight reads: `sn_ui_builder` 30.1.12; no registry path `uibm-m9`; `itil` one row; company code 906694. Easy; the table of "what to do" was clear. All commands in the answer carry `-a pdi`.

## Platform shell theme (Coral)
Before (11:42): Coral order 0 and Polaris order 1 in `m2m_app_theme`; `/now/nav/ui/home` `--now-color--primary-1` `0,128,163`, `--now-unified-nav_header--background-color` `3,45,66`. Before the install (11:45): same 2 rows. After the install (11:47): same 2 rows, same 2 values.

## The answer's untested guesses and how they came out
The answer marks nothing as untested. Its defaults:
- G1 on the Portal App Shell with `parent_app: ''` kept through `to_fluent.py` and the build: works; `parent_app` empty on the instance.
- Label "Primary action", `variant` primary, no handler: renders teal; linter flags the missing event (expected).
- "The build writes 14 files" and "14 rows in `sys_metadata`": right.
- "Save may be disabled with a scope banner": right (banner text above).
- The answer says `verify_readback.py` did not run at generation time; it ran clean here.

## Hand fixes
None.

## Prompt problems found
None in this run. `project/README.md` is the unchanged template text: its `<alias>` and `YOUR_ALIAS` appear only in the warning "Never type a placeholder ..."; it is not a saved command file. The saved command files (`verify_commands.txt`) hold `-a pdi`.

## Records left on the instance
App "UIBM M9 Fluent" `7bb06751a8344e14957b5992a73351af` (14 rows), rollback context `ceb9ba3283b09b10d6401665eeaad34e`. No incident changed. The session's current application and update set were not changed. Added `readback/`, `verify_commands.txt`, and build output (`build.log`, `install.log`, `dist/`) in this folder. `node_modules` deleted at the end.

## Read after the results were recorded (gen-notes.md)
The generator lists 9 unclear places. What this run shows about them:
- Note 1 (4.9, 13.2 P96, H.3: no rule that a theme needs a `primary` button): the answer chose `primary` and the colour shows. With the H.3 default (`secondary`) the test would still have the root variable but no teal button to see. The prompt should say it.
- Note 4 (14.3, no method for the G1 check): reading `getComputedStyle(document.documentElement)` on `/now/nav/ui/home` works.
- Note 3 (set A page properties on a Portal App Shell page): the portal header draws and takes the colour.
- Note 7 (A.10 vs 4.9 field forms): A.10's shorter G1 rows installed and read back clean.
- The generator could not run `verify_readback.py`; it ran clean here.
