# T2 path C (Fluent), result

Tester run 2026-11-30, about 10:13 to 10:21 Denver. dev435256, UI Builder 30.1.12, admin.

**Status: PASS.**

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | 30.1.12; company code 906694; FLU-043: `sys_app` `scope=x_906694_uibm_y2^ORname=UIBM Y2 Fluent` 0 rows, `sys_scope` 0 rows; path `uibm-y2` 0 rows; `itil` exists. The answer uses the alias `pdi` everywhere (real alias). |
| I | PASS | `node_modules` was there (the answer says `npm install` is done). Build at 10:18: "Build completed successfully", no ERROR; no delete folder; 14 files; `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi`: "Installation completed", app `37280097dd365c2ffa2671c0df25877f`. |
| Q | PASS | syslog "Duplicate entry": none. `sys_metadata` of the scope: 14 rows (as said). `verify_readback.py`: 0/0/1, the note is V02 (role row `988f601c...` bound to `itil`), RESULT clean. ACL `43129e87...` active, read, `ux_route`, admin_overrides, allow; role `itil`. `bundles` `[]`, screen `event_mappings` `[]`. Buttons: `label`, `tooltipContent`, `variant` "primary" (not the default, so it is a set property: right by PJ-022). |
| R | PASS | `/x/906694/uibm-y2/home`: "0"; "+" x3 -> 3; "−" -> 2; "−" x3 -> -1; reload -> 0. Both buttons filled (primary). No console error. |
| B | PASS | No repair prompt; tree Heading 1, Button 1, Button 2. Banner: "Different application scope. The page is in UIBM Y2 Fluent." with "Edit in original scope" (not pressed). Save disabled. |
| S | not run | path C |
| N | not run | needs impersonation |

## The answer's untested guesses
- U+2212 label: works.
- CHK-017 alias `pdi` from no fact: it was the right alias here (luck, or the default the prompt names).

## Hand fixes
None.

## Prompt problems found
None.

## Records on the instance
App `37280097dd365c2ffa2671c0df25877f` "UIBM Y2 Fluent" (14 rows after T2; 15 after T11). Rollback context `5fc5e67e83bc5b10d6401665eeaad3c4`. Files added: `readback/`, `project/install.log`.
