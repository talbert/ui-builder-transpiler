# T11/C result: Reset button on "UIBM P2 Counter", path C (Fluent, change of the T2 app)

**Status: PASS** (I, Q, R, B pass; S not run; N not run). dev435256, UI Builder 30.1.12, SDK 4.14.3, 2026-11-29 about 11:00 to 11:05 Denver time. Applied as `answer.md` says (alias `pdi`), in `tests/prompt-v1/T11/C/project/`. No hand fix.

## Pre-flight
- `now.config.json`: scope `x_906694_uibm_p2`, `scopeId` `5badd2cb82aa25ea2fcdc2d34decfbb4` (the T2 app). `src/` differs from the T2 project only in `src/fluent/uibm-p2.now.ts`; `keys.ts` and `package.json` equal. `new-scope-id` was not run.
- `npm install`: exit 0 (`../npm-install.log`; only the usual install-scripts warnings).
- **Transform check (FLU-011!)**: run in a scratch copy of the T2 project (`now-sdk transform -a pdi`, "Transform completed successfully"), then `diff` against the T2 source. The diff is **not empty** although nobody changed the page: transform adds `sys_domain: 'global'`, `sys_domain_path: '/'` (3 rows), empty `associated_types`, `component_dependencies`, `da_relay_models`, `dispatched_events`, `handled_events`, `interfaces`, `macroponent_dependencies` on the page, and `sys_name` on the two scripts. No value of `composition`, `layout`, `data`, scripts or other set fields differed. I read this as "no change". The answer says "a difference = stop"; a literal reading would have stopped here (see prompt problems). Deviation: I copied the T2 project rather than "." (the T11 project) so the compare is direct; same result.
- `sys_metadata` of the scope before install: 15 rows.

## Check letters
| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Build: "Build completed successfully", exit 0, `grep ERROR build.log` empty; `dist/app/author_elective_update/` does not exist (no deletes); `dist/app/update` 16 files incl. the new `sys_ux_client_script_3f50d0b3...`. Build added the new key to `keys.ts` (4 lines). Install: "Installation completed", rollback context `eed5e5ea8370d710d6401665eeaad34d`. `syslog` "Duplicate entry" last 15 min: 0 rows. `sys_metadata` of the scope: **16** (T2 count 15 + 1). |
| Q | PASS | `sys_ux_client_script` `685023d2...`, `b73b29bc...`, `3f50d0b3...`: 3 rows; the new one "UIBM P2 Counter Reset", macroponent `4ae42f9e...`, `default`, `macroponent`, 2.0.0, `required_translations` `[]`, script `api.setState('count', 0);` as in the source. Page `4ae42f9e...`: `composition`, `layout`, `required_translations`, `data`, `state_properties`, `props` parse equal to the built payload; nodes heading_1, button_1, button_2, button_3; layout items in that order. Field diff of all T2 rows (both paths) against the snapshot taken after T11/A: only page `4ae42f9e...` changed, in exactly `composition`, `layout`, `required_translations`. |
| R | PASS | `/x/906694/uibm-p2/home`: "0", "+", "−", "Reset". "+" ×3 -> 3; "Reset" -> 0; "−" -> -1; "Reset" -> 0. No console error. |
| B | PASS | `/now/builder/ui/edit/experience/6ba1e59b.../85867a05.../8d7cd4f8...`: banner "Different application scope. The page is in UIBM P2 Fluent." (as in T2), no repair prompt. Tree Body > Heading 1, Button 1, Button 2, Button 3; Button 3 Events: "Button clicked" -> "Execute - Client script UIBM P2 Counter Reset"; client scripts: Add one, Reset, Take away one. On the first load I clicked in the tree while the canvas was still loading and the canvas kept a spinner; after a reload it showed 0, +, −, Reset. Save stayed disabled. |
| S | NOT RUN | Read-only in the Global session (needs "Edit in original scope"). |
| N | NOT RUN | Needs a login as a non-`itil` user. |

## Hand fixes
None.

## Notes and deviations
- **The install does not touch `sys_updated_on` or `sys_mod_count`.** The page row's content changed but `sys_updated_on` stays 2026-11-29 17:36:20 UTC and `sys_mod_count` 0, and the scope's page has no `sys_update_xml` row. So on path C neither field nor the update set table can show "someone changed the page since the last install"; only `transform` (or a field compare) can. This supports the answer's choice of `transform` for the pre-flight.
- The other T2 rows were rewritten by the install with the same values: no field changed, not even `sys_updated_on`.
- ACC-014 note in the answer ("No roles found" may show): not checked again here; T2/C saw Roles "itil".
- Tester files: `../npm-install.log`, `project/build.log`, `project/install.log`, `project/node_modules/`, `project/dist/`, `project/src/fluent/generated/keys.ts` (changed by the build).

## sys_ids created or changed
| Table | sys_id | |
|---|---|---|
| `sys_ux_macroponent` | `4ae42f9efe3845ab98abf7f30f2504de` | changed (T2 row) |
| `sys_ux_client_script` | `3f50d0b34d014280bbae6817a977d9f1` | new, scope `x_906694_uibm_p2` |
| `sys_rollback_context` | `eed5e5ea8370d710d6401665eeaad34d` | new |
