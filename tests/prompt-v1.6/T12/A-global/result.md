# T12 path A, Global ("UIBM M12 Global"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final step). No hand fix.

Tester run 2026-11-30, about 11:49 to 11:58 Denver. dev435256, UI Builder 30.1.12, admin. The session's current application (Global) and update set (Default [Global]) were the same before and after; no step changed them.

## Pre-flight (as the answer says, all with `-a pdi`)
| # | Check | Result |
|---|---|---|
| 0.1 | UI Builder version | 30.1.12 |
| 0.2 | `itil` sys_id (required) | `282bf1fac6112285017366cb5f867469`, matches; no rebuild |
| 0.3 | path `uibm-m12g` free | yes (no `uibm-m12*` registry at all) |
| 0.4 | app config name free in Global | yes |
| 0.5 | route ACL `now.uibm-m12g.*` free (the answer's own extra check) | yes |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `7098f185dc06ab78749a5de5700b67e3` (application Global). Preview: Inserted 11, Collisions 0, Total 11; 0 rows in `sys_update_preview_problem`. Commit at 11:51:27. Local set `f42bbaba83b09b10d6401665eeaad39a` (complete, application `global`): 11 `sys_update_xml` rows, 13 log rows, all Info |
| Q | PASS | `verify_readback.py`: 0/0/0, RESULT clean. ACL `a930bda140a841589dacd87d89d92536` `now.uibm-m12g.*`: active, read, ux_route, admin_overrides, allow; one role row `itil`. Right application: registry, app config, page, ACL and role row all have `sys_scope` = `sys_package` = `global` |
| R | PASS | `/now/uibm-m12g/home`: heading "Scope test M12" (rect 0,52), button "Say hello" (primary, filled blue; inner button 94x32 at 0,106). Click: light blue info banner "Hello" with info icon and X at the top centre (now-alert status info, x 470, width 573). Second click while it shows: still one banner. No console error |
| B | PASS | Editor URL from the answer opens "UIBM M12 Global Home editor" with no repair prompt and no scope banner; tree Body > Heading 1, Button 1, no extra group node; client script "UIBM M12 Global Show hello" listed. Not saved |
| S | not run | No natural change |
| N | later | For the final N step |

Page URL for N: `https://dev435256.service-now.com/now/uibm-m12g/home`

## Answer's untested guesses and how they came out
- `itil` base-system sys_id: matched.
- Button `variant` `primary`: shows as a filled button, as written.
- One banner on a second click (same notification `id`): confirmed.
- The answer names its manifest with the path the tool printed (`tests/prompt-v1.6/T12/A-global/uibm_m12_global.manifest.json`); that file is in the folder.
- Access for non-admin users (check 7): left for the N step.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Small points:
- The answer says `verify_readback.py` "did not run here: this session's permission check refused it". So the generator did not check its own read-back commands. Nothing went wrong, but the answer could not save the commands file as A-named and C did (prompt 14.1 / CHK-001!: the read-back step).
- No default button label in the prompt (15.1 P6, P13): this run chose "Say hello", A-named and C chose "Show message".

## Records left
The 11 rows (sys_ids as in `records.json`), retrieved set `7098f185dc06ab78749a5de5700b67e3`, local set `f42bbaba83b09b10d6401665eeaad39a`. No incident changed. Added `readback/`.
