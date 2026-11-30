# T3 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 11:39 to 11:50 Denver time. dev435256, UI Builder 30.1.12. Commands from `project/`: `npm install`, `to_fluent.py` again, `npx now-sdk build`, `xml_to_records.py` + `check_page.py`, `npx now-sdk install -a pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "completed successfully", no ERROR line, no `author_elective_update/` folder, 16 files in `dist/app/update/`; `check_page.py dist/built-records.json` clean. Install 11:40:30 to 11:40:37: "Installation completed". Rollback context `7ca8323a83709b10d6401665eeaad31a`. |
| Q | PASS | No "Duplicate entry" in syslog (15 min). 16 `sys_metadata` rows in scope `1426a76dd9f28593dfe124372420a4b9` (as the answer says). `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the `Acl()` role row is `1b0eedeb25da4ceeb12ff84b802485a2`, role `itil`; expected). Route ACL `x.906694.uibm-m3.*`: active, `read`, `ux_route`, `admin_overrides` true, allow. |
| R | PASS | `/x/906694/uibm-m3` lands on `home`: heading "Newest active incidents" and 10 cards = the 10 newest active incidents. Click on INC0010174 opens `/x/906694/uibm-m3/detail/2b29baba...` with "INC0010174", "UIBM M3 test card one", "State: New". Click on INC0010175 opens its own sys_id with "State: In Progress". |
| B | PASS | Both editor URLs open with no repair prompt. Home tree: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1. Detail tree: Heading 1, Stylized text 1, Heading 2, and the "Missing test values" notice. 1 warning on each page. The first open of the home page hung on "Loading..." for about 90 s (many testers in the editor); a reload opened it in about 30 s. Save not pressed. |
| S | not run | No natural change. Editor banner on both pages: "Different application scope. The page is in UIBM M3 Fluent." with the button "Edit in original scope". Save is disabled. |
| N | not run | Testers do not impersonate (PLAN). |

## Pre-flight
Step 0: `sys_app` and `sys_scope` for `x_906694_uibm_m3` / "UIBM M3 Fluent": both empty (free). Step 0b: no registry `uibm-m3`; `itil` one row (Global); company code 906694; UI Builder 30.1.12; the 3 components exist. Easy.

## Stylized text tag
`tag` `p` on Stylized text: renders `<p>` 13px on the cards and on the detail short description. Card number `<h2>` 24px; page title and detail number `<h1>` 24px; the state line is a Heading level 2 (`<h2>` 24px, "State: New"). The page has 0 padding (the text starts at the left edge; path A has 16px). Style only.

## Alias in saved files
`readback-commands.txt` holds `-a pdi` on every command. No placeholder, no invented alias. Note: `project/package.json` has the template script `"deploy": "now-sdk install"` with no `-a`; the answer never tells the user to run it.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Card title Heading `level` "2" in the repeater | Renders `<h2>`. |
| Detail state line as Heading with `CONCAT` of `JSON_LITERAL` + `DATA_OUTPUT_BINDING` | Works: "State: New" / "State: In Progress". |
| P51 "repeater form still untested" (flagged as a prompt conflict) | Works, as in all rounds since v1.1. |

## Hand fixes
None.

## Prompt problems found
- P51 in 13.2 still says the repeater form is untested (the answer flags the clash with 0.3 and 7.6). Section 13.2 (P51).
- The answer adds a page heading "Newest active incidents" that the request did not ask for. Harmless; the prompt gives no rule against extra text. Section 15.2 (defaults).
- The template `package.json` script `deploy` has no `-a`. A user who runs `npm run deploy` would install to the default alias. Section 14 / `prompt/tools/fluent_template`.

## Records left on the instance
App `1426a76dd9f28593dfe124372420a4b9` "UIBM M3 Fluent" (16 rows). Incidents INC0010174 and INC0010175 (shared with T3/A). The session's application and update set were not changed. My tab was closed. `node_modules` deleted after the run.

## Files changed or added
`project/src/fluent/uibm_m3.now.ts` rewritten by `to_fluent.py` (same 14 records), `project/build.log`, `project/install.log`, `project/dist/`, `readback/`.
