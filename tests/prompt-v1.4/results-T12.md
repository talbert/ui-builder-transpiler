# Prompt v1.4 full rerun, test T12 (Same page in three scopes plus Fluent): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 01:48 to 01:57 Denver. Path A: upload (with `sysparm_target=sys_remote_update_set`), Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (SDK 4.14.3). Q by `prompt/tools/verify_readback.py` and a `sys_metadata` read of `sys_scope` / `sys_package`. Details in `T12/<run>/result.md`.

## Summary

| Run | Pre-flight | I | Q | R | B | S | N | Status | Page URL (for N) |
|---|---|---|---|---|---|---|---|---|---|
| T12/A-global | all match | PASS (11 rows, log 13 Info, 0 preview problems) | PASS (clean; scope/package `global`) | PASS | PASS | not run | later | **PASS** | `/now/uibm-x12g/home` |
| T12/A-named | all match (app exists, version 0.0.1, source `global`) | PASS | PASS (clean; scope/package = app `e50fc91a...`) | PASS | PASS (banner "Different application scope. The page is in UIBM Scope Test B GlobalApp.", Save disabled) | not run | later | **PASS** | `/now/uibm-x12b/home` |
| T12/A-scoped | all match (app exists, version 0.0.1, source `x_906694_uibm_a`, company code 906694) | PASS | PASS (clean; scope/package = app `6388e040...`) | PASS | PASS (banner "... The page is in UIBM Scope Test A.", Save disabled) | not run | later | **PASS** | `/x/906694/uibm-x12a/home` |
| T12/C | all match | PASS (build + install clean, no Duplicate entry, no delete folder) | PASS (clean, 1 note V02 as predicted; 13 `sys_metadata` rows as predicted) | PASS | PASS (banner "Different application scope. The page is in UIBM X12 Fluent.", Save disabled) | not run (path C) | later | **PASS** | `/x/906694/uibm-x12/home` |

R on all four: heading "Scope test X12" and a button ("Say hello" on A-global, "Show message" on the other three; the request gives no label). A click shows the info message "Hello" (light blue banner, info icon, dismiss X, top centre). A second click while it shows still gives one banner, on all four. No console error on any page.

Both named apps were confirmed to exist before the imports (`now-sdk query sys_app -a pdi`, 01:48 and again 01:50 just before the A-named and A-scoped imports): "UIBM Scope Test B GlobalApp" (`global`, source `global`, 0.0.1) and "UIBM Scope Test A" (`x_906694_uibm_a`, source `x_906694_uibm_a`, 0.0.1).

Q, right application: each experience landed in the application the request named. A-global: `global`. A-named: `e50fc91ae89342c9bb1e4b6cf36f6751`. A-scoped: `6388e0404f5e45199962da3ba184869c`. C: the new app `455d115a9441700a3b93a73b819b7c9e` (`x_906694_uibm_x12`). All rows of each run have the same `sys_scope` and `sys_package`. Each local update set (and each of its `sys_update_xml` rows) carries the right application.

## Comparison with v1.0 to v1.3

v1.1 did not rerun T12.

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Verdict |
|---|---|---|---|---|---|---|
| A-global | PASS | not run | PASS | PASS | PASS | same |
| A-named | PASS, 2 pre-flight mismatches | not run | PASS, 0 mismatches | PASS, 0 mismatches | PASS, 0 mismatches | same as v1.2 and v1.3 |
| A-scoped | PASS, 1 mismatch (version 1.0.0) | not run | PASS, same 1 mismatch (rebuilt) | PASS, 0 mismatches | PASS, 0 mismatches (version 0.0.1; no rebuild) | same as v1.3 (better than v1.0 and v1.2) |
| C | PASS (row count rule missed 2 `sys_module`) | not run | PASS (13 rows predicted) | PASS (13 rows predicted) | PASS (13 rows predicted) | same |

No regression against v1.0, v1.1, v1.2 or v1.3. One small gain: this time all four runs said in advance that a second click gives one banner, and it was checked on all four (v1.3 checked it on A-global only).

## Hand fixes
None.

## Prompt problems found (by the tester)
None that caused a failure. One answer text slip: T12/A-scoped names the manifest `uibm_x12_scoped.xml.manifest.json`, but the file is `uibm_x12_scoped.manifest.json` (no effect on the apply).

The generators' own notes (`gen-notes.md`, read after the results above) name points where the prompt still leaves a guess. None of them caused a failure here:
- No default button label for "a button with an action but no label" (Section 15.1.3 P6, P13): all four runs name it; A-global chose "Say hello", the others "Show message". Same finding as v1.3.
- No named default for `application_version` of an existing app (Sections "The default", 1.2, CHK-002!, 15.3), and `to_update_set.py --help` still shows `1.0.0` as its example (A-named, A-scoped). Both took 0.0.1 with a required pre-flight; it matched. Same as v1.3.
- `to_update_set.py` has no option for `sys_app.source` of a named global app; if the source differs from `global`, `unique_name` and `sys_package source` would disagree (Section 8.3, ID-019) (A-named). Not hit here (source is `global`).
- "Show a message" still has two forms in the text: EVT-014 / EVT-006 start with the direct `EVENT` form, P22 says use the `api.emit` client script (A-global, C). All four used the script form; it works.
- `required_translations` entries: EDT-004 says `"code": ""`, template A.1 has no `code`, A.2 has it (C). Not seen as a problem here (no Save).
- READ INDEX: "Do not try to read it whole" against harness orders; a simple page needs several index rows combined (all four).
- Section 10.2 still marks a named global app's run-time refusal `[PARTLY_TESTED]`, while Section 0.3 says it is tested (A-named). The N step will check it again.

## The answers' untested points, and what happened
- `application_version` `0.0.1` and `unique_name` source (`global.`, `x_906694_uibm_a.`): matched, read back as written.
- One banner on a second click (same notification `id`): confirmed on all four.
- Fluent role row: the build's role reference is replaced at install by the target's `itil` (V02 note, FLU-042): confirmed.
- Fluent row count 13 (with 2 `sys_module`): correct.
- Access by non-admin users: for the final N step.

## New platform facts (proved here)
None new. This run confirms the v1.2/v1.3 facts again: `api.emit('NOW_UXF_PAGE#ADD_NOTIFICATIONS', ...)` works in all four scope cases, and the same notification `id` gives one banner.

Observation (not a platform rule, but it can mislead a tester): a retrieved update set takes its `sys_created_on` and "Loaded" values from the file (`to_update_set.py` writes the generation time, in UTC, into `unload_date` and `sys_created_on`). So "newest first" on `sys_remote_update_set` does not show the set you just uploaded first; find it by name.

## Records left on the instance
A-global: 11 rows, retrieved set `863e1312d55f1af0bc973dcc93bd73e9`, local set `0891f43a83fc1b10d6401665eeaad323`. A-named: 11 rows in app `e50fc91a...`, retrieved set `84d948a014492f1537cee5f3bad48474`, local set `e8c1f0ba83fc1b10d6401665eeaad3b6`. A-scoped: 11 rows in app `6388e040...`, retrieved set `2a257bea01d63351d6972fe32ab6e1c8`, local set `7be1bcfa83fc1b10d6401665eeaad345`. C: app `455d115a9441700a3b93a73b819b7c9e` (13 rows), rollback context `db4134f683fc1b10d6401665eeaad3c5`. No incident was read or changed.

The session's current application (Global) and update set (Default [Global], `0f069bb055b703102ca070799200e85d`) were read before (01:49) and after (01:57) and did not change. The tester opened one own tab and closed it, and did not impersonate or sign out. One slip: the first `navigate` call went to an existing tab ("Agent Scratchpad" on developer.servicenow.com) instead of the new tab; the tester went back in that tab at once, so it shows its old page again. Nothing was changed there.
