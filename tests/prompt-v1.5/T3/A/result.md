# T3 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 10:03 to 10:11 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM Y3 Incidents" `645c4464b8bd4b8eab47fae82002b13f`. Preview "Succeeded", Inserted 14, Collisions 0, Total 14; `sys_update_preview_problem` 0 rows. Commit "Succeeded in 1 Second". Local set `bfc2a6f6837c5b10d6401665eeaad349`, state complete. |
| Q | PASS | `sys_update_xml` in the local set: 14 rows. `sys_update_set_log`: 16 rows, all status Info. ACL `now.uibm-y3.*` `6b0eb843bbaf4a0383787cddea4c412f`: active, read, `admin_overrides` true, `decision_type` allow; role row `7c1df3c617a64d8aa9cfe488dbdf7297` -> `itil` `282bf1fa...`. `verify_readback.py` (the 9 saved commands, alias `pdi`): 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | 10 cards = the 10 newest active incidents; clicks on two different cards open the right detail page (see below). No console error. |
| B | PASS | Both editor URLs (route sys_id form) open with no repair prompt; trees as the answer says. |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate (PLAN.md). Access is left to the final N step. |

## Pre-flight (answer "Values you must check")
All read with `now-sdk query -a pdi`, read-only:
1. `sn_ui_builder` version 30.1.12.
2. `sys_ux_page_registry` `path=uibm-y3` or starts with `uibm-y3`: 0 rows. Free.
3. `itil` = `282bf1fac6112285017366cb5f867469` (global): same as the file. No rebuild.
4. `sys_ux_app_config` name "UIBM Y3 Incidents": 0 rows.
5. Heading, Stylized text, Card Base Container: 3 rows; Look up multiple records `b997a840...`: 1 row.
The steps were clear and easy to follow.

## R in detail
Test data (check 5): INC0010165 "UIBM Y3 test card one" (state New, `dd136a3a837c5b10d6401665eeaad37d`) and INC0010166 "UIBM Y3 test card two" (state In Progress, `ed136a3a837c5b10d6401665eeaad3ec`), made by the Table API in my tab. Different states, so the detail page proves it shows the state of the clicked incident. Both are used by T3/C too.

- `/now/uibm-y3/home`: heading "Newest active incidents" (`H1`), then 10 `now-card`: INC0010166, 0165, 0164, 0162, 0163, 0160, 0161, 0159, 0158, 0157. A `now-sdk` read of `active=true^ORDERBYDESCsys_created_on` gives the same 10. (0162/0163 and 0159/0160/0161 share one created second, so their order inside a tie is not fixed.)
- Click on INC0010165: URL `/now/uibm-y3/detail/dd136a3a837c5b10d6401665eeaad37d`; shows "INC0010165" (`H1`), "Short description: UIBM Y3 test card one", "State: New".
- Back, click on INC0010166: URL `/now/uibm-y3/detail/ed136a3a837c5b10d6401665eeaad3ec`; shows "INC0010166", "Short description: UIBM Y3 test card two", "State: In Progress".
- Check 8, the same detail URL opened directly: shows INC0010166 the same way. No console error.
- Data unchanged: both incidents `sys_mod_count` 0.

**Stylized text tag.** The answer sets `tag` = `p` (JSON_LITERAL) on every Stylized text. At run time it is a `<p>` inside the `now-stylized-text` shadow root, font size 13px, on the cards and on both detail lines. The editor shows "HTML tag: Paragraph". Card number: `now-heading` `H3` 24px (`level` "3"). Page title and detail number: `H1` 24px. The page title and the detail lines start at the left edge of the page (no page padding); the card text is inside the card padding.

## B details
- Home `/now/builder/ui/edit/experience/accc3b9536f940c6b89e32dc908a2305/17e0167902b745f987dc33ea62a93552/4d55c03b5217427ba47965891db97c22`: no repair prompt. Tree: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1. No extra group node. Data resource Look Up Records 1. 1 warning: Accessibility, Card Base Container 1 ("Provide a concise description ..."). Save stayed disabled.
- Detail `.../908bbe641f5e4ed5a62136105c9379c7/01107084450946b281ff9740bb25872c`: no repair prompt. Tree: Heading 1, Stylized text 1, Stylized text 2. "Test values (1)" and the "Missing test values for URL parameters" notice, as the answer said. 1 warning: Performance, Look Up Records 1 ("not eligible for early evaluation"). Not listed in the answer.
- I opened a component label popup by mistake and pressed Cancel. Nothing was saved.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| `encodedQuery` = `CONCAT("sys_id=", props sysId)` | Works: the right record loads, by click and by direct URL. Gives the Performance warning in the editor. |
| Card click on a repeater (P51 repeater form, Section 7.6 node) | Works on two different cards. |
| Gap between cards with `overrides.layout` null | Cards sit one under the other with a thin border and no gap. Readable. |
| Heading `level` "3" in the card | Renders `H3` (24px, same size as `H1` in this theme). |
| "Newest" = `sys_created_on desc` | Works; ties in one second have no fixed order. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | The editor check lists "Missing test values" but not the two warnings that always come: Accessibility on a clickable Card Base Container, Performance "not eligible for early evaluation" on the `CONCAT` look-up. Still open from v1.3 and v1.4. | DATA-016, 14.3, P51 |
| A-2 | "Newest" ties in `sys_created_on` (several incidents in one second). Still open. | P35 |
| A-3 | The answer still marks the repeater form of P51 as "still untested" although this is the fifth round it works. | 13.2 F (P51), 0.3, 7.6 |
| A-4 | Check 7 expects "State: New (or the state it has)"; it does not ask for two incidents in different states, which is the only way to prove the detail page reads the clicked incident. Small. | 15.4 checks |

## Alias in saved files
`verify_commands.txt` holds the real alias `pdi`. No literal `<alias>`.

## sys_ids created
The 14 rows of `records.json` (ids as written), retrieved set `645c4464b8bd4b8eab47fae82002b13f`, local set `bfc2a6f6837c5b10d6401665eeaad349`, incidents INC0010165 and INC0010166.
Files added: `readback/`, `result.md`. The session's current application (Global) and update set (Default [Global]) were not changed.
