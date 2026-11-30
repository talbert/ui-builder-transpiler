# T12 / A-global: "UIBM V12 Global" (update set XML, Global), result

**Status: PASS** (I, Q, R, B; no hand fix). S not run. N is for the later impersonation step.
Tester run 2026-11-29, about 19:30 to 19:41 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step):** `https://dev435256.service-now.com/now/uibm-v12g/home`

| Letter | Status | Note |
|---|---|---|
| I | PASS | Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 11. Commit "Succeeded in 1 Second". Local set complete, 11 `sys_update_xml` rows, log 13 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (11 rows). All 11 rows: `sys_scope` = `sys_package` = `global`. |
| R | PASS | Heading "Scope test V12", button "Show message". Click: info message "Hello" at the top, light blue, info icon, dismiss X. No console error. |
| B | PASS | Editor opens by the answer's URL; no repair prompt, no scope banner. Tree: Body > Heading 1, Button 1 (no group node). Client script "UIBM V12 Global Show hello". Button 1 > Button clicked > Execute - Client script "UIBM V12 Global Show hello". Overview: URL path `/now/uibm-v12g/`, scope Global, Workspace App Shell, Roles `itil`. |
| S | not run | No natural change. |
| N | later | Owner/impersonation step. |

## Pre-flight (answer.md)
| Check | Expect | Seen |
|---|---|---|
| `itil` sys_id (required) | `282bf1fac6112285017366cb5f867469` | same |
| Path `uibm-v12g` free | no `/now/` row | `sys_ux_page_registry pathSTARTSWITHuibm-v12`: 0 rows |
| UI Builder version (`sys_scope`) | 30.1.12 | 30.1.12 |
No rebuild needed (APPLY_STEPS step 0 skipped, as the answer says).

## I, Q details
- Retrieved set `ed5899d915d70afba80ee14712f26f98` (application Global, `application_version` empty) -> previewed -> committed.
- Local set `5c5b1f2e83701b10d6401665eeaad344`, state complete. Log starts "Starting update load ... UIBM V12 Global in scope Global".
- Read-back files in `readback/`. `unique_name` = `global.cc2718870fce4680802f3e9f9fbd97a1.root.global.chrome_header` (and `chrome_footer`).

## The answer's untested points, and what happened
| Point | Result |
|---|---|
| Message form: `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', ...)` from a page client script (P22) | Works. |
| Look of `status` `info` ("no colour promised") | Light blue banner, info icon (circle "i"), dismiss X, centred at the top of the page. |
| Second click while the first message still shows (fixed `id`) | Still one message: no second banner. (A second emit with the same notification `id` does not stack.) |

## Hand fixes
None.

## Prompt problems found
None in this run. (The checker note U13 on empty `<sys_policy/>` stays as the known note.)

## sys_ids created
The 11 row sys_ids of `answer.md`, unchanged. Retrieved set `ed5899d915d70afba80ee14712f26f98`, local set `5c5b1f2e83701b10d6401665eeaad344`.

## Session state
The session's current application (Global) and update set (Default [Global], `0f069bb055b703102ca070799200e85d`) were read before and after: not changed. Own tab opened and closed. No impersonation.
