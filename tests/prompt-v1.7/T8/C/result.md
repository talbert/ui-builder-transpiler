# T8 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 13:20 to 13:28 Denver time. dev435256, UI Builder 30.1.12, SDK 4.14.3. Every now-sdk command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", no ERROR, no delete folder, 36 files. `check_page.py --copied 8ec37b6add0a4b25a81d6215dd5ba751`: 86 notes, RESULT clean (the answer said "about 86 notes"). Install: "Installation completed" (rollback context `2f9f877283b49b10d6401665eeaad313`). syslog "Duplicate entry": 0 rows. `sys_metadata` in scope `5e6b8ca334946574c56647d07b4b5542`: 36 rows, as the answer says. |
| Q | PASS | Action rows: `verify_readback.py ../records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, role row `9b1403f4a4954d3cbc25c69cdc30a8f1` bound to `itil` `282bf1fac6112285017366cb5f867469`). Workspace rows: `verify_readback.py dist/built-records.json readback-ws --alias pdi`: 0 errors, 0 warnings, 7 notes (V06, page property `order` 1000 filled by the platform). Both RESULT clean. Route ACL `96a6a45e0c8541d1b2d38c06970e12ae`: `x.906694.uibm-n8.*`, read, allow, active, admin_overrides true. |
| R | PASS | INC0010188 "UIBM N8 test C" at `/x/906694/uibm-n8/record/incident/1b309ff683b49b10d6401665eeaad32b`: action bar "Save" and "UIBM N8 Ping". Click: an info message "Ping" shows at the top of the form. |
| B | PASS | `/now/builder/ui/edit/experience/96bf52512699450ab8cfd3904b495994/0819ab3306ae415ea53f244cb7565f8c/c258f34950054d67b0801d1b2d790a37` opened "Record Default" in about 30 s. Banner: "Different application scope. The page is in UIBM N8 Fluent." No repair prompt, 2 warnings. No Save. |
| S | not run | No natural change. |
| N | PASS | Condition: INC0010190 "Other N8 test" in the same workspace: only Save, no "UIBM N8 Ping". Only this workspace: INC0010188 in Service Operations Workspace (`/now/sow/record/...`): Save, Create incident task, Assign to me, Resolve, no Ping. In the T7/C workspace (`/x/906694/uibm-n7/record/...`): only Save. In the T8/A Global workspace (`/now/uibm-n8/...`), installed later, INC0010189 shows exactly one "UIBM N8 Ping" (the T8/A one), and in this workspace exactly one too. Access by impersonation: final N step. |

## Pre-flight
Scope and name free (both reads empty). `sn_ui_builder` 30.1.12, company code 906694, `itil` = `282bf1fac6112285017366cb5f867469`. Path `uibm-n8`: empty. `action_name=uibm_n8_ping`: empty. Clear and easy.

## The answer's untested guesses and how they came out
- (a) A `client_script` button plus the experience restriction in a `Workspace()` workspace on path C, in one install: works.
- (b) The new layout with `order` -100 and `action_config` set gets `specificity` 30 (read: 30) and acts only in this workspace: confirmed by the N checks.
- (c) The `actionConfigId` property with `unique_name`: installs, read back clean.
- `STARTSWITH` is not case sensitive (the answer warns about "uibm n8 ..."): not tested (test data rule).
- "List: No lists available": not checked.

## Prompt problems found
None in this run.

## Records left on the instance
App `5e6b8ca334946574c56647d07b4b5542` "UIBM N8 Fluent" (36 rows). Incidents made by the tester for T8 (both paths): INC0010188 "UIBM N8 test C" (`1b309ff683b49b10d6401665eeaad32b`), INC0010189 "UIBM N8 test A" (`1f309ff683b49b10d6401665eeaad366`), INC0010190 "Other N8 test" (`13309ff683b49b10d6401665eeaad3a2`). This record page is the source page of T8/A.
Added in the run folder: `project/install.log`, `project/readback/`, `project/readback-ws/`, `project/rb_a.txt`, `project/rb_ws.txt`, `project/target/`.
