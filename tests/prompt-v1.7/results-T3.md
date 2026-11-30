# Prompt v1.7 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 13:16 to 13:38 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm run new-scope-id`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean (0 notes). 10 cards = the 10 newest active incidents; clicks on INC0010184 and INC0010183 open the right detail ("State: In Progress", "State: New"). |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | Build and checks clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Page title + the same 10 cards; the same two clicks open the right detail. |

**Stylized text tag.** Both answers set `tag` = `p`. At run time each Stylized text is a `<p>` (13px) on the cards and on the detail lines. Card number `<h2>` on both paths; detail number `<h1>`. Both paths now write "State: ..." as Stylized text with `CONCAT` (in v1.6 path C used a Heading level 2 for it).

B: all four editor URLs (route sys_id form) open with no repair prompt; trees as the answers say. 1 warning per page (home: Accessibility on Card Base Container). Path C banner: "Different application scope. The page is in UIBM N3 Fluent." with "Edit in original scope". No Save was pressed.
N was not run: testers do not impersonate.

Pre-flight: both paths found the path, scope and name free (read before the path C install). Path A pre-flight was read with `now-sdk query -a pdi`, which the answer allows.

Test data: INC0010183 "UIBM N3 test card one" (New) and INC0010184 "UIBM N3 test card two" (In Progress), made by me through the Table API.

Browser note: other testers' sessions removed my tab group three times during the B check; I opened new tabs each time. The session's current application (Global) and update set (Default [Global]) were not changed by me.

## Compared with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.6; better than v1.0. No regression. |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.6; better than v1.0. No regression. Alias still `pdi` everywhere. |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | P51 still says "the repeater form ... still untested", against 0.3 and 7.6. Path C flags it again. Works for the seventh round; remove the sentence. (Open since v1.3.) | 13.2 (P51), 0.3, 7.6 | both |
| T3-2 | The editor check names "Missing test values" but not the warning that always comes (Accessibility on a clickable Card Base Container). (Open since v1.3.) | 14.3 | both |
| T3-3 | "Newest" has no tie rule; INC0010174 and INC0010175 share a created second. (Open since v1.3.) | P35 | both |
| T3-4 | Fluent template `package.json` still has `"deploy": "now-sdk install"` with no `-a`; `npm run deploy` would go to the default alias. (Open since v1.6.) | `prompt/tools/fluent_template` | T3/C |
| T3-5 | Path C again added a page heading the request did not ask for. Small. (Open since v1.6.) | 15.2 | T3/C |
| T3-6 | The checks do not ask for two test incidents in different states, so the click check cannot prove the detail reads the clicked incident. (Open since v1.5.) | 15.4 | both |
| T3-7 | Path A read-back default (open each URL, save the page as a file) is slow for a 22 KB macroponent page; the now-sdk form was easier. Small. | 14.1, 14.5 | T3/A |

## New platform facts
None new. Seen here (small): a retrieved set shows the `sys_created_on` written in the XML (the generator's time, 13:05 Denver), not the upload time (13:18).

## After reading gen-notes.md
Both generators flag the same P51 contradiction (T3-1) and the missing "newest" rule (T3-3). Path A also says the prompt never asks for the instance host, so every path A URL keeps `<instance>`, and `--check-commands` does not flag that placeholder (only a placeholder alias). That matches what I saw; it did not block the run. Path C's generator could not run the read-back command offline; the command it gave worked here.
