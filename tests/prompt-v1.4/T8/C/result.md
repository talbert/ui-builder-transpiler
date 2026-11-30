# T8 path C (Fluent), result

**Status: PASS.** Tester run 2026-11-30, about 01:39 to 01:55 Denver. dev435256, UI Builder 30.1.12, alias `pdi`, SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", no `ERROR`, no delete folder, 36 files. `check_page.py --copied`: RESULT clean. Install: "Installation completed" (rollback context `ad2fe0ba83bc1b10d6401665eeaad328`). `syslog` "Duplicate entry": empty. |
| Q | PASS | `sys_metadata` in scope `fddd40f3fda002f66304f168809bfa99`: 36 rows. `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 8 notes (V02 role by name `itil`; V06 `order` 1000 filled on 7 page properties). Assignment reads back `specificity` 21, `experience_restricted` true, `client_script`, condition `short_descriptionSTARTSWITHUIBM X8^EQ`. |
| R | PASS | See the table below. |
| B | PASS (note) | Editor URL of the answer: the first open stayed blank for over 90 s; a reload opened the record page in about 30 s. No repair prompt. Warnings 2. Same as v1.3 (first open hung, reload worked). |
| S | not run | No natural change. Editor banner: "Different application scope. The page is in UIBM X8 Fluent." with "Edit in original scope". |
| N | PASS | The condition check ("Other X8 test" shows no button) and the "only this workspace" check. Access by impersonation is for the final N step. |

## Button checks
| Where | "UIBM X8 test C" (INC0010161) / "UIBM X8 test A" (INC0010162) | "Other X8 test" (INC0010163) |
|---|---|---|
| T8/C workspace `/x/906694/uibm-x8` | one "UIBM X8 Ping" next to Save; click shows the info message "Ping" | no Ping; Save is there |
| T7/C workspace `/x/906694/uibm-x7` | no Ping; Save is there | - |
| Service Operations Workspace `/now/sow` | no Ping; Save, Create incident task, Assign to me, Resolve | - |
| T8/A workspace `/now/uibm-x8` (after T8/A) | only the T8/A button, exactly one | - |

## Pre-flight (all read-only, as expected)
Scope and app name free; company code 906694; UI Builder 30.1.12; no registry `uibm-x8`; `itil` one row; no `uibm_x8_ping` action; 12 `sys_ux_form_action_layout` rows on `incident` (older UIBM tests and stock "Incident"), each in its own action config.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `client_script` button inside an experience-restricted action config on path C (not tested in this mix before) | Works |
| No payload rows needed for a `client_script` button | True |
| Empty `UxListMenuConfig()` with no categories | Installed clean (list page not opened for C) |
| `specificity` 21 / 20 / 30 stored, not empty | True |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T8C-1 (minor) | The saved `verify_commands.txt` has the literal `<alias>` in every command, so running the file as it is fails. The answer's own text says to run the tool with `--alias <alias>`, which prints good commands. The prompt could ask to save the commands made with the real alias, or say "do not run the saved file". | 14.3, CHK-002!, tools |

## Records made
App `fddd40f3fda002f66304f168809bfa99` (36 rows). Incidents INC0010161 "UIBM X8 test C", INC0010163 "Other X8 test" (Table API). Added `readback/`, `project/build.log`, `project/install.log`.
