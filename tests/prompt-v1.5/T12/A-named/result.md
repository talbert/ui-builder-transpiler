# T12 path A, named global app ("UIBM Y12 Named"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 10:12 to 10:22 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after.

## Pre-flight (as the answer says)
| # | Check | Result |
|---|---|---|
| 1 | app `e50fc91ae89342c9bb1e4b6cf36f6751` (required) | exists (checked by `now-sdk query sys_app -a pdi` at 10:12 and again at 10:14, just before the import): name "UIBM Scope Test B GlobalApp", scope `global`, source `global`, version 0.0.1. All match; no rebuild |
| 2 | `itil` sys_id (required) | `282bf1fac6112285017366cb5f867469`, matches |
| 3 | path `uibm-y12b` free | yes |
| 4 | app config name free in the app | yes |
| 5 | UI Builder version | 30.1.12 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `d8b55f46bf1f79656b514b2b6c2c9430` (application = the app, name "UIBM Scope Test B GlobalApp"). Preview: success, 0 problems. Commit: "Succeeded in 1 Second", Collisions 0, Total 11. Local set `cb35227a83bc5b10d6401665eeaad3a7` (complete, application = the app): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. ACL `df16f5912e2d4ecca4c71bca44bca7d6` `now.uibm-y12b.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: app config `e2231e1c...`, page `ded18c3e...` and ACL have `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` |
| R | PASS | `/now/uibm-y12b/home`: heading "Scope test Y12", button "Show message". Click: info banner "Hello"; second click: one banner. No console error |
| B | PASS | Opens with no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope", Save disabled: as the answer said (check 7). Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/now/uibm-y12b/home`

## Answer's untested guesses and how they came out
- `--scope-version 0.0.1` and `unique_name` source `global`: matched; rows read back as written.
- `itil` sys_id: matched.
- Scope banner in the editor: shown, as predicted.
- One banner on a second click: confirmed.
- The answer names its manifest `uibm_y12_named.manifest.json` (from the `manifest:` line); that is the file in the folder.
- Run-time refusal for a user without `itil` (`[PARTLY_TESTED]` in Section 10.2): left for the N step.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Saved commands use alias `pdi` (real here).

## Records left
The 11 rows, retrieved set `d8b55f46bf1f79656b514b2b6c2c9430`, local set `cb35227a83bc5b10d6401665eeaad3a7`. No incident changed. Added `readback/`.
