# T3 path A (update set XML), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-12-25, 00:56 to 01:20 Denver time. dev435256, UI Builder 30.1.12, admin session, my own Chrome tabs (closed at the end). Every now-sdk command with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Path `uibm-l3`: 0 rows. ACL `now.uibm-l3.*`: 0. `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). `sn_ui_builder` 30.1.12. App config: 0. |
| I | PASS | Retrieved set `264608cf9d5e178bdf7319c5f9ead74a`. Preview "Succeeded in 5 Seconds": Inserted 15, Updated 0, Deleted 0, Collisions 0, Total 15; 0 problem rows. Commit "Succeeded in 4 Seconds". Local set `36d6157683911f50d6401665eeaad39e` complete, 15 `sys_update_xml` rows, 0 Error rows in the log. |
| Q | PASS | `verify_readback.py`: 9 commands (9 with `-a pdi`), 0 errors, 0 warnings, 0 notes, RESULT: clean. |
| R | PASS (note) | 10 cards, clicks open the right incident, direct URL works. One console exception on the very first load, not seen again (below). |
| B | PASS | Both editor URLs open, no repair prompt, right trees. Save not pressed. |
| S | not run | |
| N | PASS | Direct URL, two states, wrong id, list after a return. Access as another user: not run (testers never impersonate). |

## R and N details
- Home at 1070 px: heading `<h1>` at x 64, y 68 (side bar 48 + padding 16); 10 `now-card` of 975x128. Space at the edges 16 px, heading to first card 16 px, **card to card 8 px** (138, 274, 411 and so on). The page padding that was missing in round 1 is there.
- Order: INC0010849 to INC0010840 on the first load, INC0010852 to INC0010843 on a later one. That is newest first; the numbers follow on. The order of the Table API was read before those incidents existed, so it was not compared line by line for this path.
- Real clicks: card 3 -> "Incident INC0010847", "UIBM L8 test C", New. Card 10 (after scrolling) -> INC0010840, "UIBM K4 double A", New. Card 2 -> INC0010854, "UIBM L4 A new text", New. The sys_id was in the URL (read for the first two).
- Direct URL `/now/uibm-l3/detail/e94e74be831ddb50d6401665eeaad345`: INC0010833, "UIBM K3 test two changed again", "In Progress". Right.
- Wrong id (32 zeros): "Incident", "Short description", "State" with no values, as the answer says. The page does not say that nothing was found.
- **List after a return:** I opened Home, made INC0010856, opened a card and went back with the Home icon. INC0010856 was not in the list. The answer says this ("The list is read when the page loads. Reload the page"). In round 1 the answer had a script that read the list again on the return; this answer has none. The request does not ask for it.
- No visible tab strip (`sn-canvas-tabs` 0 px high). This answer does not promise one.

## Console
- First load of Home (01:09:31): one "Uncaught" exception from `ui-core-bundle`, with no text. The page worked. After I cleared the list, the detail page and Home loaded with no error, so the cause is not known and I could not repeat it.
- 01:19: two "Error saving toolbar buttons to storage: QuotaExceededError". The browser storage for this host was full. Platform code, not the page; likely from the many test pages in one browser.

## B details
- Home: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; Look Up Records 1. Live cards, 1 warning (not opened; the answer names an accessibility warning as normal).
- Detail: Heading 1, Label value 1, Label value 2; Look Up Records 1; 1 warning. The notice "Missing test values for URL parameters" shows; this answer does not say that it is normal.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Kind |
|---|---|---|
| A-1 | The list is old after a return from the detail page. The prompt has the pattern (P99) but the answer did not use it, only said so. | behavior, disclosed |
| A-2 | Space between cards is 8 px, the rest of the page has 16 px. | cosmetic |
| A-3 | The answer does not name the editor notice "Missing test values for URL parameters" (EXP-029 calls it harmless). | wording, small |

## Records left
Retrieved set, local set, 15 rows of `records.json`. Incident INC0010856 (`1f2a997e83d11f50d6401665eeaad38c`, "UIBM L4 A for list check"), made on the T4/A page for the check of the list. `readback/` and `readback.sh` in this folder.
