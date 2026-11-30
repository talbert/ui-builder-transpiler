# Prompt v1.6 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 11:38 to 11:44 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build` (offline; the command has no `-a` option), `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info, 0 preview problems; 3 cards in one row on wide, one per row at 375 px, padding 16px, titles visible; editor opens, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run (answer says skip) | not asked | **PASS** | 12 rows in the app, no duplicate-entry log, read-back clean (1 V02 note, expected); same layout numbers as path A; editor banner "Different application scope. The page is in UIBM M5 Fluent.", Save disabled. |

Pre-flight: all queries empty or as expected on both paths (path free, `itil` = `282bf1fac6112285017366cb5f867469`, scope and name free).

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px; heading 30 px high (341 px wide at 375 px); computed `flex: 0 1 auto` on each card. **Equal widths in the wide row: no.** Each card is as wide as its title. LAY-016 stays open. Both answers said this before the test and offered the grid form (P06) only on request.

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Compared |
|---|---|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.5; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.5; better than v1.0. No regression. |

The card sizes are the same as v1.5 to 0.1 px. The v1.6 alias changes worked here: every instance command in both answers and both saved command files (`T5/A/readback_commands.sh`, `T5/C/verify_commands.txt`) has `-a pdi`. No placeholder and no invented alias. This fixes v1.5 problem T5-2 (`<alias>` in the answer text).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Still open from v1.3 to v1.5: the path C answer ships `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 | T5/C |
| T5-2 | The template `README.md` in a path C project still lists now-sdk commands with no `-a` and with `<x_scope>` placeholders. It warns that no `-a` means the default alias, so it is a note only; it is a help file, not a run command file. | tools (`fluent_template/README.md`), CHK-017 | T5/C |
| T5-3 | `prompt/tools/README.md` line 3 still says "the prompt (version 1.4)". | tools | T5/C (gen-notes) |
| T5-4 | No pattern row says "a static card = Container with padding and border (Section 2.4)"; both generators had to choose between Container and Card Base Container. Both chose the tested Container. Also: the Container id has several names in Appendix H ("Flexbox", "Grid", "Four columns" ...); one line in H.0 would help. | 13.2 (P05, P71), 2.4, H.0 | T5/A, T5/C (gen-notes) |
| T5-5 | Node `styles` on a responsive page: Section 2.4 says `{"default":..., "queries":[...]}`; the tested card has `default` only. Proved again here: `default` only works at run time and in the editor. Say "`queries` only when the node has a per-breakpoint style". | 2.4, LAY-001! | T5/A, T5/C (gen-notes) |
| T5-6 | Path A check 6 says "narrow the window"; a 375 px iframe in the tester's own tab works too. Check 8 and the path C Access row ask for impersonation, which the shared session cannot do. Notes only. | 14.3 | T5/A, T5/C |

One generator note was wrong: both notes doubt the read index's "about 770 KB". The v1.6 prompt file is 770,436 bytes (6,838 lines), so the figure is right.

## New platform facts
None new. Confirmed again: content-width cards in a flex row with no `flex` on the items (LAY-016); `default`-only node styles work on a responsive page; the path C editor banner "Different application scope. The page is in <app name>." with "Edit in original scope", Save disabled.

## Records left on the instance
T5/A: 10 rows, retrieved set `88c961d46671789632e7c54f6c425325`, local set `eac83a3a83709b10d6401665eeaad34f`. T5/C: app `6f3638a3fcccca5cceb48dba37a391e6` "UIBM M5 Fluent" (12 rows), rollback context `e36836f683709b10d6401665eeaad33c`. No incident read or changed. The session's current application and update set were not changed (global / Default [Global] `0f069bb055b703102ca070799200e85d` before and after). My Chrome tab is closed. `T5/C/project/node_modules` deleted (no other `node_modules` under T5).
