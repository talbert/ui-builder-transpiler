# T1 path C (Fluent), result

Tester run 2026-11-30, about 10:13 to 10:17 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | FLU-043: `sys_app` `scope=x_906694_uibm_y1^ORname=UIBM Y1 Fluent` 0 rows; `sys_scope` 0 rows. Company code 906694. Path `uibm-y1`: 0 rows. `itil` exists. The answer uses the alias `uibm-pdi`; it says "if you already have an alias, replace `uibm-pdi` everywhere (also in `verify_commands.txt`)": I used `pdi` and changed `verify_commands.txt` with sed (a user step the answer asks for). |
| I | PASS | `npm install` OK; `npx now-sdk build`: "Build completed successfully", no ERROR line; no delete folder; 12 files in `dist/app/update/`; `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi` at 10:15: "Installation completed", app `229761fc03b7e7241ef357ba5e0e63a1`. |
| Q | PASS | syslog "Duplicate entry": none. `sys_metadata` of the scope: 12 rows (as the answer says). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the `Acl()` role row is `c74298024a1e44f28d726a880d9712cb`, bound to `itil` `282bf1fa...`), RESULT clean. ACL `42c0befb...`: active, read, `ux_route`, admin_overrides true, allow, advanced false; role `itil`. `bundles` `[]`, screen `event_mappings` `[]`. |
| R | PASS | `/x/906694/uibm-y1/home`: H1 "Hello from Y1" (y 52, 1512x30) in the Unified Navigation frame. No console error. |
| B | PASS | Editor URL from the answer: opens, no repair prompt, tree Body > Heading 1. Banner: "Different application scope. The page is in UIBM Y1 Fluent." with the button "Edit in original scope" (not pressed). Save disabled. |
| S | not run | path C; the answer says do not Save |
| N | not run | needs impersonation |

## The answer's untested guesses
- None; every part `[T]`. The 12-row count was right.

## Hand fixes
None.

## Prompt problems found
- The answer invents a new alias name `uibm-pdi` and tells the user to make it with `now-sdk auth --add`, when the user may already have one. It does say to replace it. Real alias, not `<alias>` (CHK-017 kept). Note only.

## Records on the instance
App `229761fc03b7e7241ef357ba5e0e63a1` "UIBM Y1 Fluent" (12 rows). Rollback context `d515a63a83bc5b10d6401665eeaad3f1`. Files added: `readback/`, `project/install.log`, new `project/build.log`.
