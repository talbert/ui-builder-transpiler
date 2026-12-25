# T9 path A (update set XML), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: theme part pass, access part not run)

Tester run 2026-12-24, 23:12 to 23:26 Denver. dev435256, admin. Upload, Preview and Commit in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 6 reads of step 1 as the answer expects (below). |
| I | PASS | Retrieved set "UIBM K9 Themed" `88bb8f332d7aabcd8393924837b5c8a5`: Preview "Succeeded in 1 Second", Inserted 12, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `ed7ef0fe831ddb50d6401665eeaad3d0` complete; 12 `sys_update_xml` rows; `sys_update_set_log` 14 rows, all Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi` printed 11 commands, all with `-a pdi`. After running them: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL `now.uibm-k9.*`: active, `read`, admin_overrides true, decision_type allow, one role row with `itil` `282bf1fac6112285017366cb5f867469`. Registry `parent_app` empty, `root_macroponent` Portal App Shell `1e3d29d9ff9c321033b2ffffffffffa2`. |
| R | PASS (note) | `/now/uibm-k9/home` at 23:23: H1 "Themed page" at x 0, y 56; one button "Button" (80 x 32, class `-primary`, at x 0, y 110), background `rgb(0, 121, 107)` = #00796B, white text. Header bar 1456 x 56, background `rgb(38, 50, 56)` = #263238, no visible text or icon in it. A real click on the button does nothing, as the answer says. No console error. Note: heading and button touch the left edge of the window (no padding). |
| B | PASS (note) | The answer's editor URL opened at the first load (20 s). No repair prompt. Tree: Body > Heading 1, Button 1. Red badge "1": "Buttons need at least one event to work." (Button 1, Functionality). The answer does not warn about it. Save not pressed. |
| S | not run | |
| N | theme part PASS, access part not run | The theme did not reach the platform shell (below). Step 8 (users with and without `itil`) needs impersonation, which testers do not do. PLAN.md lists only T10 and T12 for the final N step, so T9 access stays untested unless it is added there. |

## Pre-flight, 23:12 to 23:14, global `now-sdk` with `-a pdi`
- Role `itil` = `282bf1fac6112285017366cb5f867469`, as in the file; no rebuild.
- Path `uibm-k9`, ACL `now.uibm-k9.*`, app config "UIBM K9 Themed", theme "UIBM K9 Themed Theme": no rows.
- The app config read first gave a connect timeout (10 s). I ran it again: no rows.
- Shell themes: 2 rows (below).
- I also tried to read the UI Builder version (not in the answer): `sys_store_app` and `sys_plugins` give 403. The version was not checked in this run.

## Does the theme change this experience only? (paths A and C)
| When (Denver) | `m2m_app_theme` of Unified Navigation `c86a62e2...` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 23:12 to 23:15 | `070175b4...` theme `fad87d2c...` order 0; `a5b075b4...` theme `31bf91ae...` order 1 | `0,128,163` / `3,45,66` |
| After A commit, 23:19 to 23:23 | same 2 rows | `0,128,163` / `3,45,66` |
| After C install, 23:25 to 23:26 | same 2 rows | `0,128,163` / `3,45,66` |

Each K9 theme has one row in `m2m_app_config_theme` (A `6897d92618ce4c869f68036196467f2b`, C `2cf4d308147746fa94537621e109c5e2`) and none in `m2m_app_theme`. Another new experience in the same session (UIBM K10 Restricted, both paths) shows primary `0,128,163`. Not tested: another experience on the Portal App Shell without its own theme.

## Hand fixes
None. The answer names the generator's folder; I ran the lines in this folder and corrected the path to `prompt/tools`, as the answer tells the user to do.

## Prompt problems found (none made a letter fail)
1. The editor's error badge for a button with no event is not mentioned in the prompt (no hit for "linter" or "at least one event"). P6 tells the model to write a button with no handler, so the answer should also warn of the red "1".
2. No page padding by default: content sits at x 0. Same as in v1.9.

## Notes
- The retrieved set shows Loaded 22:00:47. That is the time in the file, shown in the instance's display time zone, not the upload time.
- Not checked: the phone layout. A resize would have changed the Chrome window that all testers share.

## sys_ids created
The 12 rows of `records.json` (ids as written), retrieved set and local set as above. No incident changed.

## Files added in this folder
`readback/` (11 JSON files), `readback_commands.sh`.
