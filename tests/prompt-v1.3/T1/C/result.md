# T1 path C (Fluent), result

**Status: PASS.** Tester run 2026-11-30, about 00:41 to 00:46 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3, alias `pdi`.

## Pre-flight (all read-only, all as the answer expects)
1. UI Builder 30.1.12. 2. Company code `906694`. 3. No registry row with path `uibm-w1`. 4. `itil` exists (`282bf1fac6112285017366cb5f867469`, global). 5. No "UIBM W1 Hello" app config. 6. No `sys_app` / `sys_scope` with scope `x_906694_uibm_w1`. 7. `1f6e0643eca7a637e36bd7833549ec9e` = Heading.

## Checks
| Letter | Status | Note |
|---|---|---|
| I | PASS | `node_modules` was there. `npx now-sdk build`: "Build completed successfully", no ERROR line, no `author_elective_update/`. Built page check clean (12 records). `npx now-sdk install -a pdi`: "Installation completed", rollback context `4412a8b2833c1b10d6401665eeaad3b5`. No "Duplicate entry" in `syslog`. `sys_metadata` in the app: 12 rows (as expected). |
| Q | PASS | `verify_readback.py --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row has the platform's own sys_id `94c20be2620e43c7a9f5f969d5db3cce`, bound to `itil`; expected), RESULT clean. ACL `x.906694.uibm-w1.*`: active, admin_overrides true, advanced false, allow, read, type ux_route. |
| R | PASS | `/x/906694/uibm-w1/home` shows "Hello from W1". No console error. |
| B | PASS | Editor URL opens, no repair prompt. Tree: Body > Heading 1. Banner: "Different application scope. The page is in UIBM W1 Fluent." with "Edit in original scope". Save disabled. |
| S | not run | Path C. Banner text recorded above. |
| N | not run | Impersonation is the plan's final step. |

## The answer's untested guesses and how they came out
- "How UI Builder's Roles field shows the experience" (ACC-014): not looked at (the answer says to ignore it).
- `bundles` / `event_mappings` as `[]`: works.

## Hand fixes
None.

## Prompt problems found
None. (The answer's pre-flight 6, "the scope is new", is the generator's own addition; it was useful and easy.)

## Records left
App `41619ad4399548f58bb120f9ab286834` "UIBM W1 Fluent" (12 `sys_metadata` rows). `project/build.log`, `project/install.log`, `readback/` added. No incident read or changed.
