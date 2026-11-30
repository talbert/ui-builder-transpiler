# Prompt v1.6 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 11:49 to 11:58 Denver. Path A: upload (`/upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3). Q by `prompt/tools/verify_readback.py` and a `sys_metadata` read of `sys_scope` / `sys_package`. Every `now-sdk` command ran with `-a pdi`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (no banner) | not run | later | **PASS** | `/now/uibm-m12g/home` |
| T12/A-named | app exists (0.0.1, source `global`); the answer's rule "any version: rebuild" was followed (`--scope-version 0.0.1`) | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-m12b/home` |
| T12/A-scoped | all match (app exists, 0.0.1, source `x_906694_uibm_a`, company code 906694) | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-m12a/home` |
| T12/C | all match (scope and name free) | PASS (build + install clean, no Duplicate entry, no delete folder, 13 `sys_metadata` rows as predicted) | PASS (clean, 1 note V02 as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM M12 Fluent.", "Edit in original scope", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-m12/home` |

R on all four: heading "Scope test M12" and a button ("Say hello" on A-global (primary) and A-scoped, "Show message" on A-named and C; the request gives no label). A click shows the info message "Hello" (light blue banner, info icon, dismiss X, top centre). On A-global a second click while it shows still gives one banner. No console error on any page.

Both named apps were confirmed before the imports (`now-sdk query sys_app -a pdi` at 11:49, the imports at 11:51 to 11:52): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: A-global `global`; A-named `e50fc91ae89342c9bb1e4b6cf36f6751`; A-scoped `6388e0404f5e45199962da3ba184869c`; C the new app `e6e85597801f7184fb1b9a8983376ee8` (`x_906694_uibm_m12`). Registry, app config, page, ACL and ACL role row of each run have the same `sys_scope` and `sys_package`. Each local update set carries the right application.

Manifest names: each A answer names the file the tool printed (`uibm_m12_global.manifest.json` with its full path, `uibm_m12_named.manifest.json`, `uibm_m12_scoped.manifest.json`); these files are in the folders.

Saved command files: `A-named/verify_commands.txt` and `C/readback-commands.txt` have `-a pdi` on every `now-sdk` line; no placeholder, no invented alias. A-global and A-scoped saved no command file (their generators could not run `verify_readback.py`, see below). The answers' text also uses `-a pdi` everywhere (C's `build` has no `-a`, which is right for build).

Session state: the current application (Global) and update set (Default [Global]) were the same before and after. One own Chrome tab, closed at the end. `node_modules` under the T12 runs deleted.

## Comparison with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Verdict |
|---|---|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 | PASS, 0 mismatches but a planned rebuild (empty version in the file) | same status; one more user step than v1.2 to v1.5 (small step back, not a regression of a letter) |
| A-scoped | PASS, 1 mismatch (version 1.0.0) | not run | PASS, same mismatch (rebuilt) | PASS, 0 | PASS, 0 (manifest slip) | PASS, 0 | PASS, 0 | same |
| C | PASS (row count missed 2 `sys_module`) | not run | PASS (13 predicted) | PASS | PASS | PASS (invented alias `pdi-y12`) | PASS (alias `pdi`, 13 predicted) | same; better on the alias |

No regression against v1.0 to v1.5.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Tester points first, then the generators' `gen-notes.md` (read after the results above):
- **Best value for an existing app's version** ("The default" scope paragraph, 1.2, CHK-002!, ENV-006, 15.3) (A-named). The A-named generator left `application_version` empty and made the rebuild an always-step; the A-scoped generator wrote 0.0.1 and needed no rebuild. The prompt should say: write 0.0.1 (or the known value) and rebuild only on a mismatch.
- **`sys_app.source` for a named global app has no default and no rebuild line** (8.3, ID-019, 15.3) (A-named): same as v1.5.
- **No default button label** (15.1.3 P6, P13, H.3): two labels in four runs, all four generators note it.
- **`verify_readback.py` blocked in two generator sessions** (14.1, CHK-001!) (A-global, A-scoped): their permission check refused it; the answers gave the command for the user instead. It worked fine for the tester. Not a prompt fault, but those two answers saved no read-back command file.
- **`prompt/tools/README.md` line 3 still says version 1.4**, and its tool table shows `--alias <a>` as required (it is optional since v1.6) (A-global, A-named, A-scoped).
- `--check-commands` only checks the read-back file, not the commands in `answer.md` (14, CHK-017) (C).

## The answers' untested points, and what happened
- App version 0.0.1 and `unique_name` source (`global.`, `x_906694_uibm_a.`): matched; read back as written.
- Empty `application_version` for a named global app (ENV-006): not tested, because the answer itself says to rebuild with the read value.
- `itil` base-system sys_id on path A: matched.
- One banner on a second click (same notification `id`): confirmed on A-global.
- Scope banner in the editor for A-named, A-scoped and C: shown, as predicted.
- Fluent role row under `Acl()`'s own id (`55413887...`, V02) and 13 rows with 2 `sys_module`: confirmed.
- Button `primary` (A-global) is filled; default (`secondary`) is outlined: confirmed.
- Access by non-admin users: for the final N step.

## New platform facts (proved here)
None new. A small tester note on Chrome: on the retrieved update set form, the first click on the top-right button (Preview, then Commit) did not act; a second click did. Only a browser-tool quirk.

## Records left on the instance
- A-global: 11 rows, retrieved set `7098f185dc06ab78749a5de5700b67e3`, local set `f42bbaba83b09b10d6401665eeaad39a`.
- A-named: 11 rows in app `e50fc91a...`, retrieved set `b30f60e1c344e393ad3e87e616fe5254`, local set `204bb23e83b09b10d6401665eeaad3df`.
- A-scoped: 11 rows in app `6388e040...`, retrieved set `c947107c0a92489b13553492163a3a0d`, local set `4b5b3a7e83b09b10d6401665eeaad317`.
- C: app `e6e85597801f7184fb1b9a8983376ee8` (13 rows), rollback context `301b76ba83b09b10d6401665eeaad38a`.
No incident was changed (the pages read and write no table).
