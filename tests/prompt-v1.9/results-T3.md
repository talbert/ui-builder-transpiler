# Prompt v1.9 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 15:34 to 15:46 Denver time. Path A: upload, preview, commit in my own Chrome tab (closed at the end). Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS (note) | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean (0 notes). 10 cards = the 10 newest active incidents; clicks on INC0010203 and INC0010201 open the right detail (number, short description, state). |
| T3/C | PASS | PASS | PASS | PASS (note) | not run (banner noted) | not run | **PASS** | Build clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Same 10 cards under "Newest active incidents"; clicks on INC0010202 and INC0010204 open the right detail. |

**Stylized text tag.** Both answers set `tag` = `p`. At run time every Stylized text is a `<p>` inside `now-stylized-text` (16px high body text): card short description, and "Short description: ..." and "State: ..." on the detail page (both paths write these two with `CONCAT`). The editor shows "HTML tag: Paragraph". Card number is `<h2>`, detail number `<h1>` "Incident INC...".

**R note.** The 10 cards matched the Table API list `active=true^ORDERBYDESCsys_created_on` exactly, including ties in the same second. The two clicked incidents on each path were both "New" (there was no "UIBM H3" incident; I made none, as reading needs no test data). Number and short description changed between the clicks, and each detail matched the Table API display values of that sys_id.

**B note.** All four editor URLs (route sys_id form) open with no repair prompt; trees as the answers say; 1 warning per page (home: Accessibility on Card Base Container; path A detail: Performance "data broker is not eligible for early evaluation"). Path C banner: "Different application scope. The page is in UIBM H3 Fluent." with "Edit in original scope". The path C home editor stayed blank for about 45 s on the first open and opened normally on reload. No Save was pressed.

**Import note (path A).** A retrieved set "UIBM H3 Incidents" with the file's remote sys_id was already loaded at 15:21:46 (state "loaded", 14 rows, 46 s after the XML was written; origin unknown, the generator says it touched no instance). My upload at 15:36 made no second set. I previewed and committed that set.

N was not run: testers do not impersonate. Pre-flight: both paths found path, scope, name and ACL name free before the installs (read with `now-sdk query -a pdi`). The session's current application (Global) and update set (Default [Global]) were not changed by me. `node_modules/` under T3/C deleted at the end.

## Compared with v1.0 to v1.8

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | v1.9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.8; better than v1.0. No regression. "State: ..." is now Stylized text `CONCAT` (`<p>`), not a Heading level 3 as in v1.8. |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.8; better than v1.0. No regression. A page heading is back ("Newest active incidents"); v1.8 had none. It is not wrong (the request does not forbid it). |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | The editor check names "Missing test values" but not the warnings that always come (Accessibility on a clickable Card Base Container; Performance "not eligible for early evaluation" on a `CONCAT` look-up). Open since v1.3. | 14.3 | both |
| T3-2 | "Newest" has no default (created or updated) and no tie rule; both generators flag it again. Open since v1.3. | P35, A.1 | both |
| T3-3 | The checks do not ask for two test incidents in different states, so "State" may not change between the two clicks (it did not in this run). Open since v1.5. | 15.4 | both |
| T3-4 | P51 / 7.6 example names the card child `heading_1`, which clashes with a page heading `heading_1` (ID-005!); both generators renamed it by hand. | 7.6, P51 | both |
| T3-5 | The Fluent template `README.md` and `package.json` (`"transform": "now-sdk transform"`) still hold instance commands with no `-a`; the answer's own commands all carry `-a pdi`, but `npm run transform` or the README lines reach the default alias. The answer's FLU-011 line also says `now-sdk transform` without `-a pdi`. | 6.1 template, FLU-011, FLU-043 | T3/C |
| T3-6 | No hint that a first editor open can stay blank (or show "Can't edit", v1.8 T3-7) for a while; reload before calling it a fault. | 14.3 | T3/C |
| T3-7 | If a retrieved set with the same remote sys_id is already loaded, the upload gives no new set; the import steps could say "open the loaded set and preview it" (or delete it first). | 14.2 | T3/A |
| T3-8 | `CONCAT` literal parts are `JSON_LITERAL`, not translatable, against Section 2.3 / P97 (generator A note 4). Works at run time; the prompt should say it is accepted. | 2.3, P03, P97 | both |

## New platform facts
- No new fact proved. Confirmed again: Stylized text `text` as `CONCAT` renders the joined text (now on path A too).
- Seen (not proved as a rule): uploading an update set XML whose remote sys_id is already in `sys_remote_update_set` (state "loaded") makes no second retrieved set.

## Records left on the instance
T3/A: retrieved set `3ba46aaee29ac14ed1f7a9e3d45dc854`, local set `3eae2736837c9b10d6401665eeaad372`, 14 rows (registry `5863c40211a94b3eb562bf32ac2af68f`). T3/C: app "UIBM H3 Fluent" `2d6e10e1007c5a4691b8baf054e5f92b` (16 rows, registry `c9c95ef7e16c4f4a9df1ca08a67c2a5b`), rollback context `924e6332833c9b10d6401665eeaad3cb`. No incident was made or changed.
