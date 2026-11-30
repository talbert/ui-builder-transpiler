# Prompt v1.0 tests T10 and T12: results (2026-11-29)

Tester run on dev435256 (UI Builder 30.1.12), about 10:20 to 11:10 Denver, signed in as admin. Every run was applied exactly as its `answer.md` says. No hand fix was needed in any run. Details: `<run>/result.md`.

Letters: I import or install, Q rows as written, R run time, B UI Builder (no Save), S Save (not run, not asked), N negative case (not run: needs logins as non-admin users; owner steps in `T10/A/result.md`).

## Summary

| Run | Pre-flight | I | Q | R (admin) | B | N | Overall | URL |
|---|---|---|---|---|---|---|---|---|
| T12/A-global | ok | PASS (0 preview problems, 12 rows, log clean) | PASS (read-back clean) | PASS: heading + "Hello" info banner | PASS (Roles `itil`) | not run | **PASS** | `/now/uibm-p12g/home` |
| T12/A-named | 2 mismatches (app version 0.0.1 not 1.0.0; `sys_app.source` = `global`, not the app sys_id) | PASS | PASS vs file; `unique_name` prefix differs from the platform convention for this app | PASS | PASS (Roles `itil`, read-only "Edit in original scope") | not run | **PASS** (with prompt findings) | `/now/uibm-p12b/home` |
| T12/A-scoped | 1 mismatch (app version 0.0.1) | PASS | PASS | PASS | PASS ("No roles found", as predicted) | not run | **PASS** | `/x/906694/uibm-p12a/home` |
| T12/C | ok | PASS (build + install clean) | PASS (1 note V02) | PASS | PASS (read-only "Edit in original scope") | not run | **PASS** | `/x/906694/uibm-p12c/home` |
| T10/A | ok | PASS (17 rows; first commit try blocked by another tester's commit, retry ok) | PASS | PASS: "Agent view" (admin matches the audience) | PASS (2 variants, Roles `uibm_p10_viewer`) | not run (owner) | **PASS** for the letters run | `/now/uibm-p10/home` |
| T10/C (after T10/A) | 2 rows fail (path and role name taken by T10/A), as the model warned | PARTIAL: "Installation completed", role row dropped with no log line | FAIL for the role row; ACL role row bound to the T10/A role by name | PASS: "Agent view" | PASS (Roles shows `uibm_p10_viewer`, not "No roles found") | not run (owner) | **PARTIAL** (test-plan clash) | `/x/906694/uibm-p10/home` |

All four T12 pages show the heading "Scope test P12" and a "Say hello" button whose click shows the info message "Hello", in every scope.

## Prompt problems found

| # | Problem | Seen in | Prompt section |
|---|---|---|---|
| 1 | The model defaults an app's version to `1.0.0` for `application_version`. Both test apps are `0.0.1`. The import took 1.0.0 with no preview problem and no visible effect, but the answer's own pre-flight then fails and tells the user to ask for a new file. Either make the version a pre-flight read with no default, or say that a wrong `application_version` is harmless (if that is the rule). | T12/A-named, T12/A-scoped | 1.2 (set element, ENV-006), 15.3 |
| 2 | For a named global app the model defaulted the `unique_name` prefix to the app sys_id. Section 8.3 says to use `sys_app.source` and to ask; this app has `source` = `global` (the platform writes `global.<registry>...` for its other page properties). The commit kept the wrong prefix; no runtime or editor effect was seen. Suggest: put `sys_app.source` in the pre-flight table every time and state the common values (`global` for an app made by Fluent or by the Studio in global, the sys_id for others), so the default is less often wrong. | T12/A-named | 8.3, 10.1 |
| 3 | The UI Builder version check `sys_store_app scope=sn_ui_builder` is refused by the Table API (403, web service access policy) on a PDI, so `now-sdk query` cannot run it. `sys_scope scope=sn_ui_builder` (field `version`) works. | all runs | 15.3, 14.x pre-flight tables |
| 4 | ACC-014 ("UI Builder shows No roles found for an `x_` experience") is not always true: the Fluent T10 experience showed "Roles: uibm_p10_viewer". Likely cause: UI Builder reads the ACL `now.<path>.*`, which T10/A had made for the same path. Reword: "usually shows No roles found; if it shows roles, check that no `now.<path>.*` ACL of another experience exists". | T10/C vs T12/A-scoped | 10.2 (line "In an `x_` scope ..."), 6.3 / ACC-014! |
| 5 | On path C a `Record()` of `sys_user_role` whose `name` already exists is dropped by the install with **no syslog line** (no "Duplicate entry"). The 14.4 check "No row was dropped: syslog Duplicate entry" misses it; only the read-back finds it. Add: "a role (or any row with a unique name) that exists is dropped silently; check `sys_user_role name=<role>` in the pre-flight and rely on the read-back, not on syslog". | T10/C | 14.4, 0.2, CHK-002! |
| 6 | `Acl({roles:[name]})` with the role made by `Record()` in the same source: the build writes the reference as `<sys_user_role name="...">sys_id</sys_user_role>`; when that sys_id is missing on the target, the install binds the ACL to the existing role of the same name. Good to state: it answers the model's open point "does Acl() find a role made in the same install" (yes) and shows the risk (it silently binds to another app's role). | T10/C | 6.3 |
| 7 | The path C row-count rule ("one row per Record() plus the rows of Acl() ...") leaves out the two `sys_module` rows (`<scope>/<package>/<version>/bom.json`, `package.json`) that every install adds to `sys_metadata`. | T12/C (14 rows), T10/C (18 rows) | 14.4 |
| 8 | The editor check says "select the application in UI Builder first" (EXP-015, CHK-014). For a read-only check (letter B) this is not needed: opening the editor by URL shows the page read-only with "Different application scope ... Edit in original scope". Selecting the application can change the session's current application, which shared test sessions must not do. Suggest: "for checking only, open by URL; select the application only to edit". | T12/A-named, A-scoped, C; T10/C | 14.x checks, EXP-015, CHK-014 |
| 9 | Tool `verify_readback.py`: the V02 note (ACL role row under another sys_id) matches by role; when the install bound the ACL to another role (problem 6), it reports MISSING for the `Acl()` role row instead of a note. | T10/C | tools, 14.4 "Rows as written" |

## Test-plan findings (not prompt problems)

- T10: the plan gives path A and path C the same path `uibm-p10` and the same new role name. Both models saw this; the path C model asked about it (its question 2) and put both checks in its pre-flight. At run time the two registries do **not** clash (`/now/uibm-p10` serves path A, `/x/906694/uibm-p10` serves path C), but the second role row is dropped and the Fluent ACL then depends on the path A role. For a clean path C test use another path and role name, or remove T10/A first.
- T12: the plan names no title or path for the Fluent experience; the model asked and used "UIBM P12 Fluent", `uibm-p12c`.
- The shared scratchpad folder is used by several testers: a helper script with a common name (`rb.sh`) was overwritten by another tester mid-run. Use a per-tester subfolder.

## Owner steps (T10 N and variant checks; also T12 N)
See `T10/A/result.md`, "N and variant checks: what the owner must do". In short: create users "UIBM P10 Viewer" (`uibm_p10_viewer` only), "UIBM P10 Agent" (`uibm_p10_viewer` + `itil`) and "UIBM P10 Itil only" (`itil` only); set passwords yourself; log in as each in a private window; open `https://dev435256.service-now.com/now/uibm-p10/home` (and `/x/906694/uibm-p10/home` for path C). Expect "Viewer view", "Agent view", and "Access Denied". For T12 N: "UIBM P10 Agent" (has `itil`) should open the four T12 URLs above; "UIBM P10 Viewer" (no `itil`) should get "Access Denied" on all four.

The tester created no users, set no passwords, did not log in as anyone, and did not impersonate. The session's current application (Global) and update set (Default) were not changed.

## N and variant checks, run 2026-11-29 by impersonation
The admin session came from the developer portal's "Open instance" link. No password was typed or set. Three users were made on dev435256 with no password: `uibm.p10.viewer` (4ae5dae683f4d710d6401665eeaad3b5, role `uibm_p10_viewer`), `uibm.p10.agent` (46e5dae683f4d710d6401665eeaad3ef, `uibm_p10_viewer` + `itil`), `uibm.p10.itil` (22e51ee683f4d710d6401665eeaad3e5, `itil`). Checks used `POST /api/now/ui/impersonate/<user>`, then screenshots. The session went back to admin at the end.

| User | `/now/uibm-p10/home` (T10/A) | `/x/906694/uibm-p10/home` (T10/C) | T12 Global, Named, Scoped, Fluent |
|---|---|---|---|
| Viewer | "Viewer view" | "Viewer view" | Access Denied ×4 |
| Agent | "Agent view" | "Agent view" | "Scope test P12" + button ×4 |
| Itil only | Access Denied | Access Denied | (not needed) |

"Access Denied" here means the tab title "Access Denied | <experience> | ServiceNow" and a lock picture with the text "Security constraints prevent access to requested page" (seen in each screenshot). All results are as expected. T10/A: N and variants PASS. T10/C: the same, but the role row is still the T10/A role (R13, R14), so T10/C stays PARTIAL. T12: N PASS on all four.
Note: on first sign-in each user sees a "Work your way" tour dialog over the page. It is not part of the test page.
