# T9 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner read; N theme part pass)

Tester run 2026-11-30, about 15:37 to 15:43 Denver. dev435256, UI Builder 30.1.12, admin. Project folder `project/`, SDK 4.14.3 (from `package.json`).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; step 0; `npm run new-scope-id` gave `9dba7e8e7476dfcf7b3669aa84f2f648`; `npx now-sdk build -a pdi`: "Build completed successfully", no `ERROR` line; 14 files in `dist/app/update`; no delete folder; `xml_to_records.py` + `check_page.py` on the build: RESULT clean. `npx now-sdk install -a pdi`: "Installation completed", rollback context `a5afa73e837c9b10d6401665eeaad316`. `syslog` "Duplicate entry" in the last 15 minutes: empty. `sys_metadata` in the new scope: 14 rows (as the answer said). |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` printed 11 `npx now-sdk query ... -a pdi` commands (saved as `project/readback-commands.sh`); after running them: 0 errors, 0 warnings, 1 note (V02: the ACL role row is under the `Acl()` sys_id `b751b6d7c4004d429e9ee32ebdd1ba41`, role `itil` `282bf1fa…`, as the answer said), RESULT clean. Registry `parent_app` empty, `root_macroponent` Portal App Shell. Route ACL `x.906694.uibm-h9.*`: active, admin_overrides true, decision_type allow. |
| R | PASS | `/x/906694/uibm-h9/home` at 15:42: H1 "Themed page", one button "Primary button" (136 x 32, class `-primary`), background `rgb(0, 121, 107)` = #00796B. `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)` = #263238. Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation frame. No console error. |
| B | PASS (note) | Answer's editor URL opened at the first load (about 20 s). No repair prompt. Tree: Body > Heading 1, Button 1. 1 linter error (badge "1", same button-with-no-event linter as T9/A). Save not pressed. |
| S | not run (banner read) | Banner: "Different application scope. The page is in UIBM H9 Fluent." with "Edit in original scope"; Save disabled. As the answer said. |
| N | PASS (theme part) | `m2m_app_theme` for Unified Navigation: same 2 rows after the install; `/now/nav/ui/home` still `0,128,163` / `3,45,66` (Coral). Table in `../A/result.md`. Access by impersonation is left to the final N step. |

## Pre-flight (step 0 and Section 0.2), 15:37
- `sys_app` scope `x_906694_uibm_h9` or name "UIBM H9 Fluent": empty. `sys_scope` `x_906694_uibm_h9`: empty. Both free; no rename.
- `sys_ux_page_registry` path `uibm-h9` or child: empty. `sys_security_acl` `x.906694.uibm-h9.*`: empty. `itil` exists (`282bf1fa…`, global).
- Easy. Order as the answer says: `npm install` first, then step 0, then `npm run new-scope-id`.

## Untested guesses in the answer and how they came out
- Label "Primary button" and `variant` primary: shows, takes the theme colour.
- 14 build files = 14 `sys_metadata` rows: true.
- Scope banner text in the editor: as the answer said.

## Hand fixes
None.

## Saved command files and the alias
Every `now-sdk` command in the answer has `-a pdi`, except the build line (`npx now-sdk build`, "offline, no alias needed"). I ran the build once as written (it worked offline) and again with `-a pdi`, as the test rules say; both builds gave the same 14 files. `readback-commands.sh` (from the tool) holds `-a pdi` in all 11 commands. No placeholder and no invented alias.

## Prompt problems found
None that made a letter fail.

## sys_ids created
App "UIBM H9 Fluent" `9dba7e8e7476dfcf7b3669aa84f2f648` (14 rows: the 12 rows of `records.json`, with the ACL role row under `b751b6d7c4004d429e9ee32ebdd1ba41`, plus 2 `sys_module` rows), rollback context `a5afa73e837c9b10d6401665eeaad316`. No incident changed. The session's current application and update set were not changed.

## Files added
`project/build.log`, `project/install.log`, `project/dist/`, `project/readback/`, `project/readback-commands.sh`, `project/now.config.json` (scopeId set by `npm run new-scope-id`). `node_modules` deleted at the end.
