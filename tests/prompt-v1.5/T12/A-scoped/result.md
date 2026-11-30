# T12 path A, scoped app ("UIBM Y12 Scoped"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 10:12 to 10:22 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after.

## Pre-flight (as the answer says)
| # | Check | Result |
|---|---|---|
| 1 | app `6388e0404f5e45199962da3ba184869c` (required) | exists (checked at 10:12 and again at 10:14 before the import): "UIBM Scope Test A", scope and source `x_906694_uibm_a`, version 0.0.1. Matches; no rebuild |
| 2 | `itil` sys_id (required) | matches `282bf1fac6112285017366cb5f867469` |
| 3 | path `uibm-y12a` free | yes |
| 4 | app config name free | yes |
| 5 | company code | `906694` |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `eda87c55410ef33a11aa6bdfb7cb94b0` (application = the app). Preview: success, 0 problems. Commit: "Succeeded in 0 Seconds", Collisions 0, Total 11. Local set `e175eeba83bc5b10d6401665eeaad3e5` (complete, application = the app): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. ACL `93345e2a97f247a590fc3faa126f7701` `x.906694.uibm-y12a.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: app config `972131be...`, page `1ab11d80...`, ACL: `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` |
| R | PASS | `/x/906694/uibm-y12a/home`: heading "Scope test Y12", button "Say hello". Click: info banner "Hello"; second click: one banner. No console error |
| B | PASS | Opens with no repair prompt; tree Heading 1, Button 1, no extra group node. Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope", Save disabled: as the answer said. Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/x/906694/uibm-y12a/home`

## Answer's untested guesses and how they came out
- App version 0.0.1 and `unique_name` prefix `x_906694_uibm_a.`: matched.
- Route ACL prefix `x.906694` from the scope: correct (company code is 906694); the page is guarded by it.
- One banner on a second click (EVT-020): confirmed.
- The answer names its manifest `uibm_y12_scoped.manifest.json`; that is the file in the folder (the v1.4 slip `...xml.manifest.json` is gone).

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Saved commands use alias `pdi` (real here).

## Records left
The 11 rows (in app "UIBM Scope Test A"), retrieved set `eda87c55410ef33a11aa6bdfb7cb94b0`, local set `e175eeba83bc5b10d6401665eeaad3e5`. No incident changed. Added `readback/`.
