# Prompt v1.6 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 11:40 to 11:48 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info, read-back clean. Tabs switch; "Overview text" (Heading); "Active incidents: 208" = live 208; 0 data calls before the Details click, 1 after. Note: the first sub-page editor open hung on "Loading..." over 80 s; a reload worked (instance busy with other testers). |
| T6/C | PASS | PASS | PASS | PASS | not run (banner recorded) | n/a | **PASS** | Build/install clean, 16 rows, read-back clean (1 expected V02 note). "Active incidents: 209" = live 209; 0 calls before the click, 1 after. Editor banner: "Different application scope. The page is in UIBM M6 Fluent." with "Edit in original scope"; Save disabled. |

No hand fix in either run.

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" (`returnFields` "sys_id" on A, "sys_id,number" on C). 208 and 209 are above 10 and above the default page size (100), and each equals the live count (`/api/now/stats/incident`, `active=true`) read at the same moment. So it is a true count up to 1000 active incidents; above 1000 it would stop at 1000. Both answers say so and ask the user.

**Load only on the Details click?** Yes, on both paths, on the first load after the apply: no `/api/now/v1/batch` call before the click (checked by the network tool, on before the page load, and by `performance.getEntriesByType`), one call after it, and no new call on a second Details click. The v1.5 path A note (one call before any click on the first load) did not happen again.

**Saved command files.** `T6/A/verify_commands.txt`: 9 lines, all `-a pdi`. T6/C saved no command file. No placeholder, no invented alias. (v1.5 T6/C saved `YOUR_ALIAS`: fixed.)

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Verdict |
|---|---|---|---|---|---|---|---|---|
| T6/A | FAIL (R) | PASS | PASS | PASS | PASS (note: first open no call) | PASS (note: one call before the click) | PASS | Same as v1.1 to v1.5, better than v1.0. No regression. The load-timing note of v1.4/v1.5 did not come back. |
| T6/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.5, better than v1.0. No regression. The v1.5 `YOUR_ALIAS` command file is gone. |

Changes in the answers since v1.5: path A `returnFields` is back to "sys_id" (v1.5: "number"), path C uses "sys_id,number". Path A again uses a Heading for "Overview text", path C a Stylized text. All work.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v6-1 | Still open from v1.3 to v1.5: the run-time check says the number shows "about 0.25 s" after the click. Say "wait until the number shows; if not within 10 s, reload once". | 14.1 / 14.2, CMP-018 | T6/A, T6/C |
| T6v6-2 | Still open (T6v5-2): P30 marks the Aggregation Query count `[T]`, but Section 0.3 lists it as open, and its input shape is not printed. Both answers again use the capped form and must ask. Both generators named this. | 13.2 (P30), 0.3 | T6/A, T6/C |
| T6v6-3 | Small: path A check commands are `npx now-sdk ...` run from the run folder, which has no project. Say where to run them (a Fluent project folder or a global now-sdk). | 14.3 / 14.4 | T6/A |
| T6v6-4 | Small, still open (T6v5-4): the retrieved set's "Loaded" time is the time written in the XML (10:31:57), not the upload time (about 11:42). | tools (`to_update_set.py`) | T6/A |
| T6v6-5 | Small: path C step 1 says "run every command from the project folder" and then starts with `cd tests/prompt-v1.6/T6/C/project` (a path from the repository root). | 14.2 | T6/C |
| T6v6-6 | Both generators asked for a printed sub-page row set (route + screen) and one sentence that an EAGER look-up on a sub-page runs when the sub-page mounts. Their guesses (A.1 screen fields, route `order` 0, no own route ACL) all worked, so the prompt can print them as the tested form. | 3.4, 7.6, P63, OVL-001!, A.1 | T6/A, T6/C |
| T6v6-7 | Generator note C-8 asked if the `Acl()` role row is in `sys_metadata` of the scope: yes, the 16 `sys_metadata` rows include it (14 records + 2 `sys_module`). The prompt can say so in 14.4. | 14.4 | T6/C |

## New platform facts (proved here)
- New detail: with the load request on the parent's `MACROPONENT_READY`, the sub-page's code bundle (`/uxpf/en/<sub-page macroponent sys_id>.jsdbx`) is fetched at parent page load, but its EAGER data look-up runs only when the Details tab is first selected. (Seen on path A by the network tool.)
- Seen again: "Look up multiple records" with `limit` "1000" returns more than 100 rows; a sub-page in a Tabs slot loads its data only on the first select; a second select makes no new call.

## Records left on the instance
T6/A: the 14 rows, retrieved set `f1ebca56bc5d73b2ed034613124c1dde`, local set `6329faba83709b10d6401665eeaad325`.
T6/C: app `2ad2696022bc738362b22971015073a8` "UIBM M6 Fluent" (16 rows), rollback context `cfd8fa3a83709b10d6401665eeaad35c`.
No incident was written. The session's current application (Global) and update set (Default [Global]) were not changed. No impersonation. My one Chrome tab was closed. `node_modules` under `T6/C/project` was deleted after the run.
