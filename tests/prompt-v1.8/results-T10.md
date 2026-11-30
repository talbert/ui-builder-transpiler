# Prompt v1.8 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:29 to 14:40 Denver. Admin checks only (no impersonation; the N step runs later). Path A was applied first (commit about 14:31), path C second (install 14:35). Path A: upload, preview, commit in Chrome (own tabs). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-j10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_j10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-j10/home` shows "Agent view"; banner "Different application scope. The page is in UIBM J10 Fluent." |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field (ACC-014!). On path C the audience `api_name` `x_906694_uibm_j10.UIBM J10 Agents` is stored as written. On path A the answer names the manifest file the tool printed (`uibm_j10_restricted.manifest.json`); a re-run of the tool printed the same name. Every saved command file holds `-a pdi` (12 of 12 in each); no placeholder, no invented alias. New in v1.8: the path A URL file has the real host `dev435256.service-now.com` in all 12 URLs (v1.7 had `<instance>`, T10-3 of v1.7 is fixed).

The two runs share the path `uibm-j10` (Global `/now/` and scoped `/x/906694/`) and the audience name "UIBM J10 Agents" (two scopes). The path C pre-flight found the path A rows; its answer says both are no clash, and the install and both pages worked.

B note: on path C, a second open of the default variant stayed on "Loading..." for more than 70 s while many testers used the instance; the first open had shown the tree with Heading 1 and the banner, with no repair prompt.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_j10a_viewer` (`95937f58c00b4e72b272d05d62647822`) | `https://dev435256.service-now.com/now/uibm-j10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_j10.viewer` (`4b6aa7ab4e0e4198a55d9470e5c5fea4`) | `https://dev435256.service-now.com/x/906694/uibm-j10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.j10a.viewer` (path A role), `uibm.j10a.agent` (path A role + `itil`), `uibm.j10c.viewer` (path C role), `uibm.j10c.agent` (path C role + `itil`), `uibm.j.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round. "Access Denied" means the tab title "Access Denied" and the text "Security constraints prevent access to requested page".

## Compared with v1.0 to v1.7
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Change |
|---|---|---|---|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same; a little better (real host in the URL file; answer says to use `now-sdk` when it answers) |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same as v1.2 to v1.7; better than v1.0 |

No regression.

## Hand fixes
None in either run.

## Prompt problems found (tester, plus generator notes read after the results)
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | `sys_ux_applicability_m2m_screen` has no template row; both answers wrote four fields (`applicability`, `screen`, `order` 0, `active`). This worked again on both paths (no V06 note on path A). Print it as a tested template. | 3.10, 11.3, P83, App. A.5 | A, C |
| T10-2 | No "new role name is free" pre-flight read and no rule for what a path A commit does with an existing role name. The answer added its own read. Add it to 15.3. | 0.2, 3.8, 15.3 | A |
| T10-3 | The `x_` role name form (`x_<code>_<app>.viewer`, `suffix` `viewer`) is not printed; it is a guess that works in every run since v1.2. Print it as tested. | 3.8, FLU-042, A.1.1 | C |
| T10-4 | Small: the path A answer quotes the tool's `wrote` line but not its `manifest:` line. | 14.1 | A |

## Browser and session
Own tabs only. Two of my tabs dropped out of the tool's tab group while other testers worked, so the tool could not close them; they may still be open. My last tab was closed. The session's current application (Global) and update set (Default [Global]) were not changed.

## Records left on the instance
T10/A: the 15 rows, retrieved set `635030b6f8527dbf44a0f78878d05ad0`, local set `9dbf533683b89b10d6401665eeaad300`. T10/C: app `7a3a1df75bf115348604bc36f7d1dc79` "UIBM J10 Fluent" (17 rows), rollback context `70906f7e83b89b10d6401665eeaad30f`. No incident was read or changed.
