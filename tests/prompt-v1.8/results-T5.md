# Prompt v1.8 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:21 to 14:28 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build` (offline), `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info, 0 preview problems; 3 cards in one row on wide, one per row at 375 px, padding 16px, titles visible; editor opens, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run (answer says skip) | not asked | **PASS** | 12 rows, no duplicate-entry log, read-back clean (1 V02 note, expected); same layout numbers as path A; banner "Different application scope. The page is in UIBM J5 Fluent.", Save disabled. |

Pre-flight: all reads as expected on both paths (path, child paths and route ACL name free; app config name free; scope `x_906694_uibm_j5` and name "UIBM J5 Fluent" free; `itil` = `282bf1fac6112285017366cb5f867469`; UI Builder 30.1.12; company code 906694). The new v1.8 reads (child paths, route ACL name) ran clean.

## Card sizes (both paths gave the same numbers)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px; computed padding 16px; `flex: 0 1 auto` on each card; H2 titles 30 px high, 17 px in from the card edge (visible). **Equal widths in the wide row: no** (content width). LAY-016 stays open. Both answers said this before the test.
(v1.7 recorded the title as 54 px high; this time the H2 element itself measured 30 px. The card height, 88 px, is the same, so the difference is only which element was measured.)

## Compared with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Compared |
|---|---|---|---|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.7; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.7; better than v1.0. No regression. |

Card sizes are the same as v1.5 to v1.7 to 0.1 px. Alias rules hold: every `now-sdk` command in both answers and in the saved files (`T5/A/readback_global.txt`, `T5/C/readback_commands.sh`) has `-a pdi`; no placeholder, no invented alias. v1.8 fix checks: path A URLs now use the real host `dev435256.service-now.com` (v1.7 T5-5 fixed); the path C project came with the `scopeId` placeholder and no `dist/`/`target/`, so the order step 0 then `new-scope-id` worked (v1.7 T5-7 fixed); the old `project/build.log` is no longer shipped (v1.7 T5-1 fixed).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Path A: alias (A8) given but A9 (global `now-sdk`) not; the prompt does not say if an alias means A9 = yes. The answer put list URLs first and the global form second; v1.8 calls the global form the first choice. | 15.1.1 (A8, A9), 14.1 | T5/A |
| T5-2 | `prompt/tools/README.md` line 39 still says "`npm run deploy` is `now-sdk install` with no `-a`"; line 200 and `fluent_template/README.md` say the script is removed. Confirmed. | tools README | T5/C |
| T5-3 | FLU-043 reset names `dist/` and `target/`, not `.now/` (holds `bom.json` with the temporary scope id). | 6.1, 14.2, FLU-043 | T5/C |
| T5-4 | Still open: no pattern row for a static card (Container with padding and border); Container id has many names. | 2.4, 13.2 (P05, P71), H.3 | both |
| T5-5 | Still open: node `styles` on a responsive page: `default` only works; the mode table says `{"default","queries"}`. Also not said whether a query repeats unchanged default styles (`gap`). | 2.4, LAY-001!, LAY-004!, LAY-016 | both |
| T5-6 | Still open: Section 0.3 line 296 says "Still open after version 1.6". Text only. | 0.3 | T5/A |
| T5-7 | Still open: template `README.md` in a path C project shows now-sdk with no `-a` and `<x_scope>`. Help file; note only. | tools, CHK-017 | T5/C |

## New platform facts
None new. Confirmed again: content-width cards in a flex row with no item `flex` (LAY-016); `default`-only node styles work responsive; path C editor banner text; the same `uibm-j5` path in Global (`/now/`) and in an `x_` scope (`/x/906694/`) does not clash. Both editors showed a "Did you know? You can tailor for different form factors" popover on first open (not clicked).

## Records left on the instance
T5/A: 10 rows, retrieved set `dd363651761b4fa59ef1731dfb45b3b7`, local set `a50e13f683789b10d6401665eeaad3c2`. T5/C: app `299a986d920aebc21ed6a700ef3ef130` "UIBM J5 Fluent" (12 rows), rollback context `26ad5f7683789b10d6401665eeaad3f7`. No incident read or changed. Current application and update set not changed (Global / Default [Global]). My Chrome tab is closed. `T5/C/project/node_modules` deleted (no other `node_modules` under T5).
