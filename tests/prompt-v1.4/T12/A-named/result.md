# T12 / A-named ("UIBM X12 Named", named global app "UIBM Scope Test B GlobalApp", path A): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation)

Tester run 2026-11-30, about 01:48 to 01:57 Denver. dev435256, UI Builder 30.1.12, admin session. Upload with `sysparm_target=sys_remote_update_set`, Preview, Commit.

Page URL (for the later N step): `https://dev435256.service-now.com/now/uibm-x12b/home`

## Pre-flight (01:48, again at 01:50 just before the import, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_app` `e50fc91ae89342c9bb1e4b6cf36f6751` | exists: "UIBM Scope Test B GlobalApp", scope `global`, source `global`, version `0.0.1`: all match the file, no rebuild |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469`: match |
| 3 | path `uibm-x12b` free | free |
| 4 | app config name free in this scope | free |
| 5 | UI Builder version | 30.1.12 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `84d948a014492f1537cee5f3bad48474` (application "UIBM Scope Test B GlobalApp"). Preview: Succeeded, Collisions 0, Total 11, 0 preview problems. Commit: "Succeeded in 3 Seconds". Local set `e8c1f0ba83fc1b10d6401665eeaad3b6` (complete, application `e50fc91a...`): 11 `sys_update_xml` rows (all application `e50fc91a...`), log 13 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` (right application). ACL `now.uibm-x12b.*` active, read, `ux_route`, admin_overrides true, allow, scope `e50fc91a...`; one role row, `itil`. |
| R | PASS | Heading "Scope test X12" and a button "Show message". Click: light blue info banner "Hello", info icon, dismiss X, top centre. Second click: still one banner. No console error. |
| B | PASS | Editor URL of the answer opens with no repair prompt. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled. Tree: Body > Heading 1, Button 1 (no extra group node); client script "UIBM X12 Named Show hello". Save not pressed. |
| S | not run | No natural change. |
| N | later | Final N step (impersonation). |

## The answer's untested guesses and how they came out
- `application_version` 0.0.1 and `unique_name` source `global`: both matched the app; no rebuild.
- Button label "Show message": used as written.
- Run-time refusal of a user without `itil` (named global app, `[PARTLY_TESTED]`): left for the N step.

## Hand fixes
None.

## Prompt problems found
None.

## Records left
11 rows in app `e50fc91a...`, retrieved set `84d948a014492f1537cee5f3bad48474`, local set `e8c1f0ba83fc1b10d6401665eeaad3b6`. Added `readback/`. No incident read or changed.
