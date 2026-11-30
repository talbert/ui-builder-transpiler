# T12 / C ("UIBM X12 Fluent", new Fluent app `x_906694_uibm_x12`, path C): result

**Status: PASS** (I, Q, R, B pass; S not run (path C); N later by impersonation)

Tester run 2026-11-30, about 01:48 to 01:57 Denver. dev435256, UI Builder 30.1.12. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3) in `project/`.

Page URL (for the later N step): `https://dev435256.service-now.com/x/906694/uibm-x12/home`

## Pre-flight (01:48, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | scope / app name free (`sys_app`, `sys_scope`) | 0 rows each: free |
| 2 | company code | 906694 |
| 3 | path `uibm-x12` free | free |
| 4 | role `itil` | exists, `282bf1fac6112285017366cb5f867469` |
| 5 | UI Builder version | 30.1.12 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` exit 0. Build: "Build completed successfully", no `ERROR` in `build-tester.log`, no `author_elective_update` folder, 13 files in `dist/app/update`; `xml_to_records.py` + `check_page.py` on the build: clean. Install 01:49: "Installation completed", rollback context `db4134f683fc1b10d6401665eeaad3c5`, app `455d115a9441700a3b93a73b819b7c9e` version 0.0.1. `syslog` "Duplicate entry" last 15 min: 0 rows. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (role row under sys_id `29f94da6f0e344e88d7ab4219eca7065`, bound to `itil` `282bf1fa...`), RESULT clean, as the answer said. `sys_metadata` with `sys_scope` = the app: **13** rows (11 + 2 `sys_module`), all `sys_scope` = `sys_package` = `455d115a...` (right application), as predicted. ACL `x.906694.uibm-x12.*` active, read, `ux_route`, admin_overrides true, allow. |
| R | PASS | Heading "Scope test X12", button "Show message". Click: light blue "Hello" banner, info icon, dismiss X, top centre. Second click: one banner. No console error. |
| B | PASS | Editor URL of the answer opens with no repair prompt. Banner: "Different application scope. The page is in UIBM X12 Fluent." with "Edit in original scope"; Save disabled. Tree: Heading 1, Button 1, no extra group node; client script "UIBM X12 Show hello". Save not pressed. |
| S | not run | Path C; the editor banner is as recorded under B. |
| N | later | Final N step. |

## The answer's untested guesses and how they came out
- 13 `sys_metadata` rows (with 2 `sys_module`): correct.
- `Acl()` binds `itil` by name; role row under its own id (V02): correct.
- Access by a non-admin user (`[PARTLY_TESTED]`, FLU-012!): left for the N step.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
App `455d115a9441700a3b93a73b819b7c9e` "UIBM X12 Fluent" (13 rows), rollback context `db4134f683fc1b10d6401665eeaad3c5`. Added in `project/`: `npm-install-tester.log`, `build-tester.log`, `install.log`; `dist/built-records.json` rewritten by the build check; `readback/` in this folder. No incident read or changed.
