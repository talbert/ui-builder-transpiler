# Prompt v1.3 full rerun, tests T1, T2 and T11: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 00:40 to 00:53 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install` (where `node_modules` was missing), `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Order: T1/A, T1/C, T2/A, T2/C, then T11/A on T2/A and T11/C on T2/C. Details in each `<T>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | "Hello from W1" at `/now/uibm-w1/home`; 10 rows, log 12 Info. |
| T1/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-w1/home`; 12 rows in the app. |
| T2/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 0; "+" x3 = 3, "−" = 2, "−" x3 = -1; buttons side by side; "−" is a real U+2212. 12 rows. |
| T2/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same counter at `/x/906694/uibm-w2/home`, buttons stacked; "+" x2 = 2, "−" x3 = -1. 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set (Inserted 1, Updated 1, Collisions 0). +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed; one new script. |
| T11/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same click sequence. Rows 14 -> 15 (one new script). Only the page changed among the T2 rows. |

Q for T11 ("only the page and the new script changed"): the T2 record lists were read again after T11 (`T2/A/readback-after-T11/`, `T2/C/readback-after-T11/`). On both paths the only differences are on the page row: `composition` and `required_translations` (path A, where the Container holds its own layout inside `composition`), and `composition`, `layout` and `required_translations` (path C). Every other T2 row is the same. On path A also: the 10 other T2 rows still have `sys_mod_count` 0; the page has 1.

S: not run (no natural change). In every editor Save stayed disabled; nothing was saved (the page versions in `sys_update_xml` are only the known ones). Path C banner: "Different application scope. The page is in UIBM W<n> Fluent." with "Edit in original scope" (not pressed).
N: not run. Every N check here needs impersonation; that is the plan's final step.

## Compared with v1.0, v1.1 and v1.2

v1.1 did not rerun T1, T2 or T11 (they passed in v1.0).

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Compared |
|---|---|---|---|---|---|
| T1/A | PASS | not run | PASS | PASS | same |
| T1/C | PASS | not run | PASS | PASS | same |
| T2/A | PASS | not run | PASS | PASS | same |
| T2/C | PASS | not run | PASS | PASS | same |
| T11/A | PASS | not run | PASS | PASS | same (the page keeps the T2 created fields, `sys_mod_count` 1, as in v1.2) |
| T11/C | PASS | not run | PASS | PASS | same result. Other design: v1.2 used a no-code handler (14 -> 14 rows); v1.3 adds one Reset client script (14 -> 15), like v1.0. The script has only `handler` at the top level, so the v1.1 T4 trap did not come back. Not a regression. |

No regression.

## Hand fixes
None in any run.

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | Small: the T2/C answer says `npm install` is "already done", but `node_modules` is not in the handed-over folder, so a user must run it first. T11/C says "only when node_modules is missing", which is the better wording. Make that line the template for every path C answer. | 14.2 (apply steps) | T2/C |

## The answers' untested guesses
- "−" label as U+2212 stored as a JSON escape (T2/A, T2/C): works on both paths; the button text is code point 2212. The heading shows a negative number with an ASCII hyphen ("-1"): that is the platform's number formatting.
- `bundles` / screen `event_mappings` as `[]` (all six answers): import and install clean, read back as written, editor opens.
- "Nobody saved the page since T2" (T11/A, T11/C): true; the T11/A pre-flight proved it (newest page version = the T2 guid/hash pair).

## New platform facts
None new. Confirmed again:
- A path C install that changes a page row leaves `sys_mod_count` 0 and `sys_updated_on` at the first install time (prompt v1.2 Appendix D.6).
- A retrieved set takes "Loaded" and `sys_created_on` from the file (generation time), not the upload time.
- UI Builder needs about 20 seconds before the editor shows.

## Records left on the instance
T1/A: 10 rows, retrieved set `d58969f52beab82147757ab2c41c5d92`, local set `def168b2833c1b10d6401665eeaad367`. T1/C: app `41619ad4399548f58bb120f9ab286834` (12 rows). T2/A + T11/A: 13 rows, local sets `59b2acf6833c1b10d6401665eeaad3ea` and `7b83e87e833c1b10d6401665eeaad3ae`. T2/C + T11/C: app `437caa1a62f9583ecc7a3346e0aa3ac4` (15 rows). No incident was read or changed. The session's current application (Global) and update set (Default [Global], `0f069bb055b703102ca070799200e85d`) were not changed. My one Chrome tab was closed at the end.
