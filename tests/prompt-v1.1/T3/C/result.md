# T3/C result: UIBM Q3 Incidents, path C (Fluent), prompt v1.1

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (with a note on the editor URL), S not run, N not run.
dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`, 2026-11-29 about 15:03 to 15:30 Denver time. Tester for T3 (v1.1). Applied as `answer.md` says. No hand fix.

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | `npm install` exit 0 (`../npm-install.log`). `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR line (`project/build.log`). No `dist/app/author_elective_update/` folder. Built check (`xml_to_records.py` + `check_page.py`): 16 records, RESULT clean. `npx now-sdk install -a pdi` at 15:04: "Installation completed", rollback `bbbd12e68338d710d6401665eeaad39e`, app `a9ff314508cd8f38228af98fc0445bdb`. `syslog` "Duplicate entry" in the last 15 min: 0 rows. `sys_metadata` of the scope: 16 rows (expected 16: 13 `Record()` + ACL + ACL role + 2 `sys_module`). |
| Q | PASS | `verify_readback.py` over 10 read-back files: 0 errors, 0 warnings, 1 note (V02: the ACL role row is on the instance as `9c4c73a1e1d34b938d015cd52304b13c`, made by `Acl()`, bound to `itil`; the answer said so). ACL `x.906694.uibm-q3.*`: active true, admin_overrides true, decision_type allow, operation read. |
| R | PASS | See below. |
| B | PASS (note) | Both pages open with no repair prompt and the trees the answer says. The answer's editor URLs do not open the editor (see note). |
| S | not run | Path C (the answer says do not Save); "Edit in original scope" would change the current application. |
| N | not run | Needs a login as a user without `itil`; no impersonation allowed. |

## Pre-flight (all read-only)
1. `sys_scope` `scope=sn_ui_builder`: version 30.1.12.
2. `glide.appcreator.company.code` = 906694.
3. `sys_ux_page_registry` `path=uibm-q3...`: 0 rows.
4. `sys_user_role` `itil`: one row, global, `282bf1fac6112285017366cb5f867469`.
5. Components: 5 rows; `sys_ux_event` `8b82bf18e5276c8e423b6e4e0889b463` = `NAV_ITEM_SELECTED`.
6. `sys_scope` `x_906694_uibm_q3`: 0 rows (new app).

## R
`/x/906694/uibm-q3/home` (admin) at about 15:06: heading "UIBM Q3 Incidents" and **10 cards** (`now-card` x 10), each with the number (heading) and the short description (stylized text, large font). No console error.
- Order: INC0010110, 0108, 0109, 0107, 0106, 0105, 0104, 0102, 0101, 0095. Same set as `incident` `active=true^ORDERBYDESCsys_created_on` limit 10 read at the same time (0108 and 0109 have the same `sys_created_on` second).
- Card 1: click on INC0010108 -> `/x/906694/uibm-q3/detail/ba0e1e2a8338d710d6401665eeaad370`; page shows "Number: INC0010108", "Short description: UIBM Q8 test C", "State: New". Correct.
- Card 2: click on INC0010102 -> `/x/906694/uibm-q3/detail/618c72de83f85710d6401665eeaad370`; page shows "Number: INC0010102", "Short description: UIBM Z2 G-P02 updated by Update Record and form G-P07", "State: In Progress". Correct.

## B
- The answer's URL `/now/builder/ui/edit/experience/4177a6391dfa47b89f05e797a93e77ce/home/5284cd2f54b7461396fb658df78c9b46` (route **name**): first load stayed blank for about 6 minutes (no UI Builder parts loaded); after a reload UI Builder went to the experience page `/now/builder/ui/experience/4177a639...`, not to the editor. Experience page: `/x/906694/uibm-q3/`, scope "UIBM Q3 Fluent", Workspace App Shell, Roles **`itil`** (the answer warned it might say "No roles found"; it did not), pages Home (Landing) and Detail `/detail/{sysId}`.
- A click on the variant "UIBM Q3 Incidents Home default" opened `/now/builder/ui/edit/experience/4177a639.../2952c1dc637341778276ea9bc258147d/5284cd2f...`: the middle part is the `sys_ux_app_route` sys_id.
  - Home: banner "Different application scope. The page is in UIBM Q3 Fluent."; no repair prompt; tree Body > Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; **no extra group node**; "Look Up Records 1"; stage shows the cards; 1 warning (Accessibility: card description); Save disabled.
  - Detail (`.../f94bf8712e0c4426bb5bb3f04b32652c/b7a72517...`): Heading 1, Heading 2, Heading 3; "Look Up Records 1"; "Test values (1)", "Missing test values for URL parameters" (the answer said this may show).
- Same note as T3/A: the route name form is a prompt problem (P-1).

## The answer's untested guesses
| Guess | Result |
|---|---|
| URL page (`props` + `CONCAT("sys_id=", props)`) and card navigation `[TEST PV1-T3]` | Worked with no fix. |
| Three Headings with `CONCAT` and `state` display value by `results,0,state,displayValue` | Worked ("State: New", "State: In Progress"). |
| Access by a user with only `itil` | Not tested (N not run). |
| No `sys_uib_screen_test_values` row | Only the editor notice "Missing test values"; no harm. |
| "Roles: No roles found" may show for an `x_` experience | Did not happen: the experience page shows `itil`. |

## Hand fixes
None.

## Prompt or answer problems found
| # | Problem | Section |
|---|---|---|
| P-1 | Editor URL `<route>` must be the `sys_ux_app_route` sys_id, not the route name (same as T3/A). | 14.3 / 14.4 Editor check, EXP-015 |
| P-3 | The answer's APPLY_STEPS run `python3 -I ../../../../prompt/tools/...` from `tests/prompt-v1.1/T3/C/project`. Four `..` reach `tests/`, not the repo root, so the command fails ("No such file"). Five are needed. The prompt should give tool paths from the repo root (or say "from the repository root") instead of relative to the project. | 14.2 APPLY template |
| P-4 | The answer's check 3 says "prints the 10 `now-sdk query` commands; run them" but the commands write `readback/...` relative to the current folder, while `npx now-sdk` must run inside `project/` (where the SDK is). Run from `project/`, the files land in `project/readback/`, and `verify_readback.py` (run from `C/`) does not see them. The template should name one folder for both. | 14.4 CHECKS template |

## sys_ids
All rows of `records.json` (ids as written; the ACL role row is `9c4c73a1e1d34b938d015cd52304b13c` on the instance), plus:
| Table | sys_id |
|---|---|
| `sys_app` / scope `x_906694_uibm_q3` | `a9ff314508cd8f38228af98fc0445bdb` |
| `sys_rollback_context` | `bbbd12e68338d710d6401665eeaad39e` |

## Files added in this folder
`npm-install.log`, `readback/` (10 JSON files), `project/build.log`, `project/install.log`, `project/built.json`, `project/node_modules/`, `project/dist/` (rebuilt).
