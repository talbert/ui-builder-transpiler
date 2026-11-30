# Prompt v1.1 reruns, test T4: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 15:03 to 15:14 Denver. Path A: upload, preview, commit. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T4/A/result.md` and `T4/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | Modal shows the field (486x50) and Save (486x32); "UIBM Q4 test A" made INC0010111 and the message shows the number; empty Save gives a warning and no incident. The v1.0 empty-modal failure is fixed. |
| T4/C | PASS | PASS | FAIL | PASS (note) | not run | PASS | **FAIL (R)** | Modal is fine, but Save does nothing: each client script starts with a helper `function note(...)` before `function handler`, and the runtime then runs nothing (no console error). With the helper moved inside `handler` (3 rows): INC0010112 / INC0010113 made, message shows the number. |

B note: the answers' editor URL puts the route **name** (`home`) in the `<route>` place; that opens the experience overview. With the `sys_ux_app_route` sys_id the editor opens, no repair prompt, and the tree has no extra group node.
S was not run (no natural editor change; path C answer says skip).
N: only the empty Save was tested. The "text without prefix" check was not run, because the test-data rule allows only "UIBM Q" short descriptions.

## Hand fixes (each one makes its letter FAIL)
| Run | Fix | Row |
|---|---|---|
| T4/C | move helper `note()` inside `handler` | `sys_ux_client_script` `12f47685eaa24bd7919d757280fc7caa` (Save incident) |
| T4/C | same | `sys_ux_client_script` `6b32955295b443ce9e238fa02c14cb08` (Show new number) |
| T4/C | same | `sys_ux_client_script` `18e1aa279ac7406b89dccc276a997109` (Show failure) |
The three PATCHes used `sysparm_transaction_scope` = the app; the platform put them in a new app update set "Default" `627f92a68378d710d6401665eeaad335`. The session's current application and update set were not changed.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T4-1 | **No top-level code before `handler` in a page client script.** The prompt shows only the `function handler` form but does not forbid a helper function before it. A helper first makes the script do nothing, silently. Add the rule to SCR-002! (helpers go inside `handler` or into a client script include, P18) and make `check_page.py` flag a script that does not start with `function handler` (after comments). | 3 (client script table), SCR-002!, Appendix G, tools | T4/C |
| T4-2 | Editor URL: `<route>` must be the route sys_id, not the route name. | 14.3, 14.4, EXP-015 | T4/A, T4/C |
| T4-3 | Cross-scope pre-flight expects `sys_db_object.access` = "public" on `incident`; it is empty here and the write works. | 10, DATA-028, 14.5 | T4/C |

## What the answers guessed and the instance confirmed
- Path A: modal open and close by a **handled page event** wired in `internal_event_mappings` straight to `sn_canvas_core.MODAL_SELECTED` (Z2-G-P18), with no relay row and no screen mapping: works.
- Path A: `sys_ux_event` rows written from the A.6 fields (plus `description`) import clean and fire.
- Path C: relay row with ten 7-key `props` and the screen mapping wrapper: works.
- `overrides.layout.version` "3.1.0" on the Custom modal (the v1.0 fix, now in LAY-003!): both modals render their children.
- Notification `warning` with an empty `icon` shows a yellow message with no icon; `success` is neutral outlined with a check icon.
- Cross-scope insert into Global `incident` from `x_906694_uibm_q4` (admin): works; the platform makes three `sys_scope_privilege` rows ("allowed") on first use.
- `Acl()` with `description`: builds and installs clean.

## New platform fact (proved here)
A `sys_ux_client_script` whose text has a top-level function declared **before** `function handler(...)` does not run: no message, no state change, no data call, no console error; the next target of the same event mapping still runs. The same code with the helper inside `handler` runs. (Shown on three scripts in T4/C, with a before/after for each.)

## Records left on the instance
T4/A: the 18 rows, retrieved set `11255b5cb571e60cd190f623219c8e73`, local set `d45e5aea8338d710d6401665eeaad3c9`. T4/C: app `f87070c997e263590b1d2b4ce20f0636` (19 rows), app update set "Default" `627f92a68378d710d6401665eeaad335`, three `sys_scope_privilege` rows. Incidents INC0010111 ("UIBM Q4 test A"), INC0010112 ("UIBM Q4 test C"), INC0010113 ("UIBM Q4 test C2"). No record without the "UIBM" prefix was changed. Added `readback/` in both run folders and build/install output in `T4/C/project/`.
