# T9 path C (Fluent), prompt v1.4: result

**Status: PASS.** No hand fix.

Tester run 2026-11-30, about 01:39 to 01:50 Denver. dev435256, UI Builder 30.1.12, admin. SDK 4.14.3 (project), `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build`: "Build completed successfully", no `ERROR` in `build.log`, no `author_elective_update` folder, 14 files. `xml_to_records.py` + `check_page.py` on the build: 14 records, clean. `npx now-sdk install -a pdi` (01:39 to 01:40): "Installation completed", rollback context `8b2fe0ba83bc1b10d6401665eeaad3ce`. `syslog` "Duplicate entry" in the last 15 minutes: 0 rows. |
| Q | PASS | `sys_metadata` in scope `a632e19f…`: 14 rows (the theme and m2m rows are counted). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02, the `Acl()` role row is `cc148cbe854e41eeb06659ff8d4844e3`, role `itil`; expected). Registry `parent_app` empty, root Portal App Shell. ACL `x.906694.uibm-x9.*` `d926cfd2…`: active, read, allow, admin_overrides; one role row `itil`. Theme row active, parent Default, two variables. m2m row order 0. |
| R | PASS | `/x/906694/uibm-x9/home` (01:44): H1 "Themed page", one button "Themed button" (138 x 32) with background `rgb(0, 121, 107)`. `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)`. Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation element. No console error. |
| B | PASS | Answer's editor URL opened the page in about 30 s. No repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Canvas shows the teal "Themed button". Banner: "Different application scope. The page is in UIBM X9 Fluent." with "Edit in original scope" (the answer said this is normal). Linter badge 1 (no-handler button, expected). Save not pressed. |
| S | not run | No natural change. Banner text recorded above. |
| N | PASS (theme part) | Platform shell kept Coral (see `../../results-T9.md`). Access by impersonation is left to the final N step. |

## Pre-flight (read-only, `now-sdk query -a pdi`, 01:39)
1. `sys_app` / `sys_scope` for `x_906694_uibm_x9` or "UIBM X9 Fluent": no rows. Free.
2. Company code `906694`.
3. Path `uibm-x9`: no registry row.
4. `itil` exists, `282bf1fa…`, Global.
5. Portal App Shell, Heading, Button, Default theme all exist.
6. Shell baseline `m2m_app_theme`: Coral `fad87d2c…` order 0, `31bf91ae…` order 1.

All steps were clear and easy.

## The answer's untested guesses and how they came out
- Row count 14 in `sys_metadata`: right (the answer also said what to do if the theme tables are not counted; they are counted).
- Button label "Themed button", variant primary, no handler: teal. Confirmed.
- `--now-canvas-header-container--background-color` colours the header. Confirmed.
- Shell does not change: confirmed.
- Scope banner in the editor: as the answer said.

## Hand fixes
None.

## Prompt problems found
None. Small tool note: the V02 note text of `verify_readback.py` ends "bound to role 282bf1fa…, not : Acl() finds…" (an empty value after "not"). It is harmless but reads oddly (tools, `verify_readback.py`).

## Records left on the instance
App "UIBM X9 Fluent" `a632e19fcc3bd90477bb0f03d0fe3922` (14 rows), rollback context `8b2fe0ba83bc1b10d6401665eeaad3ce`. No incident changed. Session current application and update set not changed. Added `readback/`, `project/build.log`, `project/install.log`, `project/dist/built-records.json`.
