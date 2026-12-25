# T2 path A (update set XML), result

Tester run 2026-12-24, 23:08 to 23:29 Denver. dev435256, UI Builder 30.1.12, admin. Global `now-sdk` 4.14.2, every command with `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | The six reads of step 1: path `uibm-k2`: no row; ACL `now.uibm-k2.*`: no row; app config "UIBM K2 Counter" in Global: no row; `itil` = `282bf1fac6112285017366cb5f867469` (no rebuild); components Heading and Button: 2 rows; `sn_ui_builder` 30.1.12. |
| I | PASS | Retrieved set `a26f4a4ef9f925b87097526385f46cfc`. Preview "Succeeded", Inserted 12, Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" at 23:23. Local set `ebaff07a835ddb50d6401665eeaad3ba` complete: 12 `sys_update_xml` rows; 14 log rows, all Info, no Error. |
| Q | PASS | 0 errors, 0 warnings, 0 notes, RESULT clean. The saved `readback_commands.sh` writes into the generator's folder, so I made new commands with the line that the answer gives for moved files (`--global --alias pdi`; 10 queries). |
| R | PASS | `/now/uibm-k2/home`, real clicks: starts at "0"; "+" once: "1"; "+" three times: "3"; "−" four times: "-1"; reload: "0". No console error. "−" (U+2212) shows right. |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, Button 1, Button 2, no group node; client scripts listed; Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's final step. Read as admin: ACL active, `read`, allow, `admin_overrides` true. |

## Sizes and placement
Heading at the left edge, no padding; each button is about 43 x 32 px; the two buttons stand one above the other and touch (no gap). The answer says that it stacks them and why (the request names no layout).

## Shape checks
Heading `level` "1"; buttons hold only `label`; page `bundles` `[]`; screen `event_mappings` `[]`.

## The answer's untested guesses
"This exact page has not run on an instance": it works. The number can go below 0: true.

## Hand fixes
None.

## Prompt problems found
- Cosmetic: with no layout in the request, the page has no padding and the buttons touch. I found no rule in the prompt for a default page padding or a gap between controls (text search for "padding" only).
- Small: `readback_commands.sh` holds the generator's absolute folder. The answer says so and gives the command for a moved folder, so it did not block.

## Records on the instance
The 12 rows of `records.json`, the retrieved set and the local set named above, left as committed for T11. Files added here: `readback/`, `readback_commands_here.sh`.
