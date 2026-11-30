# Prompt v1.0 tests T1 to T3: results (2026-11-29)

Tester run on dev435256 (UI Builder 30.1.12, SDK 4.14.3 in the projects), signed in as admin, about 10:25 to 11:00 Denver time. Each run was applied exactly as its `answer.md` says: path A by upload, preview and commit of the update set file; path C by `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Order: the three path A files first, then the three path C installs. Details per run in `T<n>/<A|C>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | PASS (no write) | not run | **PASS** | "Hello from P1" shows; UI Builder shows Roles "itil". |
| T1/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same page at `/x/906694/uibm-p1/home`. |
| T2/A | PASS | PASS | PASS | PASS | PASS (no write) | not run | **PASS** | 0 -> `+`,`+` -> 2 -> `−` x3 -> -1. Left applied for T11. |
| T2/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same counter at `/x/906694/uibm-p2/home`. Left installed for T11. |
| T3/A | PASS | PASS | **FAIL** | **FAIL** | PASS (no write) | not run | **FAIL** | Home shows "No content available": `repeatWith` written inside `propertyValues`. Detail page works. With one hand fix (move `repeatWith` to the node) all works. |
| T3/C | PASS | PASS | **FAIL** | **FAIL** | not run | not run | **FAIL** | Same cause as T3/A; detail page works. Not hand-fixed. |

Letter notes:
- **I** on path A: 0 preview problems, commit succeeded, `sys_update_set_log` has no Error row, `sys_update_xml` count equals the record count (11, 13, 16). On path C: no `ERROR` in the build log, no `author_elective_update` folder, "Installation completed", no "Duplicate entry" in `syslog`.
- **Q**: `prompt/tools/verify_readback.py` reports 0 errors and 0 warnings for all six runs (path C: one expected note each, the role row that `Acl()` makes under its own sys_id).
- **S**: in the path A editors, selecting Body leaves Save disabled, so there is nothing to save and no row changes (`sys_mod_count` stays 0). On path C the page is read-only in the Global session ("Different application scope ... Edit in original scope"); pressing that button switches the current application, which the test rules forbid, so S was not run there.
- **N**: not run for any run. It needs a login as a user without `itil` (no impersonation, no other logins allowed).

## T3: the guessed parts of the answer
After the one hand fix on path A (`repeatWith` moved out of `propertyValues`), every guessed part worked:
- Card Base Container with `interaction` = `click` fires `NOW_CARD#CLICKED`: worked.
- `NAV_ITEM_SELECTED` from a repeater item with `REPEATER_ITEM_BINDING` `["sys_id","value"]` in `fields`: worked (click on INC0010104 opened its detail page).
- Page `props` entry `sysId` (11 keys): worked; no repair prompt in UI Builder.
- Card `overrides.layout` in the root layout form: worked (number above short description).
- `encodedQuery` = `CONCAT("sys_id=", props sysId)`: worked (also without the fix).
The 10 cards equal the 10 newest active incidents by `sys_created_on`; the detail page shows the right number, short description and state (display value).

## Prompt problems found

| # | Problem | Where in the prompt | Evidence |
|---|---|---|---|
| 1 | **Wrong repeater shape.** The prompt says the repeater has "`propertyValues` with `repeatWith`". The tested shape has `repeatWith` as a top-level key of the REPEATER node and `propertyValues` `{}`. Written as the prompt says, the page shows "No content available" and UI Builder shows Data array `null`, with no repair prompt and no error anywhere (preview, commit, build, install, `check_page.py` all clean). | Section 7.6 "Repeaters, conditionals, viewports, modals, tabs" (line 1047, marked `[TEST Z2-G-P04]`); pattern P28 in the pattern table (section C "Reading data", line 1373) is ambiguous ("`propertyValues` `{}`" and then "`repeatWith` = ..."). `check_page.py` does not flag the misplaced key. | T3/A and T3/C R and B fail; fix proven on T3/A; tested shape in `tests/uibt/Z2-G-P04/result.md`. |
| 2 | **Same path on path A and path C.** The rules say the `path` must be unique on the instance and that a shared path makes the first experience unreachable, and the pre-flight query says "must be empty", but the answers (following PLAN) used the same `path` on both paths. Result here: a Global registry and an `x_906694_` registry with the same `path` both import/install with no error, and `/now/<path>/...` and `/x/906694/<path>/...` each serve their own page. So the "unreachable" rule does not hold across a Global and an x_ scope (different URL prefix). Settles part of the open question of EXP-012 (shared path after a Fluent install). The prompt should say whether uniqueness is per URL prefix (scope) or per instance, and the pre-flight query should then filter by scope. | ID-006!, EXP-012! (Appendix E and the rules list), section 10.1 (URLs per scope), section 15.3 / pre-flight list. | All six runs; registries listed in each result file. |
| 3 | **UI Builder roles on an x_ experience.** ACC-014! says UI Builder shows "Roles: No roles found" for an x_ experience. For T2/C (path C, `Acl()` with `name` `x.906694.uibm-p2.*`) the experience page shows **Roles "itil"**. | ACC-014! (rules list, line 2076) and section 8-level note at line 1141; repeated in the answers' CHECKS. | T2/C B. |
| 4 | **Pre-flight version check cannot run.** `now-sdk query sys_store_app` answers 403 "Failed API level ACL Validation" for admin on this instance. The Table API from a browser tab works (`version` 30.1.12). | Pre-flight table (line 1887, "UI Builder version"), section 15.3. | Pre-flight of all runs. |
| 5 | **S cannot be run as written.** With no change, UI Builder keeps Save disabled, so "press Save with no change" writes nothing. On path C the page is read-only until "Edit in original scope", which switches the session's current application. The check list should say how to do S (for example: make and undo a change, or accept "Save disabled" as the result) and that path C S needs an application switch. | CHECKS_AFTER_APPLY in section 14 (and ch18 18.13.2 in the test plan). | T1/A, T2/A, T2/C editors. |
| 6 | **Tool command form.** `verify_readback.py --commands-only` prints `npx now-sdk query ...` (and `-a <alias>` unless `--alias` is given; the path A answers do not give it); outside a Fluent project `npx` would download the SDK. A global `now-sdk` works. Minor. | `prompt/tools/verify_readback.py`; section "The default" step 6 (tools table). | All Q checks. |

Problems already reported by the generator (`gen-notes.md`: P-ROLE, P-A2-PLACEHOLDERS, P-TEMPLATE-DRIFT, P-TESTVALUES, P-UNIQUE-NAME, P-OUTPUT-SIZE, P-TOOLS-CATALOG, P-SAMEPATH, P-FLU-EMPTY, P-ROWCOUNT, P-BUILD) are not repeated here. The tests add these facts: the out-of-box `itil` sys_id `282bf1fac6112285017366cb5f867469` is correct on this instance (P-ROLE caused no failure); the template drifts (P-TEMPLATE-DRIFT, P-FLU-EMPTY) caused no failure; the `sys_metadata` row counts were 13, 15 and 18 (P-ROWCOUNT: 9/11/14 `Record()` rows + ACL + role + 2 more, so `sys_security_acl_role` and the test-values row are counted).

## Changes made outside the answers
- Hand fix on T3/A: `sys_ux_macroponent` `391d91f5ea854a0c95231f16e669b9c8` (`repeatWith` moved), captured in update set "Default" as `sys_update_xml` `b3912d268330d710d6401665eeaad33b`. No other record without a test prefix was changed.
- Not changed: `prompt/`, the generator outputs (`answer.md`, `records.json`, the XML files, the project sources).
- Tester files added in the run folders: `T<n>/C/npm-install.log`, `T<n>/C/project/build.log`, `install.log`, `node_modules/`, `dist/`.
- Nothing committed. All tabs I opened are closed.
