# T6 path A (update set XML), result

**Status: PASS** (I, Q, R, B pass; S not run; N not asked). No hand fix.

Tester run 2026-11-30, about 15:34 to 15:43 Denver. dev435256, UI Builder 30.1.12, admin.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `upload.do` (with `sysparm_target=sys_remote_update_set`), retrieved set "UIBM H6 Tabs" `7a8f04c36ced3b66537f8639d1233648`. Preview "Succeeded", Collisions 0, Total 14, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `2faea736837c9b10d6401665eeaad38e` (Global) complete; `sys_update_xml` 14 rows; `sys_update_set_log` 16 rows, all Info. |
| Q | PASS | `verify_readback.py ... --global --alias pdi` printed 9 `now-sdk query ... -a pdi` commands; I ran them (with `npx now-sdk` from the T6/C project folder), then ran the tool again: 0 errors, 0 warnings, 0 notes, RESULT clean. ACL `now.uibm-h6.*` `b6e0e5b92ecf4ee5ba979211114e04ce`: active, read, `ux_route`, allow, admin_overrides true, advanced false; one role row `26c0c0638ba44c0a928174a4a811c77e` (role `itil`). |
| R | PASS | `/now/uibm-h6/home`: tabs "Overview" (selected) and "Details"; both switch. Overview shows "Overview text". Details shows "Active incidents: 237"; live count (`/api/now/stats/incident`, `active=true`) at 15:38:34 was 237. Second page load: "Active incidents: 238" = live 238 at 15:39:52. No console error. |
| B | PASS (note) | Home editor URL: the first open stayed on "Loading..." for more than 60 s; its `buildertoolkit/macroponent` call came back with HTTP 202 (busy shared session; other testers had 3 to 4 UI Builder tabs open). One reload: opens with no repair prompt; tree Body > Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1; no extra group node; canvas shows the tabs and "Overview text". Sub-page URL (with the headless-viewport suffix) opens as "Sub-page" with Heading 1 and data resource Look Up Records 1, no repair prompt (canvas still loading at the screenshot). Save disabled; not pressed. "Did you know?" tip not clicked. A reload changes no data, so I do not count it as a hand fix. |
| S | not run | No natural change for this test. |
| N | n/a | Not asked for T6; access checks run in the final N step. |

## Pre-flight
The answer's default form is browser list URLs. I ran the same queries with `npx now-sdk query ... -a pdi` (the answer's own option for `now-sdk`):
- 0.1 `itil` = `282bf1fac6112285017366cb5f867469` (same as the file, so no rebuild).
- 0.2 path `uibm-h6` and child paths: 0 rows.
- 0.3 ACL `now.uibm-h6.*`: 0 rows.
- 0.4 `sys_ux_app_config` "UIBM H6 Tabs": 0 rows.
- 0.5 `sn_ui_builder` 30.1.12.
Easy; the instructions were enough.

## R details: true count and load timing
- **True count?** Yes, up to the limit. The heading is `results.length` of "Look up multiple records" with `limit` "1000", `returnFields` `number`. 237 (and later 238) is above 10 and above the default page size (100), and it equals the live count read at the same moment. Above 1000 active incidents it would stop at 1000 (the answer says so).
- **Load only on the Details click?** Yes for the sub-page data, with one note.
  - First load (the first open after the commit): one `/api/now/v1/batch` call at 3.4 s, before any click. "Active incidents" was **not** in the DOM before the click (checked through all shadow roots). First click on Details: a second `/api/now/v1/batch` call (seen by an XHR/fetch hook and in `performance` entries at 29.7 s); the number then showed. Overview, then Details again: no new batch call.
  - Second load (same tab, about one minute later): **0** batch calls in 8 s after load; first Details click: one batch call; number shown.
  - So the data call of the sub-page fires only on the first Details click. The extra batch call on the very first load did not come back on the next load; I could not read its body (it fired before my hook). The same was seen once in v1.4 and v1.5 (first open after import). Not counted as a failure.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Count is `results.length`, true up to `limit` 1000 | Right: 237 = 237, 238 = 238 (more than 100 rows came back). |
| Sub-page and its data call start on the first Details click (CMP-018, PV12-T6) | Right: Details content not in the DOM before the click; one batch call after the first click. |
| "About 0.25 s after the first click" | Not timed exactly; the number was there at the first screenshot (4 s wait). |
| Data reads once, not on each click | Right: no new call on a second Details click. |
| Sub-page rows (category `page`, screen keeps set B `macroponent_config`) | Work: runtime and editor both fine. |
| Heading level "2" | Renders as a section heading; no problem. |
| 14 rows, log 2 more | Right: 14 and 16. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Prompt section |
|---|---|---|
| T6v9-A1 | Still open from v1.8 (T6v8-2): the editor check gives no step for a first open that hangs on "Loading..." (here a `buildertoolkit/macroponent` call with HTTP 202). Add: "If it hangs or says 'unknown issue', reload once before you judge B." | 14.3, 14.4 |
| T6v9-A2 | Still open (v1.3 on): "about 0.25 s" in the run-time check. Better: "wait until the number shows; if not within 10 s, reload once". | 14.1, CMP-018 |
| T6v9-A3 | Still open: P30 Aggregation Query true count has no printed input shape, and 0.3 ("Still open after version 1.8") still lists it as open in v1.9. Both answers use the capped `results.length` form. | 13.2 (P30), 0.3 |
| T6v9-A4 | Small: `limit` went back to "1000" (v1.8 A used "10000"). No rule says which `limit` to write for a count. Not wrong; the cap is stated. | 13.2 (P30) |
| T6v9-A5 | Small, still open: the retrieved set's "Loaded" time is the time in the XML (15:25 Denver), not the upload time (about 15:35 Denver). | tools (`to_update_set.py`) |

Fixed since v1.8: the answer now says the `--global` form of `verify_readback.py` "prints `now-sdk query ... -a pdi` commands that save every read-back file themselves" and the CHECKS table says "run the tool again" for `--urls`. The `--global` paragraph still does not say "then run the tool again" in so many words; it was clear enough.

## Saved command files
The answer saved none. Every `now-sdk` command in the answer has `-a pdi`. No placeholder alias, no invented alias.

## Note on test order
I read `gen-notes.md` after the runtime and editor checks were done but before this file was written. Nothing in this file was changed because of it; the letter results were fixed before I read it.

## sys_ids
Registry `5cf2bfd0ff834e0f8cde6ed61baed144`, home route `086e1ceae0ce4a29b9a28bc4ec0eca6b`, home screen `fa7bd53374a34ac9a3d1d6365a081914`, details route `8939fe6443014b518efc54d34868adc8`, details screen `a08e86e2c85f481589f7cf6b45eff884`, ACL `b6e0e5b92ecf4ee5ba979211114e04ce`, ACL role row `26c0c0638ba44c0a928174a4a811c77e`. Retrieved set `7a8f04c36ced3b66537f8639d1233648`, local set `2faea736837c9b10d6401665eeaad38e`.

## Files added in this folder
`readback/` (9 files).
