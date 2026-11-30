# T9 path C (Fluent), prompt v1.1, result

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS (note), S not run, N PASS. No hand fix.

Tester run 2026-11-29, about 15:02 to 15:20 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; `npx now-sdk build -a pdi`: "Build completed successfully", `grep ERROR` empty, no `dist/app/author_elective_update/`. `xml_to_records.py` + `check_page.py` on the build: 14 records, RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" (15:04, rollback context `48ddda2a83f4d710d6401665eeaad37c`). `syslog` "Duplicate entry" in the last 15 minutes: none. |
| Q | PASS | `sys_metadata` in scope `x_906694_uibm_q9`: 14 rows, as the answer said (10 `Record()` + ACL + ACL role + 2 `sys_module`). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: role row `510af758…` of the record list is on the instance as `b387b58875fd4fe485881692d77255e1`, role `itil` `282bf1fa…`), RESULT clean. ACL `x.906694.uibm-q9.*`: active, admin_overrides, allow. Registry: `parent_app` empty, `root_macroponent` Portal App Shell `1e3d29d9…`, path `uibm-q9`. `m2m_app_config_theme`: one row, theme `21f63639…`, order 0, applicability empty. |
| R | PASS | `/x/906694/uibm-q9/home` as admin: title "UIBM Q9 Themed Home \| UIBM Q9 Themed \| ServiceNow"; served alone (no Unified Navigation element). Heading "Themed page". Button "Themed button": computed `background-color` `rgb(0, 121, 107)` = #00796B. Page header `.sn-canvas-header-container` (inside `sn-canvas-header`, 1512 x 56 px): computed `background-color` `rgb(38, 50, 56)` = #263238. Root variables: `--now-color--primary-1` `0, 121, 107`; `--now-canvas-header-container--background-color` `38, 50, 56`. No console error after a reload. Screenshot: dark blue-grey bar on top, teal button. |
| B | PASS (note) | Read-only. Editor opens with no repair prompt; banner "Private application scope. The page is in the UIBM Q9 Fluent application scope and can't be edited."; tree Body > Heading 1, Button 1, no extra group node; canvas shows the heading and the teal button; red badge "1" (not opened; in v1.0 this was the linter "Buttons need at least one event to work", expected for a button with no handler). Experience page: Application scope UIBM Q9 Fluent, App shell Portal App Shell, Roles "No roles found" (the answer said this can happen, ACC-014!). **Note:** the answer's editor URL `/now/builder/ui/edit/experience/c15e4044…/home/56b4efe8…` did not open the page: it went to the experience overview page `/now/builder/ui/experience/c15e4044…`. A click on the page variant opened `/now/builder/ui/edit/experience/c15e404493aa4159b59f414902d53ab3/bfda8ae987074e9e8b68824e9529baa7/56b4efe8bcb143c2aac7bda9a8a869d5`: the middle part is the `sys_ux_app_route` sys_id, not the route name. |
| S | not run | A path C Save needs a change of the current application ("Edit in original scope"); not natural here. |
| N | PASS | Shell theme unchanged (table below). The access checks with a non-admin user were not run (no impersonation allowed). |

## Pre-flight (all read-only, now-sdk `-a pdi`)
- `sys_scope` `sn_ui_builder` version `30.1.12`.
- `glide.appcreator.company.code` = `906694`.
- `sys_ux_page_registry` `path=uibm-q9^ORpathSTARTSWITHuibm-q9/`: 0 rows.
- `itil` = `282bf1fac6112285017366cb5f867469` (global).
- Portal App Shell `1e3d29d9…` (scope `sn_app_shell_aw`), Heading (`sn_heading`), Button (`sn_button`), Page Template (global): all exist.
- Default theme `a309795273230010fd843c78caf6a724` exists.
- Scope `x_906694_uibm_q9`: no row (new).

All as the answer expected. The answer's pre-flight list works through `now-sdk query` (it reads `sys_scope`, not `sys_store_app`, so the v1.0 403 problem is gone).

## Shell theme (Coral) before and after
| When | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home` after load: `--now-color--primary-1` / `--now-unified-nav_header--background-color` / `--now-canvas-header-container--background-color` |
|---|---|---|
| Before any T9 v1.1 write (15:04) | `070175b4…` theme Coral `fad87d2c…` order 0; `a5b075b4…` theme Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` / (not set) |
| After T9/C install and T9/A commit (about 15:12) | same 2 rows | `0,128,163` / `3,45,66` / (not set); the shell header bar is the dark navy Coral bar |

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| `--now-canvas-header-container--background-color` sets the header of a Portal App Shell page (`[TEST PV1-T9]`) | Worked: header `rgb(38, 50, 56)`. |
| `--now-color--primary-1` alone colours a primary button | Worked: `rgb(0, 121, 107)`. |
| `parent_app: ''` with `--keep-empty` keeps `parent_app` empty after install | Worked: read back empty. |
| `Acl()` makes its own role row (V02 note) | Worked: `b387b588…`, role `itil`. The built `dist` file already had this sys_id. |
| 14 `sys_metadata` rows | Exactly 14. |
| UI Builder may show "No roles found" | It did. |
| Theme does not reach the shell | Confirmed (table above). |
| Access as non-admin `itil` / non-`itil` user | Not run (no impersonation). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The editor URL in CHECKS_AFTER_APPLY uses the route name (`…/<registry>/home/<screen>`). UI Builder 30.1.12 expects the `sys_ux_app_route` sys_id there; with `home` it went to the experience overview page. The check works if the user clicks the variant. Print the URL as `/now/builder/ui/edit/experience/<registry sys_id>/<app route sys_id>/<screen sys_id>`. | CHECKS_AFTER_APPLY template (Editor row), EXP-015 |

## sys_ids created
| What | sys_id |
|---|---|
| `sys_app` "UIBM Q9 Fluent" (scope `x_906694_uibm_q9`) | `916bb2b8379e51c30924176c976a412e` |
| registry / app config / page / screen / route / screen type | `c15e404493aa4159b59f414902d53ab3` / `a35f7eb1872c40f087ae4a9e75bc72e0` / `d536972c6cf94f319e719807a79bd9a5` / `56b4efe8bcb143c2aac7bda9a8a869d5` / `bfda8ae987074e9e8b68824e9529baa7` / `b632d503df3e4c20845f73c52951e247` |
| theme / m2m_app_config_theme | `21f636390280445a8c86debe64687a34` / `0e1b5e7e360046e287d7e783085e284b` |
| page properties | `60b3c261fc1f4d3fafb0e72243d1bfb0`, `228dcf2e9d0e4dd68228d5aa2f991f9c` |
| ACL / ACL role (made by `Acl()`) | `c8f7ca44f0814fc5904e84904cee264e` / `b387b58875fd4fe485881692d77255e1` |
| install rollback context | `48ddda2a83f4d710d6401665eeaad37c` |

## Files changed in this folder
`project/build.log` (rebuilt with `-a pdi`; the generator's log is kept as `project/build.gen.log`), `project/install.log`, `built.json` (rewritten by `xml_to_records.py`, same 14 records), `readback/` (added), `project/node_modules/` (npm install). The session's current application and update set were not changed.
