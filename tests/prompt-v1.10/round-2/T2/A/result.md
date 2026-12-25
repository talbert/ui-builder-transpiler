# T2 path A (update set XML), second round, result

Tester run 2026-12-25, 00:56 to 01:15 Denver. dev435256, UI Builder 30.1.12 (as given in the request), admin. Global `now-sdk` 4.14.2, every command with `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | The five reads of step 1: path `uibm-l2`: no row; ACL `now.uibm-l2.*`: no row; app config "UIBM L2 Counter" in Global: no row; `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild); components Heading and Button: 2 rows. Path read again after the T2/C install, before this commit: one row in scope `x_906694_uibm_l2`. The answer says that this is no clash, and it is true: both pages work. |
| I | PASS | Retrieved set `1b97bcfa6e5c2fe4439dec559f0c1dcc`. Preview "Succeeded", Inserted 12, Updated 0, Deleted 0, Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" at 01:09. Local set `4a08597e83911f50d6401665eeaad3a8` complete: 12 `sys_update_xml` rows; 14 log rows, no Error. |
| Q | PASS | The answer's three lines, 10 queries, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-l2/home`, first load, real clicks: starts at "0"; "+" three times: "3"; "−" four times: "-1". Keys: Enter and Space on "−", then Shift+Tab and Enter on "+": "-2" (right). Reload: "0". No console error. "−" (U+2212) shows right. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1, Button 1, Button 2, nothing else; client scripts listed; Padding 16px; Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow; one role row with `itil`. |

## Sizes and placement
Window 1070 px: number at x 16, y 68 (header ends at y 52); "+" at x 16, y 138; "−" at x 16, y 186; each button 43 x 32 px. So 16 px at the edges and 16 px between the buttons. The same in a frame of 500 px. The first-round fault (no padding, buttons touch) is gone.
Between the number and "+" the eye sees 40 px: the 16 px gap and 24 px that the Heading component adds below its text.

## Shape checks
Heading `level` "1"; buttons hold only `label`; page `bundles` `[]`; screen `event_mappings` `[]`.

## The answer's untested guesses
- "This exact file was not tested": it works. The number can go below 0: true.
- "I cannot say how wide the two buttons will draw": 43 px each, not stretched.

## Hand fixes
None. `T` = `prompt/tools`.

## Prompt problems found
None that blocks. Small: the answer says that it does not know the width of a button in a column. The value is above, if the prompt wants it.

## Records on the instance
The 12 rows of `records.json`, the retrieved set and the local set named above, left as committed for another test. Files added here: `readback/`, `readback.sh`.
