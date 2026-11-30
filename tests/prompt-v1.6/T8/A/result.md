# T8 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; N cases pass inside R; S not run). No hand fix.

Tester run 2026-11-30, about 11:48 to 12:00 Denver. dev435256, UI Builder 30.1.12. Every `now-sdk` command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice printed `wrote .../records.spliced.json: 32 rows`; `to_update_set.py` printed `wrote .../uibm_m8_workspace.xml: 159599 bytes, 32 rows`, check 0 errors, 0 warnings, 85 notes, RESULT clean. Upload, Preview "Succeeded", Collisions 0, Total 32, 0 preview problems; Commit "Succeeded in 2 Seconds". Local set `b2cab67a83b09b10d6401665eeaad332`; 32 `sys_update_xml` rows; log 34 rows, all Info. |
| Q | PASS | `verify_readback.py records.spliced.json readback --alias pdi` (17 commands, all `-a pdi`, saved in `verify_commands.txt`), run, then the tool again: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-m8.*`: active, read, allow, admin_overrides true, advanced false; role row = `itil`. |
| R | PASS | `/now/uibm-m8/record/incident/8e2b7eba...` ("UIBM M8 test A", INC0010180): bar = Save, **UIBM M8 Ping** (exactly one, found by a deep shadow DOM button search). Click: info message "Ping" at the top of the form. `/now/uibm-m8/list`: Lists tab "No lists available" (as the answer says). |
| B | PASS | Editor URL of the answer opened "UIBM M8 Workspace Record Default" in about 40 s, no repair prompt, 2 warnings, Global. Did not Save. |
| S | not run | No natural change. |
| N | PASS (in R) | "Other M8 test" (INC0010181) in this workspace: Save only. "UIBM M8 test C" in Service Operations Workspace: no Ping (0 nodes with that text). Same incident in the UIBM M7 Fluent workspace: Save only. Each M8 workspace (Global and `x_906694_uibm_m8`) shows exactly one "UIBM M8 Ping". Access by impersonation is for the final N step. |

## Pre-flight (step 0)
- UI Builder 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (no `sed` needed).
- Path `uibm-m8`: one row, the T8/C registry in `x_906694_uibm_m8` (`/x/906694/`); the answer says a row under `/x/<code>/` is no clash.
- App config and action config names in Global: empty.
- `action_name=uibm_m8_ping`: **not empty**; one row, the T8/C assignment `91536c5f...` in `x_906694_uibm_m8`, `experience_restricted` true. The answer says "expect empty (ACT-032)" and gives no rule for a row in another scope for this check (its "another scope is no clash" bullet speaks of names). I went on, because the run order of the plan makes this row exist; it caused no clash at import or run time.
- `sys_ux_form_action_layout` `table=incident`: 17 rows (for information).

## Step 2: the export (source choice and method)
The answer names no fixed page. Chosen: the closest customer-owned Fluent `Workspace()` record page, the one T8/C had just installed, found by the answer's own steps 2.1 to 2.3: registry "UIBM M8 Workspace" `admin_panel` `d6e31d9f...` > record route `e186117b...` `screen_type` `e983c163...` > screen `91786992...` > page `12e9f38662ca47be82e4994d0029c9c0`. No handler client scripts.
The browser tool cannot save a download, so `record_page_export.xml` was written from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`. The real Export > XML text (`sys_ux_macroponent_list.do?UNL&...`, 71,381 characters, 45 fields) fetched in the browser has the same SHA-256 for all 22 non-empty fields; none different or missing. Tester method, not a hand fix.
The answer says the splice should print 32 rows and to quote the tool's number; the tool printed 32. The build steps (splice with `-o`, `to_update_set.py`, import) worked as written.

## The answer's untested guesses and how they came out
- Path A rows of `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout` and `actionConfigId`, written with A.6 / ACT-024 fields: import clean, read back as written, restriction works.
- `action_attributes` empty text: works.
- `use_layout_items_only` false: Save still shows.
- No `listConfigId` (WSP-033): "No lists available", no error.
- `chrome_tab.newTabMenu` = `[]`: no "+" tab button; no error.
- Classic form (ACT-022): not opened.

## Hand fixes
None.

## Prompt problems found
- Step 0, `action_name` check (ACT-032, Section 15.3): "expect empty" with no rule for a row of another scope. The T8/C answer of the same prompt says "a row in another scope that is experience_restricted is no clash". The A answer should say the same. Minor.

## Records on the instance
Retrieved set `2037407a40f4573dbe7ebe5e463364ba`, local set `b2cab67a83b09b10d6401665eeaad332`, registry `e75026cfef1c4cb0b40c537e0f9349a0`, record page `7875de31bccd40e4b5e414d67c89aff0`, assignment `ab174641682345a5aee2b61140381077`. Test incidents shared with T8/C (INC0010179 to INC0010181). Files added: `record_page_export.xml`, `records.spliced.json`, `uibm_m8_workspace.xml`, `uibm_m8_workspace.manifest.json`, `verify_commands.txt`, `readback/`, `tester/`. Session current application and update set were not changed.
