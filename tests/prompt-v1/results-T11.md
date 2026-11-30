# Prompt v1.0 test T11 (change an existing page): results (2026-11-29)

Tester run on dev435256 (UI Builder 30.1.12, SDK 4.14.3), about 10:50 to 11:10 Denver, signed in as admin. Both runs applied exactly as their `answer.md` says, on top of T2 (`T2/A`, `T2/C`). No hand fix was needed. Details: `T11/A/result.md`, `T11/C/result.md`.

Letters: I import or install, Q rows as written (and the other T2 rows unchanged), R run time, B UI Builder (no Save). S and N not run.

## Summary

| Run | Pre-flight | I | Q | R (admin) | B | Overall | URL |
|---|---|---|---|---|---|---|---|
| T11/A (2-row update set, `update_guid_history`) | ok: newest local version of the page = T2 guid `7515e86e...` | PASS: preview Collisions 0, 0 problems, page `disposition` update, script insert, nothing skipped; commit ok; `sys_update_set_log` 4 Info rows | PASS: read-back clean; only the page changed (`composition`, `layout`, `required_translations`, plus `sys_created_on`/`sys_updated_on` from the payload) | PASS: +3 -> 3, Reset -> 0, − -> -1, Reset -> 0 | PASS: no repair; Button 3 "Reset" -> client script "UIBM P2 Counter Reset" | **PASS** | `/now/uibm-p2/home` |
| T11/C (T2 project, same `scopeId` and `keys.ts`) | ok in substance; the `transform` diff is not empty (default fields only) | PASS: build clean, no deletes, install ok, no "Duplicate entry", `sys_metadata` 15 -> 16 | PASS: 3 scripts; page JSON equal to the build; only the page changed, in exactly the 3 fields | PASS: same sequence | PASS: no repair (scope banner as in T2); Button 3 handler shown | **PASS** | `/x/906694/uibm-p2/home` |

What the preview said about `update_guid_history` (path A): the page row's history `1522e6e7...:-540292012,7515e86e...:-1211737719` names the current local version, and the preview treated the row as an ordinary update (Collisions 0, no "Found a local update that is newer" problem, no skipped row). The committed local `sys_update_xml` keeps that history.

## Prompt problems found

### 1. The path C "nobody changed the page" check cannot pass literally (Appendix D.6, FLU-011!)
The answer runs `now-sdk transform` in a copy and says "a difference = stop". On an unchanged page the diff is not empty: transform adds `sys_domain: 'global'` and `sys_domain_path: '/'` to three rows, seven empty fields on the page (`associated_types`, `component_dependencies`, `da_relay_models`, `dispatched_events`, `handled_events`, `interfaces`, `macroponent_dependencies`) and `sys_name` on the client scripts. A tester who follows the text stops a correct change. The prompt should say which differences are noise (fields the source does not set, empty values, `sys_domain*`, `sys_name`), or compare only the fields the source sets.

### 2. On path C neither `sys_updated_on` nor `sys_update_xml` shows a change (Appendix D.6, FLU-011!)
After the T11 install the page content changed but `sys_updated_on` and `sys_mod_count` did not move, and the scoped page has no `sys_update_xml` row. So the cheap checks that path A uses ("newest local update guid") do not exist on path C; only `transform` or a field compare can show a change made by another install. Worth one sentence in D.6, so that a model does not offer `sys_updated_on` as the check.

### 3. A changed page loses its created date on path A (Appendix D.5, Section 1.5)
The writer puts the generation time into `sys_created_on` and `sys_updated_on` and `sys_mod_count` 0 into the payload of the changed page row. The commit writes them: the page's created date moved from the T2 time to the T11 generation time, and `sys_mod_count` stays 0. No runtime or editor effect, but the record history is wrong. Suggest: for a K4 row, keep `sys_created_on` (and `sys_created_by`) from the current file or read-back, and say that `sys_mod_count` is not a change marker after an import.

### 4. Leaving unchanged rows out conflicts with the self-check (D.5 step 4 vs rule 6, 15.4 item 7)
Raised by the generating model and confirmed on the instance: the 2-row file reports 2 SCR-001! errors (the "+" and "−" scripts are on the target, not in the file), yet it imports and runs cleanly. The prompt should say how to lint a K4 file (merge with the current rows, or a `--target-rows` input) and that these errors are then expected.

### 5. Path C apply steps start a new project (Section 14.2, 6.1, D.6)
Also raised by the generating model: 14.2 begins with "make the project from the template ... `npm run new-scope-id`", and 6.1 forbids copying `keys.ts` from another project. For a change, the same project (same `scopeId`, same `keys.ts`) is the right input, as this run proves (install updated the T2 rows in place, no second app). D.6 should say so and tell the model to skip `new-scope-id`.

### 6. No reader for `.now.ts` (tools, FLU-012!)
Also from the generating model: the tools cannot check a hand-edited Fluent page, so the model used a stub evaluation outside the prompt's tools. The build itself had no error here, but the prompt's own check step is missing for path C changes.

## Test-plan notes
- The T11 change was applied on top of both T2 paths; both T2 experiences are now at the T11 state (three buttons).
- UI Builder canvas on the path C page showed a spinner on the first load when the tree was clicked before the canvas finished; a reload showed the page. Not a prompt problem.
