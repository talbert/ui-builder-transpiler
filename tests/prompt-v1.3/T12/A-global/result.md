# T12 path A, Global ("UIBM W12 Global"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final impersonation step). No hand fix.

Tester run 2026-11-30, about 00:39 to 00:48 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step): `https://dev435256.service-now.com/now/uibm-w12g/home`**

## Pre-flight (all read-only, `now-sdk query -a pdi`, 00:39)

| # | Check | Read | Match |
|---|---|---|---|
| 1 | UI Builder version | 30.1.12 | yes |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` | yes, no rebuild |
| 3 | path `uibm-w12*` free in `sys_ux_page_registry` | 0 rows | yes |
| 4 | name "UIBM W12 ..." free in `sys_ux_app_config` | 0 rows | yes |
| 5 | Heading / Button components | both present | yes |

## Letters

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`. Retrieved set `9a38ab9e0ce78c7134ffde46c0888129` (the sys_id in the file). Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 11. Commit "Succeeded in 1 Second". Local set `35d16472833c1b10d6401665eeaad359` (complete, application `global`): `sys_update_xml` 11 rows, `sys_update_set_log` 13 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (11 rows). `sys_metadata`: app config, registry, page, ACL all `sys_scope` = `sys_package` = `global`. ACL `now.uibm-w12g.*`: active, admin_overrides true, advanced false, decision_type allow, type `ux_route`, read; role row `8c491f69...` = `itil`. |
| R | PASS | Heading "Scope test W12" and button "Show message". Click: light blue banner "Hello" with info icon and dismiss X, top centre. A second click while it shows: still one banner. No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen) opened straight into the page editor. No repair prompt. Tree: Body > Heading 1, Button 1, no extra group node. Client scripts: "UIBM W12 Global Show hello". Save not pressed. Only a "Did you know? ... form factors" tip popover (not pressed). |
| S | not run | No natural change for this test. |
| N | later | Final impersonation step (`uibm.w.itil` and a user without `itil`). |

## The answer's untested points, and what happened

- `bundles` and the screen `event_mappings` written as `[]` (the tested file had `""`): import clean, read back as written, the editor opens with no repair. Works.
- Message text in the script is not a `TRANSLATION_LITERAL` and is not in `required_translations`: no warning anywhere; the banner shows "Hello".
- Fixed notification `id` gives one banner on a second click: confirmed.

## Hand fixes
None.

## Prompt problems found
None new.

## Session and browser
The session's current application (`apps.current_app` = `global`) and update set (`sys_update_set` preference `0f069bb055b703102ca070799200e85d`) were read at 00:41 and again at 00:46: no change. One own tab, closed at the end. No impersonation, no sign-out.

## Records left on the instance
The 11 rows of `records.json` (ids as written), retrieved set `9a38ab9e0ce78c7134ffde46c0888129`, local set `35d16472833c1b10d6401665eeaad359`. No incident was read or changed. Added folder `readback/`.
