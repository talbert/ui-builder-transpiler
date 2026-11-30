# Prompt v1.5 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 10:03 to 10:11 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean (0 notes). 10 cards = the 10 newest active incidents; clicks on INC0010165 and INC0010166 open the right detail ("State: New" and "State: In Progress"); the direct detail URL works too. |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | Build and `check_page.py` clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Title + the same 10 cards; the same two clicks open the right detail. |

**Stylized text tag.** Both answers set `tag` = `p` (JSON_LITERAL). At run time the text is a `<p>` (13px) inside the `now-stylized-text` shadow root, on the cards and on the detail lines. The editor (path A) shows "HTML tag: Paragraph". Card number: path A `H3` (`level` "3"), path C `H2`; page title and detail number `H1` 24px. Path C writes the state line as one Stylized text with a `CONCAT` ("State: " + state): it renders the full line. Path A writes "Short description: ..." and "State: ..."; path C writes the short description alone and "State: ...".

B: all four editor URLs (route sys_id form) open with no repair prompt, and the trees are as the answers say. List pages: 1 Accessibility warning (Card Base Container). Detail pages: 1 Performance warning ("not eligible for early evaluation") and the expected "Missing test values" notice. Path C: banner "Different application scope. The page is in UIBM Y3 Fluent." and Save disabled. No Save was pressed.
N was not run: testers do not impersonate.

Test data: I made INC0010165 "UIBM Y3 test card one" (New) and INC0010166 "UIBM Y3 test card two" (In Progress). The two states prove the detail page shows the state of the clicked incident. Both still have `sys_mod_count` 0.

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Verdict |
|---|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.4; better than v1.0. No regression. The `tag` `p` fix of v1.4 holds. |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | PASS | Same as v1.1 to v1.4; better than v1.0. No regression. One small new problem in the answer: it invents a new alias (C-1 below). |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | The editor check names "Missing test values" but not the two warnings that always come: Accessibility on a clickable Card Base Container, Performance "not eligible for early evaluation" for a look-up whose `encodedQuery` is a `CONCAT` with a route prop. Open since v1.3. | DATA-016, 14.3, P51 | T3/A, T3/C |
| T3-2 | "Newest" has no default field; both answers took `sys_created_on`, and several incidents share one created second, so the order in a tie is not fixed. Open since v1.3. | P35 | both |
| T3-3 | P51 still says, in its Z2 note, "the repeater form ... still untested", against 0.3 and 7.6. Both answers flag it again. It works for the fifth round; remove the sentence. | 13.2 F (P51), 0.3, 7.6 | both |
| T3-4 | No `now-sdk` alias question. Path A took `pdi`; path C invented `uibm-y3-pdi` and told the user to make it with `now-sdk auth --add` (a password step). The saved file holds an alias that does not exist here. Add an alias question to 15.1, with "use your existing alias" as the default. | 15.1, 14 (CHK-017), tools (`verify_readback.py --alias`) | T3/C (T3/A guessed right) |
| T3-5 | The 7.6 repeater node prints the card children as placeholders, so the answers pick `level` by guess ("3" on A, "2" on C). Both render; print the tested child nodes. | 7.6, CMP-019 | both |
| T3-6 | Check 7 (path A) does not ask for two test incidents in different states; without that the click check cannot prove that the detail reads the clicked incident. | 15.4 checks | T3/A |

## New platform facts seen
- Nothing new. Confirmed again: `tag` `p` on Stylized text renders a `<p>` (13px) and the editor shows "HTML tag: Paragraph". A Stylized text `text` bound to a `CLIENT_TRANSFORM` `CONCAT` renders the joined string (path C); it was marked untested in the answer and is now proved on path C.
- A route ACL made by Fluent `Acl()` gets a new role-row sys_id, not the one in the record list (V02, as before).

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `645c4464b8bd4b8eab47fae82002b13f`, local set `bfc2a6f6837c5b10d6401665eeaad349`. T3/C: app `6231ff8f4b182fe72cbfbc09d3013def` (16 rows), rollback `ea7266b6837c5b10d6401665eeaad3aa`. Incidents INC0010165 and INC0010166. No other record changed. I did not change the current application or update set (Global, Default [Global]). My Chrome tabs were closed. `node_modules` under `T3/` deleted.
