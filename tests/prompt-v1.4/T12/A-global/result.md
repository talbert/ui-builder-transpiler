# T12 / A-global ("UIBM X12 Global", Global scope, path A): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation)

Tester run 2026-11-30, about 01:48 to 01:57 Denver. dev435256, UI Builder 30.1.12, admin session. Upload with `sysparm_target=sys_remote_update_set`, Preview, Commit.

Page URL (for the later N step): `https://dev435256.service-now.com/now/uibm-x12g/home`

## Pre-flight (01:48, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12: match |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469`: match, no rebuild |
| 3 | path `uibm-x12g` free | no `uibm-x12*` registry row: free |
| 4 | app config name free | no "UIBM X12 ..." app config: free |
| 5 | ACL `now.uibm-x12g.*` | none: free |
| 6 | 4 platform macroponents | 4 rows (Heading, Button, Workspace App Shell, Page Template) |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `863e1312d55f1af0bc973dcc93bd73e9` loaded. Preview: Succeeded, Collisions 0, Total 11, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set `0891f43a83fc1b10d6401665eeaad323` (complete, application `global`): 11 `sys_update_xml` rows, `sys_update_set_log` 13 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `global` (right application). ACL `now.uibm-x12g.*` active, read, `ux_route`, admin_overrides true, allow; one role row, `itil`. |
| R | PASS | Heading "Scope test X12" and a primary button "Say hello", stacked. Click: light blue info banner "Hello" with info icon and dismiss X, top centre. Second click while it shows: still one banner. No console error. |
| B | PASS | Editor URL of the answer opens with no repair prompt. Tree: Body > Heading 1, Button 1 (no extra group node). Client script "UIBM X12 Global Show hello" listed. Button 1 > Events: "Button clicked" > "Execute - Client script UIBM X12 Global Show hello". Save stayed disabled; not pressed. |
| S | not run | No natural change for this test. |
| N | later | Access by impersonation runs in the final N step. |

## The answer's untested guesses and how they came out
- Button label "Say hello" (the request gives none): used as written.
- Info message look and one banner on a second click (P22, same `id`): confirmed.
- `itil` base-system sys_id: matched.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
11 rows of `records.json` (ids as written), retrieved set `863e1312d55f1af0bc973dcc93bd73e9`, local set `0891f43a83fc1b10d6401665eeaad323`. Added `readback/` in this folder. No incident was read or changed.
