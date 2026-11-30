# T4 path A result (UIBM Q4 Create, update set XML, prompt v1.1)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, N PASS, S not run. No hand fix.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 15:03 to 15:12 Denver. Tester for T4 (v1.1).

## Pre-flight (answer's table, all reads)
| # | Check | Result |
|---|---|---|
| 1 | `sys_user_role` `name=itil` | `282bf1fac6112285017366cb5f867469` = the id in the file. Step 0 not needed. |
| 2 | `sys_ux_page_registry` `path=uibm-q4^ORpathSTARTSWITHuibm-q4/` | no row |
| 3 | `sys_ux_data_broker_transform` / `sys_ux_data_broker` with "UIBM Q4" | no row |
| 4 | `sys_scope` `scope=sn_ui_builder`, `version` | `30.1.12` (this form is readable by `now-sdk query`; the v1.0 `sys_store_app` form was 403) |
| 5 | the three components | 3 rows: Button, Input, Custom |

## I (import)
- First try: `upload.do?sysparm_referring_url=sys_remote_update_set_list.do` showed "File uploaded, use ... to access it" and made **no** `sys_remote_update_set` row. This was a tester/browser problem, not the file: a second upload by the "Import XML" page (`upload.do?...&sysparm_target=sys_remote_update_set`) loaded the set. Not counted against the run.
- Retrieved set `11255b5cb571e60cd190f623219c8e73` "UIBM Q4 Create". Preview: "Succeeded in 1 Second", Collisions 0, Total 18. (One reload was needed because another tester's commit was running: "Update set preview and commit are unavailable because another ...".)
- Commit: "Succeeded in 1 Second". Local set `d45e5aea8338d710d6401665eeaad3c9`, state complete.
- Check 2: `sys_update_set_log` 20 rows, all status Info, none Error.
- Check 3: `sys_update_xml` 18 rows (= 18 expected).

## Q (rows as written)
`verify_readback.py tests/prompt-v1.1/T4/A/records.json tests/prompt-v1.1/T4/A/readback --alias pdi`: ran the 14 read commands, then the tool again: 0 errors, 0 warnings, 0 notes, **RESULT: clean**.
Check 5: both ACLs active, `admin_overrides` true, `decision_type` allow (`now.uibm-q4.*` read; broker sys_id execute); both role rows name `itil`.

## R (runtime, admin)
- `/now/uibm-q4/home`: one button "New incident"; no console error.
- Click "New incident": modal "New incident" with the field "Short description *" and the button "Save". Sizes by `getBoundingClientRect` over the shadow DOM: `input_1` 486x50, `button_2` 486x32 (not 0x0). The v1.0 failure (empty modal) is gone.
- Typed `UIBM Q4 test A`, clicked outside the field, clicked Save: the modal closed and the message "Incident INC0010111 was created." showed (neutral outlined look, as the answer said). `incident` `0ede5eae8338d710d6401665eeaad345` INC0010111, short description "UIBM Q4 test A", created by admin (check 9).
- Small note: `button_1` "New incident" is 1512 px wide (full width of the body); the answer did not promise a width.

## N (negative)
Opened the modal, left the field empty, clicked Save: a yellow warning "Type a short description first, then click outside the field." showed and the modal stayed open. No new incident (query `sys_created_onRELATIVEGT@minute@ago@20` showed only other testers' Q8 rows). PASS.
Check 10 (text "test without prefix") was **not run**: the test-data rule allows only short descriptions that start with "UIBM Q", and that check would create a row without the prefix if the guard failed.

## B (editor, read-only)
- The answer's URL `/now/builder/ui/edit/experience/5b80c8ec7d5b446bb6fda6ad5561ac17/home/e1cec76c27f94c8783191be60bcbbcde` (route **name** `home`) did not open the editor: UI Builder went to the experience overview `/now/builder/ui/experience/5b80...` (page list "UIBM Q4 Create Home(1)", Global, Workspace App Shell, Roles `itil`).
- With the route **sys_id** (`.../5b80c8ec7d5b446bb6fda6ad5561ac17/c25b5be365c94acdae098b6f8dfa116c/e1cec76c27f94c8783191be60bcbbcde`) the editor opened: no repair prompt, Save disabled, warning badge "1" (not opened). Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its slots) and Button 2; Body > Button 1. **No extra group node** ("input_1" / "button_2") as in v1.0. Data resources: UIBM Q4 Create Incident 1; three client scripts. No Save pressed. B = PASS (the URL problem is a prompt problem, see below).

## S
Not run (no editor change was natural for this run).

## The answer's untested guesses
| Guess | Result |
|---|---|
| 1. `itil` sys_id `282bf1fa...` | Same on the target. |
| 2. `sys_ux_event` rows on path A (A.6 fields + `description`) | Import clean; Q clean; the events fire. Works. |
| 3. Modal open by a handled page event straight to `MODAL_SELECTED` (Z2-G-P18), close by the same from a data resource mapping | Works: opens on click, closes after the server answer. No relay row and no screen mapping needed. |
| 4. Notification statuses `warning`, `critical`, empty `icon` | `warning` with `icon` '' shows a yellow message with no icon; `success` is neutral outlined. `critical` not seen (no failure happened). |
| 5. `VALUE_SET` on blur | Works when the tester clicks outside before Save. |
| 6. Route ACL refusal for a user without `itil` | Not run (no impersonation in this test). |
| 7. Broker `execute` ACL with `itil` | Row as written; admin passes. Non-admin not run. |
| Server prefix guard (default 1) | Not run (see N). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | The editor URL in the checks is written `/now/builder/ui/edit/experience/<registry>/<route>/<screen>`, and the answer filled `<route>` with the route name `home`. That opens the experience overview, not the page. The value must be the `sys_ux_app_route` **sys_id**. Say "route sys_id" in 14.3 (Editor row), 14.4 and EXP-015. | 14.3, 14.4, EXP-015 |
| A-2 | Page name in the overview showed "UIBM Q4 Create Home(1)". Not a failure; cause not checked. | - |

## sys_ids created
All 18 rows of `records.json` (sys_ids as written), plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `11255b5cb571e60cd190f623219c8e73` |
| `sys_update_set` (local) | `d45e5aea8338d710d6401665eeaad3c9` |
| `incident` | `0ede5eae8338d710d6401665eeaad345` (INC0010111, "UIBM Q4 test A") |

The session's current application (Global) and update set (Default [Global]) were not changed. Added in this folder: `readback/`.
