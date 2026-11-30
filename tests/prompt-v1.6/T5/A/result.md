# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 11:38 to 11:44 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome (own tab, closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Inserted 10, Collisions 0. Commit "Succeeded in 1 Second". Local set `eac83a3a83709b10d6401665eeaad34f` complete. `sys_update_set_log`: 12 rows, all Info. `sys_update_xml`: 10 rows. |
| Q | PASS | The 9 commands in `readback_commands.sh` (all with `-a pdi`), then `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-m5.*` (`21ef27cad991401a97c29e5b660c975b`): Global, active true, admin_overrides true, read, allow, type ux_route. ACL role row `5432d41c2236443bbdc53d54fe107dd1` with role `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-m5/home` at 1512 px: three cards "One", "Two", "Three" in one row (all at y 52), 16 px gap, computed padding 16px, grey border. 375 px iframe of the same page in my own tab: one card per row (y 52 / 156 / 260), each 375 px wide, heading 341 x 30 (visible). No console error. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen) opened with no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Only the normal "Did you know? You can tailor for different form factors" tip. Save was not pressed. |
| S | not run | No natural change for this page. |
| N | not asked | Check 8 (impersonation) is not done by testers in this rerun (PLAN: no impersonation in the shared session). |

## Pre-flight (step 0, all with `-a pdi`)
- 0.1 `sn_ui_builder` 30.1.12.
- 0.2 no `sys_ux_page_registry` row with path `uibm-m5`.
- 0.3 `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file; no rebuild).
- 0.4 no Global app config "UIBM M5 Responsive". 0.5 no ACL `now.uibm-m5.*`.
The steps were clear and easy to follow.

## Card sizes (getBoundingClientRect through shadow DOM, card = `now-uxf-page-simple-container`)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (stacked) | 375 x 88 (y 52) | 375 x 88 (y 156) | 375 x 88 (y 260) |

Each card has computed `flex: 0 1 auto`. **Equal width in the wide row: no.** Each card is as wide as its title (LAY-016 stays open). The answer said this before the test.

## The answer's untested guesses and how they came out
- "Each card in the row is as wide as its content, not equal width": true (77.8 / 76.1 / 92.4 px).
- "The phone breakpoint is the page element 640 px or less": at 375 px the cards stack. (A width between 640 and the window was not tried.)
- The border, radius and background keys added by the model: they show (1px solid rgb(201, 203, 205)); no harm.

## Hand fixes
None.

## Command files and alias
`readback_commands.sh` holds `-a pdi` on every now-sdk line. No placeholder and no invented alias. Every pre-flight and check command in `answer.md` has `-a pdi`.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | Check 6 says "make the window narrower"; a 375 px iframe in the tester's own tab does the same and does not change the shared window. Note only (same as v1.4, v1.5). | 14.3 |
| A-2 | Check 8 asks for impersonation, which a shared admin session cannot do safely. Note only; the PLAN moves it to the final N step. | 14.3 |

## Records left on the instance
The 10 rows of `records.json` (ids as written). Retrieved set `88c961d46671789632e7c54f6c425325`, local set `eac83a3a83709b10d6401665eeaad34f`. No incident was read or changed. The session's current application (global) and update set (Default [Global] `0f069bb055b703102ca070799200e85d`) were the same before and after. Added: `readback/`.

## After reading gen-notes.md (read after the results above were written)
- Note 1 and 2 (what a "card" is, and the extra border keys): the Container card with border works; a rule "a static card = Container with padding and border (Section 2.4)" would still help.
- Note 3 (node `styles` with `default` only on a responsive page): works at run time and in the editor. So `queries` is not needed when a node has no per-breakpoint style.
- Note 4 (equal widths): confirmed open; the cards are 77.8 / 76.1 / 92.4 px wide.
- Note 7 (prompt size): the prompt file is 770,436 bytes (6,838 lines), so "about 770 KB" in the read index is right. Not a problem.
