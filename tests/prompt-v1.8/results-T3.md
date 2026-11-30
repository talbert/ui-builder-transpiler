# Prompt v1.8 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 14:21 to 14:29 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS (note) | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean (0 notes). 10 cards = the 10 newest active incidents; clicks on INC0010192 and INC0010191 open the right detail ("State: In Progress", "State: New"). First editor open showed "Can't edit. There is an unknown issue." once; a reload opened it normally. |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | Build and checks clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Same 10 cards, no extra page heading; the same two clicks open the right detail with "Short description: ..." and "State: ...". |

**Stylized text tag.** Both answers set `tag` = `p`. At run time every Stylized text is a `<p>` (13px): card short description on both paths, detail short description on both, and "State: ..." on path C. Card number `<h2>` on both paths; detail number `<h1>`. Path A writes "State: ..." as a Heading level 3 (`<h3>`, 24px, `CONCAT`); path C writes it as Stylized text with `CONCAT` (`<p>`).

B: all four editor URLs (route sys_id form) open with no repair prompt; trees as the answers say; 1 warning per page (home: Accessibility on Card Base Container). Path C banner: "Different application scope. The page is in UIBM J3 Fluent." with "Edit in original scope". No Save was pressed. The path A home page showed "Can't edit. There is an unknown issue." on the first open only (header without the experience name, stage "No URL and/or Screen"); the v1.7 N3 page opened fine next, and the J3 page opened normally on the second try. I count B as PASS with a note.

N was not run: testers do not impersonate.

Pre-flight: both paths found the path, scope, name and ACL name free (read before the installs). Path A pre-flight was read with `now-sdk query -a pdi`.

Test data: INC0010191 "UIBM J3 test card one" (New) and INC0010192 "UIBM J3 test card two" (In Progress), made by me through the Table API.

Browser note: other testers' tabs were in the same tab group; I used and closed only my own tab. The session's current application (Global) and update set (Default [Global]) were not changed by me.

## Compared with v1.0 to v1.7

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | v1.8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.7; better than v1.0. No regression. The instance host is now in every URL (no `<instance>` placeholder, the v1.7 gen-note). |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.7; better than v1.0. No regression. Small gains: no extra page heading (v1.7 T3-5 fixed), no `deploy` script without an alias in `package.json` (v1.7 T3-4 fixed). |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | The editor check names "Missing test values" but not the warning that always comes (Accessibility on a clickable Card Base Container). (Open since v1.3.) | 14.3 | both |
| T3-2 | "Newest" has no default (created or updated) and no tie rule; both generators flag it. (Open since v1.3.) | P35, A.1 | both |
| T3-3 | The checks still do not ask for two test incidents in different states, so a tester must add them to prove the detail reads the clicked incident. (Open since v1.5.) | 15.4 | both |
| T3-4 | P71 "cards for each record" points to the EVAM set first and calls the repeater + Card Base Container form `[B]`, against P28/P51/7.6 (generator A note 2). | 13.2 group I | T3/A |
| T3-5 | FLU-043 does not say to delete `src/fluent/generated/keys.ts` and `node_modules/` after the generator's own build (generator C note 1). | 6.1, FLU-043 | T3/C |
| T3-6 | `verify_readback.py` header line still prints the old path A hint `--urls <instance URL>`, against CHK-017 (5). | 14.1, tools | T3/C |
| T3-7 | No hint that a first editor open can show "Can't edit. There is an unknown issue." for a moment; reload before calling it a fault. Small, seen once. | 14.3 | T3/A |
| T3-8 | P02 does not print a tested Stylized text `text` with `CONCAT`; this run proves it works (path C), so P02/P03 can mark it `[T]`. | 13.2 P02, P03 | T3/C |

## New platform facts
- Stylized text `text` as a `CLIENT_TRANSFORM` `CONCAT` of a `JSON_LITERAL` and a `DATA_OUTPUT_BINDING` renders the joined text (path C, two incidents). Earlier runs proved `CONCAT` only on a Heading `label`.
- Seen once (not proved): the UI Builder editor can show "Can't edit. There is an unknown issue." with a right tree but no header and "No URL and/or Screen" on the first open of a just-imported page, and open normally on reload.

## After reading gen-notes.md
Both generators flag the missing "newest" rule (T3-2). Path A chose a Heading for "State: ..." to stay on a tested form; path C chose Stylized text `CONCAT` and flagged it as untested, which this run now proves. Path C's note about `keys.ts` matches what I found: the delivered project had no `keys.ts` and the build made a new one; it installed clean. The A note about the alias `pdi` having no use on the URL default path is true; the answer gave `readback_global.sh` with `-a pdi`, which I used.
