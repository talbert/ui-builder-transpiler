# T1 path A (update set XML), result

Tester run 2026-11-30, about 10:13 to 10:17 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 1: no `sys_ux_page_registry` row with path `uibm-y1`. 2: no Global app config "UIBM Y1 Hello". 3: `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). 4: UI Builder 30.1.12. |
| I | PASS | Upload by `/upload.do?...&sysparm_target=sys_remote_update_set`; retrieved set "UIBM Y1 Hello" `bd241dea6a2dad7203efa9cbe28adf07`. Preview: Succeeded, Collisions 0, Total 10. Commit at 10:15:50, Inserted 10. Local set `dc45a67a83bc5b10d6401665eeaad30d` complete; `sys_update_xml` 10 rows; `sys_update_set_log` 12 rows, 0 not Info. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `3ad225ce...`: `now.uibm-y1.*`, active, admin_overrides true, advanced false, allow, read, `ux_route`; role row = `itil`. `bundles` `[]`, screen `event_mappings` `[]`; heading `propertyValues` = `label`, `level` only. |
| R | PASS | `/now/uibm-y1/home`: H1 "Hello from Y1" (x 0, y 52, 1512x30) under the Unified Navigation header; tab title "UIBM Y1 Hello Home | UIBM Y1 Hello". No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen): opens, no repair prompt; tree Body > Heading 1, no extra group node. Save disabled. Not saved. |
| S | not run | no natural change |
| N | not run | needs impersonation (final step of the plan) |

Note: the retrieved set shows "Loaded 2026-11-30 09:49 Denver" (from the file or an earlier load; its `sys_created_on` is 16:49 UTC), state was "loaded" (not committed) when I opened it. Known: the loaded time comes from the file (v1.4 note).

## The answer's untested guesses
- `itil` base-system sys_id: confirmed.
- Heading `level` "1" written although it is the default: fine, renders as H1.

## Hand fixes
None.

## Prompt problems found
None. The answer gives queries with `-a <alias>` in its text ("Queries, filled in"), but has no saved command file with a placeholder (it saved no `verify_commands.txt`; the user runs `verify_readback.py --alias <your alias>`). Note only.

## Records on the instance
10 rows of `records.json`; retrieved set `bd241dea6a2dad7203efa9cbe28adf07`; local set `dc45a67a83bc5b10d6401665eeaad30d`. Files added here: `readback/`.
