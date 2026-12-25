# T3 path A (update set XML), result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-12-24, 23:07 to 23:31 Denver time. dev435256, UI Builder 30.1.12, admin session, my own Chrome tab (closed at the end). Every now-sdk command with `-a pdi`. Commands ran from this run folder (same files as the generator's folder, checked with `diff`).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Path `uibm-k3`: 0 rows. ACL `now.uibm-k3.*`: 0. `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). `sn_ui_builder` 30.1.12. App config "UIBM K3 Incidents" in Global: 0. |
| I | PASS | Retrieved set `99ef530610b6c05ff2d2bdc1e6a0cbd8`. Preview "Succeeded in 1 Second", Inserted 17, Collisions 0, Total 17; 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `3e5db0ba831ddb50d6401665eeaad3c5` complete, 17 `sys_update_xml` rows, 0 Error rows in `sys_update_set_log`. |
| Q | PASS | `verify_readback.py`: 10 commands (10 with `-a pdi`), 0 errors, 0 warnings, 0 notes, RESULT: clean. |
| R | PASS | 10 cards = the 10 newest active incidents. Card clicks open the right incident, direct URL works, refresh on return works. No console error. |
| B | PASS (note) | Both editor URLs open, no repair prompt, right trees. Save not pressed. |
| S | not run | |
| N | PASS | Refresh on return, two states, direct URL (below). Access as another user: not run (testers never impersonate). |

## R and N details
- Home: `<h1>` "Newest active incidents" (1393x54), then 10 `now-card` (1393x128 each) with number `<h2>` and short description `<p>`. The space between cards is 8 px, so the `margin-bottom` guess of the answer works.
- First load: INC0010222, 0221, 0220, 0218, 0219, 0216, 0217, 0215 and so on = the Table API order `active=true^ORDERBYDESCsys_created_on` (0218 and 0219, and 0216 and 0217, have the same second).
- Real clicks: INC0010220 -> "Incident INC0010220", "Short description: (the text of an older test incident)", "State: New". INC0010833 -> "UIBM K3 test two", "State: In Progress". INC0010837 and INC0010842 also right. The sys_id is in the URL each time.
- Refresh: I made two incidents (INC0010832 New, INC0010833 In Progress) while the detail page was open. The Home icon then showed both with no reload. I changed the short description of INC0010833; the card and the detail page showed the new text.
- Direct URL `/now/uibm-k3/incident/994e34be831ddb50d6401665eeaad3f5`: INC0010832, right values.
- While the look-up runs, the detail page shows "Incident", "Short description:", "State:" with no values: 0.4 s to 7.7 s (several testers worked at the same time). There is no loading sign.
- The heading, the cards and the detail texts start directly at the side bar (x = 48, no page padding). Looks tight, not wrong.
- **No visible tab.** The answer says "A new tab opens inside the experience". The content changes and the URL is right, but the tab strip (`sn-canvas-tabs`) is 0 px high, also after 2 incidents were opened in one page load. The user goes back with the Home icon.

## B details
- Home: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; Look Up Records 1; client script "... Refresh on return". Live cards. 1 warning: Accessibility on Card Base Container 1 (the answer names it as normal).
- Incident: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" (the answer names it as normal).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Kind |
|---|---|---|
| A-1 | The answer promises a new tab inside the experience and asks the tester to look for it. No tab strip shows (height 0) in this shell. The prompt (Section 3 "Tabs of a workspace shell", EXP-043) says the strip cannot be hidden. | wrong text, small |
| A-2 | No loading sign on a page that waits for a look-up; labels without values can stand for seconds. | cosmetic |
| A-3 | No page padding: content touches the side bar. | cosmetic |

## Records left
Retrieved set, local set and the 17 rows of `records.json`; incidents INC0010832 `994e34be831ddb50d6401665eeaad3f5` and INC0010833 `e94e74be831ddb50d6401665eeaad345` (short descriptions "UIBM K3 test one" and "UIBM K3 test two changed again"; also used for T3/C). They were made with `now-sdk exec`, so there are 3 script execution history rows and rollback contexts. Read-back files in `readback/`.
