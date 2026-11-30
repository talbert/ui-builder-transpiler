# Prompt v1.7 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:18 to 13:26 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on A, `--alias pdi` on C). Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text"; "Active incidents: 217" = live 217; 0 data calls before the Details click, 1 after, 0 on a second click. Both editor URLs open, no repair prompt. |
| T6/C | PASS | PASS | PASS | PASS | not run (banner recorded) | n/a | **PASS** | Build and install clean, 16 rows, read-back clean (1 expected V02 note). "Active incidents: 217" = live 217; 0 calls before the click, 1 after. Banner: "Different application scope. The page is in UIBM N6 Fluent." with "Edit in original scope"; Save disabled. |

No hand fix in either run.

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" (`returnFields` `sys_id` on A, `number` on C). 217 is above 10 and above the default page size (100), and it equals the live count (`/api/now/stats/incident`, `active=true`) read at the same moment. So it is a true count up to 1000 active incidents; above 1000 it would stop at 1000. Both answers say so.

**Load only on the Details click?** Yes, on both paths: no `/api/now/v1/batch` call at page load (network tool on before the load), one call after the first Details click. On A, a second Details click made no new call.

**Saved command files.** Neither answer saved a command file. Every instance command in both answers has `-a pdi`. No placeholder alias, no invented alias.

## Compared with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| T6/A | FAIL (R) | PASS | PASS | PASS | PASS (note: first open no call) | PASS (note: one call before the click) | PASS | PASS | Same as v1.1 to v1.6, better than v1.0. No regression. The v1.4/v1.5 load-timing notes did not come back. |
| T6/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.6, better than v1.0. No regression. |

Changes in the answers since v1.6: path A now uses Stylized text (`tag` `p`) for "Overview text" (v1.6: Heading); path C `returnFields` is `number` (v1.6: `sys_id,number`). Path A pre-flight and checks now give browser list URLs as the default and a global `now-sdk -a pdi` form as the other way (fixes T6v6-3). Path C no longer starts with a `cd` from the repository root (fixes T6v6-5). Both work.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v7-1 | Still open from v1.3: the run-time check says the number shows "about 0.25 s" after the click. Say "wait until the number shows; if not within 10 s, reload once". | 14.1 / 14.2, CMP-018 | T6/A, T6/C |
| T6v7-2 | Still open: P30 Aggregation Query true count has no printed input shape (and 0.3 lists it as open), so both answers use the capped `results.length` form and explain the cap. | 13.2 (P30), 0.3 | T6/A, T6/C |
| T6v7-3 | Small, still open: the retrieved set's "Loaded" time is the time in the XML (12:09:17), not the upload time (about 13:19). | tools (`to_update_set.py`) | T6/A |
| T6v7-4 | Small: with no instance name given, path A has `<instance>` in about 20 URLs, and path C mixes full URLs (`https://<your instance>...`) with host-less editor paths. Use one form; `verify_readback.py --urls` already fills the host. | 14.1, 14.3, 14.4 | T6/A, T6/C |

## New platform facts (proved here)
None new. Seen again: "Look up multiple records" with `limit` "1000" returns more than 100 rows (217); a sub-page in a Tabs slot loads its data only when its tab is first selected; a second select makes no new call.

## Records left on the instance
T6/A: the 14 rows, retrieved set `b2d8f0a1a390c765b3208165c592407b`, local set `af6fcbfe83749b10d6401665eeaad3b9`.
T6/C: app `84389edbb6ed88196fa60f0510e506c6` "UIBM N6 Fluent" (16 rows), rollback context `342f8b7e83749b10d6401665eeaad372`.
No incident was written. The session's current application (Global) and update set preference (`0f069bb055b703102ca070799200e85d`, last changed 2026-11-29 18:00 Denver) were read before and after and did not change. No impersonation, no sign-out.

Chrome tabs: I opened two tabs (1788569044, 1788569058). Both were moved out of my tab group while other testers worked in the shared browser (the group was removed twice), so the close call was refused for them; they may still be open on a UI Builder or runtime page of N6, with no unsaved change. A third tab (1788569056) that I made was taken by another tester's navigation (it showed UIBM N9); I stopped using it at once and did not touch its page. `node_modules` under `T6/C/project` was deleted after the run.
