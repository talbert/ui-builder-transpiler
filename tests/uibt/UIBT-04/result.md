# UIBT-04

**Status: PASS.** Feature: a page with one variant, exactly set B (section 18.6.2): no `composition`, `data`, `state_properties`, `internal_event_mappings`.

## Letters
- Q: ran. 9 rows (set A 4 + screen collection, route, page, screen, test values). Every sent field came back equal.
- R: ran before and after the Save. `/now/uibm-t04/home`: the route resolves (page title "UIBM T04 Home | UIBM T04 One Variant | ServiceNow") and the body shows **"No content available. Contact your ServiceNow administrator for more information."** Same text after the Save (then `composition` = `[]`). So an empty page shows this text; it is not only the sign of broken JSON.
- B: ran. The editor (`/now/builder/ui/edit/experience/<registry>/<route>/<screen>`) opens with no repair prompt: Body with "Ready, set, build", Page configuration shows Bare on, Scrollable Vertical, Header Level 1 (= `sys_ux_screen.macroponent_config`). Nothing written on open.
- S: ran. Save is disabled on open. I ticked "Intercept notifications" and unticked it again; Save became enabled; pressed Save. Diff in `save-diff.txt`:
  - `sys_ux_macroponent`: `composition` '' -> `[]`, `data` '' -> `[]`, `state_properties` '' -> `[]`, `bundles` '' -> `[]`, `internal_event_mappings` '' -> `{}`; `sys_mod_count` 0 -> 1. `layout`, `form_factors`, `props`, `required_translations` unchanged.
  - `sys_ux_screen`: `event_mappings` '' -> `[]`; `macroponent_config` unchanged.
  - One NEW `sys_uib_screen_test_values` row (`macroponent` = the page, `screen` empty, `macroponent_config` = `{}`), **although a row with `screen` = the variant already existed**. The page now has two test value rows.
- F: ran against the builder-made page of `uibm-uib-global`: all non-system fields of the 5 set-B rows are equal apart from names and ids.
- I: not run.

## Deviations from the chapter
| Where | Chapter text | What was seen |
|---|---|---|
| 18.6.2 row 5 / 18.2.1 | The first Save inserts one test values row (seen on a page that had none). | The Save inserts that row also when the set-B row (`screen` set, `macroponent` empty) exists. The generator's row does not stop it. |
| 18.2.1 | "No content available" described for broken `composition`. | An empty page shows the same text. |

## Fields the instance changed on insert
None. (Later, test UIBT-00e patched `layout.default.styles.flex-direction` of this page to `row`; `sys_mod_count` is 2.) The screen collection and the route were first named "Home" and then renamed "UIBM T04 Home".

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `dce80a09a35c8044ac3068248474bf9b` | UIBM T04 One Variant |
| `sys_ux_app_config` | `05457407675c21605db46b8eb4dd6f92` | UIBM T04 One Variant |
| `sys_ux_page_property` | `77390efeacec7030309e5c2ec0d61ca3` | chrome_footer |
| `sys_ux_page_property` | `d3cc2aa09770779ec1db762739a63043` | chrome_header |
| `sys_ux_registry_m2m_category` | `4f21554e83b49310d6401665eeaad38c` |  |
| `sys_ux_app_route` | `2b31ffc72aa478868458729114fe9372` | UIBM T04 Home |
| `sys_ux_screen_type` | `ae0f083ad7286194be1d3921c2b67464` | UIBM T04 Home |
| `sys_ux_screen` | `d569b7eafa222922251aa5c48c6060ac` | UIBM T04 Home default |
| `sys_ux_macroponent` | `1fa880d0197be9e806d7480830c460ac` | UIBM T04 Home default |
| `sys_uib_screen_test_values` | `e88fe07d31452dea31b9c4a09d4e2c40` |  |
| `sys_uib_screen_test_values` | `6d325dc283f49310d6401665eeaad35a` |  |
