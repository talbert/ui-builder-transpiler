# T3 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S not run, banner noted; N not run). No hand fix.

Tester run 2026-11-30, about 00:28 to 00:45 Denver time. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `project/`. Browser checks in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build "completed successfully", no ERROR, no delete folder, 16 files in `dist/app/update/`. `xml_to_records.py` + `check_page.py` on the build: 16 records, clean. Install 00:29:56 to 00:30:09: "Installation completed". Rollback context `8e2f943e83b81b10d6401665eeaad3ae`. No "Duplicate entry" in syslog. `sys_metadata` in scope `0414b07bc6677cdc570d478c23813ed3`: 16 rows (as the answer says). |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is under the built id `648da5ad3b6842d8b9c4610066df12fe`, role `itil`; the answer says this note is expected). ACL `x.906694.uibm-w3.*`: active, admin_overrides, allow; one role row, `itil`. |
| R | PASS | `/x/906694/uibm-w3/home` shows the heading "Newest active incidents" and exactly 10 cards, the 10 newest active incidents (INC0010147, 0146, 0145 ... 0140, 0138, 0139), each with number (h3) and short description (p). Click on INC0010146 card: URL `/x/906694/uibm-w3/detail/eccf54be83b81b10d6401665eeaad32f`, page shows "INC0010146", "UIBM W3 test card one", "State: New". Click on INC0010147 card: URL `.../detail/b4cf54be83b81b10d6401665eeaad375`, page shows "INC0010147", "UIBM W3 test card two", "State: New". No console error. |
| B | PASS | Both editor URLs open the page with the banner "Different application scope. The page is in UIBM W3 Fluent." and the button "Edit in original scope". No repair prompt. List page tree: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1; no extra group node; the stage shows cards with data. After full load: 1 warning (Accessibility, Card Base Container). Detail page tree: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" (expected); 1 warning (Performance, "not eligible for early evaluation", Look Up Records 1). Save disabled, not pressed. |
| S | not run | Editor banner: "Different application scope. The page is in UIBM W3 Fluent." Save stays disabled, as the answer says. |
| N | not run | Testers do not impersonate. |

Note on B: on the first open of the list page (about 27 s after load, with many other testers' editors open) the badge showed 1 error: "Your macroponent is referencing a sys_ux_event record with ID 8b82bf18e5276c8e423b6e4e0889b463, that no longer exists in this instance." The row exists (`sys_ux_event` "Open page or URL"). On a reload, after about 40 s, the error was gone and only the Accessibility warning stayed. The same short-lived error showed on the path A list page during load. So this is a load-time false alarm of the rule "Remove orphaned page event handlers", not a fault of the page. The detail page once stayed blank for 60 s; a reload opened it.

## Pre-flight (all read-only, by `now-sdk query -a pdi`)
Company code 906694; UI Builder 30.1.12; no registry path `uibm-w3`; no app config "UIBM W3 Incidents"; `itil` exists; no `sys_app` `x_906694_uibm_w3`. All OK. Auth alias `pdi` already existed (the default alias of the SDK is another instance, so `-a pdi` is needed on every command; the answer's build line has no alias, which is fine for a build).

## The answer's untested guesses and how they came out
- (a) Repeater + Card Base Container + `NAV_ITEM_SELECTED` click: works; each card opens its own incident.
- (b) `REPEATER_ITEM_BINDING` with `category` `value`: works (number and short description shown).
- (c) `tag` `p` on Stylized text and `level` `3` on the card heading: work; the card heading renders as `h3`, the text as `p`. The detail page Heading renders as `h1`.
- (d) Newest by `sys_created_on`: gives the expected order. Two incidents (INC0010138 and INC0010139) share one created second and come in that order; same tie note as v1.2 T3-3.
- Extra page title "Newest active incidents": shows above the cards.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| C-1 | The detail page look-up warning "not eligible for early evaluation" is not listed as expected in the editor check. DATA-016 names it only for a `STATE_BINDING` input. | DATA-016, 14.3 |
| C-2 | The editor can show a short-lived error "sys_ux_event ... no longer exists" for `NAV_ITEM_SELECTED` while the page loads. Tell the tester to read the badge only after the page is fully loaded, and to check the row exists before calling it a fault. | 14.3 (Editor check), EDT section |

## Session state
I did not change the current application or update set.

## Records left on the instance
App `0414b07bc6677cdc570d478c23813ed3` "UIBM W3 Fluent" (16 rows), rollback `8e2f943e83b81b10d6401665eeaad3ae`. Shared test incidents INC0010146 and INC0010147 (made in the T3/A run). Added `readback/` in this folder and `project/install.log`; `project/build.log` was rewritten by the build.
