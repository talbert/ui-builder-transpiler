# T14 path A, second round ("UIBM L23 Lights"), result

Status: **PASS**. The fault of the first round (the end window shows the points of an earlier game) does not come here.
Two testers, 2026-12-25, Denver time. The first one was stopped by a shutdown at about 01:25. The second one worked from 08:43 to 09:00.
dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Pages: https://dev435256.service-now.com/now/uibm-l23/game and https://dev435256.service-now.com/now/uibm-l23/about

**Done by the first tester** (logs in this folder): pre-flight, import, preview, commit, read-back.
**Done by the second tester:** a check that all of this is complete, the verify tool again on the same read-back files, and all checks R, B and N below. Nothing was imported a second time.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | Path, ACL, shared script and app config free; `itil` has the sys_id that the answer needs (`preflight.log`, 01:06). |
| I | PASS | Retrieved set `8324cdac36dfb30dcf3b9ebfc9d84caf`, state committed, 01:09:00. One local set `29d7553e83911f50d6401665eeaad30c`, complete, 19 `sys_update_xml` rows, as the answer said. `sys_update_set_log` with status Error: empty. `sys_update_preview_problem` for this set: 0 rows (read now; the first tester left no note of the preview). |
| Q | PASS | `verify_readback.py --global`: 0 errors, 0 warnings, 0 notes. 12 files, all with rows. |
| R | PASS | 7 whole games. See below. |
| B | PASS | Both editor URLs open at the first load, no repair prompt. Game: Modals > Result modal (Result points, Play again button); Body > Page title, Clock, Points, Start button, Board box > Squares > Square. About: Page title, Rule 1 to Rule 5. Game has a warnings badge "1", which the answer names; I did not open it. About has none. Nothing saved. |
| S | not run | Not part of this run. |
| N | PASS for the admin checks; access not run | One local set, no errors in its log, no table and no server code. With and without `itil`: impersonation step. |

## The games

This game saves no scores, so there is no row to compare. All presses were real clicks and keys.

| Game | Started with | Page | End window |
|---|---|---|---|
| 1 | Start (pressed twice) | 2 | 2 |
| 2 | Play again, no press | 0 | **0** (after 2) |
| 3 | Play again | 1 | 1 |
| 4 | Play again (same points as before) | 1 | 1 |
| 5 | Play again, no press | 0 | **0** (after 1) |
| 6 | Play again, partly by keyboard | 1 | 1 |
| 7 | X, then Start, no press | 0 | **0** (after 1) |

## Checks in Chrome

| Check | Result |
|---|---|
| Opens, no console error | PASS. Only `QuotaExceededError` of the shell ("Error saving toolbar buttons to storage"): the page storage of this instance is full in this Chrome. |
| Press a square before Start | PASS: nothing happens |
| Lit square: one point, another square lights up | PASS |
| Wrong square: one point less, the lit square stays | PASS (1 to 0 in games 1 and 6) |
| Never under zero | PASS (game 1, wrong press at 0) |
| One second per second | PASS: game 2, 30 to 0 in 29.99 seconds, no step missing |
| Start pressed twice, 78 ms apart, and again during game 6 | PASS: no reset, no second clock |
| Leave and come back | PASS: left at 21 seconds, 1 point, square 2; 6.5 seconds on About; back at 21 seconds, 1 point, square 2, then the clock went on |
| End window opens once | PASS |
| Play again: 0 points, 30 seconds, one lit square | PASS |
| Presses after the end | PASS: nothing happens |
| Keyboard | PASS: Tab to the lit square and Return gives the point; Space on a wrong square takes one |
| About | PASS: heading "How to play" and five rules; opens from the icon and by its own address |
| Sizes and placement | PASS: 16 px at the page edges, nine squares of 155 x 80 px with gaps of 8 px; the end window has no scroll bar |

## Smaller points
- The end window opens with the tooltip "Close dialog" on its corner, because the X has the focus.
- On the first direct load of About, after 7 seconds, the side bar showed only one icon and "...". The header was still loading too. On the second load both icons were there.
- For a moment after the return to Game the browser tab says "Game" and not "UIBM L23 Lights"; later it is right.

## Hand fixes
None.

## Files
From the first tester: `preflight.log`, `readback.sh`, `readback.log`, `readback/`, `verify.log`. From the second tester: this file.

## Prompt problems found
None.
