# Prompt v1.2 full rerun: results of T7 and T8 (2026-11-29)

dev435256, UI Builder 30.1.12, admin. About 19:21 to 19:42 Denver. Order: T7/C and T8/C first (install), then T7/A and T8/A. Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Path A: upload, Preview, Commit. Q by `prompt/tools/verify_readback.py`. Details in `T7/A`, `T7/C`, `T8/A`, `T8/C` `result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | 32 rows; list menu "UIBM V7 Incidents" > "UIBM V7 Active incidents"; a row opens the record page. |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 36 rows; "UIBM V8 Ping" shows only on "UIBM V8" incidents and only in this workspace; click shows "Ping". |
| T7/A | PASS | PASS | PASS | PASS | not run | not asked | **PASS** | Record page spliced from the T7/C page; 30 rows; list and row click work. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Record page spliced from the T8/C page; 32 rows; button, condition and restriction work. |

S was not run (no natural change in the editor; path C answers say skip). Access checks need impersonation and were not run. No hand fix in any run.

## Compared with v1.0 and v1.1

| Run | v1.0 | v1.1 | v1.2 | Change |
|---|---|---|---|---|
| T7/A | FAIL (I: export could not be spliced) | PASS | PASS | same as v1.1 (better than v1.0) |
| T7/C | PASS | not rerun | PASS | same as v1.0 |
| T8/A | FAIL (I: R21) | PASS | PASS | same as v1.1 (better than v1.0) |
| T8/C | FAIL (I: `client_action: ''`, literal values) | PASS | PASS | same as v1.1 (better than v1.0) |

**No regression.**

## Choices I made
- Source record page for path A: T7/A used the T7/C page `197bfdb8b0e846cd98e54be04b03e194`, T8/A used the T8/C page `a2f7cc63f8ed42e0afacb1505d9a1e48` (both `Workspace()` pages, customer-owned, no client scripts). T7/A found it with its own option-A queries; T8/A names no exact page, so I chose it.
- Export > XML: the browser export of each page (71,381 characters, 45 fields) was compared field by field (SHA-256 and length) with a `now-sdk query` read; all 45 fields equal. The file in `export/` was written from that read, because the browser tool cannot save a 70 KB download.
- Test incidents (none existed): INC0010133 "UIBM V8 test C", INC0010134 "UIBM V8 test A", INC0010135 "Other V8 test".

## T8 button checks (both paths)
| Where | "UIBM V8" incident | "Other V8 test" |
|---|---|---|
| T8/C workspace `/x/906694/uibm-v8` | one Ping (the C one); click shows "Ping" | none |
| T8/A workspace `/now/uibm-v8` | one Ping (the A one); click shows "Ping" | none |
| T7/C and T7/A workspaces | none (bar and More actions) | - |
| Service Operations Workspace | none (bar and More actions) | - |

## Prompt problems found
| # | Problem | Section | Runs |
|---|---|---|---|
| 1 | Pre-flight "names free" / "`action_name` free" checks are not scope-aware and give no next step when they find a row. Here rows of the path C app (same names, other scope) made them non-empty; nothing clashed. Add the scope to the query, or say a row in another scope with its own config is not a blocker. | 15.1 pre-flight, APPLY_STEPS, ACT-005! | T7/A, T8/A |
| 2 | Export > XML is a 70 KB browser download; a `now-sdk query` read of the row is an equal source (45 of 45 fields equal, again). Offer it. (Also in v1.1.) | 4.5, WSP-032 | T7/A, T8/A |
| 3 | Nits: T7/A manifest name differs from the tool output; T8/A `finish.sh` does not pass `--scope global`; T8/C "Test data" pre-flight gives no ready line to make the incident. | 14.1, tools | T7/A, T8/A, T8/C |

## Platform facts seen here
1. **New:** two `sys_declarative_action_assignment` rows with the same `action_name` (`uibm_v8_ping`), one in Global and one in `x_906694_uibm_v8`, each `experience_restricted` to its own action configuration, live side by side: each workspace shows exactly one button, its own. (Both import and install with no error.)
2. **New, to compare with v1.2 T4/C:** for both Fluent workspaces (`x_906694_uibm_v7`, `x_906694_uibm_v8`), the editor banner said "Different application scope. The page is in UIBM V7 Fluent." (or V8) with an **"Edit in original scope"** button. The v1.2 T4/C run saw "Private application scope ... can't be edited" with no link. So the banner is not the same for all Fluent apps; the cause was not looked at.
3. A Global workspace and an `x_` workspace with the same path, same list category and list titles: each shows only its own list menu (one category each).
4. `chrome_tab` with an empty `newTabMenu` hides the "+" button in the tab bar.
5. Environment: an iCloud-evicted `prompt/tools/__pycache__/*.pyc` made `to_update_set.py` hang with no output; `brctl download` fixed it.

## Session state
The admin session's current application (global) and update set ("Default", Global, `0f069bb055b703102ca070799200e85d`) were the same before and after. My one Chrome tab was closed.

## Records left on the instance
T7/C app `2bfc6120767bdc7e44214d75d56ab2bd` (32 rows); T8/C app `24e5dcb919f4c522f8f9ee2feb0343e8` (36 rows); T7/A retrieved set `3d292356954b1a2c2961b83064dcf5c8`, local set `5aeb9b6283b01b10d6401665eeaad378` (30 rows); T8/A retrieved set `04828a3c1098371a26192daa58a38b02`, local set `7e0c17a283b01b10d6401665eeaad3e5` (32 rows); incidents INC0010133, INC0010134, INC0010135.
