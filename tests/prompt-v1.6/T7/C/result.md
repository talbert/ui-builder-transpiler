# T7 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7). No hand fix.

Tester run 2026-11-30, about 11:41 to 12:00 Denver. dev435256, UI Builder 30.1.12. Every `now-sdk` command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npx now-sdk build -a pdi`: "Build completed successfully", `grep ERROR` empty, no `author_elective_update/` folder, 32 files. `npx now-sdk install -a pdi` (11:41:35 to 11:41:43): "Installation completed". Rollback context `b0e8763a83709b10d6401665eeaad35d`. `syslog` "Duplicate entry" in the last 15 min: none. |
| Q | PASS | `sys_metadata` in scope `117089811ed698ed2960a62ee0c6c4b7`: 32 rows (= files in `dist/app/update/`). Read-back commands (`readback_commands.txt`, all with `-a pdi`, `--check-commands` clean) then `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: ACL role row bound by name to `itil` `282bf1fac6112285017366cb5f867469`), RESULT clean. ACL `x.906694.uibm-m7.*`: active, admin_overrides true, allow, read. |
| R | PASS | `/x/906694/uibm-m7/list`: Lists tab shows "UIBM M7 Incidents" > "UIBM M7 Active incidents"; the list shows active incidents (209 at that time) with Number, Short description, Priority, State. Click on INC0010176 ("UIBM M4 test A", read only) opened `/x/906694/uibm-m7/record/incident/8b79...` with the full form (Default view) in a workspace tab. `/home`: "You don't have any dashboards yet". The "+" tab button shows (the `Workspace()` "New incident" entry, as the answer says). |
| B | PASS | Editor URL of the answer (registry / record route / record screen) opened the record page "Record Default", no repair prompt, 2 warnings. Banner: "Different application scope. The page is in UIBM M7 Fluent." with "Edit in original scope"; Save disabled. Did not Save. Note: the first two opens stayed on "Loading..." for more than 5 minutes while the tab was in the background; a reload with the tab in front opened in about 40 s. |
| S | not run | No natural change; the answer says do not Save. Banner text recorded above. |
| N | not asked | Access by impersonation is for the final N step of the plan. |

## Pre-flight (step 0 and 0b)
- `sys_app` scope or name: empty. `sys_scope` `x_906694_uibm_m7`: empty. So the scope and name are free.
- UI Builder 30.1.12. `itil` = `282bf1fac6112285017366cb5f867469`. Path `uibm-m7`: no row. Audience "UIBM M7 itil users": no row.

## The answer's untested guesses and how they came out
- No `api_name` on the audience (SDK 4.14.3 `Applicability()` has none): the list menu and the audience link work anyway.
- `hide_*` values of the Fluent list (WSP-025, partly tested): the list renders normally.
- `Workspace()` keeps the "New incident" "+" entry: the "+" button shows.
- Roles field may say "No roles found" (ACC-014): not looked at (the ACL row reads back correctly).

## Hand fixes
None.

## Prompt problems found
- None that blocked the run. Small: Steps 1 to 4 write `npx now-sdk build` with no `-a`; the build is offline, so that is fine (testers add `-a pdi` by rule anyway). EDT-001 / 14.4: the "40 to 90 s first open" note does not say that a background tab can keep UI Builder on "Loading..." for minutes (tester note, not a prompt error).

## Records on the instance
App `117089811ed698ed2960a62ee0c6c4b7` "UIBM M7 Fluent" (32 rows), registry `2fb04fc5173d46ed93239db2655433da`, record page `80de2978424b474aabf0669dfa2d6a75` (also the source page of T7/A). Files added: `project/build.tester.log`, `project/install.log`, `project/readback/`. `node_modules` removed at the end.
