# T3 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S and N not run). No hand fix.

Tester run 2026-11-30, about 11:39 to 11:50 Denver time. dev435256, UI Builder 30.1.12, admin session in my own Chrome tab.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview: Succeeded, Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 1 Second". Local set complete, 14 `sys_update_xml` rows, `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (14 rows). Route ACL `now.uibm-m3.*`: active, `read`, `ux_route`, `admin_overrides` true, `decision_type` allow, Global; one role row to `itil`. |
| R | PASS | `/now/uibm-m3` lands on `home`. 10 cards (`now-card`) = the 10 newest active incidents (INC0010175 down to INC0010166). Click on INC0010174 opens `/now/uibm-m3/detail/2b29baba...` with "INC0010174", "Short description: UIBM M3 test card one", "State: New". Click on INC0010175 opens its own sys_id with "State: In Progress". No console error. |
| B | PASS | Both editor URLs open with no repair prompt. Home tree: Repeater 1 > Card Base Container 1 > Heading 1, Stylized text 1 (no extra group node). 1 warning: Accessibility on Card Base Container 1. Detail tree: Heading 1, Stylized text 1, Stylized text 2; "Missing test values for URL parameters" notice and 1 warning (not opened). The first open of the detail page hung on "Loading..." for more than 2 minutes while many testers used the editor; a reload opened it in about 30 s. Save not pressed. |
| S | not run | No natural change. |
| N | not run | Testers do not impersonate (PLAN). |

## Pre-flight (step 0)
`sn_ui_builder` 30.1.12; `itil` = `282bf1fac6112285017366cb5f867469` (same as the file); no registry with path `uibm-m3`; no Global app config "UIBM M3 Incidents"; the 3 components exist. Easy, no change needed.

## Stylized text tag
The answer sets `tag` `p` on all Stylized text. At run time each text is a `<p>`, 13px: on the cards (short description) and on the two detail lines. Card number: `<h2>` 24px (`level` "2"). Detail number: `<h1>` 24px. Page padding 16px (from `layout.default.styles`).

## Test data
I made INC0010174 "UIBM M3 test card one" (state New) and INC0010175 "UIBM M3 test card two" (state In Progress) by the Table API in my tab. Both still have `sys_mod_count` 0. Shared with T3/C.

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Card click from a repeater (P51, "repeater form still untested") | Works: each card opens the detail of its own incident. |
| Stylized text `text` as a `CLIENT_TRANSFORM` CONCAT ("Short description: " + value, "State: " + value) | Works: the full joined line shows. |
| Page `layout.default.styles` with `gap` and `padding` | Works: the editor shows 16px padding; the page renders with it. |

## Hand fixes
None.

## Prompt problems found
- P51 in 13.2 still says the repeater form is untested, against 0.3 and 7.6. The answer flags it again (seventh round that it works). Section 13.2 (P51).
- 14.3 / check 7 names the "Missing test values" notice but not the Accessibility warning on a clickable Card Base Container or the warning on the detail page. Sections 14.3, DATA-016.
- "Newest" has no default field (P35): `sys_created_on` ties order differently from a plain list query (INC0010169 before 0170 and 0171 at the same second). Not a failure.
- Check 6 now asks to open a UIBM M3 test incident directly, but still not to make two incidents in different states. Section 15.4.

## Records left on the instance
14 rows of `records.json` (ids as written); retrieved set `ed4f824c4d98653665fbb246ef0c1c0d`; local set `24f8b27a83709b10d6401665eeaad3d9`. Incidents INC0010174 (`2b29baba83709b10d6401665eeaad3ef`), INC0010175 (`2b29faba83709b10d6401665eeaad363`). The session's application (Global) and update set (Default [Global]) were not changed. My tab was closed.

## Files added in this folder
`readback/` (read-back JSON), `readback-commands.sh` (the printed commands; all with `-a pdi`).
