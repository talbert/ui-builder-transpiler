# Prompt v1.9 full rerun, test T5 (Responsive cards): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:33 to 15:39 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build` (offline), `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T5/A/result.md` and `T5/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T5/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 10 rows, log 12 Info, Collisions 0; 3 cards in one row on wide, one per row at 375 px, padding 16px, titles visible; editor opens, no repair prompt. |
| T5/C | PASS | PASS | PASS | PASS | not run (answer says skip) | not asked | **PASS** | 12 rows, no duplicate-entry log, read-back clean (1 V02 note, expected); same layout numbers as path A; banner "Different application scope. The page is in UIBM H5 Fluent.", Save disabled. |

Pre-flight: all reads as expected on both paths (path and child paths free, route ACL names free, app config name free, scope `x_906694_uibm_h5` and name "UIBM H5 Fluent" free, `itil` = `282bf1fac6112285017366cb5f867469`, UI Builder 30.1.12).

## Card sizes (both paths gave the same numbers; `now-uxf-page-simple-container`, ids `item-container_1..3`)

| Width | One | Two | Three |
|---|---|---|---|
| 1512 px (wide, one row, y 52; x 0 / 94 / 186) | 77.8 x 88 | 76.1 x 88 | 92.4 x 88 |
| 375 px iframe (stacked, x 0, y 52 / 156 / 260) | 375 x 88 | 375 x 88 | 375 x 88 |

Gap 16 px; computed padding 16px; titles visible at both widths. **Equal widths in the wide row: no** (each card is as wide as its title). LAY-016 stays open. Both answers said this before the test.
Path C extra: in an iframe with no side frame, 900 px and 660 px give the row, 640 px gives the column (each card 640 x 88). So the `max-width: 640` query on `reference: macroponent` switches at a page area of 640 px, as the answers said.

## Compared with v1.0 to v1.8

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Compared |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T5/A | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.8; better than v1.0. No regression. |
| T5/C | FAIL (R) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.8; better than v1.0. No regression. |

Card sizes are the same as v1.5 to v1.8 to 0.1 px. Alias rules hold: every `now-sdk` command in both answers and in `T5/A/readback_global.txt` has `-a pdi` (the offline `build` has no alias, as it should); no placeholder, no invented alias. Fixed since v1.8: FLU-043 clean-up now names `.now/` (v1.8 T5-3); `prompt/tools/README.md` no longer says `npm run deploy` is `now-sdk install` with no `-a` (v1.8 T5-2).

## Hand fixes
None.

## Prompt problems found

| # | Problem | Section | Run |
|---|---|---|---|
| T5-1 | Still open: alias (A8) given but A9 (global `now-sdk`) not; the answer took A9 = no and gave list URLs first. Both forms work. | 15.1.1 (A8, A9), 14.1 | T5/A |
| T5-2 | Still open: no pattern row for a static card (Container with padding and border); the Container id has many names (Container, Single column, Grid ...). Both generators said this. | 2.4, 5.1, 13.2 (P05), H.3 | both |
| T5-3 | Still open: node `styles` on a responsive page: `default` only works (proved again); the text says "plus `queries`" and reads as if `queries` were needed. | 2.3, 2.4, LAY-001!, LAY-004! | both |
| T5-4 | Still open: template `README.md` in a path C project shows `now-sdk` with no `-a` and `<x_scope>`. Help file; note only. | tools, CHK-017 | T5/C |
| T5-5 | `verify_readback.py` writes absolute read-back paths of the folder it runs in; the answer says "this folder", and `npx` must run in `project/`. Worked when run in `project/`. Wording only. | 14.4 | T5/C |
| T5-6 | Section 0.3 line 298 says "Still open after version 1.8" and lists the STATE-006! modal clear as open, while v1.9 makes STATE-006! a critical rule. Text only. | 0.3 | T5/A |
| T5-7 | Path A generator (gen-notes 6): Section 14.1 has no pre-flight step; the answer made its own "Step 0". It worked. | 14.1, 0.2, 15 | T5/A |
| T5-8 | Path C generator (gen-notes 1): the FLU-043 `_<n>` re-check reads as if it applies to an unshortened `_2` scope, which would always find the taken original. Not hit here (scope free). | 14.2, 15.3, FLU-043 | T5/C |

Answer to the path C generator's question (gen-notes 8): `sys_metadata` with `sys_scope=<app sys_id>` gave exactly 12 rows (2 `sys_module` + 10), the same as the files in `dist/app/update/`. The `sys_app` row itself is not counted.

## New platform facts
None new. Confirmed again: content-width cards in a flex row with no item `flex` (LAY-016); `default`-only node styles work on a responsive page; the `max-width: 640` / `macroponent` query switches at exactly 640 px of page area (660 px row, 640 px column); path C editor banner text; the same `uibm-h5` path in Global (`/now/`) and in an `x_` scope (`/x/906694/`) does not clash. Both editors showed the "Did you know? You can tailor for different form factors" popover (not clicked).

## Records left on the instance
T5/A: 10 rows, retrieved set `71dd9e90aa19e0d97fa14b6d4b8e1c93`, local set `1d3ea7b2837c9b10d6401665eeaad3c1`. T5/C: app `fa41a41128162b871a28f8b3b69af975` "UIBM H5 Fluent" (12 rows), rollback context `fb4eabb2837c9b10d6401665eeaad349`. No incident read or changed. Current application and update set not changed (Global / Default [Global]). My Chrome tab is closed. `T5/C/project/node_modules` deleted (no other `node_modules` under T5).
