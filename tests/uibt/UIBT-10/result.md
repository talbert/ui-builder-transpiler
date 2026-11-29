# UIBT-10

**Status: PASS** on a Portal App Shell (Deprecated) experience; on a Workspace App Shell experience the values are stored and shown in the settings but have no visible runtime effect.

## What was written
Two experiences with the same changed values: "UIBM T10 Header Footer" (`uibm-t10`, Workspace App Shell) and "UIBM T10 Portal Header Footer" (`uibm-t10p`, Portal App Shell (Deprecated), no `parent_app` sent).
- `chrome_header`: `privatePage.notificationsEnabled` true, `searchEnabled` true, `userPrefsEnabled` true, and one `globalTools.primaryItems` entry: a menu "UIBM T10 Menu" (icon `user`) with the children "UIBM T10 Home" (`type` navigation, route `home`) and "Logout" (external `/logout.do`). Labels in the form `{"translatable":true,"message":"..."}`. Shape copied from store experiences.
- `chrome_footer`: `enable_footer_topbar` true, `enable_footer_bar` true, both option objects `{}`.

## Letters
- Q: ran. Values stored as sent. Two insert-time changes below.
- R: ran.
  - `uibm-t10p/home`: no Unified Navigation frame. The header shows a **Search box** and a **user avatar menu** whose items are "UIBM T10 Home" and "Logout"; a `<footer aria-label="Footer">` element is in the page. The control experience `uibm-t13-portal-old` with the default values shows no search box, no menu and no footer.
  - `uibm-t10/home`: the page renders inside Unified Navigation. Nothing of the header or footer values is visible (no "UIBM T10 Menu").
- B: ran. Experience settings (`/now/builder/ui/experience-settings/<registry>`) of `uibm-t10p`: Global search "Enable for public pages" off, "Enable for private pages" **on**; Menu "Navigation Menu" off; Footer "Primary footer" **on**, "Secondary footer" **on**. The settings page of `uibm-t10` opens too (General, Configure alerts, Branding and theming). UI Builder wrote nothing (row diff empty for both).
- I: not run.

## Deviations from the chapter
- 18.6.1 does not say that the header and footer values only show on a portal shell. Under the Workspace App Shell inside Unified Navigation they have no visible effect.
- Settings labels on 30.1.12: `enable_footer_topbar` = "Primary footer", `enable_footer_bar` = "Secondary footer", `privatePage.searchEnabled` = "Enable for private pages".

## Fields the instance changed on insert
- `sys_ux_page_property.required_translations` (sent `[ ]`): the insert filled it with the three labels: `[{"message":"Logout","code":"","comment":""},{"message":"UIBM T10 Home",...},{"message":"UIBM T10 Menu",...}]`. So a rule extracts `{"translatable":true,"message":...}` labels of a page property on insert.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""`. `composition`: keys sorted.
- `sys_ux_page_registry.parent_app` of `uibm-t10p` (not sent): filled with `c4b650c2c702201072b211d4d8c260a4` (UXR Base Unified App).

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `ee3dc93549f8155589ea450dcc199fd9` | UIBM T10 Header Footer |
| `sys_ux_app_config` | `8fcee53168b0cc6cc4a6f2339d214780` | UIBM T10 Header Footer |
| `sys_ux_page_property` | `46cd747e265437e378fa99ae5b0f53dc` | chrome_header |
| `sys_ux_page_property` | `5d84095af58b7eb0d140ca584c280433` | chrome_footer |
| `sys_ux_app_route` | `e6b50753e621bd9359a77b05fa95d561` | UIBM T10 Home |
| `sys_ux_screen_type` | `2837e1ba8d3e0f68e4c05c0246822993` | UIBM T10 Home |
| `sys_ux_screen` | `90f5fb3694acd4e74376a1bd8c8fe2db` | UIBM T10 Home default |
| `sys_ux_macroponent` | `9f0d57db968f8e2210201b28d51a7ff1` | UIBM T10 Home default |
| `sys_uib_screen_test_values` | `5a817b34e47ae6d4ffb6c9e9b189f248` |  |
| `sys_ux_page_registry` | `308242e6367936555f60a3e33cba7f9e` | UIBM T10 Portal Header Footer |
| `sys_ux_app_config` | `bebaa0341f322e12ec8f8867c2edd67e` | UIBM T10 Portal Header Footer |
| `sys_ux_page_property` | `99a25b3e7275269aef27299389238a2e` | chrome_header |
| `sys_ux_page_property` | `b3348ffa644c103de2edad15c2ff9e12` | chrome_footer |
| `sys_ux_app_route` | `599df68362c0e64f1f4f914256bc37d9` | UIBM T10 Portal Home |
| `sys_ux_screen_type` | `ec19558dcb5a401c213c6ba0f0fdb5e0` | UIBM T10 Portal Home |
| `sys_ux_screen` | `b2b9d6bc35715ff21fcce2fa5355d451` | UIBM T10 Portal Home default |
| `sys_ux_macroponent` | `c866a68f2120530690420d5f5458db0b` | UIBM T10 Portal Home default |
| `sys_uib_screen_test_values` | `bffb8812e2a8e3c430c4dedfaddd1b34` |  |
