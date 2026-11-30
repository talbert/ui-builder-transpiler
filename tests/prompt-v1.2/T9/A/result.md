# T9 path A (update set XML), prompt v1.2, result

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N PASS (shell theme part). No hand fix.

Tester run 2026-11-29, about 19:22 to 19:30 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome (own tab, closed at the end). Pre-flight and read-back with `now-sdk query -a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set` (about 19:25). Retrieved set "UIBM V9 Themed" `f21d6407887f9e625aab2d0646cd96c7`. Preview: "Succeeded", Collisions 0, Total 12, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second" (about 19:26). Local set `7e89976283701b10d6401665eeaad3b6`, state complete, 12 `sys_update_xml` rows; `sys_update_set_log` 14 rows, all Info, no Error (as the answer said: 12 + start and end). |
| Q | PASS | `verify_readback.py records.json readback/`: 0 errors, 0 warnings, 0 notes, RESULT clean (12 rows). ACL `now.uibm-v9.*`: active true, admin_overrides true, decision_type allow; role row `itil`. Registry `4d587591…`: `parent_app` empty, `root_macroponent` Portal App Shell `1e3d29d9…`, scope global. |
| R | PASS | `/now/uibm-v9/home` as admin (19:27): title "UIBM V9 Themed Home \| UIBM V9 Themed \| ServiceNow"; served alone (no Unified Navigation element). H1 "Themed page". One button "Button" (80 x 32 px): computed `background-color` `rgb(0, 121, 107)` = #00796B, text white. Page header `.sn-canvas-header-container` (1512 x 56 px): computed `background-color` `rgb(38, 50, 56)` = #263238. Root variables: `--now-color--primary-1` = `0, 121, 107`; `--now-canvas-header-container--background-color` = `38, 50, 56`. No console error after a reload. Screenshot: dark blue-grey bar on top, teal button. |
| B | PASS | Read-only, the answer's URL `/now/builder/ui/edit/experience/4d58759122ab4fe588200e2658ae6643/3f6ce4934a474f71bdc3dba219b53c52/4d922d566b0b49679a1a47c606e1a523` (registry / route sys_id / screen). The page opened after about 30 s of "Loading...". No repair prompt, no scope banner (Global). Tree: Body > Heading 1, Button 1; no extra group node. Canvas shows the heading and the teal button. Red badge "1" (in T9/C it reads "Buttons need at least one event to work"; expected, the button has no handler). Save not pressed. The v1.1 editor URL problem (route name in the middle) is fixed: the answer now prints the route sys_id. |
| S | not run | No natural change for this page. |
| N | PASS (theme part) | The platform shell theme did not change (table below). The access checks with a non-admin user were not run: testers must not impersonate (the final impersonation step of the PLAN does T10 and T12 only). |

## Pre-flight (all read-only, 19:22 Denver)
| # | Check | Result |
|---|---|---|
| 1 | `itil` sys_id | `282bf1fac6112285017366cb5f867469` (same as the file; no rebuild needed) |
| 2 | path `uibm-v9` free | 0 rows in `sys_ux_page_registry` |
| 3 | UI Builder version | `sn_ui_builder` 30.1.12 |
| 4 | Platform rows | Portal App Shell, Heading, Button (3 rows); Default theme `a3097952…` (1 row) |
| 5 | Shell theme baseline | see the table below |
Tool runs of the answer, repeated by the tester: `check_page.py records.json` clean (0/0/0); `check_update_set.py` 0 errors, 1 warning (U12, `parent_app` empty, expected), 1 note (U13). 12 `sys_update_xml` rows in the file.

## Shell theme (Coral) before and after
| When | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` / `--now-canvas-header-container--background-color` |
|---|---|---|
| Before (19:22) | `070175b4…` theme Coral `fad87d2c…` order 0; `a5b075b4…` theme Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` / (not set) |
| After T9/C install and T9/A commit (19:28) | same 2 rows | `0,128,163` / `3,45,66` / (not set); screenshot shows the dark navy Coral bar |

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Theme shows only on this experience, page served alone on Portal App Shell `[TEST PV1-T9, PV11-T9]` | Confirmed: theme on the page, shell unchanged, no Unified Navigation frame. |
| Header colour by `--now-canvas-header-container--background-color` | Worked: `rgb(38, 50, 56)`. |
| Set A `chrome_header` / `chrome_footer` values do not stop the header | Header drawn, 1512 x 56 px. |
| U12 warning (`parent_app` empty) is expected | Yes; import clean. |
| Button with no handler | Renders; editor shows the linter badge only. |
| `itil` base-system id | Correct on this instance. |
| Access as `itil` user / `canvas_user` user | Not run (no impersonation allowed for testers). |

## Hand fixes
None.

## Prompt problems found
None new. The v1.1 problem V11-T9-1 (route name in the editor URL, EXP-015) is fixed in this answer.
Small note (not a failure): the retrieved set's "Loaded" time and the rows' `sys_created_on` come from the file (2026-11-30 02:06:53 UTC = 19:06 Denver, the time the generator wrote the file), not from the upload time. A tester who looks for "a new retrieved set" by its Loaded time may think the upload did not work. Seen also in other tests; it is how `to_update_set.py` writes the file (Section 14 / tools).

## sys_ids created
All 12 rows of `records.json` (ids as written), plus:
| What | sys_id |
|---|---|
| `sys_remote_update_set` | `f21d6407887f9e625aab2d0646cd96c7` |
| `sys_update_set` (local, complete) | `7e89976283701b10d6401665eeaad3b6` |
| registry / app config / route / screen | `4d58759122ab4fe588200e2658ae6643` / `7855c03bc0764b85b090474d9a376a92` / `3f6ce4934a474f71bdc3dba219b53c52` / `4d922d566b0b49679a1a47c606e1a523` |
| theme / `m2m_app_config_theme` | `38ce92a1b01a49e18c316fbc81015a37` / `fef9856114a4481d8256a4e7f1c0326b` |

No incident was read or changed. The session's current application and update set were not changed.

## Files changed in this folder
Added `readback/` (12 query results) and this `result.md`.
