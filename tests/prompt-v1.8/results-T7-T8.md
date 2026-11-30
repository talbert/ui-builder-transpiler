# Prompt v1.8 rerun, tests T7 and T8: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:24 to 14:43 Denver time. Order: T7/C and T8/C first (install), then T7/A and T8/A. Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Path A: upload, Preview, Commit in Chrome. Q by `prompt/tools/verify_readback.py`. Details in `T7/A/result.md`, `T7/C/result.md`, `T8/A/result.md`, `T8/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows as the answer said; list "UIBM J7 Active incidents" shows, row click opens the record page; editor banner "Different application scope. The page is in UIBM J7 Fluent." |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS (with N)** | 36 rows as said; "UIBM J8 Ping" shows only on "UIBM J8 ..." incidents and only in this workspace (not in T7/C, not in Service Operations Workspace); click shows "Ping". |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Source page = T7/C record page; export built from a `now-sdk` read; splice "30 rows", writer "30 rows" (answer said 30); 30 update rows, log 32 Info. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS (with N)** | Source page = T8/C record page; `finish.sh`: splice "32 rows", writer "32 rows" (answer said 32); one Ping button only on "UIBM J8 ..." incidents and only in `/now/uibm-j8` (not in T7/A, not in Service Operations Workspace). |

No hand fixes. No browser download was used: both record page exports were built from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`. The session's current application (Global) and update set (Default [Global]) were not changed.

## Compared with v1.0 to v1.7

| Test | v1.0 | v1.1 | v1.2 to v1.7 | v1.8 | Compared |
|---|---|---|---|---|---|
| T7/A | FAIL (I) | FAIL, then PASS | PASS | PASS | same as v1.2 to v1.7, better than v1.0/v1.1 |
| T7/C | PASS | PASS | PASS | PASS | same |
| T8/A | FAIL (I) | PASS | PASS (with N) | PASS (with N) | same as v1.1 to v1.7, better than v1.0 |
| T8/C | FAIL (I) | PASS | PASS (with N) | PASS (with N) | same as v1.1 to v1.7, better than v1.0 |

No regression.

## Prompt problems found (small, none blocks)

| # | Problem | Section | Run |
|---|---|---|---|
| 1 | The `action_name` pre-flight row says "Expect: Empty", but a same-name experience-restricted row of another scope is no clash by the same row's rule. Say so in the Expect cell. | 14 / 15.3 pre-flight, ACT-032 | T8/A |
| 2 | With A9 not answered, the answers give `now-sdk` reads only for a global `now-sdk`; `npx now-sdk ... -a pdi` from any Fluent project folder works too. | 14.1, 15.1.1 A9 | T7/A, T8/A |
| 3 | The workspace list page may open on the "My Lists" tab; the check should say to click "Lists". | 6.4 / 14.3 run-time checks | T7/A, T7/C |

## Observation (not new as a rule, shown again)
Two experience-restricted assignments with the same `action_name` `uibm_j8_ping`, one in Global (T8/A) and one in `x_906694_uibm_j8` (T8/C), each linked only to its own action configuration: each workspace shows exactly one Ping button, and neither shows in the other workspace.

## Records left on the instance
T7/C app `cec16a3df675af26a61b20ff37ea8389` (32 rows); T8/C app `cace711cff2dafdf237c95c86474e1b9` (36 rows); T7/A retrieved set `12f3ea9badfe74b3542ac280fa60cf4b`, local set `d3f0a73283f89b10d6401665eeaad3ed` (30 rows); T8/A retrieved set `0f4e08537bc0343ba617129e6aa92dc3`, local set `9d3167b283f89b10d6401665eeaad3ce` (32 rows). Incidents INC0010199 "UIBM J7 list check", INC0010200 "UIBM J8 test C", INC0010201 "UIBM J8 test A", INC0010202 "Other J8 test" (made by Table API; not changed later). `node_modules/` of both C projects deleted after the run.

## Browser note
The Chrome tab group of this session was taken over twice by other testers' tabs (my tab 1788569103 was navigated by another tester). I opened new tabs and closed the last one; three earlier tabs of mine left the group and could not be closed by the tool (ids 1788569099, 1788569106, 1788569134).
