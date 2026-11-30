# T12 path A, named global app ("UIBM W12 Named"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final impersonation step). No hand fix, no rebuild.

Tester run 2026-11-30, about 00:39 to 00:48 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step): `https://dev435256.service-now.com/now/uibm-w12b/home`**

## Pre-flight (all read-only, `now-sdk query -a pdi`, 00:39, before the import)

| # | Check | Read | Match |
|---|---|---|---|
| 1 | App `e50fc91ae89342c9bb1e4b6cf36f6751` exists | name "UIBM Scope Test B GlobalApp", scope `global`, version `0.0.1`, source `global` | yes: the answer's `--scope-version 0.0.1` and `unique_name` prefix `global.` both match. No rebuild. |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` | yes |
| 3 | path `uibm-w12b` free | 0 rows for `uibm-w12*` | yes |
| 4 | experience name free | 0 rows | yes |
| 5 | UI Builder version | 30.1.12 | yes |

## Letters

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `f7ab3ad665d9ce755a4b2341f0dccad8`, application "UIBM Scope Test B GlobalApp". Preview "Succeeded", 0 preview problems, Collisions 0, Total 11. Commit "Succeeded in 1 Second". Local set `7902acb2833c1b10d6401665eeaad363` (complete, application `e50fc91a...`): 11 `sys_update_xml`, log 13 rows all Info. |
| Q | PASS | `verify_readback.py`: RESULT clean, 0/0/0. `sys_metadata`: app config, registry, page and ACL all `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751` (the right app). ACL `now.uibm-w12b.*`: active, admin_overrides, advanced false, allow, `ux_route`, read; role row `beaf5d0b...` = `itil`. |
| R | PASS | Heading "Scope test W12", button "Say hello". Click: light blue info banner "Hello" with icon and dismiss X. No console error. |
| B | PASS | Editor URL opened the page directly. No repair prompt. Blue banner "Different application scope. The page is in UIBM Scope Test B GlobalApp." with "Edit in original scope"; Save disabled (as the answer predicted). Tree: Heading 1, Button 1, no extra group node; client script "UIBM W12 Named Show hello". |
| S | not run | No natural change; the scope banner blocks Save anyway. |
| N | later | Final impersonation step. |

## The answer's untested points, and what happened

- `application_version` `0.0.1` in the set element: matched the app; import clean.
- `sys_app.source` = `global` as the `unique_name` prefix: matched; page properties read back as written.
- Editor "may disable Save with a scope banner": yes, banner and disabled Save.

## Hand fixes
None.

## Prompt problems found
None new.

## Session and browser
Current application (`global`) and update set (`0f069bb055b703102ca070799200e85d`) unchanged (read before and after). One own tab, closed. No impersonation, no sign-out.

## Records left on the instance
11 rows in app `e50fc91ae89342c9bb1e4b6cf36f6751` (ids of `records.json`), retrieved set `f7ab3ad665d9ce755a4b2341f0dccad8`, local set `7902acb2833c1b10d6401665eeaad363`. No incident touched. Added folder `readback/`.
