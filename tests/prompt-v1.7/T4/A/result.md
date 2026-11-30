# T4 path A (update set XML), result

**Status: PASS** (I, Q, R, B, N). S not run.

Tester run 2026-11-30, about 13:20 to 13:27 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All reads as expected (see below). |
| I | PASS | Upload, Preview: Succeeded, Collisions 0, Total 18, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set complete, 18 `sys_update_xml` rows, 20 log rows, 0 rows with a status other than Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R | PASS | Page shows "New incident". The modal opens; its body shows the field (`now-input` 486x50) and Save (`now-button` 486x32, inner button 65x32). Typed "UIBM N4 test A", Save: the modal closed and the message "Incident INC0010185 was created." showed (neutral outline). INC0010185 is in the incident table with that short description. No console error. When the modal opened again, the field was empty. |
| B | PASS | Editor URL from the answer (route sys_id in the route place) opened with no repair prompt and no banner. Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its own slot nodes end, start, label-end, label-inline, caret, label-start) and Button 2; Body > Button 1. No extra group node. 1 warning: "This data broker is not eligible for early evaluation" (Performance) on Create Incident 1. Not saved. The first open took about 60 s of "Loading...". |
| S | not run | No natural change for this test. |
| N | PASS | Empty Save: a red message "Type a short description first." and the modal stays open; no incident made (incident read before and after). |

## Pre-flight (answer step 0)
The answer's default is list URLs. A global `now-sdk` answers (`now-sdk --version` = 4.14.2), so I used the answer's `now-sdk -a pdi` form (its A9 alternative).
- `sn_ui_builder` version 30.1.12.
- `itil` = `282bf1fac6112285017366cb5f867469` (as written in the file, no sed needed).
- Registry `uibm-n4`: one row, `f78fd997f3e34aabaf24f9dafa68635c` in scope `09c19e3baecb4689d504a143a1e52571` (the T4/C app, installed a few minutes before). The answer says a row under `/x/<code>/` is no clash. Correct: import and runtime had no clash.
- App config name, broker `api_name`, event names `UIBM_N4_`, route ACL `now.uibm-n4.*`: all empty.
- Components Button, Input, Custom: 3 rows.

## Apply
Upload by `/upload.do?...`, retrieved set `bd81f8587ce6ff062a719f5e99563e1f` (its `sys_created_on` shows 20:07:21 UTC = 13:07 Denver: the time comes from the XML file, not from the upload). Preview, Commit. Local set `b1cf47b283b49b10d6401665eeaad3b6`.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Broker with `GlideRecordSecure` + `canCreate()` | Works for admin (INC0010185). |
| Input `value` bound to state, cleared after create | Works: the field was empty when the modal opened again. |
| Close target on every `DATA_OP_SUCCEEDED` | Not seen as a problem; the empty case is stopped in the client script before the broker, so it was not reached. |
| `sn_uxf.DATA_OP_FAILED` mapping | Not tested (no failure case for admin). |
| `sys_ux_event` rows with the Section 7.6 fields | Import clean, read back clean, open and close of the modal work. |
| Success message is neutral with a check icon | Neutral outlined message seen. |
| `VALUE_SET` on blur before Save | Works: the typed text reached the broker. |

## Not done
- Check 8 (access by impersonation): testers must not impersonate (shared session). Left to the final N step.
- Check 9 (clean-up): optional, not done.

## Hand fixes
None.

## Prompt problems found
None new. Small note: the default read path (list URLs, "save the page as the file") is heavy for a person; the `now-sdk -a pdi` alternative worked well.

## Files and alias
`readback_global_cmds.txt`: 12 commands, all with `-a pdi`. No placeholder alias in any file. Added: `readback/` (12 files).

## Session state
The banner showed "Application scope: Global, Update set: Default [Global]" before and after; I did not change them.

## Records left on the instance
The 18 rows of `records.json`, retrieved set `bd81f8587ce6ff062a719f5e99563e1f`, local set `b1cf47b283b49b10d6401665eeaad3b6`, incident INC0010185 ("UIBM N4 test A").
