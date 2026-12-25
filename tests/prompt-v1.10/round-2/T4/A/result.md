# T4 path A (update set XML), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B, N pass; S not run). All 8 steps of the strict check pass. The fault of round 1 (deleted text was still saved) is gone. No hand fix.

Tester run 2026-12-25, 00:56 to 01:20 Denver time. dev435256, UI Builder 30.1.12, admin, my own Chrome tabs. Every now-sdk command with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Path 0, ACL 0, app config 0, broker 0, event 0 rows; `itil` `282bf1fac6112285017366cb5f867469`; 30.1.12. |
| I | PASS | Retrieved set `fe7487508853e8796078a33073189fb9`. Preview "Succeeded in 5 Seconds": Inserted 16, Updated 0, Deleted 0, Collisions 0, Total 16; 0 problem rows. Commit "Succeeded in 1 Second". Local set `9b77dd7a83911f50d6401665eeaad332` complete, 16 `sys_update_xml` rows, 0 Error rows in the log. |
| Q | PASS | 12 commands (12 with `-a pdi`), 0 errors, 0 warnings, 0 notes, RESULT: clean. |
| R | PASS | Button opens the window; Save makes the incident, closes the window and shows the green "Incident INC0010853 was created." No console error. |
| B | PASS | Opens, no repair prompt: Heading 1, Button 1; Modals > Custom modal 1 > Input 1, Button 2; Create Incident 1; 2 client scripts. 1 warning (not opened, and the answer does not name it). Save not pressed. |
| S | not run | |
| N | PASS | Strict check, 8 steps. Access as another user: not run (testers never impersonate). |

## Strict check: incidents with `short_descriptionSTARTSWITHUIBM L4` (3 are from path C)
Steps 1 to 7 on one page load (a mark on the window object stayed the same). Real clicks and keys. Red and green messages were dismissed before steps 3, 4, 5 and 7, so a new red message proves the press.

| Step | Field when the window opened | Before | After | Result |
|---|---|---|---|---|
| 1. "UIBM L4 A one", Save | empty | 3 | 4 | PASS, INC0010853 |
| 2. Open, empty Save | empty | 4 | 4 | PASS, red "Type a short description, then press Save." |
| 3. "UIBM L4 A closed", X, open, empty Save | empty | 4 | 4 | PASS, red message |
| 4. "UIBM L4 A deleted", Tab, back in the field, Cmd+A and Backspace, Save | empty (after typing, only the typed text was there) | 4 | 4 | PASS, red message |
| 5. "UIBM L4 A at once", 17 x Backspace, Save at once | empty (after typing, only the typed text was there) | 4 | 4 | PASS, red message |
| 6. "UIBM L4 A old text", Tab, delete, "UIBM L4 A new text", Save (window still open from step 5) | - | 4 | 5 | PASS, INC0010854 with the new text |
| 7. "UIBM L4 A double", double click on Save | empty (after typing, only the typed text was there) | 5 | 6 | PASS, one incident, INC0010855 |
| 8. Reload, open, empty Save | empty | 6 | 6 | PASS, red message |

Incidents with an empty short description in the last 90 minutes: 0. "Field is required" never showed.

## Other things seen
- Sizes at 1070x798: window 600 px wide, Input 486x50, Save 65x32, button "New incident" 126x32 at x 16. Page padding 16 px.
- The success message is green now, with an icon (Alert level "positive"). Round 1 had no color.
- A red message from an earlier empty Save stays on the page beside the green one after a good Save (step 6). The user has to close it.
- Between preview and commit the form showed only Update and Delete, no Commit button, while other testers previewed and committed. After a reload of the form the button was there. The answer does not name this.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Kind |
|---|---|---|
| A-1 | The old red message is not removed after a good Save. | cosmetic |
| A-2 | The commit button can be missing right after the preview; a reload of the form brings it back. Not in the answer. | wording, small (platform) |

## Records left
Retrieved set, local set, 16 rows; incidents INC0010853 `cf29d9b683d11f50d6401665eeaad3d9`, INC0010854 `54c995fa83d11f50d6401665eeaad338`, INC0010855 `eec959fa83d11f50d6401665eeaad39d`, and INC0010856 `1f2a997e83d11f50d6401665eeaad38c` (made after the check, for T3/A). `readback/` and `readback.sh` in this folder.
