# T8 path C result (UIBM Q8 Workspace + form button, Fluent, prompt v1.1)

**Status: PASS.** I PASS, Q PASS (one checker false positive, see Q), R PASS, B PASS (note on the editor URL), N PASS, S not run.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 15:03 to 15:10 Denver. Tester for T7/T8 (v1.1).

## Pre-flight (all read-only, `now-sdk query -a pdi`)
| Need | Result |
|---|---|
| Company code | `glide.appcreator.company.code` = 906694 |
| UI Builder version | `sys_scope` `sn_ui_builder` version 30.1.12 (this form works through the API; the v1.0 `sys_store_app` form gave 403) |
| Path free | no `sys_ux_page_registry` row with path `uibm-q*` |
| Role | `itil` = `282bf1fac6112285017366cb5f867469` |
| Names free | no `UIBM Q8` action config, no `uibm_q8_ping` assignment, no `UIBM Q8 List Config` |
| Scope free | no `x_906694_uibm_q8` scope |

## I
`npm install`; `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR line, no `author_elective_update/`, 36 files in `dist/app/update/`. `xml_to_records.py` -> `built.json` (36 rows). `check_page.py built.json --copied aebcb65f…`: only P04 (`schema_version` empty on the `Workspace()` page), as the answer said. `npx now-sdk install -a pdi`: "Installation completed" (15:04, rollback context `3fad5aa68338d710d6401665eeaad3e0`).

## Q
- syslog "Duplicate entry" in the last 15 minutes: none.
- `sys_metadata` with `sys_scope` = the app: 36 rows (as the answer said).
- Assignment `4d4155ed…`: `client_script`, `experience_restricted` true, condition `short_descriptionSTARTSWITHUIBM Q8^EQ`, `specificity` 21. As written.
- Page properties of registry `aa71c99f…`: 8 rows; `actionConfigId` = `efc0edd5…`, `listConfigId` = `faf9aaec…` (own list menu, not the stock Default). The 7 `Workspace()` properties have an empty `unique_name`; only the hand-written `actionConfigId` has one. Not a problem at run time.
- Route ACL `x.906694.uibm-q8.*`: active, admin_overrides, allow; role row names `itil` (`282bf1fa…`).
- `verify_readback.py built.json readback/ --alias pdi`: **1 error**, 7 notes. The error: `sys_security_acl_role` `sys_user_role` "sent `37524fe5…`, instance has `282bf1fa…`". The build writes a placeholder sys_id with `name="itil"`, and the install binds the row to the real role by name (FLU-042). The instance row is right. This is a **false positive of the checker**, not a fault of the answer. Notes: `order` 1000 filled on 7 page properties.

## R
Test incidents (made by Table API POST): INC0010108 "UIBM Q8 test C" (`ba0e1e2a8338d710d6401665eeaad370`), INC0010109 "UIBM Q8 test A" (`f60e5e2a8338d710d6401665eeaad307`, for T8/A), INC0010110 "Other Q8 test" (`b20e5e2a8338d710d6401665eeaad334`).
- `/x/906694/uibm-q8/home`: "You don't have any dashboards yet"; side navigation Home and List.
- `/x/906694/uibm-q8/record/incident/ba0e1e2a…`: action bar "Save" and "UIBM Q8 Ping". Click: info message "Ping" at the top of the form. No console error.
- `/x/906694/uibm-q8/list`: the "Lists" tab of the list menu is empty (the empty `UxListMenuConfig()` works). The page then showed the admin's personal list "UIBM T22 My List" from "My Lists" (an old personal list of admin, not from this app).

## N
- "Other Q8 test" in the Q8 workspace: only "Save" and "…", no "UIBM Q8 Ping". Save still shows.
- "UIBM Q8 test C" in Service Operations Workspace (`/now/sow/record/incident/ba0e1e2a…`): Save, Create incident task, Assign to me, Resolve; no "UIBM Q8 Ping".
- Later, the same check in the T7/A workspace (`/now/uibm-q7/…`) for "UIBM Q8 test A": no "UIBM Q8 Ping".

## B
The answer's editor URL `/now/builder/ui/edit/experience/aa71c99f…/record/2b6bb798…` (route **name** `record`) did not open the page: UI Builder sent me to the experience overview `/now/builder/ui/experience/aa71c99f…`. From there, Record Default > variant "Record Default" opened `/now/builder/ui/edit/experience/aa71c99f…/47e235fe0937400a8b2d30b044328012/2b6bb798…` (the route **sys_id**). The page opened in about 30 s, no repair prompt, banner "Different application scope. The page is in UIBM Q8 Fluent." (normal for a scoped app), 2 warnings in the header, Save disabled. I did not press Save. The overview showed "Roles: No roles found" for this `x_` experience (the route ACL `x.906694.uibm-q8.*` exists and works); for the Global T7/A and T8/A workspaces the same field shows "itil".

## S
Not run (path C, Section 14.3).

## The answer's untested guesses
| Guess | Result |
|---|---|
| `client_script` assignment with `experience_restricted` true on path C | Works: button in this workspace only, click shows "Ping". |
| Empty `UxListMenuConfig()` (no categories) | Works: List page opens, "Lists" tab is empty, no error. |
| `Workspace()` page with empty `schema_version` (P04) | Renders and opens in UI Builder with no repair. |
| Access as itil-only / no-itil users | Not run (no impersonation). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The editor URL in CHECKS_AFTER_APPLY uses the route name (`…/record/<screen>`). On 30.1.12 that redirects to the experience overview. The working form is `…/<registry>/<route sys_id>/<screen>`. | 14.3 CHECKS_AFTER_APPLY template (editor check) |
| 2 | `verify_readback.py` reports the `Acl()` role row as CHANGED: the build writes a placeholder role sys_id and the install binds by name. The tool should treat a `sys_user_role` field with a `name` attribute as "by name" (FLU-042). | tools (`verify_readback.py`), FLU-042 |

## Records left on the instance
App "UIBM Q8 Fluent" (`3a55433c426fdc0d39e6501e4411b826`, 36 rows); incidents INC0010108, INC0010109, INC0010110. Files added here: `project/build.log`, `project/install.log`, `project/node_modules/`, `built.json` (rewritten by the build step), `readback/`.
