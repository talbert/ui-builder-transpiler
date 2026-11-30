# Prompt v1.4 full rerun, test T3: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. About 01:36 to 01:46 Denver time. Path A: upload, preview, commit in my own Chrome tab. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 14 rows, 0 preview problems, log 16 rows all Info, read-back clean. 10 cards = the 10 newest active incidents; clicks on INC0010156 and INC0010157 open the right detail ("State: New" and "State: In Progress"). |
| T3/C | PASS | PASS | PASS | PASS | not run (banner noted) | not run | **PASS** | Build and `check_page.py` clean, 16 rows in scope, no syslog error, read-back clean (1 expected V02 note). Title + the same 10 cards; the same two clicks open the right detail. |

**Stylized text tag.** Both answers set `tag` = `p`. At run time the short description is a `<p>` (13px) inside `now-stylized-text`; the editor shows "HTML tag: Paragraph". The number is a `now-heading` `H3` (24px) on cards, `H1` on the detail page. So the v1.3 path A problem (no `tag`, text rendered as `h1`, bigger than the number) is gone.

B: both editor URLs (route sys_id form) open each page with no repair prompt, and the trees are as the answers say. List pages: 1 Accessibility warning (Card Base Container). Detail pages: 1 Performance warning ("not eligible for early evaluation") and the expected "Missing test values" notice. Path C: banner "Different application scope. The page is in UIBM X3 Fluent." and Save disabled. On path A the first editor load stayed white for over 60 seconds; a reload opened it.
N was not run: testers do not impersonate.

Test data: I made INC0010156 "UIBM X3 test card one" (New) and INC0010157 "UIBM X3 test card two" (In Progress). The two states prove the detail page shows the state of the clicked incident.

## Compared with v1.0 to v1.3

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | Verdict |
|---|---|---|---|---|---|---|
| T3/A | FAIL (R, B): `repeatWith` in `propertyValues` | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. Small gain: Stylized text now has `tag` `p` (v1.3 T3-3 fixed). |
| T3/C | FAIL (R, B): same cause | PASS | PASS | PASS | PASS | Same as v1.1 to v1.3; better than v1.0. No regression. The v1.4 changes to A.1/A.2 and `check_page.py` built, checked and installed clean. |

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | The editor check names "Missing test values" but not the two warnings that always come: Accessibility on a clickable Card Base Container, and Performance "not eligible for early evaluation" for a look-up whose `encodedQuery` is a `CONCAT` with a route prop. Still open from v1.3 T3-2. List both as expected, or set an `ariaLabel` on the clickable card. | DATA-016, 14.3, P51 | T3/A, T3/C |
| T3-2 | "Newest" has no default field; both answers took `sys_created_on`, and three incidents share one created second, so the order in a tie is not fixed. Both generators ask for a rule again. | P35 | T3/A, T3/C |
| T3-3 | (Generator notes, both runs) P51 says `[T]` and, in its Z2 note, "the repeater form ... still untested". The test proves it again on both paths; remove the Z2 sentence. | 13.2 F (P51), 0.3, 7.6 | both |
| T3-4 | (Generator notes, path C) No record-list template for path C: the generator changed A.1 by hand (`sys_domain_path`, `unique_name` prefix, ACL name, role row). It came out right here, but a list of these four changes in A.1 would help. | A.1, A.2, "The default" | T3/C |
| T3-5 | (Generator notes, path C) ACC-004! says to write `active`, `admin_overrides`, `advanced`, `decision_type` on every ACL; `to_fluent.py` drops them into `Acl()` defaults. The installed ACL had the right values (active, admin_overrides true, allow). Add "path C: `Acl()` defaults satisfy this". | ACC-004!, ACC-033, 15.4 item 11 | T3/C |

Fixed since v1.3: the path A read-back command now says "from any folder with now-sdk" (v1.3 T3-1); Stylized text `tag` (v1.3 T3-3). Not seen this time: the short "sys_ux_event no longer exists" editor error of v1.3 T3-4.

## New platform facts seen
- Nothing new. Confirmed again: `tag` `p` on Stylized text renders a `<p>` (13px) in the shadow root, and the editor shows it as "HTML tag: Paragraph". A route ACL row made by Fluent `Acl()` gets a new role-row sys_id, not the one in the record list.
- Under load, a second card click on path A showed the detail page with empty fields and "State:" for some seconds before the data came. Not a defect, but a tester should wait about 10 seconds before reading the page.

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `1b35a58ce7e46eb25cd018468650acf0`, local set `ccdea83a83bc1b10d6401665eeaad3e6`. T3/C: app `9cbbb234b99954dfa9a96752c6006a7d` (16 rows), rollback `c97e28f683bc1b10d6401665eeaad3d3`. Incidents INC0010156 and INC0010157. No other record changed. I did not change the current application or update set. My Chrome tab was closed.
