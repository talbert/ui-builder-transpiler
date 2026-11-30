# T9 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner read; N theme part pass)

Tester run 2026-11-30, about 14:27 to 14:35 Denver. dev435256, UI Builder 30.1.12, admin. Project folder `project/`, SDK 4.14.3 (from `npm install`).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`; step 0 free; `npm run new-scope-id` gave `9e82084e10c8a91d615f488851e94fc4`; `npx now-sdk build -a pdi`: "Build completed successfully", `grep ERROR` empty, no `author_elective_update/`, 14 files in `dist/app/update`, `check_page.py` on the built rows: 0/0/0 clean. `npx now-sdk install -a pdi` (14:30 to 14:30:41): "Installation completed", rollback context `0a8f9fb283b89b10d6401665eeaad31a`. syslog "Duplicate entry" in the last 15 minutes: empty. `sys_metadata` in the scope: 14 rows (2 `sys_module`, 2 page property, 1 each of the rest), same as the build. |
| Q | PASS | `readback-commands.sh` (11 commands with `-a pdi`), then `verify_readback.py ... --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the `Acl()` role row is `f5428515ae6944258ebec8ffae5269d3` bound to `itil` `282bf1fac6112285017366cb5f867469`, as the answer said), RESULT clean, exit 0. `parent_app` empty. |
| R | PASS | `/x/906694/uibm-j9/home` at 14:31: H1 "Themed page", one button "Button" (80 x 32, class `-primary`), background `rgb(0, 121, 107)`. `.sn-canvas-header-container --tall` (1512 x 56) background `rgb(38, 50, 56)`. Root `--now-color--primary-1` = `0, 121, 107`. No Unified Navigation frame. No console error after a reload. |
| B | PASS (note) | Editor URL from the answer: the first load stayed on "Loading..." for more than 75 s; the second load opened the editor (about 25 s) but the canvas stayed empty; the third load (40 s) showed the canvas with "Themed page" and the teal "Button". No repair prompt at any load. Tree: Body > Heading 1, Button 1, no extra group node. Same 1 linter error as A ("Buttons need at least one event to work"). Many other testers had UI Builder open at the same time, so the slow loads are likely shared load, not the rows (v1.6 also needed a second load). |
| S | not run | Banner: "Different application scope. The page is in UIBM J9 Fluent." with the button "Edit in original scope"; Save is disabled. |
| N | PASS (theme part) | Shell theme unchanged after the install (see `../A/result.md`, table "Platform shell theme"): `m2m_app_theme` same 2 rows, `/now/nav/ui/home` still `0,128,163` / `3,45,66` (Coral) at 14:31. Access by impersonation is left to the final N step. |

## Pre-flight (answer step 0 and the reads after it), 14:25, all with `-a pdi`
- `sys_app` scope `x_906694_uibm_j9` or name "UIBM J9 Fluent": empty. `sys_scope` `x_906694_uibm_j9`: empty. Go on.
- Path `uibm-j9` (and child): empty. ACL `x.906694.uibm-j9.*`: empty. Role `itil`: one row. UI Builder 30.1.12. Company code 906694.
All easy to do.

## Commands and the alias
The answer's build command has no `-a` (build is offline); I ran it with `-a pdi` as the rules say. Every other `now-sdk` command in the answer and in `readback-commands.sh` has `-a pdi`. No placeholder alias and no invented alias.

## Untested guesses in the answer and how they came out
- Label "Button" (the request gives none) and `variant` primary: the button shows the theme colour. The label is plain; the A answer chose "Themed button". Not a failure.
- `new-scope-id` after step 0: works; the scopeId installed clean.
- Answer note 6 ("the access check by impersonation of a G1 page with `itil` was not run for this exact combination"): not tested here (final N step).

## Hand fixes
None.

## Prompt problems found
None that made a letter fail.

## Records left on the instance
App "UIBM J9 Fluent" `9e82084e10c8a91d615f488851e94fc4` (14 rows), rollback context `0a8f9fb283b89b10d6401665eeaad31a`. No incident changed. The session's current application and update set were not changed.

## Files added in this folder
`readback/`, `project/build.log`, `project/install.log`, `project/dist/`, `project/now.config.json` now holds the real scopeId. `node_modules` deleted.

## Read after the results were recorded (gen-notes) and what the run shows
- Note 1 (the two READMEs contradict on `npm run deploy`): **confirmed.** `prompt/tools/README.md` line 39 still says "`npm run deploy` is `now-sdk install` with no `-a`", while `fluent_template/README.md` line 21 and `package.json` say the script is removed in v1.8 (README line 200 agrees with the template). The answer did not use `deploy`, so no letter failed. Fix line 39 (and line 218).
- Note 6 (`verify_readback.py` header out of date): **confirmed.** Line 1 of `readback-commands.sh` says "use --urls <instance URL>", but the v1.8 form is `--urls --instance <host>` (Section 14.1). Tool text only.
- Note 7 (does the 14-row `sys_metadata` count include `m2m_app_config_theme` and `sys_security_acl_role`?): yes. The 14 `sys_metadata` rows in the scope include one of each and the 2 `sys_module` rows.
- Note 2 (cleanup list): the delivered project had no `keys.ts`, `.now/` or `node_modules`; `npm install` + build re-made them with no problem.
- Note 3 (label "Button" by default): the page works; the label is plain placeholder text (H.3). Same gap as the A note 4.
