# T3 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 15:34 to 15:46 Denver time. dev435256, UI Builder 30.1.12, admin. Commands from `project/`, every `now-sdk` command with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `npm run new-scope-id` (scopeId `2d6e10e1007c5a4691b8baf054e5f92b`), `npx now-sdk build`: "Build completed successfully", `grep ERROR` empty, 16 files in `dist/app/update/`, no delete folder, `check_page.py` on the built rows: RESULT clean. `npx now-sdk install -a pdi`: "Installation completed" at 15:35 Denver (rollback context `924e6332833c9b10d6401665eeaad3cb`). syslog "Duplicate entry" in last 15 min: 0. `sys_metadata` in the scope: 16 rows. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: ACL role row under `Acl()` sys_id `2db99ae5aa324d0193e49ee67013c265`, bound to `itil` `282bf1fac6112285017366cb5f867469`, as expected). ACL `x.906694.uibm-h3.*` `161f7105fb9849479bf1fdad8b606fde`: active true, admin_overrides true, advanced false, allow, read. |
| R | PASS | `/x/906694/uibm-h3/home`: heading "Newest active incidents" and 10 cards = the 10 newest active incidents. Two card clicks open the right detail. |
| B | PASS (note) | Both editor URLs open, no repair prompt, trees as the answer says. Banner noted. Save not pressed. |
| S | not run | Path C: Save needs "Edit in original scope" (banner below). |
| N | not run | Testers do not impersonate (PLAN). |

## Pre-flight
Step 0 (`sys_app` by scope or name, `sys_scope` by scope): both empty, so "Free: go on". Path `uibm-h3` and child paths: 0 rows (read before the install). ACL `x.906694.uibm-h3.*`: 0 rows. `itil` = `282bf1fac6112285017366cb5f867469`. `sn_ui_builder` 30.1.12. Company code 906694. All commands easy to follow; all already carried `-a pdi`.

`npx now-sdk build` was run without `-a` as the answer says (build is offline). The answer's read-back commands (printed by `verify_readback.py --alias pdi`) all carry `-a pdi` (9 of 9).

## R details
- Home (title "UIBM H3 Incidents Home"): `<h1>` "Newest active incidents", 10 `now-card` elements: INC0010204, 0203, 0202, 0201, 0199, 0200, 0198, 0197, 0196, 0195, the same as the Table API with `active=true^ORDERBYDESCsys_created_on`.
- Click on card INC0010202 -> `/x/906694/uibm-h3/detail/f63f133283b89b10d6401665eeaad351` -> "Incident INC0010202", "Short description: Other J8 test", "State: New".
- Back, click on card INC0010204 -> `/x/906694/uibm-h3/detail/b8eea3b6837c9b10d6401665eeaad347` -> "Incident INC0010204", "Short description: UIBM H4 test A", "State: New".
- Both checked against the Table API (display values). Number and short description changed between the two clicks; both states were "New".

## Stylized text tag
The answer sets `tag` = `p`. At run time each Stylized text renders `<p data-truncation="true" ...>` in its shadow root (card short description 1433x16; detail "Short description: ..." and "State: ..."). In the editor, Stylized text 1 shows "HTML tag: Paragraph" (greyed: other scope). Card number `<h2>`, detail number `<h1>`.

## B details
- First open of the home editor URL stayed blank (no title) for about 45 s; one reload opened it normally. I count this as a load delay, not a repair.
- Banner on both pages: "Different application scope. The page is in UIBM H3 Fluent." with the button "Edit in original scope". Save greyed.
- Home: tree Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; Look Up Records 1. Live cards in the canvas. Warning (1): Accessibility on Card Base Container 1.
- Detail: tree Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" (expected, EXP-029). Warning (1).

## The answer's untested guesses and how they came out
- None in the page shapes. Build file count 16 as the answer said. V02 note came as the answer said.
- "A detail URL with a `sysId` that matches no incident shows 'Incident ' with empty values": not tested.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | The template `project/README.md` and `package.json` still hold `now-sdk` commands with no `-a` (`npm run transform` = `now-sdk transform`; README install and query lines say "these commands have no -a, so now-sdk uses your default alias"). The answer's own commands all have `-a pdi`, but a user who follows the README or `npm run transform` reaches the default alias. When the user gave an alias, the generator should set it in these too, or the template should not hold alias-less instance commands. | 6.1 template, FLU-043 |
| C-2 | The answer's FLU-011 line says `now-sdk transform` without `-a pdi` (text, not a command block). Small. | APPLY_STEPS note 2 |
| C-3 | Same editor-warning and two-states gaps as path A (A-1, A-2). | 14.3, 15.4 |
| C-4 | No hint that a first editor open can stay blank for a while; reload before you call it a fault (v1.8 T3-7 is the same kind). | 14.3 |

## Records
App "UIBM H3 Fluent" `2d6e10e1007c5a4691b8baf054e5f92b` (16 rows), ACL `161f7105fb9849479bf1fdad8b606fde`, role row `2db99ae5aa324d0193e49ee67013c265`. Build and install logs `project/build.log`, `project/install.log`; read-back files `project/readback/`. `node_modules/` deleted after the run. No incident was changed.

## After reading gen-notes.md
The generator flags the same "newest" gap and the `heading_1` clash in the P51 example (it used `heading_2` in the card). It could not run `verify_readback.py --alias pdi` (its session refused it); in my run the tool printed 9 commands, all with `-a pdi`, and they worked. It cleaned the project as FLU-043 says (no `keys.ts`, no `node_modules`); my build made 16 files as it said. Its note 4 (the `/x/906694/uibm-h3/detail/<sys_id>` form is not printed in the prompt) is right, and the URL it wrote is the one the runtime used.
