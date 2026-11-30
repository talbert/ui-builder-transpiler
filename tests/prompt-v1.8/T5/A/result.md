# T5 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). Tester run 2026-11-30, about 14:21 to 14:28 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 0, global `now-sdk -a pdi`, from a folder with no project)
| Read | Result |
|---|---|
| 1. `itil` role | `282bf1fac6112285017366cb5f867469` (as the file has it; no rebuild) |
| 2. path `uibm-j5` and child paths | empty: free |
| 3. route ACL name `now.uibm-j5.*` | empty: free |
| 4. app config "UIBM J5 Responsive" in Global | empty: free |
| 5. `sn_ui_builder` version | 30.1.12 |

## Letters
| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`; retrieved set `dd363651761b4fa59ef1731dfb45b3b7` (its sys_id and dates come from the XML). Preview "Succeeded", Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `a50e13f683789b10d6401665eeaad3c2` complete; `sys_update_xml` 10 rows; `sys_update_set_log` 12 rows, all Info. |
| Q | PASS | Ran the 9 commands of `readback_global.txt` (all have `-a pdi`), then `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `52a2464dad68444eaf3e1564d929b29d`: active, read, type ux_route, decision_type allow; one `sys_security_acl_role` row, role `itil`. |
| R | PASS | `/now/uibm-j5/home`: three bordered cards "One", "Two", "Three" in one row at 1512 px; in a 375 px iframe of the page inside my own tab they stack, one per row. Padding 16px, gap 16px, titles visible. No console error (after a reload with console tracking on). Sizes below. |
| B | PASS | Editor URL of the answer (registry / route sys_id / screen) opens: no repair prompt; tree Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node; Save disabled (no change). A "Did you know? You can tailor for different form factors" popover showed; I did not click it. Not pressed Save. |
| S | not run | No natural change; the answer marks it optional. |
| N | not asked | Access by impersonation is for the final N step (shared session). |

## Card sizes (getBoundingClientRect through shadow DOM; the card is `now-uxf-page-simple-container`)
| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (one row, y 52; x 0 / 93.8 / 185.9) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Computed: padding 16px, `flex: 0 1 auto` on each card, parent `flex-direction` row (wide) / column (375 px), gap 16px. Headings (H2) 30 px high, 17 px in from the card edge (inside border + padding): 43.8 / 42.1 / 58.4 px wide at 1512 px, 341 px wide at 375 px. **Equal widths in the wide row: no** (each card is as wide as its title). LAY-016 stays open. The answer said this before the test.

## The answer's untested guesses and how they came out
- "Each card is as wide as its title, so the widths are not equal": true.
- Card Base Container not used; the tested Container card: works.
- Breakpoint `custom_ff_1` `max-width` 640, `reference` `macroponent`: stacks at 375 px.
- Node `styles` with `default` only (no `queries`): works at run time and in the editor.

## User steps
All steps were easy and clear. I used the global `now-sdk` form (the answer gives it next to the list URLs). The answer gives list URLs first because A9 had no answer; v1.8 says a global `now-sdk` comes first when A9 is yes.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | A8 (alias) answered but A9 (global `now-sdk`) not: the prompt does not say whether a given alias means A9 = yes. The answer gave both forms, URLs first. Works, but the order is a guess. | 15.1.1 (A8, A9), 14.1 |
| A-2 | No pattern row for a static card (Container with padding and border); Container id has many names. Still open since v1.3. | 2.4, 13.2 (P05, P71), H.3 |
| A-3 | Node `styles` on a responsive page: mode table says `{"default", "queries"}`, the tested card has `default` only. Still open. | 2.4, LAY-001!, LAY-004! |
| A-4 | Whether the query must repeat `gap` (default styles) or only changed ones is not said. Note only. | 2.4, LAY-016, A.1 |
| A-5 | Section 0.3 line 296 still says "Still open after version 1.6" (text only; was T5-6 in v1.7). | 0.3 |

## Records left on the instance
10 rows of `records.json` (ids as written), retrieved set `dd363651761b4fa59ef1731dfb45b3b7`, local set `a50e13f683789b10d6401665eeaad3c2`. No incident read or changed. Current application and update set not changed (Global / Default [Global] in the page header before and after). Added `readback/` in this folder.
