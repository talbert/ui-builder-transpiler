# Prompt v1.6 rerun, tests T7 and T8: results (2026-11-30)

dev435256, UI Builder 30.1.12, shared admin session, about 11:41 to 12:00 Denver. Order: T7/C and T8/C first (install), then T7/A and T8/A (they copy the record page that T7/C and T8/C installed). Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Path A: splice, `to_update_set.py`, upload, Preview, Commit. Q by `prompt/tools/verify_readback.py`. Details in each `T<n>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows; list "UIBM M7 Active incidents" shows; row click opens the record page (Default view). Banner "Different application scope ... Edit in original scope". |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS (in R) | **PASS** | 36 rows; "UIBM M8 Ping" shows on "UIBM M8 test C/A" in this workspace; click shows "Ping"; not on "Other M8 test", not in the M7 Fluent workspace, not in Service Operations Workspace. |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Splice 30 rows, file 30 rows, Preview 0 problems, Commit OK, log 32 Info; list and click on "UIBM M7 click test" work. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS (in R) | **PASS** | Splice 32 rows, file 32 rows, Preview 0 problems, Commit OK, log 34 Info; button and "Ping" work; hidden on "Other M8 test", in the M7 workspace and in Service Operations Workspace. |

No hand fixes. S was not run (no natural change; the answers say do not Save). Access by impersonation is for the final N step of the plan. All saved command files (`readback_commands.txt`, `verify_commands.txt`) hold `-a pdi` only; no placeholder, no invented alias.

## Source record page for the A runs
Neither A answer names a fixed source page ("a record page you own"). Chosen: the closest customer-owned Fluent `Workspace()` record page, the one the matching C run had just installed: T7/A from `80de2978424b474aabf0669dfa2d6a75` (T7/C), T8/A from `12e9f38662ca47be82e4994d0029c9c0` (T8/C). Neither has handler client scripts.
The browser tool cannot save a download. So `record_page_export.xml` was written from a `now-sdk query -a pdi` read (`tester/json_to_unload.py`), and each non-empty field text (22 per page, all page JSON fields included) has the same SHA-256 as the real Export > XML text fetched in the browser (`sys_ux_macroponent_list.do?UNL&...`, 71,381 characters). Both answers name only Export > XML; this is a tester method, not a hand fix. Both answers quote the row count of their dry run (30 and 32) and tell the user to quote the number the tool prints; the tools printed 30 and 32. The build steps worked as written.

## Compared with v1.0 to v1.5 (same test)

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | Change |
|---|---|---|---|---|---|---|---|---|
| T7/A | FAIL (I) | PASS | PASS | PASS | PASS | PASS | PASS | same as v1.1 to v1.5; better than v1.0 |
| T7/C | PASS | not rerun | PASS | PASS | PASS | PASS | PASS | same |
| T8/A | FAIL (I) | PASS | PASS (with N) | PASS (with N) | PASS (with N) | PASS | PASS | same as v1.1 to v1.5; better than v1.0 |
| T8/C | FAIL (I) | PASS | PASS (with N) | PASS (with N) | PASS (with N) | PASS | PASS | same as v1.1 to v1.5; better than v1.0 |

No regression.

## Generator guesses confirmed on the instance
- T7/A and T8/A: `chrome_tab.newTabMenu` = `[]` (not in any template): the "+" tab button does not show, no error.
- T7/A: `chrome_toolbar` `required_translations` with only Home and List: works.
- T7/C: audience with no `api_name` (SDK `Applicability()` has none): list and audience link work.
- T8/C: own `UxListMenuConfig()` with no categories for "no list menu": "No lists available"; T8/A with no `listConfigId`: the same.
- T8/A: path A rows of action config, link row and own layout with A.6 / ACT-024 fields; T8/C: the same as Fluent `Record()` rows with a literal `actionConfigId` value: both work (same as v1.5).
- `use_layout_items_only` = false (both T8 runs): Save stays next to the button.

## Prompt problems found
| # | Problem | Section | Run |
|---|---|---|---|
| 1 | Pre-flight `action_name` check says "expect empty" with no rule for a row in another scope; the C answer of the same prompt says such a row (experience restricted) is no clash. | 15.3, ACT-032 | T8/A |
| 2 | Pre-flight path check comment "must be empty among /now/ experiences" while the query has no scope filter, so it lists the `/x/` row of the C run. The next bullet does explain it. Wording only. | 15.3, ID-006 | T7/A |

## New platform facts
None new. Seen again: two restricted buttons with the same label and `action_name` in Global and in `x_906694_uibm_m8` do not mix (each M8 workspace shows exactly one "UIBM M8 Ping"). Tester note: a UI Builder record page editor in a background Chrome tab stayed on "Loading..." for more than 5 minutes; with the tab in front it opened in about 40 s.

## Records left on the instance
T7/C app `117089811ed698ed2960a62ee0c6c4b7`; T8/C app `a9b03debebe911a7198f55e60a9afc42`; T7/A retrieved set `77e61eab277a7ec1ee8179ac63b216d8`, local set `1e8a72f683b09b10d6401665eeaad345`; T8/A retrieved set `2037407a40f4573dbe7ebe5e463364ba`, local set `b2cab67a83b09b10d6401665eeaad332`. Incidents INC0010178 "UIBM M7 click test", INC0010179 "UIBM M8 test C", INC0010180 "UIBM M8 test A", INC0010181 "Other M8 test". The session's current application and update set were not changed. My two Chrome tabs are closed. `node_modules` removed from both C projects.

Note on order: the tester saw a few lines of `gen-notes.md` (one grep) before the result files were written; the results above come only from the instance checks.
