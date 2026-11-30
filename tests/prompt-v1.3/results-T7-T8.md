# Prompt v1.3 full rerun: results of T7 and T8 (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 00:32 to 00:52 Denver. Order: T7/C and T8/C first (install), then T7/A and T8/A. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Path A: upload, Preview, Commit. Q by `prompt/tools/verify_readback.py`. Details in `T7/A`, `T7/C`, `T8/A`, `T8/C` `result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows; "UIBM W7 Incidents" > "UIBM W7 Active incidents"; a row opens the record page. |
| T8/C | PASS | PASS | PASS | PASS (note) | not run | PASS | **PASS** | 36 rows; "UIBM W8 Ping" only on "UIBM W8" incidents and only in this workspace; click shows "Ping". First editor open hung over 150 s; a reload opened it in 40 s. |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Record page spliced from the T7/C page; 30 rows; list and row click work; no "+" button (empty `newTabMenu`). |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Record page spliced from the T8/C page; 32 rows; button, condition and restriction work; side navigation Home only. |

No hand fix in any run. S was not run (no natural change; path C answers say skip). Access by impersonation is left to the final N step (PLAN.md).

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Change |
|---|---|---|---|---|---|
| T7/A | FAIL (I: export could not be spliced) | PASS | PASS | PASS | same as v1.1 and v1.2; better than v1.0 |
| T7/C | PASS | not rerun | PASS | PASS | same |
| T8/A | FAIL (I: R21) | PASS | PASS | PASS | same as v1.1 and v1.2; better than v1.0 |
| T8/C | FAIL (I: `client_action: ''`, literal values) | PASS | PASS | PASS | same as v1.1 and v1.2; better than v1.0 |

**No regression.** The new A.2 template and `to_fluent.py` of v1.3 built and installed clean on both path C runs.

## Choices I made
- Source record page for path A: T7/A used the T7/C page `aa3fa2828dcd4d6b984d22a26baa6737` (the answer allows "a workspace that you built yourself with `Workspace()`" in place of its throw-away install). T8/A used the T8/C page `257eb8fa68454e4ca407d104946c596e` (the answer allows "the record page of an earlier workspace of yours"). Both are customer-owned `Workspace()` pages with no client scripts. Neither throw-away "Source WS" app was installed.
- Export > XML: the browser tool cannot save a 70 KB download. I rebuilt each export file from the `now-sdk` read-back plus the short lines of the browser export, and checked it: the SHA-256 of the file equals the SHA-256 of the browser Export > XML text (71,381 characters each). So the files are the real export, byte for byte. Helpers in `T7/A/tester/` and `T8/A/tester/`.
- Test incidents (none existed; made through the Table API): INC0010148 "UIBM W7 test 1", INC0010149 "UIBM W7 test A", INC0010150 "UIBM W8 test C", INC0010151 "UIBM W8 test A", INC0010152 "Other W8 test".
- T8/A Q: I ran `verify_readback.py` with `--alias pdi`, not `--urls` as the answer says. Same tool and same data.

## T8 button checks (both paths)
| Where | "UIBM W8" incident | "Other W8 test" |
|---|---|---|
| T8/C workspace `/x/906694/uibm-w8` | one Ping (the C one); click shows "Ping" | none, Save is there |
| T8/A workspace `/now/uibm-w8` | one Ping (the A one); click shows "Ping" | none, Save is there |
| T7/C workspace `/x/906694/uibm-w7` | none | - |
| v1.2 T7 workspace `/now/uibm-v7` | none | - |
| Service Operations Workspace | none; Save, Create incident task, Assign to me, Resolve are there | - |

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| T7A-1 (minor) | The T7/A answer splices into `records.json` in place. A second run of the splice (for example after the `itil` `sed` fix) stops: "needs exactly one stand-in row". The prompt could ask for `-o records.spliced.json` always (as T8/A did). | 4.5, tools | T7/A |

No other prompt problem. The session's application (Global) and update set (Default [Global]) were not changed by these runs.

## Platform facts seen (not new)
- Two experience-restricted declarative actions with the **same `action_name`** (`uibm_w8_ping`), one in Global and one in `x_906694_uibm_w8`, each in its own action config, do not clash: each workspace shows exactly one button. (v1.2 saw the same with V8.)
- A Workspace `chrome_tab` page property with `newTabMenu: []` shows no "+" button in the tab bar.
- The first UI Builder open of a workspace record page can hang over 150 s while other testers use the editor; a reload fixed it.

## Records left on the instance
T7/C: app `6b9256b46f1e829bc5457da5fc321b9b` (32 rows). T8/C: app `f00db2dee135ef5deb5d95e637d01518` (36 rows). T7/A: 30 rows, retrieved set `aa033cea22a603a5139082a1f68b7b2c`, local set `2f526476833c1b10d6401665eeaad3da`. T8/A: 32 rows, retrieved set `8100115da65c78682af20223688e6db2`, local set `7e82e4f6833c1b10d6401665eeaad3a6`. The 5 incidents above. No record without the "UIBM" or "Other W8" prefix was changed.
