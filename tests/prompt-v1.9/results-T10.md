# Prompt v1.9 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:40 to 15:48 Denver. Admin checks only (no impersonation; the N step runs later). Path C was installed first (15:41:56), path A committed second (about 15:44). Path A: upload, preview, commit in Chrome (own tab, closed at the end). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-h10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_h10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-h10/home` shows "Agent view"; banner "Different application scope. The page is in UIBM H10 Fluent." |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field (ACC-014!). On path C the audience `api_name` `x_906694_uibm_h10.UIBM H10 Agents` is stored as written. On path A the answer names the manifest file the tool printed (`uibm_h10_restricted.manifest.json`, the file in the folder). Every saved command file holds `-a pdi` (12 of 12 in each); the path A URL file has the real host in all 12 URLs. No placeholder, no invented alias. No hand fix on either path. The session's current application and update set were not changed.

The two runs share the path `uibm-h10` (Global `/now/` and scoped `/x/906694/`); no clash at install or at run time.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_h10a_viewer` (`0b0b6ebbf82f4e398e70f5a4e6358f56`) | https://dev435256.service-now.com/now/uibm-h10/home | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_h10.viewer` (`ca9723b39cd444a7baf31c32ea74c3e0`) | https://dev435256.service-now.com/x/906694/uibm-h10/home | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.h10a.viewer` (path A role), `uibm.h10a.agent` (path A role + `itil`), `uibm.h10c.viewer` (path C role), `uibm.h10c.agent` (path C role + `itil`), `uibm.h.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round. "Access Denied" means the tab title "Access Denied" and the text "Security constraints prevent access to requested page".

## Compared with v1.0 to v1.8
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Change |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | PASS (admin checks) | same; no regression |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | PASS (admin checks) | same as v1.2 to v1.8; better than v1.0; no regression |

## Prompt problems found by the tester
None from the runs. The generators' notes name gaps that did not break anything here (see the result files): no Appendix A template for the audience link row `sys_ux_applicability_m2m_screen` (Sections 3.10, 11.3); the scoped role name form `x_<code>_<app>.<suffix>` on path C is not stated in words (Sections 3.8, 6.3, FLU-042), and this run shows the full form works; no "new role name is free" row in the pre-flight table (Sections 0.2, 15.3); AND of two roles in one audience is not defined (ACC-027); Section 11.3 still marks the non-admin variant view `[PARTLY_TESTED]` while Section 0.3 says it was checked.

## New platform facts
None new. Confirmed again: a `Record()` of `sys_user_role` with the full scoped name and `suffix` is stored as written in the app scope, and `Acl()` binds its role row by name to that new role.
