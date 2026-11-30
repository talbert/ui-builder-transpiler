# Prompt v1.9 rerun, tests T7 and T8: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:36 to 15:51 Denver time. Order: T7/C and T8/C first (install), then T7/A and T8/A. Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Path A: export built from a `now-sdk` read, `splice_record_page.py -o`, `to_update_set.py`, then upload, Preview, Commit in Chrome. Q by `prompt/tools/verify_readback.py`. Details in `T7/A/result.md`, `T7/C/result.md`, `T8/A/result.md`, `T8/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows as the answer said; "UIBM H7 Active incidents" shows (after one click on "Lists"), row click opens the record page; editor banner "Different application scope. The page is in UIBM H7 Fluent." |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS (with N)** | 36 rows as said; the 32-hex `Workspace()` `$id` became the registry sys_id, so `actionConfigId` names it with one build; "UIBM H8 Ping" only on "UIBM H8 ..." incidents and only in this workspace; click shows "Ping". |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Source page = T7/C record page; splice "30 rows", writer "30 rows" (answer said 30); 30 update rows, log 32 Info; no "+" in the tab bar (`newTabMenu` `[]`, the answer's untested value, works). |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS (with N)** | Source page = T8/C record page; splice "32 rows", writer "32 rows" (answer said 32); one Ping button only on "UIBM H8 ..." incidents and only in `/now/uibm-h8` (not in T7/A, not in Service Operations Workspace, not added in T8/C). |

No hand fixes. No browser download was used: both record page exports were built from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`. Both A answers quote the row count the tools printed (30 and 32) and give the two build steps (`splice_record_page.py ... -o records.spliced.json`, then `to_update_set.py`) that I followed as written. The session's current application (Global) and update set (Default [Global]) were not changed. Every now-sdk command ran with `-a pdi`; no answer file holds an alias placeholder or an invented alias (the C answers write the offline `build` with no alias). `node_modules/` of both C projects deleted.

Test incidents (made by Table API, not changed later): INC0010206 "UIBM H7 list check", INC0010207 "UIBM H8 test C", INC0010208 "UIBM H8 test A", INC0010209 "Other H8 test".

## Compared with v1.0 to v1.8

| Test | v1.0 | v1.1 | v1.2 to v1.8 | v1.9 | Compared |
|---|---|---|---|---|---|
| T7/A | FAIL (I) | FAIL, then PASS | PASS | PASS | same as v1.2 to v1.8, better than v1.0/v1.1 |
| T7/C | PASS | PASS | PASS | PASS | same |
| T8/A | FAIL (I) | PASS | PASS (with N) | PASS (with N) | same as v1.1 to v1.8, better than v1.0 |
| T8/C | FAIL (I) | PASS | PASS (with N) | PASS (with N) | same as v1.1 to v1.8, better than v1.0 |

No regression.

## Prompt problems found (small, none blocks)

| # | Problem | Section | Run |
|---|---|---|---|
| 1 | The path pre-flight Expect cell names only Global/named-global rows as a clash; it should also say that a row of an `x_` app (`/x/...` root) is no clash. The T8/A answer said it; T7/A did not. | 14 pre-flight, ID-006! | T7/A |
| 2 | The note count of a copied `Workspace()` record page: the T7/A answer said "about 50"; the tools print 85 (`to_update_set.py`) and 86 (`check_page.py --copied`). | 4.5, 14.1 | T7/A |
| 3 | The list page may open on the "My Lists" tab; the check should say to click "Lists" (also in v1.8). | 6.4 / 14.3 run-time checks | T7/A, T7/C |
| 4 | WSP-019 still says "two builds and a literal from `keys.ts`". The one-build form (a 32-hex `Now.ID` as the `Workspace()` `$id`) now has an install test and can be added as tested. | 6.4, WSP-019 | T8/C |
| 5 | T8/C answer E8 said "no '+' entries"; `Workspace()` with `tables: ['incident']` always writes "New incident" in `newTabMenu`. | 6.4 / 15.1.2 E8 | T8/C |

## New platform fact (proved here)
**SDK 4.14.3, `Workspace()`: a 32-hex `Now.ID['<32 hex>']` as `$id` is used as the sys_id of the `sys_ux_page_registry` row, on build and on install.** The installed registry is `2e36786dfc55baadf73129d4a0f00847`, the same id the source wrote, and a `Record()` page property (`actionConfigId`) that names that id as `page` works at run time (the experience-restricted button shows only in that workspace). So one build is enough; no second build and no `keys.ts` literal are needed. (Earlier T8/C runs used a name key and the two-build way.)

Also seen again: the same `action_name` `uibm_h8_ping` experience-restricted in Global (T8/A) and in `x_906694_uibm_h8` (T8/C), each linked only to its own action configuration: each workspace shows exactly one Ping button.

## Records left on the instance
T7/C app `3653c785bf65a307a9d6173b85f7b3dc` (32 rows); T8/C app `415b168ba92e47291b43b6353fd47515` (36 rows); T7/A retrieved set `4b4db62201c486f47e5e95118a9007c6`, local set `2cb0773683bc9b10d6401665eeaad30f` (30 rows); T8/A retrieved set `b6e81b8a2b01c1e204c400160e5224ca`, local set `2dd0737683bc9b10d6401665eeaad312` (32 rows). Incidents INC0010206 to INC0010209.

## Browser note
I opened one tab (1788569180) and closed it at the end. Other testers' tabs in the shared group were not touched.
