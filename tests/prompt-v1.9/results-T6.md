# Prompt v1.9 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:34 to 15:43 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on A, `--alias pdi` on C). Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text"; "Active incidents: 237" = live 237 (later 238 = 238). Sub-page data call only on the first Details click; none on a second click. First open after the commit had one extra batch call at load (not on the next load). Home editor hung once (HTTP 202, busy session); one reload opened it fine. |
| T6/C | PASS | PASS | PASS | PASS | not run (banner recorded) | n/a | **PASS** | Build and install clean, 16 rows, read-back clean (1 expected V02 note). "Active incidents: 237" = live 237; 0 batch calls at load, 1 after the first Details click, 0 on a second click. Both editor URLs open first time with "Different application scope. The page is in UIBM H6 Fluent." |

No hand fix in either run.

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" (`returnFields` `number` on A, `sys_id` on C). 237 is above 10 and above the default page size (100), and it equals the live count (`/api/now/stats/incident`, `active=true`) read at the same moment. So it is a true count up to 1000; above that it stops at 1000. Both answers say so.

**Load only on the Details click?** Yes on both paths for the sub-page's data: the Details content is not in the DOM before the click, one `/api/now/v1/batch` call follows the first click, and a second click makes no new call. Note on T6/A: on the very first load after the commit there was one batch call at 3.4 s before any click; on the next load of the same page there was none. Its body could not be read (it fired before my hook). The same one-off was noted in v1.4 and v1.5.

**Saved command files.** The answers saved none. I saved the printed read-back commands of T6/C as `T6/C/verify_commands.txt` (9 commands, all `-a pdi`). Every instance command in both answers has `-a pdi`. No placeholder alias, no invented alias.

## Compared with v1.0 to v1.8

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T6/A | FAIL (R) | PASS | PASS | PASS | PASS (note: first open no call) | PASS (note: one call before the click) | PASS | PASS | PASS | PASS (B note; first-load extra call note) | Same as v1.1 to v1.8, better than v1.0. No regression. `limit` is back to "1000" (v1.8: "10000"); fine at 237 rows. |
| T6/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS (B note) | PASS | Same as v1.1 to v1.8, better than v1.0. No regression. `returnFields` is now `sys_id` (v1.8: `number`). |

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v9-1 | Still open from v1.8: the editor check gives no step for a first open that hangs on "Loading..." or says "unknown issue" (a `buildertoolkit` call with HTTP 202 in a busy session). Add: "reload once before you judge B". | 14.3, 14.4 | T6/A |
| T6v9-2 | Still open from v1.3: "about 0.25 s" in the run-time check. Say "wait until the number shows; if not within 10 s, reload once". | 14.1 / 14.2, CMP-018 | T6/A, T6/C |
| T6v9-3 | Still open: P30 Aggregation Query true count has no printed input shape; Section 0.3 is still titled "Still open after version 1.8" in v1.9 and still lists it. | 13.2 (P30), 0.3 | T6/A, T6/C |
| T6v9-4 | Small: no rule says which `limit` to write for a count look-up (answers use 1000 or 10000). | 13.2 (P30) | T6/A, T6/C |
| T6v9-5 | Small, still open: the retrieved set's "Loaded" time is the XML time, not the upload time. | tools (`to_update_set.py`) | T6/A |
| T6v9-6 | Small: the build makes a `target/` folder; the C answer said none was made. Harmless. | 6.1, FLU-043 | T6/C |

## New platform facts
None new. Seen again:
- A sub-page in a Tabs slot loads its data only when its tab is first selected; a second select makes no new call (both paths).
- A busy shared admin session can make UI Builder hang on "Loading..." (a `buildertoolkit/macroponent` call with HTTP 202); one reload opens it normally.
- "Look up multiple records" with `limit` "1000" and `returnFields` `sys_id` returns all 237 active rows.

## Records left on the instance
T6/A: the 14 rows, retrieved set `7a8f04c36ced3b66537f8639d1233648`, local set `2faea736837c9b10d6401665eeaad38e`.
T6/C: app `a5cb75a45a3cb5777cc9e3b3784cde57` "UIBM H6 Fluent" (16 rows), rollback context `b18ee776833c9b10d6401665eeaad3c6`.
No incident was written. The session's current application (`global`) and update set preference (`0f069bb055b703102ca070799200e85d`, last changed 2026-11-29 18:00 Denver) were read before and after and did not change. No impersonation, no sign-out. "Got it" on the editor tip was not clicked.

Chrome: I opened one tab (1788569177) and closed it at the end. `node_modules` under `T6/C/project` was deleted after the run. I read the `gen-notes.md` files after all checks were done, just before writing the result files; no result was changed because of them.
