# T4 path C (Fluent), result

**Status: PASS** (I, Q, R, B, N pass; S not run). No hand fix.

Tester run 2026-11-30, about 00:31 to 00:41 Denver. dev435256, UI Builder 30.1.12, admin. `now-sdk` 4.14.3 with `-a pdi` only. The session's current application and update set were not changed (header: Global, Default [Global]).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` not needed (node_modules there). `npx now-sdk build`: "Build completed successfully", no ERROR. No delete folder. 18 files in `dist/app/update/`. `check_page.py dist/built-records.json`: 0 errors, 0 warnings, 1 note (P17, modal taken as overlay), RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (rollback context `a0bf10be83b81b10d6401665eeaad382`). `syslog` "Duplicate entry" in the last 15 min: none. `sys_metadata` in scope `a448e730c9b724789ebedeac68c06c64`: 18 rows, as expected. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 2 notes V02 (the two ACL role rows are under the sys_ids `Acl()` made, `0c6ef94a...` and `3f6f2a8d...`, both bound to `itil`, as the answer says), RESULT clean. Role binding check: `itil` on both ACLs. |
| R | PASS | `/x/906694/uibm-w4/home`: one button "New incident", no console error. Modal "New incident": `input_1` 486x50 px, `button_2` (Save) 486x32 px. "UIBM W4 test C" + Save: the modal closes, the message "Incident INC0010154 was created." shows. INC0010154 has that short description. |
| B | PASS | Editor URL opens in about 30 s. No repair prompt. Tree: Body > Button 1; Overlays > Modals > Custom modal 1 > Input 1 and Button 2; no extra group node. 1 warning (data broker "not eligible for early evaluation", Performance). **Banner:** "Different application scope. The page is in UIBM W4 Fluent." with a button "Edit in original scope". Save is disabled. Experience page: Application scope "UIBM W4 Fluent", URL `/x/906694/uibm-w4/`, Roles `itil`. |
| S | not run | Path C; the answer says skip. Banner text recorded above. |
| N | PASS | Empty Save: red message "Type a short description first.", modal stays open, no incident. |

## Pre-flight
All read-only, all as expected: UI Builder 30.1.12; company code 906694; no registry `uibm-w4` in any scope; `itil` exists (one row, global); no broker "UIBM W4 Create Incident"; no `sys_app` with scope `x_906694_uibm_w4`; the 4 components exist (Custom, Input, Workspace App Shell, Button). The instructions were enough.

## The answer's untested guesses, and what happened
- The whole Save flow (script target + relay close on `DATA_OP_SUCCEEDED`, plus a `DATA_OP_FAILED` mapping): works for success. Both targets run (message and close).
- `sn_uxf.DATA_OP_FAILED` as the event name: build, install and readback are clean, and the editor shows no warning about it. Not proven at run time (no server failure was made).
- Cross-scope insert into Global `incident` (admin): works. The platform made 3 `sys_scope_privilege` rows, status allowed: `GlideRecord.setValue` (execute), `GlideRecord.insert` (execute), `incident` (create). For an `itil`-only user: not tested (no impersonation in this shared session; the final N step covers that).
- `VALUE_SET` on blur: works with a click on Save.
- `success` message: neutral outlined.
- "UI Builder may show Roles: No roles found": wrong guess, in a good way. The experience page shows Roles `itil`.
- Input not cleared after Save: not checked.

## Hand fixes
None.

## Prompt problems found
None that broke the run. Small note: answer section "CHECKS_AFTER_APPLY" / Access asks for impersonation; the test plan forbids it in a shared session, so it was left to the final step.

## Records made
App "UIBM W4 Fluent" `a448e730c9b724789ebedeac68c06c64` (18 rows), 3 `sys_scope_privilege` rows (`4251a0be83f81b10d6401665eeaad33b`, `465164be83f81b10d6401665eeaad343`, `465164be83f81b10d6401665eeaad347`), incident INC0010154 ("UIBM W4 test C"). Added `readback/`, `project/build.log`, `project/install.log`, rebuilt `project/dist/`.
