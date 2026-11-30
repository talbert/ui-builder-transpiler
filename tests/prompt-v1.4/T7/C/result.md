# T7 path C (Fluent), result

**Status: PASS.** Tester run 2026-11-30, about 01:39 to 01:47 Denver. dev435256, UI Builder 30.1.12, alias `pdi`, SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", no `ERROR` in `build.log`, no delete folder, 32 files. `check_page.py --copied`: RESULT clean (notes only). Install: "Installation completed" (rollback context `9d1fa47a83bc1b10d6401665eeaad342`). `syslog` "Duplicate entry" in the last 15 minutes: empty. |
| Q | PASS | `sys_metadata` in scope `fc4d077feb847ea7ffe2e88a41d00c69`: 32 rows. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is bound by name to `itil` `282bf1fac6112285017366cb5f867469`, as the answer said). |
| R | PASS | `/x/906694/uibm-x7/list` > Lists tab: category "UIBM X7 Incidents" > "UIBM X7 Active incidents" (197 rows, all state New or In Progress). A click on INC0010159 "UIBM X7 test C" opened `/x/906694/uibm-x7/record/incident/d5bf607e83bc1b10d6401665eeaad301` in a sub-tab with the full incident form. |
| B | PASS | Editor URL of the answer opened the record page in about 30 s. No repair prompt. Warnings badge 2 (stock page). |
| S | not run | No natural change. The editor banner says: "Different application scope. The page is in UIBM X7 Fluent." with a button "Edit in original scope". |
| N | not asked | Access by impersonation is for the final N step (PLAN.md). |

## Pre-flight (all read-only, all as expected)
`sys_app` / `sys_scope` for `x_906694_uibm_x7`: empty. Company code `906694`. UI Builder `30.1.12`. No registry with path `uibm-x7`. `itil` = `282bf1fac6112285017366cb5f867469`. No audience "UIBM X7 Agents".

## What I saw
- The list page first opened on the "My Lists" tab (an admin personal list "UIBM T22 My List" from an older test). The "Lists" tab holds our category and list. This is the stock List page; not a fault of the output.
- The first open of `/x/906694/uibm-x7/list` showed only a spinner for over 30 s; a reload opened it in about 10 s. Other testers used the instance at the same time.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| A row click opens the workspace record page (stock List page behaviour, no rule row in the prompt) | True |
| `Applicability()` has no `api_name`; leave it out | Built and installed clean; read-back clean |
| `Acl()` with no `active`/`admin_overrides`/`decision_type` builds them as true/true/allow | Read-back clean |
| `check_page.py` without `--copied` gives errors; with `--copied` only notes | True (RESULT clean with `--copied`) |

## Hand fixes
None.

## Prompt problems found
None in this run.

## Records made
App `fc4d077feb847ea7ffe2e88a41d00c69` (32 rows). Incident INC0010159 "UIBM X7 test C" (Table API). Added: `project/build.log`, `project/install.log`, `project/dist/built-records.json` (rebuilt), `readback/`.
