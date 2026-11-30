# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T5). No hand fix.

Tester run 2026-11-30, about 01:36 to 01:50 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome (own tab, closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload with `sysparm_target`, Preview "Succeeded", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `cbce683a83bc1b10d6401665eeaad35c` complete, 10 `sys_update_xml` rows, `sys_update_set_log` 12 rows, all Info. |
| Q | PASS | `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (10 rows). ACL `now.uibm-x5.*`: active, read, `ux_route`, admin_overrides true, allow; one role row `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | Wide (1512 px): 3 cards in one row, gap 16px, padding 16px, white background, titles "One", "Two", "Three" visible. 375 px iframe: one card per row, full width, padding 16px, titles visible. No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen) opened. No repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3. No extra group node. Save disabled (nothing changed). Only a "Did you know? You can tailor for different form factors" tip. Not saved. |
| S | not run | No natural change for this page. |
| N | not asked | Access by impersonation is for the final step of the plan (testers do not impersonate). |

## Pre-flight (all read-only, `now-sdk query -a pdi`)
1. `sys_ux_page_registry` `path=uibm-x5^ORpathSTARTSWITHuibm-x5/`: 0 rows. Free.
2. `sys_user_role` `name=itil`: `282bf1fac6112285017366cb5f867469`, as the answer expects. No rebuild.
3. `sys_ux_app_config` `name=UIBM X5 Responsive`: 0 rows. Free.
4. `sn_ui_builder` version 30.1.12.
5. Container `d356d14b6e293a3020a244b63d278d8f` and Heading `1f6e0643eca7a637e36bd7833549ec9e` exist.

The steps were clear and easy.

## Card sizes (getBoundingClientRect of `now-uxf-page-simple-container`, through shadow DOM)

| Width | One | Two | Three | Parent |
|---|---|---|---|---|
| 1512 px window (y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 | `flex-direction: row`, gap 16px |
| 375 px iframe (y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 | `flex-direction: column`, gap 16px |

Heading height 54 px; 54 + 2 x 16 padding + 2 x 1 border = 88. **Equal widths in the wide row: no.** Each card is as wide as its title. LAY-016 stays open. The answer said this before the test ("Not fully tested", Card widths).

Screenshots: `tester/runtime-wide.png`, `tester/runtime-375.png`.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Cards are as wide as their content in the row (not equal) | True, as said. |
| "Phone" = page element 640 px or less (`reference: macroponent`) | Works: the 375 px iframe stacks the cards. |
| Heading level 2 for card titles | Renders well (54 px high heading). |
| Fixed border and white background | Shown as said. |

## Hand fixes
None.

## Prompt problems found
None new. Small: check 6 says "make the window 640 px or less"; the 375 px iframe also works and does not touch the window (Section 14.3).

## Session state
The shell header showed "Application scope: Global" and "Update set: Default [Global]" before and after my run. I did not change it.

## Records made
The 10 rows of `records.json` (sys_ids as written). Retrieved set `69913775ad5669da7975062b30b0c93e`, local set `cbce683a83bc1b10d6401665eeaad35c`. No incident read or changed.

## Files added
`readback/` (9 files), `tester/runtime-wide.png`, `tester/runtime-375.png`.
