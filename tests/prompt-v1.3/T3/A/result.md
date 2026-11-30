# T3 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 00:28 to 00:45 Denver time. dev435256, UI Builder 30.1.12, admin. Upload, preview and commit in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview "Succeeded", Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set complete, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-w3.*`: active, admin_overrides, allow; one role row, `itil`. |
| R | PASS | `/now/uibm-w3/home` shows exactly 10 cards, the 10 newest active incidents (INC0010147, 0146, 0145 ... 0140, 0138, 0139), each with number and short description. Click on INC0010146 card: URL `/now/uibm-w3/detail/eccf54be83b81b10d6401665eeaad32f`, page shows "INC0010146", "Short description: UIBM W3 test card one", "State: New". Click on INC0010147 card: URL `.../detail/b4cf54be83b81b10d6401665eeaad375`, page shows "INC0010147", "Short description: UIBM W3 test card two", "State: New". No console error. |
| B | PASS | Both editor URLs from the answer open the page. No repair prompt. Page 1 tree: Body > Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1; no extra group node; the stage shows the cards with data. 1 warning (Accessibility, Card Base Container). Page 2 tree: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" notice (expected, EXP-029); 1 warning (Performance: "This data broker is not eligible for early evaluation", Look Up Records 1). Save not pressed. |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate (final N step runs alone). |

## Pre-flight (all read-only, by `now-sdk query -a pdi`)
1. Path free: no `sys_ux_page_registry` row with path `uibm-w3`. OK.
2. `itil` = `282bf1fac6112285017366cb5f867469`, same as the file. No rebuild.
3. No `sys_ux_app_config` "UIBM W3 Incidents". OK.
4. `sn_ui_builder` version 30.1.12. OK.
5. The 3 components exist (Heading, Stylized text, Card Base Container). OK.
6. Test data: no active "UIBM W3" incident existed. I made INC0010146 "UIBM W3 test card one" and INC0010147 "UIBM W3 test card two" (Table API POST, admin).

All steps were easy to follow. One small problem: the answer tells you to run the `now-sdk query` commands that `verify_readback.py` prints, but from the repository root `npx now-sdk` has no SDK installed. I ran the printed commands (they use absolute output paths) from the T3/C `project/` folder, where the SDK is installed.

## The answer's untested guesses and how they came out
- Repeater card list with a direct `NAV_ITEM_SELECTED` click (P51, repeater form): works; each card opens its own incident.
- Stylized text `text` as `CONCAT` of a literal and a data binding: works ("Short description: ...", "State: ...").
- `state` shows its display value: yes, "New".
- Cards with `styles` null: they stack with no gap, full width. Note: the Stylized text renders as an `h1` by default, so the short description is shown larger than the number (the Heading). Not a request error, but it looks odd. The answer did not set a `tag`.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| A-1 | Read-back commands must run where the SDK is installed; the answer says to run them from the repository root. Same as v1.2 T3-1. | 14.3, 14.4 |
| A-2 | Detail page look-up with `encodedQuery` = `CONCAT("sys_id=", props.sysId)` gives the editor warning "not eligible for early evaluation" (Performance). The answer's editor check does not list it. DATA-016 names this warning only for a `STATE_BINDING` input; it should also name a `CONTEXT_BINDING` (props) input in a `CONCAT`. | DATA-016, 14.3 |
| A-3 | Stylized text default tag is `h1`: the body text is bigger than the heading. Say in P02 to set `tag` (for example `p`) for body text. | P02, Appendix H |

## Session state
I did not change the current application or update set. The banner showed "Application scope: Global / Update set: Default [Global]" during my run; that is the shared session's state, not set by me.

## Records left on the instance
The 14 rows of `records.json` (ids as written). Retrieved set `c49e5735eeee07c141f1379dd5503977`, local set `147fd07e83b81b10d6401665eeaad384`. Incidents INC0010146 (`eccf54be83b81b10d6401665eeaad32f`) and INC0010147 (`b4cf54be83b81b10d6401665eeaad375`). Added `readback/` in this folder.
