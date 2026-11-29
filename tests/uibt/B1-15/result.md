# B1-15 Viewport, sub-pages, page collection and tabs (sweep S3-layout, 2026-11-28, UI Builder 30.1.12, dev435256)

Status: PARTIAL. Done: viewport with page collection, viewport with two sub-pages, a page inside the collection, static tab, repeater tab, related list tab.
Not done: page collection as a tab (the picker lists only collections for the Tabs component), data driven tabs (no such option in "Add tab"), the "Record Tabs" component, runtime checks.
Page: "UIBM S10 b15 Viewport", `/now/uibm-s10/b15`. `sys_ux_macroponent` 29dce488e7720d0c991e755aa08224f1, `sys_ux_screen` da6cda872958f4ab3124571a6c54cc54, `sys_ux_app_route` c2032936c602bd98131fae6a85e58969.
The related list tab was made on b10 (it needs a Form controller): `sys_ux_macroponent` ff6f2ca9bd421c82dfdfbb83b0138775.

## Where `extension_point` is set

| Record | Sub-page of a viewport | Page of a page collection | Page that uses the collection |
|---|---|---|---|
| `sys_ux_macroponent.extension_point` | empty | the `sys_ux_extension_point` sys_id | empty |
| `sys_ux_macroponent.category` | `page` | `sub_page` | `page` |
| `sys_ux_app_route.extension_point` | empty | the `sys_ux_extension_point` sys_id | empty |
| `sys_ux_app_route.app_config` | the experience | empty | the experience |
| `sys_ux_app_route.parent_macroponent` | the parent PAGE macroponent | the app shell of the collection (76a83a645b122010b913030a1d81c780, UXR Base Experience Shell) | the app shell of the experience |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | the viewport `elementId` (`viewport_2`) | empty | empty |
| `sys_ux_screen.parent_macroponent` | the parent PAGE macroponent | the app shell of the collection | the app shell of the experience |
| `sys_ux_screen.app_config` | the experience | empty | the experience |
| Link from the parent | none in the node; the routes point up | node key `extensionPoints[]` | - |

So: `extension_point` is set on BOTH `sys_ux_macroponent` and `sys_ux_app_route`, and only for pages of a page collection. Sub-pages do not use it.

## Steps

| Step | Editor action | What was written | File |
|---|---|---|---|
| 1 | Add content > Viewport | node `viewport_1`: `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, 9 keys, `propertyValues` `{"pageCollectionMode":{"type":"JSON_LITERAL","value":true}}`. The panel shows "Page collections + Add" and "Replace with viewport". | 01-b15-viewport-added.json |
| 2 | Page collections > Add > "Create page collection": Name, App shell UI (UXR Base Experience Shell), Component (Viewport), then "Define controllers" (Controller ACE Default Controller, Label "UIBM ctrl", ID `uibm_ctrl`). | One `sys_ux_extension_point` row 282f895a83b41710d6401665eeaad3d7: `name`, `type` = `viewport`, `app_shell`, `component` empty, `controller` empty, `controller_dependencies` = `[{"definition":{"id":"88a307df7103a110f877d65dc8b01791","name":"UIBM ctrl"},"depKey":"uibm_ctrl"}]`. The editor of the collection opens in a new browser tab at `/now/builder/ui/pc/<sys_id>`. | 04-*.txt |
| 3 | Select "UIBM S10 Collection" > Add > Save | node `viewport_1` gets `extensionPoints` = `[{"controllerDependencyMap":{"uibm_ctrl":"ace_default_controller_1"},"name":"UIBM S10 Collection","sysId":"282f895a..."}]`. `data` gets the controller `ace_default_controller_1` (type `CONTROLLER`, `inputValues.page` "", `readEvaluationMode` `EAGER`). `sys_ux_macroponent.extension_point` and `ext_controller_dep` of the page stay empty. | 02-b15-page-collection-added.json |
| 4 | Add a second Viewport > "Replace with viewport" > confirm "Replace with viewport configuration" > Save | node `viewport_2`: same definition, `pageCollectionMode` = `false`. The panel now shows "Sub-pages" and "Edit content". | 03-b15-viewport2-replaced.json |
| 5 | Edit content > Sub-page overview (`/now/builder/ui/experience/<registry>/params/parent-screen-id/<screen>/parent-element-id/viewport_2`) > Create new page, twice (sub1, sub2; no template step; the responsive question is asked) | Per sub-page: `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` `sub1`, columns as in the table above), `sys_ux_screen`, `sys_ux_macroponent` (category `page`, responsive form), `sys_uib_screen_test_values`. The parent page row does not change. | 04-subpage-rows-and-extension-point.txt |
| 6 | In the collection editor: Create new page "UIBM S10 pc1" (no URL parameter step; the variant step has Conditions with Parameter, Operator, Value) | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen` (`disable_auto_reflow` true), `sys_ux_macroponent` (category `sub_page`), `sys_uib_screen_test_values`; columns as in the table above. | 05-page-collection-page-rows.txt |
| 7 | Add content > Tabs (toast "New breakpoint added"; the preset picker opens by itself with "Record page main tabset" and "Record page sidebar tabset"; cancelled) | node `tabs_1`: `definition` `{"id":"b324da974cef96f2db1d484cfeda4e3e","type":"MACROPONENT_VIEWPORT"}`, key `extensionPoints` `[]`, key `items` (see below), `overrides.composition` with one container per static tab (`slot` = tab id, key `name`, own `overrides.layout` version 3.0.0, `min-height` 300px), `overrides.layout` null. The node has 12 keys. 19 `propertyValues`; `activeRoute` holds a copy of the first item with no type wrapper. `form_factors` gets `custom_ff_2` max-width 320. | 06-b15-tabs-added.json |
| 8 | Tabs > Add > "Use a repeater" > Placeholder tab label, Tab ID, Data array (form editor: Icon, Label, Count, Fields) | `items[]` entry `{"icon":null,"id":"rep_tab","label":{TRANSLATION_LITERAL "Rep tab"},"order":200,"type":"template"}`. Child node: `definition` `{"id":"REPEATER","type":"REPEATER"}`, `slot` `rep_tab`, `repeatWith` `{"type":"JSON_LITERAL","value":[{"label":"Rep A"}]}`, `preset` null, `overrides` `{"composition":[]}`. | 07-b15-repeater-tab.json |
| 9 | Tabs > Add > "Display related lists for a record". On b15 the dialog says "Record/Form controller required. To finish building add the controller to your page" and Create stays disabled. On b10 (Form Controller present) it works. | `items[]` entry `{"icon":null,"id":"rl_tab","label":{...},"order":200,"type":"template"}` (no `conditional`, no `extensionPoint` key). Child node: `REPEATER`, `slot` `rl_tab`, `repeatWith` `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","relatedLists"]}}`, `preset` null. Its child: `related_record_list_1`, `definition.id` 2f2db1afff0032105ad4ffffffffffd7, `slot` `tabs_1`, `preset` null, properties bound with `REPEATER_ITEM_BINDING` (`{"binding":{"address":["fixedQuery"],"category":"value"}}`). | 08-b10-tabs-related-list.json |

## `items[]` of each tab type
- Static tab ("Start from an empty container"): `{"icon":"document-blank-outline","id":"untitled_tab_1","label":{TRANSLATION_LITERAL},"order":100,"type":"local"}`.
- Repeater tab: `type` `template`, `icon` null, `order` 200.
- Related list tab: `type` `template`; the same item shape as the repeater tab. The difference is only in the child `REPEATER` node.
- "Add tab" offers four ways: empty container, repeater, related lists for a record, page collection. No "data driven tabs" entry. The Tabs node has the property `dynamicTabData` (`JSON_LITERAL` null).

## Page collections and component type
- `sys_ux_extension_point.type` has one choice, `viewport`. Collections for the Tabs component have `type` empty and `component` = b324da974cef96f2db1d484cfeda4e3e (rows "Article Assist", "Asset common tabs"). The picker of a Viewport lists the `viewport` ones; the picker of Tabs lists the others. So "UIBM S10 Collection" was not offered as a tab.

## Deviations from the monograph
- F-EDT-163: now observed (step 8).
- F-EDT-164: the builder's own result differs from the Standard record template: no `conditional` and `extensionPoint` keys in the item, no preset on the repeater, and the child is `2f2db1afff0032105ad4ffffffffffd7`, not `3e6ce775e9b2140536acf1276b4d20bc`.
- F-EDT-165: the key list is confirmed; new keys seen: `ariaLabel`, `hidePadding`.
- F-EDT-167 and F-EDT-166: not tested.
