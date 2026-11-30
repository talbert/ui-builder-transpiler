# Prompt v1.6 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 11:39 to 11:50 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean (0 notes). 10 cards = the 10 newest active incidents; clicks on INC0010174 and INC0010175 open the right detail ("State: New" and "State: In Progress"). |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | Build and checks clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Title + the same 10 cards; the same two clicks open the right detail. |

**Stylized text tag.** Both answers set `tag` = `p`. At run time the text is a `<p>` (13px) on the cards and on the detail lines. Card number: `<h2>` on both paths (both now use `level` "2"; in v1.5 path A used "3"). Detail number `<h1>` 24px. Path A writes "Short description: ..." and "State: ..." as Stylized text with `CONCAT`; path C writes the short description alone and "State: ..." as a Heading level 2.

B: all four editor URLs (route sys_id form) open with no repair prompt; trees as the answers say. 1 warning per page (home: Accessibility on Card Base Container). The first open of two editor pages hung on "Loading..." for 90 to 120 s while many testers used the editor; a reload opened each in about 30 s. Path C banner: "Different application scope. The page is in UIBM M3 Fluent." with "Edit in original scope"; Save disabled. No Save was pressed.
N was not run: testers do not impersonate.

Test data: INC0010174 "UIBM M3 test card one" (New) and INC0010175 "UIBM M3 test card two" (In Progress), made by me. Both still have `sys_mod_count` 0.

## Compared with v1.0 to v1.5

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Verdict |
|---|---|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.5; better than v1.0. No regression. |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.5; better than v1.0. No regression. Better than v1.5 on the alias: path C now uses `pdi` and does not invent an alias (v1.5 problem T3-4 is fixed). |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | P51 still says "the repeater form ... still untested", against 0.3 and 7.6. Both answers flag it again. It works for the sixth round; remove the sentence. (Open since v1.3.) | 13.2 (P51), 0.3, 7.6 | both |
| T3-2 | The editor check names "Missing test values" but not the warning that always comes (Accessibility on a clickable Card Base Container; 1 warning on the detail page). (Open since v1.3.) | 14.3, DATA-016 | both |
| T3-3 | "Newest" has no default field (P35); several incidents share a created second, so the order in a tie is not fixed. (Open since v1.3.) | P35 | both |
| T3-4 | The Fluent template `package.json` has `"deploy": "now-sdk install"` with no `-a`. The answer does not use it, but `npm run deploy` would go to the default alias. | `prompt/tools/fluent_template`, 14 | T3/C |
| T3-5 | Path C added a page heading the request did not ask for; path A did not. The prompt has no rule on extra text. Small. | 15.2 | T3/C |
| T3-6 | The checks still do not ask for two test incidents in different states; without that the click check cannot prove the detail reads the clicked incident. (Open since v1.5.) | 15.4 | both |

Fixed since v1.5: the alias (v1.5 T3-4) and the card `level` guess (v1.5 T3-5: both answers now use "2").

## New platform facts seen
Nothing new. Confirmed again: `tag` `p` renders `<p>` 13px; a Stylized text `text` bound to a `CONCAT` renders the joined string (now on path A too); a Fluent `Acl()` role row gets its own sys_id (V02).

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `ed4f824c4d98653665fbb246ef0c1c0d`, local set `24f8b27a83709b10d6401665eeaad3d9`. T3/C: app `1426a76dd9f28593dfe124372420a4b9` (16 rows), rollback `7ca8323a83709b10d6401665eeaad31a`. Incidents INC0010174 and INC0010175. No other record changed. I did not change the current application or update set (Global, Default [Global]). My Chrome tab was closed. `node_modules` under `T3/` deleted.
