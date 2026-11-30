# T8 path A (update set XML), result

**Status: PASS (with R negative cases)** (I, Q, R, B pass; S not run.)

Tester run 2026-11-30, about 10:13 to 10:20 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice: exit 0, `wrote .../records.spliced.json: 32 rows`. `to_update_set.py`: `wrote .../uibm_y8_workspace.xml: 159780 bytes, 32 rows`, manifest `uibm_y8_workspace.manifest.json`, check: 0 errors, 0 warnings, 85 notes, RESULT clean (the same 32 the answer predicted). Upload; Preview "Preview successful ... Succeeded in 2 Seconds", Collisions 0, Total 32, 0 preview problems; Commit "Succeeded in 2 Seconds". Local set `be152a3a83bc5b10d6401665eeaad315` complete. |
| Q | PASS | `sys_update_xml`: 32 rows. Log: 34 rows (32 + 2), all Info. `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-y8.*` `ee0d1f8f...`: active, read, allow, admin_overrides true; role row -> `itil`. |
| R | PASS | `/now/uibm-y8/home`: "You don't have any dashboards yet"; side navigation Home only (as the answer chose). INC0010171 "UIBM Y8 test A" in `/now/uibm-y8/record/incident/7373aafa837c5b10d6401665eeaad37b`: "Save" + "UIBM Y8 Ping"; click shows the blue info message "Ping". Negative: INC0010172 "Other Y8 test" in this workspace: only Save. INC0010171 in the T7/A workspace `/now/uibm-y7/...`: only Save. In Service Operations Workspace: Save, Create incident task, Assign to me, Resolve; no Ping. In the T8/C workspace `/x/906694/uibm-y8/...`: one Ping (T8/C's own), so the two Y8 buttons do not mix. |
| B | PASS | Answer's editor URL: "UIBM Y8 Workspace Record Default" opened in about 30 s, no repair prompt, no scope banner, 2 warnings. Save not pressed. |
| S | not run | No natural change. |
| N | PASS (as negative case of R) | See R. Access by impersonation: final N step. |

## Pre-flight
1. 30.1.12. 2. `itil` = `282bf1fac6112285017366cb5f867469`. 3. path `uibm-y8`: one row, in `x_906694_uibm_y8` (T8/C): no clash. 4. "UIBM Y8 Workspace": only the T8/C row (x_ scope), no Global row. 5. "UIBM Y8 Action Config": only T8/C's row (x_ scope), none in Global. 6. `action_name=uibm_y8_ping`: one row, in `x_906694_uibm_y8`, `experience_restricted` true: no clash (as the answer says). 7. No incident layout names `ad60206d...`.

## The export (source choice and method)
The answer names no fixed page. I used the record page that T8/C had just installed: `2b9cb22f02214ca7be6cb022a653521c` "Record Default" in `x_906694_uibm_y8` (a customer-owned Fluent `Workspace()` page). No handler client scripts (query empty). Answer step 5: the export holds no literal of T8/C's action config (`39b22c4a...`), registry (`371ee2db...`) or app config (`a6dd0743...`); only its own sys_id (twice). So the copy does not read the source workspace's actions (confirmed at run time: no double button).

This answer names only "Export > XML". The browser tool cannot save a download, so (as in T7/A) the file was written from a `now-sdk query -a pdi` read with `tester/json_to_unload.py`, and every compared field text (35 fields) has the same SHA-256 as the real Export > XML text fetched in the browser (71,381 characters). This is not a hand fix of the output: it gives the same values the answer asks for.

The answer quotes the row count (32) and the build steps; both matched what the tools printed.

## The answer's untested guesses and how they came out
- Path A rows of `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout` written from the A.6 Fluent fields: imported clean, read back as written, and the restriction works.
- `action_attributes` empty: works.
- Toolbar with Home only and no list menu: works (Home only in the side navigation).
- Record page copy: works.
- `to_update_set.py` was called without `--scope global` (T7/A had it): the file still has `application` global on every row and imported in Global.

## Hand fixes
None.

## Prompt problems found
None.

## Records and data
32 rows as in `records.spliced.json`. Retrieved set `da41273bcc59d389010924f708a3746b`, local set `be152a3a83bc5b10d6401665eeaad315`. Registry `10fffe2725a14c3dbaeab5168eed4a6e`, record page `c03d1133c0fc4a1d940ac589dfa442dd`, assignment `497a4376d953453496105481786245b5`, action config `ad60206dd5344507977facd71c8837cd`. Incident INC0010171 "UIBM Y8 test A" (INC0010172 "Other Y8 test" shared with T8/C). Files added: `record_page_export.xml`, `records.spliced.json`, `uibm_y8_workspace.xml`, `uibm_y8_workspace.manifest.json`, `verify_commands.txt`, `readback/`, `tester/`.
