# T12 path A, x_ app ("UIBM W12 Scoped"): result

**Status: PASS** (I, Q, R, B pass; S not run; N later by the final impersonation step). No hand fix, no rebuild, 0 pre-flight mismatches.

Tester run 2026-11-30, about 00:39 to 00:48 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step): `https://dev435256.service-now.com/x/906694/uibm-w12a/home`**

## Pre-flight (all read-only, `now-sdk query -a pdi`, 00:39, before the import)

| # | Check | Read | Match |
|---|---|---|---|
| 1 | App `6388e0404f5e45199962da3ba184869c` exists | name "UIBM Scope Test A", scope `x_906694_uibm_a`, version `0.0.1`, source `x_906694_uibm_a` | yes (version, name, source all as built). No rebuild. |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` | yes |
| 3 | company code | `906694` | yes |
| 4 | path `uibm-w12a` free | 0 rows | yes |
| 5 | name free | 0 rows | yes |
| 6 | UI Builder version | 30.1.12 | yes |
| 7 | Heading / Button | both present | yes |

## Letters

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set `5e2d1e1e6d2218c2cbc49966b3f570a7`, application "UIBM Scope Test A". Preview "Succeeded", 0 preview problems, Collisions 0, Total 11. Commit "Succeeded in 1 Second". Local set `52322836833c1b10d6401665eeaad310` (complete, application `6388e040...`): 11 `sys_update_xml`, log 13 rows all Info. |
| Q | PASS | `verify_readback.py`: RESULT clean, 0/0/0. `sys_metadata`: app config, registry, page and ACL all `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` (the right app). ACL `x.906694.uibm-w12a.*`: active, admin_overrides, advanced false, allow, `ux_route`, read; role row `d7576813...` = `itil`. |
| R | PASS | Heading "Scope test W12", primary button "Say hello". Click: light blue info banner "Hello" with icon and dismiss X. No console error. |
| B | PASS | Editor opened the page directly. No repair prompt. Banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; Save disabled. Tree: Heading 1, Button 1, no extra group node; client script "UIBM W12 Scoped Show hello". |
| S | not run | No natural change; Save is disabled in this scope view. |
| N | later | Final impersonation step. |

## The answer's untested points, and what happened

- `application_version` `0.0.1` (best value, with a required pre-flight): matched the app this time, so no rebuild was needed.
- `unique_name` prefix `x_906694_uibm_a.` (= `sys_app.source`): matched, read back as written.
- ACL name `x.906694.uibm-w12a.*` when the company code equals the vendor part: the ACL is active and allow; admin opens the page. Role behaviour for non-admin users is left to the N step.
- `api.emit` notification in an `x_` app by update set: works (as in v1.2).

## Hand fixes
None.

## Prompt problems found
None new. The v1.2 problem T12-1 (version guess 1.0.0 for an `x_` app) did not happen: the answer used 0.0.1 and made the version pre-flight required, with a rebuild command.

## Session and browser
Current application (`global`) and update set (`0f069bb055b703102ca070799200e85d`) unchanged. One own tab, closed. No impersonation, no sign-out.

## Records left on the instance
11 rows in app `6388e0404f5e45199962da3ba184869c` (ids of `records.json`), retrieved set `5e2d1e1e6d2218c2cbc49966b3f570a7`, local set `52322836833c1b10d6401665eeaad310`. No incident touched. Added folder `readback/`.
