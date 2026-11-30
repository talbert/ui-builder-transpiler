# Prompt v1.3 rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 00:28 to 00:45 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean. 10 cards = the 10 newest active incidents; clicks on INC0010146 and INC0010147 open the right detail (number, short description, "State: New"). |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Same 10 cards (plus a page title); clicks on INC0010146 and INC0010147 open the right detail. |

B: both answers give the editor URL with the route sys_id; it opens each page, no repair prompt. List pages: 1 Accessibility warning (Card Base Container). Detail pages: 1 Performance warning ("not eligible for early evaluation", Look Up Records 1) and the expected "Missing test values" notice. Path C shows the banner "Different application scope. The page is in UIBM W3 Fluent." with Save disabled.
N was not run: testers do not impersonate.

Test data: I made INC0010146 "UIBM W3 test card one" and INC0010147 "UIBM W3 test card two" (no active "UIBM W3" incident existed).

## Compared with v1.0, v1.1 and v1.2

| Run | v1.0 | v1.1 | v1.2 | v1.3 | Verdict |
|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | Same as v1.1 and v1.2; better than v1.0. No regression. The v1.3 change to A.2 and `to_fluent.py` built and installed clean (16 files, 16 rows). |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | Read-back commands from `verify_readback.py` must run in a folder where the SDK is installed; path A says to run them from the repository root, where `npx now-sdk` has no SDK. Same as v1.2 T3-1. | 14.3, 14.4 | T3/A |
| T3-2 | Detail page look-up with `encodedQuery` = `CONCAT("sys_id=", props.sysId)` gives the editor warning "not eligible for early evaluation" (Performance). Neither answer lists it. DATA-016 names it only for a `STATE_BINDING` input; add the `CONTEXT_BINDING` (route prop) case and list it in the editor check. | DATA-016, 14.3 | T3/A, T3/C |
| T3-3 | Stylized text renders as `h1` when `tag` is not set, so on path A the short description is larger than the number heading. P02 should say to set `tag` (for example `p`) for body text. Path C set `tag` `p` and looks right. | P02, Appendix H | T3/A |
| T3-4 | While the editor is still loading, the badge can show 1 error "Your macroponent is referencing a sys_ux_event record with ID 8b82bf18e5276c8e423b6e4e0889b463, that no longer exists". The row exists, and the error goes away after full load. Tell testers to read the badge only after the page is fully loaded. | 14.3 (editor check) | T3/A, T3/C |
| T3-5 | "Newest" by `sys_created_on` alone: INC0010138 and INC0010139 share one created second. Same as v1.2 T3-3; the generators again ask for a default field. | P35 | T3/A, T3/C |

The generators' own notes (read after the results) also name: P51 still says both `[T]` and "still untested" (13.2 F); Section 7.5 names "Card base" as a named-slot parent, against Appendix H and 7.6; the Section 7.6 repeater node uses shorthand for the children; A.1 vs A.2 domain fields on path C are unclear; the role row in the built path C file has a made-up sys_id that a reader may take for an error.

## New platform facts seen
- The editor's "Remove orphaned page event handlers" error for a `NAV_ITEM_SELECTED` target can show for a short time while the page loads (seen on path A and path C, at about 20 to 30 seconds with many editors open on the instance), and then goes away by itself. The `sys_ux_event` row is there. (Seen twice; not tested in a quiet instance.)
- The detail page look-up with a `CONCAT` of a route prop in `encodedQuery` gets the "not eligible for early evaluation" warning in UI Builder 30.1.12, and the page still loads the right record.
- Confirmed again: the editor URL with the route sys_id opens the page; a Fluent page in an `x_` scope opens with the "Different application scope" banner and Save disabled.

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `c49e5735eeee07c141f1379dd5503977`, local set `147fd07e83b81b10d6401665eeaad384`. T3/C: app `0414b07bc6677cdc570d478c23813ed3` (16 rows), rollback `8e2f943e83b81b10d6401665eeaad3ae`. Incidents INC0010146 and INC0010147. No other record changed. I did not change the current application or update set. My Chrome tab was closed.
