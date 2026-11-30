# T12 path C, new Fluent app ("UIBM N12 Fluent"), result

Tester run 2026-11-30, about 13:26 to 13:34 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3 (project), admin.

**Status: PASS** (I, Q, R, B pass; S not run, path C; N later by impersonation).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | Step 0: `sys_app` scope `x_906694_uibm_n12` or name "UIBM N12 Fluent": empty; `sys_scope` `x_906694_uibm_n12`: empty. Step 1: no `uibm-n12` path; `itil` exists (`282bf1fa...`); company code 906694. All with `-a pdi`. |
| I | PASS | `npm install` OK; `npx now-sdk build`: "Build completed successfully", `grep ERROR` nothing; no `author_elective_update` folder; `xml_to_records.py` + `check_page.py`: 13 records, RESULT clean; 13 files in `dist/app/update`. `npx now-sdk install -a pdi` (13:26:59 to 13:27:07): "Installation completed", rollback context `7001db7e83b49b10d6401665eeaad399`. No "Duplicate entry" in `syslog`. |
| Q | PASS | `sys_metadata` with `sys_scope=09822e27cba0328c63ed5ef46ea8ed3e`: 13 rows (2 `sys_module`, 2 page properties, 1 each of the rest), all `sys_package` = the new app, as predicted. App `09822e27...` scope `x_906694_uibm_n12`, version 0.0.1. `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the `Acl()` role row `f05e0d2c8bbf414796cfb15ec3f68c56`, as the answer said), RESULT clean. ACL `x.906694.uibm-n12.*` active, read, allow, admin_overrides; role row `itil`. |
| R | PASS | `/x/906694/uibm-n12/home`: heading "Scope test N12", button "Say hello". Click: light blue info banner "Hello", info icon, dismiss X, top centre. Two clicks: one banner. No console error. |
| B | PASS | Editor opens, no repair prompt; tree Body > Heading 1, Button 1. Banner: "Different application scope. The page is in UIBM N12 Fluent." with "Edit in original scope"; Save disabled. Save not pressed. |
| S | not run | Path C. Editor banner recorded above. |
| N | later | For the final impersonation step. |

Page URL for the N step: `https://dev435256.service-now.com/x/906694/uibm-n12/home`

## User steps the answer asks for
Step 0 (free scope, FLU-043) and step 1 reads, build and checks (step 3), install (step 4), checks 1 to 9. All clear. Every `now-sdk` command in the answer has `-a pdi` except `build` (right: build is offline). The tester's `C/readback-cmds.txt` (printed by `verify_readback.py --alias pdi`) has `-a pdi` on every line. No placeholder, no invented alias.

## The answer's untested guesses and how they came out
- 13 rows in the scope (9 `Record()`, ACL + role row, 2 `sys_module`): confirmed.
- `Acl()` role row under `f05e0d2c8bbf414796cfb15ec3f68c56` (V02): confirmed.
- No delete folder: confirmed.
- Scope banner in the editor: shown.
- One banner on a second click: confirmed.
- Scope fallback plan (`x_906694_uibmn12_2`, 18 characters): not needed, the scope was free.

## Hand fixes
None.

## Prompt problems found
None.

## Session state
Current application and update set of admin unchanged (the install does not change them). `node_modules` deleted at the end.

## Records left on the instance
App `09822e27cba0328c63ed5ef46ea8ed3e` (`x_906694_uibm_n12`, 13 rows), rollback context `7001db7e83b49b10d6401665eeaad399`. No incident changed. Added: `readback/`, `readback-cmds.txt`, `project/build.log` (rewritten), `project/install.log`, `project/npm-install.log`.
