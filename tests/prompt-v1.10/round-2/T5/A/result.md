# T5 path A (update set XML), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix.

Tester run 2026-12-25, 00:56 to 01:16 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 1)

All commands as printed, each with `-a pdi`.

| Read | Result | Expected |
|---|---|---|
| 1 path `uibm-l5` and child paths | no row | no row |
| 2 route ACL `now.uibm-l5.*` | no row | no row |
| 3 app config "UIBM L5 Responsive" in Global | no row | no row |
| 4 `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same, so no rebuild |

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload in Chrome, retrieved set `efe0728280a8e410c6575d01744e1ed7`. Preview "Succeeded in 4 Seconds": Inserted 10, Updated 0, Deleted 0, Collisions 0, Total 10; 0 rows in `sys_update_preview_problem`. Commit at 01:04:10 Denver; I left the window at 99 percent, and the progress row then read "complete", "success", "Update set committed". Local set `0bb6153683911f50d6401665eeaad381`, complete: 10 `sys_update_xml` rows, log 12 rows, all Info, 0 Error. |
| Q | PASS | About one minute after the commit. 9 read-back commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-l5/home`: One, Two, Three in one row at 1440, 1070 and 768 px, one per row at 375 px. Card padding 16px, gap 16 px, 16 px of space at the page edges. No sideways scroll. No console error (only the platform's own "Cannot set property default" warnings from `uxasset/externals`). The page has no control to press. |
| B | PASS | The editor URL opened at the first load, with no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Body padding shows 16px on each side. Save disabled, never pressed. The "Did you know?" tip was not clicked. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `now.uibm-l5.*` `f3aa6bfd3bb14c30a1ed2d2faa916804`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

## Card sizes (getBoundingClientRect, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1070 px window; 1440, 768 and 641 px frames (row; x 16 / 109.8 / 201.9, y 68) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 640 px frame (column, x 16, y 68 / 172 / 276) | 608 x 88 | 608 x 88 | 608 x 88 |
| 375 px frame (column, x 16, y 68 / 172 / 276) | 343 x 88 | 343 x 88 | 343 x 88 |

The 1440, 768, 641, 640 and 375 px widths were same-origin frames on the same page in my own tab; the window is shared with other testers, so I did not resize it. The change is exactly between 641 and 640 px, as the answer says.
Equal widths in the row: no, each card is as wide as its title. The answer says this before the test and offers another form.
Each title is inside its card. Below it there is more white space than above it (40 px and 16 px), because the Heading component is 54 px high for a 30 px text.

## Hand fixes
None. The answer has the two lines `cd <folder>` and `T=<path to prompt/tools>` to fill in; I filled them in.

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| A-1 | Still open: cards in the row are as wide as their titles, so on a 1440 px page the row ends at x 294. The answer is open about it. | LAY-016, 0.3 |
| A-2 | Small: the space below a card title is 40 px, above it 16 px. The Heading component adds 24 px below its text. The component list names a property `hasNoMargin` (default `false`), but I found no rule that says to use it for a title in a card. Not tested. | LAY-016, Heading row of the component list |

Fixed since round 1: no scratch folder paths in the answer; the page edge has 16 px of space; the answer says to load a page again when it stays at "Loading...".

## Records left on the instance
The 10 rows of `records.json`, retrieved set `efe0728280a8e410c6575d01744e1ed7`, local set `0bb6153683911f50d6401665eeaad381`. No incident made or changed. Current application and update set preference unchanged. Added here: `readback/`, `readback.sh`.
