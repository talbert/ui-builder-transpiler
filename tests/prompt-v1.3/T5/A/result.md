# T5 path A result (UIBM W5 Responsive, update set XML, prompt v1.3)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N not asked for T5 (the access check needs impersonation, which is kept for the final step).
dev435256, UI Builder 30.1.12, admin, 2026-11-30 about 00:30 to 00:36 Denver. Tester for T5 (A and C). No hand fix.

## Pre-flight (read-only, `now-sdk query -a pdi`, 00:30)
| # | Check | Result |
|---|---|---|
| 1 | `sys_user_role` `name=itil` | one row, `282bf1fac6112285017366cb5f867469` = the id in the file. No rebuild needed. |
| 2 | `sys_ux_page_registry` `path=uibm-w5^ORpathSTARTSWITHuibm-w5/` | 0 rows (before both runs). |
| 3 | `sys_ux_app_config` `name=UIBM W5 Responsive` | 0 rows. |
| 4 | `sys_scope` `scope=sn_ui_builder`, field `version` | 30.1.12 |
| extra | `sys_security_acl` name starts with `now.uibm-w5` | 0 rows |

## I
- Upload by `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set` in my own tab. Retrieved set "UIBM W5 Responsive" `0055d97bd782d91d7353c4fa6a335bbf` (the sys_id written in the file), state Loaded.
- Preview: "Succeeded in 1 Second", Collisions 0, Total 10. `sys_update_preview_problem` for this set: 0 rows.
- Commit: "Update set committed - Succeeded in 0 Seconds" (about 00:31 Denver). The form showed the Commit button only after a reload of the form (the same as earlier rounds).
- Local update set `b88f587e83b81b10d6401665eeaad331`, state complete. `sys_update_set_log`: 12 rows, all Info, 0 Error. `sys_update_xml`: 10 rows. Exactly as the answer said.
- **I = PASS.**

## Q
- ACL `36d3b53e1616428292ff0fef0f869e24`: `now.uibm-w5.*`, active true, admin_overrides true, advanced false, decision_type allow, operation read. One role row `44c16d2b00b044debe0cd152bb87e7e8`, `sys_user_role` = `282bf1fac6112285017366cb5f867469` (itil).
- `verify_readback.py ... --alias pdi`: the tool printed 9 query commands; I ran them and ran the tool again: **0 errors, 0 warnings, 0 notes, RESULT clean.** (Read-back files in `readback/`.)
- **Q = PASS.**

## R
How: my own tab, `/now/uibm-w5/home`, tab 1512 px wide. Then an iframe 375 px wide (700 px high) of the same page inside my tab (the Chrome window was not resized). Each card measured with `getBoundingClientRect` over the shadow DOM. A card = the `NOW-UXF-PAGE-SIMPLE-CONTAINER` above each `now-heading` with computed padding 16px and border 1px.

| Width | Card | x | y | width | height | Title (`now-heading`) box |
|---|---|---|---|---|---|---|
| 1512 | One | 0 | 52 | 77.8 | 88 | 43.8 x 54 at x 17, y 69 |
| 1512 | Two | 93.8 | 52 | 76.1 | 88 | 42.1 x 54 at x 110.8 |
| 1512 | Three | 185.9 | 52 | 92.4 | 88 | 58.4 x 54 at x 202.9 |
| 375 (iframe) | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

- Wide: three cards in one row (same y), gap 16 px. Computed `padding` 16px on each; `flex` `0 1 auto`. Titles "One", "Two", "Three" visible (screenshot).
- 375 px: one card per row, each the full width (375), gap 16 px, each 88 px high (54 heading + 2 x 16 padding + 2 x 1 border). Titles visible (screenshot).
- **Equal widths in the wide row (LAY-016): no.** 77.8 / 76.1 / 92.4 px: each card is as wide as its title. The answer said this before the test (notes and check 5) and asked it as an open question. The request did not ask for equal widths, so R passes. LAY-016 stays open.
- No console error.
- **R = PASS.**

## B
- Editor URL from the answer: `/now/builder/ui/edit/experience/bcba7b22222a4183ad59198628657a14/31bc47d8b6e247e798e3d5f5559429c1/328b5281d16848c899fab19aa2d528d5`. Opened in about 20 s, no repair prompt. Tree: Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; **no** extra group node. Canvas shows the three cards in a row (first screenshot was empty while the canvas painted; the canvas iframe had the three headings at that time). Save disabled. Scope picker: Global. The "Did you know? You can tailor for different form factors" tip shows; I did not close it.
- I opened the Settings view (page variant "UIBM W5 Responsive Home default", Global, Active, order 0). I did not check the experience "Roles" field in the editor; the ACL role row was checked by query (Q).
- I did not press Save. **B = PASS.**

## S
Not run. No natural change for this page.

## N
Not asked for T5. The answer's check 8 (users with only `itil` / only `canvas_user`) needs impersonation; testers do not impersonate in this round.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Card widths are content width, not equal (LAY-016) | Right: 77.8 / 76.1 / 92.4 px. |
| `bundles` and screen `event_mappings` as `[]` (not `""`) import clean | Right: import clean, read-back clean, editor opens. |
| Heading level 2 inside a Container | Works: heading box 54 px high, same as the level used in v1.2. |
| No `flex` on the cards keeps their height in the column | Right: 88 px high at 375 px. |

## Hand fixes
None.

## Prompt problems found
None new. Small notes:
- CHECKS_AFTER_APPLY 7 says "The experience shows Roles: itil" but does not say where in UI Builder; I checked the ACL by query instead. (Section 14.3.)
- CHECKS_AFTER_APPLY 3 says "about one minute after the commit"; the ACL fields were already right at once. Note only.

## Session state
The session's current application (Global) and update set (Default [Global]) were the same before and after; nothing I did changed them.

## sys_ids created
All 10 rows of `records.json` (ids as written), plus retrieved set `0055d97bd782d91d7353c4fa6a335bbf` and local set `b88f587e83b81b10d6401665eeaad331`. No incident read or changed.
