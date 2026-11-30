# T3 path A (update set XML), result: PASS

Tester run 2026-11-29, about 19:18 to 19:28 Denver time. dev435256, UI Builder 30.1.12, admin session in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload made retrieved set "UIBM V3 Incidents" `38be05e95d611e037378a7c4493d895f` (state loaded). Preview: state previewed, 0 rows in `sys_update_preview_problem`, 14 `sys_update_xml` rows. Commit: state committed; local set `c5e8536e83301b10d6401665eeaad3a3` (Global, complete); 14 `sys_update_xml` rows; `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback/`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `d33d09232738477e9d2d30717e6177fd`: `now.uibm-v3.*`, active true, admin_overrides true, allow; one `sys_security_acl_role` row, role `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-v3/home` shows 10 cards (each 1497x169), each with number and short description. They are the 10 newest active incidents by `sys_created_on` (checked against a `now-sdk query`; inside groups with the same created second the order differs, see prompt problem 2). Click on card 1 (INC0010132) opened `/now/uibm-v3/detail/43499bee83301b10d6401665eeaad3cc` with "INC0010132", "UIBM V3 test card two", "State: New". Click on card 2 (INC0010131) opened `/now/uibm-v3/detail/66495bee83301b10d6401665eeaad330` with "INC0010131", "UIBM V3 test card one", "State: New". No console error. |
| B | PASS | Both editor URLs from the answer (registry / route sys_id / screen) open the page directly, no repair prompt, Save stays disabled. Home tree: Body > Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1; no extra group node; Data resource Look Up Records 1. One warning (Accessibility): "Provide a concise description to explain what will happen when the Card Base Container is interacted with". Detail tree: Heading 1, Stylized text 1, Stylized text 2; canvas shows "Missing test values for URL parameters" as the answer said (EXP-029). |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate; the final step (T10/T12) runs alone. |

## Pre-flight (answer's list, all read-only)
1. Path free: no `sys_ux_page_registry` row with `path=uibm-v3` or starting `uibm-v3/`. OK.
2. `itil` sys_id = `282bf1fac6112285017366cb5f867469`, same as the file. No rebuild needed.
3. `sn_ui_builder` version 30.1.12. OK.
4. The three components (Card Base Container, Heading, Stylized text) exist. OK.
I ran the checks with `now-sdk query -a pdi` instead of the list URLs; same tables and filters.

## Test data
To have known cards at the top, I made two incidents (the answer's C twin suggests this; the request allows "UIBM V" data): INC0010131 "UIBM V3 test card one" (`66495bee83301b10d6401665eeaad330`) and INC0010132 "UIBM V3 test card two" (`43499bee83301b10d6401665eeaad3cc`), both state New. Both runs used them. Nothing else was changed.

## The answer's untested guesses, and how they came out
- Heading `level` "3" inside the card: renders. Note: the number (heading) shows smaller than the short description (Stylized text). It reads fine, but the request did not say which is bigger.
- State line as `CONCAT` of the literal "State: " and a data binding in a Stylized text: works ("State: New").
- P51 repeater click form (Card Base Container `NOW_CARD#CLICKED` to `NAV_ITEM_SELECTED` with `REPEATER_ITEM_BINDING ["sys_id","value"]`): works; each card opens its own incident.
- `orderBy` `sys_created_on` desc: works.
- `bundles` and screen `event_mappings` as `[]`: the editor opens with Save disabled (no change seen at open).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The editor gives one Accessibility warning on every Card Base Container with a click: no description of the click. The prompt could set the card's accessibility label (or say the warning is expected). | Appendix H (Card Base Container), P51, 14.3 Editor row |
| 2 | "Newest" by `sys_created_on` alone is not a stable order: several incidents here share the same created second, and the cards inside such a group come in a different order than a `now-sdk query` gives. The 10th card can change between loads when a tie crosses position 10. Add a second sort key (for example `number` desc) or say so in the checks. | P35, 7.1, 14.3 Run time row |
| 3 | The read-back step has two working folders: `verify_readback.py` reads `readback/` next to `records.json`, but `now-sdk query` must run in a Fluent project folder. On path A there is no project folder; I ran the printed commands from the T3/C project and wrote to the A `readback/` by an absolute path. Same as v1.1 T3-3. | 14.3 Rows as written, 14.4 |

## sys_ids created
The 14 rows of `records.json` (ids as written), plus retrieved set `38be05e95d611e037378a7c4493d895f` and local set `c5e8536e83301b10d6401665eeaad3a3`. Incidents INC0010131 and INC0010132 (above).

## Session state
I did not change the current application or update set (header showed "Application scope: Global", "Update set: Default [Global]" the whole time). Added `readback/` in this folder.
