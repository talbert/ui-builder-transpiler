# T4 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N). S not run (the editor says the page cannot be edited).

Tester run 2026-11-30, about 13:17 to 13:26 Denver. dev435256, UI Builder 30.1.12. SDK 4.14.3 (project). Every `now-sdk` command ran with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Step 0: `sys_app` and `sys_scope` for `x_906694_uibm_n4` / "UIBM N4 Fluent": both empty. Step 0b: registry `uibm-n4` empty, broker `api_name` empty, `itil` one row (`282bf1fac6112285017366cb5f867469`), `sn_ui_builder` 30.1.12. |
| I | PASS | `npm install` (the answer says it was done, but I ran it as the task says), `npx now-sdk build`: "Build completed successfully", `grep ERROR` empty, no delete folder, 18 files. `check_page.py dist/built-records.json`: clean (1 note CP17). `npx now-sdk install -a pdi`: "Installation completed" (13:18). `syslog` "Duplicate entry" in the last 15 min: empty. `sys_metadata` in the app: 18 rows (as the answer says). |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes V02 (the two `Acl()` role rows are under other sys_ids, role `itil`; the answer said to expect this). RESULT clean. Route ACL `x.906694.uibm-n4.*`: one active `read` row, allow, admin_overrides true; both ACLs have the role `itil`. |
| R | PASS | `/x/906694/uibm-n4/home`: heading "Create an incident" and "New incident". The modal opens; its body shows the field (`now-input` 486x50) and Save (`now-button` 486x32, inner button 65x32). Typed "UIBM N4 test C", Save: the modal closed and "Incident INC0010182 was created." showed. INC0010182 is in the incident table. No console error. |
| B | PASS | Editor URL from the answer opened with no repair prompt. Banner: "Private application scope. The page is in the UIBM N4 Fluent application scope and can't be edited." Tree: Overlays > Modals > Custom modal 1 > Input 1 (with its slot nodes) and Button 2; Body > Heading 1, Button 1. No extra group node. 1 warning: "This data broker is not eligible for early evaluation" (Performance). Not saved. |
| S | not run | The answer says skip on path C; the banner says the page can't be edited. |
| N | PASS | Empty Save: the modal closed and a red message "The incident was not created: the short description is empty" showed (with an icon). No incident made (read before and after). |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| `DATABROKER_OP` `EXECUTE` on a transform broker with a `MAP_CONTAINER` payload holding a `STATE_BINDING` | Works: the broker got the typed text. |
| `VALUE_SET` on blur before Save | Works. |
| Icon `circle-exclamation-outline` on a critical message | An icon shows on the red message. |
| Icon `circle-check-outline` on the success message | Not checked closely (the message shows). |
| Modal closes also on `ok: false` | Yes, as the answer said: with an empty field the modal closes and the red message shows. |
| `DATA_OP_FAILED` mapping | Not tested (no failure case for admin). |

## Not done
- Check 7 (impersonation): testers must not impersonate. Left to the final N step.
- Check 8 (uninstall): not done; the app stays for later steps.

## Hand fixes
None.

## Prompt problems found
None new. Note: the answer says "npm install is done in the delivered project"; `node_modules` was there, and a second `npm install` changed nothing.

## Files and alias
All `now-sdk` install and query commands in `answer.md` have `-a pdi`; the build has none (it needs none). No placeholder alias. The read-back commands that `verify_readback.py --alias pdi` printed all have `-a pdi` (12). Added: `readback/`, `project/install.log`; `project/build.log` and `project/dist/built-records.json` were written again.

## Session state
The banner showed "Application scope: Global, Update set: Default [Global]" before and after; not changed.

## Records left on the instance
App `09c19e3baecb4689d504a143a1e52571` "UIBM N4 Fluent" (18 rows), rollback context `780f03be83749b10d6401665eeaad3e0`, incident INC0010182 ("UIBM N4 test C").
