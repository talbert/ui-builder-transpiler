# Prompt v1.7 full rerun, test T10 (Access): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:25 to 13:33 Denver. Admin checks only (no impersonation; the N step runs later). Path C was applied first (13:26), path A second (13:28). Path A: upload, preview, commit in Chrome (own tab, closed at the end). Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T10/A/result.md` and `T10/C/result.md`.

## Summary

| Run | I | Q | R (admin) | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T10/A | PASS | PASS | PASS | PASS | not run | later | **PASS** (admin checks) | 15 rows; preview 0 problems, 0 collisions; log 17 rows all Info; read-back clean (0 notes); `/now/uibm-n10/home` shows "Agent view"; both variants open in the editor with no repair prompt. |
| T10/C | PASS | PASS | PASS | PASS | not run (banner noted) | later | **PASS** (admin checks) | Build and install clean; 17 rows; own role `x_906694_uibm_n10.viewer` stored and bound to the ACL; audience `api_name` stored as written; read-back clean (1 V02 note, expected); `/x/906694/uibm-n10/home` shows "Agent view"; both variants open; banner "Different application scope. The page is in UIBM N10 Fluent." |

Both answers check the route ACL rows (`sys_security_acl` + `sys_security_acl_role`), not the UI Builder Roles field (ACC-014!). On path C the audience `api_name` `x_906694_uibm_n10.UIBM N10 Agents` is stored as written. On path A the answer names the manifest file the tool printed (`uibm_n10_restricted.manifest.json`); the file has that name, and a re-run of the tool printed the same name. Every saved command file holds `-a pdi` (12 of 12 in each); no placeholder, no invented alias. The path A URL file keeps `<instance>` in each URL (the generator says the prompt has no question for the host; see T10-3).

The two runs share the path `uibm-n10` (Global `/now/` and scoped `/x/906694/`) and the audience name "UIBM N10 Agents" (two scopes). The path A pre-flight found the path C rows; its answer says both are no clash (ID-006!, ID-029), and the import and both pages worked.

## For the N step
| Path | Role (sys_id) | Page URL | Viewer-only user | Viewer + itil user | itil-only user | admin |
|---|---|---|---|---|---|---|
| A | `uibm_n10a_viewer` (`7626f70248a9463fbf61b6d0ae36cdac`) | `https://dev435256.service-now.com/now/uibm-n10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |
| C | `x_906694_uibm_n10.viewer` (`b904f8d367234a5aaf4051b70bdb9d4c`) | `https://dev435256.service-now.com/x/906694/uibm-n10/home` | "Viewer view" | "Agent view" | Access Denied | "Agent view" (seen) |

Test users from the plan: `uibm.n10a.viewer` (path A role), `uibm.n10a.agent` (path A role + `itil`), `uibm.n10c.viewer` (path C role), `uibm.n10c.agent` (path C role + `itil`), `uibm.n.itil` (`itil` only). A user with only the path A role should be refused on the path C page, and the other way round. "Access Denied" means the tab title "Access Denied" and the text "Security constraints prevent access to requested page".

## Compared with v1.0 to v1.6
| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Change |
|---|---|---|---|---|---|---|---|---|---|
| T10/A | PASS (admin checks; N passed later) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same |
| T10/C | PARTIAL (role row dropped: same role name as path A) | not rerun | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (with N) | PASS (admin checks) | same as v1.2 to v1.6; better than v1.0 |

No regression. New in v1.7 path A: the read-back default is browser list URLs (`readback_urls.txt`), with the global `now-sdk` commands as a second file. The URLs give the rows on the instance; the tester used the `now-sdk` file because the browser tool cannot save pages (see T10-1).

## Hand fixes
None in either run.

## Prompt problems found (tester, plus generator notes read after the results)
| # | Problem | Section | Run |
|---|---|---|---|
| T10-1 | New in v1.7: the path A read-back default means opening 12 URLs and saving each page as a file by hand. A browser automation tool may not be able to save them (here its output is cut near 1000 characters and base64 is blocked). The global `now-sdk` way worked at once. Say: when `now-sdk --version` answers, use the `--global` commands first; the URLs are for a user with no `now-sdk`. | 14.1, 14.5, 15.1.1 A9 | A |
| T10-2 | A8 vs A9: a given alias does not say whether `now-sdk` is global. The answer gave both files (good), but the prompt should say what a given alias implies. | 15.1.1 A8/A9 | A |
| T10-3 | No ask-first question for the instance host, so every list URL keeps `<instance>`; the prompt forbids a placeholder alias but says nothing about this placeholder. | 15.1.1, 14.5 | A |
| T10-4 | (Still open.) No "new role name is free" and no "route ACL name is free" row in the pre-flight; both answers added them by themselves. Nothing says what a commit does with a role whose name exists. | 0.2, 3.8, 15.3 | A, C |
| T10-5 | (Still open.) No tested template for a scoped `sys_user_role` row; the guess `name` `x_906694_uibm_n10.viewer`, `suffix` `viewer` worked again. Also no record-list form for a NEW role reference. | 3.8, 6.3 FLU-042, A.1.1 | C |
| T10-6 | (Still open.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields worked again on both paths. Print the PV1-T10 record list as a template. | 3.10, 11.3, P83, Appendix A | both |
| T10-7 | (Still open.) No default `order` for P83 variants (100/200 only in a test note; A.1 shows 0). | 11.3, P83, A.1 | both |
| T10-8 | 0.3 says non-admin access was checked by impersonation; 11.3 still marks the same case `[PARTLY_TESTED]`. Make them agree. | 0.3, 11.3 | A |
| T10-9 | Scope-taken rename: `x_906694_uibm_n10_2` is 19 characters; the prompt says "shorten the app part" but not how. A worked example would help. | 14.2, FLU-043 | C |
| T10-10 | Small: step 0 order (step 0 before `new-scope-id`) cannot be kept by a generator that must build; and the apply steps say "`npm install` has run", while the plan deletes `node_modules`. | 14.2, 14.4 | C |
| T10-11 | Small: "read the whole prompt" in the generator task conflicts with the prompt's own read index. Not a prompt fault. | read index | both |

Generator note C-7 (are `sys_user_role` and `sys_ux_applicability_m2m_screen` rows `sys_metadata` children?) is answered again: yes, 17 rows = 17 files.

## New platform facts (proved here)
None new. Confirmed again: admin passes the role check of a `role_names` audience and gets the audience variant on both paths; a scoped role row written with the prefix and `suffix` by Fluent is stored as written; on path C the role, ACL role and audience link rows count under `sys_metadata` (17 = 17 files). Also seen: the `<table>.do?JSONv2&sysparm_query=...` list URLs return the rows to a signed-in admin session (the v1.7 path A read-back form).

## Records left on the instance
T10/A: the 15 rows, retrieved set `245850a705b08d2b4f45fa6c8e9b7264`, local set `7461db3283f49b10d6401665eeaad311`. T10/C: app "UIBM N10 Fluent" `7199312a1a7ff241bdefa63e5bcfab1f` (17 rows), rollback context `f4f0d77e83b49b10d6401665eeaad3d7`. No incident read or changed. No user made. Session application (Global) and update set (Default [Global]) checked and not changed. The tester's Chrome tab was closed. `node_modules` in `T10/C/project` deleted at the end (rebuild with `npm install`).
