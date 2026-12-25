# T6 path A (update set XML), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix. One note on B.

Tester run 2026-12-24, 23:07 to 23:27 Denver. dev435256, UI Builder 30.1.12, admin.

## Pre-flight (answer step 1)

As printed, each with `-a pdi`: path `uibm-k6` 0 rows; ACL `now.uibm-k6.*` 0 rows; app config "UIBM K6 Tabs" in Global 0 rows; `itil` = `282bf1fac6112285017366cb5f867469` (same as the file, no rebuild). The `itil` read was made once for T5/A and T6/A together.

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload in Chrome, retrieved set `db70b01bc82167da30c94470233545ab`. Preview "Succeeded in 1 Second": Inserted 14, Updated 0, Deleted 0, Collisions 0, Total 14; 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" at 23:17:06 Denver. Local set `623e30be831ddb50d6401665eeaad385`, complete: 14 `sys_update_xml` rows, log 16 rows, all Info, 0 Error. |
| Q | PASS | 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | `/now/uibm-k6/home`: tabs Overview (selected) and Details, both switched with real clicks. Overview shows "Overview text". Details shows "Active incidents: 258"; live count at 23:20:17 was 258. No console error. |
| B | PASS (note) | Home editor: first open still "Loading..." after 28 s; second open: right tree, canvas still spinning after 30 s; third open: complete within 30 s, no error. Tree: Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1; no extra group node; no repair prompt. Sub-page URL: Heading 1 and Look Up Records 1; canvas "Active incidents: 260". Save disabled, never pressed. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `now.uibm-k6.*` `27beb90fc7ed4015a6e8ec7eaf7c9c3b`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

**The note on B.** On the slow second open, `buildertoolkit/component/presets` and `controller/presets` answered HTTP 202, and the console had `TypeError: Cannot read properties of undefined (reading 'some')` from the platform file `uxf-bundle`. On the good third open neither came back. The path C page has the same content and opened first time, twice. So I put it down to the busy shared instance (about six test tabs), not to the page; the cause is not proved. A page load changes no data, so I do not count it as a hand fix.

## Load timing and the count
- Before the click: 0 `/api/now/v1/batch` calls in 11 s, and "Active incidents" not in the page. First click on Details: 1 call. Overview, then Details again: no new call. This was the first open after the commit, and it had no extra call.
- The number is `results.length` with `limit` 1000, so it stops at 1000. The answer says so. 258 is above the limit of 100 in the prompt's example.

## Hand fixes
None. The answer's `../../prompt/tools/` does not exist beside this folder; I used the real path of the same tools.

## Prompt problems found

| # | Problem | Section |
|---|---|---|
| T6-1 | Still open from v1.8 and v1.9: no step for an editor that stays on "Loading..." or keeps spinning. Add: "load it again, up to twice, before you judge". Section 14.3 names only a wrong URL as the cause. | 14.3, EXP-015! |
| T6-2 | The answer says a limit above 100 "is not tested". The T6 runs of v1.9 (237 rows) and this one (258 rows) used 1000 and gave the true number. Add this to P30 with the limit to write. | 13.2 (P30) |
| T6-3 | Still open: the true count with Aggregation Query has no full input form, so the answer cannot use it. | 13.2 (P30), 0.3 |
| T6-4 | Small: the tool path `../../prompt/tools/` fits only the generator's folder, and this answer does not say to change it (the path C answer does). | 14.3 |

Fixed since v1.9: the answer says "after a moment", no longer "about 0.25 s" (Section 0.3 still has it).

## Records left on the instance
The 14 rows, retrieved set `db70b01bc82167da30c94470233545ab`, local set `623e30be831ddb50d6401665eeaad385`. No incident made or changed. Current application and update set preference unchanged. Added here: `readback/`, `readback.sh`.
