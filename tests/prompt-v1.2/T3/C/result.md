# T3 path C (Fluent), result: PASS

Tester run 2026-11-29, about 19:18 to 19:28 Denver time. dev435256, UI Builder 30.1.12. now-sdk 4.14.3 with alias `pdi` (dev435256, OAuth; the answer's `auth --add` step was not needed).

| Letter | Status | Note |
|---|---|---|
| I | PASS | In `project/`: `npm install` (only the install-scripts warning), `npx now-sdk build -a pdi` "Build completed successfully", `grep ERROR build.log` empty, no `dist/app/author_elective_update/`, 16 files in `dist/app/update/`, `xml_to_records.py` + `check_page.py` RESULT clean. `npx now-sdk install -a pdi` (19:21 Denver): "Installation completed"; rollback `957857aa83301b10d6401665eeaad367`. `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in scope `f2187d9f0445f8b2577cdbc65b374793`: 16 rows. |
| Q | PASS | `verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is under `fdeaec6518474d719e3524d158bdb9d2`, role `itil`, as the answer said). ACL `4af7360010434676952ecf864b4b21e5`: `x.906694.uibm-v3.*`, read, active, admin_overrides true, advanced false, allow. |
| R | PASS | `/x/906694/uibm-v3/home`: the extra heading "UIBM V3 Incidents: newest active", then 10 cards, the same 10 newest active incidents as path A (number + short description). Click on card 1 opened `/x/906694/uibm-v3/detail/43499bee83301b10d6401665eeaad3cc`: "INC0010132", "UIBM V3 test card two", "State: New". Click on card 2 opened `.../detail/66495bee83301b10d6401665eeaad330`: "INC0010131", "UIBM V3 test card one", "State: New". No console error. (Once the detail page still showed "Loading..." after 5 s; a second click with a 10 s wait showed the right data.) |
| B | PASS | Both editor URLs from the answer open the page directly, no repair prompt, Save disabled. Home tree: Body > Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; no extra group node. One warning (the same Accessibility warning as path A). Detail: Heading 1, Stylized text 1, Stylized text 2, "Missing test values for URL parameters" as expected. |
| S | not run | Path C, as the answer says. Editor banner text: "Different application scope. The page is in UIBM V3 Fluent." with the button "Edit in original scope". |
| N | not run | Testers do not impersonate; the final step runs alone. |

## Pre-flight (answer's list, read-only, `now-sdk query -a pdi`)
`sn_ui_builder` 30.1.12; company code 906694; no `x_906694_uibm_v3` scope yet; no `uibm-v3` registry; `itil` one row (global); the 5 macroponents (Page Template, Heading, Stylized text, Workspace App Shell, Card Base Container) exist. All as expected.

## Test data
Same two incidents as T3/A: INC0010131 and INC0010132 ("UIBM V3 test card one/two"), made by me for this test.

## The answer's untested guesses, and how they came out
- `orderBy` `sys_created_on`: works (same remark on ties as T3/A).
- Card heading `level` "3": renders (number smaller than the short description).
- The added page heading "UIBM V3 Incidents: newest active": shows above the cards. It was not asked for; it does no harm.
- `Acl()` binds `itil` by name: yes, role `282bf1fac6112285017366cb5f867469`.
- Non-admin access on the Fluent path: not tested here (N is in the final step).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Read-back has two working folders: `now-sdk query` must run in `project/`, `verify_readback.py` reads `readback/` next to `records.json`. The printed commands write to `readback/`, so run from `project/` they land in the wrong folder; I had to change the target to `../readback/`. Same as v1.1 T3-3, not fixed. | 14.3 Rows as written, 14.4 |
| 2 | Accessibility warning on the Card Base Container click (same as T3/A). | Appendix H, P51 |
| 3 | "Newest" ties on `sys_created_on` (same as T3/A). | P35, 7.1 |
| 4 | The answer's apply step starts with `now-sdk auth --add ... --type basic`; an existing alias works too. Minor: the step could say "skip if you have an alias". | 14.2 |

## sys_ids created
App `UIBM V3 Fluent` `f2187d9f0445f8b2577cdbc65b374793` (16 rows as in `answer.md`), rollback `957857aa83301b10d6401665eeaad367`. No `sys_scope_privilege` needed (read only).

## Session state
I did not change the current application or update set. Files added: `project/build.log` (rewritten), `project/install.log`, `built.json` (rewritten by the answer's step), `readback/`.
