# Prompt v1.7 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:26 to 13:34 Denver. Path A: upload (`/upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit (13:28 to 13:29). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3, 13:27). Q by `prompt/tools/verify_readback.py` (`--global --alias pdi` on path A, `--alias pdi` on path C) and a `sys_metadata` read of `sys_scope` / `sys_package`. Every `now-sdk` command ran with `-a pdi`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (no banner) | not run | later | **PASS** | `/now/uibm-n12g/home` |
| T12/A-named | all match (app 0.0.1, source `global`); no rebuild | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-n12b/home` |
| T12/A-scoped | all match (app 0.0.1, source `x_906694_uibm_a`, company code 906694); no rebuild | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-n12a/home` |
| T12/C | all match (scope and name free) | PASS (build + install clean, no Duplicate entry, no delete folder, 13 `sys_metadata` rows as predicted) | PASS (clean, 1 note V02 as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM N12 Fluent.", "Edit in original scope", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-n12/home` |

R on all four: heading "Scope test N12" and a button ("Show message" on A-global, "Say hello" on the other three; the request gives no label). A click shows the info message "Hello" (light blue banner, info icon, dismiss X, top centre). Two quick clicks still give one banner on all four. No console error on any page.

Both named apps were confirmed before the imports (`now-sdk query sys_app -a pdi` at 13:26; imports at 13:28 to 13:29): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: A-global `global`; A-named `e50fc91ae89342c9bb1e4b6cf36f6751`; A-scoped `6388e0404f5e45199962da3ba184869c`; C the new app `09822e27cba0328c63ed5ef46ea8ed3e` (`x_906694_uibm_n12`). All rows of each run have the same `sys_scope` and `sys_package`. Each local update set carries the right application.

Manifest names: each A answer names the file the tool printed (`uibm_n12_global.manifest.json`, `uibm_n12_named.manifest.json`, `uibm_n12_scoped.manifest.json`); the files are in the folders.

Saved command files: A-named `readback_global_cmds.txt` has `-a pdi` on all 10 `now-sdk` lines; `readback_urls.txt` has none. No placeholder alias, no invented alias. A-global, A-scoped and C saved no command file of their own (the A-global and C generators could not run `verify_readback.py`; see below). The answers' text uses `-a pdi` everywhere (C's `build` has no `-a`, which is right). The tester's own `readback-cmds.txt` files (printed by the tool) have `-a pdi` on every line.

Session state: admin's current application (`global`) and update set (`0f069bb0...`) were the same before and after. One own Chrome tab, closed at the end. `node_modules` under the T12 runs deleted.

## Comparison with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | PASS | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, planned rebuild (empty version) | PASS, 0 mismatches, no rebuild (version 0.0.1 written) | better than v1.6 (back to the v1.2 to v1.5 level) |
| A-scoped | PASS, 1 mismatch (1.0.0) | not run | PASS, same mismatch | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | same |
| C | PASS (row count missed 2 `sys_module`) | not run | PASS (13) | PASS | PASS | PASS (invented alias) | PASS (alias `pdi`, 13) | PASS (alias `pdi`, 13) | same |

No regression against v1.0 to v1.6.

## Hand fixes
None.

## Prompt problems found
None caused a failure. Tester points first, then the generators' `gen-notes.md` (read after the results above):
- **No question for the instance host name on path A** (14.1, 14.3, 14.5, 15.1 A8/A9, 15.3) (A-global, A-named, A-scoped). Since v1.7 the path A default is list URLs, so every URL carries `<instance>` or `<your-instance>`. `verify_readback.py --urls` takes a placeholder host with exit 0. Add a question (or one rule "write `<instance>`, the user replaces it") and let the tool flag a placeholder host like V11.
- **`verify_readback.py --urls` output** (14.1, CHK-001!) (A-named): the saved URL file also has the lines "# Read-back commands (run them; ...)" and `mkdir -p ...`; harmless, but odd in a list of URLs.
- **Alias given, A9 unknown** (15.1 A8/A9): three generators did not know whether a given alias means a global `now-sdk`; all chose URLs first and gave the `now-sdk ... -a pdi` form as the other way. One sentence would settle it.
- **No default button label** (15.1.3 P6, P13, H.3): two labels in four runs again; all four generators note it.
- **`sys_app.source` of a named global app has no rebuild line**, and the named-global scope option line leaves out `--scope-version` (8.3, 15.3, "The default", tools README) (A-named). This time the generator wrote 0.0.1 and `global` and made rebuild a conditional step, which was right.
- **No path A + `x_` change table** (A.1.1, 10.1) (A-scoped): A.1.1 is for path C; the generator had to split scope changes from path changes itself. It got them right.
- **FLU-043 `_2` overflow** (6.1, 14.2, 15.3) (C): `x_906694_uibm_n12_2` is 19 characters; the rule does not say which characters to drop. The answer proposed `x_906694_uibmn12_2`. Not needed here (scope free).
- **Step 0 order vs the generator's own build** (14.2, 15.4) (C): the generator must run `new-scope-id` to build, so step 0 can only run after it. Say that a fresh `scopeId` stays valid after a rename.
- **`verify_readback.py` blocked in two generator sessions** (14.4, CHK-017) (A-global for `--global`, C): the permission check refused it. Not a prompt fault; the prompt has no fallback text for it.
- Smaller: no pre-flight for a leftover route ACL name (0.2, 15.3) (A-global); no naming rule for the P22 item `id` or the client script name (3.6, 8.3, EVT-020); the read index does not point to P22 for a message page (C).

## The answers' untested points, and what happened
- App version 0.0.1 and `sys_app.source` (`global`, `x_906694_uibm_a`) as best values: both matched; rows read back as written; no rebuild.
- Company code 906694 for the `x.906694.uibm-n12a.*` ACL name (A-scoped): matched; page opens.
- `itil` base-system sys_id on path A: matched.
- One banner on a second click (same notification `id`): confirmed on all four.
- Scope banner in the editor for A-named, A-scoped and C: shown, as predicted. A-global: no banner.
- Fluent role row under `Acl()`'s own id (`f05e0d2c...`, V02) and 13 rows with 2 `sys_module`: confirmed.
- Access by non-admin users: for the final N step.

## New platform facts (proved here)
None new.

## Records left on the instance
- A-global: 11 rows, retrieved set `e1075836defee54c4e412a56fdd2007d`, local set `d541d33283f49b10d6401665eeaad3f9`.
- A-named: 11 rows in app `e50fc91a...`, retrieved set `ba0887a62fe501704c15ce0fb106a5ad`, local set `f561db3283f49b10d6401665eeaad379`.
- A-scoped: 11 rows in app `6388e040...`, retrieved set `9793b9c53228df747a3627e4876aaf2f`, local set `7981937283f49b10d6401665eeaad339`.
- C: app `09822e27cba0328c63ed5ef46ea8ed3e` (13 rows), rollback context `7001db7e83b49b10d6401665eeaad399`.
No incident was changed (the pages read and write no table).
