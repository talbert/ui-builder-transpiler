# UIBT-01

**Status: PASS** (one text deviation at runtime). Feature: empty experience, Workspace App Shell, Global (set A, section 18.6.1).

## Letters
- Q: ran. 4 rows (app config, registry, `chrome_header`, `chrome_footer`). Every sent field came back equal. `sys_scope` = `global`.
- R: ran. `/now/uibm-t01` loads the Unified Navigation shell with the title "UIBM T01 Empty", then redirects to `/now/uibm-t01/home` (the landing path) and shows **"Page not found"** (page title "Not found | UIBM T01 Empty | ServiceNow").
- B: ran. `/now/builder/ui/experience/<registry>` opens with no prompt and no console error: URL path `/now/uibm-t01/`, Application scope Global, App shell "Workspace App Shell", Roles "No roles found", "There are no pages in this experience yet". UI Builder wrote nothing (row diff empty).
- F: ran against the builder-made experience `uibm-uib-global` (`rows-fixture-uib-global.json`). All non-system fields of the 4 rows are equal apart from name, title, path and ids. The fixture also has the ACL pair; this test has not.
- I: not run.

## Deviations from the chapter
| Where | Chapter text | What was seen |
|---|---|---|
| 18.6.1 "What set A does not give" | The URL shows the shell and the text "No content available." | With `landing_path` = `home` and no route `home`, the shell redirects to `/home` and shows "Page not found". "No content available" is what a page with an empty `composition` shows (UIBT-04). |

## Fields the instance changed on insert
None.

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `3612bbf1b511afca9dd88dc686117b2c` | UIBM T01 Empty |
| `sys_ux_app_config` | `57ccd72070cda18eb3df849e42170ec7` | UIBM T01 Empty |
| `sys_ux_page_property` | `7596a3049b051f9000f6df9a1308c163` | chrome_header |
| `sys_ux_page_property` | `daf019f50baba81d7ddaea5bc18c0610` | chrome_footer |
