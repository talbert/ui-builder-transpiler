# Prompt v1.9 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 15:43 to 15:52 Denver. Path A: upload (`/upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit (15:44 to 15:46). Path C: `npm install`, step 0, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3, 15:46). Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on path A, `--alias pdi` on path C) and a `sys_metadata` read of `sys_scope` / `sys_package`. Every `now-sdk` command ran with `-a pdi`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (no banner) | not run | later | **PASS** | https://dev435256.service-now.com/now/uibm-h12g/home |
| T12/A-named | all match (app 0.0.1, source `global`); no rebuild | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | https://dev435256.service-now.com/now/uibm-h12b/home |
| T12/A-scoped | all match (app 0.0.1, company code 906694); no rebuild | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | https://dev435256.service-now.com/x/906694/uibm-h12a/home |
| T12/C | all match (scope and name free) | PASS (build + install clean, no Duplicate entry, no delete folder, 13 `sys_metadata` rows as predicted) | PASS (clean, 1 note V02 as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM H12 Fluent.", "Edit in original scope", Save disabled) | not run (path C) | later | **PASS** | https://dev435256.service-now.com/x/906694/uibm-h12/home |

R on all four: heading "Scope test H12" (H1) and a button ("Show message" on A-global and C, "Say hello" on A-named and A-scoped; the request gives no label). Two clicks show one info message "Hello" (`now-alert` status `info`, icon `circle-info-outline`, dismiss button, top centre at x 470, y 68, width 573). No console error on any page. (Checked in shadow DOM with `getBoundingClientRect` and screenshots.)

Both apps were confirmed before the imports (`now-sdk query sys_app -a pdi` at 15:43; imports at 15:44 to 15:46): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: A-global `global`; A-named `e50fc91ae89342c9bb1e4b6cf36f6751`; A-scoped `6388e0404f5e45199962da3ba184869c`; C the new app `efbf318097ba4778204d7a0cc7383d67` (`x_906694_uibm_h12`). All rows of each run have the same `sys_scope` and `sys_package`. Each local update set carries the right application.

Manifest names: each A answer names the file the tool printed (`uibm_h12_global.manifest.json`, `uibm_h12_named.manifest.json`, `uibm_h12_scoped.manifest.json`); the files are in the folders. A-global quotes the `manifest:` line; A-named and A-scoped name the file and say it comes from the `manifest:` line, without quoting it (minor; the reverse of v1.8).

Saved command files: A-global `verify_global.txt` and A-scoped `readback_global.txt` hold `-a pdi` on all 10 `now-sdk` lines. A-named and C saved no command file (their generators say the session refused the `--global` / `--alias` run of `verify_readback.py`); every `now-sdk` line inside their `answer.md` has `-a pdi`. No placeholder, no invented alias. The URL files use the real host.

Session state: admin's current application (`global`) and update set (`0f069bb0...`) were the same before and after. I used one own Chrome tab and closed it. `node_modules` under the T12 runs deleted.

## Comparison with v1.0 to v1.8

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, planned rebuild | PASS, 0, no rebuild | PASS, 0, no rebuild | PASS, 0, no rebuild | same; no saved command file this time (v1.8 had one), not a failure |
| A-scoped | PASS, 1 mismatch (1.0.0) | not run | PASS, same mismatch | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | same |
| C | PASS (row count missed 2 `sys_module`) | not run | PASS (13) | PASS | PASS | PASS (invented alias) | PASS (13) | PASS (13) | PASS (13) | PASS (13) | same; better on the scope-taken branch (`x_906694_uib_h12_2` keeps "h12"; v1.8 cut to `uibm_j1_2`); no saved command file (v1.8 had one) |

No regression against v1.0 to v1.8. The v1.8 point "FLU-043 `_2` shortening loses identity" is fixed in the C answer (it cuts the first word `uibm` to `uib`, not the number).

## Hand fixes
None.

## Prompt problems found
None caused a failure. Tester points first, then the generators' `gen-notes.md` (read after the results above):
- **No default button label** (15.1.3 P6, H.3): two labels in four runs again ("Show message", "Say hello"); all four generators note it. Open since v1.0.
- **"Best value" for an unknown app version and `sys_app.source`** (The default, 1.2, CHK-002!, 8.3, ID-019) (A-named, A-scoped): 0.0.1 and `global` were right again, but the prompt gives no default and no `sed` line for `source`. A-named wrote its own.
- **No path A + `x_` (or named global) change table** (A.1.1, 8.3, 10.1) (A-scoped). Same as v1.8.
- **Company code read for an existing `x_` app** (A3 15.1, 10.2, ACC-001!) (A-scoped): required or only informative is not clear.
- **App name equal to the experience title** (FLU-043, 0.2, 14.2, 15.3) (C): the rename rule forbids it; the first name is not covered.
- **No hand fallback when `verify_readback.py` cannot run in the generator's session** (14.4, CHK-017, 15.4) (C, A-named): both left out a saved command file. The user loses nothing (the tool line is given), but the outputs differ.
- **`sys_module` rows are `sys_metadata` rows** (14.4) (C): say it next to the count 13.
- **Read index vs size** (header): all four generators read by the index; the core is still long.
- **Tool text** (tools): `verify_readback.py --urls` header still says "Read-back commands (run them ...)"; its last line cites CHK-002! where 14.3 and 16 name CHK-001! for the path A log; the by-ACL role read has no `-f` (A-global, A-scoped).
- Smaller: 10.2 vs 0.3 on the access proof for a named global app (A-named); path check across URL roots when `sys_scope` is an app sys_id (A-scoped, 15.3, ID-006!); ACC-014! tag "(paths C)" (A-scoped); no experience clean-up rule (A-named); A-scoped "Built with" block uses a repository-root tool path while the rebuild block uses a relative one (tester).

## The answers' untested points, and what happened
- App version 0.0.1 and `sys_app.source` (`global`, `x_906694_uibm_a`): both matched; rows read back as written; no rebuild.
- Company code 906694 for `x.906694.uibm-h12a.*` (A-scoped) and `x.906694.uibm-h12.*` (C): matched; pages open.
- `itil` base-system sys_id on path A: matched.
- One banner on a second click (same notification `id`): confirmed on all four.
- Scope banner in the editor for A-named, A-scoped and C, with Save off: shown ("Different application scope ... Edit in original scope"). A-global: no banner.
- C: 13 rows with 2 `sys_module` from a build the generator deleted; Fluent role row under `Acl()`'s own id (V02): confirmed.
- Access by non-admin users: for the final N step.

## New platform facts
None. All results repeat earlier T12 findings.

## Records left on the instance
A-global: retrieved set `b1c696b5dc70cd509fa55b157b702626`, local set `2180fbf283bc9b10d6401665eeaad306`, 11 rows. A-named: `94ee5e97f502926bd708a66d76edd651` / `d9a0b33683bc9b10d6401665eeaad380`, 11 rows. A-scoped: `f4e8bcb6423cd124206b8e972cf77516` / `7fb07b3683bc9b10d6401665eeaad352`, 11 rows. C: app `efbf318097ba4778204d7a0cc7383d67` (`x_906694_uibm_h12`, 13 rows), rollback context `19e0f77683bc9b10d6401665eeaad331`. No incident was read or changed.
