# T12 path C, new Fluent app ("UIBM M12 Fluent"): result

**Status: PASS** (I, Q, R, B pass; S not run, path C; N later by the final step). No hand fix.

Tester run 2026-11-30, about 11:49 to 11:58 Denver. dev435256, UI Builder 30.1.12, admin, SDK 4.14.3. The session's current application (Global) and update set (Default [Global]) were the same before and after.

## Pre-flight (as the answer says, all with `-a pdi`)
| Check | Result |
|---|---|
| `sys_app` scope `x_906694_uibm_m12` or name "UIBM M12 Fluent" | none: free |
| `sys_scope` `x_906694_uibm_m12` | none: free |
| path `uibm-m12` | free |
| `itil` | `282bf1fac6112285017366cb5f867469` (global) |
| company code | 906694 |
| UI Builder version | 30.1.12 |

## Apply (in `project/`)
`npm install`; `npx now-sdk build` ("Build completed successfully", `grep ERROR build.log` empty); no `dist/app/author_elective_update/`; `xml_to_records.py` + `check_page.py` on the build: 13 records, clean; `npx now-sdk install -a pdi` at about 11:51: "Installation completed", rollback context `301b76ba83b09b10d6401665eeaad38a`. The answer's own `npx now-sdk build` has no `-a` (build does not need one); the install line has `-a pdi`.

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Install clean. `syslog` "Duplicate entry" in the last 15 min: empty. `sys_metadata` in scope `e6e85597801f7184fb1b9a8983376ee8`: **13** rows (9 `Record()` rows, ACL, ACL role, 2 `sys_module`), as the answer predicted |
| Q | PASS | `verify_readback.py` (commands of `readback-commands.txt`, all with `-a pdi`): 0 errors, 0 warnings, 1 note V02 (role row `55413887f11d466cb6065783967eec9e` bound to `itil` by name), as the answer predicted. ACL `1afb2cc0067f42fbbcb195a22addc909` `x.906694.uibm-m12.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: registry, app config, page, ACL and role row have `sys_scope` = `sys_package` = `e6e85597801f7184fb1b9a8983376ee8` (the new app) |
| R | PASS | `/x/906694/uibm-m12/home`: heading "Scope test M12", button "Show message" (outlined; inner button 138x32). Click: light blue info banner "Hello", info icon, X, top centre. No console error |
| B | PASS | Opens with no repair prompt; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM M12 Fluent Show hello". Banner: "Different application scope. The page is in UIBM M12 Fluent." with "Edit in original scope"; Save disabled. As the answer said. Not saved |
| S | not run | Path C (the answer says skip). Editor banner text recorded above |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/x/906694/uibm-m12/home`

## Answer's untested guesses and how they came out
- `Acl()` makes the role row under its own sys_id `55413887f11d466cb6065783967eec9e`: confirmed, the row exists under that id.
- 13 rows with 2 `sys_module`: confirmed.
- Scope banner and disabled Save in the editor: confirmed.
- Access by impersonation: N step.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Saved command file `readback-commands.txt` uses `-a pdi` on every `now-sdk` line (no placeholder, no invented alias; better than v1.5, where C invented `pdi-y12`). No default button label (15.1 P6, P13).

## Records left
App `e6e85597801f7184fb1b9a8983376ee8` (`x_906694_uibm_m12`, 13 rows), rollback context `301b76ba83b09b10d6401665eeaad38a`. No incident changed. Added `readback/`, `project/install.log`; `project/build.log` and `project/dist/` were rewritten by the build. `project/node_modules` deleted after the run.
