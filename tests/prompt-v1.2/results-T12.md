# Prompt v1.2 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 19:30 to 19:41 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py` and a `sys_metadata` read of `sys_scope` / `sys_package`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS (Roles `itil`) | not run | later | **PASS** | `/now/uibm-v12g/home` |
| T12/A-named | all match (app exists, `source` `global`, version 0.0.1) | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (read-only, "Edit in original scope"; Roles `itil`) | not run | later | **PASS** | `/now/uibm-v12b/home` |
| T12/A-scoped | 1 mismatch: app version 0.0.1, answer default 1.0.0; rebuilt with the answer's own command | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (read-only; Roles "No roles found", as predicted) | not run | later | **PASS** | `/x/906694/uibm-v12a/home` |
| T12/C | all match | PASS (build + install clean, no Duplicate entry) | PASS (clean, 1 note V02 as predicted; 13 `sys_metadata` rows as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM V12 Fluent."; Roles "No roles found") | not run | later | **PASS** | `/x/906694/uibm-v12/home` |

R on all four: heading "Scope test V12" and a button "Show message"; a click shows the info message "Hello" (light blue banner, info icon, dismiss X). No console error. The model chose the button label "Show message" (v1.0 chose "Say hello"); the request gives no label.
Both named apps were confirmed to exist before the import (`now-sdk query sys_app -a pdi`).

## Comparison with v1.0 and v1.1

v1.1 did not rerun T12, so the only earlier result is v1.0 (`tests/prompt-v1/RESULTS.md`: all four PASS).

| Run | v1.0 | v1.1 | v1.2 | Verdict |
|---|---|---|---|---|
| A-global | PASS | not run | PASS | same |
| A-named | PASS, but 2 pre-flight mismatches (version 1.0.0 vs 0.0.1; `unique_name` prefix = app sys_id, not `sys_app.source`) | not run | PASS, 0 mismatches (version left empty; prefix `global.`) | **better** |
| A-scoped | PASS, 1 pre-flight mismatch (version) | not run | PASS, same 1 mismatch (version) | same (the v1.0 version finding is still open for `x_` apps) |
| C | PASS (row count rule missed 2 `sys_module` rows) | not run | PASS (answer predicts 13 rows, correct) | same status, answer better |

Also better than v1.0: the editor URLs in all four answers use the route sys_id (v1.1 finding T4-2), and all opened the editor directly. No regression.

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Run |
|---|---|---|---|
| T12-1 | `application_version` for an existing `x_` app: the prompt lists `--scope-version` as needed for an `x_` app but gives no rule when the version is not known at generation time. The A-scoped model wrote `1.0.0` (the app is 0.0.1), so its own pre-flight failed and the user had to rebuild. The A-named model left it empty, and that imported clean. Suggest one rule for every app: leave `application_version` empty unless the version is known (and say whether a wrong value is harmless in an `x_` scope; still not tested). Same as v1.0 problem 1, now only for `x_` apps. | 1.2 (set element, conflict C5), CHK-002!, 15.3, scope options of `to_update_set.py` | A-scoped |

## The answers' untested points, and what happened

- `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', {items:[...]})` from a page client script works in all four scopes: Global, named global app, `x_` app by update set, and Fluent `x_` app. (The A-scoped answer said this was not shown in an `x_` scope.)
- `status` `info` with `icon` `circle-info-outline`: a light blue banner with an info icon and a dismiss X, at the top centre of the page.
- A second click while the first message still shows (same notification `id`): still one banner, no stack (tested on A-global).
- `application_version` empty in the set element of a named global app: import, preview, commit clean.
- `sys_app.source` = `global` as the `unique_name` prefix in the named global app: matched the target.

## New platform facts (proved here)
1. The page notification event `NOW_UXF_PAGE#ADD_NOTIFICATIONS`, emitted by `api.emit` from a page client script, works the same in an `x_` scope (update set and Fluent) as in Global.
2. Notification `status` `info` shows as a light blue banner with an info icon and a dismiss X.
3. Emitting a notification again with the same `id` while it still shows does not add a second banner.

## Records left on the instance
A-global: 11 rows, retrieved set `ed5899d915d70afba80ee14712f26f98`, local set `5c5b1f2e83701b10d6401665eeaad344`. A-named: 11 rows in app `e50fc91ae89342c9bb1e4b6cf36f6751`, retrieved set `6395eb6e617286e82d9a445ab94d3d84`, local set `607bdb6e83701b10d6401665eeaad337`. A-scoped: 11 rows in app `6388e0404f5e45199962da3ba184869c`, retrieved set `df052085a6d5e516da8b5168d01305fa`, local set `ae9b13ee83701b10d6401665eeaad39c`. C: app `7d54c3daadb15bf97919dfdd2a2fc5e8` (13 rows), rollback context `31fadbea83701b10d6401665eeaad332`. No incident was read or changed.

The session's current application (Global) and update set (Default [Global]) were read before and after and did not change. The tester opened one own tab and closed it, and did not impersonate or sign out.
