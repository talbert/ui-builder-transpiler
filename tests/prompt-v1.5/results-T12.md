# Prompt v1.5 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 10:12 to 10:22 Denver. Path A: upload (`/upload.do?...&sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3). Q by `prompt/tools/verify_readback.py` and a `sys_metadata` read of `sys_scope` / `sys_package`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (no banner) | not run | later | **PASS** | `/now/uibm-y12g/home` |
| T12/A-named | all match (app exists, 0.0.1, source `global`) | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-y12b/home` |
| T12/A-scoped | all match (app exists, 0.0.1, source `x_906694_uibm_a`, company code 906694) | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-y12a/home` |
| T12/C | all match (scope and name free) | PASS (build + install clean, no Duplicate entry, no delete folder) | PASS (clean, 1 note V02 as predicted; 13 `sys_metadata` rows as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM Y12 Fluent.", "Edit in original scope", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-y12/home` |

R on all four: heading "Scope test Y12" and a button ("Say hello" on A-global and A-scoped, "Show message" on A-named, "Say Hello" on C; the request gives no label). A click shows the info message "Hello" (light blue banner, info icon, dismiss X, top centre). A second click while it shows still gives one banner, on all four. No console error.

Both named apps were confirmed before the imports (`now-sdk query sys_app -a pdi`, 10:12 and again 10:14 just before the A-named and A-scoped imports): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: A-global `global`; A-named `e50fc91ae89342c9bb1e4b6cf36f6751`; A-scoped `6388e0404f5e45199962da3ba184869c`; C the new app `4b335a2cddd63350b9a4e0f1f68869dd` (`x_906694_uibm_y12`). The app config, page and ACL of each run have the same `sys_scope` and `sys_package`. Each local update set carries the right application.

Manifest names: each A answer names the file the tool printed (`uibm_y12_global.manifest.json`, `uibm_y12_named.manifest.json`, `uibm_y12_scoped.manifest.json`, the same as the `manifest:` lines in gen-notes and the files in the folders). The v1.4 slip in A-scoped (`...xml.manifest.json`) is gone.

Saved command files: no literal `<alias>`. A runs use `pdi` (a real alias here). C uses `pdi-y12`, an alias the answer made up (not configured here); the tester used `-a pdi`, as the answer tells the user to do.

Session state: the current application (Global) and update set (Default [Global]) were the same before and after. One own Chrome tab, closed at the end.

## Comparison with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Verdict |
|---|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 mismatches | PASS, 0 | PASS, 0 | PASS, 0 | same |
| A-scoped | PASS, 1 mismatch (version 1.0.0) | not run | PASS, same mismatch (rebuilt) | PASS, 0 | PASS, 0 (manifest name slip) | PASS, 0, manifest name right | same (small text gain) |
| C | PASS (row count missed 2 `sys_module`) | not run | PASS (13 predicted) | PASS | PASS | PASS (13 predicted) | same |

No regression against v1.0 to v1.4.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. Points (tester, then generators' `gen-notes.md`, read after the results above):
- **Alias with no source** (Section 14 intro, CHK-017, 14.3, 15.1): all four generators say the facts name no alias, yet CHK-017 forbids a placeholder and 15.1 has no question for it. Three wrote `pdi`, C invented `pdi-y12`. Add an ask-first alias question (path A: or none, then `--urls`) with a default.
- **No default button label** (15.1.3 P6, P13, H.3): three different labels in four runs. Same as v1.3 and v1.4.
- **No named "best value" for an existing app's version** (The default, 1.2, CHK-002!, 15.3): both took 0.0.1; it matched. Same as v1.4.
- **`sys_app.source` for a named global app has no default and no rebuild line** (8.3, 10.1, ID-007!, ID-019) (A-named). `unique_name` prefix has three wordings for an `x_` app (8.3, 15.3, EXP-021, A.1) (A-scoped). Not hit here.
- **Message form** (P22, EVT-014, EVT-020, F.1): no printed tested `api.emit` script; no 15.3 query for the `ADD_NOTIFICATIONS` event id, so the translatable `EVENT` form is never reachable (A-global, C).
- **Pre-flight list lacks "route ACL name free"** (0.2, 15.3) (A-global added it itself).
- Heading `level` "1": H.3 / PJ-022 (do not write defaults) vs A.1/A.2 (write it) (C).
- `sys_domain_path` on path C: A.1 vs A.2 differ (C).
- 15.3 "scope taken" text can be read as "change the `x.` ACL name too"; it does not name `unique_name` (C).
- READ INDEX "do not read it whole" vs harness; "Scopes" row misses 8.3 (all).
- `prompt/tools/README.md` line 3 still says version 1.4 (all).
- Small answer slip (C): `ids.txt` lists `acl_role 93064c88...`, but `Acl()` makes the row under `1cfd31f6...` (the answer text says so correctly).

## The answers' untested points, and what happened
- `application_version` 0.0.1 and `unique_name` source (`global.`, `x_906694_uibm_a.`): matched; read back as written.
- `itil` base-system sys_id on path A: matched.
- One banner on a second click (same notification `id`): confirmed on all four.
- Scope banner in the editor for A-named and A-scoped: shown, as predicted.
- Fluent role row replaced by the target's `itil` (V02, FLU-042) and 13 rows with 2 `sys_module`: confirmed.
- Button with no `variant` on path C is `secondary` (outlined): confirmed.
- Access by non-admin users: for the final N step.

## New platform facts (proved here)
None new. This run confirms again: `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', ...)` works in all four scope cases, and the same notification `id` gives one banner.

## Records left on the instance
- A-global: 11 rows, retrieved set `f0dec87943b2e5efae7e29619474de23`, local set `cbf4623a83bc5b10d6401665eeaad307`.
- A-named: 11 rows in app `e50fc91a...`, retrieved set `d8b55f46bf1f79656b514b2b6c2c9430`, local set `cb35227a83bc5b10d6401665eeaad3a7`.
- A-scoped: 11 rows in app `6388e040...`, retrieved set `eda87c55410ef33a11aa6bdfb7cb94b0`, local set `e175eeba83bc5b10d6401665eeaad3e5`.
- C: app `4b335a2cddd63350b9a4e0f1f68869dd` (13 rows), rollback context `03942e3683bc5b10d6401665eeaad350`.
No incident was changed (the pages read and write no table). `node_modules` under the T12 runs was deleted after the runs.
