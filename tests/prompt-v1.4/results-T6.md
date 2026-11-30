# Prompt v1.4 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 01:38 to 01:47 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS (note) | PASS | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text"; "Active incidents: 196" = live 196; one batch call, only after the Details click. Note: on the first open right after the commit, no data call ran and the heading had no number; a reload fixed it, and it did not come back. |
| T6/C | PASS | PASS | PASS | PASS | not run | n/a | **PASS** | Build/install clean, 16 rows, read-back clean (1 expected V02 note). Works on the first open: 196 = 196; one batch call, only after the click. Editor banner: "Different application scope. The page is in UIBM X6 Fluent." |

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "sys_id". 196 is above 10 and above the default page size (100), and it equals the live count (`/api/now/stats/incident`, `active=true`). So it is a true count up to 1000 active incidents; above 1000 it would be cut. Both answers say so and ask the user about it.

**Load only on the Details click?** Yes, on both. After a fresh load there is no `/api/now/v1/batch` call. One call (about 6.6 KB, about 170 to 190 ms) starts about 0.17 to 0.18 s after the click. A second Details click makes no new call.

**First-open note (path A).** At 01:41, about one minute after the commit, the first Details click mounted the sub-page ("Active incidents:" showed) but no batch call ran in 14 s. The v1.3 page `uibm-w6` (same sub-page JSON, checked by a diff) worked at once in the same tab. Two later loads of `uibm-x6` worked. No hand fix was made. Cause not proved; I do not call it a platform fact.

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Verdict |
|---|---|---|---|---|---|---|
| T6/A | FAIL (R): no `version` in Container `overrides.layout` | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. |
| T6/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. |

The sub-page JSON (`data` and `composition`) is the same as in v1.3. The editor URLs (with the headless-viewport suffix) and the `/api/now/v1/batch` hint are still right. Both v1.4 answers add a clear "Questions I would have asked" item about the 1000 cap.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v4-1 | Still open from v1.3 (T6v3-1): the run-time check says the number shows "after about 0.25 s". Say "wait until the number shows; if it does not show in 10 s, reload once". The path A first-open miss shows why. | 14.1 / 14.2 CHECKS_AFTER_APPLY, CMP-018 | T6/A, T6/C |
| T6v4-2 | Both answers (and both generators' notes) found a conflict: P30 marks the Aggregation Query true count as tested (UIBT-129, "Fully: yes"), but Section 0.3 lists it as still open, and the prompt prints no `inputValues` shape for it. So both used the capped `results.length` form. Give the tested input shape, or mark P30 as not ready. | 13.2 group C (P30), 0.3 | T6/A, T6/C |
| T6v4-3 | Tool, small: `verify_readback.py` reads an empty read-back file as "not JSON; skipped" and then says MISSING (V01) for the row. This happened here when the disk was full for a moment. Say "file empty or not JSON: read it again" instead of MISSING. | tools (`verify_readback.py`) | T6/A |

## New platform facts (proved here)
None new. Seen again: "Look up multiple records" with `limit` "1000" returns more than 100 rows (196); a sub-page in a Tabs slot loads only when its tab is first selected.

## Records left on the instance
T6/A: the 14 rows, retrieved set `c80c0cd7b463ed00a9ac99da2a1b9263`, local set `fe5fe0fa83bc1b10d6401665eeaad3f7`.
T6/C: app `615a83617e5dcb2c4e97e3cd330bd8a1` "UIBM X6 Fluent" (16 rows), rollback context `86fe643a83bc1b10d6401665eeaad32f`.
No incident was written. The session's current application (Global) and update set (Default [Global]) were not changed. No impersonation. My Chrome tab was closed.
