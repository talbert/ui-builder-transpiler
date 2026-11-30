# Prompt v1.4 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 01:33 to 01:53 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info; 3 cards in one row on wide, one per row at 375 px, 16px padding, titles visible; editor opens, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 12 rows in the app; same layout numbers as path A; editor banner "Different application scope. The page is in UIBM X5 Fluent.", Save disabled. |

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px. **Equal widths in the wide row: no** (each card is as wide as its title). LAY-016 stays open. Both answers said this before the test.

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Compared |
|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. |

The card sizes are the same as v1.1, v1.2 and v1.3 to 0.1 px. The new A.1/A.2 templates and `check_page.py` of v1.4 did not change this page.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Still open from v1.3: the answer ships `project/build.log`, and APPLY_STEPS overwrite it with `tee build.log`. Harmless. | 14.3 | T5/C |
| T5-2 | Check 6 of path A asks to make the window 640 px or less; a 375 px iframe of the page works too and does not change the window. Note only. | 14.3 | T5/A |

## New platform facts
None new. Confirmed again: the path C editor banner "Different application scope. The page is in <app name>." with "Edit in original scope", Save disabled. In a background Chrome tab the UI Builder editor could stay blank for minutes; a reload of the tab made it paint in about 40 s.

## Records left on the instance
T5/A: 10 rows, retrieved set `69913775ad5669da7975062b30b0c93e`, local set `cbce683a83bc1b10d6401665eeaad35c`. T5/C: app `6062f87ff9673a34fa14528035eb6daf` (12 rows), rollback context `318e2cf683bc1b10d6401665eeaad3f8`. No incident read or changed. Session's current application and update set not changed (Global / Default [Global] before and after). My Chrome tab is closed.
