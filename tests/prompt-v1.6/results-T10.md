# Prompt v1.6 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 11:46 to 11:54 Denver. Admin checks only (no impersonation; the N step runs later). Path A: upload, preview, commit in Chrome (own tab, closed at the end). Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-m10/home` shows "Agent view"; both variants open in the editor with no repair prompt; the Agent variant shows the audience "UIBM M10 Agents". |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_m10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-m10/home` shows "Agent view"; both variants open; banner "Different application scope. The page is in UIBM M10 Fluent." |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field. On path C the audience `api_name` `x_906694_uibm_m10.UIBM M10 Agents` is stored as written. On path A the answer names the manifest file the tool printed (`uibm_m10_restricted.manifest.json`); the file has that name, and a re-run of the tool printed the same name. Every saved command file holds `-a pdi` (12 of 12 in each); no placeholder, no invented alias.

One event on path A, not a fault of the answer: the first Commit failed with "Another update operation is being performed: Committing update set: UIBM M7 Workspace. Try again when it is completed." (another tester). A second Commit after that one ended worked. No hand fix.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_m10a_viewer` (`465d4cbd45a9451c9160826ae1a9c816`) | `https://dev435256.service-now.com/now/uibm-m10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_m10.viewer` (`3761bd9d0f7f4632ae2b1dca67b0040a`) | `https://dev435256.service-now.com/x/906694/uibm-m10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.m10a.viewer` (path A role), `uibm.m10a.agent` (path A role + `itil`), `uibm.m10c.viewer` (path C role), `uibm.m10c.agent` (path C role + `itil`), `uibm.m.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round.

## Compared with v1.0 to v1.5
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Change |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks; N later) | PASS (admin checks) | same |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks; N later) | PASS (admin checks) | same as v1.2 to v1.5; better than v1.0. Better than v1.5 on the alias: v1.5 path C invented the alias `uibm-pdi` and needed a `sed`; v1.6 uses `pdi` everywhere. |

No regression.

## Hand fixes
None in either run.

## Prompt problems found (tester, plus generator notes read after the results)
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | (Still open from v1.3 to v1.5.) No tested template for a scoped `sys_user_role` row; 3.8 says "the platform gives the role name the scope prefix", but a Fluent install runs no business rule (FLU-004!). The guess `name` `x_906694_uibm_m10.viewer`, `suffix` `viewer` worked again. Print it. | 3.8, FLU-042 | C |
| T10-2 | (Still open.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields (`active`, `applicability`, `order`, `screen`) worked again on both paths. Also no update set type label in the tool (it writes the table name; no preview problem). | 3.10, 11.3, P83, Appendix A | both |
| T10-3 | FLU-043 rename list (scope taken) misses the scoped role name and the `Acl()` `roles` entry. The path C answer added them by hand. | 14.2 step 0, 15.3, E.11 | C |
| T10-4 | No "new role name is free" pre-flight for path A, and no word on what a commit does when the role name exists. The path A answer added the check by analogy. | 0.2, 3.8, 15.3 | A |
| T10-5 | (Still open.) Whether several roles in `role_names` mean "any" or "all" is not stated; both answers used the route ACL for "viewer AND itil" and `role_names` `itil`. | 11.3, ACC-027 | both |
| T10-6 | (Still open.) No default `order` values for P83 (100/200 only in a test report); A.1 shows screen order 0. | 11.3, P83, A.1 | both |
| T10-7 | No printed reference form for a NEW role in the record list (ACC-037 covers only an existing role). `{"value": "<sys_id>", "name": "<role>"}` worked. | 3.8, ACC-037 | C |
| T10-8 | The read index row "Access and roles" points to the A.5 audience row, which is a list audience (`role_names` `itil,admin`), not a variant audience. | read index, A.5, 11.3 | A |
| T10-9 | Small: the path C apply steps say "`npm install` has run"; the plan deletes `node_modules` after each group, so the steps should say to run it. | 14.4 | C |
| T10-10 | Small, shared instances only: a Commit can fail with "Another update operation is being performed"; retry after the other commit ends. Not in the apply steps. | 14.2 | A |

Generator note C-6 (are `sys_security_acl_role` and `sys_ux_applicability_m2m_screen` children of `sys_metadata`?) is answered by this run: yes, both count, 17 rows = 17 files.

## New platform facts (proved here)
None new. Confirmed again: admin passes the role check of a `role_names` audience and gets the audience variant ("Agent view") on both paths; a scoped role row written with the prefix and `suffix` by Fluent is stored as written; on path C `sys_user_role`, `sys_security_acl_role` and `sys_ux_applicability_m2m_screen` rows count under `sys_metadata` for the app (17 = 17 files). Only one update set commit runs at a time on an instance: a second commit fails at once with "Another update operation is being performed: Committing update set: <name>" and leaves the set in Previewed; a retry after the first ends works.

## Records left on the instance
T10/A: the 15 rows, retrieved set `151c2eacb5551d0ebfdec790eb67ce7c`, local set `acaab6f683b09b10d6401665eeaad335`. T10/C: app "UIBM M10 Fluent" `aebf78fa7a5afe8c68994890b2d9c192` (17 rows), rollback context `3a0ab6b283b09b10d6401665eeaad309`. No incident was read or changed. No user was made. Session scope (Global) and update set (Default [Global]) not changed. The tester's Chrome tab was closed. `node_modules` in `T10/C/project` deleted at the end (rebuild with `npm install`).
