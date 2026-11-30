# T7 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7)

Tester run 2026-11-30, about 15:36 to 15:50 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, step 0, `npm run new-scope-id` (scopeId `3653c785bf65a307a9d6173b85f7b3dc`), build "Build completed successfully" (run as `npx now-sdk build -a pdi`; the answer writes it with no alias, see below), `grep -n ERROR build.log` empty, no `author_elective_update` folder, 32 files in `dist/app/update` (answer said 32). `check_page.py --copied 5028826ce75a4bea8c61aa13ca38f20c`: 0 errors, 0 warnings, 86 notes (answer said "about 86"), RESULT clean. Install: "Installation completed", rollback context `5dde2776837c9b10d6401665eeaad3ad`. |
| Q | PASS | syslog "Duplicate entry" (15 min): empty. `sys_metadata` in the scope: 32 rows. ACL role row: one row, role `282bf1fac6112285017366cb5f867469` (itil). ACL fields: `read`, active true, admin_overrides true, advanced false, allow; `type` reads back as the `sys_security_type` sys_id `b9eb8a1b...` (= `ux_route`). `verify_readback.py dist/built-records.json readback --alias pdi`: printed 16 reads; after the reads: 0 errors, 0 warnings, 1 note (V02, role bound by name), RESULT clean. |
| R | PASS | `/x/906694/uibm-h7/list`: page opened on the "My Lists" tab (another tester's "UIBM T22 My List"); one click on "Lists" shows category "UIBM H7 Incidents" with "UIBM H7 Active incidents". The list shows Number, Short description, Priority, State (242 rows, INC0010206 "UIBM H7 list check" among them). A click on INC0010206 opened `/x/906694/uibm-h7/record/incident/1f8fabfa837c9b10d6401665eeaad3f2` with the full form and Save. The tab bar has a "+" (the "New incident" entry the answer said it kept). |
| B | PASS | Editor URL from the answer's three reads: `/now/builder/ui/edit/experience/a4a5a66f773b48c38dd9749f6dc655a4/a022950b367d4ad8845701b82cbee9e2/05cee1a0ec2a4c89b19d75400007c366`. "Record Default (Record Default)" opened in about 30 s, no repair prompt, 2 warnings. Banner: "Different application scope. The page is in UIBM H7 Fluent." with "Edit in original scope". Not saved. |
| S | not run | Path C: no natural change. Editor banner text is under B. |
| N | not run | Not asked for T7. Access by impersonation is the final step of the plan (not by this tester). |

## Pre-flight
Step 0: `sys_app` and `sys_scope` for `x_906694_uibm_h7` / "UIBM H7 Fluent": both empty (free). UI Builder 30.1.12. Company code 906694. Path `uibm-h7`: empty. ACL `x.906694.uibm-h7.*`: empty. `itil` = `282bf1fac6112285017366cb5f867469`. Audience "UIBM H7 Agents": empty. All as the answer expects. Log: `tester/preflight.log`.

## The answer's untested guesses and how they came out
- `Applicability()` writes no `api_name`; Q compares the build with the read and is clean. As the answer said.
- The sys_ids come from the user's build (`keys.ts` is new): the reads for the editor URL found them; true.
- "UI Builder may show Roles: No roles found": not checked (no Save, no Settings view).
- Admin sees the list through the audience `itil,admin`: true.

## Hand fixes
None.

## Prompt problems found
1. Small (same as v1.8 #3): the run-time check "Click List ... the list menu shows the category" does not say that the list page may open on the "My Lists" tab; one more click on "Lists" is needed (Section 6.4 / 14.3 run-time checks).
2. Small: step 4 writes `npx now-sdk build` with the comment "offline, no alias". That is true for the SDK, but on a Mac whose default alias points elsewhere the tester always adds `-a pdi`. Not a placeholder and not an invented alias, so no fault; recorded only.

## Records left
App "UIBM H7 Fluent" `3653c785bf65a307a9d6173b85f7b3dc` (32 rows): registry `a4a5a66f773b48c38dd9749f6dc655a4`, app config `e2e4d1307bad4a0db203b0a21683254b`, record page `5028826ce75a4bea8c61aa13ca38f20c`. Test incident INC0010206 "UIBM H7 list check" (`1f8fabfa837c9b10d6401665eeaad3f2`), made by Table API, not changed later. Files added: `project/build.log`, `project/install.log`, `project/readback/`, `project/dist/`, `project/target/`, `project/package-lock.json`, `tester/`, `npm-install.log`. `node_modules/` deleted after the run.
