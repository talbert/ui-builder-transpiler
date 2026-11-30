# Prompt v1.5 rerun, tests T7 and T8: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin session, about 10:05 to 10:20 Denver. Order: T7/C and T8/C first (install), then T7/A and T8/A (they copy the record page that T7/C and T8/C installed). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Path A: splice, `to_update_set.py`, upload, Preview, Commit. Q by `prompt/tools/verify_readback.py`. Details in each `T<n>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows; list "UIBM Y7 Active incidents" shows; row click opens the record page (Default view). Editor banner "Private application scope ... can't be edited". |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS (in R) | **PASS** | 36 rows; "UIBM Y8 Ping" shows on "UIBM Y8 test C" only in this workspace; click shows "Ping"; not on "Other Y8 test", not in the Y7 workspace, not in Service Operations Workspace. Banner "Different application scope ... Edit in original scope". |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Splice 30 rows, file 30 rows, Preview 0 problems, Commit OK, log 32 Info; list and row click work. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS (in R) | **PASS** | Splice 32 rows, file 32 rows, Preview 0 problems, Commit OK, log 34 Info; button and "Ping" work; hidden on "Other Y8 test", in the T7/A workspace and in Service Operations Workspace. |

No hand fixes. S was not run (no natural change; path C answers say skip). Access by impersonation is for the final N step of the plan.

## Source record page for the A runs
Neither A answer names a fixed source page ("a record page you own"). Chosen: the closest customer-owned Fluent `Workspace()` record page, the one the matching C run had just installed: T7/A from `f40f5432971249ac829d8fc5223f2535` (T7/C), T8/A from `2b9cb22f02214ca7be6cb022a653521c` (T8/C). Neither has handler client scripts.
The browser tool cannot save a download. So `record_page_export.xml` was written from a `now-sdk query -a pdi` read (`tester/json_to_unload.py`), and each compared field text (35 fields per page, all page JSON fields included) has the same SHA-256 as the real Export > XML text that the browser fetched (`sys_ux_macroponent_list.do?UNL&...`, 71,381 characters). T7/A allows this form in its text; T8/A names only Export > XML. Both answers quote the row count the tools then printed (30 and 32) and give the build steps that worked as written.

## Compared with v1.0 to v1.4 (same test)

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Change |
|---|---|---|---|---|---|---|---|
| T7/A | FAIL (I: export could not be spliced) | PASS | PASS | PASS | PASS | PASS | same as v1.1 to v1.4; better than v1.0 |
| T7/C | PASS | not rerun | PASS | PASS | PASS | PASS | same |
| T8/A | FAIL (I) | PASS | PASS (with N) | PASS (with N) | PASS (with N) | PASS (negative cases in R) | same as v1.1 to v1.4; better than v1.0 |
| T8/C | FAIL (I: `client_action`, literals) | PASS | PASS (with N) | PASS (with N) | PASS (with N) | PASS (negative cases in R) | same as v1.1 to v1.4; better than v1.0 |

No regression.

## Generator guesses confirmed on the instance
- T8/C: a `client_script` form button with the experience restriction (action config, link row, own `incident` layout, `actionConfigId` page property) written as Fluent `Record()` rows works. The answer called this mix "assembled from tested parts, not tested". Now tested.
- T8/A: path A rows of `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config` and `sys_ux_form_action_layout` written with only the A.6 fields import clean, read back as written, and the restriction works.
- T8/A: Home-only side navigation and no list menu: works.
- T7/C, T7/A: the stock List page opens the `record` route of the same workspace on a row click (P51 `[S]`): works on both paths.
- T8/A: `to_update_set.py` without `--scope global` still writes `application` global on every row.

## New platform facts (proved here)
1. A Fluent (path C) `client_script` declarative action with `experience_restricted` true, linked to the workspace's own `sys_ux_action_config` through the `actionConfigId` page property, shows only in that workspace, only for records that meet `record_conditions`, and the click runs the browser code (`g_form.addInfoMessage`). No payload rows are needed.
2. Two restricted buttons with the same label and `action_name` in two scopes (Global `/now/uibm-y8` and `x_906694_uibm_y8` `/x/906694/uibm-y8`) do not mix: each workspace shows exactly one "UIBM Y8 Ping" (its own).
3. On a Fluent install the platform fills `sys_ux_page_property.order` = 1000 when the source does not set it (V06 notes on the 7 `Workspace()` page properties of T8/C). Probably known (USP-006!); seen again.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T78-1 | The path C answer expects ACL `type` = `ux_route`; `now-sdk query` shows the reference sys_id `b9eb8a1b873303002941b53046cb1234`. Check tables could write "type = b9eb8a1b... (ux_route)". | 14.4 (path C checks), 5 (known sys_ids) | T7/C |
| T78-2 | Editor banner differs between two Fluent apps installed one minute apart with the same `sys_app` flags (`private` false, `scoped_administration` false, same `js_level`): Y7 "Private application scope ... can't be edited", Y8 "Different application scope ... Edit in original scope". Seen: when "Private" showed, the top bar had no scope picker; when "Different" showed, the picker said "Global". Cause still not proved. | EXP-015!, FLU-032, 14.3 | T7/C, T8/C |
| T78-3 | Path A workspace answers ask for "Export > XML" of a 71 KB row. A tester or user without a download (or an agent) needs the `now-sdk query` to `<unload>` way; only T7/A's answer names it. Section 4.5 could always give both. | 4.5, WSP-032 | T8/A |
| T78-4 | No ask-first question for the source record page (generator note of T8/A, confirmed: the tester had to choose). | 15.1 (E questions), WSP-032 | T7/A, T8/A |

The generator notes (read after the results were written) also name: `check_page.py` gives an error on the stand-in row before the splice; `Workspace()` rows have no name prefix; no alias question in 15.1. These did not change any check letter here.

## Records left on the instance
- T7/C: app `0aec750fea54786dea964f8bb362b123` (32 rows), rollback context `7fe26ef6837c5b10d6401665eeaad3a1`.
- T8/C: app `7b6957a692462d005455b61789173d43` (36 rows), rollback context `aa03eef6837c5b10d6401665eeaad3c6`.
- T7/A: 30 rows; retrieved set `39628462dda92ce696159fa0f6132a74`, local set `75d42eb683bc5b10d6401665eeaad346`.
- T8/A: 32 rows; retrieved set `da41273bcc59d389010924f708a3746b`, local set `be152a3a83bc5b10d6401665eeaad315`.
- Incidents (Table API, admin): INC0010167 "UIBM Y7 test C", INC0010169 "UIBM Y7 test A", INC0010170 "UIBM Y8 test C", INC0010171 "UIBM Y8 test A", INC0010172 "Other Y8 test". They were only opened afterwards, not changed. No other record was changed.

## Session notes
- The session's current application stayed "Global" and the update set "Default [Global]" all the time (seen in the banner on every page); not changed.
- No impersonation, no sign-out, no `--force`, no other instance. The default now-sdk alias was never used; every command had `-a pdi`.
- Chrome: my first tab (1788568980) left my tool's tab group when the group was rebuilt by the shared session; it could not be closed by the tool afterwards and was no longer listed. My second tab (1788568990) was closed at the end.
- `node_modules` deleted in `T7/C/project` and `T8/C/project` at the end (rebuild with `npm install`).
- No saved command file holds a literal `<alias>`: `T7/C/verify_commands.txt`, `T8/C/verify_commands.txt`, `T7/A/verify_commands.txt`, `T8/A/verify_commands.txt` all hold `-a pdi`. (The T7/A answer text has `--alias <your now-sdk alias>` in its check table; that is prose, not a saved file.)
