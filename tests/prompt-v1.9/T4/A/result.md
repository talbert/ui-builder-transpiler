# T4 path A (update set XML), result

**Status: PASS.** Pre-flight, I, Q, R, B, N PASS. S not run.

Tester run 2026-11-30, about 15:34 to 15:42 Denver. dev435256, UI Builder 30.1.12, admin. The answer left A9 (global `now-sdk`) open and gave list URLs as the default and the global `now-sdk` reads as the option. A global `now-sdk` (4.14.2) answers on this Mac, so I used the option, always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 0.1 `sn_ui_builder` 30.1.12. 0.2 registry path `uibm-h4` (and children): empty. 0.3 ACL `now.uibm-h4.*`: empty. 0.4 broker `api_name` with "UIBM H4": empty. 0.5 `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild). 0.6 app config "UIBM H4 ...": empty. 0.7 events `UIBM_H4_OPEN_MODAL` / `UIBM_H4_CLOSE_MODAL`: empty. |
| I | PASS | Upload in Chrome (my own tab). Retrieved set `1d17c402876f61aff87110fccbe4c2a5`. Preview "Succeeded", Collisions 0, Total 17; 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `4f7ea7f2837c9b10d6401665eeaad301` (complete): 17 `sys_update_xml` rows; `sys_update_set_log` 19 rows, all Info (the answer said "2 more": right). |
| Q | PASS | `verify_readback.py records.json readback --global --alias pdi` printed 12 commands (all with `-a pdi`, saved as `readback_global.sh`); I ran them, then the tool again: 0 errors, 0 warnings, 0 notes, RESULT clean. Check 3: both ACLs active, `admin_overrides` true, `decision_type` allow; route ACL `read`, broker ACL `execute`; two role rows, both `itil`. |
| R | PASS | `/now/uibm-h4/home` shows "New incident". The modal "New incident" opens; body shows the field (`now-input` input_1 486x50, inner input 468x30) and Save (`now-button` button_2 486x32). Typed "UIBM H4 test A", clicked Save: the modal closed and "Incident INC0010204 was created." showed (neutral outlined). INC0010204 has that short description. No console error. |
| B | PASS | Editor URL from the answer (registry / route sys_id / screen sys_id) opened, no repair prompt. Tree: Overlays > Modals > Custom modal 1 > Input 1 (its slots), Button 2; Body > New incident. No extra group node. 1 warning badge (not opened). Save stays grey; not saved. A "Did you know?" tip shows; not clicked. |
| S | not run | No natural change for this test. |
| N | PASS | Strict order on one page load (see below). |

## N, step by step (count of "UIBM H4" incidents by `now-sdk query incident -a pdi`)

| Step | What I did | Field empty on open? | Result | Count before / after |
|---|---|---|---|---|
| 1 | Open, type "UIBM H4 test A", Save | yes | modal closed, "Incident INC0010204 was created." | 0 / 1 |
| 2 | Open again, Save with the field empty | yes (value "") | red "Type a short description, then press Save."; modal stays open | 1 / 1 |
| 3 | Type "UIBM H4 test A2", close with X, open again, Save empty | yes | no incident. My first click was not clear proof (the same red message was still on screen), so I did it again on the same page load after closing the messages: type "UIBM H4 test A3", X, open (field empty), Save: the red message showed again | 1 / 1 |
| 4 | Reload, open, Save empty | yes | red message, no incident; no console error | 1 / 1 |

Note: after "type, X, open again" the field shows the Input's own red "Field is required" under it (the bound value went from text to ""). This is cosmetic; Save still gives the page's red message and makes no incident.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| STATE-006! (c): clear `shortDescription` as the first target of the open button | **Works.** After typing and closing with X, the reopened field is empty and an empty Save makes nothing. |
| `sn_uxf.DATA_OP_FAILED` mapping on the transform broker | Not tried (no failure was made). |
| Modal closes after every `DATA_OP_SUCCEEDED` | Closed after the good Save. The `ok: false` case was not made. |
| Save `disabled` bound to `isSaving` | Save worked again after each step; no stuck button seen. |
| `GlideRecord` insert in the broker | Works (INC0010204). |
| `success` message is neutral, not green | Yes: neutral outlined message ("Alert level:" empty). |
| Check 8 (impersonation) | Not done: testers must not impersonate. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T4-9a | When the same message text is shown twice, the page keeps the one alert element; a tester (and the answer's check) cannot see that the second empty Save ran unless the first message is closed first. Add "close the red message before the next empty Save" to the check text. | Section 7.6 check text, CHK |
| T4-9b | (from the answer's own notes, confirmed here) `DATA_OP_FAILED` for a transform broker is still not described. | P41, Section 7.6 |

## Files and alias
Every `now-sdk` command in `answer.md` has `-a pdi`. No placeholder alias. Added: `readback/`, `readback_global.sh`, this file.

## Other notes
The session showed "Application scope: Global, Update set: Default (Global)" all the time; I did not change it. I opened and closed my own Chrome tab.
