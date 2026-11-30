# T3 path C (Fluent), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 01:36 to 01:46 Denver time. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `T3/C/project`. Browser checks in my own Chrome tab (closed at the end).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", `grep ERROR build.log` empty, no `author_elective_update` folder. `xml_to_records.py` + `check_page.py` on the build: 16 records, 0 errors, 0 warnings, 0 notes, RESULT clean. Install: "Installation completed" at 01:36:45 Denver; rollback context `c97e28f683bc1b10d6401665eeaad3d3`. |
| Q | PASS | syslog "Duplicate entry" in the last 15 minutes: 0 rows. `sys_metadata` in scope `9cbbb234b99954dfa9a96752c6006a7d`: 16 rows (expected 16). ACL `x.906694.uibm-x3.*`: active, `read`, `ux_route`, `allow`, `admin_overrides` true; role row `a9148f8bbd714f0c93c4ef1c2d982c0f` -> `itil` `282bf1fa...`. `verify_readback.py`: 0 errors, 0 warnings, 1 note (V02, the role row sys_id, as the answer said), RESULT clean. |
| R | PASS | See below. Heading "UIBM X3 Incidents" and 10 cards = the 10 newest active incidents; two different cards open the right detail page. |
| B | PASS | Both editor URLs open with no repair prompt. Tree page 1: Heading 1, Repeater 1 > Card Base Container 1 > Heading 2, Stylized text 1 (no extra group node). Tree page 2: Heading 1, Stylized text 1, Heading 2, and the expected "Missing test values" notice. |
| S | not run | No natural change. Editor banner on both pages: "Different application scope. The page is in UIBM X3 Fluent." with the button "Edit in original scope" (not pressed). Save disabled. |
| N | not run | Testers do not impersonate (PLAN.md). Access is left to the final N step. |

## Pre-flight (answer section "Values the user must check")
All with `-a pdi`: `sn_ui_builder` 30.1.12; company code 906694; `sys_app` scope/name `x_906694_uibm_x3` / "UIBM X3 Fluent": 0 rows; `sys_scope` `x_906694_uibm_x3`: 0 rows; registry path `uibm-x3`: 0 rows; `itil`: 1 row (`282bf1fa...`, global); 5 macroponents found (Page Template, Heading, Stylized text, Workspace App Shell, Card Base Container); `sys_ux_event` `8b82bf18...` = `NAV_ITEM_SELECTED`. Nothing taken, so I went on. Steps were clear.
Note: `npx now-sdk auth --list` shows a work instance (not dev435256) as the default alias. The answer writes `-a <alias>` everywhere, so a user who fills it in is safe; I used `-a pdi` on every call.

## R in detail
Test data: INC0010156 "UIBM X3 test card one" (New) and INC0010157 "UIBM X3 test card two" (In Progress), made for this group (see `T3/A/result.md`).

- `/x/906694/uibm-x3/home`: heading "UIBM X3 Incidents" (`H1`), then 10 `now-card` elements: INC0010157, INC0010156, INC0010154, INC0010153, INC0010152, INC0010151, INC0010150, INC0010149, INC0010148, INC0010147. Same 10 as the `now-sdk` read of the newest active incidents. No console error.
- Click on INC0010156: URL `/x/906694/uibm-x3/detail/450f247a83bc1b10d6401665eeaad396`; shows "INC0010156", "UIBM X3 test card one", "State: New".
- Back, click on INC0010157: URL `/x/906694/uibm-x3/detail/410f647a83bc1b10d6401665eeaad39e`; shows "INC0010157", "UIBM X3 test card two", "State: In Progress". No console error.
- Data unchanged (`sys_mod_count` 0 on both).

**Stylized text tag.** `tag` = `p` on both pages. At run time `<p>` inside the shadow root, 13px. Editor: "HTML tag: Paragraph". Card number `now-heading` = `H3` 24px; page title and detail number `H1` 24px; state line `H3`. Card padding 12px (computed). Page padding 16px (editor Styles panel of the body).

## B details
- Page 1 `/now/builder/ui/edit/experience/9647a559663f439b94db3471c92b994d/b64054163db941c7a3b32ec6f45d5b0c/235dbb9be9154131a57065f172c74d8f`: 1 warning, Accessibility (Card Base Container 1, "Provide a concise description ..."). No error.
- Page 2 `.../f03c2c2f56444a31ba8d226166c6708c/5b4d60f22f4c4f519ac6173297263933`: "Test values (1)", "Missing test values" notice, 1 warning (the same Performance warning as on path A, by the look of the badge; not opened here).

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Card click on a repeater (P51, PV1-T3 node) | Works on two different cards. |
| `encodedQuery` = `CONCAT("sys_id=", props.sysId)` (PJ-024, Section 7.7) | Works: the right record loads. Gives the "not eligible for early evaluation" editor warning (not listed in the answer). |
| Stylized text with a binding in `text` and `tag` `p`; heading `level` "3"; card and page padding | Works: text shows, `<p>` 13px, `H3`, padding 12px on cards, 16px on the page. |
| Card Base Container in scope `sn_card` is on the target | Yes (pre-flight read). |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| C-1 | The editor check lists "Missing test values" but not the Accessibility warning (page 1) or the Performance warning (page 2). Same as v1.3 T3-2. | DATA-016, 14.3 |
| C-2 | "Newest" ties in `sys_created_on` (3 incidents in one second). Same as earlier rounds. | P35 |

## sys_ids created
App `9cbbb234b99954dfa9a96752c6006a7d` (16 rows, ids as in `records.json`; the ACL role row is `a9148f8bbd714f0c93c4ef1c2d982c0f`), rollback context `c97e28f683bc1b10d6401665eeaad3d3`.
Files added or changed: `project/npm.log`, `project/build.log`, `project/install.log`, `project/dist/`, `readback/`.
The session's current application and update set were not changed.
