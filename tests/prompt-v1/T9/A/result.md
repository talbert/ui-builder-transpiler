# T9 path A (update set XML), result

Tester run 2026-11-29, about 10:55 to 11:10 Denver. dev435256, UI Builder 30.1.12.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `fill_inputs.py --itil` ended "RESULT: warnings" with only U12 (as the answer said). Preview Succeeded, Collisions 0, Total 12, 0 problems; commit OK; 12 `sys_update_xml` rows; log 14 Info rows, 0 errors. |
| Q | PASS | `verify_readback.py`: RESULT clean; `parent_app` empty. |
| R | **FAIL** (partial) | `/now/uibm-p9/home`: page served alone (no Unified Navigation frame), heading "Themed page", one button, teal `rgb(0, 121, 107)`. Header background white `rgb(255, 255, 255)`, not `#263238`. |
| B | PASS | Editor opens, no repair prompt; tree Heading 1, Button 1; teal button in the canvas; 1 error "Buttons need at least one event to work" (builder linter, expected for a button with no handler). |
| S | PASS | Selected Button 1, Save. Changed: `sys_ux_macroponent.bundles` '' → `[]`, and the text (not the JSON) of `composition` and of `sys_ux_screen.required_translations`. No default property values were added to `button_1`, no `sys_uib_screen_test_values` row, no change to registry, theme or `m2m_app_config_theme`. `sys_mod_count` of the page 0 → 1. |
| N | PASS | Platform shell unchanged: still the same 2 `m2m_app_theme` rows; `/now/nav/ui/home` after reload `--now-color--primary-1` `0,128,163`, header `3,45,66`, the same as before (see T9/C result for the table). |

## User steps required by the answer
Pre-flight (30.1.12; no Global `uibm-p9`; Portal App Shell `1e3d29d9…` exists; `itil` sys_id) and `python3 -I fill_inputs.py --itil 282bf1fac6112285017366cb5f867469`. Easy; instructions enough.

## Hand fixes needed
None for I. For R (header colour), a learning fix after the checks: PATCH of `sys_ux_theme` `7120ae24c788486a874e28869c1e0273` (`theme` JSON) adding `"--now-canvas-header-container--background-color": "38, 50, 56"`. After a reload the portal header (`.sn-canvas-header-container` inside `sn-canvas-header`) is `rgb(38, 50, 56)`, the page is still teal, and the shell is still unchanged. **This fix is left in place on the instance** (the theme row now differs from `records.json`).

## What I saw
- The theme JSON sets `--now-unified-nav_header--background-color`; the page root does get `38, 50, 56` for it, but a portal header does not use that variable.
- The Portal App Shell `1e3d29d9…` (not the deprecated `b66bf107…` that P96 names) does take a G1 theme: the primary colour applied.
- After the S Save the editor tab kept a "Leave site?" guard although Save was disabled; the tools could not navigate it, and two close attempts failed; a third close, about 10 minutes later, worked. No unsaved change was lost (the rows were read back after the Save).

## sys_ids created
All 12 rows of `records.json` (ids as written; registry `3742401e57744dcd95bd61d48c4f4043`, page `dfee78f7cb5941d18c05aaccf8978348`, theme `7120ae24c788486a874e28869c1e0273`, m2m_app_config_theme `cf7bd488…`), plus:
| What | sys_id |
|---|---|
| sys_remote_update_set | `866777ffa3d3965dd87b99a2d8b07394` |
| sys_update_set (local) | `1105252a8370d710d6401665eeaad35b` |
The S Save wrote its update to the session's current update set (Default, Global).

## Files changed in this folder
`records.json`, `uibm-p9.xml` (rewritten by `fill_inputs.py`, by design).
