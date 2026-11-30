# T9 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner read; N: theme part only).

Tester run 2026-11-30, about 13:20 to 13:27 Denver. dev435256, UI Builder 30.1.12, admin. In `T9/C/project/`: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi` (SDK 4.14.3).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "Build completed successfully", no ERROR line, no `author_elective_update` folder, 14 files in `dist/app/update/`; `xml_to_records.py` + `check_page.py` on the build: clean. Install at about 13:23: "Installation completed", rollback context `ff109f7683b49b10d6401665eeaad376`, app `56df88e21ac0c5c9926d96ede530ff90`. `syslog` "Duplicate entry" in the last 15 minutes: none. `sys_metadata` in the scope: 14 rows (2 `sys_ux_page_property`, 2 `sys_module`, and one each of the other 10 tables), as the answer said. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi` printed 11 commands (each with `-a pdi`; saved as `../verify_commands.txt`); after running them: 0 errors, 0 warnings, 1 note (V02: the `Acl()` role row is under its own sys_id `fc885183597b4ffc89c3d440a0aa92cb`, bound to `itil` `282bf1fac6112285017366cb5f867469`; the answer said this note is normal). RESULT clean. Registry `parent_app` empty; page properties `sys_domain_path` `/`. ACL `x.906694.uibm-n9.*`: active, read, allow, admin_overrides true. |
| R | PASS | `/x/906694/uibm-n9/home`, title "UIBM N9 Themed Home \| UIBM N9 Themed \| ServiceNow". Heading "Themed page" (1512 x 30). Button "Themed button" (`now-button -primary`, 138 x 32): background `rgb(0, 121, 107)` = #00796B, text white. `.sn-canvas-header-container --tall` (1512 x 56): background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107` (the answer's check 5 value). No Unified Navigation frame. No console error. |
| B | PASS (note) | The answer's editor URL opened at the first load (about 20 s), no repair prompt. Tree: Body > Heading 1, Button 1; no extra group node. Linter: 1 error "Buttons need at least one event to work" (Button 1, Functionality): the answer's default of no handler. Save not pressed. |
| S | not run (banner read) | Banner: "Different application scope. The page is in UIBM N9 Fluent." with a button "Edit in original scope"; Save is disabled. The answer said this banner is normal. |
| N | PASS (theme part) | Shell theme unchanged: see the table in `../A/result.md` (Coral `fad87d2c…` order 0 and Polaris `31bf91ae…` order 1 before and after; `/now/nav/ui/home` `--now-color--primary-1` `0,128,163`, header `3,45,66` before and after the install). Access by impersonation is left to the final N step. |

## Pre-flight (all as the answer expects)
Step 0: `sys_app` (scope `x_906694_uibm_n9` or name "UIBM N9 Fluent") empty; `sys_scope` `x_906694_uibm_n9` empty: both free, so the "Both empty" row: go on. Other reads: no registry `uibm-n9` anywhere; `itil` one row (Global); `sn_ui_builder` 30.1.12. Every command in the answer carries `-a pdi`. `now.config.json` held the scopeId the answer named; I did not run `new-scope-id`. Easy; the instructions were enough.

## The answer's untested guesses and how they came out
- "The header colour shows only where the Portal App Shell draws a header" with the set A `chrome_header`/`chrome_footer` values: the portal shell draws its header `.sn-canvas-header-container` (1512 x 56) and the colour shows.
- 14 rows after install (11 `Record()` + ACL + role row + 2 `sys_module`): right.
- V02 note on the role row: came as said.
- Banner on the editor: came as said.

## Hand fixes
None.

## Prompt problems found
None in this run. Note: the answer's build commands (step 2) are `npx now-sdk build` with no `-a`; I added `-a pdi` as the rules say (not a hand fix). The saved command file (`verify_commands.txt`, made by the tool) holds `-a pdi`; no placeholder alias, no invented alias. `project/README.md` is the template.

## Records left on the instance
App "UIBM N9 Fluent" `56df88e21ac0c5c9926d96ede530ff90` (14 rows), rollback context `ff109f7683b49b10d6401665eeaad376`. No incident changed. The session's current application and update set were not changed. Added `readback/`, `verify_commands.txt`, `project/build.tester.log`, `project/install.log`. `node_modules` deleted at the end.

## Read after the results were recorded (gen-notes.md)
- Note 1 (`new-scope-id` before step 0): it worked; step 0 found the scope free, and the generator's scopeId installed clean.
- Note 2 (page properties on the Portal App Shell): the header is drawn (1512 x 56) and takes `rgb(38, 50, 56)`.
- Note 4 (`m2m_app_theme` query by `ux_app`): the answer's query `ux_app=c86a62e2c7022010099a308dc7c26022` returns the 2 shell rows (Coral, Polaris): it is the right field.
- The generator could not run `verify_readback.py` (session permission check); it ran clean here and printed the commands with `-a pdi`.
