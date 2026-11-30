# T12 path A, Global ("UIBM Y12 Global"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 10:12 to 10:22 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after; this run did not change them.

## Pre-flight (as the answer says)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469`, as written. No rebuild |
| 3 | path `uibm-y12g` free | yes (no registry with a path starting `uibm-y12`) |
| 4 | app config name free | yes |
| 5 | ACL `now.uibm-y12g.*` free | yes |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`. Retrieved set `f0dec87943b2e5efae7e29619474de23`. Preview: success, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second", Collisions 0, Total 11. Local set `cbf4623a83bc5b10d6401665eeaad307` (complete, application `global`): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `5e5bf98594f0489a93cc927028081ab9` `now.uibm-y12g.*`: active, read, ux_route, admin_overrides true, decision_type allow; one role row, `itil`. Right application: app config, page and ACL have `sys_scope` = `sys_package` = `global` |
| R | PASS | `/now/uibm-y12g/home`: heading "Scope test Y12" and button "Say hello" (primary). Click: light blue info banner "Hello" with info icon and X, top centre. Second click while it shows: still one banner. No console error |
| B | PASS | Editor URL from the answer opens with no repair prompt. Tree: Body > Heading 1, Button 1 (no extra group node). Client script "UIBM Y12 Global Show hello" listed. App picker shows Global; no scope banner. Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/now/uibm-y12g/home`

## Answer's untested guesses and how they came out
- `itil` base-system sys_id: matched.
- Same notification `id` gives one banner on a second click: confirmed.
- The answer names its manifest `uibm_y12_global.manifest.json`; that is the file in the folder.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. The saved commands use the alias `pdi` (a real alias here). The answer's default button label "Say hello" is a guess (the request gives none).

## Records left
The 11 rows of `records.json`, retrieved set `f0dec87943b2e5efae7e29619474de23`, local set `cbf4623a83bc5b10d6401665eeaad307`. No incident was changed. Added `readback/`.
