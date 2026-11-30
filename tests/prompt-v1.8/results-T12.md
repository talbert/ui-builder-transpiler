# Prompt v1.8 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 14:31 to 14:45 Denver. Path A: upload (`/upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit (about 14:32 to 14:34). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3, 14:35). Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on path A, `--alias pdi` on path C) and a `sys_metadata` read of `sys_scope` / `sys_package`. Every `now-sdk` command ran with `-a pdi`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (no banner) | not run | later | **PASS** | `/now/uibm-j12g/home` |
| T12/A-named | all match (app 0.0.1, source `global`); no rebuild | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-j12b/home` |
| T12/A-scoped | all match (app 0.0.1, company code 906694); no rebuild | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-j12a/home` |
| T12/C | all match (scope and name free) | PASS (build + install clean, no Duplicate entry, no delete folder, 13 `sys_metadata` rows as predicted) | PASS (clean, 1 note V02 as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM J12 Fluent.", "Edit in original scope", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-j12/home` |

R on all four: heading "Scope test J12" (H1) and a button ("Show message" on A-global, "Say hello" on the other three; the request gives no label). Two clicks show one info message "Hello" (`now-alert` status `info`, icon `circle-info-outline`, dismiss button, top centre at x 470, y 68, width 573). No console error on any page. (Checked in shadow DOM with `getBoundingClientRect`.)

Both apps were confirmed before the imports (`now-sdk query sys_app -a pdi` at 14:31; imports at about 14:33 and 14:34): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: A-global `global`; A-named `e50fc91ae89342c9bb1e4b6cf36f6751`; A-scoped `6388e0404f5e45199962da3ba184869c`; C the new app `e5a20ee5a9b218826fc3f32f724c4325` (`x_906694_uibm_j12`). All rows of each run have the same `sys_scope` and `sys_package`. Each local update set carries the right application.

Manifest names: each A answer names the file the tool printed (`uibm_j12_global.manifest.json`, `uibm_j12_named.manifest.json`, `uibm_j12_scoped.manifest.json`); the files are in the folders. A-named and A-scoped quote the `manifest:` line; A-global names the file but quotes only the `wrote` line (minor).

Saved command files: all four runs saved a `now-sdk` command file (A-global `readback_commands.txt`, A-named `readback_commands_global.sh`, A-scoped `readback_cmds.txt`, C `readback_commands.sh`), each with `-a pdi` on all 10 `now-sdk` lines. No placeholder, no invented alias. The three `readback_urls.txt` files use the real host `dev435256.service-now.com`.

Session state: admin's current application (`global`) and update set (`0f069bb0...`) were the same before and after. Own Chrome tabs only; the tab group of the shared browser changed twice during the run, so two early tabs left my group before I could close them (an upload.do tab and a retrieved-set tab); the last tab was closed. `node_modules` under the T12 runs deleted.

## Comparison with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same; better on files: real host in URLs, own `-a pdi` command file (v1.7 had none) |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, planned rebuild | PASS, 0, no rebuild | PASS, 0, no rebuild | same as v1.7; real host in URLs |
| A-scoped | PASS, 1 mismatch (1.0.0) | not run | PASS, same mismatch | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | same; real host in URLs, own command file |
| C | PASS (row count missed 2 `sys_module`) | not run | PASS (13) | PASS | PASS | PASS (invented alias) | PASS (13) | PASS (13) | PASS (13) | same; own command file (v1.7 had none) |

No regression against v1.0 to v1.7. The v1.7 problem "no question for the instance host on path A" is fixed: all A answers use `dev435256.service-now.com`.

## Hand fixes
None.

## Prompt problems found
None caused a failure. Tester points first, then the generators' `gen-notes.md` (read after the results above):
- **FLU-043 `_2` shortening loses identity** (6.1, 14.2, 15.3) (C): the scope-taken branch proposes `x_906694_uibm_j1_2` (cut "j12" to "j1"). In this test set that reads as a T1 rename scope and could clash with it. Suggest: cut from a part that does not end the user's number, or tell the user to choose a first scope of 16 characters or less. Generator C notes the same.
- **A9 default stated two ways** (15.1.1 A9 vs 14.1, CHK-017): the cell starts with "Yes (the easier way)" and then calls URLs the default when A9 has no answer. With A8 answered (`pdi`) and A9 not, all three A generators gave both forms. One sentence would settle it.
- **No default button label** (15.1.3 P6, P13, H.3): two labels in four runs again; all four generators note it.
- **No path A + `x_` change table** (A.1.1, 10.1) (A-scoped), and ACL prefix named as "vendor part of the scope" in 10.1 / ACC-001! but "company code" in A.1.1, P82, U10 (A-scoped). They agree here (906694).
- **"Best value" for an unknown app version** (The default, 1.2, CHK-002!) and `sys_app.source` default for a named global app (8.3 vs ID-019) are not named (A-named, A-scoped). 0.0.1 and `global` were right.
- **No rule for a taken path** (0.2, 15.3, ID-006!) (C): the scope has an exact rename rule, the path has only "choose another path with the user".
- **Tool path in the 14.2 code block** is `prompt/tools/...` though commands run from the project folder (C). The C answer wrote the right relative path.
- **Read index size claim "about 800 KB"** looks stale (A-global, A-scoped, C).
- Smaller: list URL encoding of spaces (A-global, A-scoped); `verify_readback.py` header line still says `--urls <instance URL>` (C); A-scoped's check 3 uses relative paths with no "run from this folder" line (tester); template A.1 data resource removal not said plainly (A-global); P22 vs EVT-014 order (A-global, C).

## The answers' untested points, and what happened
- App version 0.0.1 and `sys_app.source` (`global`, `x_906694_uibm_a`): both matched; rows read back as written; no rebuild.
- Company code 906694 for `x.906694.uibm-j12a.*` (A-scoped) and `x.906694.uibm-j12.*` (C): matched; pages open.
- `itil` base-system sys_id on path A: matched.
- One banner on a second click (same notification `id`): confirmed on all four.
- Scope banner in the editor for A-named, A-scoped and C, with Save off: shown, as predicted. A-global: no banner.
- Fluent role row under `Acl()`'s own id (`381f62cd...`, V02) and 13 rows with 2 `sys_module`: confirmed.
- Access by non-admin users: for the final N step.

## New platform facts
None. All results repeat earlier T12 findings.

## Records left on the instance
A-global: retrieved set `8abb63ae3093dc7c798f53a2f854dc31`, local set `c01027f683b89b10d6401665eeaad385`, 11 rows. A-named: `a93319e20f4000f661c40c3b9dfd4521` / `b95067fa83b89b10d6401665eeaad39c`, 11 rows. A-scoped: `bef3a213078627d14f56c39dd14b1199` / `6980a77e83b89b10d6401665eeaad30f`, 11 rows. C: app `e5a20ee5a9b218826fc3f32f724c4325` (`x_906694_uibm_j12`, 13 rows), rollback context `6690ab7e83b89b10d6401665eeaad3bd`. No incident was read or changed.
