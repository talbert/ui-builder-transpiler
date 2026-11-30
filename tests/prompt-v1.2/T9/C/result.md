# T9 path C (Fluent), prompt v1.2, result

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note), S not run, N PASS (shell theme part). No hand fix.

Tester run 2026-11-29, about 19:22 to 19:30 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`. Chrome: own tab, closed at the end.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build -a pdi`: "Build completed successfully", `grep ERROR build.log` empty, no `dist/app/author_elective_update/`, 14 files in `dist/app/update/`. `xml_to_records.py` + `check_page.py` on the build: 14 records, RESULT clean. `npx now-sdk install -a pdi` (19:24:15 to 19:24:24): "Installation completed", rollback context `bc3993ee83301b10d6401665eeaad303`. `syslog` "Duplicate entry" in the last 15 minutes: none. |
| Q | PASS | `sys_metadata` in scope `e7b236f970d54d9745776fce0290bfbf`: **14** rows, as the answer said (10 `Record()` rows + ACL + ACL role + 2 `sys_module`). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: role row `688b1a2a…` of the record list is on the instance as `90bf0e03576148f3b56792e9a8300e25`, role `itil` `282bf1fa…`; the answer said this), RESULT clean. ACL `x.906694.uibm-v9.*`: active, admin_overrides, allow. Registry `1e6ef421…`: `parent_app` empty, `root_macroponent` Portal App Shell `1e3d29d9…`, path `uibm-v9`. |
| R | PASS | `/x/906694/uibm-v9/home` as admin (19:28): title "UIBM V9 Themed Home \| UIBM V9 Themed \| ServiceNow"; served alone (no Unified Navigation element). H1 "Themed page". Button "Button" (80 x 32 px): computed `background-color` `rgb(0, 121, 107)` = #00796B. Page header `.sn-canvas-header-container` (1512 x 56 px): `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`; `--now-canvas-header-container--background-color` = `38, 50, 56`. No console error. |
| B | PASS (note) | Read-only, the answer's URL `/now/builder/ui/edit/experience/1e6ef421ab864afd827a5aeb0432b7e6/05068727820841ee9556581e16b255e5/47a8cfbc6fd24c93b8a95dc5a62e6b11` opened the page directly (about 20 s). No repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Canvas: heading and teal button. Badge "1": "Buttons need at least one event to work" (Functionality; expected, no handler). Save not pressed. **Banner:** "Different application scope. The page is in UIBM V9 Fluent." with an **"Edit in original scope"** button. (See the note below.) |
| S | not run | A path C Save needs "Edit in original scope", which changes the current application; not allowed here. |
| N | PASS (theme part) | Shell theme unchanged (see `T9/A/result.md`, same before/after table: Coral `0,128,163` / `3,45,66`, the same two `m2m_app_theme` rows). Access checks with non-admin users not run (no impersonation for testers). |

## Pre-flight (read-only, 19:22 Denver, all as the answer expected)
- `glide.appcreator.company.code` = `906694`.
- `sys_ux_page_registry` `path=uibm-v9^ORpathSTARTSWITHuibm-v9/`: 0 rows.
- `itil` = `282bf1fac6112285017366cb5f867469`, one row.
- Portal App Shell `1e3d29d9…` and Default theme `a3097952…` exist.
- `sn_ui_builder` version 30.1.12. Scope `x_906694_uibm_v9`: no row before the install.
- Shell theme baseline: see `T9/A/result.md`.

## Banner note
The v1.1 T9/C editor (scope `x_906694_uibm_q9`) and the v1.2 T4/C2 editor showed "Private application scope ... can't be edited" with no link. This v1.2 T9/C editor shows "Different application scope ... Edit in original scope". `sys_scope` of `x_906694_uibm_q9`, `x_906694_uibm_t4` and `x_906694_uibm_v9` have the same values (`private` false, `runtime_access_tracking` permissive, `restrict_table_access` false, `js_level` es_latest). So the banner text does not come from these fields; the cause is not known (it may depend on the session state at the time, which other testers share). Not proved; recorded only.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| `--now-canvas-header-container--background-color` colours the Portal App Shell header | Worked. |
| `parent_app: ''` with `to_fluent.py --keep-empty` stays empty | Read back empty. |
| 14 `sys_metadata` rows | Exactly 14. |
| `Acl()` makes its own role row (`90bf0e03…` in the build) | Yes, same id on the instance. |
| Route and screen `parent_macroponent` = Portal App Shell (differs from A.1/A.2 templates) | Read back as written; page renders and opens in the editor. |
| UI Builder may show "No roles found" (ACC-014!) | Not checked (experience settings page not opened). |
| Theme does not reach the shell | Confirmed. |
| Access as non-admin users | Not run. |

## Hand fixes
None.

## Prompt problems found
None new. The v1.1 editor-URL problem (EXP-015) is fixed: the answer prints the route sys_id.

## sys_ids created
| What | sys_id |
|---|---|
| `sys_app` "UIBM V9 Fluent" (scope `x_906694_uibm_v9`) | `e7b236f970d54d9745776fce0290bfbf` |
| registry / app config / route / screen | `1e6ef421ab864afd827a5aeb0432b7e6` / `a01ea18107744b3d8307886556d4431e` / `05068727820841ee9556581e16b255e5` / `47a8cfbc6fd24c93b8a95dc5a62e6b11` |
| theme / `m2m_app_config_theme` | `b251bcb9b4704be096948740b30f65c3` / `0afb88bb8bdb4f2eb4ee4d481463aa6d` |
| ACL / ACL role (made by `Acl()`) | `4012397170f845979cb9b07bdfaa69cf` / `90bf0e03576148f3b56792e9a8300e25` |
| install rollback context | `bc3993ee83301b10d6401665eeaad303` |

No incident was read or changed. The session's current application and update set were not changed.

## Files changed in this folder
`project/build.log` (rebuilt with `-a pdi`), `project/install.log`, `project/built.json` (rewritten, same 14 records), `project/node_modules/` (npm install), `readback/` (added).
