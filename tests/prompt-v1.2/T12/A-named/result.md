# T12 / A-named: "UIBM V12 Named" (update set XML, named global app "UIBM Scope Test B GlobalApp"), result

**Status: PASS** (I, Q, R, B; no hand fix). S not run. N is for the later impersonation step.
Tester run 2026-11-29, about 19:30 to 19:41 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step):** `https://dev435256.service-now.com/now/uibm-v12b/home`

| Letter | Status | Note |
|---|---|---|
| I | PASS | Preview "Succeeded", 0 preview problems, Collisions 0, Total 11. Commit "Succeeded in 1 Second". Local set complete, application = the app, 11 `sys_update_xml` rows, log 13 rows, all Info. |
| Q | PASS | `verify_readback.py` RESULT clean (0/0/0). All 11 rows: `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` (the right app). |
| R | PASS | Heading "Scope test V12", button "Show message"; click shows info message "Hello" (light blue, info icon, dismiss X). No console error. |
| B | PASS | Editor by URL: banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; read-only; no repair prompt. Tree Heading 1, Button 1, no group node; client script "UIBM V12 Named Show hello"; Button clicked > Execute - Client script. Overview: `/now/uibm-v12b/`, scope "UIBM Scope Test B GlobalApp", Workspace App Shell, Roles `itil`. |
| S | not run | No natural change (a Save would need "Edit in original scope", which changes the session's application). |
| N | later | Impersonation step. |

## Pre-flight (answer.md)
| # | Check | Expect | Seen |
|---|---|---|---|
| 1 | UI Builder version | 30.1.12 | 30.1.12 |
| 2 | App `e50fc91ae89342c9bb1e4b6cf36f6751` (confirmed it still exists, `now-sdk query -a pdi`) | name "UIBM Scope Test B GlobalApp", scope `global`; if `source` is not `global`, rebuild B | name and scope as expected, `source` `global`, version 0.0.1. No rebuild. |
| 3 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same |
| 4 | Path `uibm-v12b` free | no `/now/` row | 0 rows |
| 5 | Names free (`sys_ux_app_config nameSTARTSWITHUIBM V12`) | empty | empty |
All pre-flight checks matched the answer's defaults. (In v1.0 this run had 2 mismatches.)

## I, Q details
- Retrieved set `6395eb6e617286e82d9a445ab94d3d84` (application = the app, `application_version` empty) -> previewed -> committed.
- Local set `607bdb6e83701b10d6401665eeaad337`, application `e50fc91ae89342c9bb1e4b6cf36f6751`. Log starts "Starting update load ... UIBM V12 Named in scope UIBM Scope Test B GlobalApp".
- `unique_name` read back: `global.111aa28d6ba645c3b49124883a836d01.root.global.chrome_header` / `chrome_footer` (the `sys_app.source` prefix; v1.0 had the app sys_id here).

## The answer's untested points, and what happened
| Point | Result |
|---|---|
| `application_version` left empty in the set element ("harmless", CHK-002!) | Import, preview and commit clean. |
| `sys_app.source` = `global` default for `unique_name` | Matched the target; kept as written. |
| Access refusal for a user without `itil` in a named global app (`[PARTLY_TESTED]`) | Not run here (later N step). |
| "Select the app before any Save" | Not needed for the read-only B check; the editor opened read-only with "Edit in original scope". |

## Hand fixes
None.

## Prompt problems found
None new. Note: CHECKS 6 says "The experience lists ... Roles: itil" and it did.

## sys_ids created
The 11 row sys_ids of `answer.md`, unchanged. Retrieved set `6395eb6e617286e82d9a445ab94d3d84`, local set `607bdb6e83701b10d6401665eeaad337`.

## Session state
Current application (Global) and update set (Default [Global]) not changed. Own tab opened and closed. No impersonation.
