# T8 path C (Fluent), result

**Status: PASS (with N)** (I, Q, R, B, N pass; S not run)

Tester run 2026-11-30, about 14:25 to 14:40 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, step 0, `npm run new-scope-id` (scopeId `cace711cff2dafdf237c95c86474e1b9`), build "Build completed successfully", no ERROR, no delete folder, 36 files (answer said 36), registry id `09287e7b...` kept (grep 2), `check_page.py --copied 9a8f077a...`: 0 errors, 0 warnings, 86 notes, RESULT clean. Install "Installation completed", rollback context `618e537a83789b10d6401665eeaad330`. |
| Q | PASS | syslog "Duplicate entry": empty. `sys_metadata` in the scope: 36 rows (answer said 36). `verify_readback.py ../records.json`: commands same as `readback-commands.txt`; after the reads 0 errors, 0 warnings, 1 note (V02), clean. Workspace rows (`dist/built-records.json`): 0 errors, 0 warnings, 8 notes (V02 and seven FILLED `order` = 1000 on page properties), clean. Action row: `specificity` 21, `experience_restricted` true, `record_conditions` `short_descriptionSTARTSWITHUIBM J8^EQ`, `client_action` empty. |
| R | PASS | INC0010200 "UIBM J8 test C" in `/x/906694/uibm-j8/record/incident/a23fdffe83789b10d6401665eeaad382`: action bar shows Save and "UIBM J8 Ping"; a click shows the info message "Ping". |
| B | PASS | Editor URL (registry / record route / record screen) opened "Record Default (Record Default)", no repair prompt, 2 warnings. Banner: "Different application scope. The page is in UIBM J8 Fluent." Not saved. |
| S | not run | Path C. |
| N | PASS | INC0010202 "Other J8 test" in the J8 workspace: Save only, no Ping. INC0010200 in the T7/C workspace (`/x/906694/uibm-j7/record/...`): Save only. INC0010200 in Service Operations Workspace: Save, Create incident task, Assign to me, Resolve; the "more" menu has Compose Email, Copy Incident, Report Knowledge Gap, Copy URL, Delete: no Ping. |

`/x/906694/uibm-j8/list`: the side list was still loading when I looked (the T8/A list showed "No lists available"); not followed up.

## Pre-flight
All empty or as expected: scope and name free, path `uibm-j8` free, ACL `x.906694.uibm-j8.*` free, `action_name` `uibm_j8_ping` free, `itil` `282bf1fa...`, company code 906694, UI Builder 30.1.12. Layout list for `incident`: 20 rows of earlier tests (info only).

## The answer's untested guesses and how they came out
- WSP-033 empty own list menu: builds and installs; no lists.
- `client_script` button needs no record page change: true.
- `required_user_role_names: ['snc_internal']` and `field_type: 'glide_date'` (template values) did no harm.

## Hand fixes
None.

## Prompt problems found
None. (The test incident name of the answer was "UIBM J8 Ping test"; I used "UIBM J8 test C" as the tester task says. Both start with "UIBM J8".)

## Records left
App "UIBM J8 Fluent" `cace711cff2dafdf237c95c86474e1b9` (36 rows). Test incidents INC0010200 "UIBM J8 test C", INC0010201 "UIBM J8 test A", INC0010202 "Other J8 test" (made with the Table API in the admin session; not changed later). Files added: `project/build.log`, `project/install.log`, `project/dist/`, `readback/`, `readback-ws/`, `tester/`.
