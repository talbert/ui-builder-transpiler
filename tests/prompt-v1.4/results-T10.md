# Prompt v1.4 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 01:47 to 01:53 Denver. Admin checks only (no impersonation; the N step runs later). Path A: upload, preview, commit in Chrome (own tab, closed at the end). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-x10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_x10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-x10/home` shows "Agent view"; both variants open. |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_x10a_viewer` (`58cb9469486a4bbfbb8c15c4a0ce5692`) | `https://dev435256.service-now.com/now/uibm-x10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_x10.viewer` (`aac594e301f748c2bdd9f02508b47ce4`) | `https://dev435256.service-now.com/x/906694/uibm-x10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.x10a.viewer`, `uibm.x10a.agent` (path A role, + `itil`), `uibm.x10c.viewer`, `uibm.x10c.agent` (path C role, + `itil`), `uibm.x.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round. The path C role name has the same form as v1.3 (`<scope>.viewer`).

## Compared with v1.0 to v1.3
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Change |
|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (admin checks, N passed) | PASS (admin checks, N passed) | PASS (admin checks) | same |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (admin checks, N passed) | PASS (admin checks, N passed) | PASS (admin checks) | same as v1.2 and v1.3; better than v1.0 |

No regression. The v1.3 problem T10-1 (trap 18 said an audience `api_name` is not stored) is fixed in trap 18 and ID-027, but SCR-012 still says the opposite (T10C-2 below). v1.3 problems T10-2, T10-3 and T10-4 are still open (the generators hit them again).

## Hand fixes
None in either run.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | SCR-012 still says a stored `api_name` on `sys_ux_applicability` is "a calculated field" and not to rely on it. Trap 18 and ID-027 now say a written audience `api_name` is stored as written (true again here on path C, and on path A as `global.UIBM X10 Agents`). Make SCR-012 agree. | E (SCR-012), 6.5 trap 18, ID-027 | T10/C |
| T10-2 | (Still open from v1.3 T10-2.) No tested scoped `sys_user_role` row. The guess `name` `x_906694_uibm_x10.viewer`, `suffix` `viewer` worked again. Print it. | 3.8, FLU-042 | T10/C |
| T10-3 | (Still open from v1.3 T10-3.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields in words worked on both paths again. | 3.10, 11.3, P83, Appendix A | both |
| T10-4 | (Still open from v1.3 T10-4.) Section 11.3 still marks the non-admin views of PV1-T10 as not checked; Section 0.3 says they passed. | 0.3, 11.3 | both |
| T10-5 | (Generator notes.) The prompt does not say whether several roles in `role_names` mean "any" or "all"; both answers used the route ACL to get "viewer AND itil". | 11.3, ACC-027 | both |
| T10-6 | (Generator notes, answered here.) Section 14.4 does not say which tables count in `sys_metadata`. This run: `sys_user_role` and `sys_ux_applicability_m2m_screen` do (17 rows = 17 files). | 14.4 | T10/C |
| T10-7 | Small: path A answer names the manifest `uibm_x10_restricted.xml.manifest.json`; the file is `uibm_x10_restricted.manifest.json`. | 14 | T10/A |

## New platform facts (proved here)
None new. Confirmed again: admin passes the role check of a `role_names` audience and gets the audience variant ("Agent view") on both paths. Small new detail: on path C, `sys_user_role` and `sys_ux_applicability_m2m_screen` rows count under `sys_metadata` for the app (17 = 17 files).

## Records left on the instance
T10/A: the 15 rows, retrieved set `e5781aa3e65caf1d34101649e738f71e`, local set `5f4134f683fc1b10d6401665eeaad3d6`. T10/C: app "UIBM X10 Fluent" `f73cf554793f9f8c1752e4946714607e` (17 rows), rollback context `37e0b4f283fc1b10d6401665eeaad331`. No incident was read or changed. No user was made. Session scope (Global) and update set preference not changed. The tester's Chrome tab was closed.
