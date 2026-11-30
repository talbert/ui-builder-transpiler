# T12 / A-scoped: "UIBM V12 Scoped" (update set XML, scoped app "UIBM Scope Test A", `x_906694_uibm_a`), result

**Status: PASS** (I, Q, R, B; no hand fix). S not run. N is for the later impersonation step.
Pre-flight had 1 mismatch (app version); the answer itself gives the rebuild command for that case, so the rebuild is a user step of the answer, not a hand fix.
Tester run 2026-11-29, about 19:30 to 19:41 Denver. dev435256, UI Builder 30.1.12, admin.

**Page URL (for the N step):** `https://dev435256.service-now.com/x/906694/uibm-v12a/home`

| Letter | Status | Note |
|---|---|---|
| I | PASS | (After the answer's own rebuild with version 0.0.1.) Preview "Succeeded", 0 preview problems, Collisions 0, Total 11. Commit OK. Local set complete, application = the app, 11 rows, log 13 rows, all Info. |
| Q | PASS | `verify_readback.py` RESULT clean (0/0/0). All 11 rows: `sys_scope` = `sys_package` = `6388e0404f5e45199962da3ba184869c` (the right app). |
| R | PASS | Heading "Scope test V12", button "Show message"; click shows info message "Hello" (light blue, info icon, dismiss X). No console error. |
| B | PASS | Editor by URL: banner "Different application scope. The page is in UIBM Scope Test A." with "Edit in original scope"; read-only; no repair prompt. Tree Heading 1, Button 1, no group node; client script "UIBM V12 Scoped Show Hello"; Button clicked > Execute - Client script. Overview: `/x/906694/uibm-v12a/`, scope "UIBM Scope Test A", Workspace App Shell, Roles "No roles found" (the answer said both "No roles found" and "itil" are normal, ACC-014!). |
| S | not run | No natural change. |
| N | later | Impersonation step. |

## Pre-flight (answer.md)
| # | Check | Expect | Seen |
|---|---|---|---|
| 1 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same |
| 2 | Company code `glide.appcreator.company.code` | `906694` | `906694` |
| 3 | App `6388e0404f5e45199962da3ba184869c` (confirmed it still exists, `now-sdk query -a pdi`) | name "UIBM Scope Test A", scope and source `x_906694_uibm_a`, **version 1.0.0** | name, scope, source as expected; **version 0.0.1** -> mismatch |
| 4 | Path `uibm-v12a` free | no `x_906694_*` row | 0 rows |
| 5 | UI Builder version | 30.1.12 | 30.1.12 |

Action for check 3, as the answer says ("if `version` is not `1.0.0`, rebuild with those values"):
`python3 -I ../../../../prompt/tools/to_update_set.py records.json -o uibm_v12_scoped.xml --name "UIBM V12 Scoped" --scope-id 6388e0404f5e45199962da3ba184869c --scope-name "UIBM Scope Test A" --scope-string x_906694_uibm_a --scope-version 0.0.1` -> 11 rows, check_update_set RESULT clean (1 note U13). Only the set element changed (`application_version` 0.0.1, new set sys_id and dates). The model's file is kept as `uibm_v12_scoped.orig-1.0.0.xml`.

## I, Q details
- Retrieved set `df052085a6d5e516da8b5168d01305fa` (application = the app, `application_version` 0.0.1) -> previewed -> committed.
- Local set `ae9b13ee83701b10d6401665eeaad39c`, application `6388e0404f5e45199962da3ba184869c`. Log starts "Starting update load ... UIBM V12 Scoped in scope UIBM Scope Test A".
- ACL `f91446a38765439e8aab110921f518e3` `x.906694.uibm-v12a.*` read back as written; role row -> `itil`.

## The answer's untested points, and what happened
| Point | Result |
|---|---|
| `application_version` default 1.0.0 (the app is 0.0.1) | Pre-flight caught it; rebuilt per the answer. Whether 1.0.0 would also import clean in an `x_` scope was **not** tested (the rebuilt file was imported). |
| Vendor part 906694 = company code | Equal; run time used the `x.906694.` ACL name with no problem for admin. |
| `api.emit` page notification inside an `x_` scope ("not named in the evidence") | Works: message "Hello" shows. |
| Look of `status` `info` | Light blue banner, info icon, dismiss X. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The model still defaults `application_version` to `1.0.0` for an existing `x_` app, so the pre-flight fails on a normal 0.0.1 app and the user must rebuild. The named-app answer of the same test left it empty instead. The prompt should give one rule for both cases: leave `application_version` empty (or read it in the pre-flight with no default). This is the same finding as v1.0 problem 1; v1.2 fixed it only for the named global app. | 1.2 (set element), CHK-002!, 15.3 |

## sys_ids created
The 11 row sys_ids of `answer.md`, unchanged. Retrieved set `df052085a6d5e516da8b5168d01305fa`, local set `ae9b13ee83701b10d6401665eeaad39c`.

## Files changed in this folder
`uibm_v12_scoped.xml` rebuilt with `--scope-version 0.0.1` (answer's step); original kept as `uibm_v12_scoped.orig-1.0.0.xml`. Added `readback/`.

## Session state
Current application (Global) and update set (Default [Global]) not changed. Own tab opened and closed. No impersonation.
