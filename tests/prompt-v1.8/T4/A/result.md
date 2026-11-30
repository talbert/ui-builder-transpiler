# T4 path A (update set XML), result

**Status: FAIL (N).** I, Q, R, B PASS. S not run.

Tester run 2026-11-30, about 14:22 to 14:32 Denver. dev435256, UI Builder 30.1.12, admin. A global `now-sdk` (4.14.2) answered `--version`, so I used the answer's "easier option": the `now-sdk query ... -a pdi` reads and `readback_global.sh`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sn_ui_builder` 30.1.12. `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). Registry path `uibm-j4` (and children): empty. Route ACL `now.uibm-j4.*`: empty. Broker `api_name` `global.UIBM J4 Create Incident`: empty. App config "UIBM J4 Create" in Global: empty. Events `UIBM_J4_OPEN_MODAL` / `UIBM_J4_CLOSE_MODAL`: empty. |
| I | PASS | Upload in Chrome (my own tab). Retrieved set `4401d4d7002e23872c08cf505f5aa519`. Preview "Succeeded", Collisions 0, Inserted 17, Total 17; 0 rows in `sys_update_preview_problem`. Commit OK. Local set `c11ed3f683789b10d6401665eeaad3c2` (complete): 17 `sys_update_xml` rows; `sys_update_set_log` 19 rows, all Info (the answer said "2 more rows than the file": right). |
| Q | PASS | `bash readback_global.sh` (12 commands, all with `-a pdi`), then `verify_readback.py records.json readback --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL check 4: both ACLs active, admin_overrides true, decision_type allow; route ACL `read`, broker ACL `execute`; two role rows, both `itil`. |
| R | PASS | `/now/uibm-j4/home` shows "New incident". The modal opens with header "New incident"; its body shows the field (`now-input` input_1 486x50) and Save (`now-button` button_2 486x32). Typed "UIBM J4 test A", clicked Save directly (no Tab): the modal closed and "Incident INC0010193 was created." showed (neutral outline). INC0010193 has short description "UIBM J4 test A". No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen sys_id) opened, no repair prompt. Tree: Overlays > Modals > Custom modal 1 > Input 1, Button 2; Body > Button 1. No extra group node. 1 warning badge (not opened). Save stays grey. Not saved. A "Did you know?" tip shows; not clicked. |
| S | not run | No natural change for this test. |
| N | **FAIL** | Done as the answer's check 5 says, after the first Save: open the modal again, empty the field, click outside it, Save. Result: the modal closed and "Incident INC0010194 was created." showed. INC0010194 has short description "UIBM J4 test A" (the last text). So an "empty" Save made an incident. On a freshly loaded page (no Save before), an empty Save works: red message "The incident was not created: Short description is empty", no incident. |

## Why N fails (cause)
The page keeps the last text in the client state `shortDescription`, but the Input does not keep it. When the modal opens again, the field is empty (the answer guessed "the modal keeps the typed text": wrong). The user cannot "empty" an already empty field, so no `NOW_INPUT#VALUE_SET` fires and the state keeps the old text. I also typed "x", deleted it, and clicked outside: still no state change, the next Save made INC0010196 with the old text "UIBM J4 test A2" (after INC0010195 "UIBM J4 test A2" made on purpose). The input's change event fires only when the value at blur differs from the value at focus (both empty here).

The answer named the risk ("a second Save without a new text creates a second incident") but did not fix it, and its own check 5 expects the opposite.

## Fix tried, to learn (makes N FAIL; it is not a pass)
| Row | Field | Before | After |
|---|---|---|---|
| `sys_ux_client_script` `8760ccf0f22546e5aef4f79d99a32d89` ("UIBM J4 Create Show result") | `script` | `if (out.ok) {` then the success message | `if (out.ok) {` then `api.setState('shortDescription', '');` then the success message |

With the fix: "UIBM J4 test A fix" made INC0010203; then open the modal again, Save with the empty field: red message, no incident. **I put the original script back** after the test (length 768 again). Both PATCHes ran by the Table API from my tab and were written to the Global update set "Default" `0f069bb055b703102ca070799200e85d` (`sys_update_xml` `899f13f283b89b10d6401665eeaad3d5`). I did not change the session's current application or update set (it showed Global / Default all the time).

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `EXECUTE` payload on a transform broker as a `MAP_CONTAINER` with a `STATE_BINDING` | Works: the broker got the typed text. |
| Close the modal from the broker's `DATA_OP_SUCCEEDED` mapping (page event to `MODAL_SELECTED`) | Works: the modal closed after each Save, also on `ok: false`. |
| `VALUE_SET` on blur comes before the Save click | Works (Save clicked straight after typing). |
| Success message is neutral with a check icon | Neutral outlined message seen. |
| "The modal keeps the typed text after a save" | **Wrong.** The field is empty when the modal opens again; only the state keeps the text. This is the N failure. |
| Empty-field message is red | Yes, on a fresh page. |
| Check 7 (impersonation) | Not done: testers must not impersonate. |

## Hand fixes
None needed for I, Q, R, B. N needs the fix above (state reset after success, or bind the Input `value` to the state as the v1.7 answer did).

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T4-8a | A modal create form that writes the Input value to client state (P43) must clear that state after success (or bind the Input `value` to the state). The reopened modal shows an empty field while the state keeps the old text, and clearing an empty field sends no `VALUE_SET`. The prompt should say so in P43 / P56 and make the reset part of the pattern. The v1.7 answer did this (value bound to state, cleared after create); v1.8 dropped it. | P43, P56, Section 7.6 |
| T4-8b | The answer's limits list guessed "the modal keeps the typed text". The prompt should state the tested fact: a Custom modal's child Input is empty when the modal opens again. | P56 |

## Files and alias
Every `now-sdk` command in `answer.md` and `readback_global.sh` has `-a pdi`. No placeholder alias. Added: `readback/`.

## Test incidents made
INC0010193 "UIBM J4 test A", INC0010194 "UIBM J4 test A" (the failed empty Save), INC0010195 and INC0010196 "UIBM J4 test A2" (the second one from the type-and-delete probe), INC0010203 "UIBM J4 test A fix".
