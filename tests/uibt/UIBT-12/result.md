# UIBT-12

**Status: PASS**, with N. Feature: a nested page in a viewport.

## What was written
- Parent page "UIBM T12 Home default" with a Heading and a viewport node: `elementId` `viewport_1`, `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, `propertyValues` `{"pageCollectionMode":{"type":"JSON_LITERAL","value":false}}`, `styles` null; and `{"element_id":"viewport_1","styles":{}}` in `layout.default.items`.
- Child: screen collection, route `child` with `parent_macroponent` = the parent PAGE row and `parent_macroponent_composition_element_id` = `viewport_1`; `app_config` = the experience. Child page with one Heading. Child `sys_ux_screen.parent_macroponent` = the Workspace App Shell (as on the nested screens of Service Operations Workspace), not the parent page.
- Step 2: `sys_ux_macroponent.internal_event_mappings` of the parent = `{"MACROPONENT_READY":[{... "event":{"apiName":"sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED","sysId":"f49aa75023071010b1e3c50947bf65de","payload":{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"1.0.0","controllerElementId":null,"inlineScript":"function evaluateEvent({api, event}) { return { viewportElementId: \"viewport_1\", route: \"child\", fields: null, params: null }; }","scriptSysId":null,"target":null}}}, "type":"EVENT","targetId":"uibm_t12_load_child", "broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,"operation":null}]}`. Shape copied from store pages ("Catalog taxonomy renderer", "Content Blocks").

## Letters
- Q: ran. All fields equal; `composition` key order and `required_translations` (`code` added) changed on insert.
- N (no load handler): ran. `/now/uibm-t12/home` shows H1 "UIBM T12 parent" and, in the viewport, "No content available". The child is not shown.
- R: ran.
  - Without a handler, the URL `/now/uibm-t12/home/sub/child` already shows both headings ("UIBM T12 parent" and "UIBM T12 child page"); page title "UIBM T12 Child | UIBM T12 Nested". So the URL form `<parent route>/sub/<child route>` loads a nested page with no handler.
  - With the handler, `/now/uibm-t12/home` shows both headings and no "No content available".
- B: ran (after step 2). The editor opens the parent with no repair prompt: content tree Body > Heading 1, Viewport 1; the stage shows the parent heading and the child page inside the viewport. Nothing written on open.
- I: not run.

## Deviations from the chapter
| Where | Chapter text | What worked |
|---|---|---|
| 18.6.2 "The rule of the two parents" | The route and the screen both carry `parent_macroponent`; "They must agree." | For a nested page they differ: route `parent_macroponent` = the parent page, screen `parent_macroponent` = the app shell. Store rows are the same. |
| ch07 7.12.1 | Without a load handler the page shows "No content available". | True for the parent URL. The sub-route URL `/home/sub/child` loads the child with no handler. |
| ch07 7.12.1 | payload from a video, [UNSURE] | The payload keys `viewportElementId`, `route`, `fields`, `params` in an inline `evaluateEvent` script work; `fields` and `params` may be null. The page event key is `MACROPONENT_READY`. |

## Fields the instance changed on insert
`sys_ux_macroponent.composition` (key order), `sys_ux_macroponent.required_translations` (`"code": ""` added).

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `7cdc65b6a591d15d8045ac39f2142445` | UIBM T12 Nested |
| `sys_ux_app_config` | `d2aa6eda955d7690ba9a3d7ea51ec54d` | UIBM T12 Nested |
| `sys_ux_page_property` | `94637742d3a10eca2713500938f51dec` | chrome_footer |
| `sys_ux_page_property` | `d727848e5fa23221e1ade0c1bdb0b3db` | chrome_header |
| `sys_ux_app_route` | `18e6fab4018efcf3a4292923da9dc135` | UIBM T12 Child |
| `sys_ux_app_route` | `e826fd05b52fad6481a0746c3de443f1` | UIBM T12 Home |
| `sys_ux_screen_type` | `63e671cd69c193e84370468ff9556731` | UIBM T12 Home |
| `sys_ux_screen_type` | `f652d10057df1476ccd912faa42a17d9` | UIBM T12 Child |
| `sys_ux_screen` | `979d402c53a86813d5bb7cf37a429e57` | UIBM T12 Child default |
| `sys_ux_screen` | `c0542052eae456940154d3b6a374fb2b` | UIBM T12 Home default |
| `sys_ux_macroponent` | `05fbfeb9a51ddaff34dd89d544fcaacb` | UIBM T12 Home default |
| `sys_ux_macroponent` | `e41afbfc0de12d0b5d9c67218acc22af` | UIBM T12 Child default |
| `sys_uib_screen_test_values` | `78caa7f1285a862b4459ca3b3c2bc15e` |  |
| `sys_uib_screen_test_values` | `f417ee252ebae349b3e363a3c232fb3e` |  |
