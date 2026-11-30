# T7 path A (update set XML), result (prompt v1.3)

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 00:40 to 00:50 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Step 0 done as written (source page: see below). `splice_record_page.py`: "copied page aa3fa282… -> a30230c3… (UIBM W7 Workspace Record Default) … 0 client script row(s)"; "the page names 67 other sys_ids" (all from this instance). `to_update_set.py`: 30 rows, RESULT clean (53 notes). Upload: retrieved set `aa033cea22a603a5139082a1f68b7b2c`. Preview: "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 30. Commit: "Succeeded in 2 Seconds". Local set `2f526476833c1b10d6401665eeaad3da` complete, 30 `sys_update_xml` rows, 32 log rows, none with an error. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` (on the spliced list, record page included): 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-w7.*`: read, active, admin_overrides, allow; one role row `itil`. |
| R | PASS | `/now/uibm-w7/home`: Home with "You don't have any dashboards yet". `/now/uibm-w7/list` > Lists: "UIBM W7 Incidents" > "UIBM W7 Active incidents", 188 rows, columns Number, Short description, Priority, State. Click on INC0010149 "UIBM W7 test A" opened `/now/uibm-w7/record/incident/a07020b6…` with the full form. |
| B | PASS | Editor URL from the answer opened "UIBM W7 Workspace Record Default" in under 40 s. No repair prompt, no scope banner (Global), 2 warnings (same as the source page). Save not pressed. |
| S | not run | No natural change. |
| N | not asked | Access by impersonation: final N step. |

## Pre-flight
| # | Check | Result |
|---|---|---|
| 1 | UI Builder version | 30.1.12 |
| 2 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` (same as the file; no `sed`) |
| 3 | Path `uibm-w7` | only the T7/C row (`x_906694_uibm_w7`, `/x/906694/`): no clash, as the answer says |
| 4 | Names in Global | free |
| 5 | Audience "UIBM W7 Agents" | one row, in scope `x_906694_uibm_w7` (T7/C): "only rows of another scope", so no clash |

## Step 0: source record page and export
- Step 0.1 says: "If you already have a workspace that you built yourself with `Workspace()`, use it instead and skip 0.1." T7/C had just installed one, so I used it: **"UIBM W7 Workspace" of app "UIBM W7 Fluent"**, record page `aa3fa2828dcd4d6b984d22a26baa6737`. I did not install the throw-away "UIBM W7 Source WS" app.
- Step 0.2 queries (route `screen_type` `80a52508…`, then screen `macroponent`) found the page. Step 0.3: no `sys_ux_client_script` rows for this page.
- Export > XML: the browser export URL (`sys_ux_macroponent_list.do?UNL&sysparm_query=sys_id=…`) gives 71,381 characters. The browser tool cannot save a 70 KB download, so I wrote `record_page_export.xml` from the `now-sdk` read-back of the same row plus the short lines of the export (`tester/build_unl.py`, `tester/assemble.py`). Then I compared: the SHA-256 of my file and of the browser export are the same (`8b98827c63d8…`). So the file is byte-for-byte the Export > XML file.

## The answer's untested guesses
| Guess | Outcome |
|---|---|
| Record page copied from a just-installed `Workspace()` page | works (tested before, PV11/PV12) |
| `chrome_tab` with an empty `newTabMenu` | works: the tab bar shows **no "+" button** at all; no error |
| `chrome_toolbar`/`chrome_tab` `required_translations` trimmed | imports clean, reads back clean, the workspace frame renders |

## Prompt problems found
| # | Problem | Section | Weight |
|---|---|---|---|
| T7A-1 | Step 0.4 splices **into `records.json` in place** (no `-o`). A second run of the same command (for example after a `sed` fix of pre-flight 2) stops with "the record list needs exactly one stand-in row". The T8/A answer uses `-o records.spliced.json`, which is safer. The prompt could ask for `-o` always. | 4.5, tools | minor |

## Records left on the instance
The 30 rows of `records.json` (registry `69f4ef1a3e214c8eb4e4ec0869356be9`, app config `71778955796142218f6f5d3eda600db4`, record page `a30230c3bbff40feaba6dde7caee1228`), retrieved set `aa033cea22a603a5139082a1f68b7b2c`, local set `2f526476833c1b10d6401665eeaad3da`. Files: `records.json` (spliced, as the answer designs), `record_page_export.xml`, `uibm-w7-workspace.xml`, `readback/`, `tester/`.
