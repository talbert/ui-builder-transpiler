# T5 path A result (UIBM Q5 Responsive, update set XML, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note on the editor URL), S not run, N not asked for T5.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:10 Denver. Tester for T5 (A and C).

## Pre-flight (read-only, by `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_user_role` `name=itil` | one row, `282bf1fac6112285017366cb5f867469` = the id in the file. No rebuild needed. |
| 2 | `sys_ux_page_registry` `path=uibm-q5^ORpathSTARTSWITHuibm-q5/` | 0 rows (before both installs). |
| 3 | `sys_security_acl` `now.uibm-q5.*` | 0 rows. |
| 4 | `sys_scope` `scope=sn_ui_builder`, field `version` | **30.1.12**. This query works through the Table API (v1.0 used `sys_store_app`, which gave 403; v1.1 fixed this, T-4). |

## I
- First upload try: `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do` (the URL in my tester brief, **without** `sysparm_target=sys_remote_update_set`). The page went back to the Retrieved Update Sets list with the message "File uibm_q5_responsive.xml uploaded, use uibm_q5_responsive.xml to access it", **but no retrieved set was made** (0 rows by name and by sys_id; also 0 `sys_attachment` rows with that file name). So the upload form needs `sysparm_target=sys_remote_update_set` (the form that the menu "Import Update Set from XML" opens). This is a tester-brief detail, not a fault of the answer: the answer says "Retrieved Update Sets > Import Update Set from XML", which opens the right form.
- Second try with `&sysparm_target=sys_remote_update_set`: retrieved set "UIBM Q5 Responsive" `cd9dfd51e6378a9e363a27d217784812` (the sys_id written in the file), state loaded.
- Preview: "Succeeded in 1 Second", Collisions 0, Total 10, 0 `sys_update_preview_problem` rows.
- Commit: "Update set committed - Succeeded in 1 Second" (about 15:07 Denver).
- Local update set `d74ed6ea8338d710d6401665eeaad354`, state complete. `sys_update_set_log`: 12 rows, all Info, 0 Error. `sys_update_xml`: 10 rows. As the answer said (10 + start and end).

## Q
- ACL `c2d93d265c36408c8ca55a22e7078c0f`: `now.uibm-q5.*`, active true, admin_overrides true, decision_type allow, operation read. Role row `4ac1a592a1c44fc3869e70bb3dcccb16` -> `itil`.
- `verify_readback.py` on the read-back (`readback/`, 10 JSON files): **0 errors, 0 warnings, 0 notes, RESULT clean.**
- Deviation: the answer's check 3 gives the `--urls` form (open JSONv2 URLs in the browser, save each file). I used the same tool with `--alias pdi` (now-sdk queries from the T5/C project folder), which gives the same files with less work. Same result expected.

## R (the open issue R2)
How: my own tab, `/now/uibm-q5/home`, tab 1512 px wide; then iframes 1200 px and 375 px wide inside that tab (the Chrome window was not resized). Each card measured with `getBoundingClientRect` over the shadow DOM (cards found by computed padding 16px + border 1px + radius 8px; titles = `now-heading`).

| Width | Card | x | y | width | height | Title (`now-heading`) box |
|---|---|---|---|---|---|---|
| 1512 (page) | One | 0 | 52 | 77.8 | 88 | 43.8 x 54 at x 17, y 69 |
| 1512 | Two | 94 | 52 | 76.1 | 88 | 42.1 x 54 |
| 1512 | Three | 186 | 52 | 92.4 | 88 | 58.4 x 54 |
| 1200 (iframe) | One / Two / Three | 0 / 94 / 186 | 52 | 77.8 / 76.1 / 92.4 | 88 each | same as 1512 |
| 375 (iframe) | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

- Wide: three cards in one row (same y), gap 16 px (77.8 + 16 = 94). Computed `padding` 16px on each. Titles "One", "Two", "Three" visible (screenshot). `flex` on each card: `0 1 auto`.
- 375 px: one card per row, each full width (375), gap 16 px (52 + 88 + 16 = 156). Titles visible. **Each card keeps the same height as on wide (88 px = 54 heading + 2 x 16 padding + 2 x 1 border).** The title box sits fully inside the card. The v1.0 fault (cards 34 px high, text overflowing) is gone.
- **Equal width: no.** In the row each card is as wide as its title (77.8 / 76.1 / 92.4 px). The request did not ask for equal widths; the answer said so before the test (LAY-016 `[PARTLY_TESTED]`) and asked it as an open question. So R passes as asked. R2 is settled for this form: sensible height on the phone **yes**, equal widths in the row **no**.
- Small look note: the cards start at x = 0 (no outer page margin), so on a phone the card border touches the screen edge. Not asked for; not a fault.
- No console error on the page.
- **R = PASS.**

## B
- The answer's editor URL `/now/builder/ui/edit/experience/230e62252f5846689f89490a6cf58bd0/home/90862b07b1224e068ae77e7d852f7671` (route **name** `home` in the middle) did **not** open the page editor: after about 20 s it went to the experience page `/now/builder/ui/experience/230e6225...` (that page itself was right: Global, Workspace App Shell, Roles `itil`, one page "UIBM Q5 Responsive Home(1)", URL `/home/`, type Landing).
- With the route **sys_id** in the middle (`.../230e62252f5846689f89490a6cf58bd0/007d28f477f846238b94b3e1b4a49874/90862b07b1224e068ae77e7d852f7671`) the editor opened: no repair prompt; tree Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3, **no extra group node** (the v1.0 symptom is gone); canvas shows the three cards in a row with the titles; Save disabled. I did not press Save. (A "Did you know? You can tailor for different form factors" tip shows; I did not close it, to leave user preferences as they were.)
- **B = PASS**, with a prompt note: the editor URL needs the `sys_ux_app_route` sys_id, not the route name.

## S
Not run. With no change, Save stays disabled; no natural change for this page.

## N
Not asked for T5. Access checks as a user with only `itil` or only `canvas_user` (answer check 8) were not run: impersonation is not allowed in this test round.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Container `overrides.layout` with `"version": "3.1.0"` (LAY-003!) | Worked: titles show, no extra group node in the editor. |
| Page `layout.default.styles` row + gap 16px; `custom_ff_1` query (max-width 640, `macroponent`) with `flex-direction: column`, `gap`, `height: auto`, `min-width: null` (LAY-016) | Worked: row on 1200/1512, stacked at 375. |
| No `flex: 1 1 0px` on the cards | Worked: cards keep their height in the column (88 px). |
| Card width in the row = content width (stated as a limit) | Confirmed: 77.8 / 76.1 / 92.4 px. Not equal. |
| Card look (1px border #c9cbcd, radius 8px, white) in node `styles.default` | Worked. |
| "Each card as high as its heading plus padding" on the phone | Confirmed (54 + 32 + 2 = 88). |
| Read-back expectation: 10 `sys_update_xml` rows, log 2 more | Confirmed (10 and 12). |
| Editor URL with route name `home` | Did not work; needs the route sys_id (see B). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| P-1 | The editor URL in CHECKS_AFTER_APPLY uses the route name (`home`). On 30.1.12 this sends you to the experience page. Use the `sys_ux_app_route` sys_id: `/now/builder/ui/edit/experience/<registry sys_id>/<app_route sys_id>/<screen sys_id>`. | CHECKS_AFTER_APPLY template (14.4), the editor check of 13.x / Appendix A check list |
| P-2 | No tested form for equal-width cards that also stack well. The answer handled it honestly (stated the limit, asked the question). Still open in the prompt (LAY-016 `[PARTLY_TESTED]`, G26). | LAY-016, P06/P07 |
| P-3 | (tester brief, not the prompt) `upload.do` needs `&sysparm_target=sys_remote_update_set`; without it the file is "uploaded" with a success message but no retrieved set is made. | tests PLAN / tester brief |

## sys_ids created
The 10 rows of the plan table in `answer.md` (sys_ids as written), plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `cd9dfd51e6378a9e363a27d217784812` |
| `sys_update_set` (local, complete) | `d74ed6ea8338d710d6401665eeaad354` |

No incident was read or changed. The session's current application and update set were not changed by me (the import and commit do not change them). Added in this folder: `readback/`, `result.md`.
