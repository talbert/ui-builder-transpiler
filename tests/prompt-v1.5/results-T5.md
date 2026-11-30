# Prompt v1.5 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 10:03 to 10:08 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `now-sdk build`, `now-sdk install -a pdi` (`node_modules` was already there). Q by `prompt/tools/verify_readback.py --alias pdi`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info, 0 preview problems; 3 cards in one row on wide, one per row at 375 px, padding 16px, titles visible; editor opens, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 12 rows in the app, no duplicate-entry log; same layout numbers as path A; editor banner "Different application scope. The page is in UIBM Y5 Fluent.", Save disabled. |

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px; heading box 30 px high. **Equal widths in the wide row: no.** Each card is as wide as its title. LAY-016 stays open. Both answers said this before the test, and both offered the grid form (P06) only on request, because it is not tested with a phone column.

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Compared |
|---|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.4; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.4; better than v1.0. No regression. |

The card sizes are the same as v1.1 to v1.4 to 0.1 px. The v1.5 text changes (Section 14, template A.2, tool messages) did not change this page.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Still open from v1.3/v1.4: the path C answer ships `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 | T5/C |
| T5-2 | No ask-first question for the now-sdk alias. Both answers wrote commands with `<alias>` / `<your alias>` in the answer text and saved no command file (correct by CHK-017). The path C project also carries `README.md` from `fluent_template/` with 6 `-a <alias>` lines; it is a template help file, not a run command file. Both generator notes ask for an alias question in 15.1. | 14 (CHK-017), 15.1, tools | T5/A, T5/C |
| T5-3 | Path A check 6 says "narrow the window"; a 375 px iframe of the page in the tester's own tab works too and does not change the shared window. Note only (same as v1.4). | 14.3 | T5/A |

## New platform facts
None new. Confirmed again: content-width cards in a flex row with no `flex` on the items (LAY-016); the path C editor banner "Different application scope. The page is in <app name>." with "Edit in original scope", Save disabled.

## Records left on the instance
T5/A: 10 rows, retrieved set `6242fd08a493356e4bf3532413fc4f12`, local set `47d2aaf6837c5b10d6401665eeaad30e`. T5/C: app `4f5a214f93e58b8aaa337bc99d9b27e9` (12 rows), rollback context `2d72e2b6837c5b10d6401665eeaad3fa`. No incident read or changed. Session's current application and update set not changed (global / `0f069bb055b703102ca070799200e85d` before and after). My Chrome tab is closed. `T5/C/project/node_modules` deleted.
