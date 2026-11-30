# T3 path A (update set XML), result

**Status: PASS.** I, Q, R, B pass. S and N not run. No hand fix.

Tester run 2026-11-30, about 14:21 to 14:29 Denver time. dev435256, UI Builder 30.1.12, admin, in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 14. Commit "Succeeded in 1 Second". Local set "UIBM J3 Incidents" `19ed1bb683789b10d6401665eeaad3c1` complete; `sys_update_xml` 14 rows; `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi` after running `readback_global.sh`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-j3.*` (`9cd2db88194d44a08796ad181c0abe28`): active, read, `ux_route`, admin_overrides true, decision_type allow; one role row (`itil` `282bf1fac6112285017366cb5f867469`). |
| R | PASS | `/now/uibm-j3/home`: 10 cards = the 10 newest active incidents (same set as a Table API read `active=true^ORDERBYDESCsys_created_on`, limit 10; only rows created in the same second can swap order). Click on INC0010192 card: URL `/now/uibm-j3/detail/644e5ff683789b10d6401665eeaad39a`, page shows "INC0010192", "UIBM J3 test card two", "State: In Progress". Click on INC0010191 card: `/detail/c84e5ff683789b10d6401665eeaad33e`, shows "INC0010191", "UIBM J3 test card one", "State: New". No console error. |
| B | PASS (note) | Home editor URL (route sys_id form): the **first** open showed the banner "Can't edit. There is an unknown issue.", no experience name in the header and "No URL and/or Screen" on the stage, but the content tree was right. A known-good page (v1.7 N3 home) opened fine in the same tab right after; the **second** open of the J3 home was normal: header "UIBM J3 Incidents", stage with the cards, tree Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1, no extra group node, no repair prompt, 1 warning (Accessibility on Card Base Container 1). Detail editor: tree Heading 1, Stylized text 1, Heading 2; "Missing test values for URL parameters" (as the answer says); 1 warning. No Save pressed. I take the first-open banner as a load race (other testers opened many editors at the same time), not a fault of the records. |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate (check 8 of the answer is for the final N step). |

## Stylized text tag
The answer set `tag` = `p` on the card short description and on the detail short description. At run time both are a `<p>` inside `NOW-STYLIZED-TEXT`, 13px. Card number: `<h2>` 24px (Heading level 2). Detail: number `<h1>` 24px, "State: ..." `<h3>` 24px (Heading level 3 with `CONCAT`).

## Pre-flight
All five reads were made with `now-sdk query ... -a pdi` (the same queries as the answer's list URLs; the answer allows a now-sdk form). Version 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild); no registry with path `uibm-j3` or `uibm-j3/...`; no ACL `now.uibm-j3.*`; no app config "UIBM J3 Incidents". Easy, the instructions were enough.

## User steps
All easy. The read-back: I used the answer's own alternative (`readback_global.sh`, a global now-sdk 4.14.2 exists on this Mac; every line has `-a pdi`). The URL default form was not tried.

## Test data
INC0010191 "UIBM J3 test card one" (state New) and INC0010192 "UIBM J3 test card two" (state In Progress), made by me through the Table API. No other incident was changed.

## The answer's untested guesses and how they came out
- "Newest" = `sys_created_on desc`: matches the list read.
- Stylized text `text` bound by `DATA_OUTPUT_BINDING` on the detail page (no repeater): works, shows the short description.
- Heading `CONCAT` "State: " + state display value: works ("State: In Progress", "State: New").
- Editor notice "Missing test values for URL parameters": seen as said.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | The editor check names only "Missing test values"; the Accessibility warning on a clickable Card Base Container always comes. Still open. | 14.3 |
| A-2 | No note that the first editor open after an import can show "Can't edit. There is an unknown issue." for a short time, and that a reload is the first step before calling it a fault. Small (seen once). | 14.3, EDT rules |
| A-3 | "Newest" has no tie rule (rows created in the same second); and no default rule in the prompt for created vs updated (generator note 4). | P35 |

## Session state
Current application (Global) and update set (Default [Global]) were not changed.

## sys_ids created
The 14 rows of `records.json` as written; retrieved set `90df969fe875e7cf71a4f9194a37ebfc`; local set `19ed1bb683789b10d6401665eeaad3c1`. Added in this folder: `readback/`.
