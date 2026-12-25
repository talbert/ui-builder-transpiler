# T13 path C, second round ("UIBM L22 Lights"), result

Status: **PASS**. The fault of the first round (the end window shows the points of an earlier game) is gone.
Two testers, 2026-12-25, Denver time. The first one was stopped by a shutdown at about 01:25. The second one worked from 08:43 to 09:00.
dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.

Pages: https://dev435256.service-now.com/x/906694/uibm-l22/game and https://dev435256.service-now.com/x/906694/uibm-l22/scores

**Done by the first tester** (logs in `project/`): npm install, pre-flight, build, install, the reads after the install, the read-back. The first tester also played 9 games (9 score rows, 01:18 to 01:23), but wrote no notes about them. They are not counted here.
**Done by the second tester:** a check that all of this is complete, the verify tool again on the same read-back files, and all checks R, B and N below. Nothing was installed a second time.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | Scope and name free, path `uibm-l22` and ACL `x.906694.uibm-l22.*` free, one `itil` row, company code 906694 (`project/preflight.log`, 01:06). |
| I | PASS | App id `f560b438bb1c50dffb38955c9de9e9dc`. Build with no ERROR line, no DELETE, 45 files, as the answer said. "Installation completed" at 01:07:03, rollback context `fe57dd3a83911f50d6401665eeaad33c`. `syslog` "Duplicate entry" for this app in 24 hours: empty. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 23 notes (16 V06 filled defaults, 7 V02 roles bound by name). `sys_metadata`: 46 rows (45 and one `ua_table_licensing_config`), as the answer said. |
| R | PASS | 10 whole games. See below. The chart was seen only with the storage error caught. |
| B | PASS | Both editor URLs open at the first load, no repair prompt. Game: Modals > Result modal (Result points, Play again button); Body > Page title, Clock, Points, Start button, Board box > Squares; data resource Save score. Scores: Page title, Best title, No scores, Score box > Score lines > Score line (Score player, Score points), Games chart; data resource Best scores. Scope banner, Save off. Game has 2 warnings: "This data broker is not eligible for early evaluation" (Save score) and "Provide a concise description ..." (Square). Scores has 1; I did not open it. Nothing saved. |
| S | not run | Path C. |
| N | PASS for the admin checks; access with only `itil` not run | One saved row per game with the right points and player. `sys_scope_privilege`: only `GlideRecord.setValue` and `GlideRecord.insert`, both allowed. A user without `itil`: Access Denied (see "Seen by chance"). A user with only `itil`: impersonation step. |

## The games

Each game was read on the page, in the end window and in `x_906694_uibm_l22_score.score`. A script in the page wrote down each change; all presses were real clicks and keys.

| Game | Started with | Page | End window | Saved row |
|---|---|---|---|---|
| 1 | Start | 3 | 3 | 3 |
| 2 | Play again, no press | 0 | **0** (after 3) | 0 |
| 3 | Play again, no press (same points as before) | 0 | 0 | 0 |
| 4 | Play again | 2 | 2 | 2 |
| 5 | Play again (same points as before) | 2 | 2 | 2 |
| 6 | Play again, no press | 0 | **0** (after 2) | 0 |
| 7 | Play again by keyboard | 0 | 0 | 0 |
| 8 | X, then Start | 1 | 1 | 1 |
| 9 | X, then Start, no press | 0 | **0** (after 1) | 0 |
| 10 | New page load, Start | 5 | 5 | 5 |

Games 1 to 7 are one row with Play again on one page load. The text in the window was 0 already in the moment after Play again, while the window closed.

## Checks in Chrome

| Check | Result |
|---|---|
| Opens, no console error | PASS. Only `QuotaExceededError` of the shell ("Error saving toolbar buttons to storage"): the page storage of this instance is full in this Chrome. |
| Press a square before Start | PASS: nothing happens |
| Lit square: one point, another square lights up | PASS |
| Wrong square: one point less, the lit square stays | PASS (2 to 1 in game 4) |
| Never under zero | PASS (game 1, wrong press at 0) |
| One second per second | PASS: game 2, 30 to 0 in 30.05 seconds, no step missing |
| Start pressed again during a game | PASS: no reset, no second clock (games 1 and 7) |
| Leave and come back | PASS: left at 22 seconds, 2 points, square 8; 6.8 seconds on Scores; back at 22 seconds, 2 points, square 8, then the clock went on |
| End window opens once | PASS |
| Play again: 0 points, 30 seconds, one lit square | PASS |
| Presses after the end | PASS: nothing happens |
| Keyboard | PASS: Tab and Return on Play again; Tab to a square and Space gives the point |
| Five best scores with names | PASS: 4, 3, 3, 2, 2, all "System Administrator" |
| Bar chart | PASS **with the storage error caught**: 18 games, equal to 18 rows. One player, so one bar. |
| New score on Scores without a reload | PASS: after game 10 the list is 5, 4, 3, 3, 2 and the bar is 19 |
| Sizes and placement | PASS: 16 px at the page edges, nine squares of 155 x 80 px with gaps of 8 px; the end window has no scroll bar |
| Scores before the first game ("Nobody has played yet.") | not run: the table was not empty any more |

**The chart.** Without help it shows only its title. The answer names this case. On one fresh load of Scores I wrapped `Storage.prototype.setItem` in a try/catch, in that page only, about 1.6 seconds after the load began. It caught 4 errors. The storage was not cleared.

## Smaller points
- **The lines of the score list are closer than written.** The Container "Score line" has a `padding` of 8 px and a line below it. Neither shows: the rows are 16 px high with no line. Cause: this Container is a child of a Repeater with `layout` `null`, and there it is drawn as `display: inline`. The prompt does not warn about it. The list is still easy to read.
- After Play again by keyboard the focus is on no control; the next Tab goes to "Skip to main content".
- The end window opens with the tooltip "Close dialog" on its corner, because the X has the focus.

## Seen by chance
At 08:43 another job on this Mac (a different game) was impersonating its own test user in the same session. My first load of the Game page ran as that user. That user has no `itil`, and the page said "Access Denied". I waited until that impersonation ended at 08:46:09. I did not impersonate. No other impersonation started during the tests of 08:46 to 08:59.

## Hand fixes
None.

## Files
From the first tester, in `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `post.log`, `readback.sh`, `readback.log`, `readback/`, `verify.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, the `scopeId`. `node_modules` was already gone. From the second tester: this file.

## Prompt problems found
1. A Container inside a Repeater with `layout` `null` is `display: inline`: `padding` above and below and the border do not show. Not tested as a cure: a layout on the Repeater, or `"display": "block"` in the styles of the Container.
