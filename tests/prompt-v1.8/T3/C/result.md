# T3 path C (Fluent), result

**Status: PASS.** I, Q, R, B pass. S not run (banner noted). N not run. No hand fix.

Tester run 2026-11-30, about 14:21 to 14:29 Denver time. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 from the project.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, step 0, `npm run new-scope-id` (scopeId `4720125c508cefab83eb01c2e1150a4e`), `npx now-sdk build`: "Build completed successfully", `grep ERROR` nothing, 16 files in `dist/app/update/`, no `author_elective_update`, built records check clean. `npx now-sdk install -a pdi` at 14:23: "Installation completed" (rollback context `a6fd5fb683789b10d6401665eeaad38c`). syslog "Duplicate entry" in the last 15 minutes: empty. `sys_metadata` in the scope: 16 rows. |
| Q | PASS | Ran the 9 commands of `readback_commands.txt` (all with `-a pdi`), then `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: ACL role row under `cb4c159975734237b69fb4746e609e21`, bound to `itil` `282bf1fac6112285017366cb5f867469`; expected, the answer says so). ACL `x.906694.uibm-j3.*` `d71ca410f03c4bd39cb649761a7d05f1`: active, admin_overrides true, advanced false, decision_type allow, in the app scope. |
| R | PASS | `/x/906694/uibm-j3/home`: 10 cards, the same list and order as a Table API read of the 10 newest active incidents at that moment (INC0010194 ... INC0010185). No page heading (good: none was asked). Click on INC0010192: `/x/906694/uibm-j3/detail/644e5ff683789b10d6401665eeaad39a`, shows "INC0010192", "Short description: UIBM J3 test card two", "State: In Progress". Click on INC0010191: `/detail/c84e5ff683789b10d6401665eeaad33e`, shows "INC0010191", "Short description: UIBM J3 test card one", "State: New". `/x/906694/uibm-j3/detail` with no sys_id: "Page not found" (as the answer says). No console error. |
| B | PASS | Both editor URLs open with no repair prompt. Home tree: Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1, no extra group node; 1 warning. Detail tree: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters"; 1 warning. Banner: "Different application scope. The page is in UIBM J3 Fluent." with the button "Edit in original scope"; Save disabled. No Save pressed. |
| S | not run | Banner recorded above. |
| N | not run | Testers do not impersonate. |

## Stylized text tag
The answer set `tag` = `p` on all three Stylized texts. At run time: card short description `<p>` 13px; detail "Short description: ..." `<p>` 13px; detail "State: ..." `<p>` 13px. Card number `<h2>` 24px; detail number `<h1>` 24px.

## Pre-flight
Step 0: `sys_app` (scope or name) empty, `sys_scope` empty: scope and name free. Version 30.1.12. Path `uibm-j3` (and children): no row. ACL `x.906694.uibm-j3.*`: no row. `itil`: one row. All with `-a pdi` as written. Easy.

## User steps
All easy and in the right order (npm install, step 0, new-scope-id, build, install). `package.json` no longer has a `deploy` script with no alias (the v1.7 problem T3-4 is fixed). Every saved now-sdk command has `-a pdi`; no placeholder alias.

## Test data
INC0010191 and INC0010192 (made for T3/A, see `../A/result.md`). No incident was changed.

## The answer's untested guesses and how they came out
- Stylized text `text` = `CONCAT` of a literal and a `DATA_OUTPUT_BINDING`: **works** ("Short description: ...", "State: ..."). The fallback (Heading level 2) was not needed.
- Card heading Heading level "2" bound to `REPEATER_ITEM_BINDING ["number","displayValue"]`: works.
- "Newest" = `sys_created_on desc`: matches.
- Detail URL without sys_id gives "Page not found": confirmed.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | FLU-043 / 6.1 do not say what to do with `src/fluent/generated/keys.ts` and `node_modules/` when the generator cleans its own build (generator note 1). The delivered project worked, so the generator's choice (delete) was right. | 6.1, 14.2, FLU-043 |
| C-2 | `verify_readback.py` first line still shows the old path A hint (`--urls <instance URL>`), against CHK-017 (5) (generator note 2). Seen in `readback_commands.txt`. Small. | 14.1, tools |
| C-3 | No empty state for a detail look-up that returns no row (generator note 9). Not tested here. | 13.2 |
| C-4 | "Newest" rule and tie rule, and the always-present Accessibility warning (same as A). | P35, 14.3 |

## sys_ids created
App `4720125c508cefab83eb01c2e1150a4e` "UIBM J3 Fluent" (`x_906694_uibm_j3`), 16 rows (14 from `records.json`, ACL role row as `cb4c159975734237b69fb4746e609e21`, plus 2 `sys_module`). Added: `project/build.log`, `project/install.log`, `readback/`, the build output in `project/dist/`.
