# T7 path A (update set XML), result

**Status: PASS.** Tester run 2026-11-30, about 01:47 to 01:55 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice: page `cd69cf27…` copied to `8089dcf2758043e3bdce979217579a1c`, 0 client scripts, 67 named sys_ids (all from the same instance). `to_update_set.py`: 30 rows, 0 errors, 0 warnings, 85 notes, RESULT clean. Preview: Succeeded, Collisions 0, Total 30. Commit: "Succeeded in 2 Seconds". Local set `7c717cf683fc1b10d6401665eeaad3d1` complete; `sys_update_set_log` 32 rows, all Info; `sys_update_xml` 30 rows. |
| Q | PASS | `verify_readback.py records.spliced.json`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-x7.*`: active true, admin_overrides true, allow; role `itil`. |
| R | PASS | `/now/uibm-x7/list` > Lists: "UIBM X7 Incidents" > "UIBM X7 Active incidents" (197 rows). Click on INC0010160 "UIBM X7 test A" opened `/now/uibm-x7/record/incident/11bf607e83bc1b10d6401665eeaad325` with the Default view form (about 15 s on the first open). |
| B | PASS | Record page editor URL of the answer: opened in about 30 s, no repair prompt, warnings 2. Global, so no scope banner. |
| S | not run | No natural change. |
| N | not asked | Access by impersonation is for the final N step. |

## Pre-flight (read-only, as expected)
`itil` = `282bf1fac6112285017366cb5f867469` (no `sed` needed). Path `uibm-x7`: only the T7/C row in `x_906694_uibm_x7` (no clash under `/now/`). App config, list menu, list category and audience names free in Global. UI Builder 30.1.12.

## The export (my choice of source page)
The answer asks for a customer-owned record page; it names no fixed page. I used the record page that T7/C had just installed: `cd69cf27681844379155ce0b4df0925d` "Record Default" in `x_906694_uibm_x7` (a Fluent `Workspace()` page, no client scripts: the client script export was empty).
The browser tool cannot save a 71 KB download. In the browser I fetched the real Export > XML text (`sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=...`, 71,381 characters). I made `record-page-export.xml` from a `now-sdk query -a pdi` read (helper `tester/json_to_unload.py`, from v1.0) and added the 12 short lines that the read does not give (`keyboard_shortcuts` `{}`, `extension_point`, `required_sys_props`, the `sys_*` metadata). Then I compared the SHA-256 of **every field's text** with the browser export: all equal. The file is 78 characters shorter than the browser text because the read has no `display_value` attributes on reference fields; the splice tool reads only field text. So this is not byte for byte (v1.3 was), but every value is the same.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `wbApplicabilityConfigId` = app config (`[PARTLY_TESTED]`) | Imported clean; workspace works |
| WSP-025 `hide_*` values | Imported clean; list works |
| `event_mappings` `[]` on all four screens (v1.4 default) | Imported clean; read-back clean; editor opens |
| Row click opens the record route (stock List page) | True |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T7A-1 (minor) | The answer says "30 rows in `records.json`, 31 after the splice" and "expect: 31 rows". The splice fills the stand-in row; it adds none. The real count is 30 (and 32 log rows, not 33). A counting slip in the answer, not in the tools. The prompt could say that the stand-in row is counted already. | 4.5, 15.2 |

## Records made
30 rows (ids as in `records.json`). Retrieved set `3c2ea629d9ed3beb5b4a04e6b5953b6a`, local set `7c717cf683fc1b10d6401665eeaad3d1`. Incident INC0010160 "UIBM X7 test A". Added: `record-page-export.xml`, `records.spliced.json`, `UIBM X7 Workspace.xml` (+ manifest), `readback/`, `tester/`.
