# Prompt v1.3 rerun T6 (Tabs and a sub-page): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 00:30 to 00:39 Denver. Path A: `upload.do` (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T6/A/result.md` and `T6/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T6/A | PASS | PASS | PASS | PASS (note) | not run | n/a | **PASS** | Preview 0 problems, 14 rows, log 16 Info. Tabs switch; "Overview text"; "Active incidents: 181" = live 181. One batch call, only after the first Details click. |
| T6/C | PASS | PASS | PASS | PASS | not run | n/a | **PASS** | Build/install clean, 16 rows, read-back clean (1 expected V02 note). 181 = 181; one batch call, only after the click. |

**True count?** Both pages show `results.length` of "Look up multiple records" with `limit` "1000" and `returnFields` "sys_id". 181 is above 10 and above the default page size (100), and it equals the live count. So it is a true count up to 1000 active incidents; above 1000 it would be cut (both answers say so).

**Load only on the Details click?** Yes, on both. After a fresh load there is no `/api/now/v1/batch` call and no count heading in the DOM. About 0.17 s after the click one batch call runs (about 6.2 KB). A second Details click (path A) makes no new call.

B note (path A): the first open of the sub-page editor URL stayed on "Loading..." for more than 60 s; a reload opened it. Many testers used the instance at the same time, so this is likely load, not the page. Path C shows the banner "Different application scope. The page is in UIBM W6 Fluent." with "Edit in original scope".

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Verdict |
|---|---|---|---|---|---|
| T6/A | FAIL (R): no `version` in Container `overrides.layout` | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. |
| T6/C | FAIL (R): same cause | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. |

Small gains over v1.2: both answers now give the sub-page editor URL with the `/params/is-headless-viewport/...` suffix (v1.2 problem T6v2-1 is fixed), and both name `/api/now/v1/batch` as the call to watch (T6v2-2 fixed). Path C tool paths from `project/` worked as written. The look-up now returns only `sys_id`, so the response is smaller (about 6.2 KB for 181 rows; v1.2 about 26.5 KB for 166 rows).

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T6v3-1 | Small: the run-time check says the count shows "after about 0.25 s". That is the sub-page mount time. On a busy instance the heading shows "Active incidents:" with no number for some seconds while the batch call runs. Say "wait until the number shows". | 14.1 / 14.2 CHECKS_AFTER_APPLY, CMP-018 | T6/A, T6/C |

## New platform facts (proved here)
- "Look up multiple records" with `limit` as the JSON_LITERAL string "1000" returns more than 100 rows (181 here), and `returnFields` "sys_id" alone is enough for `results.length`. Shown on both runs (Global and scoped).
- A retrieved update set made by `to_update_set.py` shows the file's own time in "Loaded", not the upload time.

## Records left on the instance
T6/A: the 14 rows, retrieved set `7c2c4212fa1b5b02c55dd7ad433c5472`, local set `a1df98be83b81b10d6401665eeaad34c`.
T6/C: app `fb1c5a872f9a880a034fe2c6ac646c36` (16 rows), rollback context `d27f1c3a83381b10d6401665eeaad3da`.
No incident was written. The session's current application and update set were not changed. My Chrome tab was closed.
