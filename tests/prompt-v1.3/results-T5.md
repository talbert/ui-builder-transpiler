# Prompt v1.3 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 00:30 to 00:36 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info; 3 cards in one row on wide, one per row at 375 px, 16px padding, titles visible; editor opens with the answer's URL, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 12 rows in the app; same layout numbers as path A; editor banner "Different application scope. The page is in UIBM W5 Fluent.", Save disabled. |

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px; `flex` `0 1 auto`. **Equal widths in the wide row: no** (each card is as wide as its title). LAY-016 stays open. Both answers said this before the test and asked it as an open question.

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Compared |
|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. The v1.2 note T5-1 (read-back paths from `project/`) did not come back. |

The card sizes are the same as v1.1 and v1.2 to 0.1 px.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Check 7 says "the experience shows Roles: itil" but not where to look in UI Builder. Small. | 14.3 | T5/A |
| T5-2 | The answer ships a `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 | T5/C |

## New platform facts
None new. Confirmed again: path C editor banner "Different application scope. The page is in <app name>." with "Edit in original scope", Save disabled. In UI Builder the canvas can paint a few seconds after the tree shows (first screenshot empty, canvas iframe already had the headings).

## Records left on the instance
T5/A: 10 rows, retrieved set `0055d97bd782d91d7353c4fa6a335bbf`, local set `b88f587e83b81b10d6401665eeaad331`. T5/C: app `e4c2195ceb0d08929fe6115401628289` (12 rows), rollback context `4c5f987283b81b10d6401665eeaad304`. No incident read or changed. Session's current application and update set not changed. My Chrome tab is closed.
