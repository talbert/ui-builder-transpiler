# Prompt v1.2 full rerun, test T5 (Responsive cards): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 19:18 to 19:27 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info; row of 3 cards on wide, one per row at 375 px, 16px padding, titles visible; editor opens with the answer's URL. |
| T5/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 12 rows in the app; same layout numbers as path A; editor banner "Different application scope. The page is in UIBM V5 Fluent." |

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px in both forms; computed padding 16px; `flex` `0 1 auto`. **Equal widths in the wide row: no** (each card is as wide as its title). LAY-016 stays open: the form that gives equal widths in the row and full height in the column is still not tested. Both answers said this before the test and asked it as an open question.

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Compared |
|---|---|---|---|---|
| T5/A | FAIL (R: layout version; cards squashed on a phone) | PASS (B note: route name in editor URL) | PASS | Same as v1.1; better than v1.0. The v1.1 editor-URL note is fixed (route sys_id now in the URL). No regression. |
| T5/C | FAIL (R) | PASS (B note: route name in editor URL) | PASS | Same as v1.1; better than v1.0. Editor URL now right. No regression. |

The card sizes are the same as v1.1 to 0.1 px (v1.1: 77.8 / 76.1 / 92.4 and 375 x 88).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | `verify_readback.py` prints `> readback/...`; the path C answer runs the queries from `project/`, so the user must change it to `../readback/...`. A tool option for the output folder would remove this step. Small. | 14.3, tools | T5/C |
| T5-2 | Path A answer gives only the browser `--urls` form for the read-back; `--alias` also works. Note only. | 14.3 | T5/A |

## New platform facts
None new. Confirmed again: the path C editor banner text "Different application scope. The page is in <app name>." with "Edit in original scope", and Save disabled.

## Records left on the instance
T5/A: 10 rows, retrieved set `c8dba2a99ccd40dccf901d2b6c713d20`, local set `ff885faa83301b10d6401665eeaad36d`. T5/C: app `e60fd1da7c6583fc485d6dc6eba92d01` (12 rows), rollback context `c108136283bcd710d6401665eeaad355`. No incident read or changed. Session's current application and update set not changed.
