# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner recorded; N not asked). No hand fix.

Tester run 2026-11-30, about 15:34 to 15:43 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; step 0 and pre-flight (below); `npm run new-scope-id` gave `a5cb75a45a3cb5777cc9e3b3784cde57`; `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty; `dist/app/update` 16 files; no `dist/app/author_elective_update/`; `xml_to_records.py` + `check_page.py` on the build: 16 records, RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (15:35:56 to 15:36:03), rollback context `b18ee776833c9b10d6401665eeaad3c6`. |
| Q | PASS | `syslog` "Duplicate entry" in the last 15 min: 0 rows. `sys_metadata` of scope `a5cb75a45a3cb5777cc9e3b3784cde57`: 16 rows (as the answer says). `itil` role unchanged (one Global row). `verify_readback.py records.json ../readback --alias pdi` printed 9 commands (saved by me as `../verify_commands.txt`, all `-a pdi`); I ran them, then the tool again: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role row under its own sys_id `8bbd9b6d664741c7acea3cc4b3550212`, role `itil` `282bf1fac6112285017366cb5f867469`), RESULT clean. ACL `x.906694.uibm-h6.*` `14bd0008c71143feab972437e17a38c2`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. |
| R | PASS | `/x/906694/uibm-h6/home`: tabs "Overview" (selected) and "Details"; both switch. Overview shows "Overview text" (1512x16 box). Details shows "Active incidents: 237"; live count at 15:39:20 was 237. No console error. |
| B | PASS | Home editor URL opens on the first try: banner "Different application scope. The page is in UIBM H6 Fluent." with "Edit in original scope"; tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1; no extra group node; no repair prompt; canvas shows the tabs and "Overview text". Sub-page URL opens as "Sub-page" with Heading 1 and data resource Look Up Records 1, same banner; canvas "Active incidents: 242" = live 242 at 15:43:32. Save disabled; not pressed. "Did you know?" tip not clicked. |
| S | not run | Path C (the answer says do not Save). Banner: "Different application scope. The page is in UIBM H6 Fluent." with "Edit in original scope"; Save disabled. |
| N | n/a | Not asked for T6; access checks run in the final N step. |

## Pre-flight
All commands from the project folder, all with `-a pdi` (the answer already has it):
- Step 0: `sys_app` scope `x_906694_uibm_h6` or name "UIBM H6 Fluent": 0 rows; `sys_scope` `x_906694_uibm_h6`: 0 rows. Scope and name free; rename table not needed.
- Company code 906694. `sn_ui_builder` 30.1.12. Path `uibm-h6` (and child paths): 0 rows. ACL `x.906694.uibm-h6.*`: 0 rows. `itil` exists (Global, `282bf1fac6112285017366cb5f867469`).
Easy; the instructions were enough. The order (npm install, step 0, new-scope-id, other reads, build, install) is clear.

`npx now-sdk build` was run without `-a` (it has no alias option and makes no instance call; the answer says it is offline).

## R details: true count and load timing
- **True count?** Yes, up to the limit. `results.length` of "Look up multiple records", `limit` "1000", `returnFields` `sys_id`. 237 is above 10 and above the default page size (100) and equals the live count. Above 1000 it would stop at 1000 (the answer says so).
- **Load only on the Details click?** Yes. Page load: 0 `/api/now/v1/batch` calls in 7.5 s (`performance` entries), and "Active incidents" not in the DOM. First click on Details: one `/api/now/v1/batch` call. Overview, then Details again: no new batch call.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Count stops at 1000; `returnFields` `sys_id` only | Works: 237 = 237. |
| Sub-page and data call start on the first Details click | Right: 0 calls before, 1 after, 0 on the second click. |
| No reload on later clicks ("by design") | Right. |
| `Acl()` binds `itil` by name and makes its own role row | Right: row `8bbd9b6d664741c7acea3cc4b3550212` (V02 note). |
| 16 files in `dist/app/update`, 16 `sys_metadata` rows | Right: 16 and 16. |
| Editor banner "Different application scope" or "Private application scope" | "Different application scope. The page is in UIBM H6 Fluent." |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v9-C1 | Still open: "after about 0.25 s it shows". Better: "wait until it shows; if not within 10 s, reload once". | 14.2, CMP-018 |
| T6v9-C2 | Still open: P30 Aggregation Query true count has no printed input shape, and 0.3 still says "Still open after version 1.8" in v1.9. | 13.2 (P30), 0.3 |
| T6v9-C3 | Small: the build left a `target/` folder in `project/` (the answer said none was made in its own build). Harmless. | 6.1, FLU-043 |

## Saved command files
The answer saved none (it tells the user to run `verify_readback.py`, which prints the commands). I saved the printed commands as `../verify_commands.txt`: 9 `npx now-sdk query` commands, each with `-a pdi`. No placeholder alias, no invented alias, no default alias name.

## Note on test order
I read `gen-notes.md` after all checks were done but before this file was written. Nothing here was changed because of it.

## sys_ids
App `a5cb75a45a3cb5777cc9e3b3784cde57` "UIBM H6 Fluent" (16 rows), registry `29cf4284b59b418d8eda63193b79df5d`, home route `66c9f10155e6472ca1a8c033fc80e512`, home screen `056ec95ff3284363aea511931793ceba`, details route `abde4731ad9d485a85be80f1534d70f9`, details screen `eacf8c5574d84282b006d87f5f1bd3aa`, ACL `14bd0008c71143feab972437e17a38c2`, ACL role row `8bbd9b6d664741c7acea3cc4b3550212`, rollback context `b18ee776833c9b10d6401665eeaad3c6`.

## Files added or changed in this folder
`readback/` (9 files), `verify_commands.txt`, `project/now.config.json` (real `scopeId`, as the answer says), `project/build.log`, `project/install.log`, `project/dist/`, `project/target/`, `project/package-lock.json`. `project/node_modules` was deleted after the run.
