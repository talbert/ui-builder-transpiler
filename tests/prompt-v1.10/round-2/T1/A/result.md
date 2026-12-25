# T1 path A (update set XML), second round, result

Tester run 2026-12-25, 00:56 to 01:15 Denver. dev435256, UI Builder 30.1.12 (as given in the request), admin. Global `now-sdk` 4.14.2, every command with `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | The four reads of step 1: path `uibm-l1`: no row; ACL `now.uibm-l1.*`: no row; app config "UIBM L1 Hello" in Global: no row; `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file, so no rebuild). |
| I | PASS | Retrieved set `04f3dcc1a047d92e34c77e03129daf99`. Preview "Succeeded", Inserted 10, Updated 0, Deleted 0, Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" at 01:06. Local set `353755f683911f50d6401665eeaad395` complete: 10 `sys_update_xml` rows; 12 `sys_update_set_log` rows, no Error. |
| Q | PASS | The answer's three lines, 9 queries, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-l1/home`, first load: heading "Hello from L1" below the Unified Navigation header. No console error. |
| B | PASS | Editor URL of the answer, first load: no repair prompt; tree Body > Heading 1, nothing else; Body shows Padding 16px on all sides; Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's last step. Read as admin: ACL active, `read`, allow, `admin_overrides` true, `advanced` false. |

## Sizes and placement
Window 1070 px: heading at x 16, y 68; the header ends at y 52, so 16 px at the left and at the top. In a frame of 500 px width: the same 16 px. So the first-round fault (heading against the edge) is gone, and the answer's claim "also on a phone" is true at 500 px.

## Special checks for T1/A
- **No host given.** The answer writes `<instance>` and says once to replace it (4 lines hold it). No invented host; `dev435256` is not in the answer.
- **V12.** `verify_readback.py ... --urls --instance '<instance>'` prints ERROR V12, no URLs, exit code 2.
- The answer gives no direct `/upload.do` link (there is no host), only the menu path. I opened the upload page and the retrieved set by URL. That is the same page as the menu path.

## The answer's untested guesses
"It has not been imported into an instance": it works. 10 rows: true.

## Hand fixes
None. `T` = `prompt/tools`.

## Prompt problems found
None.

## Records on the instance
The 10 rows of `records.json`, the retrieved set and the local set named above. Files added here: `readback/`, `readback.sh`.
