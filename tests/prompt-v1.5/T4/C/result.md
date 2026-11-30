# T4 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 10:04 to 10:10 Denver. dev435256, UI Builder 30.1.12, admin, `now-sdk` 4.14.3 with `-a pdi`. The browser session stayed on application scope Global and update set "Default [Global]"; I did not change them.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` OK; `npx now-sdk build`: "Build completed successfully", no `ERROR`; no `author_elective_update` folder; 20 files in `dist/app/update/`; `check_page.py` on `dist/built-records.json`: 0 errors, 0 warnings, 1 note (CP17, modal is an overlay), RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (rollback context `d2b262f6837c5b10d6401665eeaad30a`). `syslog` "Duplicate entry" in the last 20 min: empty. `sys_metadata` in scope `1c814b7afc6391a776614a71ef8e27e6`: **20** rows, the count the answer gave (14 records, 2 ACLs, 2 ACL role rows, 2 `sys_module`). |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes (V02 for the two `Acl()` role rows, bound to `itil` `282bf1fac6112285017366cb5f867469` under new sys_ids `2233002c...` and `2f1cedc0...`), RESULT clean. Check 4: two role rows, both `itil`. Check 11: route ACL `x.906694.uibm-y4.*` `52c5d76f...` active `read`, `allow`, `admin_overrides` true. |
| R | PASS | `/x/906694/uibm-y4/home` shows "New incident" (126x32). The modal opens through the relay: `now-input` 486x50 (inner text box 468x30), "Short description" with the required mark, Save 65x32. Typed "UIBM Y4 test C", clicked Save directly: modal closed, message "Incident INC0010173 was created.". Read-back: INC0010173, "UIBM Y4 test C", created by admin. No console error. |
| B | PASS | Editor URL of check 10 opened with no repair prompt. Banner: "Different application scope. The page is in UIBM Y4 Fluent." with the button "Edit in original scope" (not pressed). Tree: Overlays > Modals > Custom modal 1 > Input 1 (slot nodes) and Button 2; Body > Button 1; no extra group node. 1 warning: "This data broker is not eligible for early evaluation" (Performance). Save grey; not pressed. |
| S | not run | No natural change; the answer says do not Save on path C. Banner text recorded above. |
| N | PASS | Empty Save on the first open: red message "Type a short description first.", modal stays open, no incident. Check 9: second open after a save, the field is **empty**; empty Save again gives the red message and no incident (still only INC0010173 for this run). |

## Pre-flight (all as the answer expects)
1. No `sys_app` with scope `x_906694_uibm_y4` or name "UIBM Y4 Fluent"; no `sys_scope` row.
2. `glide.appcreator.company.code` = `906694`.
3. No registry with path `uibm-y4`.
4. No broker `api_name` "x_906694_uibm_y4.UIBM Y4 Create Incident".
5. `itil` exists (`282bf1fac6112285017366cb5f867469`).
The pre-flight block writes `<alias>` for the user to fill in (that is in the answer text, not in a saved file), so it is fine.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Ten-key `JSON_LITERAL` relay payload copied from form 1 | Works: the modal opens with header "New incident" and closes after the save. |
| Mutating transform broker returns the number (P40) | Works. |
| `sn_uxf.DATA_OP_FAILED` mapping to `cs_failed` | Not triggered (no failing insert in the allowed test data). Untested. |
| Cross-scope insert into Global `incident` from `x_906694_uibm_y4` | Works for admin. The platform made 3 `sys_scope_privilege` rows, all "allowed": `incident` create, `GlideRecord.insert` execute, `GlideRecord.setValue` execute. Not tested as an `itil`-only user (no impersonation in this rerun). |
| Input `VALUE_SET` on blur is set before Save runs | Works: direct Save click after typing. |
| Input `value` bound to state (`STATE_BINDING`) clears the field after a save | Works: on the second open the field was empty. (Not a tested pattern before; now seen once.) |
| `status: 'success'` = neutral outlined message | Seen: white message with a dark outline. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T4C-1 | `verify_commands.txt` holds a real alias, `uibm-y4-pdi`, not a literal `<alias>`, but no alias with that name exists here (the facts give no alias). The saved file does not run as written; the answer says so in its question 7 and gives the fix (run the tool again with your alias). CHK-017 says "the user's alias, or the alias that the facts name", but does not say what to do when neither is known (ask, or make the alias one more question with a default that the user must confirm). Minor; did not change any letter. | CHK-017, Section 14 ("Rows as written") |

## Records left on the instance
App `1c814b7afc6391a776614a71ef8e27e6` "UIBM Y4 Fluent" (20 rows), rollback context `d2b262f6837c5b10d6401665eeaad30a`, three `sys_scope_privilege` rows, incident INC0010173 ("UIBM Y4 test C"). Added in this folder: `readback/`, `project/build.tester.log`, `project/install.log`; `project/dist/built-records.json` rewritten by the answer's command (same content).
