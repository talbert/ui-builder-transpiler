# Prompt v1.2 rerun, tests T1, T2 and T11: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 19:28 to 19:46 Denver. Path A: upload (with `sysparm_target`), Preview, Commit. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Order: T1/A, T1/C, T2/A, T2/C, then T11/A on T2/A and T11/C on T2/C. Details in each `<T>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T1/A | PASS | PASS | PASS | PASS | PASS (no write) | not run | **PASS** | "Hello from V1" at `/now/uibm-v1/home`; 10 rows, log all Info. |
| T1/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same heading at `/x/906694/uibm-v1/home`; 12 rows in the app. |
| T2/A | PASS | PASS | PASS | PASS | PASS (no write) | not run | **PASS** | 0, "+" x2 = 2, "−" x3 = -1; 12 rows. |
| T2/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Same counter at `/x/906694/uibm-v2/home`; 14 rows. |
| T11/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 2-row set, Collisions 0; +3 = 3, Reset = 0, − = -1, Reset = 0. Only the page changed (3 fields); new script added. |
| T11/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | One changed row, no new row (P15 no-code handler); same click sequence; row count 14 -> 14. |

Q for T11 ("only the page changed"): the T2 record lists were read again after T11 (`T2/A/readback-after-T11/`, `T2/C/readback-after-T11/`). On both paths the only differences are on the page row, in `composition`, `layout` and `required_translations`. Every other T2 row is unchanged.

S: in the path A editors Save stayed disabled, nothing was saved. On path C the editor banner says "Different application scope. The page is in UIBM V<n> Fluent." with "Edit in original scope" (not pressed).
N: not run here. It is the plan's final impersonation step.

## Compared with v1.0 and v1.1

v1.1 did not rerun T1, T2 or T11 (they passed in v1.0), so the only earlier result is v1.0.

| Test | v1.0 A / C | v1.1 | v1.2 A / C | Compared |
|---|---|---|---|---|
| T1 Hello page | PASS / PASS | not run | PASS / PASS | same |
| T2 Counter | PASS / PASS | not run | PASS / PASS | same |
| T11 Change an existing page | PASS / PASS | not run | PASS / PASS | same, a little better |

Why "a little better" for T11:
- Path A: in v1.0 the changed page lost its created date (v1.0 T11 problem 3). Now the page keeps `sys_created_on` 2026-11-30 01:56:49 from T2, with `sys_mod_count` 1.
- Path C: v1.0 added a third client script (15 -> 16 rows). v1.2 uses the tested no-code handler, so the install changes one row and adds none (14 -> 14). The "transform must give an empty diff" trap of v1.0 (problem 1) is now worded as "only if you are not sure", with a list of the noise fields.

No regression.

## Hand fixes
None in any run.

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | Small: the path C check step writes `../built.json` and so overwrites the generator's own `built.json` in the run folder. Use another file name for the tester's copy. | 14.2 (the prompt writes `built.json` in the project folder; these answers moved it to `../`) | T2/C, T11/C |


Confirmed, no change needed: after the T11/C install the page content changed, but `sys_updated_on` and `sys_mod_count` did not move. Prompt v1.2 Appendix D.6 already says this (the fix of v1.0 T11 problem 2).

## Observations (not new platform facts)
- A retrieved set takes `sys_created_on` and "Loaded" from the file (the generation time), not from the upload time. The newest upload is therefore not at the top of a list sorted by created date. Search by name.
- UI Builder 30.1.12 still needs about 30 to 40 seconds of "Loading..." before the editor shows.

## Records left on the instance
T1/A: 10 rows, local set `6a9a9b2a83701b10d6401665eeaad3b1`. T1/C: app `af3040d328b2ede00270b1917010fede`. T2/A + T11/A: 13 rows, local sets `e6ead3ea83701b10d6401665eeaad327` and `208cd36683b01b10d6401665eeaad3d3`. T2/C + T11/C: app `e4129c18bd249fbfb57db741f91e3d96` (14 rows). No incident was read or changed. The session's current application (Global) and update set (Default [Global]) were not changed. My one Chrome tab was closed at the end.
