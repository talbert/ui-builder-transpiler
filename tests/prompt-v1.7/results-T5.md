# Prompt v1.7 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:16 to 13:24 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build` (offline), `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info, 0 preview problems; 3 cards in one row on wide, one per row at 375 px, padding 16px, titles visible; editor opens, no repair prompt (first open hung over 3 minutes, a reload opened it in about 10 s). |
| T5/C | PASS | PASS | PASS | PASS | not run (answer says skip) | not asked | **PASS** | 12 rows in the app, no duplicate-entry log, read-back clean (1 V02 note, expected); same layout numbers as path A; editor banner "Different application scope. The page is in UIBM N5 Fluent.", Save disabled. |

Pre-flight: all reads as expected on both paths (UI Builder 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469`; path A: path and Global app config name free; path C: scope `x_906694_uibm_n5` and name "UIBM N5 Fluent" free, the Global `uibm-n5` row of T5/A is no clash).

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px; headings 54 px high (341 px wide at 375 px), 17 px in from the card edge, so the titles are visible inside the border; computed `flex: 0 1 auto` on each card. **Equal widths in the wide row: no.** Each card is as wide as its title. LAY-016 stays open. Both answers said this before the test and offered the grid form (P06) only on request.

## Compared with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Compared |
|---|---|---|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.6; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.6; better than v1.0. No regression. |

The card sizes are the same as v1.5 and v1.6 to 0.1 px. The alias rules still hold: every instance command in both answers and both saved command files (`T5/A/readback_global_pdi.txt`, `T5/C/readback_commands.sh`) has `-a pdi`; no alias placeholder and no invented alias. New in v1.7 path A: the default read method is list URLs (`readback_urls.txt`), with the global `now-sdk -a pdi` form as the alternative. The tester used the `now-sdk` form; both files were made by the tool.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Still open since v1.3: the path C answer ships `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 | T5/C |
| T5-2 | Still open: the template `README.md` in a path C project lists now-sdk commands with no `-a` and with `<x_scope>` placeholders. It warns about the default alias; a help file, not a command file. Note only. | tools (`fluent_template/README.md`), CHK-017 | T5/C |
| T5-3 | Still open: no pattern row says "a static card = Container with padding and border (Section 2.4)", and the Container id has many names (5.1 "Container", H.3 "Single column", 12 names in `catalog.json`). Both generators chose the tested Container again. | 13.2 (P05, P71), 2.4, H.0, H.3 | T5/A, T5/C (gen-notes) |
| T5-4 | Still open: node `styles` on a responsive page. LAY-001! and the LAY-004! table say `{"default":..., "queries":[...]}`; the tested card has `default` only and works at run time and in the editor (proved again). Say "`queries` only when the node has a per-breakpoint style". | 2.3, 2.4, LAY-001!, LAY-004! | T5/A, T5/C (gen-notes) |
| T5-5 | New in v1.7 (path A read by URL): the URLs need the instance host name, but no ask-first question asks for it. The answer writes `<instance>`, and `verify_readback.py --urls` accepts that placeholder while it refuses a placeholder alias. Add the host name to the ask-first list for path A when A9 is "no". | 15.1 (A8, A9), 14.5, tools | T5/A (gen-notes, confirmed) |
| T5-6 | Section 0.3 of the v1.7 prompt says "Still open after version 1.6" (line 294). Text only. | 0.3 | T5/A (gen-notes, confirmed) |
| T5-7 | The path C project is delivered with a `scopeId` already set (needed for the local build); 14.2 says to run `new-scope-id` after the pre-flight. The answer explained it and it worked, but the prompt should say which form the project carries. | 14.2, FLU-043 | T5/C (gen-notes) |
| T5-8 | Checks: phone size by device toolbar (a 375 px iframe in the tester's own tab works too); access check by impersonation (not possible in the shared session); no hint for an editor that stays on "Loading..." (a reload helped). Notes only. | 14.3 | T5/A, T5/C |

## New platform facts
None new. Confirmed again: content-width cards in a flex row with no `flex` on the items (LAY-016); `default`-only node styles work on a responsive page; the path C editor banner "Different application scope. The page is in <app name>." with "Edit in original scope", Save disabled; the same `uibm-n5` path in Global (`/now/`) and in an `x_` scope (`/x/906694/`) does not clash. Not a platform fact, only an observation: with many testers opening UI Builder at once, one editor open hung on "Loading..." for more than 3 minutes and a reload fixed it.

## Records left on the instance
T5/A: 10 rows, retrieved set `fffb9d737f8e5b40aef8bd877836e585`, local set `42de8b7e83749b10d6401665eeaad39e`. T5/C: app `093d7553d8d8813ff871d76f96ac7381` "UIBM N5 Fluent" (12 rows), rollback context `58fe8f7e83749b10d6401665eeaad352`. No incident read or changed. The session's current application and update set were not changed (Global / Default [Global] `0f069bb055b703102ca070799200e85d` before and after). My Chrome tab is closed. `T5/C/project/node_modules` deleted (no other `node_modules` under T5).
