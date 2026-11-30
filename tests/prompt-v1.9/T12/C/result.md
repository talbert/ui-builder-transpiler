# T12 path C, Fluent ("UIBM H12 Fluent"), result

Status: **PASS** (I, Q, R, B pass; S not run, path C; N in the final step).
Tester run 2026-11-30, about 15:43 to 15:52 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3 (project). Every `now-sdk` command ran with `-a pdi` (the answer already had it on every instance command).

Page URL (for the N step): https://dev435256.service-now.com/x/906694/uibm-h12/home

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | Step 0 (15:46, before `new-scope-id`): `sys_app` scope/name query empty, `sys_scope` query empty: scope and name free. Path `uibm-h12` free, ACL `x.906694.uibm-h12.*` free, `itil` one row. Company code 906694, UI Builder 30.1.12 (read at 15:43). Output in `project/preflight.log`. |
| I | PASS | `npm install`, `npm run new-scope-id` (scopeId `efbf318097ba4778204d7a0cc7383d67`), `npx now-sdk build`: "Build completed successfully"; `grep -n ERROR build.log`: no line; 13 files in `dist/app/update/`; no `author_elective_update` folder; `xml_to_records.py` + `check_page.py` on the built rows: 13 records, clean. `npx now-sdk install -a pdi` (15:46): "Installation completed", rollback context `19e0f77683bc9b10d6401665eeaad331`. `syslog` "Duplicate entry" in the last 15 minutes: empty. |
| Q | PASS | `sys_metadata` with `sys_scope` = the new app: 13 rows (2 `sys_module`, 2 `sys_ux_page_property`, 1 each of the other 9 tables), all with `sys_package` = the app, as the answer predicted. ACL `7b32f635...`: active, read, admin_overrides true, advanced false, decision_type allow, type `ux_route`. `verify_readback.py records.json .../C/readback --alias pdi` (printed reads run, then the tool again): RESULT clean, 1 note V02 (the role row is under the `Acl()` sys_id `5804213dde53401ba1f7419209b33e2d`, bound to `itil` `282bf1fa...`), as the answer predicted. Right application: `x_906694_uibm_h12` (`efbf3180...`). |
| R | PASS | `/x/906694/uibm-h12/home`: H1 "Scope test H12" and button "Show message" (primary, 136x32). Two clicks: one info `now-alert` "Hello", icon `circle-info-outline`, top centre (470, 68, 573 wide). No console error. |
| B | PASS | Editor URL opens; no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM H12 Fluent." with "Edit in original scope"; Save disabled. Save not pressed. |
| S | not run | Path C; the editor banner is the one above. |
| N | later | Final impersonation step. |

## The answer's untested guesses, and what happened
- Row count 13 from a build the generator deleted ("your build gives the same count"): 13 in `dist/app/update/` and 13 `sys_metadata` rows.
- V02 role row under `Acl()`'s own sys_id: confirmed (new sys_id each install).
- Editor banner "Edit in original scope" or "Private application scope": the first form shows.
- The `_2` rename branch (`x_906694_uib_h12_2`, "UIBM H12 Fluent 2") was not needed: the scope was free.
- Access by a user without `itil`: for the N step.

## Other checks
- Every instance `now-sdk` line of the answer has `-a pdi`; no placeholder, no invented alias. No separate command file was saved (the commands are in `answer.md`).
- The delivered project had the `scopeId` placeholder `RUN_npm_run_new-scope-id` and no `node_modules`, `dist`, `keys.ts` or lock file, as the answer said.
- Session application and update set unchanged.

## Hand fixes
None.

## Files added by the tester
`readback/`; in `project/`: `preflight.log`, `build.log`, `install.log`, `npm-install.log`, `rb_cmds.txt`, `rb.sh`, `dist/`, `package-lock.json`, `src/fluent/generated/keys.ts`, `target/` (the install package zip, made by `now-sdk install`), and the `scopeId` written by `npm run new-scope-id`. `node_modules` deleted at the end.

## Prompt problems found (none caused a failure)
- App name equal to the experience title: the rename rule forbids it, the first name is not covered (FLU-043, 0.2, 14.2, 15.3).
- No rule when `verify_readback.py` cannot run in the generator's session (14.4, CHK-017, 15.4): no saved command file.
- Say next to the count 13 that `sys_module` rows are `sys_metadata` rows (14.4).
- No ready `sed` command for the scope rename (14.2); the answer wrote one.
- No default button label (15.1.3 P6, H.3).
- Better than v1.8: the `_2` branch keeps the number (`x_906694_uib_h12_2`).
