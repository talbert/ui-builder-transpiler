# T13 path C, second run ("UIBM K22 Lights"), result

Status: **PARTIAL**. Pre-flight, I, Q and B pass. R fails on one check: **the end window can show the points of an earlier game.** All other game and Scores checks pass.
Tester run 2026-12-24, 23:26 to 23:51 Denver. dev435256, UI Builder 30.1.12, admin. Every `now-sdk` command ran with `-a pdi`.
SDK 4.14.3 (project). 10 whole games played.

Pages: https://dev435256.service-now.com/x/906694/uibm-k22/game and https://dev435256.service-now.com/x/906694/uibm-k22/scores

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS, all match | Scope and name free, UI Builder 30.1.12, company code 906694, one `itil` row, path `uibm-k22` and ACL `x.906694.uibm-k22.*` free. Output in `project/preflight.log`. |
| I | PASS | Scope id `0a346595b50dd17a7a987de31030f088`. Build: no ERROR line, no DELETE, 47 files, `check_page.py` clean with the one note about `result_modal` that the answer names. Install at 23:29:22: "Installation completed", rollback context `33014176839ddb50d6401665eeaad366`. `syslog` "Duplicate entry" for this app: empty. |
| Q | PASS | `sys_metadata`: 48 rows (47 and one `ua_table_licensing_config`), as the answer said. `verify_readback.py dist/built-records.json readback --alias pdi`: 0 errors, 0 warnings, 26 notes (19 V06 filled defaults, 7 V02 roles bound by name). |
| R | **FAIL (one check)** | See the two parts below. |
| B | PASS | Both editor URLs open with no repair prompt. Game: Modals > Result modal (Result points, Save status, Again button); Body with Heading 1, Help text, Numbers (Seconds left, Points now) and more below; data resource Save score. Scores: Heading 1, Best title, No scores, Best box > Best list > Best card, Games chart; data resource Top scores. Scope banner, Save disabled. Each page shows a warnings badge "2"; I did not open it. |
| S | not run | Path C. |
| N | PASS for the admin checks; access not run | 10 finished games, 10 score rows with 10 keys and the right points. `sys_scope_privilege`: only `GlideRecord.setValue` and `GlideRecord.insert`. `sys_app.runtime_access_tracking` is `permissive`. Access, saving and chart data for a user with only `itil`: impersonation step. |

## The failure

**What happens.** End a game with 1 or more points, press Play again, and end the next game with 0 points without a hit. The window then shows the old points. The page behind it and the saved row are right.

| Game | Started with | Page and saved row | End window |
|---|---|---|---|
| 5 | Play again, after 5 points | 0 | **5** |
| 6 | Play again | 0 | **5** |
| 8 | Play again, after 1 point | 0 | **1** |
| 10 | X, then Start 2 seconds later, after 1 point | 0 | 0 (right) |

Games 1, 2, 3, 4, 7 and 9 showed the right points (4, 2, 0, 5, 1, 1).

**Cause.** `again()` in the include runs `resultWindow(false)` and `start()` in one script run. `start()` sets the points to 0 while the window closes, and the text in the window does not get that change. A log of the page showed it: after Play again the label inside the window stayed "Your points: 1"; after X and Start the hidden label changed to 0. The text is sent again only when it changes, so a game that stays at 0 keeps the old number.

**At fault: the prompt.** Section 7.8, line 1704: "Play again calls `resultWindow(false)` and then `start()`." The answer follows it exactly. The lost change itself is how the platform works.

**Possible fixes, not tested.** Close the window first and start the game from a later timer; or write the end text in its own state when the game ends.

After the failure I played games 7 to 10 to find the cause, and did the read-only B check. Nothing was repaired.

## Checks in Chrome (real clicks; a script in the page only read values)

| Check | Result |
|---|---|
| Opens, no console error | PASS |
| Press a square before Start | PASS: nothing happens |
| Lit square: one point, another square lights up | PASS |
| Wrong square: one point less, same square stays lit | PASS (2 to 1, 1 to 0) |
| Never under zero | PASS (several wrong presses at 0) |
| One second per second | PASS: 23 steps in 22,988 ms in game 2 |
| Start pressed again during a game | PASS: no reset, no second clock |
| Leave and come back | PASS: left at 21 seconds, 1 point, square 5; about 30 seconds later the same values, and the clock went on. Left several times; game 1 still had about 30 seconds of play in all. |
| End window opens once | PASS |
| End window shows the right points | **FAIL** in games 5, 6 and 8 |
| Play again: 0 points, 30 seconds, new lit square | PASS on the page |
| Presses after the end | PASS: nothing happens |
| One saved row per game, right player | PASS |
| Scores before the first game | PASS: "No scores yet. Play a game first."; the chart says "No data available." |
| Five best scores with names | PASS: after 6 games 5, 4, 2, 0, 0; after 10 games 5, 4, 2, 1, 1 (player "System Administrator") |
| Bar chart | PASS **with the storage error caught**: 2, 3, 6, then 10 games. One player only, so one bar. |
| New score on Scores without a reload | PASS for the list and the chart |

**The chart.** Without help it showed only its title, because the page storage of this instance is full in this Chrome (`QuotaExceededError`). The answer names this case. On one fresh load of Scores I wrapped `Storage.prototype.setItem` in a try/catch, in that page only. The storage was not cleared.

## Smaller points
- The end window always shows a scroll bar: its content is a little higher than the window.
- The window opens with the tooltip "Close dialog" over its corner, because the X has the focus.
- The tooltip of a side icon covers the icon beside it. Move the mouse away before the next click.

## Hand fixes
None.

## Files added by the tester
`result.md`; in `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `rb_cmds.txt`, `readback/`, `dist/`, `target/`, `.now/`, `package-lock.json`, `src/fluent/generated/keys.ts`, and the `scopeId`. `node_modules` deleted.

## Prompt problems found
1. Section 7.8, line 1704 (Play again): causes the failure above.
2. The older run `T13/C` has the same line (`playAgain: () => { resultWindow(false); start(); }`). Its PASS did not test a second game that ends with 0 points.
3. `CHECKS_AFTER_APPLY` has no check for a game with 0 points after Play again, so a user would not find the fault.
4. The size of the end window: no advice that avoids the scroll bar.
