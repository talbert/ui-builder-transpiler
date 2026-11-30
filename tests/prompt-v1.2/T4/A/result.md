# T4 path A result (UIBM V4 Create, update set XML, prompt v1.2)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, N PASS, S not run. No hand fix.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 19:18 to 19:24 Denver time. Tester for T4/A (v1.2).

## Pre-flight (answer's table, all reads with `now-sdk query -a pdi`)
| # | Check | Result |
|---|---|---|
| 1 | `sys_scope` `scope=sn_ui_builder`, `version` | `30.1.12` |
| 2 | `sys_user_role` `name=itil` | `282bf1fac6112285017366cb5f867469` = the id in the file. No rebuild needed. |
| 3 | `sys_ux_page_registry` `path=uibm-v4^ORpathSTARTSWITHuibm-v4/` | no row |
| 4 | `sys_ux_data_broker_transform` and `sys_ux_data_broker` `api_name=global.UIBM V4 Create Incident` | no row in either table |
| 5 | `sys_ux_event` `event_nameINUIBM_V4_CREATE_OPEN_MODAL,UIBM_V4_CREATE_CLOSE_MODAL` | no row |
| 6 | the six components | 6 rows: Heading, Button, Custom, Input, Workspace App Shell, Page Template |

All easy. The instructions were enough.

## I (import)
- Upload by `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set` (the answer gives this URL and says why `sysparm_target` is needed). Retrieved set `b66f84c7ed6e01013995b0318659aca9` "UIBM V4 Create" (the sys_id comes from the file), state loaded.
- Preview: "Succeeded in 0 Seconds", Collisions 0, Total 16. `sys_update_preview_problem` for this set: 0 rows.
- Commit: "Succeeded in 1 Second". Local set `7738db6a83301b10d6401665eeaad3ab`, Global, state complete.
- Check 1: `sys_update_set_log` 18 rows, all status Info, no Error.
- Check 2: `sys_update_xml` 16 rows (= 16 expected).

## Q (rows as written)
`verify_readback.py records.json readback/`: ran the 13 read commands (alias `pdi`), then the tool again: 0 errors, 0 warnings, 0 notes, **RESULT: clean**.
Check 4: both ACLs (`now.uibm-v4.*` ux_route read, and broker `fa2a7cf6...` execute) are active, `admin_overrides` true, `advanced` false, `decision_type` allow. Both `sys_security_acl_role` rows name `itil`.

## R (runtime, admin)
- `/now/uibm-v4/home`: heading "UIBM V4 Create" and the button "New incident". No console error on load.
- Click "New incident": modal "New incident" with "Short description *" and "Save". Sizes by `getBoundingClientRect` over the shadow DOM: `input_1` 486x50, `button_2` 486x32 (not 0x0). (`custom_modal_1` itself is a `now-uxf-page-container` of 0x0; the dialog shows its children, so this is a wrapper size only.)
- Typed `UIBM V4 test A`, clicked inside the modal outside the field (blur), clicked Save: the modal closed and the message "Incident INC0010130 was created." showed (neutral outlined, check icon). `incident` `3598dbaa83301b10d6401665eeaad3bd` INC0010130, short description "UIBM V4 test A", created by admin, 19:21:39 Denver time.
- Console: at each Save (19:21:23 and 19:21:39) one exception from the platform shell, `TypeError: Cannot set properties of null (setting 'textContent')` in `/uxab/shell-bundle.jsdbx`. The page and the messages still worked. The answer promised "no console error" only for the page open (step 5), which held. Not counted as a failure; cause not followed up (the source is the shell bundle, not a page script).

## N (negative: empty Save)
Opened the modal, left the field empty, clicked Save: the modal closed and a red message "The short description must start with "UIBM V4"." showed (the broker guard refused the empty text). `incident` `sys_created_onRELATIVEGT@minute@ago@10` right after: 0 rows. No incident was made. PASS.
The answer's refusal check with `test without prefix` was **not run**: the test-data rule allows only short descriptions that start with "UIBM V". The empty Save goes through the same guard branch.

## B (editor, read-only)
Opened the answer's URL `/now/builder/ui/edit/experience/c7a54b0a75b0489fa1eedea51d575076/3b453d32b9094048abd4a0fd4c522e0c/c61d6e9896904a1e8ed10007286676c8`. This time the `<route>` place holds the route **sys_id** (the v1.1 prompt problem A-1 is fixed). The editor opened directly: no repair prompt, Save disabled, warning badge "1" (not opened), the usual "Did you know?" tip. Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its slots) and Button 2; Body > Heading 1, Button 1. No extra group node. Data resources: "UIBM V4 Create Incident 1"; client script "UIBM V4 Create Show result". Experience overview: Global, Workspace App Shell, Roles `itil`, one page "UIBM V4 Create Home(1)" (Landing). No Save pressed.

## S
Not run (no editor change was natural for this run).

## Check 8 (access by impersonation)
Not run: testers share one browser session and must not impersonate (PLAN.md). The final step of the rerun checks access.

## The answer's untested guesses
| Guess | Result |
|---|---|
| `itil` sys_id `282bf1fa...` | Same on the target. |
| Path A `sys_ux_event` rows with the Section 7.6 fields only | Import clean, Q clean, both events fire (open and close). Works. |
| P40 mutating transform broker that returns `{ok, number, sys_id, message}`, with own broker and result scripts | Works: the incident is made and the number reaches the client script. |
| `MAP_CONTAINER` payload with a state binding on a transform `EXECUTE` | Works: the typed text reached the broker. |
| Data resource `eventMappings` for `sn_uxf.DATA_OP_SUCCEEDED` (A.1 form with the other event name) | Works: the client script runs and the close event fires. |
| Notification `status` `critical` | Works: red message. |
| Icon `circle-check-outline` | Shows a check icon on the success message. The icon on the critical message is a circle "i"/exclamation icon; not checked by name. |
| `VALUE_SET` fires on blur, before the Save click | Works when the tester clicks outside the field before Save. Pressing Enter not tried. |
| Modal closes after the save, also after a refusal | Yes, both times. |
| Broker ACL role `itil` (not `canvas_user`) | Row as written; admin passes. Non-admin not run. |
| Text stays in the Input after a save | Not checked. |

## Hand fixes
None.

## Prompt problems found
None new in the run. The generator's own list (gen-notes, read after the results) names gaps in sections 7.6/3.7 (no `sys_ux_event` template for path A), 13.2 P40/P25/P43/P22, 11.4 (broker ACL role), 3.8/5.2 ACC-037 (no rebuild command), Section 0 vs 2.1 (`sys_policy`), and the prompt size (696 KB, not readable in one context). Each guess it made there worked on the instance (table above), so these are missing text, not wrong text.
Small note for 14.3: the console shows a shell-bundle `textContent` exception at each `ADD_NOTIFICATIONS`; if the prompt says "no console error" after a message, it should allow this platform error.

## sys_ids created
All 16 rows of `records.json` (sys_ids as written), plus:
| Table | sys_id |
|---|---|
| `sys_remote_update_set` | `b66f84c7ed6e01013995b0318659aca9` |
| `sys_update_set` (local) | `7738db6a83301b10d6401665eeaad3ab` |
| `incident` | `3598dbaa83301b10d6401665eeaad3bd` (INC0010130, "UIBM V4 test A") |

The session's current application (Global) and update set (Default [Global]) were not changed. My Chrome tab was closed at the end. Added in this folder: `readback/`.
