# T7 path A result (UIBM Q7 Workspace, update set XML, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note on the editor URL), S not run, N not asked.
dev435256, UI Builder 30.1.12, admin. 2026-11-29, about 15:08 to 15:16 Denver. Tester for T7/T8 (v1.1).

## Pre-flight (read-only)
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 (`sys_scope` `sn_ui_builder`) |
| 2 | Path `uibm-q7` free | no row |
| 3 | `itil` | `282bf1fac6112285017366cb5f867469` |
| 4 | Names `UIBM Q7` | no app config, audience or list menu config |
| 5 | ACL `now.uibm-q7.*` | no row |

## Finishing steps (the answer's three steps)
1. `{{itil_role}}` replaced; `grep -c '{{'` = 0.
2. Source page. The answer asks for the record page of a workspace I made. **Choice:** the `Workspace()` record page of T8/C, "Record Default" `aebcb65f89e044a3a93d0763d1f87e85` (screen `2b6bb798…`, app config `67641811…`, app "UIBM Q8 Fluent"), installed 10 minutes earlier. It has no client scripts (`sys_ux_client_script` `macroponent=aebcb65f…`: 0 rows) and no relays. No donor install was needed.
   - Export: in the browser, the "Export > XML" form of the list (`sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=aebcb65f…`) returned an `<unload>` file of 71,381 characters. The browser tool cannot hand back a file of that size, and a real download would need a separate approval. So I wrote the same `<unload>` file from a `now-sdk query` read of all 45 fields (`tester/mk_unload.py`) and compared every field with the browser export by SHA-256 and length: **all 45 fields equal**. The script export (`sys_ux_client_script_list.do?UNL&…`) was an empty `<unload/>`; saved as `export/record_page_scripts.xml`.
   - `splice_record_page.py records.json --export export/`: exit 0, "copied page aebcb65f… -> 4df044cc… (UIBM Q7 Workspace Record Default)", 0 client scripts, 67 other sys_ids named (same instance, so they exist).
3. `to_update_set.py … -o uibm-q7-workspace.xml`: 30 rows, 0 errors, 0 warnings, 53 notes, **RESULT: clean** (v1.0 ended with RESULT: errors here).

## I
First upload by `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do` (the URL in my task) showed "File uploaded" but made **no** retrieved set (no `sys_remote_update_set`, no attachment). A second upload with `&sysparm_target=sys_remote_update_set` worked: retrieved set `7e525050795d4f72ae1cb4fa388a93d0` "UIBM Q7 Workspace" (loaded 14:09:56 Denver, state Loaded). This is a tool/URL issue, not an answer issue.
Preview: "Succeeded in 1 Second", Collisions 0, Total 30, 0 `sys_update_preview_problem` rows. Commit: "Succeeded in 2 Seconds". Local set `596f9e668378d710d6401665eeaad37d` complete; 30 `sys_update_xml` rows; `sys_update_set_log` 32 rows, all Info.

## Q
- ACL `3111f92c…`: active true, admin_overrides true, allow; role row `d4243e59…` = itil.
- `verify_readback.py records.json readback/ --alias pdi` (the `--alias` form instead of `--urls`, same queries): 0 errors, 0 warnings, 0 notes, **RESULT: clean**.

## R
- `/now/uibm-q7/home`: "You don't have any dashboards yet"; side navigation Home and List.
- `/now/uibm-q7/list`: list menu, tab "Lists": category "UIBM Q7 Incidents" > "UIBM Q7 Active incidents". The list "UIBM Q7 Incidents - UIBM Q7 Active incidents" shows 148 active incidents, columns Number, Short description, Priority, State. (The page first opened on the admin's "My Lists" tab, remembered from an earlier visit.)
- Made INC0010114 "UIBM Q7 test A" (`adef522a8378d710d6401665eeaad311`). Click on its Number link: tab INC0010114 opened at `/now/uibm-q7/record/incident/adef522a…` with the full incident form and Save.
- The record page in this workspace shows no "UIBM Q8 Ping" for the "UIBM Q8 test A" incident (used for T8 N).

## B
The answer's URL `/now/builder/ui/edit/experience/45b8118d…/record/d9eb1108…` (route **name**) redirected to the experience overview. The overview shows: Application scope Global, App shell Workspace App Shell, Roles "itil", 4 pages. With the route **sys_id** `/now/builder/ui/edit/experience/45b8118d…/7bc036efd98142eb88c2df11b152c341/d9eb1108…` the page "UIBM Q7 Record Default" opened in about 30 s, no repair prompt, 2 warnings, Save disabled. No Save pressed.

## S, N
S not run (no natural change). N not asked for T7. Access checks as itil-only and canvas_user-only users not run (no impersonation).

## The answer's untested guesses
| Guess | Result |
|---|---|
| Record page from an export, spliced by `splice_record_page.py` | Works with a `Workspace()` page as source. |
| Non-admin list check (G-P26) | Not run. |
| Row opens only from the Number link | Confirmed for the Number link (other cells not tried). |
| Record page first open 40 to 90 s in UI Builder | About 30 s. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Editor URL with the route name redirects to the overview; needs the route sys_id. | 14.3 CHECKS_AFTER_APPLY (check 10) |
| 2 | "Export > XML" makes the user download a 70 KB file; the answer could also offer the `now-sdk query` read of the page (all fields) as an equal source. Small. | 4.5, WSP-032, finishing step 2 |
| 3 | The upload URL must have `sysparm_target=sys_remote_update_set`; without it the file is silently dropped. The prompt's APPLY_STEPS say "Import Update Set from XML" (menu), which is right; only a hand-typed URL fails. Note for testers. | 14.1 (tester note) |

## sys_ids created
All 30 rows of `records.json` (ids as written), plus retrieved set `7e525050795d4f72ae1cb4fa388a93d0`, local set `596f9e668378d710d6401665eeaad37d`, incident INC0010114 `adef522a8378d710d6401665eeaad311`.

## Files changed in this folder
`records.json` rewritten by finishing steps 1 and 2 (the answer's design; the old one is in `tester/records.before-finish.json`). Added: `export/record_page.xml`, `export/record_page_scripts.xml`, `uibm-q7-workspace.xml` (+ manifest), `readback/`, `tester/mk_unload.py`.
