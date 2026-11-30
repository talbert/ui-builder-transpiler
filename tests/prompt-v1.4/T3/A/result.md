# T3 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 01:36 to 01:46 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, preview and commit in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload OK. Preview: "Succeeded", Collisions 0, Inserted 14, Total 14, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set `ccdea83a83bc1b10d6401665eeaad3e6` complete; 14 `sys_update_xml` rows; `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py` (9 query commands, all with `-a pdi`): 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-x3.*`: active, `read`, `ux_route`, `allow`, `admin_overrides` true; one role row `itil` (`282bf1fa...`). |
| R | PASS | See below. 10 cards = the 10 newest active incidents. Two different cards open the right detail page. |
| B | PASS | Both editor URLs open with no repair prompt. Tree page 1: Body > Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1 (no extra group node). Tree page 2: Heading 1, Stylized text 1, Heading 2, and the expected notice "Missing test values for URL parameters". Save stayed disabled; I did not press it. |
| S | not run | No natural change for this test. |
| N | not run | Testers do not impersonate (PLAN.md). The access check (answer check 9) is left to the final N step. |

## Pre-flight (answer section "Values you must check")
1. `itil` = `282bf1fac6112285017366cb5f867469`: same as in the file, no rebuild.
2. `sys_ux_page_registry` with path `uibm-x3`: 0 rows (free).
3. `sys_ux_app_config` "UIBM X3 Incidents": 0 rows (free).
4. `sn_ui_builder` version 30.1.12.
5. Heading, Stylized text, Card Base Container: all 3 found.
All reads were by `npx now-sdk query ... -a pdi`. The steps were easy to follow.

## R in detail
Test data: I made INC0010156 "UIBM X3 test card one" (state New) and INC0010157 "UIBM X3 test card two" (state In Progress) by the Table API in my tab. Two different states prove that the state comes from the clicked incident.

- `/now/uibm-x3/home`: 10 `now-card` elements. Card headings, top to bottom: INC0010157, INC0010156, INC0010154, INC0010153, INC0010152, INC0010151, INC0010150, INC0010149, INC0010148, INC0010147. A `now-sdk` read of `active=true^ORDERBYDESCsys_created_on` gives the same 10. (INC0010149, INC0010150 and INC0010151 have the same created second; the page order inside that second is a little different from the read, which is normal for a tie.) No console error.
- Click on the INC0010156 card: URL `/now/uibm-x3/detail/450f247a83bc1b10d6401665eeaad396`; page shows "INC0010156", "UIBM X3 test card one", "State: New".
- Back, click on the INC0010157 card: URL `/now/uibm-x3/detail/410f647a83bc1b10d6401665eeaad39e`; after about 10 seconds (the instance was busy with other testers; for some seconds the page showed empty fields and "State:") it showed "INC0010157", "UIBM X3 test card two", "State: In Progress".
- Direct open of `/now/uibm-x3/detail/450f247a83bc1b10d6401665eeaad396`: same correct fields. No console error.
- Data unchanged: both "UIBM X3" incidents still have `sys_mod_count` 0.

**Stylized text tag.** The answer set `tag` = `p` on both pages. At run time the `now-stylized-text` shadow root holds `<p>` (13px, weight 400, margin 13px 0). The editor shows "HTML tag: Paragraph". So the short description is now body text, smaller than the number. (In v1.3 path A did not set `tag`, and it rendered as `h1`.) Headings: card number is `now-heading` with `H3` (24px); on page 2 the number is `H1` and the state line `H3`, both 24px. Card padding (computed on `now-card`): 12px, as written.

## B details
- Page 1 URL `/now/builder/ui/edit/experience/056a82d98f2c4ddab40ae0ad07e7557c/41a9ce9e87884eb79ed1696b8c28a39f/5577e0a14f4e491b8c4c97b51e4d5670`. The first load stayed white for more than 60 seconds; after a reload of the tab it opened in about 30 seconds. Badge: 1 warning, Accessibility, "Provide a concise description to explain what will happen when the Card Base Container is interacted with." No error.
- Page 2 URL `.../ed7cbdf12636432282d6c15dd41bc19c/fb1a52999fe6447f80b384bb27fb230c`: 1 warning, Performance, "This data broker is not eligible for early evaluation ..." on Look Up Records 1. "Test values (1)" and the "Missing test values" notice (expected by the answer).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Repeater card click with `NAV_ITEM_SELECTED` and `fields.sysId` (P51, Section 7.6) | Works: two different cards open the right incident. |
| Three nodes on page 2 bound to `results[0]` of one look-up (P32 + P03) | Works: number, short description and "State: <label>" show for the right incident. |
| Card `styles` `{"default":{"padding":"12px"}}` (P08) | Works: computed padding 12px. |
| Page 1 with no active incident shows an empty page | Not tested (there are many active incidents). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | The editor check (answer check 8) lists the "Missing test values" notice but not the two warnings that always show: Accessibility on the clickable Card Base Container (page 1) and Performance "not eligible for early evaluation" for a look-up whose `encodedQuery` is a `CONCAT` with a route prop (page 2). Same as v1.3 T3-2. Either list them in the expected editor result, or (Accessibility) set an `ariaLabel` on the clickable card. | DATA-016, 14.3, P51 |
| A-2 | "Newest" by `sys_created_on` alone: three incidents share one created second, so the order inside a tie is not fixed. Same as v1.2 T3-3 and v1.3 T3-5. | P35 |

Fixed since v1.3: the read-back command now says "from any folder with now-sdk" (v1.3 T3-1), and the Stylized text has `tag` `p` (v1.3 T3-3).

## sys_ids created
| What | sys_id |
|---|---|
| retrieved set | `1b35a58ce7e46eb25cd018468650acf0` |
| local update set | `ccdea83a83bc1b10d6401665eeaad3e6` |
| the 14 rows | as in `records.json` (registry `056a82d98f2c4ddab40ae0ad07e7557c`) |
| test incidents | INC0010156 `450f247a83bc1b10d6401665eeaad396`, INC0010157 `410f647a83bc1b10d6401665eeaad39e` |

Files added: `readback/` (read-back JSON).
The session's current application and update set were not changed (the banner showed "Global" and "Default [Global]" before and after).
