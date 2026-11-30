# T11/A result: Reset button on "UIBM P2 Counter", path A (update set XML, change of an existing page)

**Status: PASS** (I, Q, R, B pass; S not run; N not run). dev435256, UI Builder 30.1.12, 2026-11-29 about 10:50 to 11:00 Denver time. Applied exactly as `answer.md` says. No hand fix.

## Pre-flight (answer, "Before you import")
- `sys_update_xml` for `sys_ux_macroponent_36937f33daab4d92a7608f7f36720e41` (update set not empty): 1 row, `update_guid` `7515e86eb1eee2c4a600130b3576ef0d`, `payload_hash` -1211737719, set `d7cf556a...` (the T2 local set). Equal to the pair the answer expects, so nobody saved the page after T2. The page row had `sys_mod_count` 0.
- No UI Builder tab on "UIBM P2 Counter" was open.
- All 22 T2 rows (both paths) were read before the import (tester snapshot, scratch only) for the "unchanged" check.

## Check letters
| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Upload of `uibm-p2-reset.xml`: retrieved set "UIBM P2 Counter Reset" `ba086e55c24d518209d1233aa785e8e8` (the `set_sys_id` of the manifest), state `loaded`. **Preview**: "Succeeded in 0 Seconds", state `previewed`, **Collisions 0**, Total 2, 0 rows in `sys_update_preview_problem`. `sys_update_preview_xml`: page row `disposition` **update**, client script `disposition` **insert**, both `proposed_action` **commit**, no `problem_type`. No row was "skipped". **Commit**: "Update set committed - Succeeded in 1 Second". Local set `2a15292a8370d710d6401665eeaad3bd` (complete). `sys_update_set_log`: 4 rows, all `Info` (start, "Loading update 1 of 2 ... client_script", "Loading update 2 of 2 ... macroponent", finish). `sys_update_xml` of the local set: 2 rows, the two names the answer expects. |
| Q | PASS | `verify_readback.py tests/prompt-v1/T11/A/records.json` after its two queries: 0 errors, 0 warnings, 0 notes, "clean". `sys_ux_client_script` for the page: 3 rows (Add one, Take away one, Reset). Field diff of all T2 rows before/after: only the page row `36937f33...` changed, in `composition`, `layout`, `required_translations` (as the answer says) and in `sys_created_on` / `sys_updated_on` (see notes). The two old scripts, registry, app config, route, screen, screen type, page properties, test values and the ACL pair: no field changed. |
| R | PASS | `/now/uibm-p2/home`: "0", buttons "+", "−", "Reset". "+" three times -> 3; "Reset" -> 0; "−" -> -1; "Reset" -> 0. No console error (also after a reload). |
| B | PASS | `/now/builder/ui/edit/experience/0ba4d4d0.../09fb983c.../41cb91ac...`: no repair prompt. Tree Body > Heading 1, Button 1, Button 2, Button 3; canvas shows 0, +, −, Reset. Button 3: label "Reset", variant Secondary, size Medium, tooltip "Reset"; Events: "Button clicked" -> "Execute - Client script UIBM P2 Counter Reset". Client scripts list: Add one, Reset, Take away one. Save stayed disabled; nothing saved (page `sys_mod_count` still 0 afterwards). |
| S | NOT RUN | Not in the T11 list. |
| N | NOT RUN | Needs a login as a non-`itil` user. |

## What the preview said about `update_guid_history`
The file's page row carries `update_guid_history` `1522e6e7...:-540292012,7515e86e...:-1211737719`, i.e. the new pair plus the T2 pair that is the page's current local version. The preview accepted it as a plain update: Collisions 0, no preview problem, `disposition` update, `proposed_action` commit. No "Found a local update that is newer than this one" collision and no skipped row. The committed local `sys_update_xml` keeps the history as written in the file.

## Hand fixes
None.

## Notes and deviations
- **`sys_created_on` of the page changed.** The payload carries `sys_created_on` 2026-11-29 17:51:48 UTC (the generation time) and the commit wrote it: the page row's created date moved from 17:27:38 to 17:51:48 UTC; `sys_updated_on` is the payload value too and `sys_mod_count` stays 0 (payload value). Harmless here, but a changed page loses its true created date, and `sys_mod_count` cannot show that the page was changed. The prompt does not mention this for K4 changes.
- The answer's self-check reported 2 false SCR-001! errors (the two old scripts not in the 2-row file). On the instance they did not matter: the references resolve to the T2 rows.
- The answer's "Old rows untouched" query returned the 3 expected scripts.
- Access (unchanged) check not run (needs another user).

## sys_ids created or changed
| Table | sys_id | |
|---|---|---|
| `sys_ux_macroponent` | `36937f33daab4d92a7608f7f36720e41` | changed (T2 row) |
| `sys_ux_client_script` | `3da2053f0a3745b4b801bcef0b898a0e` | new, "UIBM P2 Counter Reset", Global |
| `sys_remote_update_set` | `ba086e55c24d518209d1233aa785e8e8` | new |
| `sys_update_set` | `2a15292a8370d710d6401665eeaad3bd` | new (local, complete) |
