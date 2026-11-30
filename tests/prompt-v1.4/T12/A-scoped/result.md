# T12 / A-scoped ("UIBM X12 Scoped", scoped app "UIBM Scope Test A" `x_906694_uibm_a`, path A): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation)

Tester run 2026-11-30, about 01:48 to 01:57 Denver. dev435256, UI Builder 30.1.12, admin session. Upload with `sysparm_target=sys_remote_update_set`, Preview, Commit.

Page URL (for the later N step): `https://dev435256.service-now.com/x/906694/uibm-x12a/home`

## Pre-flight (01:48, again at 01:50 just before the import, `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_app` `6388e0404f5e45199962da3ba184869c` | exists: "UIBM Scope Test A", scope and source `x_906694_uibm_a`, version `0.0.1`: match, no rebuild |
| 2 | company code | `906694`: match |
| 3 | `itil` sys_id | `282bf1fac6112285017366cb5f867469`: match |
| 4 | path `uibm-x12a` free | free |
| 5 | app config name free | free |
| 6 | UI Builder version | 30.1.12 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `2a257bea01d63351d6972fe32ab6e1c8` (application "UIBM Scope Test A"). Preview: Succeeded, Collisions 0, Total 11, 0 preview problems. Commit: "Succeeded in 1 Second". Local set `7be1bcfa83fc1b10d6401665eeaad345` (complete, application `6388e040...`): 11 `sys_update_xml` rows, log 13 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` (right application). ACL `x.906694.uibm-x12a.*` active, read, `ux_route`, admin_overrides true, allow; one role row, `itil`. |
| R | PASS | Heading "Scope test X12", button "Show message". Click: light blue "Hello" banner, info icon, dismiss X, top centre. Second click: one banner. No console error. |
| B | PASS | Editor opens with no repair prompt. Banner "Different application scope. The page is in UIBM Scope Test A." (as the answer said); Save disabled. Tree: Heading 1, Button 1, no extra group node; client script "UIBM X12 Scoped Show hello". Save not pressed. |
| S | not run | No natural change. |
| N | later | Final N step. |

## The answer's untested guesses and how they came out
- App version 0.0.1: matched (no rebuild, as in v1.3).
- Button label "Show message": used.
- Manifest path: the answer names `uibm_x12_scoped.xml.manifest.json`, but the file in the folder is `uibm_x12_scoped.manifest.json`. Small text slip; no effect on the apply.

## Hand fixes
None.

## Prompt problems found
None in the prompt. (Answer text slip on the manifest file name only.)

## Records left
11 rows in app `6388e040...`, retrieved set `2a257bea01d63351d6972fe32ab6e1c8`, local set `7be1bcfa83fc1b10d6401665eeaad345`. Added `readback/`. No incident read or changed.
