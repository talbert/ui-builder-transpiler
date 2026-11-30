# Prompt v1.8 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:23 to 14:31 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on A, `--alias pdi` on C). Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text"; "Active incidents: 229" = live 229; 0 data calls before the Details click, 1 after, 0 on a second click. Both editor URLs open, no repair prompt. |
| T6/C | PASS | PASS | PASS | PASS (note) | not run (banner recorded) | n/a | **PASS** | Build and install clean, 16 rows, read-back clean (1 expected V02 note). "Active incidents: 229" = live 229; 0 calls before the click, 1 after, 0 on a second click. First editor open said "Can't edit. There is an unknown issue." (busy session, status 202); one reload gave "Different application scope. The page is in UIBM J6 Fluent." and the right tree. |

No hand fix in either run.

**True count?** Both pages show `results.length` of "Look up multiple records" (`limit` "10000" with `returnFields` `sys_id` on A; `limit` "1000" with `returnFields` `number` on C). 229 is above 10 and above the default page size (100), and it equals the live count (`/api/now/stats/incident`, `active=true`) read at the same moment. So it is a true count up to the limit (10000 on A, 1000 on C); above that it stops at the limit. Both answers say so.

**Load only on the Details click?** Yes, on both paths: no `/api/now/v1/batch` call at page load (network tool on before the load), one call after the first Details click, no new call on a second Details click.

**Saved command files.** T6/C `verify_commands.txt`: 9 commands, all `-a pdi`. T6/A saved none. Every instance command in both answers has `-a pdi`. No placeholder alias, no invented alias.

## Compared with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| T6/A | FAIL (R) | PASS | PASS | PASS | PASS (note: first open no call) | PASS (note: one call before the click) | PASS | PASS | PASS | Same as v1.1 to v1.7, better than v1.0. No regression. |
| T6/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS (B note) | Same as v1.1 to v1.7, better than v1.0. No regression. The B note is a busy shared session, not the output: the same rows opened fine after one reload. |

Changes in the answers since v1.7: path A `limit` is now "10000" (v1.7: "1000"), so the A count is true up to 10000. Both answers now put the given host `dev435256.service-now.com` in every URL (fixes T6v7-4 / T6v7-C3). Path C now uses absolute tool paths. Both work.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v8-1 | Small, new: the A answer says `verify_readback.py --global --alias pdi` "saves each read-back file itself". It only prints the `now-sdk query` commands; you run them and then run the tool again. Say that in the prompt (as for `--urls`). | 14.1, tools (`verify_readback.py`) | T6/A |
| T6v8-2 | Small, new: the editor check gives no step for "Can't edit. There is an unknown issue." with an empty header. Add: "reload once before you judge B". | 14.3, 14.4 | T6/C |
| T6v8-3 | Still open from v1.3: "about 0.25 s" in the run-time check. Say "wait until the number shows; if not within 10 s, reload once". | 14.1 / 14.2, CMP-018 | T6/A, T6/C |
| T6v8-4 | Still open: P30 Aggregation Query true count has no printed input shape (0.3 lists it as open), so both answers use the capped `results.length` form. | 13.2 (P30), 0.3 | T6/A, T6/C |
| T6v8-5 | Small, still open: the retrieved set's "Loaded" time is the XML time, not the upload time. | tools (`to_update_set.py`) | T6/A |

## New platform facts (proved here)
- "Look up multiple records" with `limit` "10000" and `returnFields` `sys_id` works and returns all 229 active rows (earlier tests used 1000 at most).
- When the shared admin session is busy, UI Builder can open a page with an empty header and "Can't edit. There is an unknown issue." because its `buildertoolkit/experience` call came back with HTTP 202; a reload then opens it normally. (Seen once; not tried to repeat.)
Seen again: a sub-page in a Tabs slot loads its data only when its tab is first selected; a second select makes no new call.

## Records left on the instance
T6/A: the 14 rows, retrieved set `dcc54559991b381b5a3f400588e79e6f`, local set `a57edf3a83789b10d6401665eeaad377`.
T6/C: app `f3fb166171626f79dffc08d1983db3e3` "UIBM J6 Fluent" (16 rows), rollback context `9b1e97f683789b10d6401665eeaad334`.
No incident was written. The session's current application (`global`) and update set preference (`0f069bb055b703102ca070799200e85d`, last changed 2026-11-29 18:00 Denver) were read before and after and did not change. No impersonation, no sign-out. "Got it" on the editor tip was not clicked.

Chrome tabs: I opened tab 1788569095 and later 1788569107. 1788569107 was closed. 1788569095 was moved out of my tab group while other testers worked (the group was replaced), so the close call was refused; it may still be open on the T6/C home editor page, with no unsaved change. `node_modules` under `T6/C/project` was deleted after the run.
