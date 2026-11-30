# T8 path A (update set XML), result

**Status: PASS.** Tester run 2026-11-30, about 01:50 to 01:56 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Splice: page `82629caf…` copied to `fa242954e6d8160754d41def4ec22ec4` ("UIBM X8 Workspace Record Default"), 0 client scripts. `to_update_set.py`: 32 rows, 0 errors, 0 warnings, 85 notes, RESULT clean. Preview: Succeeded, Collisions 0, Total 32. Commit: "Succeeded in 2 Seconds". Local set `50d178ba83fc1b10d6401665eeaad37f` complete; log 34 rows, all Info; `sys_update_xml` 32 rows. |
| Q | PASS | `verify_readback.py records.spliced.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-x8.*`: active, admin_overrides, allow; role `itil`. The three rows with no path A template (`sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout`) read back as written. |
| R | PASS | See the table below. `/now/uibm-x8/list`: "No lists available" in the Lists tab, as the answer said; the right pane keeps a "Loading" spinner (no list to show). |
| B | PASS | Record page editor URL of the answer: opened in about 30 s, no repair prompt, warnings 2. |
| S | not run | No natural change. |
| N | PASS | Condition and "only this workspace" checks below. Impersonation is for the final N step. |

## Button checks
| Where | "UIBM X8 test A" (INC0010162) | "Other X8 test" (INC0010163) |
|---|---|---|
| T8/A workspace `/now/uibm-x8` | one "UIBM X8 Ping" next to Save; click shows the info message "Ping" | no Ping; Save is there |
| T8/C workspace `/x/906694/uibm-x8` | exactly one Ping (the C one) | - |
| T7/A workspace `/now/uibm-x7` | no Ping; Save is there | - |
| Service Operations Workspace | no Ping; Save, Create incident task, Assign to me, Resolve | - |

## Pre-flight (read-only, as expected)
UI Builder 30.1.12. Path `uibm-x8`: only the T8/C row in `x_906694_uibm_x8` (no clash under `/now/`). App config and action config names free in Global. `uibm_x8_ping`: one row, in `x_906694_uibm_x8`, experience-restricted (the answer says this is no clash; it was no clash). `itil` = `282bf1fac6112285017366cb5f867469`.

## The export (my choice of source page)
The answer says to use a `Workspace()` record page "for example from an earlier test". I used the T8/C page `82629caf7ed6484aa49f2761088f485e` "Record Default" in `x_906694_uibm_x8` (no client scripts). Same method as T7/A: file made from a `now-sdk` read plus the 12 short lines; every field's text has the same SHA-256 as the browser Export > XML; only `display_value` attributes are missing.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Path A rows `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout` written from the A.6 fields (no path A template) | Imported clean, no dictionary default missing (read-back clean) |
| `client_script` button inside an experience-restricted config | Works |
| No `listConfigId` (WSP-033) gives "No lists available" | True |
| The stock action bar of the copied page reads `actionConfigId`; no page JSON change needed | True |

## Hand fixes
None.

## Prompt problems found
None in this run. (Minor: the answer's command block writes `cd tests/prompt-v1.4/T8/A` from the repository root and then uses `../../../../prompt/tools`; that is right.)

## Records made
32 rows (ids in `ids.json`). Retrieved set `81970b908d4d3c711c8e679da17b6739`, local set `50d178ba83fc1b10d6401665eeaad37f`. Incident INC0010162 "UIBM X8 test A". Added: `record_page_export.xml`, `records.spliced.json`, `uibm_x8_workspace.xml` (+ manifest), `readback/`, `tester/`.
