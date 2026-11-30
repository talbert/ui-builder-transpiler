# Prompt v1.5 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 10:05 to 10:13 Denver. Admin checks only (no impersonation; the N step runs later). Path A: upload, preview, commit in Chrome (own tab). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-y10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_y10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-y10/home` shows "Agent view"; both variants open; banner "Different application scope. The page is in UIBM Y10 Fluent." |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field. On path C the audience `api_name` `x_906694_uibm_y10.UIBM Y10 Agents` is stored as written. On path A the answer names the manifest file the tool printed (`uibm_y10_restricted.manifest.json`), and the file has that name.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_y10a_viewer` (`37f77cfe69e141bca1d543377688126c`) | `https://dev435256.service-now.com/now/uibm-y10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_y10.viewer` (`b74b4101bb2d46a982acf676985cb4e3`) | `https://dev435256.service-now.com/x/906694/uibm-y10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.y10a.viewer` (path A role), `uibm.y10a.agent` (path A role + `itil`), `uibm.y10c.viewer` (path C role), `uibm.y10c.agent` (path C role + `itil`), `uibm.y.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round.

## Compared with v1.0 to v1.4
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Change |
|---|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same; the v1.4 manifest name slip is fixed |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same as v1.2 to v1.4; better than v1.0 |

No regression.

## Hand fixes
None in either run.

## Prompt problems found (tester, plus generator notes read after the results)
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | No alias in the facts, and no rule for that case. Path A wrote `--alias <your alias>` in prose (no saved file); path C made up `uibm-pdi`, saved it in `verify_commands.txt` and gave a `sed` line. That alias does not exist on this machine, so the saved commands fail until the `sed` is run. Give one rule: ask for the alias, or a named placeholder the tool accepts. | 14 intro, CHK-017, "The default" tool table | both |
| T10-2 | (Still open from v1.3 and v1.4.) No tested scoped `sys_user_role` row; the guess `name` `x_906694_uibm_y10.viewer`, `suffix` `viewer` worked again. Print it. | 3.8, FLU-042 | C |
| T10-3 | (Still open from v1.3 and v1.4.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields worked again on both paths. | 3.10, 11.3, P83, Appendix A | both |
| T10-4 | (Still open.) Whether several roles in `role_names` mean "any" or "all" is not stated; both answers used the route ACL for "viewer AND itil". | 11.3, ACC-027 | both |
| T10-5 | Access checks need test users, but the facts allow changes only to test incidents. The prompt does not say what to do (ask, or use existing users). Path A asked for an OK; fine. | 14.3, 13.4.1 | A |
| T10-6 | No naming rule for the second variant's page and screen (ID-023 covers only "default"); no default `order` values for P83 (100/200 only in a test report). | 11.3, ID-023, P83 | both |
| T10-7 | Small: Heading `level` "1" is the default (H.3) but A.2 writes it; "write only non-default properties" disagrees. No effect on the run. | 2.3, H.3, A.2 | C |
| T10-8 | Small: Section 14.4 row-count text assumes the ACL role is an existing role; for a new role the count is still one file per row (17 = 17 files here). | 14.4 | C |

## New platform facts (proved here)
None new. Confirmed again: admin passes the role check of a `role_names` audience and gets the audience variant ("Agent view") on both paths; a scoped role row written with the prefix and `suffix` by Fluent is stored as written; on path C `sys_user_role` and `sys_ux_applicability_m2m_screen` rows count under `sys_metadata` for the app (17 = 17 files). Small note: a retrieved update set's `sys_created_on` (and the "Loaded" field) comes from the file, not from the upload time.

## Records left on the instance
T10/A: the 15 rows, retrieved set `c5b32ceaf612592a491fb8e50a6d74ee`, local set `3da3a27e837c5b10d6401665eeaad353`. T10/C: app "UIBM Y10 Fluent" `64b7056a8d56be9167ff8f8d484d3f07` (17 rows), rollback context `5e23ee3a837c5b10d6401665eeaad3df`. No incident was read or changed. No user was made. Session scope (Global) and update set (Default [Global]) not changed. The tester's second Chrome tab was closed; the first tab left the tester's tab group mid-run (group reset from outside) and could not be closed by the tool. `node_modules` in `T10/C/project` deleted at the end (rebuild with `npm install`).
