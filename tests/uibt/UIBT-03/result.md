# UIBT-03

**Status: PASS.** Feature: empty experience in the named global app `e50fc91ae89342c9bb1e4b6cf36f6751` ("UIBM Scope Test B GlobalApp").

## Letters
- Q: ran. 4 rows. Every sent field came back equal. `sys_scope` and `sys_package` of all 4 rows = `e50fc91ae89342c9bb1e4b6cf36f6751`. The URL parameter `sysparm_transaction_scope=<sys_app sys_id>` did it; the session application stayed Global.
- R: ran. `/now/uibm-t03` (prefix `/now/`, as for Global) loads the shell, redirects to `/now/uibm-t03/home`, shows "Page not found" (no page yet), title "Not found | UIBM T03 Named Global | ServiceNow".
- B: ran. The experience opens: URL path `/now/uibm-t03/`, **Application scope "UIBM Scope Test B GlobalApp"**, App shell "Workspace App Shell", Roles "No roles found". UI Builder wrote nothing.
- I: not run.

## Deviations from the chapter
- `sys_ux_page_property.unique_name` was written with the scope string `global` (`global.<registry>.root.global.chrome_header`). No effect seen.
- Same runtime text as UIBT-01: "Page not found", not "No content available."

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
| `sys_ux_page_registry` | `cdc4025650925aaef2904032846b5fe4` | UIBM T03 Named Global |
| `sys_ux_app_config` | `32772ac28cf54b8ba9b9d15d9d7a3f90` | UIBM T03 Named Global |
| `sys_ux_page_property` | `774bc6c048a6e7acd2ec58cb714bc5be` | chrome_footer |
| `sys_ux_page_property` | `ea6a562513060362603ccbd2ae12863e` | chrome_header |
