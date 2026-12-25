# T1 path A (update set XML), result

Tester run 2026-12-24, 23:08 to 23:24 Denver. dev435256, UI Builder 30.1.12, admin. Global `now-sdk` 4.14.2, every command with `-a pdi`.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | The five reads of step 1: `sn_ui_builder` 30.1.12; path `uibm-k1`: no row; ACL `now.uibm-k1.*`: no row; app config "UIBM K1 Hello" in Global: no row; `itil` = `282bf1fac6112285017366cb5f867469` (the id in the file, so no rebuild). |
| I | PASS | Upload by the `/upload.do` link of the answer: retrieved set `63364046a1339a04c1bfcc6822f5d102`. Preview "Succeeded", Inserted 10, Collisions 0, Total 10, 0 rows in `sys_update_preview_problem`. Commit "Succeeded" at 23:16. Local set `a10e307e831ddb50d6401665eeaad3ed` complete: 10 `sys_update_xml` rows; 12 `sys_update_set_log` rows, all Info, no Error. |
| Q | PASS | The answer's three lines (`verify_readback.py ... --global --alias pdi --commands-only > readback.sh`, run it, tool again): 9 queries, all with `-a pdi`; 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k1/home`: heading "Hello from K1" below the Unified Navigation header (screenshot). No console error. The heading stands against the left edge and directly below the header (no padding). |
| B | PASS | Editor URL of the answer: no repair prompt; tree Body > Heading 1, no group node; canvas shows "Hello from K1"; Save disabled. Not saved. |
| S | not run | |
| N | not run | The impersonation checks are the plan's final step. Read as admin: ACL active, `read`, `decision_type` allow, `admin_overrides` true, `advanced` false. |

## Special checks for T1/A
- **No host given.** The answer writes `<instance>` and says once, at the top of APPLY_STEPS, to replace it (4 lines of `answer.md` hold it). No invented host.
- **V12.** `verify_readback.py ... --urls --instance '<instance>'` and the same with no `--instance`: both print ERROR V12, no URLs, exit code 2.

## The answer's untested guesses
It claims none. True: 10 rows; `itil` has the base-system id; 0 preview problems.

## Hand fixes
None. The commands name the generator's folder (`.../v110/gen/T1/A`). I ran them in this run folder, with `TOOLS` = `prompt/tools` (a `diff` showed the same files). The answer allows this for the read-back.

## Prompt problems found
Cosmetic only: no default page padding (see T2/A).

## Records on the instance
The 10 rows of `records.json`, the retrieved set and the local set named above. Files added here: `readback/`, `readback.sh`.
