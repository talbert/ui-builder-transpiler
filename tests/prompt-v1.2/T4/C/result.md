# T4 path C result (UIBM R4 Create, Fluent, prompt v1.2)

**Status: BLOCKED at pre-flight (not a prompt failure).** I not run (offline build clean), Q not run, R not run, B not run, S not run, N not run.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 16:29 to 16:35 Denver. Tester for T4 (v1.2).

## Why the run stopped
The answer's last pre-flight check says: "No app of this scope yet: `sys_app` `scope=x_906694_uibm_r4` (empty; else this is a change, and you must use that app's project: FLU-041!)".
On dev435256 this check is **not empty**:

| Field | Value |
|---|---|
| `sys_app.sys_id` | `ebb763b583785310d6401665eeaad368` |
| `sys_app.name` | "uibm-roletest-4" |
| `sys_app.scope` | `x_906694_uibm_r4` |
| `sys_app.sys_created_by` | `uibm.roletest` |
| `sys_app.sys_created_on` | 2026-11-27 about 12:32 Denver |
| rows in `sys_metadata` with `sys_scope` = this app | 0 |
| `sys_ux_page_registry` with path like `uibm-r4` | 0 |

This app is from an older role test (user `uibm.roletest`), not from this test. It is empty, but it holds the scope name. The project's `now.config.json` has a different `scopeId` (`4d2744395c0138617443a6b4b0cb814a`). An install would either fail on the scope name or write into the other test's app. The answer itself says to stop here. So I did **not** run `npx now-sdk install -a pdi`, and I made no change on the instance.

The answer could not know this: the scope name in the test facts (`x_906694_uibm_r<n>`) is already in use on the instance. This is a test-setup problem, not a prompt problem.

To go on, the caller must choose one: (a) delete the empty app `ebb763b583785310d6401665eeaad368` (needs Craig's yes; it is another test's record), or (b) give the test a new scope (for example `x_906694_uibm_r4c`) and generate again.

## Pre-flight (answer's list, all reads, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_scope` `scope=sn_ui_builder` | `30.1.12` (as expected) |
| 2 | `sys_properties` `glide.appcreator.company.code` | `906694` (as expected) |
| 3 | `sys_ux_page_registry` `path=uibm-r4` or `uibm-r4/...` | no row (as expected) |
| 4 | `sys_ux_data_broker` `api_name=x_906694_uibm_r4.UIBM R4 Create Incident` | no row (as expected) |
| 5 | `sys_user_role` `name=itil` | one row, Global, `282bf1fac6112285017366cb5f867469` |
| 6 | `sys_ux_macroponent` Button, Input, Custom | 3 rows |
| 7 | `sys_app` `scope=x_906694_uibm_r4` | **one row** (see above): **STOP** |
| extra | `sys_db_object` `name=incident` | `create_access` true, `access` empty, `caller_access` empty (same as v1.1) |

## What did run (offline or read-only)
- `npm install`: fine.
- `npx now-sdk build -a pdi` (16:31 Denver): "Build completed successfully". `grep ERROR build.log`: nothing. No `dist/app/author_elective_update/`. `dist/app/update`: **17** files (the answer expects 17).
- `xml_to_records.py` + `check_page.py built.json`: 0 errors, 0 warnings, 1 note (P17: the modal is an overlay). RESULT clean.
- The v1.1 failure check: the built `sys_ux_client_script` "UIBM R4 Show created message" (`036f58c655f4472b801f6511864f5f7b`) is one `function handler({api, event, helpers, imports}) {...}` and **nothing outside it** (no helper before or after). There is only one client script on this page; the close of the modal is a relay target, not a script.

These are good signs, but they are not a pass of I: I needs the install.

## I, Q, R, B, S, N
Not run (blocked before install). R (modal field and Save sizes, Save with "UIBM R4 test C" makes an incident and the message shows the number), B (editor by route sys_id `1fd06b5d5cc8433c9dda417a60be95b6`, read-only) and N (empty Save makes no incident) wait for the scope problem to be solved.
Not to be run at all, by the test rules: the answer's "Guard" check with the text `test` (only "UIBM R4" text is allowed) and the "Access" check (no impersonation).

## The answer's untested guesses
Not tested (no install).

## Fixes
None. No hand fix, no instance write.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| - | None found. The pre-flight check for an existing app of the scope worked as the prompt meant it (FLU-041!): it found the collision before the install. | 15.3, FLU-041! |

Test-setup problem (not the prompt): the scope names `x_906694_uibm_r<n>` collide with the older role-test apps "uibm-roletest-<n>" on dev435256. Check the other `x_906694_uibm_r*` scopes before the other v1.2 path C runs. A read of `sys_app` `scopeSTARTSWITHx_906694_uibm_r` (16:35 Denver) shows these scopes are already taken: `x_906694_uibm_r1`, `_r3`, `_r4` ("uibm-roletest-1/3/4"), and also `_re`, `_rf`, `_rg`, `_rh`, `_ri` (older role and hello tests). So the v1.2 path C runs T1 and T3 will hit the same stop.

## Files changed in this folder
In `project/`: `node_modules/` (npm install), a new `build.log` (the answer's offline log kept as `build.offline.log`), `dist/` and `built.json` rebuilt. New: this `result.md`.
