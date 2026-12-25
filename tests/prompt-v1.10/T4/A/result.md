# T4 path A (update set XML), result

**Status: PARTIAL.** Pre-flight, I, Q, R, B pass, and the strict 4-step check of PLAN.md passes. **N fails** on the answer's own check 6, second case: text that the user typed, left and then deleted is still saved, and an incident is made from an empty field. No hand fix.

Tester run 2026-12-24, 23:07 to 23:30 Denver time. dev435256, UI Builder 30.1.12, admin, my own Chrome tab. Every now-sdk command with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Path 0, ACL 0, broker 0, app config 0, event 0 rows; `itil` `282bf1fac6112285017366cb5f867469`; 30.1.12; 3 components. |
| I | PASS | Retrieved set `e6a5a5e4481ecdd1cc8fdef060c26e24`. Preview: Inserted 16, Collisions 0, Total 16, 0 problem rows. Commit "Succeeded in 1 Second". Local set `e09dbcba831ddb50d6401665eeaad339` complete, 16 `sys_update_xml` rows, 0 Error rows in the log. |
| Q | PASS | 12 commands (12 with `-a pdi`), 0 errors, 0 warnings, 0 notes, RESULT: clean. |
| R | PASS (note) | Button opens the modal; Input 486x50, Save 486x32; Save makes the incident, closes the modal and shows "Incident INC0010838 was created." The message has no success color (below). No console error. |
| B | PASS | Opens, no repair prompt: Button 1; Modals > Custom modal 1 > Input 1 (Button 2 was below the visible part of the tree). 1 warning (not opened). Save not pressed. |
| S | not run | |
| N | **FAIL** | Strict 4 steps pass, double click passes, **deleted text fails**. Access as another user: not run (testers never impersonate). |

## Counts of incidents (`short_descriptionSTARTSWITHUIBM K4`)
There was no incident with an empty short description at any time.

| Step | Field when the modal opened | Before | After | Result |
|---|---|---|---|---|
| 1. "UIBM K4 first", Save | empty | 0 | 1 | PASS, INC0010838, number in the message |
| 2. Same page load, open, empty Save | empty | 1 | 1 | PASS, red "Enter a short description before you save." |
| 3. Type "UIBM K4 closed", X, open, empty Save | empty | 1 | 1 | PASS (done twice; the second time with the red message closed first, so the new red message proves the press) |
| Extra. Type "UIBM K4 deleted", click outside, delete the text, Save | empty | 1 | **2** | **FAIL, INC0010839 "UIBM K4 deleted"** |
| 4. Reload, open, empty Save | empty | 2 | 2 | PASS, red message |
| Extra. "UIBM K4 double A", double click on Save | empty | 2 | 3 | PASS, one incident (INC0010840) |

## Cause of the failure
Read in the browser with listeners on the Input (no Save pressed):
- Text typed, then blur: `NOW_INPUT#VALUE_SET` with the text, and the state gets it.
- Text deleted, then blur: only `NOW_INPUT#INVALID_SET` (`value` true, `fieldValue` "") and `NOW_INPUT#INPUT` (`fieldValue` ""). **No `VALUE_SET`**. The Input is `required`, so the empty value is "invalid".

So the state `shortDescription` keeps the deleted text and Save sends it. The field shows "Field is required" in red at that moment, and the incident is still made. The fault is in the **prompt**: Section 7.6, P43 and STATE-006! map only `VALUE_SET` and never name this case, and their example sets `required` true. The generated answer follows the prompt and says honestly that this case is untested. `check_page.py` does not warn. Not tried here: also map `INVALID_SET` or `INPUT` to the state (`fieldValue`).

## Other things seen
- The success message has a white box with a dark border, and a screen reader text "Alert level: ." with no level. The script sends `status: 'success'`; the Alert component on this instance accepts only `critical, high, moderate, warning, info, positive, low, ai`. The prompt's own example in Section 7.6 has `'success'`. `positive` was not tried.
- After text was typed and the modal closed with X, the next open can already show "Field is required" in red on the empty field (seen 2 times of 2 on this path, 0 of 1 on path C).
- A second empty Save shows no new message while the first red message is open (known from v1.9).
- The New incident button touches the header and the left edge (no page padding).

## Hand fixes
None.

## Records left
Retrieved set, local set, 16 rows; incidents INC0010838, INC0010839, INC0010840. `readback/` and `readback.sh` in this folder.
