# T4 path C (Fluent), result

**Status: PASS.** Pre-flight, I, Q, R, B, N PASS. S not run.

Tester run 2026-11-30, about 15:34 to 15:42 Denver. dev435256, UI Builder 30.1.12, admin. Project run in place: `tests/prompt-v1.9/T4/C/project`. SDK 4.14.3 (from the template).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` scope `x_906694_uibm_h4` or name "UIBM H4 Fluent": empty; `sys_scope` `x_906694_uibm_h4`: empty. Step 1: `sn_ui_builder` 30.1.12; company code 906694; registry path `uibm-h4` (and children): empty; ACL `x.906694.uibm-h4.*`: empty; broker `api_name` with "UIBM H4": empty; `itil` one row. |
| I | PASS | `npm install` exit 0. `npm run new-scope-id`: `82db42fe057a50863c30300693c61732`. `npx now-sdk build`: "Build completed successfully", `grep ERROR`: nothing, 18 files in `dist/app/update`, no delete folder; `xml_to_records.py` + `check_page.py`: RESULT clean (1 note CP17, as the answer said). `npx now-sdk install -a pdi`: "Installation completed" (15:35). syslog "Duplicate entry" in the last 30 minutes: empty. `sys_metadata` in the scope: 18 rows (as the answer said). |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` printed 12 commands (all `npx now-sdk query ... -a pdi`, saved as `readback_commands.txt` one folder up); I ran them from the project, then the tool again: 0 errors, 0 warnings, 2 notes V02 (role bound by name `itil`, expected by the answer), RESULT clean. Route ACL `x.906694.uibm-h4.*` and broker ACL `2da0688e...`: active, `read` / `execute`, allow, role `itil`. |
| R | PASS | `/x/906694/uibm-h4/home` shows "New incident". Modal "New incident"; body shows the field (input_1 486x50, inner input 468x30) and Save (button_2 486x32). Typed "UIBM H4 test C", Save: the modal closed and "Incident INC0010205 was created." showed. INC0010205 has that short description. No console error. |
| B | PASS (note) | Editor URL from the answer opened, no repair prompt. Banner: "Different application scope. The page is in UIBM H4 Fluent." with "Edit in original scope" (as the answer said). Tree: Overlays > Modals > Custom modal 1 > Input 1, Button 2; Body > New incident; no extra group node. 1 warning badge. Save grey; not saved. |
| S | not run | No natural change for this test. |
| N | PASS | Strict order on one page load (see below). |

## N, step by step (count of "UIBM H4" incidents; INC0010204 is from T4/A)

| Step | What I did | Field empty on open? | Result | Count before / after |
|---|---|---|---|---|
| 1 | Open, type "UIBM H4 test C", Save | yes | modal closed, "Incident INC0010205 was created." | 1 / 2 |
| 2 | Close the message, open again, Save empty | yes | red "Type a short description first."; modal stays open | 2 / 2 |
| 3 | Type "UIBM H4 test C2", X, open again, Save empty | yes | no incident (the red message from step 2 was still on screen, so I repeated): close modal and message, open, type "UIBM H4 test C3", X, open (field empty), Save: a **new** red message showed, no incident | 2 / 2 |
| 4 | Reload, open, Save empty | yes | red message, no incident; no console error | 2 / 2 |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| STATE-006! (c): clear the state as the first target of the open button | **Works** (step 3). |
| Close the modal from the success script by `api.emit('MODAL_SELECTED_RELAY_<page>', {... showModal: false})` | **Works**: the modal closed after the good Save. |
| Cross-scope insert into Global `incident` from the `x_` broker | Works as admin (INC0010205). As a non-admin `itil` user: not tested (no impersonation). |
| `isSaving` stays on after a transport failure | Not tried (no failure made). |
| `success` message not green | Yes: neutral outlined. |
| Access check (impersonation) | Not done: testers must not impersonate. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T4-9a | Same as T4/A: a repeated identical message re-uses the one alert, so the check should say "close the red message first". | Section 7.6 check text |
| T4-9c | (answer's notes, now answered) On path C the relay close from a script (`api.emit` of the relay with `showModal` false) works; the prompt can state it as tested and say which modal form path C uses. | Section 7.6, P56, EVT-003! |

## Files and alias
Every `now-sdk` command in `answer.md` has `-a pdi` (the build has none, as it runs offline). `now.config.json` has no alias. Added: `npm-install.log`, `build.log`, `install.log`, `dist/`, `target/`, `package-lock.json`, `readback/`, `../readback_commands.txt`, this file. `node_modules` deleted.

## Records left
App `82db42fe057a50863c30300693c61732` "UIBM H4 Fluent" (18 rows), rollback context `d75eefb2837c9b10d6401665eeaad3a8`. Incident INC0010205.
