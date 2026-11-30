# T12 path A, Global ("UIBM N12 Global"), result

Tester run 2026-11-30, about 13:26 to 13:34 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS** (I, Q, R, B pass; S not run; N later by impersonation).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | all match | UI Builder `version` 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (the base-system id written); no `sys_ux_page_registry` with path `uibm-n12g...`; no `sys_ux_app_config` "UIBM N12 Global". Read with `now-sdk query ... -a pdi` (the answer's global `now-sdk` form; same reads as its URLs). |
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`; retrieved set "UIBM N12 Global" `e1075836defee54c4e412a56fdd2007d`, application Global. Preview: "Succeeded", Collisions 0, Inserted 11, Total 11, no preview problem. Commit: "Succeeded in 1 Second" at 13:28. Local set `d541d33283f49b10d6401665eeaad3f9` complete, 11 `sys_update_xml` rows, `sys_update_set_log` 13 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (10 files, 11 rows). `sys_metadata`: all 11 rows `sys_scope` = `sys_package` = `global`. ACL `now.uibm-n12g.*` active, read, allow; role row `itil`. |
| R | PASS | `/now/uibm-n12g/home`: heading "Scope test N12" and a button "Show message" (secondary, outlined) inside Unified Navigation. Click: light blue info banner "Hello" with info icon and dismiss X at the top centre. Two clicks: still one banner. No console error. |
| B | PASS | Editor URL of the answer (registry/route/screen sys_ids) opens; no repair prompt; tree Body > Heading 1, Button 1; no extra group node; client script "UIBM N12 Global Show Hello" listed; app picker "Global"; no scope banner. Save was not pressed. |
| S | not run | No natural change. |
| N | later | For the final impersonation step. |

Page URL for the N step: `https://dev435256.service-now.com/now/uibm-n12g/home`

## User steps the answer asks for
1. Pre-flight (4 URLs, or 4 `now-sdk query ... -a pdi` lines): easy, all matched, so no rebuild.
2. Upload, Preview, Commit: as written.
3. Checks 1 to 5: easy. The answer names the manifest file the tool printed: `uibm_n12_global.manifest.json` (it is in the folder).

## The answer's untested guesses and how they came out
- `itil` base-system sys_id: matched.
- One banner on a second click (same notification `id`): confirmed.
- Button label "Show message" (default taken; the request names none): shows as written.
- Access by non-admin users (check 7): for the N step.

## Hand fixes
None.

## Prompt problems found
None that caused a failure. The answer saved no command file of its own (it gives the commands in the text); the tester's `readback-cmds.txt` (printed by `verify_readback.py --global --alias pdi`) has `-a pdi` on every line.

## Session state
Current application (`global`) and update set (`0f069bb0...`) of admin were the same before and after. Own Chrome tab closed.

## sys_ids created
All 11 rows of `records.json` (ids as written), retrieved set `e1075836defee54c4e412a56fdd2007d`, local set `d541d33283f49b10d6401665eeaad3f9`. No incident changed. Added: `readback/`, `readback-cmds.txt`.
