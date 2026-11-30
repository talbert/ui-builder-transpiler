# Prompt v1.5 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 10:04 to 10:14 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS (note) | PASS | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text" (heading); "Active incidents: 206" = live 206; batch call only after the Details click on loads 2 and 3. Note: on load 1 one batch call came before any click; body not seen. |
| T6/C | PASS | PASS | PASS | PASS | not run | n/a | **PASS** | Build/install clean, 16 rows, read-back clean (1 expected V02 note). First open works: 206 = 206; no call before the click, one after it. Editor banner: "Different application scope. The page is in UIBM Y6 Fluent." |

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "number". 206 is above 10 and above the default page size (100) and equals the live count (`/api/now/stats/incident`, `active=true`). So it is a true count up to 1000 active incidents; above 1000 it would be cut at 1000. Both answers say so and ask the user.

**Load only on the Details click?** Path C: yes. Path A: yes on two of three loads; on the first load, about one minute after the commit, one `/api/now/v1/batch` call was seen at 1.9 s with no click (network tool was not yet on, so its body is unknown). After the click on a later load: one call; a second click makes no new call.

**Saved command files.** `T6/C/verify_commands.txt` holds the placeholder `YOUR_ALIAS` (9 lines), not a real alias. T6/A saved no command file.

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Verdict |
|---|---|---|---|---|---|---|---|
| T6/A | FAIL (R) | PASS | PASS | PASS | PASS (note: first open no call) | PASS (note: first load one call before click) | Same as v1.1 to v1.4; better than v1.0. No regression. |
| T6/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.4; better than v1.0. No regression. |

Changes in the answers since v1.4: `returnFields` is now "number" (v1.4: "sys_id"); path A's "Overview text" is now a Heading (v1.4: Stylized text). Both work. Editor URLs (with the headless-viewport suffix) are still right.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v5-1 | Still open from v1.3/v1.4: run-time check says the number shows "after about 0.25 s". Say "wait until the number shows; if not within 10 s, reload once". | 14.1 / 14.2, CMP-018 | T6/A, T6/C |
| T6v5-2 | Still open from v1.4 (T6v4-2): P30 Aggregation Query true count vs Section 0.3 "still open"; no input shape printed. Both answers again use the capped form. | 13.2 (P30), 0.3 | T6/A, T6/C |
| T6v5-3 | Path C saves `verify_commands.txt` with the placeholder `YOUR_ALIAS`. Ask for the alias, or do not save a command file with a placeholder. | 14.2 / 14.4, tools | T6/C |
| T6v5-4 | Small: the retrieved set's `sys_created_on` is the time written in the XML by `to_update_set.py`, not the upload time. | tools (`to_update_set.py`) | T6/A |

## New platform facts (proved here)
None new. Seen again: "Look up multiple records" with `limit` "1000" returns more than 100 rows (206); a sub-page in a Tabs slot loads its data only when its tab is first selected (path C every time, path A on 2 of 3 loads). Also seen: an `sys_remote_update_set` uploaded from XML keeps the `sys_created_on` value of the XML file (16:56:19 UTC in the file; upload at about 17:06 UTC).

## Records left on the instance
T6/A: the 14 rows, retrieved set `d375f9c832f97b1a4fe149016952e0a3`, local set `6f43aa7a837c5b10d6401665eeaad3b4`.
T6/C: app `ea0376fe51a9c0ee7ab3f019c5d5e029` "UIBM Y6 Fluent" (16 rows), rollback context `e9d22af6837c5b10d6401665eeaad398`.
No incident was written. The session's current application (Global) and update set (Default [Global]) were not changed. No impersonation. My last Chrome tab was closed; my first tab left my tab group when the group was rebuilt by another tester and could not be closed by the tool.
