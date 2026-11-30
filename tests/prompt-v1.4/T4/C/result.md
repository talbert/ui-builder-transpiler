# T4 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 01:37 to 01:46 Denver time. dev435256, UI Builder 30.1.12, admin. Commands in `project/`, always with `-a pdi`. No `--force`. Browser work in a new Chrome tab of my own (closed at the end). The session's current application and update set stayed Global and "Default [Global]"; I did not change them. No impersonation.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` OK. `npx now-sdk build` (SDK 4.14.3): "Build completed successfully"; `grep ERROR build.log` prints nothing. No `author_elective_update` folder (the install deletes nothing). 17 files in `dist/app/update`. `xml_to_records.py` + `check_page.py` on the build: 0 errors, 0 warnings, 1 note (CP17, modal is an overlay), RESULT clean. `npx now-sdk install -a pdi`: "Installation completed", app `187627502f69568a05071dce1ff6d4a2`, rollback context `20cea43a83bc1b10d6401665eeaad37c`. |
| Q | PASS | `syslog` "Duplicate entry" in the last 15 min: none. `sys_metadata` in the app scope: 17 rows, as the answer said. `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes (V02, the two `Acl()` role rows are on the instance under their own sys_ids `0f3bcc961b76418baa5a091223822865` and `458396cdc22345e0a2a111af9e6fab79`, both bound to `itil`; the answer said this is normal), RESULT clean. ACLs: `x.906694.uibm-x4.*` read and `bb3bd42b8c9b46a6b7138d6bf74e3a5e` execute, both active, allow, admin_overrides true, each with one `itil` role row. |
| R | PASS | `/x/906694/uibm-x4/home` shows "New incident". Click: modal "New incident" with "Short description *" and "Save". Sizes: `input_1` 486x50, `button_2` 486x32. Typed "UIBM X4 test C", clicked Save: the modal closed and "Incident INC0010164 was created." showed. The table has INC0010164, "UIBM X4 test C", created by admin at 01:44 Denver. No console error or exception during load and Save. On first use the platform made three `sys_scope_privilege` rows for the app, all "Allowed": `GlideRecord.insert` (Execute API), `incident` (Create), `GlideRecord.setValue` (Execute API). |
| B | PASS | Editor URL from the answer opened with no repair prompt. Banner: "Different application scope. The page is in UIBM X4 Fluent." with the button "Edit in original scope". Tree: Body with Button 1; Overlays > Modals > Custom modal 1 > Input 1 (its own slots) and Button 2; no extra group node. Data resource "UIBM X4 Create Incident 1", client script "UIBM X4 Create Show result". 1 warning (broker not eligible for early evaluation). Save off. I did not press Save. |
| S | not run | No natural change; the answer says do not Save on path C. Editor banner text is above. |
| N | PASS | Save with an empty field: the modal closed and the red message "The incident was not created: the short description is empty." showed. This is the text the answer gave. No incident was made (read of today's incidents with "UIBM X4" or empty short description: only INC0010158 from path A and INC0010164). |

## Pre-flight (all read-only, `now-sdk query -a pdi`)
- `sys_app` / `sys_scope` `x_906694_uibm_x4` or name "UIBM X4 Fluent": none (free).
- `glide.appcreator.company.code` = 906694.
- `sn_ui_builder` 30.1.12.
- `sys_ux_page_registry` path `uibm-x4`: none.
- `itil` exists (`282bf1fac6112285017366cb5f867469`, global).
- `sys_ux_data_broker` `api_name` `x_906694_uibm_x4.UIBM X4 Create Incident`: none.
- Components Button, Input, Custom: 3 rows.
All as expected. The instructions were enough.

## The answer's untested guesses, and how they came out
- `VALUE_SET` on blur, then a click on Save: the state was set before the `EXECUTE` operation. Works.
- `sn_uxf.DATA_OP_FAILED` mapped to the client script: builds and installs clean, editor shows no warning for it. Not proven at run time (no failure happened).
- Success `status` `success`: neutral outlined, not green. As said.
- Scoped broker insert into Global `incident`: works for admin; three `sys_scope_privilege` rows made on first use (see R). The `itil`-only user test was not run (no impersonation for testers).
- Input `required` and the modal shape: the field shows with the required mark; the modal renders its children.
- The answer's "Empty input" check did not say if the modal stays open. It closes, because the broker answers `ok: false` through `DATA_OP_SUCCEEDED` and the relay close is the second target. The answer's notes for path A say the same thing for that case. Not a fault.

## Hand fixes
None.

## Prompt problems found
None that changed the result. Small point: the answer does not say that the empty Save closes the modal on path C (the empty check is on the server). A user may expect the modal to stay open as on path A. Section 13 (P56 with a writing broker) could say where the empty check sits and what the user then sees.

## Records left on the instance
App "UIBM X4 Fluent" `187627502f69568a05071dce1ff6d4a2` (17 rows), three `sys_scope_privilege` rows, incident INC0010164 (`a730b47283fc1b10d6401665eeaad377`, "UIBM X4 test C"). Added: `readback/`, `project/build.log` (rewritten), `project/install.log`, `project/dist/built-records.json`.
