# T7 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked for T7)

Tester run 2026-11-30, about 15:42 to 15:50 Denver time. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Step 2: `splice_record_page.py records.json --export export -o records.spliced.json` printed "copied page 5028826c... -> 7262629b18604c8eb266209f60a515de (UIBM H7 Workspace Record Default) from plain records; 0 client script row(s)" and **"wrote records.spliced.json: 30 rows"**; 67 other sys_ids named. `to_update_set.py ... --name "UIBM H7 Workspace"`: **"wrote uibm_h7_workspace.xml: 155355 bytes, 30 rows"**, manifest written, check 0 errors, 0 warnings, 85 notes, RESULT clean. The answer says 30 rows when the page has no client scripts: true. Upload, Preview "Succeeded", Collisions 0, Total 30, 0 rows in `sys_update_preview_problem`; Commit "Succeeded in 1 Second". |
| Q | PASS | Local set `2cb0773683bc9b10d6401665eeaad30f` (complete): 30 `sys_update_xml` rows; `sys_update_set_log` 32 rows, all Info. `verify_readback.py records.spliced.json readback --alias pdi`: 16 reads, then 0 errors, 0 warnings, 0 notes, RESULT clean (ACL row and role row included). |
| R | PASS | `/now/uibm-h7/list`: opens on "My Lists"; click "Lists": "UIBM H7 Incidents" > "UIBM H7 Active incidents", columns Number, Short description, Priority, State, 242 rows. Click INC0010206: `/now/uibm-h7/record/incident/1f8fabfa837c9b10d6401665eeaad3f2` with the full form and Save. No console error. The tab bar has **no "+"** (`newTabMenu` = `[]`). |
| B | PASS | Answer's editor URL `.../32c61791e2334370879f577a77b7db8a/3c531494965d40048218794b9ba78c78/ac12df17e3a54a39be9bb97eaa461ade` opened "UIBM H7 Workspace Record Default" in about 30 s, no repair prompt, 2 warnings, scope Global (no scope banner). Not saved. |
| S | not run | No natural change. |
| N | not run | Not asked for T7. |

## Pre-flight
The answer gives list URLs (A9 not answered). I ran the same reads as `npx now-sdk query ... -a pdi` from the T7/C project folder (read-only; same tables and queries). Results: UI Builder 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (no sed needed); path `uibm-h7`: one row, "UIBM H7 Workspace" in the T7/C app `3653c785...` (an `x_` app, root `/x/906694/`); ACL `now.uibm-h7.*`, app config, list menu, category, audience names: all empty. Log: `tester/preflight.log`.

The path row: the answer's Expect cell says "Empty. A row with a Global scope (or a named global app) is a clash". An `x_` row is not named; by that rule it is no clash, and the import and run time showed no clash. The T8/A answer says this in words ("a row of an `x_` app is no clash"); the T7/A answer does not.

## Record page export (step 1)
The answer lets the user pick a customer-owned `Workspace()` record page. I chose the T7/C record page `5028826ce75a4bea8c61aa13ca38f20c` ("Record Default" of "UIBM H7 Fluent", installed some minutes before). Its `sys_ux_client_script` list (step 1.5) is empty, so no scripts file. Rule of this run: no browser Export > XML. I built `export/record_page.xml` (70,891 bytes) from a `now-sdk query sys_ux_macroponent -a pdi` read of that row (page JSON fields plus `name`, `category`, `extends`, `sys_scope`, `sys_package`, `sys_update_name`, `sys_class_name`) with `tester/json_to_unload.py` (the helper of v1.4 to v1.8). This is a tester method, not a hand fix.

## The answer's untested guesses and how they came out
- `chrome_tab.newTabMenu` = `[]`: the tab bar has no "+" and no console error. TRUE.
- Screen `event_mappings` `[]` on all 4 screens: import clean, Q clean.
- "About 50 notes" from `to_update_set.py`'s check: it gave 85 notes (all stock forms of the copied page). The answer's guess is low; harmless.

## Hand fixes
None.

## Prompt problems found
1. Small: the path pre-flight Expect cell names only Global/named-global rows as a clash; it should also say that a row of an `x_` app (`/x/...` root) is no clash (Section 14 pre-flight, ID-006!). The T8/A answer had it.
2. Small: the note count of the copied page ("about 50") is not what the tool prints for a `Workspace()` record page (85). Section 4.5 / 14.1 could say "about 85" or "only notes".
3. Small (same as v1.8 #3): the list page may open on "My Lists"; the check should say to click "Lists".

## Records left
The 30 rows; retrieved set `4b4db62201c486f47e5e95118a9007c6`, local set `2cb0773683bc9b10d6401665eeaad30f`. Registry `32c61791e2334370879f577a77b7db8a`, page `7262629b18604c8eb266209f60a515de`, ACL `15ec910e8bd44f26b36976a57417659d`. Files added: `export/record_page.xml`, `records.spliced.json`, `uibm_h7_workspace.xml`, `uibm_h7_workspace.manifest.json`, `readback/`, `tester/`. The session's current application (Global) and update set (Default [Global]) were not changed.
