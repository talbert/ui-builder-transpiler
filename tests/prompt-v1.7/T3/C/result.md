# T3 path C (Fluent), result: PASS

Tester run 2026-11-30, about 13:16 to 13:38 Denver time. dev435256, UI Builder 30.1.12, admin. Every now-sdk command with `-a pdi` (the answer already has it).

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm run new-scope-id` kept `94fe812345f72c46846a0b7d8e9f3088`. Build "completed successfully", no `ERROR` in `build.log`, no `author_elective_update` folder, 16 files in `dist/app/update/`, `check_page.py dist/built-records.json` clean. `npx now-sdk install -a pdi` "Installation completed" at 13:17 (rollback context `61cec37e83749b10d6401665eeaad319`). No "Duplicate entry" in syslog (15 min). 16 `sys_metadata` rows in the scope, as the answer says. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the expected `Acl()` role row `d4f7731a3b664ea48e3aa2b9c300cafb` bound to `itil` `282bf1fa...`). ACL `x.906694.uibm-n3.*`: active, read, `ux_route`, `admin_overrides` true, allow. |
| R | PASS | `/x/906694/uibm-n3/home`: H1 "UIBM N3 newest active incidents" and 10 `now-card` elements (each 152 px high, full width), the 10 newest active incidents. Click on INC0010184 opened `/x/906694/uibm-n3/detail/aa7f433283b49b10d6401665eeaad375`: H1 "INC0010184", "UIBM N3 test card two", "State: In Progress". Click on INC0010183 opened `/detail/c67f8ffe83749b10d6401665eeaad3cb`: H1 "INC0010183", "UIBM N3 test card one", "State: New" (the values came about 5 s after the page; the first read showed empty text). No console error. |
| B | PASS | Home editor URL opens, no repair prompt. Tree Body > Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1, as the answer says; Look Up Records 1. 1 warning (Accessibility on Card Base Container 1). Detail editor URL: Heading 1, Stylized text 1, Stylized text 2, "Missing test values for URL parameters"; 1 warning. Save disabled; nothing pressed. Under heavy shared use the first open took 40 to 60 s of "Loading...". |
| S | not run | No natural change. Editor banner: "Different application scope. The page is in UIBM N3 Fluent." with the button "Edit in original scope". |
| N | not run | Not asked for T3; testers do not impersonate. |

## Pre-flight (step 0 and the other reads)
- `sys_app` scope `x_906694_uibm_n3` or name "UIBM N3 Fluent": 0 rows. `sys_scope`: 0 rows. Both free, so step 1 was not needed.
- `sys_ux_page_registry` path `uibm-n3`: 0 rows.
- `itil`: one row, `282bf1fac6112285017366cb5f867469`, global.
- 5 macroponents: Page Template, Heading, Stylized text, Workspace App Shell, Card Base Container.

## Stylized text tag
The answer sets `tag` = `p`. Each Stylized text renders `<p>` (13px): on the cards (short description) and on the detail page (short description and "State: ..."). Card number is Heading level 2 (`<h2>`); detail number level 1 (`<h1>`); the extra page title is `<h1>`.

## The answer's untested guesses and how they came out
- Default 7: card body `padding` 12px and page `gap` 12px. Works: the card text starts 28 px from the left edge, cards look normal, no layout problem.
- Default 2: extra page heading "UIBM N3 newest active incidents". Shows as an H1 above the cards. The request did not ask for it (harmless).
- "Newest" by `sys_created_on`: works.
- P51 repeater form: the answer flags the "still untested" sentence in P51 against 0.3/7.6 and follows 0.3/7.6. It works.

## Notes on the answer's steps
- All saved commands use `-a pdi`; the build has no alias (offline). No placeholder, no invented alias.
- `package.json` (from the template) still has `"deploy": "now-sdk install"` with no `-a`. The answer does not tell the user to use it, but `npm run deploy` would go to the default alias.
- The run-time URLs use `<instance>` for the host. OK.

## Hand fixes
None.

## Prompt problems found
- 13.2 (P51) still says the repeater form is untested; it contradicts 0.3 and 7.6 (the answer says so).
- 14.3: the always-present Accessibility warning is not named.
- `prompt/tools/fluent_template/package.json`: `deploy` script with no `-a`.
- 15.2: no rule against extra text the request did not ask for (page heading).
- 15.4: no advice to make two test incidents in different states for the click check (the answer's run-time check uses one "UIBM N3" card only).

## Records left on the instance
App `94fe812345f72c46846a0b7d8e9f3088` "UIBM N3 Fluent" (16 rows), ACL role row `d4f7731a3b664ea48e3aa2b9c300cafb`. Test incidents INC0010183 and INC0010184 (shared with T3/A). Added in this folder: `readback/`, `project/install.log`, new `project/build.log` and `project/dist/built-records.json`. `project/node_modules` deleted at the end (rebuild with `npm install`).
