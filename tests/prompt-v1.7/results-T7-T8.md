# Prompt v1.7 rerun, tests T7 and T8: results (2026-11-30)

dev435256, UI Builder 30.1.12, admin, about 13:19 to 13:40 Denver time. Order: T7/C and T8/C first (install), then T7/A and T8/A (each uses the record page that its C run installed as the source page). Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Path A: Export > XML of the source page, `splice_record_page.py ... -o records.spliced.json`, `to_update_set.py`, upload, Preview, Commit. Q by `prompt/tools/verify_readback.py` (path A with `--global --alias pdi`, the answers' own A9 alternative). Details in `T7/A`, `T7/C`, `T8/A`, `T8/C` `result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T7/C | PASS | PASS | PASS | PASS | not run | not run | **PASS** | 32 rows; list "UIBM N7 Active incidents" (223 = all active incidents); row click opens the record page; editor banner "Different application scope". |
| T8/C | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | 36 rows; "UIBM N8 Ping" shows "Ping"; not on "Other N8 test", not in SOW, not in the N7 workspace. |
| T7/A | PASS | PASS | PASS | PASS | not run | not run | **PASS** | Source = T7/C page; splice printed 30 rows, as the answer said; commit 30 rows, log all Info. |
| T8/A | PASS | PASS | PASS | PASS | not run | PASS | **PASS** | Source = T8/C page; splice printed 32 rows, as the answer said; button and its limits as in T8/C. |

N for T7 is not asked. Access checks by impersonation belong to the final N step of the plan.
S: no natural change in these runs. On path C the editor banner says "Different application scope. The page is in UIBM N7 Fluent." (and "UIBM N8 Fluent") with the button "Edit in original scope".

## Comparison with v1.0 to v1.6

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | v1.6 | v1.7 | Compared |
|---|---|---|---|---|---|---|---|---|---|
| T7/A | FAIL (I) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | same as v1.1 to v1.6; better than v1.0 (the Export > XML file is now read straight by the splice tool) |
| T7/C | PASS | not rerun | PASS | PASS | PASS | PASS | PASS | PASS | same |
| T8/A | FAIL (I) | PASS | PASS (N) | PASS (N) | PASS (N) | PASS (N) | PASS (N) | PASS (N) | same as v1.1 to v1.6; better than v1.0 |
| T8/C | FAIL (I) | PASS | PASS (N) | PASS (N) | PASS (N) | PASS (N) | PASS (N) | PASS (N) | same as v1.1 to v1.6; better than v1.0 |

No regression.

## The answers' guesses that the instance confirmed
- Path A action-config rows (`sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config`, `sys_ux_form_action_layout`) with the field list the answer chose: commit clean, read back clean, the button works.
- `use_layout_items_only` = false: Save still shows.
- Path C: `client_script` button plus experience restriction in a `Workspace()` app in one install: works; the layout gets `specificity` 30.
- Same `action_name` `uibm_n8_ping` in Global and in `x_906694_uibm_n8`, both experience-restricted: each workspace shows exactly one button (its own), no clash (ACT-032 confirmed again).
- Same path `uibm-n7` / `uibm-n8` in Global and in the `x_` app: no clash.

## Prompt problems found

| # | Problem | Section | Runs |
|---|---|---|---|
| T8A-1 | Answer text says "`--export` takes a folder" but its command passes a file. The tool takes both. Minor wording. | 4.5 | T8/A |

## Tester notes
- The Chrome tab group was rebuilt several times by other testers during the run; my tab ids went out of the group twice. I worked in one new tab each time and closed my last tab at the end. I did not change the current application or update set (the header kept showing "Global" / "Default [Global]").
- Export > XML: Chrome left the file as a pending download in `~/Downloads` (a `.com.google.Chrome.*` file); the content was complete, and I copied it into the run folder.
- Test incidents made: INC0010186 "UIBM N7 test C", INC0010187 "UIBM N7 test A", INC0010188 "UIBM N8 test C", INC0010189 "UIBM N8 test A", INC0010190 "Other N8 test".
- `node_modules` deleted in `T7/C/project` and `T8/C/project` at the end.

## New platform facts
None new. Seen again: a plain Export > XML `<unload>` file of a `Workspace()` record page goes straight into `splice_record_page.py` (v1.0 problem R21 stays fixed).
