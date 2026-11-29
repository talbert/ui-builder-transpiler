# UIBT-135: Read-only sweep 1: page JSON, data and scripts

- **Date:** 2026-11-28
- **Status:** DONE (read-only). 32 open items read: 21 settled yes, 10 partly, 1 no.
- **Instance:** dev435256 (personal developer instance) only.
- **Writes:** none. No Table API write, no UI Builder Save, no browser.
- **Tools:** `now-sdk query <table> -a pdi ...` only (every call with `-a pdi`), and local Python to parse the saved JSON.
- **Raw reads:** `tests/uibt/UIBT-135/reads/` (one JSON file per query, named by U-id; seven large files are gzip files).
- **Tables that answered 403:** none. Two table names do not exist on the instance (400 "Invalid table"): `sys_ux_preset` and `sys_ux_client_script_include_m2m`. They were guesses of mine, not names from the monograph.
- **Earlier results checked:** `notes/instance/uibt-results-*.md` and `sweep-results-*.md`. Only U-0191 was settled before (by `tests/uibt/UIBT-102/result.md`).
- **Note on one read method:** `sys_ux_lib_asset.content` and `sys_script_include.script` are readable with `now-sdk`. This let me read the client code of UI Builder and of the Polaris app shell as rows. A code read is not a DOM read: where a point asks what the browser shows, I mark it "partly".

## Summary

| U-id | Answer in one line | Settled |
|---|---|---|
| U-0066 | The asset `polaris-app-shell/index` defines `sn-legacy-screen` with `view:()=>null` (it renders nothing). The app shell itself creates `<iframe id="gsft_main">` for the classic route. DOM not seen. | partly |
| U-0083 | 38 rows read (22 `rest`, 16 `processor`). The rows do not say when the framework uses the list. Needs the network tab. | no |
| U-0125 | The `ux_route` record is a row of `sys_security_type` (`sys_security_acl.type` references that table). | yes |
| U-0131 | The module exists. Its title is "UX Page Definitions" (plural), under "Now Experience Framework", filter `category=page`. | yes |
| U-0132 | No module on the instance has "Macroponent" in its title. The nearest is "UX Component Definitions". | partly |
| U-0133 | 61 rows read: targets, categories, the `tests` grammar and 14 scripted rules. | yes |
| U-0145 | `renderStrategy` is `null` on all 20 nodes in 10 rows. | yes |
| U-0146 | `addonExtensionPoints` is `[]` on all 10 nodes in 5 rows. | yes |
| U-0147 | `category` is `null` on all 10 nodes in 5 rows. | yes |
| U-0148 | `controllerDependencyMap` (node key) is `{}` on all 10 nodes in 5 rows. | yes |
| U-0149 | `metadata` is on 7 viewport nodes in 5 rows: `{"extensionPointToUse":{...},"isExtensionPoint":true}`, a copy of the page collection record. | yes |
| U-0156 | All values are `true`: `hideDelete` 14 nodes / 2 rows, `hideAddButtons` 2 / 2, `simpleMode` 4 / 4. The effect in the editor was not seen. | partly |
| U-0172 | No table holds the ids. `5832fd4d…` and `28bde4cd…` are constants in UI Builder code (6 client assets and one script include). | yes |
| U-0175 | The name comes from the component: the prop `filterConfigurations` has `"defaultValue":"@state.parFilters"` on 13 component macroponents. | yes |
| U-0182 | Confirmed on 69 of 70 keys: a `dependencies` key equals `ext_controller_dep[].name` of the controller's macroponent. | yes |
| U-0185 | One instance row has `"inherited": true`: the `ui_controller` "Data Manager Policies", 2 of 4 props. | yes |
| U-0191 | The key is `eventMappings`. Rule `b9411a0e…` runs `api.ruleElement.eventMappings.forEach`. Settled before by UIBT-102. | yes |
| U-0194 | Script body read: "Load AI specialist viewport" sets `hideAISpecialist` to `false` and loads route `ai-worker` in `viewport_1`. | yes |
| U-0217 | The macroponent of the broker declares the inputs: `table`, `filterConditions`, `subscribe`, `subscription`. The read path of the builder was not traced. | partly |
| U-0225 | Four `sys_ux_data_broker_rest` rows: "Data Visualization API for indicator / metricbase / table data source" and "… for multiple data visualizations". | yes |
| U-0279 | Body of `global.mergePARFilters` read (13,788 characters). It merges filters; `.v2` also returns encoded queries per table. | yes |
| U-0289 | No record stores a category for Button: no join row, empty `group`, empty `group_category`. Where the editor gets one was not found. | partly |
| U-0290 | The schema has `"title": "chrome_header"` and `"description": "Chrome Header Page Property Schema"`. Stored values fit, with one extra key. | yes |
| U-0291 | All 3 distinct `$ref` values match a `sys_ux_type.api_name` when `/` is read as `.`. | yes |
| U-0292 | Each of the 8 interfaces is named by `interfaceApiName` in the `props` of one handler event. | yes |
| U-0300 | `dataSources`, `metrics` and `groupBy` are props of the base `sn-par-visualization-base`. `chartSize` is in no `props` field on the instance. | partly |
| U-0305 | Same answer as U-0172: the ids are in code, not in a table. Six of the eight ids are nowhere on the instance. | yes |
| U-0308 | A rule points to one macroponent by reference. No rule points to the newer "Contextual sidebar" (`a2f6b4fc…`). Runtime match not seen. | partly |
| U-0346 | The link is in the records: event `MODAL_SELECTED` ("Open or close modal dialog") has `"interfaceApiName":"global.modal"` on its props. | yes |
| U-0347 | No row of `sys_ux_macroponent` fills `interfaces` (0 rows). | yes |
| U-0350 | Step keys: `id`, `label`, `inputs`, `stepDefinition`, `nextSteps` (outcome name to list of step ids), sometimes `nextStepsOrder`. Start steps are in `sys_ui_interaction.on_start`. | yes |
| U-0352 | No row of `sys_ux_macroponent` fills `interactions` (0 rows in the whole table). So the field holds no link on this instance. | partly |

Counts: yes 21, partly 10, no 1.

## Per item

### U-0066
- Statement in the monograph: `ch02-architecture.md`, 2.3.3 "Classic pages inside the Next Experience frame" and 2.20: "That element uses the component `sn-legacy-screen`. … No record says that the component uses an iframe. [UNSURE]"
- What the read showed: [PDI]
  - `sys_ux_macroponent` `name=Classic` (`1239fbd6070c20105fca5d1aead300ff`): `props` has one entry `target`; `composition` has one node `legacy_screen_1` with `definition.id` `9928b8e08a055e1e590e0bca7c5456b0`.
  - `sys_ux_macroponent` `9928b8e08a055e1e590e0bca7c5456b0` (`sn-legacy-screen`): `props` = `src` ("The url of the classic screen to load") and `userSettings` ("User preferences"); `root_component` = `83c10c8e346453e03c48cd98335edaa5`.
  - `sys_ux_lib_component` `83c10c8e346453e03c48cd98335edaa5`: `tag` `sn-legacy-screen`, `source_script_name` `polaris-app-shell`.
  - `sys_ux_lib_asset` `f8231a43cfd70c7917cd22a99f2b0308` (`polaris-app-shell/index`), query `contentLIKEsn-legacy-screen` (2 rows: this one and its source map). The tag is in the code once: `createPresentationalCustomElement("sn-legacy-screen",{view:()=>null})`. So the component draws nothing.
  - The same asset creates the frame in the app shell code: `document.createElement("iframe"); i.title=t("Main Content"), i.id="gsft_main", i.name="gsft_main", i.src=…(target + query string) … i.slot="core-ui" … o.appendChild(i)`. The style sheet has `::slotted(#gsft_main){border:0;display:block;height:100%;…}`.
- settled: partly. The asset record does say that an iframe is used, but the app shell makes it, not `sn-legacy-screen`. The DOM was not opened, so the place of the iframe on the page is not seen.

### U-0083
- Statement in the monograph: `ch02-architecture.md`, 2.19 and 2.20: "The table label says that the rows serve "embeddables". The notes do not show whether the framework uses the same list for a normal page load. [UNSURE]"
- What the read showed: `sys_ux_libuxf_endpoint`, all rows: 38 rows, `type` = `rest` on 22 and `processor` on 16, all in scope `global`. `sys_db_object.label` = "Embeddables Endpoint". `sys_documentation`: `type` has the hint "Classification of the Endpoint"; no other field has help text. The fields are `endpoint_name`, `http_method` (default `GET`), `path`, `type`. The list holds paths that any page uses, for example `/api/now/uxf/databroker/exec`, `/api/now/graphql`, `/api/now/v1/batch`, `/uxasset/externals/*`, `/amb`, and also `/uxembeddables.do` and `/api/now/uxframework/embeddable_macroponents`. [PDI]
- settled: no. The rows list paths. They do not say which code reads the list or when. A network trace of a normal page load, or a read of the Java side, would answer it.

### U-0125
- Statement in the monograph: `ch03-experience-tables.md`, "Stable platform sys_ids": "Our notes give only the sys_id and the display value of the `ux_route` record. They do not name its table. [UNSURE]"
- What the read showed: `sys_dictionary` `name=sys_security_acl^element=type`: `internal_type` `reference`, `reference` = `sys_security_type`. `sys_security_type` `sys_id=b9eb8a1b873303002941b53046cb1234`: 1 row, `sys_name` `ux_route`, scope `global`, created 2018-01-27. The script include `sn_uibtk_api.BuilderToolkitConstants` (`56ddc65f1c72111003e45b7517caa3da`) holds the same id as `UX_ROUTE_ACL_TYPE_ID`. [PDI]
- settled: yes. The table is `sys_security_type`.

### U-0131
- Statement in the monograph: `ch04-macroponent.md`, 4.1.2: "One video names a module "UX Page Definition" under "Now Experience Framework"."
- What the read showed: `sys_app_module` `e0e5a8b173310010fd843c78caf6a754`: `title` "UX Page Definitions", `application` "Now Experience Framework" (`1416d62667100300b133956c33415a5c`), `name` `sys_ux_macroponent`, `link_type` `LIST`, `filter` `category=page`, `order` 11, active. [PDI]
- settled: yes. The real title is plural: "UX Page Definitions".

### U-0132
- Statement in the monograph: `ch04-macroponent.md`, 4.1.2: "Another video names the module "Macroponent Definitions"."
- What the read showed: `sys_app_module` `titleLIKEMacroponent^ORtitleLIKEPage Definition`: 1 row, the one of U-0131. The menu "Now Experience Framework" has 61 modules; three list `sys_ux_macroponent`: "App Shell UIs" (`category=chrome`, order 2), "UX Page Definitions" (`category=page`, order 11), "UX Component Definitions" (`category=component^ORcategory=`, order 12). None has the word "Macroponent". [PDI]
- settled: partly. The name is not on this release. The video may show an older release; the read cannot prove that.

### U-0133
- Statement in the monograph: `ch04-macroponent.md`, 4.1.3: "`sys_ux_macroponent_rule` has the fields `target_table`, `target_id`, `target_type`, `tests` and `run_once`. … We did not read its rows."
- What the read showed: `sys_ux_macroponent_rule`, all rows: 61 rows, all in scope `cdfd3bed43321110e70583020cb8f28e` (`sn_uibtk_api`); 59 active. `sys_ux_diagnostic_rule` returns the same 61 rows. [PDI]
  - `target_table`: `sys_ux_macroponent` 50, `sys_ux_data_broker` 7, `sys_ux_controller` 2, empty 2.
  - `target_type`: `composition` 50, `data` 5, `layout` 3, empty 3. `run_once`: `false` 56, `true` 5.
  - `target_id`: empty on 21 rows (the rule runs on every node); on the others it is the sys_id of one component, broker or controller.
  - `category`: `accessibility_compliance` 33, `broken_item` 12, `optimizing_style_and_layout` 6, `builder_best_practices` 5, `improving_performance` 5. `severity`: `warning` 52, `error` 9.
  - `builder_context`: `page_builder,component_builder,controller_builder` 43, `page_builder` 14, `page_builder,component_builder` 4.
  - 46 rows fill `tests` (JSON), 14 fill `test_script` (a function `test(api)`), 1 fills neither, none fills both.
  - `tests` grammar: the top is `{"query":…,"expectation":…}` (36 rows) or `{"or":[…]}` (10 rows). `query.type`: `Self` 50, `Data` 4, `Children` 4; `query.where.type`: `PropertyIsSet`, `DefinitionIsSetToId`, `PropertyIsSetToValue`. `expectation.type`: `PropertyIsSet` 30, `ElementCount` 8, `EventCount` 4, `StyleIsNotUsingHardCodedValues` 4, `Not` 3, `StyleIsNotUsingNonResponsiveCssUnits` 2, `PropertyIsSetToValue` 2, `IsPartOfBundle` 2, `EventTargetCount` 2, and one each of `PresetIsSetToId`, `IsHiddenIsNotSetToTrue`, `LayoutVersionIsSetTo`, `StyleCSSPropertyIsSet`.
  - Example (`039259554373311026f1f7bb68b8f2c7`, "image alt text empty"): `{"query":{"type":"Self"},"expectation":{"type":"PropertyIsSet","propertyName":"alt"}}`.
- settled: yes.

### U-0145
- Statement in the monograph: `ch04-macroponent.md`, 4.4.1 "Node keys": "`renderStrategy` | 20 / 10 | Not studied."
- What the read showed: `sys_ux_macroponent` `compositionLIKErenderStrategy`: 10 rows, 20 nodes. The value is `null` on all 20. Each row has it on the same two top-level nodes: `breadcrumbs` (Breadcrumbs, `9c2e48402c6c25d281faeb20637f6106`) and `ace_content_manager_1` (`sn-ace-content-manager`, `db78b1b67e04495772a27dc5abc80a49`). Example row "New IFL Policy default" (`00ab8ff9fffb72100d60ffffffffffed`). The same two nodes also carry `hoistedContent: null`, `styleClass: null`, `triggers: []`, `responsiveStyles: null`. [PDI]
- settled: yes, for the value. No row gives another value, so the meaning stays unknown. A generator can leave the key out.

### U-0146
- Statement in the monograph: `ch04-macroponent.md`, 4.4.1: "`addonExtensionPoints` | 10 / 5 | Not studied."
- What the read showed: `compositionLIKEaddonExtensionPoints`: 5 rows, 10 nodes, value `[]` on all 10. Same two nodes (`breadcrumbs`, `ace_content_manager_1`) in "New IFL Policy default", "Settings default" (`0b0c83bdfffb72100d60ffffffffff10`), "Blank Page V3 Default" (`4f68c7f5fffb72100d60ffffffffff48`), "Assign SDM role" (`65336609ff713a10c3bbffffffffff4f`), "IFL Policy Record default" (`768a0f39fffb72100d60ffffffffff64`). [PDI]
- settled: yes, for the value.

### U-0147
- Statement in the monograph: `ch04-macroponent.md`, 4.4.1: "`category` | 10 / 5 | Not studied."
- What the read showed: the same 5 rows and 10 nodes as U-0146. The value is `null` on all 10. [PDI]
- settled: yes, for the value.

### U-0148
- Statement in the monograph: `ch04-macroponent.md`, 4.4.1: "`controllerDependencyMap` | 10 / 5 | Not studied."
- What the read showed: `compositionLIKEcontrollerDependencyMap` returns 84 rows, because the string is also a key inside `extensionPoints[]` and `preset`. As a key of the node itself it is on 10 nodes in the same 5 rows as U-0146, value `{}` on all 10. [PDI]
- settled: yes, for the value.

### U-0149
- Statement in the monograph: `ch04-macroponent.md`, 4.4.1: "`metadata` | 7 / 5 | Not studied."
- What the read showed: 7 nodes in 5 rows, all with `definition.type` `MACROPONENT_VIEWPORT_HEADLESS`, all nested under `overrides.composition`. Rows: "Knowledge Record with ECE" (`97bec1503369e2507207ff889d5c7bfc`, 3 nodes), "Homepage default" (`187dcd9a43837110e70583020cb8f267`), "Asset Workspace SRP" (`6dc6ce0ce9f81110fa9bf5394bf51f3e`), "Schedules default" (`acf1a68e53053110b256ddeeff7b1283`), "CAB Meeting" (`e016fde3439112106244703a2cb8f2e2`). The value is `{"extensionPointToUse":{…},"isExtensionPoint":true}`. `extensionPointToUse` is a copy of a page collection: `appShell` (`76a83a64…`), `component` (`b324da97…`, Tabs), `controller` and `controllerName` or `controllerDependencies[{definition:{id,name},depKey}]`, `name`, `description`, `inUse`, `isControllerPresent`, `subroutes[{name,routeType,screenType,screens[{name,sysId}],sysId,fields,optionalParameters}]`, `sysId`, and record data such as `sysScope`, `sysPackage`, `sysUpdatedBy`, `sysUpdatedOn`. [PDI]
- settled: yes. It is editor data about the page collection that the viewport uses. It holds user names and dates, so a generator should not write it.

### U-0156
- Statement in the monograph: `ch04-macroponent.md`, 4.4.14 "scratchPad": "We did not study the values of the last three forms."
- What the read showed: `sys_ux_macroponent` `compositionLIKEhideDelete^ORcompositionLIKEhideAddButtons^ORcompositionLIKEsimpleMode` (8 rows, 4 with the forms). [PDI]
  - `{"uib":{"hideDelete":true,"version":"1.0.0"}}`: 14 nodes in "Record" (`c48dc586ffc5b2502fdcffffffffffd8`, 8) and "New record" (`f914bc22ff6532103cecffffffffff84`, 6).
  - `{"uib":{"hideAddButtons":true,"hideDelete":true,"version":"1.0.0"}}`: 2 nodes, one in each of those rows, on the viewport `a2f6b4fc282ec180d06e96c54a359e3d` (Contextual sidebar).
  - `{"simpleMode":true}`: 4 nodes in "List" (`7e25c5caff85b2502fdcffffffffff5e`), "Simple list default" (`d3719d6153d53210526a657920e5e688`), "Record" and "New record".
  - Every value is `true`. The asset `@servicenow/sn-builder-core/index` names the three rows together as one constant list: `ki="c48dc586…", Ui="f914bc22…", Bi="7e25c5ca…", Gi=[Bi,ki,Ui]`. So these are the platform's own List, Record and New record pages.
- settled: partly. The values are known. What the editor does with them (most likely: no delete button, no add button, a simple edit mode) was not seen; that needs the editor.

### U-0172
- Statement in the monograph: `ch04-macroponent.md`, 4.7.4 "templateId" and 4.18: "Which table holds layout templates such as `5832fd4d53c31010e6bcddeeff7b12db`."
- What the read showed: [PDI]
  - `sys_idIN<the 8 ids of 4.7.4>` returns 0 rows on each of `sys_metadata`, `sys_ux_macroponent`, `sys_ux_lib_component`, `sys_uib_template`, `sys_uib_template_type`, `sys_uib_template_category`, `sys_ux_template_type`, `sys_ux_children_layout`, `sys_ux_children`, `sys_ux_layout_bounds`, `sys_ux_style`, `sys_ux_screen_type`. `sys_update_xml` `nameLIKE<id>`: 0 rows. (`sys_uib_template` has 24 rows; they are page templates. `sys_ux_children_layout` has 8 rows; they are the old "2 Up" layouts.)
  - `sys_script_include` `scriptLIKE5832fd4d…`: 1 row, `sn_uibtk_api.ComponentBuilderMetadata` (`d6254a8e53231210526a657920e5e6d3`): `RESPONSIVE_DEFAULT_CONTAINER_LAYOUT: {'default': {type:'flex', root:null, children:null, rules:null, styles:{'flex-direction':'column'}, items:[], templateId:'5832fd4d53c31010e6bcddeeff7b12db'}, version:'3.1.0'}`.
  - `sys_ux_lib_asset` `contentLIKE5832fd4d…`: 11 rows = 6 code assets and 5 source maps: `@servicenow/sn-builder-core/index`, `@devsnc/sn-uibtk-create-page/index`, `sn-lp-editor/index`, `@devsnc/library-uibtk-macroponent/index`, `sn-ui-builder/index`, `@devsnc/sn-uibtk-element-navigator/index`.
  - In `@devsnc/sn-uibtk-element-navigator/index` (`f8d11d0a172d3f2ee176b4ec2de1960b`) and in `sn-lp-editor/index` (`88864bfab0875d85e01c5ba8278bf407`): `Xe="28bde4cd53431010e6bcddeeff7b12cc", $e="5832fd4d53c31010e6bcddeeff7b12db", … Je={"slotted-component":$e, page:Xe, fallback:Xe}` and `{DEFAULT_PAGE_TEMPLATE_ID:{default:{…templateId:Xe}}, DEFAULT_CONTAINER_TEMPLATE_ID:{…templateId:$e…}}`.
  - The other six ids (`b09f4676…`, `1afa9dc1…`, `f5ff4676…`, `8374fc81…`, `1fcf8276…`, `7579b581…`): 0 rows in `sys_ux_lib_asset` by `contentLIKE`.
- settled: yes. No table holds a layout template. The two ids in use are constants in UI Builder code: `5832fd4d…` is the container ("slotted-component") default and `28bde4cd…` is the page default. The other six ids are not on this instance at all.

### U-0175
- Statement in the monograph: `ch04-macroponent.md`, 4.9.1 "Entry keys": "None of those pages declares `parFilters`. … We do not know which record defines `parFilters`."
- What the read showed: [PDI]
  - `sys_ux_macroponent` `propsLIKEparFilters`: 20 rows. On 13 of them the prop `filterConfigurations` has `"readOnly":true,"defaultValue":"@state.parFilters"`: `sn-par-visualization-base` (`54d57ebc7ae98192fa8b41659e0753ab`), Data Visualization (`67cf18a377c70010cb834a2a6910619a`), Filter (`226449101138d0dff1abe0e1566c8b2a`), Filter Group (`ba8b5fa922351c2027c524c91a134bf2` and `2e54442903c89dccf5df39f9cb4a5885`), `now-vis-timeseries-wrapper`, Saved data visualization, Calendar Report, Indicator scorecard, List (`7ff373544303121093711347efb8f23c`), Compatibility Mode Widget, Usage Insights Funnel, Process Mining - Map.
  - `compositionLIKEparFilters`: 148 rows. 124 of them do not have the name in `state_properties`; in those rows 508 nodes carry `{"type":"STATE_BINDING","binding":{"address":["parFilters"]}}` on `filterConfigurations`. 23 rows do declare it, for example "Overview" (`199138c70b91301021fd092db4673a08`): `{"name":"parFilters","fieldType":"json","valueType":"json","initialValue":{"type":"JSON_LITERAL","value":[]}}`.
  - `sys_uib_toolbox_component` `component_configLIKEparFilters`: 0 rows.
- settled: yes. The name is defined by the default value `@state.parFilters` of the read-only prop `filterConfigurations` on the component macroponent. UI Builder writes that default as a state binding. A page declares the state `parFilters` itself only when it wants to hold filters (23 rows do).

### U-0182
- Statement in the monograph: `ch04-macroponent.md`, 4.12.6 "ext_controller_dep": "We have one pair as evidence for the match between `name` and the `dependencies` key."
- What the read showed: [PDI]
  - `sys_ux_macroponent` with a filled `ext_controller_dep`: 18 rows, 20 entries (`ui_controller` 10, `bundle` 6, `modeless_dialog_bundle` 1, `controller` 1). Entry keys: `controllerSysId`, `name`, `label`, `eventMappings` (3 entries have no `eventMappings`).
  - `sys_ux_macroponent` `dataLIKE"dependencies"`: 806 rows, 2,313 data entries with the key, 64 of them not empty.
  - A data entry of `type` `CONTROLLER` has `definition.id` = a `sys_ux_controller.sys_id`; `sys_ux_controller.controller_macroponent` gives the macroponent with `ext_controller_dep`.
  - For the 64 entries: 69 of 70 `dependencies` keys are equal to a `name` in that `ext_controller_dep`. In 53 cases the value is the `elementId` of a data entry in the same row whose `definition.id` equals `controllerSysId`. In the other 16 (all "Playbook Custom Layout", key `record`, value `form`) the target is not in the same row's `data` (the rows are bundles).
  - Examples: "Record Page" needs `gform` and 19 pages have `{"gform":"record"}`; "Map Search Filter" needs `getMapDataController` and `coeNodeMapController` and "DEMO Cascade delete" (`307f08aeffa23210733fffffffffffca`) has `{"coeNodeMapController":"unified_map_1","getMapDataController":"get_map_data_1"}`.
  - One key does not match: `unifiedMapTimeline` on one "Map Search Filter" entry.
- settled: yes.

### U-0185
- Statement in the monograph: `ch04-macroponent.md`, 4.13.2: "No file in our evidence has an entry with `"inherited": true`. [GH] [SHARE]"
- What the read showed: `sys_ux_macroponent` `propsLIKE"inherited" : true` (and the two other spacings): 1 row, "Data Manager Policies" (`36c810d953943110fdadddeeff7b128e`), `category` `ui_controller`, `extends` empty. 2 of its 4 props have `"inherited": true`: `selectedTabIndex` and `subSelectedTabIndex`. The other two (`isVisible`, `refreshRequested`) have no `inherited` key. [PDI]
- settled: yes. The value `true` exists on the instance, on one controller macroponent and not on a page. The statement about the files stays true.

### U-0191
- Statement in the monograph: `ch04-macroponent.md`, 4.15.2 and 4.18: "A UI Builder assistant rule expects a key that the node lacks. Which key is not known."
- What the read showed: settled already by `tests/uibt/UIBT-102/result.md` (the console named rule `b9411a0efff82210763dffffffffff70`). My read agrees: `sys_ux_macroponent_rule` `b9411a0efff82210763dffffffffff70` "Remove orphaned page event handlers", `target_type` `composition`, `target_id` empty, `test_script` starts `const em = api.ruleElement.eventMappings; em.forEach((event) => {`. Of the 14 scripted rules it is the only one that reads a node key with no guard on a plain component node. [PDI]
- settled: yes. The key is `eventMappings` (an array, it may be empty).

### U-0194
- Statement in the monograph: `ch04-macroponent.md`, 4.16.6: "Step 6 names the script target only. We did not read the script body."
- What the read showed: `sys_ux_macroponent` `state_propertiesLIKEhideAISpecialist`: 1 row, "Service desk manager landing page SNC" (`83a322289cd37ad0f877a29a1627c841`). `sys_ux_client_script` for that macroponent: 1 row, "Load AI specialist viewport" (`ad33b3252b3f3210245ffe886e91bfb3`). Body: [PDI]
  ```js
  async function handler({api, event, helpers, imports}) {
      var hasAdminOrSDMRole = await helpers.hasRole('sn_sow_itsm_common.sn_service_desk_manager');
      var isAISpecialistEnabled = api.data.ai_specialist_enabled?.output?.isAISpecialistEnabled;
      if (isAISpecialistEnabled && hasAdminOrSDMRole) {
          api.setState("hideAISpecialist", false);
          api.emit('MACROPONENT_VIEWPORT_LOAD_REQUESTED', {viewportElementId: 'viewport_1', route: 'ai-worker'});
      }
  }
  ```
  The page calls it from the `data` entry with the label "… enabled": event `sn_uxf.DATA_FETCH_SUCCEEDED`, target `clientScript.sysId` = that script.
- settled: yes.

### U-0217
- Statement in the monograph: `ch05-data.md`, 5.4.6: "For "Record Watcher" the stored input keys are `table`, `filterConditions` and `subscribe`. We did not trace where the builder reads those inputs from. The macroponent is the likely place."
- What the read showed: `sys_ux_data_broker_proxy` `bba46ec077223010f5025df90f5a9920` ("Record Watcher"): no `props` value; `macroponent` = `29e2794f8a83b8d100ad48cae37c62e9`. That macroponent, "Component Data Broker for Record Watcher", `category` `client_state_data_broker`: `props` = `table` (`table_name`, mandatory), `filterConditions` (`condition_string`, mandatory), `subscribe` (`boolean`, mandatory), `subscription` (`json`); `root_component_config` maps each to `@context/<name>`. "Glide Form" (`dc6e87a5232200100e4bc50947bf654b`) points to "Component Data Broker for Form" (`d8df214579298b9e2b995730cb53b9e3`) with 34 props, among them `table`, `sysId`, `view`, `query`, `forcedViewName`. [PDI]
- settled: partly. The macroponent declares exactly the stored input names. That the editor reads its input list from there was not watched in the editor.

### U-0225
- Statement in the monograph: `ch05-data.md`, 5.6.13: "One speaker names four kinds: indicator, metric-based, table and multi. We could not confirm the exact names."
- What the read showed: `sys_ux_data_broker`, scope "Data visualizations", class `sys_ux_data_broker_rest`, all `private=false`: [PDI]
  - "Data Visualization API for indicator data source" (`86e725d4533201104096ddeeff7b123e`)
  - "Data Visualization API for metricbase data source" (`439fdefdb7720110409691c6fe11a9af`)
  - "Data Visualization API for table data source" (`1a44737f532201104096ddeeff7b12f5`)
  - "Data Visualization API for multiple data visualizations" (`6a4e951543d012105fefe6432bb8f2b2`)
- settled: yes. The second kind is "metricbase", not "metric-based".

### U-0279
- Statement in the monograph: `ch06-scripts-events.md`, 6.19.8: "The script imports the include `global.mergePARFilters`. The script body is not in the sources."
- What the read showed: `sys_ux_client_script_include` `8f0ec3492c5f441781f1f44f36351242`, `api_name` `global.mergePARFilters`, `access` `public`, `script_api_version` `2.0.0`, 13,788 characters. Shape: `function include({imports}) { … mergePARFilters.v2 = mergePARFiltersV2; return mergePARFilters; }`. Inner functions: `isFilterConfigurationInvalid`, `hasSameApplyToArray`, `mergePARFilters(oldFilters, newFilters)`, `getTableAndFields`, `getDynamicRangeEncodedQuery`, `getValueFilterEncodedQuery`, `getDateFilterEncodedQuery`, `getEncodedQueries(parFilters)`, `mergePARFiltersV2(oldFilters, newFilters)` which returns `{parFilters, encodedQueries}`. `encodedQueries` is one encoded query per table, for example `{incident: 'assigned_toIN…^stateIN1,2'}`. Filter `type` values handled: `choice`, `reference`, `boolean`, `date`, `query`. A page script that uses it (`070f0b34372d42105408edd734924b8f`): `const mergePARFiltersV2 = imports["global.mergePARFilters"]().v2; … api.setState("parFilters", ({currentValue}) => mergePARFiltersV2(currentValue, appliedFilters).parFilters);`. 59 client scripts on the instance mention `parFilters`. [PDI]
- settled: yes. (The body of the video's own script "Apply PAR filters" is still not a source; the instance script above shows the same pattern.)

### U-0289
- Statement in the monograph: `ch07-components.md`, 7.2.11: "Only 15 join rows exist for 471 toolbox rows. … The notes do not show where UI Builder stores the category of a base component such as Button."
- What the read showed: [PDI]
  - `sys_uib_search_facet_item_m2m_element`: 16 rows now (9 for `sys_uib_toolbox_component`: Controls 3, Content 3, Playbook 2, Others 1; 7 for `sys_ux_app_route`, one of them the test route "UIBM S03 Rec"). `sys_uib_toolbox_component`: 473 rows now.
  - Toolbox row Button (`c4f2f93e15bbedcfdefeae2c406e0e7b`): `group` empty, `group_category` empty, `group_icon` empty; no join row. Its macroponent (`d37ce8abca89d02905fed903c8e34d8e`): `category` `primitives`, `associated_types` = Core (`d8899a0473000010f7353c78caf6a750`).
  - Over all 473 rows: `group` is filled on 20 (all "Data visualization"), `group_category` on 21 ("Time series" 6, "Bars" 3, "Scores" 3, …).
  - The dictionary of `sys_uib_toolbox_component` has no other category field (fields: `label`, `description`, `icon`, `image_icon`, `macroponent`, `group`, `group_category`, `group_icon`, `order`, `internal_component`, `component_config`, `config_layout`, `scripted_config_policy`, `external_configuration_sources`, `required_translations`).
  - The server reads the join table only: `sn_uibtk_api.SearchFacetItemMappings` (`1c555f3395ec9610f87700a1c02fb29a`), `getSearchFacetsByTargetId(targetId)` queries `target_id=<id>`.
  - `sys_ux_lib_asset` `contentLIKEsn_uibtk_api.categories^category=component`: 0 rows.
- settled: partly. On this instance no record stores a category for Button. The read does not show whether the editor then shows Button under a category at all; open the component picker with the category filter to see it.

### U-0290
- Statement in the monograph: `ch07-components.md`, 7.2.12: "By its name, the type "Chrome Header Schema" describes the JSON of the page property `chrome_header`. The notes hold only the start of its schema, so this link is not confirmed."
- What the read showed: `sys_ux_type` `8826737653221010fd91ddeeff7b1212` (`sn_canvas_chrome.chromeHeaderSchema`), `schema` 13,740 characters: `"$schema":"http://json-schema.org/draft-06/schema#"`, `"title":"chrome_header"`, `"description":"Chrome Header Page Property Schema"`, `additionalProperties:false`, `required:["privatePage","publicPage"]`. `definitions`: `privatePage` (required `notificationsEnabled`, `searchEnabled`, `userPrefsEnabled`, `globalTools`, `contextualConfigurationItems`), `publicPage` (required `actionButtons`), `publicPageActionButton`, `contextualConfigurationItems`, `globalTools`, `primaryItem`, `secondaryItem`, `itemValue`, `navItem`, `routePayload`, `modalPayload`, `actionButtonValue`. Check against data: the first 100 rows of `sys_ux_page_property` `name=chrome_header` (more exist) all are `type` `json` with exactly the top keys `privatePage` and `publicPage`. 93 of the 100 have one key in `privatePage` that the schema does not list: `currentScreenLinkConfiguration`. [PDI]
- settled: yes. The schema names the page property in its own title. It is older than the stored values (one extra key).

### U-0291
- Statement in the monograph: `ch07-components.md`, 7.2.12: "The `$ref` in the sample schema starts with `now#/sn_nxui`. It looks like a pointer to a `sys_ux_type` row by its `api_name`."
- What the read showed: `sys_ux_interface`, 18 rows; only 3 have a `schema` value, and 2 of them use `$ref`: `sn_nxui_framework.list` (`now#/sn_nxui_framework/query`, `now#/sn_nxui_framework/table`) and `sn_nxui_framework.record` (`now#/sn_nxui_framework/sys-id`, `now#/sn_nxui_framework/table`). `sys_ux_type` has the rows `sn_nxui_framework.query`, `sn_nxui_framework.table`, `sn_nxui_framework.sys-id` (and `sn_canvas_chrome.chromeHeaderSchema`). `from_type` is filled only on `sn_canvas_chrome.chromeHeader` (`2476377653221010fd91ddeeff7b12ed`) and points to `8826737653221010fd91ddeeff7b1212`. [PDI]
- settled: yes. Every `$ref` on the instance is `now#/<scope>/<name>` and matches the type row `<scope>.<name>`. The code that resolves it was not read.

### U-0292
- Statement in the monograph: `ch07-components.md`, 7.2.12: "The `config_macroponent` names of these eight rows start with `sn-uibtk-events-pane-`. So these rows likely supply the special editors in the Events tab."
- What the read showed: `sys_uib_config_component`, 14 rows; 8 have a `config_macroponent` named `sn-uibtk-events-pane-…`. `sys_ux_event` `propsLIKEinterfaceApiName`: 1,604 rows. A prop entry of a handler event carries `"interfaceApiName":"<sys_ux_interface.api_name>"`. Each of the 8 interfaces is used by a handler event: [PDI]

  | `sys_uib_config_component.name` | interface | event that names it | props with the interface |
  |---|---|---|---|
  | Modal Open/Close Event Interface | `global.modal` | `MODAL_SELECTED` "Open or close modal dialog" (`882eed4091382d3a41f1bb3f382ae089`) and 1,367 relay copies | `modalId`, `headerLabel`, `showModal`, `preserveState`, `displayOptions`, … |
  | Open Popover Event Interface | `global.popover` | `MACROPONENT_POPOVER_OPEN_REQUESTED` "Open popover" (`f8988b50c3602110ebed34897940dd57`) | `popoverElementId`, `popoverTargetElementId`, `popoverTriggerElement` |
  | Route Interface Component | `global.route` | `NAV_ITEM_SELECTED` "Link to destination" (`479e5a80536230106d43ddeeff7b1266`) and 2,472 relay copies | `route`, `fields`, `params`, `external`, … |
  | Add Alert Notifications Event Interface | `sn_uibtk_events_pa.addNotifications` | `NOW_UXF_PAGE#ADD_NOTIFICATIONS` "Add alert notifications" (`49fe7d575f983bb3f8eea3fa8d40694c`) | `items` |
  | Set focus on selected item | `sn_uibtk_events_pa.focus_management` | `MACROPONENT_FOCUS_ELEMENT_REQUESTED` "Set focus on" (`e94be7ee9fc4121064726021580a1c36`) | `elementId` |
  | Modeless dialog open Event Interface | `sn_uibtk_events_pa.modelessDialog` | `UXF#OPEN_DIALOG` (`8b2a1e1077747110c9d933c1fa5a990c`), `UXF#UPDATE_DIALOG` (`faaa5be977743110c9d933c1fa5a990f`) | `compositionId`, `instanceId`, `payload`, `isDirty` |
  | Update Client State Parameter | `sn_uibtk_events_pa.updateClientStateParameter` | `MACROPONENT_STATE_UPDATE_REQUESTED` "Set client state parameter" (`32408b42ff7a10109046e490703bf176`) | `propName`, `value` |
  | Open viewport event interface | `sn_uibtk_events_pa.viewport` | `MACROPONENT_VIEWPORT_LOAD_REQUESTED` "Viewport load request" (`f49aa75023071010b1e3c50947bf65de`) | `viewportElementId` |

  The field `sys_ux_event.interfaces` (a list of `sys_ux_interface`) holds `[]` on the 300 rows read; the link is in `props`, not in that field.
- settled: yes, by the records. The Events tab was not opened.

### U-0300
- Statement in the monograph: `ch07-components.md`, 7.4.12: "They use `d24d53f6…` with the properties `dataSources`, `metrics`, `groupBy` and `chartSize`. These four names are not in the Single score `props` list on our instance. They may come from the base macroponent."
- What the read showed: `sys_ux_macroponent` `d24d53f60350de7a652caf3188a46ed2` (Single score): 12 props, `extends` = `54d57ebc7ae98192fa8b41659e0753ab`. That row, `sn-par-visualization-base`: 103 props, among them `dataSources` (json, "Data sources"), `metrics` (json), `groupBy` (json, "Group by"). `chartSize` is not among them. `sys_ux_macroponent` `propsLIKEchartSize`: 0 rows on the whole instance. Instance pages do store `chartSize` on nodes (`compositionLIKEchartSize` returns rows). [PDI]
- settled: partly. Three names come from the base macroponent. `chartSize` is declared in no `props` field; it may be a prop of the web component only. A search of `sys_ux_lib_asset.content` for `chartSize` would show that.

### U-0305
- Statement in the monograph: `ch07-components.md`, "Template IDs": "So the notes do not show which table holds the templates. They may live in the code of UI Builder."
- What the read showed: the same reads as U-0172. No row in 13 tables. `5832fd4d…` and `28bde4cd…` are string constants in 6 UI Builder code assets and in the script include `sn_uibtk_api.ComponentBuilderMetadata`. The other ids of the table (`b09f4676…`, `1afa9dc1…`, `f5ff4676…`, `8374fc81…`) are in no asset. [PDI]
- settled: yes. They live in the code. The ids that only the Share and GitHub files use most likely come from other releases of UI Builder; the instance cannot show that.

### U-0308
- Statement in the monograph: `ch07-components.md`, "The 18 rules": "The two sidebar rules point to "Legacy Contextual sidebar" (`5eaab08d…`). The notes do not show whether the Tabs rules also cover the newer Contextual sidebar. Both use the tag `now-uxf-tab-set`."
- What the read showed: `sys_ux_auto_reflow_rule`, 18 rows. `component` is a reference to `sys_ux_macroponent`; there is no tag field. "Default rule for Tabs" (`566ec3787721211007e85e4aef5a99e0`, 640) and "Default rule for Tabs Compact" (`d47959a67721211007e85e4aef5a99da`, 320) have `component` = `b324da974cef96f2db1d484cfeda4e3e` (Tabs). The two sidebar rules have `component` = `5eaab08d6314088e41409c303674622a`, whose `root_component.tag` is `now-contextual-sidebar`. The newer "Contextual sidebar" is `a2f6b4fc282ec180d06e96c54a359e3d`: `category` `viewport`, `extends` empty, the same `root_component` as Tabs (`6682b49950dc97328a9143cf07e828fb`, tag `now-uxf-tab-set`). No rule has `component` = `a2f6b4fc…`. One engine row exists, "Default Reflow Engine" (active, default). [PDI]
- settled: partly. By reference, no rule covers the newer Contextual sidebar. If the engine matched by tag, the Tabs rules would cover it; the rows cannot show that. Load a page with that sidebar at 640 px and at 320 px to see it.

### U-0346
- Statement in the monograph: `ch08-templates-controllers.md`, 8.7.4: "The sample row gives the modal picker of the handler "Open or close modal dialog" in 8.3.8. The link between the row and that handler is our reading of the names."
- What the read showed: `sys_uib_config_component` `76fa25281c302110f8770b525cf99fc7` "Modal Open/Close Event Interface": `applicable_interface` = `dc3b29281c302110f8770b525cf99f39` (`global.modal`), `config_macroponent` = `4aedb436b105a32d70f57506dc9f1446` (`sn-uibtk-events-pane-modal-picker-config`), scope Global. `sys_ux_event` `882eed4091382d3a41f1bb3f382ae089`, `event_name` `MODAL_SELECTED`, `label` "Open or close modal dialog": its `props` entries (`modalId`, `headerLabel`, `showModal`, `preserveState`, `displayOptions`) each carry `"interfaceApiName":"global.modal"`. Scopes of the 14 rows: `@devsnc/sn-uibtk-events-pane` 5, Global 3, Data visualizations 2, Usage Insights Funnel 2, and 2 others. [PDI]
- settled: yes. The link is a stored value (`interfaceApiName`), not only a reading of the names.

### U-0347
- Statement in the monograph: `ch08-templates-controllers.md`, 8.7.4: "A macroponent lists the interfaces that it implements in `sys_ux_macroponent.interfaces`. … We did not check which controllers or presets fill that field."
- What the read showed: `sys_ux_macroponent` `interfacesISNOTEMPTY`: 0 rows. `sys_documentation` for the field: label "Interfaces", hint "Interfaces implemented by this macroponent". [PDI]
- settled: yes. No macroponent on the instance fills the field, so no controller and no preset does. The working link from a property to an interface is `interfaceApiName` inside `props` (see U-0292).

### U-0350
- Statement in the monograph: `ch08-templates-controllers.md`, 8.8.2: "Each value has an `id` and an `inputs` object. … We did not decode the rest of a step, such as how one step names the next."
- What the read showed: `sys_ui_interaction`, 13 rows (2 are empty test rows with the prefix UIBM), 43 steps in the 11 others. Every step has the keys `id`, `label`, `inputs`, `stepDefinition`, `nextSteps`; 4 steps (all in "Assign to me", `132a6227ff0103102072ffffffffff8d`) also have `nextStepsOrder`. [PDI]
  - `stepDefinition`: the sys_id of a `sys_ui_interaction_step_definition` row. The row field `step_definitions` lists the ones in use.
  - `nextSteps`: an object. Each key is an outcome of the step; each value is a list of step ids to run. Examples: `{"success":["add_alert_notification_1","refresh_list_1"]}`, `{"else":["navigate_to_record_2"],"if":["form_1"]}`, `{"failure":["demo_close_record_modal_1"],"success":["save_2"]}`, `{"SN_USER_INPUT#PRIMARY_BUTTON_CLICKED":["server_script_1"]}`, `{"MODELESS_FORM#SECONDARY_BUTTON_CLICKED":["navigate_to_record_1"]}`, `{"redirect":["if_else_1"]}`. An end step has `{}`.
  - `nextStepsOrder`: a JSON string with the order of the outcome keys, for example `"[\"if\",\"else\"]"`.
  - `sys_ui_interaction.on_start`: the ids of the first steps, comma separated, for example `if_else_1` or `set_field_value_1,validate_1`.
  - `sys_ui_interaction.type` is a reference (three values in use: `2b618365…`, `7b91c765…`, `3d914765…`, which fit Generic, List and Form in the chapter's table).
- settled: yes.

### U-0352
- Statement in the monograph: `ch08-templates-controllers.md`, 8.8.3: "The field is empty on all 65 Service Operations Workspace pages that we sampled. Whether this field holds UI interaction links is not known."
- What the read showed: `sys_ux_macroponent` `interactionsISNOTEMPTY`: 0 rows, over the whole table and not only the 65 pages. `sys_documentation`: label "Interactions", hint "JSON Array, describing interactive and automated behavior for this Macroponent". Where a page does call a UI interaction, `notes/instance/sweep-results-S2-handlers.md` shows the stored form: an event-mapping target of type `INTERACTION` with `interaction.sysId` = `sys_ui_interaction.sys_id`. [PDI]
- settled: partly. On this instance the field holds nothing, so it is not where UI interaction links are stored. What the field is for cannot be read from an empty column.

## Monograph statements proven wrong

1. `ch02-architecture.md`, 2.3.3: "No record says that the component uses an iframe." A record does speak about it: `sys_ux_lib_asset` `polaris-app-shell/index`. And the detail is different from what the paragraph suggests: `sn-legacy-screen` renders nothing (`view:()=>null`); the app shell creates the iframe `gsft_main`.
2. `ch04-macroponent.md`, 4.1.2: the module title is "UX Page Definitions" (plural), not "UX Page Definition". No module "Macroponent Definitions" exists on this release.
3. `ch04-macroponent.md`, 4.9.1: "We do not know which record defines `parFilters`" can be replaced: the default `@state.parFilters` of the prop `filterConfigurations` on 13 component macroponents. Also, "None of those pages declares `parFilters`" does not hold for the instance: 23 of the 148 rows that hold the name in `composition` declare it.
4. `ch07-components.md`, 7.2.11: the counts have moved: 16 join rows and 473 toolbox rows (test records were added since).
5. `ch07-components.md`, 7.4.12: "They may come from the base macroponent" is right for `dataSources`, `metrics`, `groupBy` and wrong for `chartSize`.
6. `ch08-templates-controllers.md`, 8.8.2: "Each value has an `id` and an `inputs` object" is not complete: a step also has `label`, `stepDefinition` and `nextSteps`.
7. `ch05-data.md`, 5.6.13: the kind is "metricbase", not "metric-based".
8. `ch04-macroponent.md`, 4.13.2: `"inherited": true` does exist, on one instance row (not in the files).

## Monograph statements confirmed

1. `ch02-architecture.md`, 2.3.3: the "Classic" page has one prop `target` and one node `legacy_screen_1` on `sn-legacy-screen` with the prop `src`.
2. `ch02-architecture.md`, 2.19: 38 rows in `sys_ux_libuxf_endpoint`; label "Embeddables Endpoint".
3. `ch03-experience-tables.md`, "Stable platform sys_ids": `b9eb8a1b873303002941b53046cb1234` is `ux_route`; its table is `sys_security_type`.
4. `ch04-macroponent.md`, 4.1.3: the field list and the scope of `sys_ux_macroponent_rule`.
5. `ch04-macroponent.md`, 4.4.1: the node/row counts 20/10, 10/5, 10/5, 10/5 and 7/5 for the five keys.
6. `ch04-macroponent.md`, 4.4.14: the counts 14/2, 2/2 and 4/4 of the three scratchPad forms.
7. `ch04-macroponent.md`, 4.7.4 and `ch07-components.md` "Template IDs": no table holds the template ids; "They may live in the code of UI Builder" is true.
8. `ch04-macroponent.md`, 4.12.6: `ext_controller_dep[].name` is the key of `data[].dependencies` (69 of 70 keys).
9. `ch04-macroponent.md`, 4.15.2: the editor error comes from a UI Builder assistant rule that needs a node key (`eventMappings`).
10. `ch04-macroponent.md`, 4.16.6, step 6: a client script sets `hideAISpecialist` after `ai_specialist_enabled` loads.
11. `ch05-data.md`, 5.4.6: the macroponent of the proxy broker holds the inputs `table`, `filterConditions`, `subscribe`.
12. `ch06-scripts-events.md`, 6.19.8: the include `global.mergePARFilters` exists and sets `parFilters` through `api.setState`.
13. `ch07-components.md`, 7.2.12: "Chrome Header Schema" describes `chrome_header`; `$ref` points to `sys_ux_type` by `api_name`; the eight `sn-uibtk-events-pane-` rows are the editors of handler events.
14. `ch07-components.md`, "The 18 rules": 18 rows; the two sidebar rules point to `5eaab08d…`.
15. `ch08-templates-controllers.md`, 8.7.4: the modal picker row belongs to the handler "Open or close modal dialog"; the help text of `interfaces`.
16. `ch08-templates-controllers.md`, 8.8.3: `sys_ux_macroponent.interactions` is empty (on every row).

## Still open after this case (need the browser)

- U-0083: does a normal page load use the `sys_ux_libuxf_endpoint` list.
- U-0066: where `gsft_main` sits in the DOM relative to `sn-legacy-screen`.
- U-0156: what `hideDelete`, `hideAddButtons` and `simpleMode` change in the editor.
- U-0289: whether the component picker shows a category for Button.
- U-0308: whether the Tabs reflow rules act on the newer Contextual sidebar.
- U-0300: where `chartSize` is declared.
