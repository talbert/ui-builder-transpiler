# Prompt v1.2 rerun, test T3: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. About 19:18 to 19:28 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log all Info, read-back clean. 10 newest active incidents as cards; clicks on INC0010132 and INC0010131 open the right detail (number, short description, "State: New"). |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | 16 rows in scope, read-back clean (1 expected V02 note). Same 10 cards; clicks on INC0010132 and INC0010131 open the right detail. |

B: both answers now give the editor URL with the route **sys_id**, and it opens the page directly. One Accessibility warning on the Card Base Container in both runs (not a repair prompt).
N was not run: testers do not impersonate.

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Verdict |
|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS (editor URL had the route name) | PASS | Same as v1.1 (PASS); better than v1.0. Small gain: the editor URL is now right. |
| T3/C | FAIL (R, B): same cause | PASS (editor URL had the route name; tool paths one `..` short) | PASS | Same as v1.1 (PASS); better than v1.0. The editor URL and the 5-level tool path are now right. |

No regression.

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | Read-back still has two working folders (`now-sdk query` in a project folder, `verify_readback.py` next to `records.json`); the printed `> readback/...` target is wrong when run from `project/`. Same as v1.1 T3-3. | 14.3 Rows as written, 14.4 | T3/A, T3/C |
| T3-2 | Card Base Container with a click gets an editor Accessibility warning ("Provide a concise description ... when the Card Base Container is interacted with"). Set the card's accessibility description, or list the warning as expected. | Appendix H, P51, 14.3 | T3/A, T3/C |
| T3-3 | "Newest" by `sys_created_on` alone: many rows share one created second, so order inside a tie is not fixed and the 10th card can change. Add a second sort key or note it. | P35, 7.1 | T3/A, T3/C |
| T3-4 | Path C apply starts with `now-sdk auth --add --type basic`; say "skip if an alias exists". | 14.2 | T3/C |

The generators' own notes (read after the results) also name: P51 says both `[T]` and "still untested" (13.2 F); EXP-002! gives short shell ids and points to "18.5", which is not in the prompt (the full ids are in Section 5.1); no rule for "newest".

## New platform facts seen
- None new. Confirmed again: the editor URL with the route sys_id opens the page; a Fluent page in an `x_` scope opens in the editor with the banner "Different application scope. The page is in <app name>." and the button "Edit in original scope".

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `38be05e95d611e037378a7c4493d895f`, local set `c5e8536e83301b10d6401665eeaad3a3`. T3/C: app `f2187d9f0445f8b2577cdbc65b374793` (16 rows), rollback `957857aa83301b10d6401665eeaad367`. Incidents INC0010131 "UIBM V3 test card one" and INC0010132 "UIBM V3 test card two" (made for the card checks). No other record changed. I did not change the current application or update set. My Chrome tab was closed.
