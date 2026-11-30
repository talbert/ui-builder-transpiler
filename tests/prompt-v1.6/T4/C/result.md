# T4 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 11:40 to 11:49 Denver time. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `project/`. Runtime and editor checks in a new Chrome tab of my own (closed at the end). The session's current application and update set were Global and "Default [Global]" the whole time; I did not change them. No impersonation.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `to_fluent.py` run again gives the same `page.now.ts` (byte for byte). Build: "Build completed successfully", no ERROR in `build.log`, no `author_elective_update` folder, 18 files in `dist/app/update`. `xml_to_records.py` + `check_page.py` on the build: 0 errors, 0 warnings, 1 note (CP17, modal as overlay). Install at 11:41: "Installation completed", rollback context `0dc8f6f683709b10d6401665eeaad3a2`. `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in scope `c28e68af0118afb9684c9751c00ca6c6`: 18 rows, as the answer said (14 records, 2 ACLs, 2 ACL role rows, 2 `sys_module`). |
| Q | PASS | `verify_commands.txt` run as written (with `-a pdi`), then `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 2 notes (V02: the two ACL role rows under `Acl()`'s own sys_ids, bound to `itil` `282bf1fa...`; the answer expected these). Route ACL `x.906694.uibm-m4.*` (`1252d7ee...`): active, read, `ux_route`, admin_overrides true, allow, role `itil`. Broker ACL `3d31302f...`: active, execute, `ux_data_broker`, role `itil`. |
| R | PASS | `/x/906694/uibm-m4/home`: heading "UIBM M4 Create", button "New incident". Modal "New incident" with "Short description" (`now-input` 486x50) and Save (`now-button` host 486x32). Typed "UIBM M4 test C", Save: the modal closed and "Incident INC0010177 was created." showed. `now-sdk query incident`: INC0010177, "UIBM M4 test C", admin. No console error. |
| B | PASS | Editor URL of check 7, read-only; opened in about 30 s. Banner: "Different application scope. The page is in UIBM M4 Fluent." with the button "Edit in original scope" (not pressed). Save off. No repair prompt. Tree: Overlays > Modals > Custom modal 1 > Input 1 (slot nodes) and Button 2; Body > Heading 1, Button 1; no extra group node. 1 warning: data broker not eligible for early evaluation (Performance). |
| S | not run | Path C. Editor banner recorded above. |
| N | PASS | Empty Save: red message "Type a short description, then press Save."; modal stays open; no incident with an empty short description was made today. |

## Pre-flight (all read-only, all `-a pdi`)
- Step 0: `sys_app` scope `x_906694_uibm_m4` or name "UIBM M4 Fluent": empty. `sys_scope` `x_906694_uibm_m4`: empty. So "Both empty": go on.
- Path `uibm-m4`: no registry row. Broker `api_name` "x_906694_uibm_m4.UIBM M4 Create Incident": free. `itil` exists (`282bf1fac6112285017366cb5f867469`, global).
Steps clear and easy. The table of what to do for each result is good.

## Saved command files
`verify_commands.txt`: every command has `-a pdi`. No placeholder, no invented alias. The answer's command lines all have `-a pdi` where they reach the instance; `build` has none (offline), which is right.

## The answer's untested guesses, and how they came out
- Input `label` as `TRANSLATION_LITERAL` and `required` as `JSON_LITERAL` true: the label "Short description" shows with the required star.
- Closing the modal by a relay `EVENT` target in the data resource's `DATA_OP_SUCCEEDED` mapping (form 2): works; the modal closed after the create.
- `VALUE_SET` on blur, then a direct Save click: works.
- Cross-scope insert from `x_906694_uibm_m4` into Global `incident` (admin): works. The platform made 3 `sys_scope_privilege` rows, all "allowed": `incident` create, `GlideRecord.insert` execute, `GlideRecord.setValue` execute (same as v1.5).
- Save as an `itil`-only user (check 8): not run (no impersonation in this rerun).
- `success` message neutral, outlined: yes.

## Hand fixes
None.

## Prompt problems found
None new. (The note on platform shell console errors in `T4/A/result.md` does not apply here: no console error on this page.)

## Records made
App `c28e68af0118afb9684c9751c00ca6c6` "UIBM M4 Fluent" with 18 rows; rollback context `0dc8f6f683709b10d6401665eeaad3a2`; 3 `sys_scope_privilege` rows. Incident INC0010177 ("UIBM M4 test C"). Added `readback/` in the run folder, `build.log`, `install.log` and `dist/` in `project/`.
