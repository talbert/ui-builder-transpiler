# UIBS-16: Page collections and controllers — result

Status: PASS in part. Run 2026-11-28, about 17:38 to 17:44 and 18:10 Denver time, dev435256, admin, UI Builder 30.1.12, Global scope.
All content was made with clicks in UI Builder and saved with Save. One Table API write was made on purpose: the rename of one route (see "Tab label").
Rows were read with `now-sdk query -a pdi` (all fields). Times inside the JSON files are instance times (UTC).

## Steps and what the builder wrote

| Step (click) | Rows and keys |
|---|---|
| Home > Create > Page collection. Dialog step 1: Name, App shell UI (default "UXR Base Experience Shell"), Component (list: "Frequently used" Viewport, Tabs, Viewport Modal; then all components), Description. Step 2 "Define controllers": rows of Controller, Label, ID; at least one row is needed (Create stays off without it). The Controller list had 152 entries. | One `sys_ux_extension_point` row `0657f99683305710d6401665eeaad390`: `name`, `component` = `b324da974cef96f2db1d484cfeda4e3e` (Tabs), `app_shell` = `76a83a645b122010b913030a1d81c780`, `type` empty, `controller` empty, `controller_dependencies` = `[{"definition":{"id":"029f04e053610110ac9bddeeff7b1294","name":"UIBM T16 Rec"},"depKey":"uibmRec"}]`. So **Controller** > `definition.id` (a `sys_ux_controller` sys_id, here "Form"), **Label** > `definition.name`, **ID** > `depKey`. File `ext-point-01-created.json`. |
| Collection page > Create new page (twice). The dialog has no template step: name and path, variant, responsive question, Create. | For each page: `sys_ux_screen_type`, `sys_ux_app_route` (`extension_point` set, `app_config` empty, `parent_macroponent` = the app shell, `order` 0), `sys_ux_screen` (`app_config` empty), `sys_ux_macroponent` (`category` = `sub_page`, `extension_point` set), `sys_uib_screen_test_values`. Files `pc-pages-*.json`. Editor URL: `/now/builder/ui/edit/pc/<extension point>/<route>/<screen>`. The collection overview is `/now/builder/ui/pc/<extension point>`. |
| Tab A > page configuration > Label = "Tab Alpha" > Save | `sys_ux_screen.macroponent_config.label` = `{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Tab Alpha"}}`; `sys_ux_screen.required_translations` gets `{"code":"","comment":"","message":"Tab Alpha"}`. The route name does not change. File `tabA-01-label.json`. |
| Page p2 of "UIBM T2 Clicks": add Tabs > Tabs "+ Add" > "Add a page collection" > pick the collection > "Apply default configuration with added URL parameters" > Done > Save. The tab dialog offers: empty container, repeater, related lists for a record, page collection. The collection list showed only collections made for Tabs. | See the next table. File `p2-01-tabs-collection.json`. |
| Form Controller dialog: six switches flipped once > Save | See "Form controller switches". File `p2-02-form-switches.json`. |
| Simple list page (test UIBS-17): List Controller > Data > Record count limit = 77 > Save | `data[].inputValues.recordCountLimit` = `{"type":"JSON_LITERAL","value":77}`. The entry has no key `rowLimit` and no key `childrenRowLimit`. File `../UIBS-19/simplelist-02-limit-filter.json`. |

### What "Add a page collection" wrote on the host page

| Where | Value |
|---|---|
| Node `tabs_1` (`definition.type` `MACROPONENT_VIEWPORT`), key `items` | `[{"id":"untitled_tab_1","type":"local","order":100,"icon":"document-blank-outline","label":{TRANSLATION_LITERAL "Untitled tab"}}, {"id":"uibm_t16_collection","type":"extension_point","extensionPoint":"<sys_id>","order":200,"icon":null,"label":{"type":"JSON_LITERAL","value":"UIBM T16 Collection"}}]` |
| Node `tabs_1`, key `extensionPoints` | `[{"controllerDependencyMap":{"uibmRec":"record"},"name":"UIBM T16 Collection","sysId":"<sys_id>"}]` |
| Node `tabs_1`, `propertyValues.activeRoute` | the same object as the second `items` entry (not wrapped in a value type) |
| Child node `uibm_t16_collection` | `definition` = `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, key `name`, key `metadata.extensionPointToUse` = `{appShell, component, controllerDependencies[], controllerName:null, inUse:false, isControllerPresent:false, name, subroutes:[{fields, name, optionalParameters, routeType, screenType, screens:[{name, sysId}], sysId}], ...}` |
| `data` | one `CONTROLLER` entry `record` (Form, `029f04e0…`) with `preset` `{"id":"c22a5b134fb2351043475c11b1ce0ba8"}`, `bundleLinks`, 5 event mappings, 24 `inputValues` keys |
| `bundles` | `[{"definitionId":"d6c0f4f531825510f8773d3775164e01","incomplete":true,"instanceId":"_1","name":"Form 1","useByReference":false}]` |
| Other nodes added | `modalcontainerviewport` (with its own `extensionPoints` entry "Record page modals", `controllerElementId` "record"), `reference_info_popover` with 3 children; all with `bundleLink` |
| `props` | 11 entries: table, sysId, query, views, activityLogs, extraParams, fields, screen, selectedTabIndex, userPrefs, sysparmView |
| `sys_ux_app_route` of p2 | `fields` = `table,sysId`; `optional_parameters` = `query,views,activityLogs,extraParams,fields,screen,selectedTabIndex,userPrefs,sysparmView` |
| `sys_uib_screen_test_values` | a second row for the page (`macroponent` set, `screen` empty); the editor then showed "Test values (11)" with table = task and a real task sys_id |

### Tab label
The editor stage and the runtime page `/now/uibm-t2c/p2/incident/-1` showed the tabs "Untitled tab", "UIBM T16 Tab A", "UIBM T16 Tab B". The page Label "Tab Alpha" did not show as the tab label.
Check with one Table API PATCH: `sys_ux_app_route.name` of Tab A set to "UIBM T16 Tab A routename". After a reload the tab read "UIBM T16 Tab A routename". The `sys_ux_screen_type.name` and the `sys_ux_screen.name` were not changed.

### Form controller switches (label in the dialog > `inputValues` key)

| Label | Key | Before | After one click |
|---|---|---|---|
| Display form errors as page alerts | `shouldDisplayFormErrorsAsPageAlerts` | `null` | `true` |
| Suppress global events | `shouldSuppressGlobalEvents` | `true` | `false` |
| Is mapped to app shell | `isMappedToAppShell` | key absent | `true` |
| Override app context configuration IDs | `overrideAppContextConfigIds` | `false` | `true` |
| Delay recommendation fetching | `delayRecommendationFetching` | `""` | `true` |
| Skip related list evaluation | `skipRelatedListEval` | key absent | `true` |

`requireExplicitEventMapping` is in the entry (`null`) but the dialog has no switch for it. Other labels of the dialog: Table, Sys ID, Query, View, Forced view name, Selected tab index, Details context, Extra params, User preferences, Action layout, and a group "Override Configuration Ids" (Action config ID, Header config ID, …).

## Open points

| Tag | Statement in the monograph | What the builder or the runtime did or wrote | Settled |
|---|---|---|---|
| U-0334 (ch08, 8.3.5) | "A Share update set holds a longer form with more keys: `appShell`, `controller`, `controllerName`, `inUse`, `isControllerPresent`, `subroutes`, `sysScope` and `type`. The builder probably writes these extra keys as working data." | The builder writes this longer form itself. It is the key `metadata.extensionPointToUse` of the `MACROPONENT_VIEWPORT_HEADLESS` child node that "Add a page collection" adds under the Tabs node. | yes |
| U-0336 (ch08) | "A video shows the same form with other words … component = Tabs, then "viewport", then "no controller" or a controller." | 30.1.12: step 1 Name, App shell UI, Component, Description; step 2 "Define controllers" with Controller, Label, ID. There is no "viewport" question and no "no controller" choice; one controller row is needed. | yes |
| U-0337 (ch08) | "The mapping of Label and Id rests on the JSON shape. We did not run a write test." | Label > `controller_dependencies[].definition.name`; ID > `controller_dependencies[].depKey`; Controller > `definition.id`. | yes |
| U-0812 (ch17a, F-SET-010) | "Page collections on the overview: Not seen on our screenshot" | The overview of "UIBM T2 Clicks" has the block "Pages" only, also after a page of it used a page collection. No block lists page collections. | partly (one experience, Workspace App Shell) |
| U-0861 (ch17a/ch17c, F-WSP-117) | "A sub page for each tab. A page collection is a `sys_ux_extension_point` row. The rows …" | Confirmed: one route + screen type + screen + macroponent (`sub_page`) for each tab; `extension_point` on route and macroponent. The host node gets `items[].type` = `extension_point`, `extensionPoints[]` and a headless viewport child. Done on a Tabs component of a page, not on the contextual side panel of a record page. | partly |
| U-0862 (ch17a, F-PC-008) | "Tab label: `sys_ux_app_route.name` is the likely field" | The tab label is `sys_ux_app_route.name` (rename test). The page property Label writes `sys_ux_screen.macroponent_config.label` and does not change the tab. | yes |
| U-0984 (ch17b, F-EDT-391) | "`inputValues` keys: `overrideAppContextConfigIds`, `shouldSuppressGlobalEvents`, `requireExplicitEventMapping`, `shouldDisplayFormErrorsAsPageAlerts`. The editor labels were not read" | Six switches with labels and keys, see the table. Two keys are new: `isMappedToAppShell`, `skipRelatedListEval`. `requireExplicitEventMapping` has no switch. | yes |
| U-0986 (ch17b, F-EDT-482) | "Other controllers in the picker … Which controllers …" | The Controller list of the Create page collection dialog held 152 names (first names: ACE Default Controller, Application Services Module, Article optimization controller, Bind Schedule Recurrence, CAB Controller, CI Record, …, Form, …, List Controller, …, SOW Record Controller, …). The Add data resource dialog of a page was not read for this. | partly |
| U-1026 (ch17c, F-WSP-098) | "The List controller entries of one export hold `inputValues.rowLimit` and `inputValues.childrenRowLimit`. Both are `null` there. Which one the label "Record count limit" writes is not confirmed" | "Record count limit" writes `inputValues.recordCountLimit` (number). The List controller entry made by the Simple List template has no `rowLimit` and no `childrenRowLimit` key. | yes |

## Records
`sys_ux_extension_point` `0657f99683305710d6401665eeaad390` "UIBM T16 Collection"; pages "UIBM T16 Tab A" (route `0e87b9d683305710d6401665eeaad321`, now named "UIBM T16 Tab A routename", screen `0687f9d683305710d6401665eeaad39a`, macroponent `ce87f9d683305710d6401665eeaad38f`) and "UIBM T16 Tab B" (route `c2a7311a83305710d6401665eeaad35d`, screen `3ea7311a83305710d6401665eeaad3c1`, macroponent `c6a7311a83305710d6401665eeaad362`); changes on page p2 of "UIBM T2 Clicks" (macroponent `b4d9cbdce047c8b33be68f1b2e3ff3d9`), test values row `c738391e83305710d6401665eeaad3f6`.
