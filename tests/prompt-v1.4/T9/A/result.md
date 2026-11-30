# T9 path A (update set XML), prompt v1.4: result

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 01:39 to 01:50 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload made retrieved set `9ef1bf317c913d65629c0d8962b90f7c`. Preview "Succeeded in 1 Second", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit done (state `committed`). Local set `dfafac3e83bc1b10d6401665eeaad3fe` complete, 12 `sys_update_xml` rows, `sys_update_set_log` 14 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (12 rows). ACL `now.uibm-x9.*` `4b8f171a…`: active, read, `ux_route`, allow, admin_overrides; one role row `itil` `282bf1fa…`. `m2m_app_config_theme`: one row, order 0, theme `2c7d22fb…`. |
| R | PASS | `/now/uibm-x9/home` (01:44): H1 "Themed page", one button "Button" (80 x 32) with background `rgb(0, 121, 107)` (#00796B). Page header `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` (#263238). Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation element. No console error. |
| B | PASS (note) | Answer's editor URL opened the page. No repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Canvas shows the teal button. Linter: 1 error "Buttons need at least one event to work" (expected, no handler). Save not pressed. Note: first load showed the tree but the canvas said "No URL and/or Screen"; the second load hung on "Loading..." for over 2 minutes; the third load was fine in about 30 s. Other testers were using many editor tabs at the same time, so I count this as load, not a fault of the rows. |
| S | not run | No natural change. |
| N | PASS (theme part) | Platform shell kept Coral (below). Access by impersonation is left to the final N step (testers do not impersonate). |

## Pre-flight (read-only, `now-sdk query -a pdi`, 01:39)
1. `itil` = `282bf1fac6112285017366cb5f867469`, same as the answer. No `sed`, no rebuild.
2. Path `uibm-x9`: no registry row. Free.
3. App config "UIBM X9 Themed" and theme "UIBM X9 Themed Theme": no rows.
4. Shell baseline `m2m_app_theme` for `c86a62e2…`: `070175b4…` theme Coral `fad87d2c…` order 0; `a5b075b4…` theme `31bf91ae…` order 1.
5. `sn_ui_builder` version 30.1.12.

All steps were clear and easy.

## Platform shell theme (Coral), before and after
| When (Denver) | `m2m_app_theme` rows | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 01:39 (rows) and 01:41 (styles) | Coral order 0, `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A and C, 01:44 to 01:45 | same 2 rows | `0,128,163` / `3,45,66` |

(The 01:41 style read was after the T9/C install but before the T9/A import. T9/C writes no shell row.)

## The answer's untested guesses and how they came out
- Button label "Button", variant primary, no handler: shows the theme primary colour. Confirmed.
- Header key `--now-canvas-header-container--background-color` (THM-015) colours the Portal App Shell header. Confirmed.
- Theme only on this experience (Portal App Shell, empty `parent_app`): confirmed, shell unchanged.
- Only `--now-color--primary-1` set: enough for the button colour. Confirmed.

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
12 Global rows (ids as in `records.json`), retrieved set `9ef1bf317c913d65629c0d8962b90f7c`, local set `dfafac3e83bc1b10d6401665eeaad3fe`. No incident changed. Session current application and update set not changed. My Chrome tab was closed. Added `readback/` in this folder.
