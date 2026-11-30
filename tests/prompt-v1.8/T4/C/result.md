# T4 path C (Fluent), result

**Status: FAIL (N).** Pre-flight, I, Q, R, B PASS. S not run.

Tester run 2026-11-30, about 14:22 to 14:32 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3 (project). Every `now-sdk` command ran with `-a pdi` (the answer already has it on each query and install).

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` (scope `x_906694_uibm_j4` or name "UIBM J4 Fluent") and `sys_scope`: both empty, so free. Reads: registry `uibm-j4` (and children) empty, route ACL `x.906694.uibm-j4.*` empty, broker `api_name` empty, `itil` one row `282bf1fac6112285017366cb5f867469`. |
| I | PASS | `npm install`, `npm run new-scope-id` (new scopeId `b8846c307974d1a7c16ef76a8e272ae3`), `npx now-sdk build`: "Build completed successfully", `grep ERROR` empty, no delete folder, 18 files. `check_page.py dist/built-records.json`: clean (1 note CP17). `npx now-sdk install -a pdi`: "Installation completed" (14:23). `syslog` "Duplicate entry" last 15 min: empty. `sys_metadata` in the app: 18 rows (as the answer says). |
| Q | PASS | `readback_commands.txt` (12 commands, all `-a pdi`), then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes V02 (the two `Acl()` role rows are under other sys_ids, role `itil`; the answer said to expect this). RESULT clean. |
| R | PASS | `/x/906694/uibm-j4/home` shows "New incident". The modal opens; its body shows the field (`now-input` input_1 486x50) and Save (`now-button` button_2 486x32). Typed "UIBM J4 test C", clicked Save directly: the modal closed and "Incident INC0010197 was created." showed. INC0010197 has that short description. |
| B | PASS | Editor URL from the answer opened after about 30 s, no repair prompt. Banner: "Different application scope. The page is in UIBM J4 Fluent." with the button "Edit in original scope". Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its slot nodes end, start, label-end, label-inline, caret, label-start) and Button 2; Body > Button 1. No extra group node. 1 warning badge (not opened). Not saved. |
| S | not run | Path C: the answer says do not Save. Banner text above. |
| N | **FAIL** | Done as the answer's table says, after the Save check: open the modal, clear the field, Save. Result: the modal closed and "Incident INC0010198 was created." showed, short description "UIBM J4 test C" (the last text). On a freshly loaded page, an empty Save works: red message "Type a short description first.", the modal stays open, no incident. |

## Why N fails (cause)
Same as T4/A. `cs_save` reads `api.state.shortDescription`, and nothing clears that state after a create. The modal's Input is empty when it opens again, so "clear the field" changes nothing, no `VALUE_SET` fires, and the state keeps the old text. The answer's limit 4 guessed "a second New incident may show the old text": wrong, the field is empty and only the state is old.

No fix tried on path C (the same fix was proved on T4/A: `api.setState('shortDescription', '')` after success).

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Cross-scope insert from the `x_` broker into Global `incident` (admin) | Works. Non-admin `itil` check not done (testers must not impersonate). |
| `sn_uxf.DATA_OP_FAILED` mapping | Not reached (no server failure for admin). |
| `VALUE_SET` on blur before the Save click | Works. |
| "Input keeps its text after the modal closes" | **Wrong.** The field is empty on reopen; the state keeps the text. This is the N failure. |
| `success` message neutral with a check icon | Neutral outlined message seen. |
| Empty Save gives a red message, no write | Yes, but only when the state is empty (fresh page). |

## Hand fixes
None for I, Q, R, B. N would need the state reset after success.

## Prompt problems found
Same as T4/A: T4-8a (P43, P56, Section 7.6: reset the client state after a create, or bind the Input `value` to it) and T4-8b (P56: say that a Custom modal's Input is empty on reopen).

## Files and alias
All `now-sdk` query and install commands in `answer.md` and `readback_commands.txt` have `-a pdi`; build has none (needs none). No placeholder alias. Added: `readback/`, `project/build.log`, `project/install.log`, `project/dist/`. `now.config.json` now holds the scopeId from `npm run new-scope-id`. `node_modules` deleted at the end.

## Test incidents made
INC0010197 "UIBM J4 test C", INC0010198 "UIBM J4 test C" (the failed empty Save).

## Records left
App `b8846c307974d1a7c16ef76a8e272ae3` "UIBM J4 Fluent" (18 rows), rollback context `97dd97b683789b10d6401665eeaad361`.
