# T5 path A result (UIBM V5 Responsive, update set XML, prompt v1.2)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N not asked for T5 (access checks need impersonation, which is kept for the final step).
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 19:18 to 19:27 Denver. Tester for T5 (A and C). No hand fix.

## Pre-flight (read-only, `now-sdk query -a pdi`, 19:18)
| # | Check | Result |
|---|---|---|
| 1 | `sys_user_role` `name=itil` | one row, `282bf1fac6112285017366cb5f867469` = the id in the file. No rebuild needed. |
| 2 | `sys_ux_page_registry` `path=uibm-v5^ORpathSTARTSWITHuibm-v5/` | 0 rows (before both runs). |
| 3 | `sys_scope` `scope=sn_ui_builder`, field `version` | 30.1.12 |
| extra | `sys_security_acl` name starts with `now.uibm-v5` | 0 rows |

## I
- Upload by `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set` (the answer's step 2, with `sysparm_target`). Retrieved set "UIBM V5 Responsive" `c8dba2a99ccd40dccf901d2b6c713d20` (the sys_id written in the file), state Loaded.
- Preview: "Succeeded in 1 Second", Collisions 0, Total 10. `sys_update_preview_problem` for this set: 0 rows.
- Commit: "Update set committed - Succeeded in 1 Second" (about 19:21 Denver).
- Local update set `ff885faa83301b10d6401665eeaad36d`, state complete. `sys_update_set_log`: 12 rows, all Info, 0 Error. `sys_update_xml`: 10 rows. Exactly as the answer said.
- **I = PASS.**

## Q
- ACL `56cb6bc4a2514f94a889164cb9a17072`: `now.uibm-v5.*`, active true, admin_overrides true, decision_type allow. One role row, `sys_user_role` = `282bf1fac6112285017366cb5f867469` (itil).
- `verify_readback.py` on `readback/` (10 JSON files): **0 errors, 0 warnings, 0 notes, RESULT clean.**
- Small deviation: the answer's check gives the `--urls` form (save JSONv2 files from the browser). I used the same tool with `--alias pdi` (now-sdk queries). Same tool, same compare.
- **Q = PASS.**

## R
How: my own tab, `/now/uibm-v5/home`, tab 1512 px wide. Then an iframe 375 px wide (700 px high) of the same page inside my tab (the Chrome window was not resized). Each card measured with `getBoundingClientRect` over the shadow DOM. A card = the `NOW-UXF-PAGE-SIMPLE-CONTAINER` above each `now-heading` with computed padding 16px and border 1px.

| Width | Card | x | y | width | height | Title (`now-heading`) box |
|---|---|---|---|---|---|---|
| 1512 | One | 0 | 52 | 77.8 | 88 | 43.8 x 54 at x 17, y 69 |
| 1512 | Two | 93.8 | 52 | 76.1 | 88 | 42.1 x 54 at x 110.8 |
| 1512 | Three | 185.9 | 52 | 92.4 | 88 | 58.4 x 54 at x 202.9 |
| 375 (iframe) | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

- Wide: three cards in one row (same y), gap 16 px (77.8 + 16 = 93.8). Computed `padding` 16px on each; `flex` `0 1 auto`. Titles "One", "Two", "Three" visible (screenshot).
- 375 px: one card per row, each the full width (375), gap 16 px, each 88 px high (54 heading + 2 x 16 padding + 2 x 1 border). Titles visible.
- **Equal widths in the wide row (LAY-016): no.** Widths 77.8 / 76.1 / 92.4 px: each card is as wide as its title. The cards do not fill the row. The answer said this before the test and asked it as an open question. The request did not ask for equal widths, so R passes as asked. LAY-016 stays open.
- No console error.
- Look note (not asked): the cards start at x = 0 (no outer page margin).
- **R = PASS.**

## B
- Editor URL from the answer (registry / route sys_id / screen): `/now/builder/ui/edit/experience/9edad221da64459b9b6b25b01ade1671/7cc1e9b37d5049eaa2a7942cf21afa9f/4172e45dc58e47b4a83527527143014d`. Opened in about 20 s, no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; **no** extra group node. Canvas shows the three cards in a row. Save is disabled. Scope picker shows Global. A "Did you know? You can tailor for different form factors" tip shows; I did not close it (user preference).
- The v1.1 problem (route name in the URL) is fixed: the v1.2 answer puts the route sys_id in the middle part, and it works.
- I did not press Save. **B = PASS.**

## S
Not run. No natural change for this page; Save stays disabled with no change.

## N
Not asked for T5. The answer's access check (users with only `itil` / only `canvas_user`) needs impersonation; testers do not impersonate in this round.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Card widths are content width, not equal (LAY-016 `[PARTLY_TESTED]`) | Right: 77.8 / 76.1 / 92.4 px. |
| Phone: each card full width, as high as title plus padding | Right: 375 x 88 each. |
| Breakpoint = page element width 640 px or below | At 375 px it stacks; at 1512 px it is a row. The exact 640 px edge was not tested. |
| Container `overrides.layout` with `"version": "3.1.0"` (LAY-003!) | Works: titles show, no extra group node. |
| Card look (border, 8 px radius, white) | Shows as written (1 px border measured). |
| Log has 12 rows (10 + start and end) | Right. |

## Hand fixes
None.

## Prompt problems found
None that change a letter. Note only: the answer's "Rows as written" step gives only the `--urls` form; the `--alias` form also works and needs no browser (Section 14.3). Equal widths (LAY-016) remain an open item, not a fault.

## Session state
The session's current application (Global) and update set (Default [Global]) were not changed. My own tab was closed at the end.

## Records left on the instance
The 10 rows of `records.json` (ids as written), retrieved set `c8dba2a99ccd40dccf901d2b6c713d20`, local set `ff885faa83301b10d6401665eeaad36d`. No incident read or changed. Added `readback/` in this folder.
