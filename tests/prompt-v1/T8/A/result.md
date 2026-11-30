# T8 path A (update set XML), result

Tester run 2026-11-29, about 10:50 to 11:00 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | **FAIL** | Same as T7/A: the Export > XML file of the record page is not read by `fill_inputs.py` (hand fix: wrap it in a `sys_update_xml` row), and the check ends "RESULT: errors" (11 errors in the copied stock page) where the answer wants "clean". After the hand fix: preview 0 problems, Collisions 0, Total 38; commit OK; 38 `sys_update_xml` rows; log 40 Info rows, 0 errors. |
| Q | PASS | `verify_readback.py`: RESULT clean (38 rows). |
| R | PASS | "UIBM P8 Ping" on INC0010107 in `/now/uibm-p8/`; click shows "Ping". |
| B | PASS | Record page opens in the editor, no repair prompt, 2 warnings (stock). |
| S | not run | S ran on T9/A for path A. |
| N | PASS | No button on INC0010104 in `/now/uibm-p8/`; no button on INC0010107 in `/now/uibm-p7/`, `/x/906694/uibm-p7/` and Service Operations Workspace. Save present. |

## User steps required by the answer
1. Pre-flight: 30.1.12; no Global `uibm-p8` registry (the T8/C one exists in `x_906694_uibm_p8`); `itil` `282bf1fac6112285017366cb5f867469`; pre-flight 4 (`sys_ux_form_action_layout` for incident naming `6afdc2f8…`): none. Easy.
2. Record page export from T8/C (`sys_ux_screen` query → macroponent `afd8cba2f1924ba8b3d0beb74fb8192e`). Export > XML form saved as `record-page-export.xml` (made from a `now-sdk query` read, same content as the form export). `fill_inputs.py` stopped with "found 0 page rows in the export". **Instructions not enough** (see T7/A).
3. Test incident: shared with T8/C (INC0010107, "UIBM P8 button test").

## Hand fixes needed
1. Wrap the export in a `sys_update_xml` row (`../../T7/A/tester/unload_to_us.py`), run `fill_inputs.py` again: page copied to `65d47eded0d149aca8e7856540c47041`, file rebuilt (38 rows), exit 2 because of the checker errors.
2. Imported despite "RESULT: errors" (same 11 stock-page findings as T7/A).
Also note: T8/A depends on T8/C being installed (its default record page source); with T8/C broken (see T8/C result) a user would need another customer-owned record page.

## What I saw
- The button row `sys_declarative_action_assignment` `be966447…` specificity 21; the layout and item rows as written; `actionConfigId` `54d77b29…` = `6afdc2f8…`.
- `/now/uibm-p8/record/incident/5753a9628370d710d6401665eeaad340`: Save, "UIBM P8 Ping", "..."; click → info "Ping".
- Only one "UIBM P8 Ping" per workspace although T8/C has its own same-label button.

## sys_ids created
All rows of `records.json` (38, ids as written), plus:
| What | sys_id |
|---|---|
| sys_remote_update_set | `afa7e087bb197850b87d8ac8d1f2583d` |
| sys_update_set (local) | `5cf32de28370d710d6401665eeaad3dc` |
| registry / route record / screen record | `c62b27426e864a86b5dfcb4fabfadac8` / `78b787c7ef1c47c59dc8bd09d7b79eaa` / `a1a39a141d3c48d39b923f4fa8af66e9` |
| test incident INC0010107 (made for T8/C, used here too) | `5753a9628370d710d6401665eeaad340` |

## Files changed in this folder
`records.json`, `uibm-p8.xml` (rewritten by `fill_inputs.py`, by design); added `record-page-export.xml`.
