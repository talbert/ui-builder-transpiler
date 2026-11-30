# T7 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7.)

Tester run 2026-11-30, about 10:05 to 10:12 Denver. dev435256, UI Builder 30.1.12, SDK 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build` ("Build completed successfully", no ERROR), no `author_elective_update` folder, 32 files in `dist/app/update/`. `check_page.py --copied f40f5432...`: RESULT clean (notes only). `npx now-sdk install -a pdi` 10:05:40 to 10:05:49: "Installation completed". Rollback context `7fe26ef6837c5b10d6401665eeaad3a1`. |
| Q | PASS | syslog "Duplicate entry" in the last 15 min: empty. `sys_metadata` in scope `0aec750f...`: 32 rows (as the answer says). `verify_readback.py`: RESULT clean, one V02 note (role row bound by name `itil`, instance id `282bf1fac6112285017366cb5f867469`, as expected). ACL `x.906694.uibm-y7.*`: active true, admin_overrides true, allow, read. |
| R | PASS | `/x/906694/uibm-y7/list` opened. The **Lists** tab shows the category "UIBM Y7 Incidents" with "UIBM Y7 Active incidents" (205 rows, columns Number, Short description, Priority, State). Click on INC0010167 "UIBM Y7 test C" opened `/x/906694/uibm-y7/record/incident/9373a6fa837c5b10d6401665eeaad305` with the full form (Default view). No console error. |
| B | PASS | Editor URL of the answer opened "Record Default" in about 40 s, no repair prompt, 2 warnings, content tree normal. Banner: "Private application scope. The page is in the UIBM Y7 Fluent application scope and can't be edited." (no button; no scope picker shown in the top bar at that moment). Save disabled; not pressed. |
| S | not run | Path C answer says skip; banner text recorded above. |
| N | not run | Not asked for T7. The access check by impersonation is for the final N step of the plan. |

## Pre-flight (all read-only, `-a pdi`)
1. `sn_ui_builder` version 30.1.12. 2. company code 906694. 3. `sys_app` and `sys_scope` for `x_906694_uibm_y7` / "UIBM Y7 Fluent": both empty. 4. `sys_ux_page_registry` `uibm-y7`: no row. 5. `itil` = `282bf1fac6112285017366cb5f867469`. 6. audience "UIBM Y7 Agents": empty. All as expected.

Note on the "+ ACL fields" check: the answer expects `type` = `ux_route`; `now-sdk query` returns the reference sys_id `b9eb8a1b873303002941b53046cb1234` (that is the `ux_route` row of `sys_security_type`, prompt Section 9 table line "b9eb8a1b... sys_security_type ux_route"). Not a failure; the answer could say this.

## The answer's untested guesses and how they came out
- `Applicability()` has no `api_name`: the read shows `x_906694_uibm_y7.UIBM Y7 Agents` (computed). As the answer says.
- Rows made by `Workspace()` have no "UIBM Y7" prefix: true ("Record Default", "List Page" ...), found by `sys_scope`.
- Default form view: the record page shows the Default view. Confirmed.
- UI Builder Roles field / access: not checked here (final N step).
- "List" menu: the Lists tab was not the open tab at first; the list page opened on "My Lists" with a list of another test ("UIBM T22 My List", a remembered user choice). One click on **Lists** showed our category. Not a fault of the output.

## Hand fixes
None.

## Prompt problems found
- Minor: the answer's ACL check names `type` = `ux_route`, but a `now-sdk query` shows the sys_id. Section 14 check table could say "type = b9eb8a1b... (ux_route)".
- EXP-015! / FLU-032: here again the "Private application scope" banner on one Fluent app (Y7) and "Different application scope" on another (Y8), opened 1 minute apart with the same `sys_app` flags (`private` false, same `js_level`, `scoped_administration` false). Cause still not known.

## Records and data
App `0aec750fea54786dea964f8bb362b123` "UIBM Y7 Fluent" (32 rows). Registry `655ac02988434a16baeeaf091e574458`, record route `cf91d62e2e4345f987256961364ce596`, record screen `5c51e06aaf094678bd9757a7e775dcc8`, record page `f40f5432971249ac829d8fc5223f2535` (also the source page of T7/A). Incident INC0010167 "UIBM Y7 test C" (`9373a6fa837c5b10d6401665eeaad305`), made by the Table API as admin. Files added: `project/install.log`, `project/npm.log`, `readback/`, rebuilt `project/build.log` and `project/dist/built-records.json`. `node_modules` deleted at the end.
