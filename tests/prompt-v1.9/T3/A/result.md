# T3 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 15:34 to 15:46 Denver time. dev435256, UI Builder 30.1.12, admin session, my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Preview: Succeeded, 0 collisions, total 14, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set `3eae2736837c9b10d6401665eeaad372` complete, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT: clean. ACL `now.uibm-h3.*`: active true, admin_overrides true, advanced false, allow, read; role row `itil` `282bf1fac6112285017366cb5f867469`. |
| R | PASS | 10 cards = the 10 newest active incidents (same order as the Table API with `ORDERBYDESCsys_created_on`). Card click opens the right detail (two cards). No console error. |
| B | PASS (note) | Both editor URLs open, no repair prompt, trees as the answer says, no extra group node. 1 warning per page (see below). Save not pressed. |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate (PLAN). |

## Pre-flight
Read with the answer's `now-sdk query` option, always with `-a pdi` (run from the T3/C project folder after its `npm install`).
1. `itil` = `282bf1fac6112285017366cb5f867469` (as written, no rebuild).
2. Path `uibm-h3` and child paths: 0 rows (read before the T3/C install).
3. ACL `now.uibm-h3.*`: 0 rows.
4. App config "UIBM H3 Incidents" in Global: 0 rows.
5. `sn_ui_builder` 30.1.12.
Easy to follow.

## Import note (not a fault of the answer)
When I uploaded `uibm_h3_incidents.xml` (about 15:36), no new retrieved set came. There was already a retrieved set "UIBM H3 Incidents" `3ba46aaee29ac14ed1f7a9e3d45dc854`, state "loaded", made at 15:21:46 Denver by admin, with the same remote sys_id `9993be1056c5411056f184450bbfcda4` as the file and 14 `sys_update_xml` rows. The XML file in this folder was written at 15:21, so that set was loaded from this same file about 46 s after it was written. Who loaded it is not known: the generator's notes say it touched no instance, and I did not upload before 15:36. The platform did not make a second retrieved set for the same remote sys_id. I previewed and committed that set. Its 14 rows are the same file, so this does not change the result.

## R details
- Home `/now/uibm-h3/home`: Heading "UIBM H3 Incidents" (`<h1>`), then 10 `now-card` elements. Each card: number as `<h2>` (30px high), short description as Stylized text.
- First load: INC0010203 ... INC0010194 (INC0010204 was made by another tester a moment later). After reload: INC0010204, 0203, 0202, 0201, 0199, 0200, 0198, 0197, 0196, 0195 = the Table API list exactly (0199 and 0200 have the same `sys_created_on` second).
- Click on card INC0010203 -> `/now/uibm-h3/detail/20cf973683b89b10d6401665eeaad323` -> "Incident INC0010203", "Short description: UIBM J4 test A fix", "State: New".
- Back, click on card INC0010201 -> `/now/uibm-h3/detail/323fdffe83789b10d6401665eeaad3f0` -> "Incident INC0010201", "Short description: UIBM J8 test A", "State: New".
- Both checked against the Table API (display values): same number, short description and state. Both incidents happened to be "New", so the state text did not change between the two cards; number and short description did.
- No console error on the detail page.

## Stylized text tag
The answer sets `tag` = `p` on all Stylized text. At run time each one is `<now-stylized-text>` with `<p data-truncation="true" ...>` inside the shadow root: card short description (16px high, normal body text), "Short description: ..." and "State: ..." on the detail page (1512x16 each). In the editor, Stylized text 1 shows "HTML tag: Paragraph". Detail number is a Heading `<h1>` "Incident INC...".

## B details
- Home: tree Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; data resource Look Up Records 1. Canvas shows the cards with live data. Warning (1): Accessibility, "Provide a concise description ..." on Card Base Container 1.
- Detail: tree Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" (expected, EXP-029). Warning (1): Performance, "This data broker is not eligible for early evaluation ..." on Look Up Records 1.
- No "Can't edit" message this time (v1.8 saw it once).

## The answer's untested guesses and how they came out
- The answer says nothing in the page shapes is untested. All shapes worked.
- `sys_created_on` desc for "newest": worked as the answer said.
- The `itil` sys_id from the base system: right on this instance.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| A-1 | The editor check names "Missing test values" but not the two warnings that always come (Accessibility on a clickable Card Base Container; Performance "not eligible for early evaluation" on the detail look-up with a `CONCAT` query). Same as v1.8 T3-1, still open. | 14.3 |
| A-2 | The checks do not ask for two test incidents in different states, so the "State" value may not change between the two clicks. Same as v1.8 T3-3. | 15.4 |
| A-3 | Upload of a file whose remote set is already loaded gives no new retrieved set; the answer could say "if a retrieved set with this name is already loaded, open it and preview it" (or "delete the old one first"). | 14.2 import steps |

## Records
Retrieved set `3ba46aaee29ac14ed1f7a9e3d45dc854`, local set `3eae2736837c9b10d6401665eeaad372`, the 14 rows of `records.json` (ids as written). Read-back files in `readback/`. No incident was changed. The session's current application (Global) and update set (Default [Global]) were not changed by me.

## After reading gen-notes.md
The generator flags "newest" with no rule (same as v1.8 T3-2) and the `heading_1` id clash in the P51 example (it renamed the card heading `heading_2`; the tree shows this). It says it touched no instance, so the retrieved set loaded at 15:21:46 was not its upload (origin unknown). Its note 8 (`verify_readback.py` header with a relative directory) matches v1.8 T3-6. Its note 4 (CONCAT literal parts are not translatable) is true at run time: "Incident ", "Short description: " and "State: " are plain text.
