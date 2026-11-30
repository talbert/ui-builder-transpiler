# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 13:16 to 13:24 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome (own tab, closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`: retrieved set `fffb9d737f8e5b40aef8bd877836e585` "UIBM N5 Responsive", state loaded. Preview "Succeeded in 1 Second", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 10. Commit: state committed (13:17:33). Local set `42de8b7e83749b10d6401665eeaad39e` complete. `sys_update_set_log`: 12 rows, all Info (check 1). `sys_update_xml`: 10 rows (check 2, as the answer says). |
| Q | PASS | The 9 commands of `readback_global_pdi.txt` (global `now-sdk` 4.14.2, all with `-a pdi`), then `verify_readback.py records.json readback`: 0 errors, 0 warnings, 0 notes, RESULT clean. Check 4: ACL `now.uibm-n5.*` `bea1b15e3dfa486cb796739e0f9c34e5`: Global, active true, admin_overrides true, read, allow, type ux_route; role row with `itil` `282bf1fac6112285017366cb5f867469` (in the clean read-back). |
| R | PASS | `/now/uibm-n5/home` at 1512 px: three cards "One", "Two", "Three" in one row (all y 52), 16 px gap, computed padding 16px, border 1px solid rgb(201, 203, 205). 375 px iframe of the same page in my own tab: one card per row (y 52 / 156 / 260), each 375 px wide, titles visible inside the border. No console error. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen). The first open hung on "Loading..." for more than 3 minutes (other testers opened editors at the same time); a reload opened it in about 10 s. No repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Only the normal "Did you know? You can tailor for different form factors" tip. Save was not pressed. |
| S | not run | No natural change for this page. |
| N | not asked | Check 8 (impersonation) is not done by testers in this rerun (PLAN: no impersonation in the shared session). |

## Pre-flight (step 0)
I used the answer's `now-sdk` form (global `now-sdk`, `-a pdi`) instead of the browser URLs; both are in the answer.
- 0.1 `sn_ui_builder` version 30.1.12.
- 0.2 `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file; no rebuild needed).
- 0.3 no `sys_ux_page_registry` row with path `uibm-n5`.
- 0.4 no Global app config "UIBM N5 Responsive".
The steps were clear and easy to follow.

## Card sizes (getBoundingClientRect through shadow DOM; card = `now-uxf-page-simple-container` with padding 16px)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52) | 77.8 x 88 (x 0) | 76.1 x 88 (x 93.8) | 92.4 x 88 (x 185.9) |
| 375 px iframe (stacked) | 375 x 88 (y 52) | 375 x 88 (y 156) | 375 x 88 (y 260) |

Headings (`now-heading`): 43.8 / 42.1 / 58.4 x 54 at wide, 341 x 54 at 375 px, each 17 px in from the card edge (1 px border + 16 px padding). Each card has computed `flex: 0 1 auto`.
**Equal width in the wide row: no.** Each card is as wide as its title (LAY-016 stays open). The answer said this before the test.

## The answer's untested guesses and how they came out
- "Each card in the row is as wide as its content, not equal width": true (77.8 / 76.1 / 92.4 px).
- "Phone: each card the full width and keeps its height": true (375 x 88, same height as wide).
- "The breakpoint measures the page element, 640 px or less": at 375 px the cards stack; a width between 640 px and the window was not tried.
- Border, radius and background keys added by the model: they show; no harm.

## Hand fixes
None.

## Command files and alias
`readback_global_pdi.txt` has `-a pdi` on all 9 `now-sdk` lines. `readback_urls.txt` uses `<instance>` for the host name; that is the instance name, not an alias, and the request did not give it, so it is fine. No alias placeholder and no invented alias anywhere in the answer.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | Check 6 says "switch to a phone size in the developer tools"; a 375 px iframe in the tester's own tab does the same without changing the shared window. Note only (same as v1.4 to v1.6). | 14.3 |
| A-2 | Check 8 asks for impersonation, which a shared admin session cannot do. Note only; the PLAN moves it to the final N step. | 14.3 |
| A-3 | Check 7 (editor) gives no hint what to do when the editor stays on "Loading..." for minutes. A reload helped here. A one-line hint ("if it loads for more than 2 minutes, reload once") would help. Note only. | 14.3, EXP-015! |

## Records left on the instance
The 10 rows of `records.json` (ids as written). Retrieved set `fffb9d737f8e5b40aef8bd877836e585`, local set `42de8b7e83749b10d6401665eeaad39e`. No incident was read or changed. The session's current application (Global) and update set (Default [Global] `0f069bb055b703102ca070799200e85d`) were the same before and after. Added: `readback/`.

## After reading gen-notes.md (read after the results above were written)
- Notes 1 and 2 (what a "card" is; the Container id has many names): the Container card with border works again. A pattern row "a static card = Container with padding and border (Section 2.4)" and one line in H.0/H.3 would still help (same as v1.6 T5-4).
- Note 3 (node `styles` with `default` only on a responsive page): works at run time and in the editor again. So `queries` is needed only when a node has a per-breakpoint style (same as v1.6 T5-5).
- Note 4 (equal widths): confirmed open; 77.8 / 76.1 / 92.4 px.
- Note 5 (`<instance>` host placeholder in the URLs, while an alias placeholder is refused): true; the request gave no host name. The tester used the `now-sdk -a pdi` form, so it did not matter here. The prompt could ask for the instance host name on path A when A9 is "no".
- Note 9 (Section 0.3 says "Still open after version 1.6" in the v1.7 prompt): true, line 294 of `prompt/ui_builder_prompt_v1.7.md`. Text note only.
