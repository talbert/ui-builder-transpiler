# T6 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner recorded; N not asked). No hand fix.

Tester run 2026-11-30, about 14:23 to 14:31 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; step 0 and pre-flight (below); `npm run new-scope-id` gave `f3fb166171626f79dffc08d1983db3e3`; `npx now-sdk build`: "Build completed successfully", `grep ERROR build.log` empty; `dist/app/update` 16 files; no `dist/app/author_elective_update/`; `xml_to_records.py` + `check_page.py` on the build: 16 records, RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (14:24:14 to 14:24:22), rollback context `9b1e97f683789b10d6401665eeaad334`. |
| Q | PASS | `syslog` "Duplicate entry" in the last 15 min: 0 rows. `sys_metadata` of scope `f3fb166171626f79dffc08d1983db3e3`: 16 rows (as the answer says). `verify_commands.txt` (9 commands, all `-a pdi`) then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role row under its own sys_id `59fd9205a6d5463093b85d675a849a7e`, role `itil` `282bf1fac6112285017366cb5f867469`), RESULT clean. ACL `x.906694.uibm-j6.*` `27c560bb972d4e94a673786be40b31a5`: active, read, allow, admin_overrides; one role row, `itil`. |
| R | PASS | `/x/906694/uibm-j6/home`: tabs "Overview" and "Details"; both switch. Overview shows "Overview text". Details shows "Active incidents: 229"; live count at 14:27:35 was 229. No console error. |
| B | PASS (note) | Home editor URL: the **first** open showed an empty header and the banner "Can't edit. There is an unknown issue." with canvas "No URL and/or Screen"; the tree was already right. In the network list, the `buildertoolkit/experience` call (and three other calls) came back with status 202 (the shared admin session was busy: other testers had UI Builder open at the same time). One reload: banner "Different application scope. The page is in UIBM J6 Fluent." with "Edit in original scope", canvas shows the tabs and "Overview text", tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1, no repair prompt, no extra group node. Sub-page URL opens as "Sub-page" with Heading 1 and Look Up Records 1; canvas "Active incidents: 235" = live 235 at 14:30:13. Save disabled; not pressed. The reload changes no data, so I do not count it as a hand fix. |
| S | not run | Path C (the answer says skip). Banner: "Different application scope. The page is in UIBM J6 Fluent." with "Edit in original scope"; Save disabled. |
| N | n/a | Not asked for T6; access checks run in the final N step. |

## Pre-flight
All commands from the project folder, all with `-a pdi` (the answer already has it):
- Step 0: `sys_app` scope `x_906694_uibm_j6` or name "UIBM J6 Fluent": 0 rows; `sys_scope` `x_906694_uibm_j6`: 0 rows. Scope and name free; rename table not needed.
- Path `uibm-j6`: 0 rows. ACL `x.906694.uibm-j6.*`: 0 rows. `itil` exists (Global). Company code 906694. `sn_ui_builder` 30.1.12.
Easy, the instructions were enough. The absolute tool paths work.

`npx now-sdk build` was run without `-a` (the answer says it is offline; it made no instance call).

## R details: true count and load timing
- **True count?** Yes, up to the limit. `results.length` of "Look up multiple records", `limit` "1000", `returnFields` `number`. 229 is above 10 and above the default page size (100) and equals the live count. Above 1000 it would stop at 1000 (the answer says so).
- **Load only on the Details click?** Yes. Page load (network tool on): no `/api/now/v1/batch` call. First click on Details: one `/api/now/v1/batch` (200). Overview, then Details again: no new batch call.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Count stops at 1000; fine here | Right: 229 = 229. |
| Sub-page and data call start on the first Details click | Right: 0 calls before, 1 after, 0 on the second click. |
| `Acl()` binds `itil` by name and makes its own role row | Right: row `59fd9205a6d5463093b85d675a849a7e` (V02 note). |
| 16 files in `dist/app/update`, 16 `sys_metadata` rows | Right: 16 and 16. |
| Editor banner "Different application scope" or "Private application scope" | "Different application scope. The page is in UIBM J6 Fluent." (after one reload; see B). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v8-C1 | Small, new: the editor check does not say what to do if the editor shows "Can't edit. There is an unknown issue." with an empty header. Here it was a busy session (status 202 on the experience call); one reload fixed it. Add: "If the header is empty or it says 'unknown issue', reload once before you judge B." | 14.3, 14.4 |
| T6v8-C2 | Still open: "after about 0.25 s it shows". Better: "wait until it shows; if not within 10 s, reload once". | 14.2, CMP-018 |
| T6v8-C3 | Still open: P30 Aggregation Query true count has no printed input shape (0.3). | 13.2 (P30), 0.3 |

## Saved command files
`verify_commands.txt`: 9 `npx now-sdk query` commands, each with `-a pdi`. No placeholder alias, no invented alias, no default alias name.

## sys_ids
App `f3fb166171626f79dffc08d1983db3e3` "UIBM J6 Fluent" (16 rows), registry `e444cc822e01417ca71c8c62ff1a2ad4`, home route `6fa8f5314e3e4961a3a290459a3cd39b`, home screen `1f93b2cb9e9a4571acfd429bf5359267`, details route `6977a03b021c4bada2a1e887586942a2`, details screen `9b87443f1d254013849d981909934593`, ACL `27c560bb972d4e94a673786be40b31a5`, ACL role row `59fd9205a6d5463093b85d675a849a7e`, rollback context `9b1e97f683789b10d6401665eeaad334`.

## Files added or changed in this folder
`readback/` (9 files), `project/now.config.json` (real `scopeId`, as the answer says), `project/build.log`, `project/install.log`, `project/dist/` (build output). `project/node_modules` was deleted after the run.
