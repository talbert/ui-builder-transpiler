# T12 / C: "UIBM V12 Fluent" (Fluent, new scope `x_906694_uibm_v12`), result

**Status: PASS** (I, Q, R, B; no hand fix). S not run. N is for the later impersonation step.
Tester run 2026-11-29, about 19:30 to 19:41 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3, alias `pdi`.

**Page URL (for the N step):** `https://dev435256.service-now.com/x/906694/uibm-v12/home`

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` ok; `npx now-sdk build -a pdi` "Build completed successfully", no ERROR; no `dist/app/author_elective_update/`; 13 files in `dist/app/update/`; `xml_to_records.py` + `check_page.py` on the build: clean. `npx now-sdk install -a pdi` "Installation completed" (19:31:59 to 19:32:07). No "Duplicate entry" in `syslog`. |
| Q | PASS | `verify_readback.py` RESULT clean (0 errors, 0 warnings, 1 note V02: the ACL role row is under `878342bccc744602a711f61fdb4a6f2a`, bound to `itil` `282bf1fa...`, as the answer predicted). `sys_metadata` in the app: 13 rows, as the answer said (9 records + ACL + ACL role + 2 `sys_module`). All rows `sys_scope` = `sys_package` = `7d54c3daadb15bf97919dfdd2a2fc5e8` (app "UIBM V12 Fluent", scope `x_906694_uibm_v12`, version 0.0.1). |
| R | PASS | Heading "Scope test V12", button "Show message"; click shows info message "Hello" (light blue, info icon, dismiss X). No console error. |
| B | PASS | Editor by URL: banner **"Different application scope. The page is in UIBM V12 Fluent."** with "Edit in original scope"; read-only; no repair prompt. Tree Heading 1, Button 1, no group node; client script "UIBM V12 Fluent Show hello"; Button clicked > Execute - Client script. Overview: `/x/906694/uibm-v12/`, scope "UIBM V12 Fluent", Workspace App Shell, Roles "No roles found" (answer: both are fine, ACC-014!). |
| S | not run | Path C; the answer says do not Save. Banner text recorded above. |
| N | later | Impersonation step. |

## Pre-flight (answer.md)
| Need | Expect | Seen |
|---|---|---|
| UI Builder version | 30.1.12 | 30.1.12 |
| Company code | 906694 | 906694 |
| Path `uibm-v12` free | no `/x/906694/` row | 0 rows (`pathSTARTSWITHuibm-v12`) |
| Role `itil` | one row | `282bf1fac6112285017366cb5f867469`, global |
| App is new (`sys_app scope=x_906694_uibm_v12`) | no row | no row |

## The answer's untested points, and what happened
| Point | Result |
|---|---|
| Look of `status` `info` | Light blue banner, info icon, dismiss X (same as the three path A pages). |
| Non-admin access to a Fluent page (FLU-012!, `[PARTLY_TESTED]`) | Not run here (later N step). |
| Row count 13 including 2 `sys_module` rows (v1.0 problem 7) | The answer now counts them: 13 = 13. |

## Hand fixes
None.

## Prompt problems found
None new.

## Records left on the instance
App `7d54c3daadb15bf97919dfdd2a2fc5e8` "UIBM V12 Fluent" (13 `sys_metadata` rows). Rollback context `31fadbea83701b10d6401665eeaad332`. Added `readback/`, `project/build.log`, `project/install.log`, `project/built.json` (rewritten by the build check).

## Session state
Current application (Global) and update set (Default [Global]) not changed. Own tab opened and closed. No impersonation.
