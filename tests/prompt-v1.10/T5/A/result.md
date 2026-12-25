# T5 path A (update set XML), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix.

Tester run 2026-12-24, 23:07 to 23:27 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 1)

All commands as printed, each with `-a pdi`.

| Read | Result | Expected |
|---|---|---|
| 1 path `uibm-k5` and child paths | no row | no row |
| 2 route ACL `now.uibm-k5.*` | no row | no row |
| 3 app config "UIBM K5 Responsive" in Global | no row | no row |
| 4 `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same, so no rebuild |
| 5 components Heading and Container | 2 rows | 2 rows |
| 6 UI Builder version | 30.1.12 | 30.1.12 |

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload in Chrome, retrieved set `5b88cb862111e82be82f7c07228d9248`. Preview "Succeeded in 1 Second": Inserted 10, Updated 0, Deleted 0, Collisions 0, Total 10; 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" at 23:14:44 Denver. Local set `fbadf0fa831ddb50d6401665eeaad3b7`, complete: 10 `sys_update_xml` rows, log 12 rows, all Info, 0 Error. |
| Q | PASS | About one minute after the commit. 9 read-back commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k5/home`: One, Two, Three in one row at 1456 px and 768 px, one per row at 375 px. Padding 16px, gap 16 px, titles visible, no sideways scroll. No console error (only the platform's own "Cannot set property default" warnings from `uxasset/externals`). The page has no control to press. |
| B | PASS | The editor URL opened with no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. At the first look (20 s) the canvas was still loading; at a second open (30 s) it showed the three cards. Save disabled, never pressed. The "Did you know?" tip was not clicked. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `now.uibm-k5.*` `49029c557f854e25972be7a4601dae8c`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

## Card sizes (getBoundingClientRect, `now-uxf-page-simple-container`, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1456 px window (x 0 / 93.8 / 185.9, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 768 px frame | 77.8 x 88 | in the row (screenshot; the numbers were cut off in the output) | in the row (screenshot) |
| 375 px frame (x 0, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

768 and 375 px were same-origin frames on the same page in my own tab: the window is shared with other testers, so I did not resize it.
Equal widths in the row: no, each card is as wide as its title. The answer says this before the test and offers another form.

## Hand fixes
None. The files were moved from the generator's folder to this one, so I used the workaround that the answer names (new read-back commands with `verify_readback.py ... --global --alias pdi`).

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| A-1 | Small: the answer's commands and `readback_commands.sh` hold absolute paths of the generator's own scratch folder. The answer warns about it and names the way out, so nothing broke. | 14.3 |
| A-2 | Still open: cards in the row are as wide as their titles (LAY-016). The answer is open about it. | LAY-016, 0.3 |

Fixed since v1.9: the answer uses the global `now-sdk` directly (the request now says that it is there), and it saves the read-back commands in a file.

## Records left on the instance
The 10 rows of `records.json`, retrieved set `5b88cb862111e82be82f7c07228d9248`, local set `fbadf0fa831ddb50d6401665eeaad3b7`. No incident made or changed. Current application and update set preference unchanged. Added here: `readback/`.
