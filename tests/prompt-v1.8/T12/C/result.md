# T12 path C, new Fluent app ("UIBM J12 Fluent"), result

Status: **PASS** (I, Q, R, B pass; S not run; N in the final step).
Tester run 2026-11-30, about 14:31 to 14:45 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3. Every `now-sdk` command ran with `-a pdi` (the answer's commands already have it).

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-j12/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | Step 0: no `sys_app` and no `sys_scope` for `x_906694_uibm_j12` or the name "UIBM J12 Fluent". Step 0b: path `uibm-j12` free, ACL `x.906694.uibm-j12.*` free, `itil` one row, UI Builder 30.1.12, company code 906694. |
| I | PASS | `npm install` (exit 0; only the install-scripts warning), `npm run new-scope-id` (scopeId `e5a20ee5a9b218826fc3f32f724c4325`), `npx now-sdk build`: "Build completed successfully", no ERROR line, no delete folder, `check_page.py` on the built records: clean (13 records), 13 files in `dist/app/update`. `npx now-sdk install -a pdi` at 14:35: "Installation completed" (rollback context `6690ab7e83b89b10d6401665eeaad3bd`). No "Duplicate entry" in `syslog`. `sys_metadata` of the scope: 13 rows (9 records, ACL, role row, 2 `sys_module`), as predicted. |
| Q | PASS | The 10 commands of `readback_commands.sh`, then `verify_readback.py ../records.json readback --alias pdi`: RESULT clean, 1 note V02 (role row under the `Acl()` id `381f62cd7e4c475098f01dc808edef14`, role `itil`), as the answer predicts. All 13 rows have `sys_scope` = `sys_package` = the new app `e5a20ee5...` (`x_906694_uibm_j12`). ACL `bc3c5d3f...`: active, admin_overrides, allow, read, ux_route. |
| R | PASS | Heading "Scope test J12" (H1) and button "Say hello". Two clicks: one info banner "Hello", icon `circle-info-outline`, dismiss button, top centre. No console error. |
| B | PASS | Editor opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner (path C): "Different application scope. The page is in UIBM J12 Fluent." with "Edit in original scope"; Save disabled. No SDK or "managed by source" banner. Save not pressed. |
| S | not run | Path C; the banner is recorded above. |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- 13 files / 13 `sys_metadata` rows with 2 `sys_module`: confirmed.
- V02 note for the role row: confirmed.
- Scope banner in the editor with Save off: confirmed.

## Other checks
- `readback_commands.sh`: `-a pdi` on all 10 `now-sdk` lines; no placeholder or invented alias. `now.config.json` came with `scopeId` "RUN_npm_run_new-scope-id", so the order npm install, step 0, new-scope-id, build, install worked as written.
- The scope-taken rename in step 0 proposes `x_906694_uibm_j1_2` (one character cut from `j12`). This looks like a T1 (J1) rename scope and could clash with it in this test set. Not used (scope free). See results-T12.md.
- `node_modules` deleted after the run. Left in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `readback/`, `package-lock.json`, and `now.config.json` with the real scopeId.

## Hand fixes
None.
