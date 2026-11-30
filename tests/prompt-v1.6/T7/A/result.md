# T7 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 11:47 to 12:00 Denver. dev435256, UI Builder 30.1.12. Every `now-sdk` command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice printed `wrote records.spliced.json: 30 rows`; `to_update_set.py` printed `wrote uibm_m7_workspace.xml: 155464 bytes, 30 rows`, check 0 errors, 0 warnings, 85 notes, RESULT clean. Upload, Preview "Succeeded", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 2 Seconds". Local set `1e8a72f683b09b10d6401665eeaad345` complete; 30 `sys_update_xml` rows; log 32 rows, all Info. |
| Q | PASS | `verify_readback.py records.spliced.json readback --alias pdi` (15 commands, all `-a pdi`, saved in `verify_commands.txt`), run, then the tool again: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-m7.*`: active, admin_overrides true, advanced false, allow, read, ux_route; role row = `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | `/now/uibm-m7/home`: "You don't have any dashboards yet"; Home and List in the side navigation; no "+" tab button. `/now/uibm-m7/list` > Lists: "UIBM M7 Incidents" > "UIBM M7 Active incidents", 214 active incidents. Made "UIBM M7 click test" (INC0010178, as the answer asks); a click on its row opened `/now/uibm-m7/record/incident/b42b32ba83b09b10d6401665eeaad361` with the form (Default view). |
| B | PASS | Editor URL of the answer opened "UIBM M7 Workspace Record Default" in about 40 s, no repair prompt, 2 warnings, Global (no scope banner). Did not Save. |
| S | not run | No natural change. |
| N | not asked | Access by impersonation is for the final N step. |

## Pre-flight (step 0)
- 0.1 UI Builder 30.1.12. 0.4 `itil` = `282bf1fac6112285017366cb5f867469` (same as in `records.json`, so no `sed`).
- 0.2 path `uibm-m7`: one row, the T7/C registry `2fb04fc5...` in `x_906694_uibm_m7` (URL root `/x/906694/`). The answer says a row in another scope is no clash; went on.
- 0.3 names in Global: all empty.

## Step 1: the export (source choice and method)
The answer names no fixed page ("a record page that you own", option A). Chosen: the closest customer-owned Fluent `Workspace()` record page, the one T7/C had just installed: `80de2978424b474aabf0669dfa2d6a75` "Record Default" in `x_906694_uibm_m7`. It has no handler client scripts (`sys_ux_client_script` `macroponent=80de...`: empty), so no second export.
The answer asks for Export > XML. The browser tool cannot save a download, so `record_page_export.xml` (71,241 bytes) was written from a `now-sdk query -a pdi` read of the same row with `tester/json_to_unload.py` (same method as v1.4 and v1.5). In the browser I fetched the real Export > XML text (`sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=80de...`, 71,381 characters, 45 fields) and compared the SHA-256 of every non-empty field text with the file: all 22 equal, none different, none missing (all page JSON fields, `name`, `category`, `extends`, `sys_id`, `sys_scope`, `sys_package`, `sys_update_name`). So the file holds the same data as the Export > XML file. This is a tester method, not a hand fix.
The answer quotes the row count the tool printed in its dry run (30) and asks the user to quote the real number; the real number was 30 too. The build steps (splice, `to_update_set.py` with `-o`, then import) worked exactly as written.

## The answer's untested guesses and how they came out
- `chrome_tab.newTabMenu` = `[]`: the "+" tab button does not show. Works, no error.
- `chrome_toolbar` `required_translations` with only Home and List: side navigation shows Home and List, labels fine.
- Row click opens the record page (stock List page behaviour): works.
- The copied page names 67 other sys_ids: all exist (same instance); page renders and opens in the editor.
- Access without `itil`: not tested here (final N step).

## Hand fixes
None.

## Prompt problems found
- None that blocked the run. The pre-flight 0.2 comment says "must be empty among /now/ experiences", but the query has no scope filter, so it finds the `/x/` row of T7/C. The bullet below explains that a row in another scope is no clash, so a user can go on (Section 15.3, ID-006). Wording only.

## Records on the instance
Retrieved set `77e61eab277a7ec1ee8179ac63b216d8`, local set `1e8a72f683b09b10d6401665eeaad345`, registry `e08b09804c7b4175ad3c4de3ce2cca8a`, record page `1d074e5057c0462b8ffcda61998d4812`, incident INC0010178 "UIBM M7 click test". Files added: `record_page_export.xml`, `records.spliced.json`, `uibm_m7_workspace.xml`, `uibm_m7_workspace.manifest.json`, `verify_commands.txt`, `readback/`, `tester/` (query output, helper, field hashes). Session current application and update set were not changed (header stayed "Global" / "Default [Global]").
