# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 15:33 to 15:39 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 0)

The answer gives list URLs first, and the global `now-sdk` form "as an option". I ran the option form, each command with `-a pdi` (as written in the answer).

| Read | Result | Expected |
|---|---|---|
| 1 UI Builder version | `30.1.12` | `30.1.12` |
| 2 `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same, so no rebuild |
| 3 path `uibm-h5` and child paths | no row | no row |
| 4 route ACL `now.uibm-h5.*` | no row | no row |
| 5 app config "UIBM H5 Responsive" in Global | no row | no row |

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`. Retrieved set `71dd9e90aa19e0d97fa14b6d4b8e1c93`. Preview "Succeeded", Collisions 0, Inserted 10, Total 10, no preview problem shown. Commit "Succeeded" (22:34:35 UTC = 15:34:35 Denver). Local set `1d3ea7b2837c9b10d6401665eeaad3c1`, state complete: 10 `sys_update_xml` rows, `sys_update_set_log` 12 rows, all Info. Same as the answer says (10 and 12). |
| Q | PASS | Ran the 9 commands of `readback_global.txt` (all have `-a pdi`), then `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL: active, read, `ux_route`, admin_overrides true, advanced false, decision `allow`. One `sys_security_acl_role` row, role `itil`. |
| R | PASS | `/now/uibm-h5/home`, window 1512 px: "One", "Two", "Three" in one row, gap 16 px, computed padding 16px, titles visible. 375 px iframe of the same page in my own tab: one card per row, each 375 px wide, 88 px high, titles visible. No console error. Sizes below. |
| B | PASS | Editor URL from check 7 opened with no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3. No extra group node. Save disabled. Not saved. A "Did you know? You can tailor for different form factors" popover showed; not clicked. |
| S | not run | No natural change for this page. |
| N | not asked | Check 8 (impersonation) is for the final N step that runs alone; testers do not impersonate. |

## Card sizes (getBoundingClientRect through shadow DOM, element `now-uxf-page-simple-container`, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52; x 0 / 94 / 186) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, x 0, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

**Equal widths in the wide row: no.** Each card is as wide as its title (LAY-016 stays open). The answer said this before the test ("Open points").

## The answer's untested guesses and how they came out

- Cards are content width, not thirds: **true** (77.8 / 76.1 / 92.4).
- Breakpoint is 640 px of the page area: true (seen on path C with the same page JSON: 660 px gives a row, 640 px gives a column).
- `sys_uib_screen_test_values` left out (EXP-029): the editor opened with no problem. Not saved, so "UI Builder adds it on the first Save" was not tested.
- Log has 12 rows (10 plus start and end): **true**.

## Hand fixes
None.

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| A-1 | Still open (v1.8 T5-1): the request gives the alias `pdi` but not A9. The answer took A9 = no and put the list URLs first, the `now-sdk` form second. The prompt still does not say whether an alias means a global `now-sdk` exists. Both forms worked here. | 15.1.1 (A8, A9), 14.1 |
| A-2 | Still open: no pattern row for a static card (Container with padding, border, radius); the answer refers to "Section 2.4" for the card shape. | 2.4, 13.2 (P05) |
| A-3 | Section 0.3 line 298 says "Still open after version 1.8" and lists the STATE-006! modal clear as open, while v1.9 makes STATE-006! a critical rule. Text only. | 0.3 |

## Alias and file rules
Every `now-sdk` command in the answer and in `readback_global.txt` has `-a pdi`. No placeholder, no invented alias. No browser download was used.

## Records left on the instance
10 rows of `records.json` (ids as written), retrieved set `71dd9e90aa19e0d97fa14b6d4b8e1c93`, local set `1d3ea7b2837c9b10d6401665eeaad3c1`. No incident read or changed. Current application and update set not changed (Global / Default [Global] before and after). Added `readback/` in this folder.
