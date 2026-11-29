# UIBT-06

**Status: PASS** (single-user part only). Feature: a second variant with a condition, on the screen collection of UIBT-05.

## What was written
One more `sys_ux_macroponent` ("UIBM T06 Record incident"), one more `sys_ux_screen` with `screen_condition` = `table=incident` and `order` = `-10`, and one `sys_uib_screen_test_values` row. No new route, no new screen collection. The default variant has `order` 0 and no condition.

## Letters
- Q: ran. All fields equal; `composition` re-serialised with sorted keys.
- R: ran. `/now/uibm-t05/record/incident/abc123` -> H1 "T06 incident variant table=incident sysId=abc123 extra=". `/now/uibm-t05/record/problem/abc123` -> H1 "T05 default table=problem ...". So the condition on a required URL parameter picks the variant.
- B: ran. The page picker in the editor lists "UIBM T05 Record (2)" with "UIBM T06 Record incident" first and "UIBM T05 Record default" second. The variant opens with no repair prompt. Nothing written on open.
- I: not run. No part with a second user was run.

## Deviations from the chapter
None. (The test cannot tell whether the condition or the lower order won; section 18.7.9 already says a matching condition wins.)

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_screen` | `503da75093f0ab374fa80bc76eb4cf49` | UIBM T06 Record incident |
| `sys_ux_macroponent` | `2a798fc07288f9aaef90f7db27abe39b` | UIBM T06 Record incident |
| `sys_uib_screen_test_values` | `75b0759de93aae8ac190827c9db981d0` | (screen = the row above) |

All rows of the experience are in `../UIBT-05/rows-after-insert.json`.

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.
