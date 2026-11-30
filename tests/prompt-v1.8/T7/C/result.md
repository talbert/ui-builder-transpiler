# T7 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7)

Tester run 2026-11-30, about 14:24 to 14:42 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, step 0, `npm run new-scope-id` (scopeId `cec16a3df675af26a61b20ff37ea8389`), build "Build completed successfully", `grep ERROR` empty, no `author_elective_update` folder, 32 files in `dist/app/update` (answer said 32). `check_page.py --copied 0089e5dd...`: 0 errors, 0 warnings, 86 notes (answer said "about 86"), RESULT clean. Install: "Installation completed", rollback context `b34e133a83789b10d6401665eeaad33c`. |
| Q | PASS | syslog "Duplicate entry" (15 min): empty. `sys_metadata` in the scope: 32 rows. ACL role row: one row, role `282bf1fa...` (itil). ACL fields as the answer says (`type` reads back as the `sys_security_type` sys_id `b9eb8a1b...`, which is `ux_route`). `listConfigId` = `5d980fa1570046b5b5a8eac1011f62ac`. `verify_readback.py`: the printed commands were the same as `readback-commands.txt`; after the reads: 0 errors, 0 warnings, 1 note (V02, role bound by name), RESULT clean. |
| R | PASS | `/x/906694/uibm-j7/list`: the Lists tab shows category "UIBM J7 Incidents" with "UIBM J7 Active incidents"; the list shows Number, Short description, Priority, State (235 rows, my test incident INC0010199 "UIBM J7 list check" among them). A click on INC0010199 opened `/x/906694/uibm-j7/record/incident/ee3f1ffe83789b10d6401665eeaad399` with the full form and Save. No console error. Note: the list page opens on the "My Lists" tab (it showed another tester's "UIBM T22 My List"); one click on "Lists" shows our list. |
| B | PASS | Editor URL of the answer (registry / record route / record screen) opened "Record Default (Record Default)" with no repair prompt, 2 warnings. Banner: "Different application scope. The page is in UIBM J7 Fluent." with "Edit in original scope". Not saved. |
| S | not run | Path C: the answer says skip. Banner text recorded under B. |
| N | not run | Not asked for T7. Access by impersonation is the final step of the plan (not by this tester). |

## Pre-flight
Step 0: `sys_app` and `sys_scope` for `x_906694_uibm_j7` / "UIBM J7 Fluent": both empty (free). Path `uibm-j7`: empty. ACL `x.906694.uibm-j7.*`: empty. `itil` = `282bf1fac6112285017366cb5f867469`. Company code 906694. UI Builder 30.1.12. All as the answer expects; the answer's table of what to do for each result was clear.

## The answer's untested guesses and how they came out
- `Applicability()` writes no `api_name`; the read shows `x_906694_uibm_j7.UIBM J7 Agents` (computed), as the answer said.
- Keeping `generated/keys.ts`: the sys_ids in the answer (registry, routes, screens, list menu, page) were the sys_ids on the instance. True.
- An admin sees the list through the audience "itil only": true.

## Hand fixes
None.

## Prompt problems found
None that blocks. Small: CHECKS "Run time, list" could say that the list page may open on the "My Lists" tab (Section 6.4 / WSP checks); one more click is needed.

## Records left
App "UIBM J7 Fluent" `cec16a3df675af26a61b20ff37ea8389` (32 rows). Test incident INC0010199 "UIBM J7 list check" (`ee3f1ffe83789b10d6401665eeaad399`). Files added: `project/build.log`, `project/install.log`, `project/readback/`, `project/dist/`, `tester/`.
