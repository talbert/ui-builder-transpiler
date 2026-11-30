# T2 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S pass with no write; N not run). Left applied for T11/A.

Tester run 2026-11-29, about 19:31 to 19:37 Denver. dev435256, UI Builder 30.1.12, admin. Done exactly as `answer.md` says. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Retrieved set "UIBM V2 Counter" `5b899552eb53d316fce74ff0764c5c19`. Preview: "Preview successful", Collisions 0, Total 12. Commit: "Succeeded in 1 Second". Local set `e6ead3ea83701b10d6401665eeaad327` (complete): 12 `sys_update_xml` rows; log 14 rows, all Info (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (12 rows). |
| R | PASS | `/now/uibm-v2/home` as admin: "0", then "+" and "−" stacked. "+" twice: 2. "−" three times: -1. No console error. |
| B | PASS | Editor opens (about 40 s of "Loading..."). No repair prompt. Tree: Body > Heading 1, Button 1, Button 2. Client scripts "UIBM V2 Counter Add one" and "... Take away one" listed. |
| S | PASS (no write) | No natural change; Save stayed disabled; nothing saved. |
| N | not run | Final impersonation step of the plan. |

## Pre-flight
`itil` id as in the file; no `uibm-v2` registry row; no `UIBM V2` app config.

## The answer's untested guesses and how they came out
- `CONCAT` of an **empty** literal and the number state: the heading shows just the number (0, 2, -1). Works.
- Label U+2212 "−": shows as "−" on the button. Works.
- No lower limit: -1 shows. Works.
- `bundles` / `event_mappings` as `[]`: fine.

## Hand fixes
None.

## Prompt problems found
None.

## Records left on the instance
The 12 rows of `records.json`, retrieved set `5b899552eb53d316fce74ff0764c5c19`, local set `e6ead3ea83701b10d6401665eeaad327`. Added: `readback/`, `readback-after-T11/` (read after T11/A, see T11/A).
