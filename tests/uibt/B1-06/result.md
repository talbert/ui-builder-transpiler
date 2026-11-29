# B1-06 Toolbox sweep: result (2026-11-28, about 14:20 to 15:15 Denver)

Status: **PASS** (builder sweep complete). Instance dev435256, user admin, UI Builder 30.1.12 (toolbox element version 30.2.7), Global scope.

## What was done

1. Read the full toolbox from the tables with now-sdk (`-a pdi`): 473 rows of `sys_uib_toolbox_component`, the 471 `sys_ux_macroponent` definitions they point to, 1,679 `sys_ux_event` rows and 226 `sys_scope` rows. Files: `reads/toolbox-all.json`, `reads/macroponent-defs.json`, `reads/ux-events.json`, `reads/scopes.json`.
2. Made the empty experience "UIBM S06 Toolbox" (path `uibm-s06`) with the Table API from the rows of "UIBM Gen C": 12 routes `p01` to `p12`, each with an empty page. Script: `build-browser.js`. Ids: `ids.json`. This is the only Table API write.
3. In the editor, read the toolbox list that the editor shows (tab Components, list view): 271 items in 10 categories = 196 different entries (193 table rows plus the 3 built-in elements Viewport, Conditional renderer, Repeater). File: `toolbox-editor-order.json`.
4. Added all 196 entries, in toolbox order, 17 for each page, then Save for each page. Then added the 10 layouts of the tab Layouts to `p12` and saved again. Read each page row after each Save (`reads/pNN-saveN.json`).
5. Built the catalogue: `catalog.json` (486 objects) and `catalog.md`, with `build_catalog.py`.

How the adds were made: the first component (Activity Stream) by real mouse clicks (tree "Add content", the item, "Add"). All others by a small script that calls `.click()` on the same three editor buttons (tree "Add content", toolbox item, "Add") and on "Save". The editor's own code made every node. No page content was written by the Table API. Each page was opened by its editor URL.

## Coverage

| Group | Count | State |
|---|---|---|
| Toolbox entries shown by the editor (tab Components) | 196 | 196 added and saved, 196 nodes read back (**builder-written**) |
| Layouts (tab Layouts) | 10 | 10 added and saved (**builder-written**) |
| `sys_uib_toolbox_component` rows that the editor toolbox does not show | 280 | **from definition, not builder-written** (241 have `internal_component` = true; 39 do not: the 20 data visualization types of the group, 6 modals, popover, modeless dialogs, 6 data broker rows, Container, Grid Container, Stylized Container and others) |
| Failed | 0 | One add (EF Error Code And Errors List) did not land on `p10`; it was added again on `p12`. |
| Skipped | 0 | The overlay roots (Modals, Modeless dialogs, Popovers) are test B1-08, not this test. |

Events and mandatory marks: not read from the Events tab for each of the 196. Instead: (a) the catalogue takes them from `sys_ux_macroponent.dispatched_events` and `.props[].mandatory` of the definition; (b) the editor's own model of the component (the object the toolbox item holds, with `dispatchedEvents` and `properties`) was compared for the 37 components that the editor had loaded on `p12`: 35 equal in event count, event ids, property count and mandatory property names; 2 differ, and only because the definition lists event sys_ids that have no `sys_ux_event` row; (c) the Events tab picker ("Select a trigger event") of one of these (EF Error Code And Errors List) showed 6 events = the 6 of the model. The mandatory mark was not checked by eye in the Configure panel.

## What the builder writes (facts) [TEST]

- **Node keys.** 153 of 197 single nodes have exactly 9 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `isHidden`, `preset`, `propertyValues`, `slot`, `styles`. 28 have 8 keys (no `preset`; these components have no preset). Button bare, Collapse, Card Base Container and Repeater add `overrides` (a child or slot content was made with them); Contextual sidebar and Tabs add `overrides`, `extensionPoints` and `items` (one tab `untitled_tab_1`); column layouts add `overrides` and `scratchPad`; Conditional renderer adds `conditionals`. Viewport has the plain 9 keys. Slots that the tree shows with "Add content" (for example `label-inline` of Checkbox) write nothing while they are empty. No plain node has `isHero`, `isNonDestructive`, `extensionPoints` or `items`.
- Constant values: `eventMappings` = `[]`, `isHidden` = `{"type":"JSON_LITERAL","value":null}`, `slot` = `null`, `preset` = `null`, `styles` = `null` (181 nodes; containers get an object).
- **`definition`** = `{"id": <sys_ux_macroponent sys_id>, "type": "MACROPONENT"}`. Built-in elements: `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, `{"id":"CONDITIONAL","type":"CONDITIONAL"}`, `{"id":"REPEATER","type":"REPEATER"}`.
- **`elementId`** = the toolbox label in lower case, each character that is not a letter or digit replaced by `_`, plus `_<n>`: "Now Trigger - Create" gives `now_trigger___create_1`, "Analytics Q&A" gives `analytics_q_a_1`, "Email composer (mini)" gives `email_composer__mini__1`. `elementLabel` = label plus " 1".
- **`propertyValues`**: the builder writes EVERY property of `sys_ux_macroponent.props`, not only changed ones (178 of 184 plain nodes: key set equal to the definition). Value form: `{"type":"JSON_LITERAL","value":<defaultValue>}` (1,694 of 1,886 literals equal the default; the rest are JSON-text defaults that the builder parsed to an object, or values a component sets itself). A translatable property is `{"type":"TRANSLATION_LITERAL","value":{"code":"global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>","comment":"","message":<default>}}`. JSON defaults that hold translatable text become `MAP_CONTAINER` / `LIST_CONTAINER`. A few defaults are bindings (`CONTEXT_BINDING` to `app.appId`, `session.user`) or `CLIENT_RESPONSIVE_QUERY` (Resizable panes `singleColumn`).
- Exceptions: a component whose definition has `extends` also gets the properties of the parent (Single score: 115 keys, 12 own; Catalog Item 22 / 15). Contextual sidebar and Tabs get one extra key `activeRoute`. Activity Stream Compose got 0 of 44; Now Trigger, Analytics Q&A, Skeleton Loader have no properties.
- **Bundles** (9 entries: Form, Record list, 6 Playbook layouts, Activity stream compose with modeless dialog): the page field `bundles` gets `{"definitionId": <bundle macroponent sys_id>, "instanceId": "_1", "name": "<label> 1", "useByReference": false}`. Each node of the bundle has `bundleLink` `{bundleInstanceId, elementType: "root" | "member", originalElementId}`. The controllers go to `data` with `bundleLinks` (a list). Overlay members (Modal Container viewport, Reference Info Popover, a modeless dialog Repeater) are composition nodes that are not in the page layout items.
- Form, Playbook Stacked Vertical and Activity stream compose opened the dialog "Select configuration for ...". With the preselected option and **Done**, the builder added 11 page `props`, set `sys_ux_app_route.fields` = `table,sysId` and `optional_parameters` = `query,views,activityLogs,extraParams,fields,screen,selectedTabIndex,userPrefs,sysparmView`, and filled the test values. On `p08` the dialog was closed with Escape: the bundle and its Form Controller were still added, but no URL parameter.
- **Layouts**: the 8 column layouts are a Container (`d356d14b6e293a3020a244b63d278d8f`) `column_layout_<n>` with `scratchPad.uib.layout.columnSection` and child Containers with random ids like `__<random>__column_1`; grid columns in `overrides.layout.default.styles["grid-template-columns"]` (`50fr 50fr`, `20fr 80fr`, `33.33fr ...`, `16.66fr ...`). They write only `hideEmptyStateUi` and `slotWrapperBehavior`. Flexbox (`container_1`) and Grid (`grid_container_1`) write all 7 Container properties and have no `scratchPad`.
- Page layout items are `{"element_id": "<id>"}` only. Every Save inserted one `sys_uib_screen_test_values` row with `macroponent` set (12 rows).
- **Events**: the editor lists the events of `dispatched_events` that have a `sys_ux_event` row. 25 of 1,781 references in the 471 definitions point to no row.
- Editor behaviour: the toolbox opens on **Layouts** every time, also for a page with content. After the first add on a freshly loaded page the preset picker opens by itself. A notice "New breakpoint added" showed one time on `p02` (not explained; `layout.queries` still has only `custom_ff_1`). The toolbox loads the full definition of a component (properties, events) only when the page uses it.

## Files

- `catalog.json`, `catalog.md`: the product. Key `source` = "builder-written" or "from definition, not builder-written". The last kind carries `predicted_default_property_values` (made by rule, marked as predicted).
- `toolbox-editor-order.json`: what the editor shows, in order, with categories and page.
- `reads/pNN-saveN.json`: the page rows after each Save (fixtures). `reads/routes-after.json`.
- `reads/editor-model-sample.txt`: the editor model check. `monograph-compare.txt`: rows F-EDT-180 to F-EDT-259 against the catalogue.
- `build-browser.js`, `ids.json`, `readpage.sh`, `build_catalog.py`.

## Records created

- Table API (script): `sys_ux_app_config` 990ad6859a012e922455c45058e686a9 "UIBM S06 Toolbox"; `sys_ux_page_registry` 40d4f1c55d84c48a97fe41b54031fc61 (path `uibm-s06`); the page property rows copied from "UIBM Gen C"; for each of `p01` to `p12` one `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` (ids in `ids.json`), all named "UIBM S06 pNN".
- By UI Builder on Save: the 12 page rows and 3 route rows changed; 12 new `sys_uib_screen_test_values` rows. No client script row. No record without the "UIBM" prefix was changed or deleted.
