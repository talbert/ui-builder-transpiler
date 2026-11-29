# UIBT-14

**Status: PASS.** Feature: a page added to the store workspace "Service Operations Workspace" (registry `aa881cad73c4301045216238edf6a716`, app config `4d69d0ed73c4301045216238edf6a7ea`, store scope `5ca1bcb3733320103e366238edf6a706`; the rows of this test are in Global).

## What was written
Five NEW rows in Global that point at the store app config: screen collection "UIBM T14 Page", route `uibm-t14` (`app_config` = the store app config, `parent_macroponent` = Workspace App Shell), page "UIBM T14 Page default" with one Heading, screen (`app_config` = the store app config), test values. No existing row of the workspace was changed.

## Letters
- Q: ran. All fields equal; the two usual JSON rewrites on the page row.
- R: ran. `/now/sow/uibm-t14` opens the page as a new workspace tab "UIBM T14 Page" inside Service Operations Workspace and shows H1 "UIBM T14 page in SOW". Page title "UIBM T14 Page | Service Operations Workspace | ServiceNow".
- B: ran. `/now/builder/ui/edit/experience/aa881cad73c4301045216238edf6a716/<route>/<screen>` opens the page inside the experience "Service Operations Workspace" with no repair prompt; content tree Body > Heading 1. No Save pressed. Row diff of the five rows: empty.
- I: not run.

## Check that the store workspace is untouched
After the test: `sys_ux_page_registry` aa881cad... `sys_mod_count` 1, updated 2021-07-22; `sys_ux_app_config` 4d69d0ed... `sys_mod_count` 1, updated 2021-06-16; 33 `sys_ux_page_property` rows, newest update 2026-11-27 06:00:56 UTC (before this batch). The only `sys_ux_app_route` and `sys_ux_screen` rows of that app config touched in the last hours are the two of this test.
Side effect: opening the URL left a tab "UIBM T14 Page" in admin's workspace tab bar (user state, not a config row).

## Deviations from the chapter
None. Rows in Global may point at the app config of a store scope.

## Fields the instance changed on insert
`sys_ux_macroponent.composition` (key order), `.required_translations` (`code` added).

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_app_route` | `34e7338cec1d1e2655af60653a145327` | UIBM T14 Page |
| `sys_ux_screen_type` | `520e8eb855242f5da95d64efe14141de` | UIBM T14 Page |
| `sys_ux_screen` | `ee5103b998d3fabcbce8083d180efcd6` | UIBM T14 Page default |
| `sys_ux_macroponent` | `415ee48733d106980b39ea56b1fb47c6` | UIBM T14 Page default |
| `sys_uib_screen_test_values` | `482254d482d2710dfe112d606f809b4a` |  |
