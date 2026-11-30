# Prompt v1.3 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 00:39 to 00:48 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3). Q by `prompt/tools/verify_readback.py` and a `sys_metadata` read of `sys_scope` / `sys_package`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS | not run | later | **PASS** | `/now/uibm-w12g/home` |
| T12/A-named | all match (app exists, version 0.0.1, source `global`) | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-w12b/home` |
| T12/A-scoped | all match (app exists, version 0.0.1, source `x_906694_uibm_a`, company code 906694) | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-w12a/home` |
| T12/C | all match | PASS (build + install clean, no Duplicate entry, no delete folder) | PASS (clean, 1 note V02 as predicted; 13 `sys_metadata` rows as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM W12 Fluent.", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-w12/home` |

R on all four: heading "Scope test W12" and a button ("Show message" on A-global, "Say hello" on the other three; the request gives no label). A click shows the info message "Hello" (light blue banner, info icon, dismiss X, top centre). On A-global a second click while it shows still gives one banner. No console error on any page.

Both named apps were confirmed to exist before the imports (`now-sdk query sys_app -a pdi`, 00:39): "UIBM Scope Test B GlobalApp" (`global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, 0.0.1).

Q, right application: each experience landed in the application the request named. A-global: `global`. A-named: `e50fc91ae89342c9bb1e4b6cf36f6751`. A-scoped: `6388e0404f5e45199962da3ba184869c`. C: the new app `57df44aabeb07992d7603e19f6de94ce` (`x_906694_uibm_w12`). Each local update set also carries the right application.

## Comparison with v1.0, v1.1 and v1.2

v1.1 did not rerun T12.

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Verdict |
|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 mismatches (version empty) | PASS, 0 mismatches (version 0.0.1, matches the app) | same as v1.2 |
| A-scoped | PASS, 1 mismatch (version 1.0.0) | not run | PASS, same 1 mismatch (version 1.0.0; tester rebuilt with the answer's command) | PASS, **0 mismatches** (version 0.0.1, matches; no rebuild) | **better** (v1.2 problem T12-1 did not come back) |
| C | PASS (row count rule missed 2 `sys_module`) | not run | PASS (13 rows predicted) | PASS (13 rows predicted) | same |

No regression against v1.0, v1.1 or v1.2.

## Hand fixes
None.

## Prompt problems found (by the tester)
None new. The run found no fault in the output.

The generators' own notes (`gen-notes.md`, read after the results above) name points where the prompt leaves a guess. None of them caused a failure here, but they make the runs differ:
- No default for `application_version` of an existing app (A-named, A-scoped): both took `0.0.1` with a required pre-flight. It matched the instance. Sections: "The default" scope options, 1.2, CHK-002!, 15.3. `to_update_set.py --help` still shows `1.0.0` as its example.
- No default button label (P6, P13): runs chose "Show message" or "Say hello".
- `bundles` / screen `event_mappings` `""` versus `[]` for a new page (A.1 notes, EDT-004): the answers say `[]`; both forms run.

## The answers' untested points, and what happened
- `bundles` and screen `event_mappings` as `[]`: import clean, read back as written, editor opens with no repair prompt (A-global).
- `application_version` `0.0.1` in the set element for a named global app and for an `x_` app: matched; import clean.
- `unique_name` prefix from `sys_app.source` (`global.` and `x_906694_uibm_a.`): matched, read back as written.
- Fluent role row: the build's placeholder role id is replaced at install by the target's `itil` (V02 note, FLU-042).
- Fluent row count 13 (with 2 `sys_module`): correct.

## New platform facts (proved here)
None new. This run confirms the v1.2 facts again: `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', ...)` works in all four scope cases, and the same notification `id` gives one banner.

## Records left on the instance
A-global: 11 rows, retrieved set `9a38ab9e0ce78c7134ffde46c0888129`, local set `35d16472833c1b10d6401665eeaad359`. A-named: 11 rows in app `e50fc91a...`, retrieved set `f7ab3ad665d9ce755a4b2341f0dccad8`, local set `7902acb2833c1b10d6401665eeaad363`. A-scoped: 11 rows in app `6388e040...`, retrieved set `5e2d1e1e6d2218c2cbc49966b3f570a7`, local set `52322836833c1b10d6401665eeaad310`. C: app `57df44aabeb07992d7603e19f6de94ce` (13 rows), rollback context `6a91a432833c1b10d6401665eeaad384`. No incident was read or changed.

The session's current application (Global) and update set (`0f069bb055b703102ca070799200e85d`) were read before and after and did not change. The tester opened one own tab and closed it, and did not impersonate or sign out.
