# Prompt v1.3 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 00:36 to 00:45 Denver. Admin checks only (no impersonation; the N step runs later). Path A: upload, preview, commit in Chrome (own tab, closed at the end). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-w10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_w10.viewer` stored and bound to the ACL; read-back clean (1 V02 note, expected); `/x/906694/uibm-w10/home` shows "Agent view"; both variants open. |

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_w10a_viewer` (`031985920a1844f2a82f9fd4f369fc9c`) | `https://dev435256.service-now.com/now/uibm-w10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_w10.viewer` (`fd07c67889a549a08aae015f155cb5de`) | `https://dev435256.service-now.com/x/906694/uibm-w10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.w10a.viewer`, `uibm.w10a.agent` (path A role, + `itil`), `uibm.w10c.viewer`, `uibm.w10c.agent` (path C role, + `itil`), `uibm.w.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round. Note: the path C role name has a new form in v1.3 (`<scope>.viewer`; v1.2 had `<scope>.uibm_v10_viewer`).

## Compared with v1.0, v1.1 and v1.2
| Run | v1.0 | v1.1 | v1.2 | v1.3 | Change |
|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (admin checks) | PASS (admin checks) | same |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (admin checks) | PASS (admin checks) | same as v1.2; better than v1.0 |

No regression. The v1.2 prompt problem T10-1 (path C pre-flight did not check that the audience name is free) is fixed: the v1.3 path C answer checks it. In v1.2 the path C editor banner changed between two opens ("Private application scope" then "Different application scope"); here both opens showed "Different application scope. The page is in UIBM W10 Fluent." with "Edit in original scope".

## Hand fixes
None in either run.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | Section 6.5 trap 18 says an audience `api_name` is shown, not stored, and the answer marks it `[PARTLY_TESTED]`. On path C it was stored exactly as written (`x_906694_uibm_w10.UIBM W10 Agents`), here and in v1.2. Narrow the trap or mark the path C audience row as tested. | 6.5 trap 18, 3.10 | T10/C |
| T10-2 | (From the generator notes, confirmed by this run.) The prompt prints no tested scoped `sys_user_role` row; the generator had to guess the name form. The guess `name` `x_906694_uibm_w10.viewer`, `suffix` `viewer`, written in full in the source, was stored as written and `Acl()` bound to it. Print this row as tested. | 3.8, 6.2, FLU-042 | T10/C |
| T10-3 | (From the generator notes, confirmed.) No template row for `sys_ux_applicability_m2m_screen`; the four fields given in words (`screen`, `applicability`, `order` 0, `active`) imported and read back as written on both paths. Print it as a tested row. | 3.10, 11.3, P83, Appendix A | T10/A, T10/C |
| T10-4 | (From the generator notes.) Section 0.3 and Section 11.3 disagree on whether the non-admin views of PV1-T10 were tested. Settle after this rerun's N step. | 0.3, 11.3 | both |

## New platform facts (proved here)
None new. Confirmed again: admin passes the role check of a `role_names` audience and gets the audience variant ("Agent view") on both paths.

## Records left on the instance
T10/A: the 15 rows, retrieved set `602aa9481fb878a25d88b3c2d887927b`, local set `aa61e4be83f81b10d6401665eeaad3c6`. T10/C: app "UIBM W10 Fluent" `fd749aadab08a3cd3903f2dbb5b00481` (17 rows), rollback context `47e02cba83f81b10d6401665eeaad339`. No incident was read or changed. No user was made. Session scope (Global) and update set (Default [Global]) not changed. The tester's Chrome tab was closed.
