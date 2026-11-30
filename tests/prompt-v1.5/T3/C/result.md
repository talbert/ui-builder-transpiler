# T3 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 10:03 to 10:11 Denver time. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `T3/C/project`. Browser checks in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build (SDK 4.14.3): "Build completed successfully", `grep ERROR build.log` empty, no `author_elective_update` folder, 16 files in `dist/app/update`. `xml_to_records.py` + `check_page.py` on the build: 16 records, 0 errors, 0 warnings, 0 notes, RESULT clean. Install 10:03:40 to 10:03:48: "Installation completed"; rollback context `ea7266b6837c5b10d6401665eeaad3aa`; app `6231ff8f4b182fe72cbfbc09d3013def`. |
| Q | PASS | syslog "Duplicate entry" in the last 15 minutes: 0 rows. `sys_metadata` in scope `6231ff8f...`: 16 rows (expected 16). ACL `x.906694.uibm-y3.*` `87a5fd2c...`: active, read, type `ux_route`, `admin_overrides` true, allow; role row `95ffc42968cf4646aea109652c584c24` -> `itil` `282bf1fa...`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: role row under its own sys_id, as the answer said), RESULT clean. |
| R | PASS | Title + 10 cards = the 10 newest active incidents; two different cards open the right detail page. No console error. |
| B | PASS | Both editor URLs open with no repair prompt; trees as the answer says. |
| S | not run | No natural change. Banner on both pages: "Different application scope. The page is in UIBM Y3 Fluent." with the button "Edit in original scope" (not pressed). Save disabled. |
| N | not run | Testers do not impersonate (PLAN.md). |

## Pre-flight (APPLY_STEPS step 0)
All with `now-sdk query -a pdi`, read-only: `sn_ui_builder` 30.1.12; company code 906694; `sys_app` scope `x_906694_uibm_y3` or name "UIBM Y3 Fluent": 0 rows; `sys_scope` `x_906694_uibm_y3`: 0 rows; registry path `uibm-y3`: 0 rows; `itil`: 1 row (global); 5 macroponents found (Page Template, Heading, Stylized text, Workspace App Shell, Card Base Container); broker `b997a840...` 1 row; `sys_ux_event` `8b82bf18...` 1 row; `sys_ux_app` Unified Navigation 1 row. Nothing taken, so I went on.

The answer uses a new alias `uibm-y3-pdi` everywhere and tells the user to make it with `now-sdk auth --add` (the SDK asks for the password). I did not make it: the test rules allow only `-a pdi`, which points to the same instance. I changed only the alias in the read-back commands (copy in the scratchpad, `-a pdi`), not the saved file.

## R in detail
Test data: INC0010165 "UIBM Y3 test card one" (New) and INC0010166 "UIBM Y3 test card two" (In Progress), made for this group (see `T3/A/result.md`).

- `/x/906694/uibm-y3/home`: heading "UIBM Y3 Incidents" (`H1`), then 10 `now-card`: INC0010166, 0165, 0164, 0162, 0163, 0160, 0161, 0159, 0158, 0157. Same 10 as the `now-sdk` read of the newest active incidents.
- Click on INC0010165: URL `/x/906694/uibm-y3/detail/dd136a3a837c5b10d6401665eeaad37d`; shows "INC0010165", "UIBM Y3 test card one", "State: New".
- Back, click on INC0010166: URL `/x/906694/uibm-y3/detail/ed136a3a837c5b10d6401665eeaad3ec`; shows "INC0010166", "UIBM Y3 test card two", "State: In Progress". No console error.
- Data unchanged (`sys_mod_count` 0 on both).

**Stylized text tag.** `tag` = `p` (JSON_LITERAL) on all three Stylized text elements. At run time a `<p>` in the shadow root, 13px, on cards and detail page. Card number: `now-heading` `H2` (no `level` set; default), text 16px from the card edge (the card's inner div has 16px padding). Page title and detail number `H1` 24px. The answer's untested guess "Stylized text `text` bound to a `CLIENT_TRANSFORM` CONCAT" (the "State: ..." line) renders the full line.

## B details
- Page 1 `/now/builder/ui/edit/experience/7a2225e5b2044f30bbbe41c5be9d8888/c604725eeb0c424eb3fac49280a60acc/7e36208d36574a58845d545e57020da9`: no repair prompt. Tree: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1. No extra group node. 1 warning (by the badge; the same Accessibility warning as path A).
- Page 2 `.../96cbfe66056443678e1b521e6fbba81a/020cbc67d7f54e9490ce7b493139601c`: no repair prompt. Tree: Heading 1, Stylized text 1, Stylized text 2. "Test values (1)", "Missing test values" notice (expected). 1 warning: Performance, Look Up Records 1 ("not eligible for early evaluation"); not listed in the answer.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Stylized text `text` = `CLIENT_TRANSFORM` CONCAT ("State: " + state) | Works: "State: New", "State: In Progress". |
| Data output binding by index `results[0]...` | Works. |
| `CONCAT("sys_id=", props sysId)` query | Works; gives the Performance editor warning. |
| Repeater form of the card click (P51) | Works on two cards. |
| Card children with `slot` null and `overrides.layout` with `version` | Render inside the card. |
| Cards with no gap | One under the other, thin border, no gap. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | The answer invents a new alias (`uibm-y3-pdi`) and makes the user add it with a password, though the facts give no alias. A user who already has an alias must edit `verify_commands.txt` and every command. Path A of the same test took the plain name `pdi`. The prompt should say: when no alias is given, write `-a <your alias>` once in a variable or ask, and do not tell the user to make a new one. | 15.1 (A-list, alias), 15.3, tools (`verify_readback.py --alias`) |
| C-2 | Editor warnings not listed (Accessibility page 1, Performance page 2). Same as A-1, still open. | DATA-016, 14.3 |
| C-3 | "Newest" ties in `sys_created_on`. Still open. | P35 |
| C-4 | P51 "still untested" text again (same as A-3). | 13.2 F (P51) |

## Alias in saved files
`verify_commands.txt` holds `uibm-y3-pdi`: a real alias name, not a literal `<alias>`, but it does not exist on this machine (see C-1).

## sys_ids created
App `6231ff8f4b182fe72cbfbc09d3013def` (16 rows, ids as in `records.json`; ACL role row `95ffc42968cf4646aea109652c584c24`), rollback context `ea7266b6837c5b10d6401665eeaad3aa`.
Files added or changed: `project/npm.log`, `project/build.log`, `project/install.log`, `project/dist/`, `readback/`, `result.md`. `project/node_modules` deleted at the end. The session's current application and update set were not changed.
