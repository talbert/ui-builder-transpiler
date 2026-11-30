# T12 path C, Fluent ("UIBM W12 Fluent"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final impersonation step). No hand fix.

Tester run 2026-11-30, about 00:39 to 00:48 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3.

**Page URL (for the N step): `https://dev435256.service-now.com/x/906694/uibm-w12/home`**

## Pre-flight (all read-only, `now-sdk query -a pdi`, 00:39)

| # | Check | Read | Match |
|---|---|---|---|
| 1 | company code | `906694` | yes |
| 2 | role `itil` | one row, `282bf1fac6112285017366cb5f867469`, Global | yes |
| 3 | path `uibm-w12` free | 0 rows | yes |
| 4 | app `x_906694_uibm_w12` / "UIBM W12 Fluent" free | 0 rows | yes |
| 5 | experience name free | 0 rows | yes |
| 6 | UI Builder version | 30.1.12 | yes |

## Apply (in `C/project`, 00:40)
`npm install` (only `install-scripts` warnings for fsevents), `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty. No `dist/app/author_elective_update/` folder. 13 files in `dist/app/update`. `xml_to_records.py` + `check_page.py dist/built-records.json`: RESULT clean, 0/0/0. `npx now-sdk install -a pdi` (00:40:37 to 00:40:45): "Installation completed", rollback context `6a91a432833c1b10d6401665eeaad384`. No `--force`, no new scope id.

## Letters

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build and install clean. `syslog` "Duplicate entry" in the last 15 minutes: 0 rows. |
| Q | PASS | `sys_metadata` with `sys_scope=57df44aabeb07992d7603e19f6de94ce`: **13** rows, as the answer predicted. `verify_readback.py`: RESULT clean, 1 note V02 (role row on the instance under `546b6222346a4b2c86075b445255faca`, bound to `282bf1fa...` = `itil`), as predicted. App config, registry, page and ACL all `sys_scope` = `sys_package` = `57df44aabeb07992d7603e19f6de94ce` (app "UIBM W12 Fluent", `x_906694_uibm_w12`, version 0.0.1). ACL `x.906694.uibm-w12.*`: active, admin_overrides, advanced false, allow, `ux_route`, read. |
| R | PASS | Heading "Scope test W12", button "Say hello". Click: light blue info banner "Hello" with icon and dismiss X. No console error. |
| B | PASS | Editor opened the page directly. No repair prompt. Banner text: **"Different application scope. The page is in UIBM W12 Fluent."** with an "Edit in original scope" button; Save disabled. Tree: Heading 1, Button 1, no extra group node; client script "UIBM W12 Show hello". |
| S | not run | Path C; the answer says do not Save. Banner recorded above. |
| N | later | Final impersonation step. |

## The answer's untested points, and what happened

- Row count 13 (11 page rows incl. ACL and role row + 2 `sys_module`): correct.
- The build's role row value is replaced by the target's `itil` at install (FLU-042): yes, role row bound to `282bf1fac6112285017366cb5f867469`.
- Pre-flight 4 (app name and scope free), the answer's own addition: useful and correct (0 rows before, 1 app after with the project's `scopeId`).
- The editor banner "Different application scope ..." and disabled Save: as predicted.

## Hand fixes
None.

## Prompt problems found
None new.

## Session and browser
Current application (`global`) and update set (`0f069bb055b703102ca070799200e85d`) unchanged. One own tab, closed. No impersonation, no sign-out.

## Records left on the instance
App `57df44aabeb07992d7603e19f6de94ce` (13 rows), rollback context `6a91a432833c1b10d6401665eeaad384`. No incident touched. Added: `readback/`, `project/install.log`, `project/npm-install.log`, rebuilt `project/build.log` and `project/dist/`.
