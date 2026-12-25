# Chapter 7. Components, layouts and styles

A page in UI Builder is a tree of components. This chapter describes the records behind a component. It lists the out-of-box components by family. It then describes layouts, styles, visibility, presets, repeaters, viewports and overlays.

The chapter uses these terms.

- A **custom element** is an HTML tag that a browser script defines, such as `now-button`.
- A **macroponent** is a row of `sys_ux_macroponent`. It describes one unit of user interface as data.
- A **component** is a macroponent that a page can place. Most components wrap one custom element.
- A **property** is a named input of a component.
- A **slot** is a named place in a component where a page can put other components.
- An **event** is a named message that a component sends when something happens.
- The **toolbox** is the UI Builder dialog that lists the components a builder can add.
- A **composition node** is one JSON object in `sys_ux_macroponent.composition`. It places one component on a page.
- An **overlay** is a modal, a modeless dialog or a popover. It floats above the page body.

Chapter 4 describes every field of `sys_ux_macroponent`. This chapter repeats only the parts that a component needs.

## 7.1 The editor view of a component

UI Builder shows three areas. The left area holds the content tree. The centre area is the stage. The right area is the configuration panel. [VID QjHOqdHRybk 41:16] [VID PXdy7tXHAR8 3:39]

The content tree lists the containers and components of the page. One speaker calls it "roughly equivalent to the DOM". [VID QjHOqdHRybk 41:16] The tree has a `Body` node and an `Overlays` node. `Overlays` holds `Modals`, `Modeless dialogs` and `Popovers`. [PDI] The screenshot also shows `Utility panel` and `Dock` nodes on a workspace page. [PDI] Section 7.5.1 shows what the builder writes for these two roots.

The configuration panel has tabs. The tabs are **Configure**, **Styles** and **Events**. [VID QjHOqdHRybk 42:07] [VID jPsoEgePh_I 9:45] Older videos call the first tab **Config**. [VID Akpc0xarW6s 29:54]

![The editor with the content tree, the stage and the Styles tab of the page body](../images/04-editor-overview.jpg)

![The Configure tab of a Heading component, with the preset banner and the Component visibility section](../images/05-component-configure-panel.jpg)

The Configure tab shows the component label and its ID. The ID in the screenshot is `heading_1`. [PDI] This ID is the `elementId` of the composition node. Section 7.3 describes the node.

The stage draws a border around the selected item. One video reports a pink border for a container or layout and a blue border for a component. [VID qzR_Rn-OJ7M 9:57] Another video reports purple for containers and blue for components. [VID PdfKkQXckoU 47:10] The sources disagree on the container colour.

### 7.1.1 Ways to add a component

A builder can add a component in these ways.

| Action | Where | Evidence |
|---|---|---|
| **Add content** (older label **Add component**) | On an empty body or container | [VID iJwIVgBoi8I 2:57] |
| **+** on a selected component, then **Add before** or **Add after** | On the stage | [VID tZa5H3eMhpM 3:00] |
| Right-click, then **Add before**, **Add after** or **Duplicate** | In the content tree | [VID rK7JuNJrLEw 23:32] [VID jK1PO0mlar4 24:45] |
| Drag and drop to move or re-parent | In the content tree | [VID 42ZmioVMfzA 40:20] |

Hosts of the developer program add components through the content tree. They say the tree lets them choose the exact place. [VID XnWAgdbmD6U 38:42] Drag and drop on the stage was not reliable in the videos. [VID V-wu7gaAzuc 76:23] Drag and drop does not work inside a modal in the content tree. [VID EkVXnbJxhko 44:41]

**Duplicate** copies a component with its children, properties, events and styles. The copy stays on the same page. The shortcut is Cmd+D or Ctrl+D. [VID jFENqplU9bE 38:23] [VID jK1PO0mlar4 24:45] No copy and paste between pages exists in the videos. [VID jFENqplU9bE 38:23]

A builder can rename a component in the content tree. A speaker advises it: "any time you can rename the component it's a good thing". [VID Lmdcura6wz4 5:21]

The place of the **+** buttons follows the layout direction. In a column container they sit above and below a component. In a row container they sit at the sides. [VID WgTjvfVlCS8 0:57] A later stage has controls to walk from a selected component up to its container or down to a child. Hover shows a dotted outline. [VID eB1Kr7kp1_4 45:52]

Two bugs appear in the videos. A renamed Button bare left the stage until the builder chose Undo. [VID o_B8bIiOTOU 32:28] Copied components sometimes behaved badly, and the speakers added a new one. [VID foQ2zFjDTQI 48:21]

A builder cannot clone a component to change its code. A speaker says: "We don't expect you to clone a component, and we don't allow you to do so." [VID QjHOqdHRybk 12:40]

### 7.1.2 The toolbox dialog

The toolbox has two tabs in later releases. The tabs are **Layouts** and **Components**. In test B1-06 on UI Builder 30.1.12 the dialog opened on **Layouts** every time. A page with content made no difference. [TEST] One video says that the dialog picks the tab from the context. [VID eB1Kr7kp1_4 43:00]

![The Add content dialog with Layouts selected. Basic holds the column layouts. Advanced holds Flexbox and Grid.](../images/req-ch07-01.jpg)

The toolbox groups components by category. One video shows a category named "Common". [VID xicFF1k6teg 2:05] A later toolbox shows the categories on the left. It shows presets, the owner, a description and documentation links on the right. [VID m8g-rq7ycQs 23:09]

![The Add content dialog with Components selected. It shows the category tick boxes and a grid of Common components.](../images/req-ch07-02.jpg)

Inside a popover the dialog went straight to **Components** in one video. [VID PdfKkQXckoU 48:30] On one instance the toolbox search found nothing. The speaker suggested `cache.do`. [VID tIzhbxppOFU 36:24]

The toolbox highlights components that have a preset for a controller on the page. [VID DRFW2SRc2c8 20:24] A controller is a data resource that feeds several components. Chapter 8 describes controllers.

Speakers give different counts of components. They say "more than 100", "more than 150", "200 plus" and "250 to 300". [VID 9cmCOxE2gaY 10:28] [VID 42ZmioVMfzA 4:20] [VID rK7JuNJrLEw 15:27] [VID BGqsCO4YC9M 41:31] The count depends on the installed plugins. [VID rK7JuNJrLEw 15:27] Section 7.4 gives the count on our instance.

Each property in the configuration panel has an info icon. The icon links to the component documentation. [VID 42ZmioVMfzA 5:05] The developer site lists each component with its properties and events under **Reference > Components**. [VID nJF6zyjL0M0 8:40]

**What the toolbox shows (test B1-06).** Test B1-06 read the toolbox on UI Builder 30.1.12 and added every entry to a page. [TEST]

- The table `sys_uib_toolbox_component` has 473 rows. The tab **Components** shows 196 entries.
- 193 of the 196 entries are table rows. The other 3 are the built-in elements Viewport, Conditional renderer and Repeater.
- The tab **Layouts** shows 10 layouts: 8 column layouts, Flexbox and Grid.
- The toolbox hides 280 rows. 241 of them have `sys_uib_toolbox_component.internal_component` = `true`. Every such row is hidden.
- The other 39 hidden rows are not internal. They are the 20 chart types of the group "Data visualization", 6 modals, the popover, the modeless dialogs, 6 data broker rows, Container, Grid Container, Stylized Container and a few others.
- The editor shows 10 categories: Common 19, Controls 29, Content 63, Indicator 15, Navigation 19, Data viz & analytics 11, List & form 33, Playbook 12, Utilities 29 and Others 41. One entry can be in more than one category.
- A filter "Component bundles" sits below the categories.
- A deployed custom component is under "Others". "UIBM Hello" and "UIBM Hello 2" are there.
- After the first add on a freshly loaded page, the preset picker opens by itself.
- The toolbox loads the full definition of a component only when the page uses it.

Appendix E lists all 486 catalogue entries of this test. Section 7.3.6 gives the rules of the node that the builder writes.

### 7.1.3 The JSON editor for properties

Some properties hold an array or an object. UI Builder edits these with a JSON editor. The editor has three tabs: a form of properties, **Edit JSON** and **Schema**. [VID qFDvGFJDQv8 19:08] The form can add, delete and reorder array items. The editor marks JSON that is not valid. [VID O4mu-BL92Yo 52:59] The **Schema** tab shows the keys that the property accepts. [VID qFDvGFJDQv8 19:08] [VID q08xLu2z-Qc 10:01]

Some properties show a small globe icon. The icon marks a property that can be translated. [VID ak2cGXClaJ0 22:55] Section 7.3.3 shows how the page stores such a value.

## 7.2 The component record model

A component that wraps a custom element needs several records. The diagram shows them.

![Records that define one component and its toolbox entry](../diagrams/ch07-component-records.svg)

The records form three layers.

1. The code layer: `sys_ux_lib_component` with its code in `sys_ux_lib_source_script` or `sys_ux_lib_asset`.
2. The declaration layer: one `sys_ux_macroponent` row, with `sys_ux_event` rows for its events.
3. The builder layer: one `sys_uib_toolbox_component` row.

All of these tables extend `sys_metadata`, except `sys_ux_lib_component_attr`. So an update set captures them as application files. [PDI]

### 7.2.1 `sys_ux_lib_component` (UX Component Definition)

One row stands for one custom element tag. The instance has 1,879 rows in 535 scopes. [PDI] 31 rows have `sys_ux_lib_component.deprecated` set to `true`. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_component.tag` | string(255), mandatory | The custom element tag. The help text says the name must include a hyphen. | `now-button`, `sn-spoke-builder` [PDI] |
| `sys_ux_lib_component.source_script_name` | string(255) | The name of the code bundle. | `sn-spoke-builder` [PDI] |
| `sys_ux_lib_component.source_script` | reference to `sys_ux_lib_source_script` | A direct link to the code row. Most rows leave it empty. | empty [PDI] |
| `sys_ux_lib_component.inner_components` | glide_list of `sys_ux_lib_component` | The other components that this component renders inside itself. | `now-button, now-card, ...` [PDI] |
| `sys_ux_lib_component.deprecated` | boolean, default `false` | Marks an old component. | `false` [PDI] |
| `sys_ux_lib_component.suspend_on_view_change` | boolean, default `false` | Not explained in the notes. [UNSURE] | `false` [PDI] |
| `sys_ux_lib_component.required_sys_props` | string(8000) | System properties that the component reads, one per line. | `com.glide.creator_studio.apptype.selection.disabled` [PDI] |
| `sys_ux_lib_component.required_translation_keys` | string(8000) | Messages that the component needs translated. | `[{"message":"Error"},{"message":"Error: "}]` [PDI] |
| `sys_ux_lib_component.required_user_prefs` | string(8000) | User preferences that the component reads, one per line. | empty [PDI] |
| `sys_ux_lib_component.default_children` | reference to `sys_ux_children` | The default child slot set. Legacy. | empty [PDI] |
| `sys_ux_lib_component.default_layout` | reference to `sys_ux_children_layout` | The default layout. Legacy. | empty [PDI] |
| `sys_ux_lib_component.overrides` | choice | `layout_only` or `children_and_layout`. Legacy. | empty [PDI] |

The table has no `name` or `label` field. The display value is the tag. [SHARE]

Most rows link to their code by name. 1,833 rows fill `sys_ux_lib_component.source_script_name`. Only 62 rows fill the reference `sys_ux_lib_component.source_script`. [PDI]

The fields `default_children`, `default_layout` and `overrides` belong to an older page model. That model uses `sys_ux_page_element`, `sys_ux_children`, `sys_ux_children_slot` and `sys_ux_children_layout`. Agent Workspace and some builder tools use it. UI Builder pages do not use it. [PDI]

One update set from ServiceNow Share adds two more fields on this table: `iconLabel = list-outline` and `specialized = true`. [SHARE] The dictionary of our instance has 13 fields on this table and has neither field. [PDI] So the two sources disagree. The meaning of `specialized` is not known. [UNSURE]

#### Tag naming

A custom component from a customer uses the tag form `x-<vendor number>-<name>`. Real values are `x-827743-clickable-wrapper` and `x-363288-uib-drawer`. [SHARE] The application scope uses the same vendor number with underscores, such as `x_827743_clickab_0`. The name part can differ between the tag and the scope. [SHARE] The vendor prefix comes from the system property `glide.appcreator.company.code`. [GH] [NPM]

The command line tool for custom components is the npm package `@servicenow/cli`. Its source gives the exact rule. A prefix that starts with a letter gives `<prefix>-<name>`. Any other prefix gives `x-<prefix>-<name>`. The deploy reads the property first. It stops when a tag does not start with one of the two forms. The error text is `Component tag name "…" must start with the vendor prefix`. [NPM]

The same source shows that the tool computes each sys_id. The instance does not assign it. The value is an MD5 hash of the text `tectonic-mvp:` plus a key. [NPM]

| Record | Hashed text |
|---|---|
| `sys_ux_lib_component` | `tectonic-mvp:component:<tag>` |
| `sys_ux_macroponent` | `tectonic-mvp:<tag>:macroponent` |
| `sys_ux_event` | `tectonic-mvp:<tag>:event:<event name>` |

[NPM] So the same tag gets the same sys_ids on every instance. A second deploy updates the same rows. These rules come from version 24.0.1 of the package. A deploy test with version 30.2.0 confirmed them on our instance. [TEST] The three rows got these sys_ids, and a second deploy updated the same rows. [TEST] Chapter 12 describes the deploy in full.

ServiceNow tags start with `now-` or `sn-`. Examples are `now-heading`, `now-uxf-tab-set` and `sn-carousel`. [PDI]

### 7.2.2 `sys_ux_lib_component_attr` (Component Attribute)

This table holds one row per property of a custom element. It extends `var_dictionary`, not `sys_metadata`. So each row carries the full field list of a dictionary entry. [PDI] [SHARE] The table adds one field of its own, `model`. `var_dictionary` adds `label`, `order`, `help`, `hint`, `model_id` and `model_table`. The other fields come from `sys_dictionary`. [PDI]

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_lib_component_attr.model` | Reference to the `sys_ux_lib_component` row. | sys_id of `now-button` [PDI] |
| `sys_ux_lib_component_attr.name` | Always `var__m_sys_ux_lib_component_attr_<component sys_id>`. | `var__m_sys_ux_lib_component_attr_a92afd29e4d430f1f2b58b31b57b02c0` [PDI] |
| `sys_ux_lib_component_attr.element` | The property name. | `variant` [PDI] |
| `sys_ux_lib_component_attr.label` | The property label. | `Variant` [PDI] |
| `sys_ux_lib_component_attr.column_label` | A second label field of the dictionary. | `disabled` [SHARE] |
| `sys_ux_lib_component_attr.internal_type` | The dictionary type. | `string`, `boolean` [PDI] |
| `sys_ux_lib_component_attr.default_value` | The default value as text. | `secondary` [PDI] |
| `sys_ux_lib_component_attr.order` | Order in the list. | empty [PDI], `100` [SHARE], `NaN` [SHARE] |
| `sys_ux_lib_component_attr.mandatory`, `.read_only` | Dictionary flags. | `false` [SHARE] |
| `sys_ux_lib_component_attr.model_id` | A document ID field that the table inherits from `var_dictionary`. Older sets fill it with the component sys_id. | filled [SHARE], empty on the ten `now-button` rows [PDI] |

The `now-button` component has ten rows on our instance. Their `element` values are `label`, `variant`, `size`, `disabled`, `active`, `icon`, `animatedIcon`, `tooltipContent`, `configAria` and `landmark`. [PDI] A Button with no `variant` in `propertyValues` renders outlined, and UI Builder shows Variant "Secondary" for it, so the default is `secondary` (prompt v1.4 test T11/C, `tests/prompt-v1.4/T11/C/result.md`). [TEST] A Button `tooltipContent` is drawn in the SEISMIC-HOIST overlay. While the pointer rests on a button in a stack, its tooltip covers the button just above it, and a click there with no pointer move hits the tooltip, not the button (prompt v1.5 test T11, `tests/prompt-v1.5/results-T1-T2-T11.md`). [TEST] An Input whose value is bound to a client state shows empty again on the next modal open after a script clears that state (prompt v1.5 test T4, `tests/prompt-v1.5/results-T4.md`). [TEST] The prompt v1.8 test T4 showed the other side: if nothing clears the state, the Input in a Custom modal is still empty when the modal opens again, but the client state keeps the last text. Clearing the empty field, or typing a character and deleting it, sends no `NOW_INPUT#VALUE_SET`. So a second Save with an empty field sent the old text and made a second incident on both paths (`tests/prompt-v1.8/results-T4.md`). [TEST] After a create, clear the state (or bind the Input `value` to it and clear it). [TEST] Prompt v1.9 test T4 (2026-11-30, UI Builder 30.1.12) tested the open side too, on both paths: the first target of the open button was a "Set client state parameter" that set `shortDescription` to "", and the Input `value` was bound to that state. The field and the state were empty at every open, also after the user typed text and closed the modal with X, so an empty Save made no incident (`tests/prompt-v1.9/results-T4.md`). Test PV110-T4 saw the same on both paths. [TEST] This does not help when the user deletes the text while the modal is open: section 7.4.4 has that case and the way out. Section 7.14.5 tells why the Input is empty when the modal opens again.

A choice property is still `internal_type = string` here. The list of choices lives only in `sys_ux_macroponent.props`. [SHARE] The package source of the command line tool gives the rule. The tool writes `internal_type` = `boolean` when the `fieldType` is `boolean`. It writes `string` for every other `fieldType`. It sets `max_length` to 255. [NPM]

One update set written by the command line tool stores `order = NaN` for all seven attributes. This is a real stored value. [SHARE]

Older update sets also ship one `sys_documentation` row per attribute. The update name is `sys_documentation_var__m_sys_ux_lib_component_attr_<component sys_id>_<element>_en`. [SHARE]

### 7.2.3 Slot records

Sources disagree on a slot table.

- One Share update set ships three rows of a table named `sys_ux_lib_component_slot`. The rows have `host` (the component) and `name` (`header`, `content`, `footer`). [SHARE]
- Our instance has no table with that name. A search of `sys_db_object` finds only `sys_ux_children_slot`, `sys_ux_lib_content_picker_slot` and `sys_ux_lib_picker_slot_var`. [PDI]
- A second Share component has one slot and ships no slot row. It declares the slot only in the macroponent. [SHARE]

The package source of the command line tool explains the first point. Version 24.0.1 of `@servicenow/cli` builds `sys_ux_lib_component_slot` records. The `now-ui.json` schema has a component key `slots[]`, an array of strings. [NPM] So the Share rows came from a deploy with that key. Test UIBT-105 shows what the instance does when the table is absent. [TEST] The update set preview gives one error for each slot row: "Could not find a table sys_ux_lib_component_slot this update requires". The only action is "Skip remote update". After the three skips the rest of the set commits. The component then works, and UI Builder 30.1.12 shows its three slots `header`, `content` and `footer` in the content tree. The skipped rows are not missed. UI Builder reads the slots from `root_component_definition.availableSlots`. [TEST]

So a slot row is not needed on our instance. The macroponent field `sys_ux_macroponent.root_component_definition` declares the slots. Section 7.2.7 shows the JSON.

### 7.2.4 `sys_ux_lib_source_script` (UX Source Code)

This table is the older store of component code. The instance has 27 rows. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_source_script.name` | string(255), mandatory | The bundle name. `sys_ux_lib_component.source_script_name` matches it. | `clickable-wrapper-component` [SHARE] |
| `sys_ux_lib_source_script.type` | string(40), mandatory, default `script` | `script` (script body), `link` (script link) or `attachment` (attached script). | `script` on 25 rows, `link` on 2 rows [PDI] |
| `sys_ux_lib_source_script.script` | script_plain | The built code as one bundle. | `var __TECTONIC__sn_app_analytics_workflow_source=function(e){...` [PDI] |
| `sys_ux_lib_source_script.script_link` | url | A path to the script when `type = link`. | `/scripts/@servicenow/now-mobile-card-builder/...` [PDI] |
| `sys_ux_lib_source_script.engine` | integer, mandatory, default `6` | The framework engine version. `6` = "Pre-Paris". `18` = "Paris and Beyond". | `18` on 24 rows [PDI] |
| `sys_ux_lib_source_script.externals` | string(8000) | External libraries. | `moment-2.29.1` [PDI] |
| `sys_ux_lib_source_script.inner_components` | glide_list of `sys_ux_lib_component` | Components that the bundle uses. | `now-heading, now-content-tree, ...` [PDI] |
| `sys_ux_lib_source_script.config_option` | string(40) | Empty in all samples. | empty [PDI] |

The bundle defines one global name. The name is `__TECTONIC__` plus the bundle name with `-` changed to `_`. [SHARE] The bundle reads platform libraries from other globals, such as `__TECTONIC__$servicenow_ui_core`. [SHARE]

A bundle can be large. One Share component stores 3,661,458 characters in `sys_ux_lib_source_script.script`. [SHARE]

A new deploy under a new name leaves the old row behind. One Share set ships an unused source script from an earlier build. [SHARE]

### 7.2.5 `sys_ux_lib_asset` and `sys_ux_lib_component_m2m_asset`

`sys_ux_lib_asset` (UX Asset) is the newer store of built JavaScript. The instance has 19,971 rows in 543 scopes. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_asset.name` | string(400), mandatory | The asset name. | `uib-drawer/index` [SHARE], `lodash/4.17.21/index.min.js.map` [PDI] |
| `sys_ux_lib_asset.category` | string(40), mandatory, default `primary` | `primary`, `source_map`, `test_driver`, `library`, `stylesheet`, `font`, `image`, `managed_service_worker`, `component`. | `component` [SHARE] |
| `sys_ux_lib_asset.mime_type` | string(127), default `text/plain` | The content type. | `application/javascript` [PDI] |
| `sys_ux_lib_asset.content` | string(8000) | The code or the source map. | `import*as e from"/uxasset/externals/@servicenow/ui-core/index.jsdbx";...` [SHARE] |
| `sys_ux_lib_asset.content_meta` | string(8000) | JSON from a static analysis of the content. | `{"tectonicVersion":"28.1.1","imports":[],"exports":[]}` [PDI] |
| `sys_ux_lib_asset.es_module` | boolean, default `false` | `true` when the code is an ES module. | `true` on 10,389 rows [PDI] |
| `sys_ux_lib_asset.checksum` | string(256) | A checksum of the content. | `b036a398e7b3717ba2ee9fc44edffcb8` [PDI] |
| `sys_ux_lib_asset.is_attachment` | boolean | `true` when the content is an attachment. | `true` on 61 rows [PDI] |
| `sys_ux_lib_asset.bundled_asset` | boolean | Not explained in the notes. [UNSURE] | `false` [PDI] |
| `sys_ux_lib_asset.dependencies` | glide_list of `sys_ux_lib_asset` | Other assets that this asset needs. | empty [PDI] |
| `sys_ux_lib_asset.device_type` | choice | `desktop`, `mobile` or `tablet`. Empty means desktop. | `mobile` on 4 rows [PDI] |
| `sys_ux_lib_asset.config_option` | string(40) | Empty in all samples. | empty [PDI] |

Category counts on the instance: `source_map` 9,558, `library` 8,697, `component` 1,359, `test_driver` 327, `primary` 13, `stylesheet` 8, `managed_service_worker` 8, `image` 1. [PDI]

The name follows `<package>/<version>/<file>` or `<component>/index`. [PDI]

One Share set stores `engine = 21` on its asset rows. [SHARE] The dictionary of our instance has no `engine` field on `sys_ux_lib_asset`. [PDI] The sources disagree.

`sys_ux_lib_component_m2m_asset` (UX Component Assets) joins a component to its code asset. It has two fields: `component` and `asset`. The instance has 4,096 rows. [PDI] In the Share set only the code asset has a join row. The source map has none. [SHARE]

The newer code imports platform libraries as ES modules. The path form is `/uxasset/externals/<npm name>/index.jsdbx`. [SHARE]

Not every `sys_ux_lib_asset` row belongs to a component. One GitLab repository has six rows with no `sys_ux_lib_component` row, no macroponent and no toolbox row. They are the build output of a React UI page. The name form is `<scope>/<page>/main.js` or `<scope>/<page>/main.js.map`, such as `x_2140052_ecopul_2/dashboard/main.js.map`. A `sn_glider_source_artifact_m2m` row links each asset to a `sn_glider_source_artifact` row. [GH] So a tool that reads an application must not treat every `sys_ux_lib_asset` row as component code. Use the join table `sys_ux_lib_component_m2m_asset` to find the assets of a component.

The search of GitLab found no repository with a deployed custom component. [GH] The GitHub repositories and the Share sets stay the only samples of these records.

Two generations of record sets exist.

| Record | Older set | Newer set |
|---|---|---|
| `sys_ux_lib_component` | 1 | 1 |
| `sys_ux_lib_source_script` | 1 or 2 | 0 |
| `sys_ux_lib_asset` | 0 | 2 (code and source map) |
| `sys_ux_lib_component_m2m_asset` | 0 | 1 |
| `sys_ux_lib_component_attr` | 1 per property | 1 per property |
| `sys_documentation` | 1 per property | 0 |
| `sys_ux_lib_component_action` | 1 per event, or 0 | 0 |
| `sys_ux_event` | 1 per event | 1 per event |
| `sys_ux_macroponent` | 1 | 1 |
| `sys_uib_toolbox_component` | 1 | 1 |
| `db_image` with attachment | 0 | 1 (toolbox tile icon) |

All rows in this table come from Share update sets and community repositories. [SHARE] [GH] No source states which release changed the storage. [UNSURE] In the newer set, `sys_ux_lib_component.source_script_name` is still filled, though no source script row ships. [SHARE]

### 7.2.6 Other `sys_ux_lib_*` tables

| Table | Rows | What it holds | Evidence |
|---|---|---|---|
| `sys_ux_lib_component_action` | 10 | An action that a component publishes. Fields: `name`, `publisher`, `description`. Older custom component sets ship one row per event. | [PDI] [SHARE] |
| `sys_ux_lib_component_prop` | 47 | A legacy property registry of Agent Workspace. Fields: `name`, `host`, `description`. | [PDI] |
| `sys_ux_lib_component_endpoint` | 67 | A server endpoint that a component calls. Fields: `component`, `endpoint_name`, `http_method`, `path`, `type` (`processor`, `rest`, `graphql`). | [PDI] |
| `sys_ux_lib_presource` | 33 | A GraphQL query that the platform fetches before the component loads. Fields: `component`, `key`, `graphql_query`. | [PDI] |

All four tables extend `sys_metadata`. Their package is "UX Framework". [PDI] The field tables follow.

**`sys_ux_lib_component_action` (Component Action)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_component_action.name` | string(255), mandatory | The action name. | `WORKSPACE_NAV_SELECTED` [PDI] |
| `sys_ux_lib_component_action.publisher` | reference to `sys_ux_lib_component`, mandatory | The component that sends the action. | `sn-workspace-nav` [PDI] |
| `sys_ux_lib_component_action.description` | translated_text | Free text. The sample holds the payload shape. | `WORKSPACE_NAV_SELECTED { id: 'home \| list \| inbox \| cti', ...` [PDI] |

Nine of the ten rows are in the scope `sn_agent_workspace`. One is in `sn_rec_list_menu_c`. [PDI]

**`sys_ux_lib_component_prop` (Component Property)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_component_prop.name` | string(255), mandatory | The property name. Some names start with `@` and a sys_id. | `@751979ff6730001075e8ebc172415a6d/selectedContent` [PDI] |
| `sys_ux_lib_component_prop.host` | reference to `sys_ux_lib_component`, mandatory | The component that owns the property. | `ff891030a5513bda4e7a49764cc1ec20` [PDI] |
| `sys_ux_lib_component_prop.description` | translated_text | Free text. | `recieve user preferences` (stored spelling) [PDI] |

37 of the 47 rows are in the scope `sn_agent_workspace`. [PDI] One other table points here. The declarative action field `target_prop` is a reference to `sys_ux_lib_component_prop`. Its help text says the action payload "will be injected into this Component Property". A sample value is the property `userPrefs`. [PDI] Chapter 10 describes declarative actions.

**`sys_ux_lib_component_endpoint` (UX Component Endpoint Definition)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_component_endpoint.component` | reference to `sys_ux_lib_component`, mandatory | The component that calls the endpoint. | `sn-multi-record-associator` [PDI] |
| `sys_ux_lib_component_endpoint.endpoint_name` | string(80), mandatory | A name for the endpoint. | `MRA Related List Edit` [PDI] |
| `sys_ux_lib_component_endpoint.http_method` | string(40), default `GET` | `GET`, `PATCH`, `POST`, `PUT` or `DELETE`. | `POST` [PDI] |
| `sys_ux_lib_component_endpoint.path` | string(2048), mandatory | The path on the instance. | `/api/now/related_list_edit/create` [PDI] |
| `sys_ux_lib_component_endpoint.type` | choice, mandatory | `processor`, `rest` or `graphql`. | `rest` [PDI] |

The 67 rows are in 15 scopes. The scopes with the most rows are `sn_sc_record_form` (12) and `sn_catalog_form` (10). [PDI]

**`sys_ux_lib_presource` (UX Component Prefetched Resource)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_lib_presource.component` | reference to `sys_ux_lib_component`, mandatory | The component that needs the data. | `sn-workspace-header` [PDI] |
| `sys_ux_lib_presource.key` | string(255), mandatory | The help text says: "Key used by Component implementation, for resource registration". | `wsUserData`, `snWorkspaceLogo`, `openFrameConfig` [PDI] |
| `sys_ux_lib_presource.graphql_query` | string(8000) | The GraphQL query text. | `query { GlideDomain_Query { user { preferences(name: ["workspace.notif...` [PDI] |

22 of the 33 rows are in the scopes `sn_workspace_core` and `sn_workspace_chrom`. [PDI] The query of the key `snWorkspaceLogo` reads `sys_attachment` for a `sys_aw_master_config` row. [PDI] That table belongs to Agent Workspace. So these rows serve the older workspace shell.

No Share update set and no repository ships a `sys_ux_lib_component_prop`, `sys_ux_lib_component_endpoint` or `sys_ux_lib_presource` row for a custom component. [SHARE] [GH] The package source of the command line tool lists `sys_ux_lib_component_action` among the tables that a deploy writes in version 24.0.1. It does not list the other three. [NPM] So a transpiler does not write these three tables.

In an older custom component set, one event appears twice. It is a `sys_ux_lib_component_action` row and a `sys_ux_event` row. The macroponent links to the `sys_ux_event` row. [SHARE] A component with no events needs neither row. [SHARE]

### 7.2.7 The wrapper macroponent

UI Builder does not place a `sys_ux_lib_component` row on a page. It places a macroponent. Each custom element that UI Builder offers has one macroponent row that wraps it. The composition of that row is empty. [SHARE] [PDI]

The fields that matter for a wrapper are these.

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_macroponent.name` | The component name. A custom component takes it from `uiBuilder.label` in `now-ui.json`. | `Button` [PDI], `Menu Builder` [GH] |
| `sys_ux_macroponent.category` | The kind of macroponent. | `primitives`, `component` [PDI] |
| `sys_ux_macroponent.root_component` | Reference to the `sys_ux_lib_component` row. | sys_id of `now-button` [PDI] |
| `sys_ux_macroponent.root_component_config` | JSON object. It passes each property to the element. | `{"disabled":"@context/disabled"}` [SHARE] |
| `sys_ux_macroponent.root_component_definition` | JSON object. It holds the slot names and other details of the element. | `{"availableSlots":["content"]}` [SHARE] |
| `sys_ux_macroponent.props` | JSON array. One object per property. | see below |
| `sys_ux_macroponent.dispatched_events` | Comma list of `sys_ux_event.sys_id`. The events that the component sends. | `675b7001ad45b9a70f49deed524518a5` [SHARE] |
| `sys_ux_macroponent.handled_events` | Comma list of `sys_ux_event.sys_id`. The events that the root element handles. | [PDI] |
| `sys_ux_macroponent.associated_types` | Comma list of `sys_ux_macroponent_type.sys_id`. The page types that may use the component. | `d8899a0473000010f7353c78caf6a750` [PDI] |
| `sys_ux_macroponent.composition` | `[ ]` on a wrapper. | [SHARE] |
| `sys_ux_macroponent.layout` | `{}` on a wrapper. | [SHARE] |
| `sys_ux_macroponent.schema_version` | `1.0.0`. | [SHARE] |
| `sys_ux_macroponent.extends` | Empty on a wrapper of a custom element. | [PDI] |

A real wrapper, from a Share update set:

```
name = Clickable Wrapper (Yansa Labs)     category = primitives     schema_version = 1.0.0
root_component = 810bc40ac0bda1bf22f1b9a6beb7a985   (display value x-827743-clickable-wrapper)
root_component_config = {"disabled":"@context/disabled"}
root_component_definition = {"availableSlots":["content"]}
props = [ { "defaultValue": false, "fieldType": "boolean", "label": "Disabled", "mandatory": false,
            "name": "disabled", "readOnly": false, "valueType": "string" } ]
dispatched_events = 675b7001ad45b9a70f49deed524518a5
associated_types = d8899a0473000010f7353c78caf6a750,c1251a89db4c1010793ddf6b5e96199c
composition = [ ]      layout = {}      required_translations = [ ]
```

[SHARE]

#### Category values

The choice list of `sys_ux_macroponent.category` has 14 values. [PDI] The table below shows the values that concern components. The other four values are `page`, `chrome` (App Shell UI), `controller` and `ui_controller`. [PDI]

| Value | Label | Rows on the instance | Use |
|---|---|---|---|
| `component` | Component | 1,762 | The default. Wrappers and components built in UI Builder. |
| `primitives` | Primitive | 143 | Wrappers of base components such as `now-button`. Custom components from `now-ui.json` also use it. |
| `modal` | Modal | 7 | The modal types of the Overlays section. |
| `modeless_dialog` | Modeless Dialog | 1 | The modeless dialog element. |
| `modeless_dialog_bundle` | Modeless Dialog Bundle | 1 | The modeless dialog that UI Builder adds as a bundle. |
| `popover` | Popover | 1 | The custom popover. |
| `viewport` | Viewport | 5 | Tabs, Contextual sidebar and other viewport components. |
| `sub_page` | Sub Page | 70 | A page that renders inside a viewport. |
| `bundle` | Bundle | 11 | A packaged group of components with a controller. |
| `client_state_data_broker` | Data Broker Proxy | 10 | A component that works as a data resource. |

[PDI]

The data also holds values that are not in the choice list. They are `primitive` (39 rows), `macroponent` (25), `Component` (6), `PRIMITIVE` (2), `shared` (2) and `ai` (1). [PDI] The toolbox still lists components with these values. For example, Carousel has `category = shared` and Audio player has `category = Component`. [PDI]

#### Property objects in `sys_ux_macroponent.props`

| Key | What it holds | Example |
|---|---|---|
| `name` | The property name. A binding uses this name. | `variant` |
| `label` | The label in the configuration panel. | `Variant` |
| `description` | Help text. | `Position of the drawer` |
| `fieldType` | The editor type. | see the list below |
| `valueType` | `"string"` in every sample, even when `fieldType` is `boolean`, `number` or `json`. | `string` |
| `defaultValue` | The default value. | `secondary`, `false` |
| `mandatory` | `true` when the property needs a value. | `false` |
| `readOnly` | `true` when the builder cannot change it. | `false` |
| `selectable` | Not explained in the notes. [UNSURE] | `false` |
| `typeMetadata` | Extra data for the editor: `choices`, `schema`, `variant`. | see below |
| `disabled` | Present on older page properties. | `false` |
| `id`, `inherited` | Present in newer rows. | `"inherited": false` |

[SHARE] [PDI]

A choice property carries its choices in `typeMetadata`:

```json
{"name":"position","label":"Position","fieldType":"choice","readOnly":false,
 "typeMetadata":{"choices":[{"label":"Right","value":"right"},{"label":"Left","value":"left"}],
                 "schema":{"type":"string","enum":["right","left"]}},
 "defaultValue":"right","description":"Position of the drawer","valueType":"string"}
```

[SHARE] A choice can also set `"variant":"dropdown"` in `typeMetadata`. [SHARE]

The `fieldType` values on the toolbox macroponents of our instance, with the number of properties that use each:

| `fieldType` | Properties | `fieldType` | Properties |
|---|---|---|---|
| `boolean` | 1,729 | `icon` | 24 |
| `string` | 1,371 | `condition_string` | 13 |
| `json` | 1,053 | `text` | 9 |
| `choice` | 480 | `field_list` | 9 |
| `number` | 256 | `field` | 8 |
| `reference` | 75 | `button` | 6 |
| `array` | 48 | `html` | 5 |
| `collection` | 46 | `css` | 4 |
| `object` | 39 | `textarea` | 3 |
| `table_name` | 36 | no value | 27 |

[PDI] A few rows use other spellings, such as `String`, `Choice`, `JSON` and `integer`. [PDI] So the platform does not check the value against a fixed list.

#### How the wrapper passes properties to the element

`sys_ux_macroponent.root_component_config` maps each element property to a macroponent property. The form is `"<name>":"@context/<name>"`. [SHARE]

```json
{"isOpen":"@context/isOpen","position":"@context/position","width":"@context/width",
 "height":"@context/height","showHeader":"@context/showHeader","showFooter":"@context/showFooter",
 "closeOnBackdropClick":"@context/closeOnBackdropClick"}
```

[SHARE] The out-of-box Page Template row uses the same form: `{"label":"@context/label","bare":"@context/bare",...}`. [PDI]

#### How the wrapper declares slots

`sys_ux_macroponent.root_component_definition` holds `availableSlots`, an array of slot names. [SHARE] On our instance the Container wrapper has `["@default"]`. The Input wrapper has `["end","start","label-end","label-inline","caret","label-start"]`. [PDI] The name `@default` marks the unnamed slot of the element. [PDI]

The same field can hold more keys. The Page Template row stores `dispatchedEvents` with event API names in it. [PDI] The Workspace App Shell row stores `{"hasUtilityPanel": true}`. [PDI]

#### How the wrapper declares events

Each event is a `sys_ux_event` row. Chapter 6 describes the table. The fields that a component event uses are these.

| Field | Example |
|---|---|
| `sys_ux_event.event_name` | `NOW_BUTTON#CLICKED` [PDI], `CLICKABLE_WRAPPER#CLICKED` [SHARE] |
| `sys_ux_event.label` | `Button clicked` [PDI] |
| `sys_ux_event.description` | `Dispatched when the contents of the card are clicked` [SHARE] |
| `sys_ux_event.props` | JSON array of payload fields: `[{"name":"choiceId","label":"Id","valueType":"string"}]` [GH] |
| `sys_ux_event.schema_version` | `1.0.0` [SHARE] |

A page names a component event by its API name. The API name is the scope name, a dot and the event name. The Button event is `sn_button.NOW_BUTTON#CLICKED` on a page. [SHARE] The Button wrapper lives in scope `sn_button`. [PDI]

Event names of ServiceNow components follow `COMPONENT_NAME#EVENT`. [GH] Event names of custom components are free text, such as `DRAWER_OPENED`. [SHARE]

Both deploy tools write `sys_ux_event.props` as `[{"valueType":"string"}]` when the event has no payload. [SHARE]

One repository reports a manual step. After a deploy, the event rows exist. But the builder must add them to **Dispatched events** on the macroponent by hand. Without that step the events do not show in UI Builder. [GH] A second repository reports that old versions of the command line tool removed event mappings on a new deploy. [GH]

The package source dates the manual step. In version 24.0.1 the tool fills `sys_ux_macroponent.dispatched_events` from the `actions` of `now-ui.json`. The release notes of version 24.0.0 say that actions "will automatically appear in the component events panel". [NPM] So the manual step belongs to older versions of the tool.

The tool writes one `sys_ux_event` row per event name. It warns when two components declare the same action: "We only generate a single sys_ux_event record per event name". [NPM]

#### A property lives in three places

A property of a deployed custom component appears in three records.

1. One object in `sys_ux_macroponent.props`.
2. One entry in `sys_ux_macroponent.root_component_config`.
3. One row of `sys_ux_lib_component_attr`.

[SHARE] The property name must also match the `properties` key in the component code. [GH]

### 7.2.8 From `now-ui.json` to records

A custom component project has a file named `now-ui.json`. The deploy tool reads it. Chapter 12 describes the file in full. This table maps its keys to the records of this chapter.

| `now-ui.json` key | Record field | Evidence |
|---|---|---|
| `scopeName` | `sys_scope` of every record | [GH] |
| `components.<tag>` | `sys_ux_lib_component.tag` | [GH] [SHARE] |
| `components.<tag>.innerComponents` | `inner_components` on the component or its source script | [GH] [SHARE] |
| `uiBuilder.label` | `sys_ux_macroponent.name` and `sys_uib_toolbox_component.label` | [GH] [SHARE] |
| `uiBuilder.icon` | `sys_uib_toolbox_component.icon` | [GH] [SHARE] |
| `uiBuilder.description` | `sys_uib_toolbox_component.description` | [GH] [SHARE] |
| `uiBuilder.category` | `sys_ux_macroponent.category` (`primitives` in all samples) | [GH] [SHARE] |
| `uiBuilder.associatedTypes` | `sys_ux_macroponent.associated_types` (`global.core`, `global.landing-page`) | [GH] [PDI] |
| `properties[]` | `sys_ux_macroponent.props`, `root_component_config`, `sys_ux_lib_component_attr` rows | [GH] [SHARE] |
| `actions[]` | `sys_ux_event` rows and `sys_ux_macroponent.dispatched_events` | [GH] [SHARE] |

A component with no `uiBuilder` block is not offered in UI Builder. [GH] The tool still deploys it. Its message says the component "is available in the instance but cannot be accessed in UI Builder". [NPM]

The two repositories use different keys for the event name in `actions[]`. One uses `action`. The other uses `name`. [GH] The package source settles the question. The schema of version 24.0.1 requires `name` and allows no unknown key. So `action` fails the strict check. The code that builds the records still reads `action || name`. Version 30.2.0 allows unknown keys, and an action may be a plain string. [NPM] A transpiler should write `name`.

More rules from the package source, all [NPM]:

| Rule | Detail |
|---|---|
| When the tool writes the toolbox row | Version 24.0.1 writes a `sys_uib_toolbox_component` row only when `uiBuilder.label` is set and `uiBuilder.icon` is a string. With no `icon`, no toolbox row exists. |
| Toolbox tile image | The template of version 30.2.0 uses `uiBuilder.tileIcon`, a path to an SVG file. The deploy makes a `db_image` row and links it in `sys_uib_toolbox_component.image_icon`. The schema still allows `uiBuilder.icon`. |
| Default values of a new project | `label` "My Component", `icon` `document-outline`, `description` "A description of my component", `category` `primitives`, `associatedTypes` `["global.core", "global.landing-page"]`. |
| Known `associatedTypes` names | `global.layout`, `global.root`, `global.record-aware`, `global.visualization`, `global.core`, `global.landing-page`, `global.dashboard`. The code of 24.0.1 maps each name to a fixed sys_id. It drops an unknown name with no message. |
| More `uiBuilder` keys | `internalComponent`, `configLayout`, `externalConfigSources`, `scriptedConfigPolicy`. |
| More component keys | `slots[]`, `attributes[]`, `glideUserPreferences[]`, `requiredSysProps[]`, `requiredTranslationKeys[]`. Version 30.2.0 adds `entryPoint` and `suspendOnViewChange`. |
| Property keys | `name` (required), `label`, `description`, `readOnly`, `fieldType`, `required`, `defaultValue`, `typeMetadata`, `selectable`, `interfaceApiName`. |

The extra `uiBuilder` keys have the same names as fields of `sys_uib_toolbox_component`: `internal_component`, `config_layout`, `external_configuration_sources` and `scripted_config_policy`. Four component keys look like fields of `sys_ux_lib_component`. The keys are `requiredSysProps`, `requiredTranslationKeys`, `glideUserPreferences` and `suspendOnViewChange`. The fields are `required_sys_props`, `required_translation_keys`, `required_user_prefs` and `suspend_on_view_change`. The notes did not trace the code that copies each key to its field. [UNSURE] The property key `interfaceApiName` matches `sys_ux_interface.api_name`. Section 7.2.12 describes that table.

The name `global.dashboard` in the list differs from our instance. The Dashboard type there has the `api_name` `sn_uxf_dashboard.dashboard`. [PDI] Section 7.2.9 lists the types.

### 7.2.9 `sys_ux_macroponent_type` (UX Macroponent Type)

`sys_ux_macroponent.associated_types` points to rows of this table. A type says where a macroponent can be used. The instance has 23 rows. [PDI]

| `sys_id` | `api_name` | Label |
|---|---|---|
| `d8899a0473000010f7353c78caf6a750` | `global.core` | Core |
| `c1251a89db4c1010793ddf6b5e96199c` | `global.landing-page` | Landing Page |
| `4f699a0473000010f7353c78caf6a749` | `global.layout` | Layout |
| `33099ec073000010f7353c78caf6a705` | `global.record-aware` | Record Aware |
| `24491a0473000010f7353c78caf6a7d8` | `global.root` | Root Type |
| `83599ec073000010f7353c78caf6a79e` | `global.visualization` | Visualization |
| `a094b3d2773210106e224a2a69106123` | `global.shared-page` | Shared Page |
| `dc230e47532510102b54ddeeff7b12db` | `sn_uxf_dashboard.dashboard` | Dashboard |
| `06bdc4a9771250106e224a2a6910611e` | `sn_ui_builder.inputs` | Inputs |
| `0edd08a9771250106e224a2a69106131` | `sn_ui_builder.controls` | Controls |
| `aecdc4a9771250106e224a2a6910613a` | `sn_ui_builder.containers` | Containers |
| `ef9d84a9771250106e224a2a691061ad` | `sn_ui_builder.content` | Content |
| `e441c825771250106e224a2a69106133` | `sn_ui_builder.navigation` | Navigation |
| `2e7d0465771250106e224a2a69106195` | `sn_ui_builder.messaging` | Messaging |
| `32ad04a9771250106e224a2a691061cc` | `sn_ui_builder.utilities` | Utilities |
| `49ed08a9771250106e224a2a691061e1` | `sn_ui_builder.data-visualization` | Data Visualization |
| `a9d0cd8d2ffe661036131953103f9bc5` | `sn_cmpnt_builder.modal` | Modal |
| `e8f0c18d2ffe661036131953103f9b53` | `sn_cmpnt_builder.modeless` | Modeless |
| `23c9b75193034210cecb5e34d189180e` | `sn_cmpnt_builder.embeddable` | Embeddable |
| `92a0458d2ffe661036131953103f9b39` | `sn_cmpnt_builder.ui_interaction` | UI Interaction |
| `edc31ae5ff0032100216ffffffffffc8` | `sn_cmpnt_builder.variant` | Variant |
| `2a272a86ffb33110c0ebffffffffffab` | `sn_chart_renderer.custom-chart-renderer` | Custom Chart Renderer |
| `fffd8e11ffc1b2101af8ffffffffff70` | `sn_ne_menu_editor.simpleLayout` | Simple layout |

[PDI]

Most base components have the type Core. Button, Input and Alert have only Core. [PDI] Heading, Image and Rich text have Core, Dashboard and Landing Page. [PDI] Container has only Layout. [PDI] Action bar and Activity Stream have only Record Aware. [PDI] Custom components in the Share sets carry Core and Landing Page. [SHARE] [PDI]

`sys_ux_template_type` uses these types to allow or block components in a kind of page. It has `base_macroponent`, `composition_restriction_type` (`allow` or `block`) and `macroponent_type_restrictions`. The instance has four rows. One row is `global.landing-page` with base "Page Template". [PDI]

### 7.2.10 `sys_uib_toolbox_component` (Builder Component)

One row can make a macroponent appear in the toolbox. The instance had 473 rows at the time of test B1-06. [TEST] An earlier read gave 471 rows. [PDI] The counts of 471 in this chapter come from that earlier read.

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_uib_toolbox_component.label` | translated_field, mandatory | The name in the toolbox. | `Data visualization` [PDI] |
| `sys_uib_toolbox_component.macroponent` | reference to `sys_ux_macroponent` | The component that the entry adds. | `67cf18a377c70010cb834a2a6910619a` [PDI] |
| `sys_uib_toolbox_component.description` | translated_text | The text in the toolbox. | `Visualize your data using advanced chart designer` [PDI] |
| `sys_uib_toolbox_component.icon` | string, mandatory | An icon name. | `bar-chart`, `document-outline` [PDI] [SHARE] |
| `sys_uib_toolbox_component.image_icon` | reference to `db_image` | An image used in place of an icon. | sys_id of `sn_tile_icon/x-363288-uib-drawer.svg` [SHARE] |
| `sys_uib_toolbox_component.internal_component` | boolean, default `false` | A flag. See the note below. | `false` [PDI] |
| `sys_uib_toolbox_component.order` | integer, default `0` | Order inside a group. The lowest value comes first. | `0` [SHARE] |
| `sys_uib_toolbox_component.group` | reference to `sys_uib_toolbox_group` | The group of this entry. | Data visualization [PDI] |
| `sys_uib_toolbox_component.group_category` | translated_text | The category inside the group. UI Builder shows the text as stored. | `Bars`, `Scores` [PDI] |
| `sys_uib_toolbox_component.group_icon` | string | An icon next to the entry in the group list. | empty [SHARE] |
| `sys_uib_toolbox_component.component_config` | json | The help text calls it a placeholder for the property configuration from `now-ui.json`. | `{}` [SHARE] |
| `sys_uib_toolbox_component.config_layout` | json | A JSON array. It sets how UI Builder lays out the properties in the panel. | `["childTable","childColumn","parentTable","parentColumn","parentRecord","m2m"]` [GH] |
| `sys_uib_toolbox_component.external_configuration_sources` | string | A JSON array of places where more configuration lives. | `[{"label":"Edit component","type":"URL","configProperties":{"url":"/now/builder/ui/component/a1f6b77753498710fea779b0a0490ef8"}}]` [GH] |
| `sys_uib_toolbox_component.scripted_config_policy` | script | A client script. UI Builder runs it when a property of an instance of this component changes. | `function resizablePolicy({ ...` [PDI] |
| `sys_uib_toolbox_component.required_translations` | json_translations | Translations that the entry needs. | empty [PDI] |

A minimal real row:

```
label = Clickable Wrapper (Yansa Labs)     macroponent = 65bc727f51747010480aae5d0b3aeb38
description = A wrapper that emits an onClick event
icon = document-outline     image_icon = (empty)     order = 0     internal_component = false
component_config = {}       external_configuration_sources = []
```

[SHARE]

The flag `internal_component` is `true` on 241 rows and `false` on 230 rows. [PDI] The `true` rows include the parts of UI Builder itself, such as "Builder header" and "Properties pane". They also include List, List - Simple, List - Related, List menu, Form, Presentational List, Accordion, Dashboard and Condition Builder. [PDI] UI Builder hides every `true` row from the toolbox. Test B1-06 showed this for all 241 rows. [TEST] The toolbox also hides 39 rows with `false` (section 7.1.2). So the flag is not the only filter. The rule for these 39 rows is not known. [UNSURE] One video reports that List was not found in the toolbox on a later release. [VID gKSzs4LLdpA 6:14] That report fits the test.

Two toolbox rows can point to the same macroponent. "Container" and "Grid Container" both point to the Container macroponent `d356d14b6e293a3020a244b63d278d8f`. [PDI] A video says the same: a flexbox container and a grid container are the same component with different settings. [VID QjHOqdHRybk 43:45]

Not every row points to a wrapper. Toolbox rows also point to macroponents of category `bundle`, `modal`, `popover`, `viewport` and `client_state_data_broker`. [PDI] So the toolbox table also feeds the modal picker and the bundle picker.

A test put one custom component into the toolbox with the component command line tool. [TEST]
Its `sys_uib_toolbox_component` row has `icon` = `document-outline`, `order` = 0 and `component_config` = `{}`. [TEST]
In Add content, a search for "UIBM" gave one result, "UIBM Hello". [TEST]
The result is under the filter group "Others (1)". All other groups show 0. [TEST]
The tile shows a puzzle-piece icon, not the `document-outline` icon of the row. [TEST]
UI Builder also shows the two properties on the Configure tab and the event on the Events tab. [TEST]
A page in Global can use this component from an `x_` scope. [TEST]
Chapter 12, section 12.7.15, gives the test and three figures.

### 7.2.11 Toolbox groups and categories

`sys_uib_toolbox_group` (Builder Component Group) groups toolbox entries that share a base macroponent. The fields are `label`, `icon`, `description` and `base_macroponent`. The instance has one row: "Data visualization", icon `bar-chart`, base `sn-par-visualization-base`. [PDI] 20 toolbox rows use this group. Their `group_category` values are `Bars`, `Scores`, `Pie and donuts`, `Time series`, `Multidimensional charts` and `Other`. [PDI]

The toolbox categories are in a different set of tables.

| Table | Rows | What it holds |
|---|---|---|
| `sys_uib_search_facet` | 1 | One facet. Label `Categories`, `api_name = categories`, `order = 100`. |
| `sys_uib_search_facet_item` | 14 | The values of the facet. |
| `sys_uib_search_facet_item_m2m_element` | 15 | Joins a facet item to one record. Fields: `search_facet_item`, `element_table`, `target_id`. |

[PDI]

All three tables extend `sys_metadata`. Their package is `@devsnc/uibtk-api`. [PDI]

| Field | Type | Example |
|---|---|---|
| `sys_uib_search_facet.label` | translated_field, mandatory | `Categories` |
| `sys_uib_search_facet.api_name` | string, mandatory | `categories` |
| `sys_uib_search_facet.order` | integer, mandatory, default `100` | `100` |
| `sys_uib_search_facet_item.label` | translated_field, mandatory | `Common` |
| `sys_uib_search_facet_item.api_name` | string, mandatory | `common` |
| `sys_uib_search_facet_item.canonical_api_name` | string, mandatory | `sn_uibtk_api.categories:sn_uibtk_api.common` |
| `sys_uib_search_facet_item.description` | translated_text | `Allow users to interact with and manipulate a page, such as saving a p...` |
| `sys_uib_search_facet_item.order` | integer, mandatory, default `1000` | `100` |
| `sys_uib_search_facet_item.search_facet` | reference to `sys_uib_search_facet` | Categories |
| `sys_uib_search_facet_item_m2m_element.search_facet_item` | reference to `sys_uib_search_facet_item` | Others |
| `sys_uib_search_facet_item_m2m_element.element_table` | table_name | `sys_uib_toolbox_component` |
| `sys_uib_search_facet_item_m2m_element.target_id` | document_id | a toolbox row |

[PDI] The `canonical_api_name` joins the facet and the item, each with its scope in front. [PDI]

The 14 facet items, with their `order` values:

| Order | Items |
|---|---|
| 100 | List, Knowledge base, Common, Dashboard, Record |
| 200 | Controls |
| 300 | Content |
| 400 | Indicator |
| 500 | Navigation |
| 600 | Data viz & analytics |
| 700 | List & form |
| 800 | Playbook |
| 900 | Utilities |
| 1000 | Others |

[PDI]

The join table points to two kinds of record. `element_table` is `sys_uib_toolbox_component` on some rows and `sys_ux_app_route` on others. [PDI] The route rows use the items List, Dashboard and Record. So the same facet also sorts pages. [PDI]

Only 15 join rows existed for 471 toolbox rows at the first count. [PDI] On 2026-11-28 the counts were 16 join rows and 473 toolbox rows, because test records were added (read-only case UIBT-135). [PDI] Of the 16 join rows, 9 are for `sys_uib_toolbox_component` and 7 for `sys_ux_app_route`. So this table does not hold the category of most components. No record stores a category for Button. [PDI] Its toolbox row (`c4f2f93e15bbedcfdefeae2c406e0e7b`) has an empty `group`, an empty `group_category` and no join row. The dictionary of `sys_uib_toolbox_component` has no other category field. The server code `sn_uibtk_api.SearchFacetItemMappings` reads the join table only. [PDI] Over all 473 rows, `group` is filled on 20 rows and `group_category` on 21, all for data visualizations. [PDI] Whether the component picker shows Button under a category was not seen in this read. [UNSURE] Test B1-06 read the categories from the editor itself. Appendix E gives the toolbox categories of each entry. [TEST] The type rows `sn_ui_builder.inputs`, `sn_ui_builder.controls`, `sn_ui_builder.containers`, `sn_ui_builder.content`, `sn_ui_builder.navigation`, `sn_ui_builder.messaging`, `sn_ui_builder.utilities` and `sn_ui_builder.data-visualization` look like categories. [PDI] But the toolbox macroponents on our instance use only one of them. 31 rows carry `sn_ui_builder.containers`. No row carries the other seven. [PDI]

### 7.2.12 Tables that shape the configuration panel

| Table | Rows | What it holds | Evidence |
|---|---|---|---|
| `sn_ui_builder_props_config` (Props Config) | 70 | A layout of the configuration panel for one target record. Fields: `name`, `target` (document id), `target_table`, `config_layout` (json), `scripted_config_policy`, `icon`, `image`, `active`. | [PDI] [GH] |
| `sys_uib_config_component` (Custom Configuration Input) | 14 | A macroponent that UI Builder uses as the editor for any property that implements a given interface. Fields: `name`, `applicable_interface`, `config_macroponent`, `description`, `order`, `active`. | [PDI] |
| `sys_ux_interface` (UX Interface) | 18 | A JSON schema that a property can implement. Fields: `name`, `label`, `api_name`, `schema`, `from_type`, `schema_version`. | [PDI] |
| `sys_ux_type` (UX Type) | 4 | A JSON schema for a property type. Example `sn_nxui_framework.sys-id`. | [PDI] |

On our instance `sn_ui_builder_props_config.target_table` has five values. They are `sys_ux_event` (50 rows), `sys_ui_interaction_step_definition` (10), `sys_ux_component_preset` (4), `sys_ux_controller` (3) and `sys_ux_macroponent` (3). [PDI] [GH] So one row can lay out the payload editor of an event. Another row can lay out the panel of a preset, a controller or a component.

A `config_layout` value is a JSON array of sections. A real section:

```json
{
  "sectionType": "section",
  "title": "Type and layouts",
  "icon": "grid-three-outline",
  "id": "type-and-layouts",
  "initialOpenState": true,
  "children": [
    { "type": "externalProp", "name": "listType" },
    { "type": "externalProp", "name": "layouts" },
    { "type": "externalProp", "name": "displayedLayout" },
    "showInlinePadding"
  ]
}
```

[PDI] A child is a property name as a string, or an object with `type` and `name`. [PDI] A simpler form is a flat array of property names. [GH]

An example of `sys_uib_config_component`: name "Modal Open/Close Event Interface", interface "Modal", description "Interface component for selecting a modal for the open/close event". [PDI]

The three tables work as a chain. A type gives a schema. An interface can come from a type. A custom configuration input names an interface and the macroponent that edits it. The field tables follow. All three tables extend `sys_metadata`. [PDI]

**`sys_ux_type` (UX Type)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_type.name` | string, mandatory | The short name. | `sys-id` |
| `sys_ux_type.label` | string, mandatory | The label. | `Sys ID` |
| `sys_ux_type.api_name` | string | The scope, a dot and the name. | `sn_nxui_framework.sys-id` |
| `sys_ux_type.schema` | json | The help text says: "JSON Schema that describes the property type". | `{"nowName":"sys-id","nowLabel":"Sys ID","nowDescription":"The unique r...` |
| `sys_ux_type.schema_version` | string, mandatory | The schema version. | `1.0.0` |
| `sys_ux_type.description` | string | Empty in the samples. | empty |

[PDI] The four rows on our instance:

| `api_name` | Label |
|---|---|
| `sn_canvas_chrome.chromeHeaderSchema` | Chrome Header Schema |
| `sn_nxui_framework.query` | Query |
| `sn_nxui_framework.sys-id` | Sys ID |
| `sn_nxui_framework.table` | Table Name |

[PDI] The type "Chrome Header Schema" describes the JSON of the page property `chrome_header`. Read-only case UIBT-135 read the whole schema (13,740 characters). [PDI] The schema has `"title": "chrome_header"` and `"description": "Chrome Header Page Property Schema"`. It requires the top keys `privatePage` and `publicPage`. The first 100 `sys_ux_page_property` rows with `name` = `chrome_header` all have exactly those two top keys. 93 of them have one key in `privatePage` that the schema does not list: `currentScreenLinkConfiguration`. [PDI] So the schema is older than the stored values. Chapter 3 describes that property.

**`sys_ux_interface` (UX Interface)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_interface.name` | string, mandatory | The short name. | `list` |
| `sys_ux_interface.label` | string, mandatory | The label. | `List` |
| `sys_ux_interface.api_name` | string | The scope, a dot and the name. | `sn_nxui_framework.list` |
| `sys_ux_interface.schema` | json | A JSON Schema. The help text says it must be "a root object type". | `{"type":"object","properties":{"table":{"allOf":[{"$ref":"now#/sn_nxui...` |
| `sys_ux_interface.from_type` | reference to `sys_ux_type` | The help text says: "This interface is infered from a complex object type". | Chrome Header Schema |
| `sys_ux_interface.schema_version` | string, mandatory | The schema version. | `1.0.0` |
| `sys_ux_interface.description` | string | Free text. | `configuration object with two property private_page and public_page bo...` |

[PDI] The 18 `api_name` values on our instance:

| Scope | Interfaces |
|---|---|
| `global` | `global.modal`, `global.popover`, `global.route` |
| `sn_nxui_framework` | `sn_nxui_framework.list`, `sn_nxui_framework.record` |
| `sn_canvas_chrome`, `sn_canvas_core` | `sn_canvas_chrome.chromeHeader`, `sn_canvas_core.authRoute` |
| `sn_uibtk_events_pa` | `sn_uibtk_events_pa.addNotifications`, `.focus_management`, `.modelessDialog`, `.updateClientStateParameter`, `.viewport` |
| `sn_par_vis_base`, `sn_par_cfg_sec_msg` | `sn_par_vis_base.par-color-selector`, `sn_par_vis_base.par-filter-per-metric`, `sn_par_cfg_sec_msg.par-config-panel-section-message` |
| `sn_as_tag_panel` | `sn_as_tag_panel.tagging-config-panel` |
| `sn_uxa_funnel` | `sn_uxa_funnel.daterange_panel_config`, `sn_uxa_funnel.funnel_selection_panel_config` |

[PDI] Only `sn_canvas_chrome.chromeHeader` fills `from_type`. It points to "Chrome Header Schema". [PDI] The `$ref` in the sample schema starts with `now#/sn_nxui`. It is a pointer to a `sys_ux_type` row by its `api_name` (read-only case UIBT-135). [PDI] The form is `now#/<scope>/<name>`, and the type row is `<scope>.<name>`. The instance has 3 distinct `$ref` values: `now#/sn_nxui_framework/query`, `now#/sn_nxui_framework/table` and `now#/sn_nxui_framework/sys-id`. Each one matches a `sys_ux_type.api_name`. [PDI] The code that resolves a `$ref` was not read. [UNSURE]

**`sys_uib_config_component` (Custom Configuration Input)**

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_uib_config_component.name` | string, mandatory | The name of the row. | `Open Popover Event Interface` |
| `sys_uib_config_component.applicable_interface` | reference to `sys_ux_interface`, mandatory | The help text says: "Component Properties implementing this Interface can be configured with this custom input". | `global.popover` |
| `sys_uib_config_component.config_macroponent` | reference to `sys_ux_macroponent`, mandatory | The macroponent that works as the editor. | `sn-uibtk-events-pane-popover-picker-config` |
| `sys_uib_config_component.description` | string | Free text. | see above |
| `sys_uib_config_component.order` | integer, default `500` | `500` on all 14 rows. | `500` |
| `sys_uib_config_component.active` | boolean, default `true` | Turns the row on. | `true` |

[PDI] Each of the 14 rows names a different interface. Seven rows serve event handlers. Their editors are the pickers for a modal, a modeless dialog, a popover, a viewport, a route, a focus target and a client state parameter. An eighth row has the name "Add Alert Notifications Event Interface". The `config_macroponent` names of these eight rows start with `sn-uibtk-events-pane-`. [PDI] These rows belong to handler events (read-only case UIBT-135). [PDI] The link is a stored value. A prop of a handler event in `sys_ux_event.props` carries `"interfaceApiName":"<sys_ux_interface.api_name>"`. Each of the eight interfaces is named by one handler event:

| `sys_uib_config_component.name` | Interface | Handler event that names it |
|---|---|---|
| Modal Open/Close Event Interface | `global.modal` | `MODAL_SELECTED` "Open or close modal dialog" |
| Open Popover Event Interface | `global.popover` | `MACROPONENT_POPOVER_OPEN_REQUESTED` "Open popover" |
| Route Interface Component | `global.route` | `NAV_ITEM_SELECTED` "Link to destination" |
| Add Alert Notifications Event Interface | `sn_uibtk_events_pa.addNotifications` | `NOW_UXF_PAGE#ADD_NOTIFICATIONS` "Add alert notifications" |
| Set focus on selected item | `sn_uibtk_events_pa.focus_management` | `MACROPONENT_FOCUS_ELEMENT_REQUESTED` "Set focus on" |
| Modeless dialog open Event Interface | `sn_uibtk_events_pa.modelessDialog` | `UXF#OPEN_DIALOG`, `UXF#UPDATE_DIALOG` |
| Update Client State Parameter | `sn_uibtk_events_pa.updateClientStateParameter` | `MACROPONENT_STATE_UPDATE_REQUESTED` "Set client state parameter" |
| Open viewport event interface | `sn_uibtk_events_pa.viewport` | `MACROPONENT_VIEWPORT_LOAD_REQUESTED` "Viewport load request" |

All rows are [PDI]. The field `sys_ux_event.interfaces` holds `[]` on the 300 rows read. So the link is in `props`, not in that field. [PDI] The Events tab was not opened for this read. Chapter 6 describes the handlers.

A custom component property can name an interface. The `now-ui.json` property key is `interfaceApiName`. [NPM] No sample in our sources uses the key. [UNSURE]

### 7.2.13 Components built in UI Builder

A builder can also make a component without code. The result is a macroponent with `category = component` and a composition that is not empty. [GH] Many such rows extend the macroponent "Component Template". 40 rows on the instance do so. [PDI]

On our instance "Record Tabs" (macroponent name "Record Page Tabs") is such a component. It has no root tag. It extends "Component Template". Its composition has one root node. [PDI] "Record lookup" is another. Its composition has seven root nodes. [PDI]

A community repository shows the records as Fluent code:

```ts
Record({ $id: Now.ID['c293e88053dd8710fea779b0a0490efb'], table: 'sys_ux_macroponent',
         data: { associated_types: 'd8899a0473000010f7353c78caf6a750', bundles: '[]', category: 'component', composition: `[ {...} ]`, ... } })
Record({ table: 'sys_uib_toolbox_component', data: { label: 'Edit M2M', macroponent: 'c293e88053dd8710fea779b0a0490efb', icon: 'Puzzle', internal_component: 'false',
         config_layout: `["childTable","childColumn","parentTable","parentColumn","parentRecord","m2m"]`,
         external_configuration_sources: `[{"label":"Edit component","type":"URL","configProperties":{"url":"/now/builder/ui/component/a1f6b77753498710fea779b0a0490ef8"}}]` } })
Record({ table: 'sn_ui_builder_props_config', data: { name: 'Edit M2M', target: 'c293e88053dd8710fea779b0a0490efb', target_table: 'sys_ux_macroponent', config_layout: `[...]`, icon: 'Puzzle', active: 'true' } })
```

[GH]

So a component built in UI Builder needs three records: the macroponent, the toolbox entry and a props config row. The URL in `external_configuration_sources` shows the route of the component builder: `/now/builder/ui/component/<sys_id>`. [GH]

The field `sys_ux_macroponent.output_prop_mapping` "maps internal binding values to external API". [PDI] The toolbox list has a part of UI Builder named "Builder macroponent output property config". [PDI] No source shows a filled value on a component. [UNSURE] Test UIBS-25 found the writer for a controller. [TEST] In the controller editor of UI Builder 30.1.12, tab **Outputs** > **Output Property Mappings** > Add writes `sys_ux_macroponent.output_prop_mapping` on the controller macroponent. A new mapping with no value is `{"newOutputPropMapping1":null}`. A component built in UI Builder showed no Outputs tab on its first screen, and no output was set on it.

`sys_uib_template` rows offer page templates, not components. Chapter 8 describes them.

### 7.2.14 Cache tables

Two tables control the browser cache of component code. `sys_ux_asset_cache_buster` has one row with `cache_buster` and `system_id`. It is not an application file. `sys_ux_unified_cache_version` has three rows with `table` and `version`. [PDI] A transpiler does not write these tables.

## 7.3 A component on a page: the composition node

A page stores its components in `sys_ux_macroponent.composition`. The value is a JSON array of root nodes. Each node places one component. Child nodes sit under `overrides.composition` of their parent. [GH] [SHARE]

The smallest valid node in the Share sample has 13 keys:

```json
{ "elementId":"heading_1", "elementLabel":"Heading 1",
  "propertyValues":{ "hasNoMargin":{"type":"JSON_LITERAL","value":false}, "level":{"type":"JSON_LITERAL","value":"1"},
    "variant":{"type":"JSON_LITERAL","value":"header-primary"}, "wontWrap":{"type":"JSON_LITERAL","value":false},
    "label":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["rest_api_1","output"]}} },
  "eventMappings":[], "slot":null,
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "overrides":null, "isHidden":{"type":"JSON_LITERAL","value":null},
  "isHero":false, "extensionPoints":[], "isNonDestructive":false, "items":[], "styles":{} }
```

[SHARE] The `definition.id` is the sys_id of the Heading macroponent. The same sys_id is on our instance. [PDI]

### 7.3.1 Node keys

| Key | What it holds | Values seen |
|---|---|---|
| `elementId` | The ID of the node. It is unique inside the page. | A slug such as `heading_1`, or a builder ID such as `__JoempPYCAENSeeddBsDeoRnjYnG__column_1` [SHARE] |
| `elementLabel` | The label in the content tree. | `Heading 1` [SHARE] |
| `definition` | `{"id","type"}`. `id` is the sys_id of the component macroponent. | See 7.3.2 |
| `propertyValues` | A map from property name to a typed value. | See 7.3.3 |
| `eventMappings` | An array of event mappings. Chapter 6 describes them. | `[]` [SHARE] |
| `slot` | The slot of the parent that holds this node. | `null`, or a name such as `"left"`, `"start"`, `"content"`, or a tab ID [SHARE] [PDI] |
| `isHidden` | A typed value. It hides the component when it is true. | See 7.8 |
| `styles` | The CSS of the node. | See 7.7 |
| `styleClass` | A typed value that names a style class of the page. | See 7.7.5 [PDI] |
| `overrides` | `null`, or `{"composition":[...],"layout":{...}}`. It holds the children and their layout. | [GH] [SHARE] |
| `preset` | `null`, or `{"controllerElementId","disabledEventTargetIds","id"}`. | See 7.10 |
| `repeatWith` | On a repeater node: the array to repeat. | See 7.11 |
| `conditionals` | On a conditional node: the list of conditions. | See 7.9 |
| `items` | `[]`, or the tab list on a tab viewport. | See 7.13 |
| `extensionPoints` | `[]`, or the page collections on a viewport. | See 7.12 |
| `bundleLink` | `{"bundleInstanceId","elementType","originalElementId"}` on a member of a bundle. | [SHARE] [PDI] |
| `scratchPad` | Editor memory for column layouts. | See 7.6.6 |
| `triggers` | A list such as `[{"id":"...","type":"SHORTCUT"}]`. | [GH] |
| `name` | On tab content nodes. | `"Untitled Tab"` [SHARE] |
| `layout` | A layout object on the node itself. Seen on the root node of a bundle. | [PDI] |
| `isHero` | `false` in every sample. The meaning is not known. [UNSURE] | [GH] [SHARE] [PDI] |
| `isNonDestructive` | `false` on every page node in the repository and Share samples. `true` on eight nodes of the app shell "Workspace App Shell". The meaning is not known. [UNSURE] | [GH] [SHARE] [PDI] |

The value of `isNonDestructive` does vary. The eight nodes with `true` are in the macroponent "Workspace App Shell" (`c276387cc331101080d6d3658940ddd2`). Four are viewport nodes: `wsInboxSidebar`, `wsOngoingSidebar` and two nodes named `wsChatShell`. Four are `MACROPONENT` nodes: `wsUtilityPanel`, `wsResizeChatShellContainer`, `wsChatShellContainer` and `wsContent`. [PDI] No node of that app shell has `false`. [PDI] So the key is `true` only on parts of an app shell in our samples. A page node should keep `false`.

Older exports lack some keys. Of 883 nodes in the Share sample, 708 have `overrides`, 561 have `isHero` and 369 have `preset`. [SHARE] So a node can leave out the keys it does not need. This is true for the runtime. The editor needs the key `eventMappings` on every node (test UIBT-102, section 7.3.6). [TEST]

A program that reads a page must walk `overrides.composition` at every level. One repository holds a copy of the out-of-box list page and a copy of the standard record page. The list page has 2 root nodes and 4 nodes in all. The record page has 8 root nodes and 46 nodes in all. [GH] A reader that stops at the root level misses most of the page.

Other places use the `elementId`. `layout.items[].element_id` names it. A nested route names it in `sys_ux_app_route.parent_macroponent_composition_element_id`. [GH] [PDI]

### 7.3.2 Definition types

| `definition.type` | `definition.id` | Use |
|---|---|---|
| `MACROPONENT` | sys_id of a `sys_ux_macroponent` row | A normal component. Modals and popovers also use it. [SHARE] [PDI] |
| `REPEATER` | `"REPEATER"` or `""`. The builder writes `"REPEATER"` (test B1-06). [TEST] | A repeater. [GH] [SHARE] [PDI] |
| `MACROPONENT_VIEWPORT` | sys_id of a viewport component, such as Tabs or Viewport Modal | A viewport with a visible frame. [GH] [PDI] |
| `MACROPONENT_VIEWPORT_HEADLESS` | `"MACROPONENT_VIEWPORT_HEADLESS"` | A plain viewport with no frame. [PDI] [GH] |
| `CONDITIONAL` | `null` on an older page [PDI]. The builder writes `"CONDITIONAL"` (test B1-06). [TEST] | A conditional renderer. |

In the Share sample of 883 nodes, 844 are `MACROPONENT`, 20 are `REPEATER`, 17 are `MACROPONENT_VIEWPORT` and 2 are `MACROPONENT_VIEWPORT_HEADLESS`. [SHARE]

The repeater, the plain viewport and the conditional renderer have no macroponent row. So they also have no `sys_uib_toolbox_component` row. A search of the toolbox rows finds no entry named "Repeater", "Viewport" or "Conditional renderer". [PDI] The search ran on the first count of 471 rows. The tested count is 473 rows (section 7.2.11). UI Builder offers them from its own code. Test B1-06 found all three in the toolbox, with no table row behind them. [TEST] For these three the builder writes a type name as `definition.id`, not a sys_id (section 7.3.6).

### 7.3.3 Property values

Each entry of `propertyValues` is a typed value. Chapter 5 describes the typed value language. The types that a component property uses most are these.

| `type` | Meaning | Example |
|---|---|---|
| `JSON_LITERAL` | A fixed value. | `{"type":"JSON_LITERAL","value":"header-primary"}` |
| `TRANSLATION_LITERAL` | A text that can be translated. | `{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Custom"}}` |
| `DATA_OUTPUT_BINDING` | The output of a data resource. | `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["rest_api_1","output"]}}` |
| `STATE_BINDING` | A client state parameter. | `{"type":"STATE_BINDING","binding":{"address":["favorites"]}}` |
| `CONTEXT_BINDING` | A page property, an experience property or session data. | `{"type":"CONTEXT_BINDING","binding":{"address":["user","firstName"],"category":"session"}}` |
| `REPEATER_ITEM_BINDING` | The current item of a repeater. | See 7.11 |
| `CLIENT_TRANSFORM` | A formula. | Operators `IF`, `LEN`, `CONCAT`, `INDEXOF`, `EMPTY`, `STRING` |
| `CLIENT_TRANSFORM_SCRIPT` | A script that returns the value. | `{"script":{"apiVersion":"2.0.0","inlineScript":null,"scriptSysId":"9c7539a8..."},"type":"CLIENT_TRANSFORM_SCRIPT"}` |
| `BINARY`, `UNARY` | A comparison or a logical operation. | Operators `EQUAL`, `OR`, `NOT_EQUAL`, `AND`, `NOT` |
| `MAP_CONTAINER`, `LIST_CONTAINER` | An object or an array of typed values. | |
| `CLIENT_RESPONSIVE_QUERY` | A value that differs per breakpoint. It wraps one typed value as `default` and one per `queryId`. | See 7.6.7 [GH] [PDI] |

[SHARE] [GH]

A node with a preset usually has `"propertyValues":{}`. The preset supplies the values. [GH]

Every `TRANSLATION_LITERAL` message is also listed in `sys_ux_macroponent.required_translations` of the page. [SHARE] The example above has `code` = `null`. The builder of UI Builder 30.1.12 fills `code` by a pattern. Section 7.3.6 gives the pattern (test B1-06). [TEST]

### 7.3.4 Slots on a page

A child node names the slot it sits in with the key `slot`. The slot name must be one of the `availableSlots` of the parent component.

- A child of a Container has `"slot":null`. The Container has one slot, `@default`. [SHARE] [PDI]
- A child of Resizable panes has `"slot":"left"` or `"slot":"right"`. [GH]
- A child of a Custom popover has `"slot":"content"`. [PDI]
- A child of a tab viewport has `"slot":"<tab id>"`. [GH]
- A component in an Input has `"slot":"start"` or `"slot":"end"`. [SHARE] [VID qZfch57NrbY 27:19]

A speaker defines a slot this way: "a slot is just a place in a component where you can add another component". [VID Akpc0xarW6s 61:40] The stage shows named slots of a component, and a builder can drop a component into one. [VID cXkMWtMmHL8 16:25]

Old pages also use `slot` at the top level. There the layout lists slot names, and a root node picks one with `"slot":"Main"`. Section 7.6.5 shows this shape. [GH]

**`overrides.layout` empties named slots.** A hand-made page of 2026-11-28 used two custom components with named slots: a Drawer (`header`, `content`, `footer`) and a Clickable Wrapper (`content`). [TEST]

- First form: children in `overrides.composition`, each with its `slot`, and an `overrides.layout` on the parent node. Every slot was empty at run time. The run time put all children into one `sn-layout` element. That element was the only child of the component and had no `slot` attribute.
- Second form: the same node with `overrides.layout` removed. The children were direct children of the component, and every slot filled.
- So for a parent with named slots, write no `overrides.layout`. The stock Custom popover of section 7.14 has this form: one child with `slot` "content" and no `overrides.layout`.
- This was first a test on a hand-made page. Test UIBS-40 then read what UI Builder 30.1.12 writes, by clicks and Save. [TEST]

**What the builder writes for slots (test UIBS-40).** [TEST] The page held the custom Drawer, the custom Clickable Wrapper, stock Resizable panes and a stock Card base container with a Card base header.

| Parent | `overrides` keys the builder writes | Children and their `slot` |
|---|---|---|
| Drawer (named slots) | `composition` only | `"header"`, `"footer"`, `"content"` |
| Clickable Wrapper (named slot) | `composition` only | `"content"` |
| Resizable panes (named slots) | `composition` only | `"left"`, `"right"` |
| Card base header (named slots, nested) | `composition` only | `"identifier"`, `"metadata"` |
| Card base container (default slot) | `composition` and `layout` | `slot: null` |

- For a parent with named slots the builder writes `overrides.composition` only, with `slot:"<name>"` on each child, and no `overrides.layout`.
- At run time every child sat in its slot: each was a direct child of the component, assigned to its slot, and visible. So the rule above is confirmed by the builder too.
- For a default-slot parent the builder writes `overrides.layout` with `type` `flex` and `display:flex` in its styles, and the child gets `slot: null`.
- Every node carries the key `slot`. It is `null` on a top-level node and on a child of a default-slot parent.
- The two headings in the Card base header slots were assigned to their slots, but rendered with a height of 0. The cause was not looked into. It may be a property of the card header. [UNSURE]

The `overrides.layout` that the builder wrote for the Card base container:

```json
{"default":{"children":null,"items":[{"element_id":"card_base_header_1"}],"root":null,
  "rules":null,"styles":{"display":"flex","flex-direction":"column"},
  "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.1.0"}
```

### 7.3.5 Bundles

A bundle is a packaged group: a controller, member components and event targets. UI Builder drops it on the page as one unit. [GH]

The page lists its bundles in `sys_ux_macroponent.bundles`:

```json
[{"definitionId":"69785d8f4725211030576848946d43e3","instanceId":"recordlist_1","name":"Record List 1","useByReference":false}]
```

[SHARE] [PDI] The `definitionId` is the sys_id of a macroponent with `category = bundle`. On our instance `69785d8f4725211030576848946d43e3` is "Record List". [PDI]

UI Builder copies the members of the bundle into the page. It tags each copy.

- A node: `"bundleLink":{"bundleInstanceId":"recordlist_1","elementType":"root","originalElementId":"list_bundle"}`. Other nodes have `"elementType":"member"`. [SHARE]
- A data entry: `"bundleLinks":[{"bundleInstanceId":"recordlist_1","elementType":"controller","originalElementId":"list_controller"}]`. [SHARE]
- An event target: `"bundleLinks":[{"bundleInstanceId":"recordlist_1","elementType":"eventMappingTarget"}]`. [SHARE]

Eleven toolbox rows on our instance point to a bundle macroponent. [PDI]

- Record list
- Form (macroponent "Form Record Page")
- Activity stream compose with modeless dialog
- Six Playbook layouts
- CMDB Map
- On Demand Report Bundle Component

The modeless dialog uses the separate category `modeless_dialog_bundle`. [PDI]

The editor toolbox shows nine of these rows as bundles (test B1-06). [TEST] They are Form, Record list, the six Playbook layouts and Activity stream compose with modeless dialog. CMDB Map and On Demand Report Bundle Component have `internal_component` = `true`. The toolbox hides them. [TEST]

Test B1-10 added the Form bundle and the Record list bundle in UI Builder 30.1.12. [TEST] The builder writes `instanceId` as a counter for the page: `"_1"`, then `"_2"`. The older samples above have names such as `"recordlist_1"`. Each entry also has `name`, such as "Form 1". Chapter 8, section 8.5.10 has the full result.

Test B1-06 added all nine bundles. [TEST] The builder writes three things for each bundle.

- The page field `sys_ux_macroponent.bundles` gets `{"definitionId": <bundle sys_id>, "instanceId": "_1", "name": "<label> 1", "useByReference": false}`.
- Each node of the bundle gets `bundleLink` with `bundleInstanceId`, `elementType` (`"root"` or `"member"`) and `originalElementId`.
- Each controller of the bundle goes to `sys_ux_macroponent.data` with the key `bundleLinks`. This key is a list.

Overlay members of a bundle are composition nodes too. Examples are the Modal Container viewport and the Reference Info Popover. The page layout items do not name them. [TEST]

**The dialog "Select configuration for ...".** Three bundles opened this dialog: Form, Playbook Stacked Vertical and Activity stream compose with modeless dialog. [TEST] With the preselected option and **Done**, the builder did three more things.

- It added 11 page properties to `sys_ux_macroponent.props`.
- It set `sys_ux_app_route.fields` to `table,sysId`.
- It set `sys_ux_app_route.optional_parameters` to `query,views,activityLogs,extraParams,fields,screen,selectedTabIndex,userPrefs,sysparmView`.

It also filled the test values. On one page the tester closed the dialog with Escape. The builder still added the bundle and its Form Controller. It added no URL parameter. [TEST] So a bundle can change the route row, not only the page row. Chapter 3, section 3.8 describes the two route fields.

A video describes the list bundle as "a group of components and a controller". Most workspace list pages use it. [VID _-SpcwCjVpU 29:00] A second video notes that adding a Form brought in a viewport modal and a popover. [VID QjHOqdHRybk 58:48]

`sys_uib_bundle_extension` can hold changes to a bundle. It has `bundle`, `description` and `modifications`. The table is empty on our instance. [PDI]

### 7.3.6 What the builder writes for a new node (test B1-06)

Test B1-06 added all 196 toolbox entries and the 10 layouts in UI Builder 30.1.12. Then it read each node back. [TEST] The test shows what the builder writes on Save. It did not run the pages at runtime. Appendix E has the full catalogue, so this section gives only the rules.

**The 9 keys.** The builder wrote 197 single nodes. 153 of them have exactly 9 keys.

| Key | What the builder writes |
|---|---|
| `definition` | `{"id": <sys_id of the sys_ux_macroponent row>, "type": "MACROPONENT"}` |
| `elementId` | The id by the rule below. |
| `elementLabel` | The toolbox label, a space and a number, such as "Button 1". |
| `eventMappings` | `[]` |
| `isHidden` | `{"type":"JSON_LITERAL","value":null}` |
| `preset` | `null` |
| `propertyValues` | One key for each property of the definition. |
| `slot` | `null` |
| `styles` | `null`. A container gets an object. |

[TEST]

- 27 nodes have 8 keys. They have no `preset` key, because the component has no preset.
- 17 nodes have more than 9 keys. A node adds `overrides` when it holds a child or slot content.
- Contextual sidebar and Tabs add `overrides`, `extensionPoints` and `items`.
- A column layout adds `overrides` and `scratchPad`. A Conditional renderer adds `conditionals`.
- An empty slot writes nothing.
- No plain node has `isHero` or `isNonDestructive`. So the 13-key node of the Share sample is an older form.

The catalogue file of the test gives 27 nodes with 8 keys. The result note of the test says 28. We use the count of the catalogue. [TEST]

**Every property, with its default.** The builder does not write a small node. It writes every property of `sys_ux_macroponent.props` of the definition. It also writes the properties that nobody changed. 178 of 184 plain nodes have exactly the key set of the definition. [TEST]

| Value type | When the builder writes it |
|---|---|
| `JSON_LITERAL` | A plain value. The value is the default of the definition. |
| `TRANSLATION_LITERAL` | A property that is marked translatable. The value has `code`, `comment` and `message`. |
| `MAP_CONTAINER` | A JSON object default that holds translatable text. The builder wraps each key again. |
| `LIST_CONTAINER` | A JSON list default that holds translatable text. The builder wraps each item again. |

[TEST] A few defaults are bindings: `CONTEXT_BINDING`, `STATE_BINDING` or `CLIENT_RESPONSIVE_QUERY`. Appendix E, section E.2, counts each type.

**The `code` of a `TRANSLATION_LITERAL`.** The builder writes `code` by this pattern:

```
global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>
```

The `message` is the default text. The `comment` is an empty string. [TEST]

**Inheritance through `extends`.** A definition can name a parent in `sys_ux_macroponent.extends`. Then the builder also writes the properties of the parent. Single score has 12 properties of its own, and its node has 115 property keys. Catalog Item has 15 of its own and 22 keys. [TEST]

**The `elementId` rule.** Take the toolbox label. Make it lower case. Replace each character that is not a letter or a digit with `_`. Add `_` and a number. [TEST]

| Toolbox label | `elementId` |
|---|---|
| Heading | `heading_1` |
| Now Trigger - Create | `now_trigger___create_1` |
| Analytics Q&A | `analytics_q_a_1` |
| Email composer (mini) | `email_composer__mini__1` |

**The three built-in elements.** Viewport, Conditional renderer and Repeater have no `sys_ux_macroponent` row. Their `definition` uses a type name as the id. [TEST]

```json
{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}
{"id":"CONDITIONAL","type":"CONDITIONAL"}
{"id":"REPEATER","type":"REPEATER"}
```

**Events.** The editor lists an event of `sys_ux_macroponent.dispatched_events` only when its `sys_ux_event` row exists. 25 of 1,781 references in the definitions point to no row. Appendix E, section E.5, lists the 25. [TEST]

**The page layout.** Each item of the page layout is `{"element_id": "<id>"}` only. Every Save also inserted one `sys_uib_screen_test_values` row with `macroponent` set. [TEST]

**What the editor needs (test UIBT-102).** The runtime renders a node with only `elementId`, `definition` and one property. [TEST] But the editor rule "Remove orphaned page event handlers" reads the key `eventMappings` on every node. A node without the key gives one error in the editor console on each open. A Save does not repair it: the Save adds only `preset` and the default property values. [TEST] So write `"eventMappings": []` on every node. Chapter 4, section 4.15.2 has the detail.

## 7.4 The out-of-box components by family

This section lists the components that the toolbox table offers on our instance. The instance is a developer instance with many plugins. Another instance can have more or fewer rows.

The numbers:

- `sys_uib_toolbox_component` has 471 rows. [PDI] Test B1-06 later counted 473 rows. [TEST]
- 230 rows have `internal_component = false`. [PDI] The toolbox shows 193 rows and 3 built-in elements (test B1-06, section 7.1.2). [TEST]
- Appendix E lists every row with its properties, events and slots. Use it as the full catalogue.
- The rows point to 469 different macroponents. One row has an empty `macroponent`. [PDI]
- The rows by macroponent category: `component` 262, `primitives` 126, `primitive` 39, `bundle` 11, `client_state_data_broker` 7, `modal` 6, `Component` 6, `viewport` 3, `page` 2, `shared` 2, `PRIMITIVE` 2. [PDI]
- One row each has `popover`, `modeless_dialog`, `modeless_dialog_bundle`, `ai` and an empty category. [PDI]

Each table below gives the toolbox label, the custom element tag, the macroponent sys_id, the main properties and the events. The property names are the `name` values in `sys_ux_macroponent.props`. The event names are `sys_ux_event.event_name` values. On a page the event API name has the scope in front, as section 7.2.7 explains. All rows in these tables are [PDI] unless a cell says otherwise.

The macroponent sys_id is the value that a page writes in `definition.id`. The same sys_ids appear in Share update sets and community repositories from other instances. [SHARE] [GH] So these sys_ids are the same on every instance that has the component.

Many components share a few property patterns.

- `configAria` is a JSON object of ARIA attributes. One video says most components have it. [VID p6mWrFEmpC0 24:42]
- A `manage<Name>` property sits next to a state property. Examples are `manageValue` with `value`, `manageChecked` with `checked` and `manageSelectedItems` with `selectedItems`. The notes do not explain the pattern. [UNSURE]
- `size` is a choice of `sm`, `md` and sometimes `lg`.
- `label`, `helperContent`, `required`, `optional`, `invalid` and `messages` appear on input components.

### 7.4.1 Containers and layout

| Toolbox label | Tag | Macroponent sys_id | Properties | Slots | Events |
|---|---|---|---|---|---|
| Container | `now-uxf-page-simple-container` | `d356d14b6e293a3020a244b63d278d8f` | `ariaRegionName`, `includeAriaHeading`, `ariaRegionHeadingLevel` (1 to 6), `type` (`section`, `article`, `header`, `footer`, `aside`, `address`, `main`), `ariaRole`, `hideEmptyStateUi` (default `true`), `slotWrapperBehavior` (`fullheight`, `contents`) | `@default` | none |
| Grid Container | same row as Container | `d356d14b6e293a3020a244b63d278d8f` | same | `@default` | none |
| Stylized Container | `now-uxf-page-container` | `80653115e23949b501e719ae9b0b42a6` | `label`, `bare`, `type` (`default`, `visualizations`), `bgvar`, `border`, `canCollapse`, `collapsed`, `enableResizable`, `defer` and more | `@default` | `NOW-UXF-PAGE-CONTAINER#COLLAPSED_SET`, `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Resizable panes | `now-resizable-panes` | `07b0bb09419d26f0af681796bc548f19` | `panesPosition` (`left-right`, `top-bottom`, `left-right-split-stack`), `splitStackMode`, `defaultDisplayedPane` (`left`, `right`, `top`, `bottom`, `both`), `defaultDividerPosition` (default 50), `leftPaneConstraints`, `rightPaneConstraints`, `topPaneConstraints`, `bottomPaneConstraints`, `displayDividerButton`, `actionBar`, `bare` | `left`, `right`, `top`, `bottom` | `NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED` (payload `dividerPosition`), `NOW_RESIZABLE_PANES#PANE_DISPLAYED#CHANGED` (payload `displayedPane`), `NOW_RESIZBLE_PANES#DIVIDER_BUTTON#CLICKED` |
| Collapse | `now-collapse` | `297daccbb5868323fe1436e1c2238a4b` | `expanded` (default `true`), `ariaHidden` | `@default` | none |
| Accordion (internal) | `now-accordion` | `82706d443c30909f8c994c09af16214f` | `expandSingle`, `size`, `headingLevel`, `triggerIcon`, `hideDividers` | `@default` | none |
| Accordion Item (internal) | `now-accordion-item` | `314aa7dd747d12938bb84b08191b4b30` | `header`, `caption`, `disabled`, `expanded` | `identifier`, `metadata`, `content` | `NOW_ACCORDION_ITEM#EXPANDED_SET` |

The event name `NOW_RESIZBLE_PANES#DIVIDER_BUTTON#CLICKED` has no second "A" in "RESIZBLE". This is the stored value. [PDI]

Resizable panes has more properties than the table shows. They are `singleColumn`, `disabled`, `actionBarConfig`, `dividerButtonConfig`, `dividerStyles` and seven label properties for ARIA and the tooltip. [PDI] Each pane constraint has the type `string` and the default `{"minRatio": 20, "minPixels": 100}`. [PDI] An early video guessed that the panes were left and right only. [VID bv0gbgIizDc 9:29] The `panesPosition` choices show a top and bottom mode too. [PDI]

The Container is the most used component. It is 343 of 883 nodes in the Share sample. [SHARE] A workspace page on our instance sets these values on a container: `type` `"section"`, `hideEmptyStateUi` `true`, `slotWrapperBehavior` `"fullheight"`. [PDI]

Speakers give this advice. "Containers are components, everything's a component." Start every page and every slot with a container. [VID Akpc0xarW6s 61:40] [VID bv0gbgIizDc 8:42] No limit on nested containers is known. [VID qZfch57NrbY 14:01]

In a later release the Container left the component list. The add dialog offers container layouts in the Layouts section. A speaker says: "There was a component called container; this is what has replaced it." [VID OwlxigbrcMU 25:38]

The record on the page is still a node with the Container macroponent. [SHARE]

Column layouts are not in the toolbox table. Section 7.6.6 describes how the page stores them.

### 7.4.2 Text and headings

| Toolbox label | Tag | Macroponent sys_id | Properties | Events |
|---|---|---|---|---|
| Heading | `now-heading` | `1f6e0643eca7a637e36bd7833549ec9e` | `label`, `variant` (`header-hero`, `header-primary`, `header-secondary`, `header-tertiary`, `title-primary`, `title-secondary`, `title-tertiary`; default `header-primary`), `level` (1 to 6), `align` (`start`, `center`, `end`, `justify`), `wontWrap`, `hasNoMargin` | none |
| Stylized text | `now-stylized-text` | `4335ba6dca80378f7ba7a67cd6667bec` | `text` (default "Let's workflow it."), `tag` (`div`, `h1`, `h2`, `h3`, `h4`, `h5`, `p`, `pre`, `span`; default `h1`), `css` (default `* { }`), `configAria` | none |
| Rich text | `now-rich-text` | `2d56f06d55f46bbd4e79b5e624beb940` | `html` | none |
| Text link | `now-text-link` | `abe7db0526ec8705a0eff03521febfa3` | `label` (default "Link"), `href` (default `https://www.servicenow.com/`), `opensWindow`, `download`, `variant` (`primary`, `secondary`), `underlined`, `iconStart`, `iconEnd`, `iconSize`, `showTooltip` | `NOW_TEXT_LINK#CLICKED` |
| Label value | `now-label-value-inline` | `bb63b710d208796b7ceaab7812bddef1` | `label`, `value`, `reversed`, `truncated` | none |
| Label value stacked | `now-label-value-stacked` | `cfdc0486addc8811fd5249eae681d12d` | `items`, `align` (`vertical`, `horizontal`, `horizontal-equal`), `size`, `itemMinWidth`, `truncated`, `delimiter` | `NOW_LABEL_VALUE_STACKED#TEXT_LINK_CLICKED` |
| Label value tabbed | `now-label-value-tabbed` | `07639c819178b528f1ece9228c9629b1` | `items`, `size`, `delimiter`, `labelWidth`, `wrapLabel` | `NOW_LABEL_VALUE_TABBED#TEXT_LINK_CLICKED` |
| Display value block | `now-display-value-block` | `c573bd7eec7d763a1009669c8c97825c` | `title`, `items`, `layoutType`, `delimiter`, `hideLabels`, `displayInline`, `maxLinesPerValue`, `rowsBeforeToggleShown` | `NOW_DISPLAY_VALUE_BLOCK#LINK_CLICKED` |
| Carousel text | `now-carousel-text` | not read | not read | not read |

Notes from the videos.

- The `level` of a Heading changes the semantic level only. It does not change the look. [VID Akpc0xarW6s 76:34] The Heading takes its look from the theme. Use Heading most of the time. [VID ak2cGXClaJ0 17:17]
- Stylized text gives full control: the HTML tag and its own CSS. It does not take mixed content, such as text plus an icon. [VID ak2cGXClaJ0 17:17] It has no click event. [VID f9LgeUoMEE0 3:14]
- A Stylized text with no `tag` renders as `h1`. [TEST] In prompt v1.3 test T3 (2026-11-30), path A set no `tag`, so the body text was larger than the Heading above it. Path C set `tag` `p`, and the text rendered as `p`. So set `tag` (for example `p`) for body text. The detail is in `tests/prompt-v1.3/T3/A/result.md` and `tests/prompt-v1.3/T3/C/result.md`.
- One report: an emoji in the text of a Stylized text component made the page load blank in the editor. The run-time page was fine. A revert of the macroponent version did not help, because a client script of the page (`sys_ux_client_script`) set the emoji again. The thread names the support article KB0967338, which we did not read. [COMM] ([thread](https://www.servicenow.com/community/developer-forum/ui-builder-page-corrupted-please-help-me-recover-it/m-p/1863875), 2022 to 2023, with replies of a ServiceNow employee) Test UIBW-09 did not reproduce it on UI Builder 30.1.12. [TEST] A Stylized text with the literal "Literal emoji: 😀 🚀 ❤️ 👨‍👩‍👧 end" was written with the Table API. A second one got an emoji text from `api.setState`. The row read back with every emoji intact. The runtime showed both texts. The editor opened with no repair prompt, and the stage showed the emoji. Test UIBS-41 closed the open part: it typed "UIBM X3 emoji 🐶✅ café" in a Heading label in the editor and saved in UI Builder. [TEST] The builder kept the text intact in the `TRANSLATION_LITERAL` `message` and in `required_translations`, and the runtime showed it. The report is from 2022 to 2023 and may be out of date.
- The `css` of a Stylized text takes real CSS rules, and it can change while the page runs. Test OPS-1 (2026-12-24), a native game of many pages on dev435256, showed this in desktop Chrome. [TEST]
    - A rule needs its own selector, such as `p { color: #1a1a1a; }` for `tag` `p`.
    - The first rule wins. The component puts its prefix before the first selector only. So put each property that matters in the first rule. A second `p` rule can only add properties that the first one does not set.
    - These parts draw: `@keyframes` and `animation`, transforms, gradients, shadows, `::before`, `::after`, `clip-path`, `mask`, `:host`, a background with an SVG data URI and `prefers-reduced-motion`. With `pointer-events: none` a click goes through to the part below.
    - A binding to client state works, and so does a binding to the item of a repeater (section 7.11.3).
    - A new text in `css` replaces the old one. A running animation starts again only when its **name** changes.
    - Start the text with a `p` rule. A first rule with `:host` or `@keyframes` gets the prefix `div ` and is lost. So `div p` is the real first rule, and it is stronger than a later plain `p`. [PDI]
    - One component can draw three pictures: `p::before`, `p::after` and `:host::after`. A long `box-shadow` list in `em` draws many square dots, for example `3em 2em #ff8a65,3.25em 2em #ff8a65`. A fish of about 60 dots was one component. [TEST PONDLIGHT]
    - A `font-size` on `:host` is overruled by the page. Put it on `p` or on `:host::after`. It can be a custom property that a Container above sets, such as `font-size:var(--u)` (section 7.7.4). [TEST PONDLIGHT]
    - `h1 { font-size: 14px; }` gave 32 px with `tag` `h1`. The component has a stronger rule of its own, `:host h1`. `h1:not(.none) { font-size: 14px; }` gave 14 px. [TEST AD2027]
    - A pause that also holds css animations: add `div p,div p::before,div p::after,:host::after{animation-play-state:paused!important}`. [TEST PONDLIGHT]
    - For less movement, write `div p` inside the media query, because of the first rule: `@media (prefers-reduced-motion:reduce){div p{animation:none}}`. Test PONDLIGHT has this text, but nobody turned the system setting on. [UNSURE]
    - `configAria` with `{"aria-live":"polite"}` puts `aria-live` on the tag, for a text that changes. [TEST PONDLIGHT] Nobody listened with a screen reader. [UNSURE]
    - Text that is higher than its box makes the component a stop for the Tab key, and it then takes the mouse press away from a card around it. We read this in the code. We did not see it. [UNSURE]
- Rich text renders an HTML value. The editor has **Edit HTML**. The value can also be bound to a field. [VID qZfch57NrbY 23:55] A debug trick binds the HTML to `JSON.stringify(api.state)`. [VID NjvDtO5U8X0 24:38]
- A Text link with a filled link property makes the browser load a new page. Leave the link empty to handle the click with an event handler. [VID SAydCzulFzk 1:35]
- A Heading adds space below its text. With `level` 1 it was 54 px high for 30 px of text, so 24 px came below the text, on top of the `gap` of the layout (tests PV110-T2 and PV110-T5, round 2). [TEST] The property `hasNoMargin` was not set, and its default is `false`. Nobody tried `true`. [UNSURE]

### 7.4.3 Buttons

| Toolbox label | Tag | Macroponent sys_id | Properties | Events |
|---|---|---|---|---|
| Button | `now-button` | `d37ce8abca89d02905fed903c8e34d8e` | `label` (default "Button"), `variant` (`primary`, `secondary`, `tertiary`, `primary-positive`, `secondary-positive`, `primary-negative`, `secondary-negative`, `primary-ai`, `secondary-ai`, `tertiary-ai`; default `secondary`), `size` (`sm`, `md`, `lg`), `disabled`, `active`, `icon`, `animatedIcon`, `tooltipContent`, `configAria`, `landmark` | `NOW_BUTTON#CLICKED` |
| Button bare | `now-button-bare` | `67d8bc45906c355a3100c0782f45487b` | `label`, `variant` (`primary`, `secondary`, `tertiary`), `size`, `disabled`, `iconStart`, `iconEnd`, `hideBlockPadding`, `showInlinePadding`, `highContrast` | `NOW_BUTTON_BARE#CLICKED` |
| Button iconic | `now-button-iconic` | `844d56291d91b330f2269558e3f47701` | `icon` (default `magnifying-glass-outline`), `variant`, `bare`, `size`, `disabled`, `hidePadding`, `tooltipContent`, `highContrast` | `NOW_BUTTON_ICONIC#CLICKED` |
| Button circular | `now-button-circular` | `35a44d929eb09776cebd167707481125` | `icon` (default `chat-fill`), `hasShadow`, `disabled`, `tooltipContent`, `variant` (`initial`, `ai`) | `NOW_BUTTON_CIRCULAR#CLICKED` |
| Button stateful | `now-button-stateful` | `0313682da64ddc3cca24c56f639e409d` | `icon`, `variant`, `selected`, `manageSelected`, `highlighted`, `configRole` (`button`, `radio`, `tab`), `tooltipContent` | `NOW_BUTTON_STATEFUL#SELECTED_SET` (payload `value`) |
| Split button | `now-split-button` | `601b7854918a645b0d8c7a3f7a901b55` | `label`, `variant`, `size`, `items`, `icon`, `disabled`, `opened`, `manageOpened` | `NOW_SPLIT_BUTTON#ACTION_CLICKED`, `NOW_SPLIT_BUTTON#ITEM_CLICKED` (payload `item`), `NOW_SPLIT_BUTTON#OPENED_SET` |
| Grouped button | `now-grouped-button` | `96172c21db304580697e8c9e76ac4c6f` | `items`, `select` (`single`, `multi`), `variant`, `size`, `selectedItems`, `manageSelectedItems`, `hideButtonLabel`, `fixedWidth` | `NOW_GROUPED_BUTTON#ITEM_CLICKED`, `NOW_GROUPED_BUTTON#SELECTED_ITEMS_SET` |

The Button has one event. Its label is "Button clicked". [PDI] [VID Akpc0xarW6s 53:30] On a page the source event is `sn_button.NOW_BUTTON#CLICKED`. It is the most used source event in the Share sample, with 52 uses. [SHARE]

The `variant` chooses which theme values the button uses. The theme defines what the values mean. [VID 3KDrbJK25FA 51:21] Do not put two primary buttons on one screen. [VID ak2cGXClaJ0 35:13] A later release adds the AI variants. [VID CwGXfXsxQdU 4:42]

The colours of a button can also change in one part of a page, with no theme. Section 7.7.4 has the way. [TEST PONDLIGHT]

A Button in a flex column does not stretch. Its host element fills the row, but the button that the user sees keeps its own size: 43 by 32 px for the labels "+" and "−" (test PV110-T2, round 2). [TEST]

Button iconic is a clickable icon. The Icon component is not clickable. [VID Lmdcura6wz4 40:12]

A Button `label` can hold a character outside ASCII. [TEST] In prompt v1.3 tests T2 and T11 (2026-11-30), a counter page had a "−" button, the minus sign U+2212. The label was stored in `composition` as the JSON escape `−`. It worked on both paths, the update set (path A) and the Fluent install (path C). The button showed a real minus sign, and its text was code point 2212. The heading showed a negative count with an ASCII hyphen ("-1"); that is the number format of the platform. The detail is in `tests/prompt-v1.3/results-T1-T2-T11.md`.

### 7.4.4 Inputs and selection

| Toolbox label | Tag | Macroponent sys_id | Main properties | Slots | Events |
|---|---|---|---|---|---|
| Input | `now-input` | `bb0f92e8d7eff1590624bfe69d316f23` | `label`, `value`, `manageValue`, `name`, `placeholder`, `type` (`email`, `ip`, `number`, `text`), `required`, `readonly`, `disabled`, `minlength`, `maxlength`, `min`, `max`, `step`, `pattern`, `helperContent`, `invalid`, `messages`, `maskConfig` | `start`, `end`, `label-start`, `label-end`, `label-inline`, `caret` | `NOW_INPUT#VALUE_SET` (payload `name`, `value`), `NOW_INPUT#INPUT` (payload `name`, `data`, `fieldValue`), `NOW_INPUT#ENTER_KEYDOWN`, `NOW_INPUT#INVALID_SET`, `NOW_INPUT#SELECTION_CHANGED` |
| Input password | `now-input-password` | `0a530a398537e35bae12515e081fb62b` | as Input, plus `disableUnmask`, `requirements`, `compact` | label slots | `NOW_INPUT_PASSWORD#VALUE_SET`, `#INPUT`, `#INVALID_SET` |
| Input phone | `now-input-phone` | `838ba46920544c30b09458bec4acf33c` | as Input, plus `number`, `countryCodes`, `selectedCountryCode` | label slots | `NOW_INPUT_PHONE#VALUE_SET`, `#INPUT`, `#INVALID_SET`, `#BUTTON_CLICKED`, `#COUNTRY_CODE_SET` |
| Input URL | `now-input-url` | `b14f0ac8bb74ad073bee48ebdc206756` | as Input | label slots | `NOW_INPUT_URL#VALUE_SET`, `#INPUT`, `#INVALID_SET` |
| Textarea | `now-textarea` | `d667a5e769598b2e5c6e92ebe73394f6` | `label`, `value`, `manageValue`, `placeholder`, `rows`, `cols`, `maxlength`, `autoresize`, `autoresizeRowsLimit`, `resize` (`both`, `horizontal`, `none`, `vertical`), `showCounter`, `color` | `start`, label slots, `caret` | `NOW_TEXTAREA#INPUT`, `NOW_TEXTAREA#VALUE_SET`, `NOW_TEXTAREA#INVALID_SET`, `NOW_TEXTAREA#SELECTION_CHANGED` |
| Checkbox | `now-checkbox` | `b5ef11d7766e63aea1a8113e8360b276` | `label`, `checked` (`true`, `false`, `indeterminate`), `manageChecked`, `name`, `disabled`, `readonly`, `required`, `labelPosition` | `label-inline`, `label-start` | `NOW_CHECKBOX#CHECKED_SET` (payload `name`, `value`), `NOW_CHECKBOX#INVALID_SET` |
| Toggle | `now-toggle` | `aad020b8b826fc5b585082458b66ea33` | `checked`, `manageChecked`, `disabled`, `label`, `labelPosition`, `size`, `fullWidth` | `label-inline` | `NOW_TOGGLE#CHECKED_SET` (payload `value`) |
| Radio buttons | `now-radio-buttons` | `7c55543779712b34de393138bc014575` | `options`, `value`, `manageValue`, `name`, `layout` (`vertical`, `horizontal`), `label`, `required` | label slots | `NOW_RADIO_BUTTONS#VALUE_SET`, `NOW_RADIO_BUTTONS#INVALID_SET` |
| Dropdown | `now-dropdown` | `22c67d9a1e515fef66442e1469bed3a2` | `items`, `selectedItems`, `manageSelectedItems`, `select` (`single`, `multi`, `none`), `placeholder`, `variant`, `bare`, `size`, `search` (`none`, `managed`, `initial`, `contains`), `icon`, `hideCaret`, `opened`, `label` | `trigger-content` | `NOW_DROPDOWN#ITEM_CLICKED` (label "Item selected", payload `item`), `NOW_DROPDOWN#SELECTED_ITEMS_SET` (payload `value`), `NOW_DROPDOWN#OPENED_SET`, `#LIST_VISIBLE`, `#LIST_HIDDEN`, `#ACTIVE_ITEM_SET` |
| Select | `now-select` | `8592cf18d86865b5e96975a1294ed7a4` | `items`, `selectedItem`, `manageSelectedItem`, `label`, `search`, `required`, `disabled`, `readonly`, `helperContent`, `invalid` | `start`, `end`, label slots | `NOW_SELECT#SELECTED_ITEM_SET` (label "Item selected", payload `value`, `item`), `NOW_SELECT#SEARCH_TERM_SET`, `#INVALID_SET`, `#LIST_VISIBLE`, `#LIST_HIDDEN` |
| Typeahead | `now-typeahead` | `095242e0cab6bcbaa95ff93cf7c4f952` | `items`, `selectedItem`, `value`, `search` (`managed`, `initial`, `contains`), `label`, `placeholder`, `name` | `start`, `end`, label slots | `NOW_TYPEAHEAD#SELECTED_ITEM_SET`, `NOW_TYPEAHEAD#VALUE_SET` (label "Text entered"), `#ENTER_KEYDOWN`, `#INVALID_SET`, `#LIST_VISIBLE`, `#LIST_HIDDEN` |
| Typeahead multi | `now-typeahead-multi` | `71f1524f8add06dff994f183471bfa7c` | as Typeahead, with `selectedItems`, `disableAutoClose` | as Typeahead | `NOW_TYPEAHEAD_MULTI#SELECTED_ITEMS_SET`, `#VALUE_SET`, `#ENTER_KEYDOWN`, `#INVALID_SET` |
| Search input | `sn-search-combobox` | `ce26d6793802478648556dc1f88fe020` | `searchTerm`, `searchContextConfigId`, `placeholder`, `placement` (`header`, `body`), `disableAutocomplete`, `size` | none | `SN_SEARCH_COMBOBOX#SEARCH_EXECUTED`, `#NAVIGATION_EXECUTED`, `#SEARCH_CLEARED`, `#SUGGESTIONS_RECEIVED`, `#SUGGESTIONS_FAILED`, `#UTTERANCE_CLICKED` |
| Pill | `now-pill` | `0ae8d8d41322ecc6dc1e0f0685560945` | `label`, `size`, `interaction` (`none`, `select`), `canDismiss`, `selected`, `icon`, `avatarProps` | none | `NOW_PILL#SELECTED_SET`, `NOW_PILL#DISMISSED` |
| Pill list | `now-pill-list` | `77f10a6e92271673a641ba56eb899bf3` | `title`, `pills`, `maxPillLimit`, `headingLevel` | none | `NOW_PILL_CLICKED` |
| Color picker | `now-color-picker` | `efe03edd7f58fab9309f540feffcdd13` | `palette`, `selectedColor`, `customColors`, `showCustomColors` | none | `NOW_COLOR_PICKER#SELECTED_COLOR_SET`, `#SAVE_CLICKED`, `#CANCEL_CLICKED` |
| Star rating | `sn-star-rating` | `1370c8f32bc144533d453b80cd9d6c3b` | `rating`, `stars`, `size`, `readOnly` | none | `SN_STAR_RATING#SUBMITTED` |
| Checklist | `now-checklist` | `87776a31e5ac5c9408354f9379a4a9a1` | `checklistData`, `checklistEditOptions`, `allowEditing`, `size`, `prefixType` | none | `NOW_CHECKLIST#ITEM_CLICKED`, `#ITEM_ADDED`, `#ITEM_EDITED`, `#ITEM_DELETED`, `#LIST_REORDERED`, `#SAVE_CLICKED` |
| List selector | `sn-list-selector` | `40d5f587845a940eac41d51b2a697c35` | `mode`, `tableName`, `items`, `selectedItems`, `availableLabel`, `selectedLabel` | none | `SN_LIST_SELECTOR#SELECTED_ITEM_SET`, `#ITEM_SELECTED`, `#SEARCH_TERM_SET` |
| Flyout Menu | `now-flyout-menu` | `5ea838b7c7d91ab9e5b3d978d5fd79f2` | `items`, `selectedItems`, `opened`, `size`, `listHeader` | `trigger` | `NOW_FLYOUT_MENU#OPENED_SET`, `NOW_FLYOUT_MENU#SELECTED_ITEMS_SET` |

Item shapes from the videos.

- Dropdown and Select items are objects with `id` and `label`. [VID Kg8iH-03ans 1:05] [VID WsJ4SX35LPA 10:33] Wrong keys such as `sys_id` and `name` give empty entries. A plain string renders nothing. [VID 06CGO3sGKBI 32:34]
- Select and Typeahead items can also carry `sublabel` and avatar properties. [VID QrTc8PTOHmc 1:36]
- A reconstructed example of Dropdown items: `[{ "id": "default_view", "label": "Default view" }, { "id": "note_view2", "label": "Second note view" }]`. [VID OJ2_ee-Tk-w 1:39]
- The selected value of a Dropdown arrives as an array in the payload. [VID Kg8iH-03ans 1:05]

Behaviour notes.

- The **Required** toggle of an Input only adds the asterisk and the red state. It does not block anything. [VID Pp3uUdTHtQ0 9:00]
- The identifier property of an Input becomes `name` in the event payload. [VID qZfch57NrbY 27:19]
- "Input value set" fires when the field loses focus. [VID D_1qP3bbP34 17:44] The stored label of `NOW_TEXTAREA#VALUE_SET` is "Focus moved". [PDI]
- A button can sit in the `end` slot of an Input. [VID qZfch57NrbY 27:19]
- The out-of-box Form component handles mandatory fields. A form built by hand from inputs must do it with handlers. [VID Pp3uUdTHtQ0 5:44]
- `NOW_INPUT#INPUT` of an Input comes a moment after the last letter. In test OPS-1 a quick press on a button found the old text. [TEST] The code waits 250 ms after the last key. [PDI] The event of the Enter key brings the text itself. For a button, look at the state again after about 600 ms, or map `VALUE_SET` to the state. In test PV110-PROBE a page that mapped only `INPUT` refused good text when Save was pressed at once. With `VALUE_SET` the same press saved the full text. [TEST]
- **A required Input that the user empties sends no `NOW_INPUT#VALUE_SET`** (test PV110-T4, `tests/prompt-v1.10/T4/A/result.md`). [TEST] When the user leaves the empty field, it sends `NOW_INPUT#INVALID_SET` with `{value: true, fieldValue: ''}` and `NOW_INPUT#INPUT` with `{fieldValue: ''}`. With text, leaving the field sends `INVALID_SET` with `{value: false}` and then `VALUE_SET`. So a page that maps only `VALUE_SET` to its state keeps the deleted text. The field said "Field is required", and Save still made an incident with the old text, on both paths. The rule in the code: the field sends `VALUE_SET` only when its property `invalid` is false and the text is not the present `value`. A required empty field is invalid. (Test PV110-PROBE read this and saw it in the events.) [PDI] [TEST]
- **The way out: `manageInvalid` `true` and `invalid` `false`.** Keep `required` `true` and the one mapping of `VALUE_SET` to the state. The component then does not set `invalid` itself, so `VALUE_SET` comes also with an empty text. [PDI] [TEST] Test PV110-PROBE tried this form with typing, deleting, cut and paste, a double click on Save and a modal that opens again. Save never sent a deleted text. Round 2 of PV110-T4 used the form on both paths, and it held. [TEST] The JSON is below this list.
    - The star of a required field stays. The red line "Field is required" does not come, so the Save script must check for an empty text and tell the user.
    - Text that breaks `pattern`, `minlength` or the `type` then also comes as `VALUE_SET`. The Save script must check it. We read this in the code only. [PDI]
    - Do not bind `invalid` to a state such as "please fill this". By the code, `VALUE_SET` then stops again. [PDI] Not tested. [UNSURE]
    - Three other forms also stopped the fault: a mapping of `INVALID_SET` with its `fieldValue`, alone or beside `VALUE_SET`, and `required` `false`. With `INVALID_SET` the red line comes and moves Save by about 12 px in a modal and 25 px on a page. With `required` `false` there is no star. `VALUE_SET` and `INPUT` together failed: after a pause of one second and a delete, Save sent the deleted text. [TEST]
- **Textarea has the same rule, the same 250 ms and the same way out** (test PV110-PROBE). It sends `VALUE_SET` each time the user leaves it, also with no change. [PDI] [TEST] Input URL and Input password have the rule of Input in the code. [PDI]
- An Input URL sends each letter 5 to 23 ms after the key press (test OPS-1). [TEST] It shows "URL is invalid" when the field loses focus. To use it for free text, set `manageInvalid` `true`, `invalid` `false`, `manageValue` `true` and an empty `value` from the first draw. The message then stayed away. [TEST] In a hidden Container it hears letter keys for the whole page (chapter 6, section 6.19.11). [TEST PONDLIGHT] It loses the focus when `value` changes from outside, also when the new value is the typed text. [TEST AD2027]
- An item of `pills` in a Pill list has the keys `pillText` and `pillValue`: `[{"pillText":"DNS","pillValue":{"id":"dns"}}]`. We read this in the code and in stock rows. In test OPS-1 the keys `label` and `value` drew nothing and gave no message. [PDI] [TEST]

The three properties of a required Input or Textarea that also reports an empty text (test PV110-PROBE): [TEST]

```json
{"required":{"type":"JSON_LITERAL","value":true},"manageInvalid":{"type":"JSON_LITERAL","value":true},
 "invalid":{"type":"JSON_LITERAL","value":false}}
```

### 7.4.5 Date and time

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Date-Time | `now-date-time` | `d55a7d371eb1cb0b10c4be0e368a6352` | `type` (`date`, `date-time`, `time`, `month`, `year`, `quarter`, `week-year`), `value`, `manageValue`, `label`, `format`, `hideAdjacentDates`, `firstDayOfWeek` (0 to 6), `disableWeekends`, `weekendDays`, `disabledItems`, `footerActions`, `yearRange` | `NOW_DATE_TIME#VALUE_SET` (payload `name`, `value`, `type`, `format`, `date`, `isoDate`), `#INPUT`, `#ENTER_KEYDOWN`, `#INVALID_SET`, `#OPENED_SET`, `#FOOTER_ACTION_CLICKED` |
| Date-Time-Interval | `now-date-time-interval` | `a4ab0740b9780b40880be06440505ad8` | as Date-Time, with `valueStart`, `valueEnd`, `labelStart`, `labelEnd`, `gap` (`sm`, `md`, `lg`), `adaptive` (`adaptive`, `vertical`), `enableSameDay`, `enablePresets`, `customPresets` | `NOW_DATE_TIME_INTERVAL#VALUE_START_SET`, `#VALUE_END_SET`, `#INVALID_SET`, `#CUSTOM_PRESETS_SET` |
| Mini Calendar | `now-record-mini-calendar` | `9ef7c1a988f49ecd9ffa089a0e24c299` | `value`, `label`, `format`, `firstDayOfWeek`, `timePicker`, `readOnly`, `required` | `NOW_RECORD_MINI_CALENDAR#VALUE_CHANGED`, `#ON_OK`, `#ON_CANCEL` |

A documentation video describes the options. They are: hide adjacent dates, the first day of the week, disabled dates, stacked interval inputs and the gap between them. [VID UpYPilXnzpo 1:06] The time-only type has no picker in that video. [VID UpYPilXnzpo 0:12] A later video shows one typed time field. [VID WdDIT1QM7JM 8:55]

Early releases had no date input outside a form. [VID ak2cGXClaJ0 52:25] A later release added a date component and a date range component. A picker for a reference field was still missing then. [VID PdfKkQXckoU 21:20]

### 7.4.6 Images, icons and media

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Image | `now-image` | `15fe506403f8a98575b6df59008ea8f1` | `src` (default `/now-image-placeholder.jpg`), `sources`, `fit` (`fill`, `contain`, `cover`, `scale-down`, `none`), `position`, `width`, `height`, `alt`, `href` | `NOW_IMAGE#CLICKED` |
| Icon | `now-icon` | `33eaddad37cf901283bbdc7a574773b9` | `icon` (default `circle-question-outline`), `size` (`sm`, `md`, `lg`, `xl`), `supportRtl` | none |
| Animated Icon | `now-icon-animated` | not read | not read | not read |
| Avatar | `now-avatar` | `211969ddfcc5e7050fcfa6cc019e9c8f` | `userName` (default "John Doe"), `imageSrc`, `size` (`xs` to `xl`), `presence`, `icon`, `interaction` (`link`, `button`, `none`), `href`, `hideTooltip` | `NOW_AVATAR#CLICKED` |
| Illustration | `now-illustration` | `662976af6c955da3e57c70f51a709e88` | `illustration` (a fixed list such as `no-data`, `error`, `offline`), `size`, `alt` | none |
| Custom Illustration | `now-illustration-custom` | `bf92083f53eaac57f936a4b56809f411` | `src`, `tokenId`, `alt`, `width`, `height` | none |
| Animation | `now-animation` | `95c91c4fa935c3d03e917ef1b59428f8` | `src`, `tokenId`, `autoplay`, `loop` | `NOW_ANIMATION#CLICKED`, `#MOUSEENTER`, `#MOUSELEAVE`, `#CONTENT_VISIBLE`, `#FETCH_FAILED` |
| Audio player | `sn-audio-player` | `48058b886ca5dc3a5cb3f5de8bc2f40c` | `sources`, `muted`, `autoplay`, `loop`, `jumpTime` | `SN_AUDIO_PLAYER#PLAYED`, `#PAUSED`, `#ENDED` |
| iFrame | `now-iframe` | `2eda8d95aae6d05a26d94fbf692ac6f9` | `title`, `src` (default `https://www.wikipedia.com`), `width` (default 400), `height` (default 300), `allow`, `disableSandbox`, `allowTopNavigation`, `data`, `targetOrigin` | `NOW_IFRAME#LOADED` (payload `iframeWindow`), `NOW_IFRAME#MESSAGE` (payload `data`, `origin`) |

Notes from the videos.

- The Image source can be the name of a row in `db_image`. [VID BCwtz3Mdm4I 6:35] It can be the display value of an image field of a record. [VID mxQ0GZDhIWA 32:36] `fit` set to `contain` fixes a distorted image. [VID Lmdcura6wz4 21:46]
- A later icon picker shows a searchable grid of about 1,400 icons. A custom icon can come from `db_image`, a URL or an upload. [VID A1Cun1VSUAY 29:30]
- An Avatar shows the user name only when no picture exists. It falls back to initials, then to a default icon. Bind the image source to `@context.session.user.avatar`. [VID 6V12VjlKQB4 5:43] [VID 0rrF2l8OVZ4 0:10] A shadow from the Styles tab draws around the square box of the Avatar, not around the circle. [VID U0ypBJ72syQ 34:00]
- **An icon name that does not exist draws nothing.** The place stays empty, and the console shows `TypeError: Cannot read properties of undefined (reading 'default')` from `nds-bundle`. After a change of the name the message was gone. [TEST AD2027] These names drew nothing: `chart-bar-outline`, `chart-bar-fill`, `gauge-outline`, `gauge-fill`. These are drawn: `sliders-outline`, `comment-outline`, `eye-outline`, `star-outline`, `circle-question-outline`, `circle-check-outline`, `play-outline`, `address-card-outline`. To test a name, make a `now-icon` element in the browser console, set `icon`, wait half a second and look for an `svg` in its `shadowRoot`.
- The iFrame can embed an external application, a Service Portal page or a UI page. Speakers say it has limits. [VID 94NunUG9KyE 3:12] [VID sOQzachwvCc 13:51] The option "Disable sandbox" is for testing only. [VID o3B0rATfERI 0:50]

Two media components have rules of their own (tests OPS-1, PONDLIGHT and AD2027).

- **Animation** reads `src` one time, with a GET, when it comes into the page. `src` must be an address on the server that gives Lottie JSON. A `data:` address and an object do not work, and a new `src` later is not read. A GET route of our own Scripted REST API worked. It must stream the JSON, because a body inside `result` does not work. To play again, put the component in a repeater, empty the list, wait (300 ms was enough) and fill it again. [TEST] A component that starts hidden never reads its file. We read that in the code.
- **Audio player** takes a list with one entry in `sources`, and `autoplay` must be `true`. It plays its first source when the page loads, so start with an empty list. The same address a second time plays nothing. The event `PLAYED` came 8 to 23 ms after the change. The controls always draw. A hidden Container of 1 by 1 pixel took them off the screen. [TEST] Nobody checked the sound by ear.

**Sound with no file (tests PONDLIGHT and AD2027).** The Audio player also takes a WAV file as a `data:audio/wav;base64,...` address, which a client script can make. [TEST PONDLIGHT] [TEST AD2027] The value of `sources`:

```json
{"sources": {"type": "STATE_BINDING", "binding": {"address": ["sound", "bar_a"]}},
 "muted": {"type": "STATE_BINDING", "binding": {"address": ["pond", "hush"]}},
 "autoplay": {"type": "JSON_LITERAL", "value": true}, "loop": {"type": "JSON_LITERAL", "value": false}}
```

```js
api.setState('sound', ({ currentValue }) => ({ ...currentValue, bar_a: ['data:audio/wav;base64,' + base64] }));
```

- Six players worked beside each other, and a sound started 10 to 20 ms after the state change. [TEST PONDLIGHT] Three players used in turn played six short sounds that came 100 to 127 ms apart. [TEST AD2027]
- Put exactly one address in `sources`. [PDI] To play the same sound again in one player, make the address different: PONDLIGHT adds two empty samples every second time.
- For music with no gap, use two players in turn, and let each file hold the end of its last notes.
- A change of `muted` from `true` to `false` sets the volume to 0.5. [TEST PONDLIGHT] So start all players with `muted` `true`, or the first mute makes the game quieter.
- With more than one player on a page, `ENDED` can come from the wrong one. Use the clock. [PDI]
- When the browser refuses to play, no event says so. Send no sound before the first press of the user. [PDI]
- A client script has `Uint8Array`, `Int16Array` and `Float32Array`. It has no `btoa`, `ArrayBuffer`, `DataView` or `Blob`, so use `bytes.toBase64()` where the browser has it, and a small table of letters where it does not. [PDI]

**Animation with no file is a press area of any shape.** [TEST PONDLIGHT] With `src` and `tokenId` `null` the component draws nothing, but it still sends `NOW_ANIMATION#CLICKED` and `#MOUSEENTER`. A Container and a Stylized text send no such event. `clip-path` gives the shape:

```json
{"definition": {"id": "95c91c4fa935c3d03e917ef1b59428f8", "type": "MACROPONENT"}, "elementId": "push_0",
 "propertyValues": {
   "src": {"type": "JSON_LITERAL", "value": null}, "tokenId": {"type": "JSON_LITERAL", "value": null},
   "autoplay": {"type": "JSON_LITERAL", "value": false}, "loop": {"type": "JSON_LITERAL", "value": false},
   "configAria": {"type": "JSON_LITERAL", "value": {"aria-label": "Push east"}}},
 "styles": {"default": {"position": "absolute", "inset": "0", "z-index": "5", "display": "grid",
   "clip-path": "polygon(50% 50%, 100% 16.86%, 100% 83.14%)", "cursor": "crosshair"}}}
```

- A press showed on the screen after 18 to 49 ms. [TEST PONDLIGHT]
- Write `display: grid`, or the area is 0 px high. [PDI]
- It is no stop for the Tab key, so give the keyboard another way. [PDI]
- Put `pointer-events: none` on all pictures around it.
- One script can serve all areas: read `event.elementId`. No event gives the place of the pointer. The only part found that does is Digital signature (`a6ea4fda0322e28d4fea13b7fd07e14b`): its event `SIGNED` holds all points of the line. [PDI]
- **Mouse or finger.** No stock event says which one it was. On a tap the browser sends enter and click together. So the game reads a click less than 40 ms after an enter as a tap. Two enters with no click between them come only from a mouse. This worked with taps that a script made. [TEST PONDLIGHT] A real finger was not tried. [UNSURE]

### 7.4.7 Indicators and messages

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Alert | `now-alert` | `553e398f150099fe18ece6938b5bea46` | `status` (`critical`, `high`, `moderate`, `warning`, `info`, `positive`, `low`, `ai`), `icon`, `header` (default "Heads up"), `content` (default "This needs your attention"), `textLinkProps`, `action`, `customAction`, `maxHeight`, `expanded`, `manageExpanded` | `NOW_ALERT#ACTION_CLICKED` (payload `action`), `#TEXT_LINK_CLICKED`, `#EXPANDED_SET`, `#CUSTOM_ACTION_CLICKED` |
| Badge | `now-badge` | `9763e50210a643fd4a73407b5ee174f2` | `value`, `variant`, `status`, `size`, `round`, `character` | none |
| Highlighted value | `now-highlighted-value` | `7fdccde954f753ae89139c6c24551be5` | `label`, `variant`, `color` (`critical`, `high`, `warning`, `moderate`, `positive`, `info`, `low` and more), `icon`, `size`, `willWrap` | none |
| Progress bar | `now-progress-bar` | `1e035d1ebdcb47612f5b00382e2c3474` | `value` (default 0.25), `max` (default 1), `label`, `labelPosition`, `size`, `pathType` | none |
| Loader | `now-loader` | `dc87bcee22259d229390a8da7fb7b0b3` | `label`, `size` (`md`, `lg`), `action`, `announceLabel` | `NOW_LOADER#ACTION_CLICKED` |
| Skeleton Loader, Loader Custom, Skeleton Loader Custom | `now-loader-skeleton`, `now-loader-custom`, `now-loader-skeleton-custom` | not read | not read | not read |
| Empty state | `now-template-message-empty-state` | `6f51fcc407363e5a52ac464315713ee9` | `illustration`, `alignment`, `heading` (default `{"label":"No results found"}`), `content`, `actions` | `NOW_TEMPLATE_MESSAGE_EMPTY_STATE#ACTION_CLICKED` |
| Message | `now-message` | `65d619a5a400c5a4d564a31dd96917d2` | `alignment` | none. Slots `media`, `message`, `actions`. |
| Confirmation message | `now-confirmation-message` | `71f1d86e8da97cc031fc30e03896cbe1` | `header`, `caption`, `moreInfo`, `icon`, `iconStatus`, `headerLevel`, `headerStyle`, `resolution`, `primaryActionLabel`, `secondaryActionLabel` | `NOW_CONFIRMATION_MESSAGE#PRIMARY_CLICKED`, `#SECONDARY_CLICKED` |
| Stepper | `now-stepper` | `e72c75f648cda0becbd28db9a44b569f` | `items`, `selectedItem`, `manageSelectedItem`, `hideNumbers`, `showCompletedCount`, `readonly`, `size`, `labelPosition` | `NOW_STEPPER#SELECTED_ITEM_SET` (payload `value`, `item`), `#NEXT_PAGE_BUTTON_CLICKED`, `#PREVIOUS_PAGE_BUTTON_CLICKED` |
| Pagination control | `now-pagination-control` | `63ea66b3c5a122819f729b7254789c34` | `total` (default 100), `pageSizes` (default `[10,20,50,100]`), `selectedPage`, `manageSelectedPage`, `selectedPageSize`, `manageSelectedPageSize`, `pageControlType` (`buttons`, `input`), `visiblePages` | `NOW_PAGINATION_CONTROL#SELECTED_PAGE_SET`, `NOW_PAGINATION_CONTROL#SELECTED_PAGE_SIZE_SET` |
| Breadcrumbs | `now-breadcrumbs` | `9c2e48402c6c25d281faeb20637f6106` | `items`, `delimiter`, `overflow`, `overflowMenuPosition` | `NOW_BREADCRUMBS#ITEM_CLICKED` |
| SLA timer | `now-sla-timer` | `19c926081d21dd6583ec97876418ddf7` | `task`, `configuration`, `show-icon`, `show-empty-msg`, `empty-msg` | `NOW_SLA_TIMER#DATA_REFRESH` |

The Alert `action` takes a type. One video lists the types dismiss, acknowledge and open. [VID xicFF1k6teg 4:05] A blank link label and link address hide the link button. [VID lKjAbBT5c5M 0:24]

A speaker says of the Pagination control: "not just going to set up pagination for you, it's just going to help you control it". [VID FSf0qUo4qPQ 45:18] The page must feed the page number back to its data resource. `selectedPage` counts from 0, so the `offset` of a look-up is `selectedPage` times the page size. We read this in the definition. [PDI]

The `header` of a Confirmation message is one line and cuts a long text. The `caption` wraps (test OPS-1). [TEST]

Typical Stepper items, reconstructed from a video: `[{"id":"1","label":"New"},...]`. [VID wdnDuwHvdak 0:50] [UNSURE]

Dynamic styling is limited. So builders use a component whose look is a property, such as the `color` and `icon` of Highlighted value. [VID BGqsCO4YC9M 43:14] A second way is the `css` property of Stylized text, which takes a binding (sections 7.4.2 and 7.11.3). [TEST]

### 7.4.8 Cards, carousel and data sets

| Toolbox label | Tag | Macroponent sys_id | Main properties | Slots | Events |
|---|---|---|---|---|---|
| Card Base Container | `now-card` | `e772e788e32ce32b8daa2ac7b092d2c6` | `size` (`sm`, `md`, `lg`), `interaction` (`none`, `click`, `select`), `selected`, `manageSelected`, `hideShadow`, `variant`, `sidebar` | `@default` | `NOW_CARD#CLICKED`, `NOW_CARD#SELECTED_SET` |
| Card Base Header | `now-card-header` | `2212a6f3be369cc1d00636f94f2c287a` | `caption`, `heading`, `tagline`, `actions`, `dropdowns` | `identifier`, `metadata` | `NOW_CARD_HEADER#ACTION_CLICKED` |
| Card Base Actions | `now-card-actions` | `439203829328467f67bf307a560095db` | `items` | none | `NOW_CARD_ACTIONS#ACTION_CLICKED` |
| Card Base Divider | `now-card-divider` | `16896fa0f6eed87cc23b4c1a4752a35f` | `blockSpacing`, `fullWidth` | none | none |
| Template card | `now-template-card-assist` | `ead7761b3f6e70a4e0ec9faaa2a05168` | `heading`, `tagline`, `content`, `actions`, `footerContent`, `selected` | none | `NOW_TEMPLATE_CARD_ASSIST#ACTION_CLICKED`, `#SELECTED_SET`, `#TEXT_LINK_CLICKED` |
| Carousel | `sn-carousel` | `b2429385cb0363208b764c151e2d1171` | `carouselTitle`, `hideTitle`, `linkText` (default "View all"), `hideLink`, `itemsInView`, `slidingType`, `enableAutoScroll`, `autoScrollSpeed`, `navPosition`, `startingIndex`, `emptyStateLabel` | `content` | `SN_CAROUSEL#LINK_CLICKED`, `#INDICATOR_INDEX_UPDATED`, `#AUTO_SCROLL_PAUSED` |
| Data set | `now-data-set` | `dec0b89ec87f44e66126f8cc78e53891` | `title`, `data`, `toggleView`, `defaultView` (`list`, `grid`), `cardHeight`, `maxCardsPerRow`, `minCardWidth`, `emptyMessage`, `hideFilter`, `hidePaginationControls`, `daClientActionContract` | none | `NOW_DATA_SET#PAGINATION_BUTTON_CLICKED`, `#FILTER_ITEM_CLICKED`, `#ACTION_SUCCEEDED`, `#ACTION_FAILED` |
| Data row | `now-data-row` | `fae56519b74e7995b69ae7cf66e280f9` | `title`, `data`, `layout` (`horizontal`, `vertical`), `cardHeightHorizontal`, `maxVisibleCardsHorizontal`, `minCardPixelWidth`, `viewAllLinkLabel` | none | `NOW_DATA_ROW#VIEW_ALL_CLICKED`, `#ACTION_SUCCEEDED`, `#ACTION_FAILED` |
| Contact card | `sn-contact-card` | `33d9c57fce38ce281001f4221f2b23e1` | `avatarSrc`, `headingName`, `subHeadingTitles`, `content`, `hideBorder` | none | `SN_CONTACT_CARD#ITEM_CLICKED` |

The Card Base Container sends no event unless `interaction` is `click` or `select`. [VID 2EV9klT590g 23:38] "Selected means it'll maintain its selected state." [VID 2EV9klT590g 23:38]

A Card Base Container can be a large button. Test OPS-1 and the prompt v1.10 tests T13 and T14 (PV110-T13, PV110-T14) used it for the squares of a game. [TEST]

- One press gives one `NOW_CARD#CLICKED`, also when the user clicks the text inside.
- Tab goes to the card, and Enter or Space then presses it. The card is the only stop for the Tab key. A click with the mouse does not give it the focus.
- The property `configAria` sets the name that a screen reader says. With a binding it is a `MAP_CONTAINER` at both levels:

```json
{"configAria":{"type":"MAP_CONTAINER","container":{"button":{"type":"MAP_CONTAINER","container":{
  "aria-label":{"type":"REPEATER_ITEM_BINDING","binding":{"address":["spoken"],"category":"value"}}}}}}}
```

Touch and a held key were not tested. [UNSURE]

**The look of a Card Base Container.** [TEST AD2027]

- **It has space inside.** With `size` `sm`, a text of 56 by 56 px in a card of 56 by 56 px stood 16 px to the right and 4 px down. In the `css` of a Stylized text, `p { position: absolute; inset: 0; }` fills the card. With a `z-index` in the same rule, a picture can slide over the cards beside it. Do not write `:host { position: relative; }` there: the box is then the inner one again.
- **It draws a ground and a frame of its own.** `background: transparent` in the styles of the card changed nothing. These names in the styles of the card take both away, and the focus ring stays:

```json
{"default": {"--now-card--background-color-alpha": "0", "--now-card--background-color-alpha--hover": "0",
  "--now-card--background-color-alpha--active": "0", "--now-card--border-width": "0px"}}
```

- **Cards of one row can have different heights** in a repeater with a `grid` layout. The host fills the row, and the frame inside does not. `{"default": {"display": "grid"}}` in the styles of the card makes the frame as high as the row.
- **A margin works.** A `margin-bottom` on the card in a list from a repeater gave 8 px between the cards, on both paths (test PV110-T3). [TEST]

A common structure is Carousel, then Repeater, then Card Base Container, then Card Base Header. Text components go in the header slots `identifier` and `metadata`. [VID MtSkyAkJ-a8 0:49] [VID Y8gfGxmj-zM 57:33] The slot names match the `availableSlots` on our instance. [PDI]

The Data set and Data row show the output of an EVAM data resource. EVAM is the Entity View Action Mapper. Chapter 5 describes it. The `data` property binds to that output. [VID dNVJZlYpABY 14:43] Test UIBT-65 confirms it for the Data set. Its `data` property took a `DATA_OUTPUT_BINDING` with the address `["evam_data_resource_1","compositeDataViews"]`, and six cards rendered. [TEST] The binding names the whole output, not `compositeDataViews.items`. The test also set `defaultView` = `grid`, `maxCardsPerRow` = `"3"`, `cardHeight` = `sm`, `hideFilter` = `true` and `hidePaginationControls` = `true`. [TEST] Chapter 5, section 5.13.11, gives the rows. Card clicks go through declarative actions. Chapter 10 describes them.

### 7.4.9 Lists

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Record list (bundle) | none | `69785d8f4725211030576848946d43e3` | none on the bundle row | none on the bundle row |
| List (internal) | `now-record-list-connected` | `66ee7d86e81f696c9f9be19d8424cc0d` | `table`, `fixedQuery`, `query`, `view`, `columns`, `maxColumns`, `groupByField`, `listTitle`, `hideHeader`, `hideTitle`, `actionConfigId`, `highlightedValueConfigId`, `columnPreferenceKey`, `page`, and more than 40 `hide...` flags | `NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`, `#QUERY_UPDATED`, `#REFRESH_REQUESTED`, `#DATA_FETCH_SUCCEEDED`, `#SELECTED_RECORD_COUNT_UPDATED` and more |
| List - Simple (internal) | `now-record-list-connected-snapshot` | `2b1c080881e05dc63b917044290b233f` | `table`, `fixedQuery`, `query`, `columns`, `maxColumns`, `groupByField`, `limit`, `listTitle`, `hideViewAll`, `hideHeader`, `hideLinks`, `refreshRequested`, `followFilters` | `NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`, `#VIEW_ALL_CLICKED`, `#DATA_FETCH_REQUESTED`, `#DATA_FETCH_SUCCEEDED`, `#DATA_FETCH_FAILED`, `#SCROLL_UPDATED` |
| List - Related (internal) | `now-record-list-connected-related` | `3e6ce775e9b2140536acf1276b4d20bc` | `table`, `parentTable`, `parentRecordSysId`, `relatedListName`, `fixedQuery`, `query`, `columns`, `limit`, `refreshRequested`, `isParentReadOnly` | `NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`, `#CREATE_NEW_RECORD`, `#PAGE_UPDATED`, `#LIMIT_UPDATED` and more |
| List menu (internal) | `now-record-list-menu-connected` | `d5119191a4d27b765b12d0b563e00ee6` | `configurationId`, `listId`, `selectedListId`, `table`, `title`, `condition`, and many `hide...` flags | `NOW_RECORD_LIST_MENU_CONNECTED#ITEM_CLICKED`, `#SELECTED_ITEM_UPDATED`, `#CONTENT_ITEMS_SELECTED`, `#ERROR` |
| Presentational List (internal) | `now-list` | `eee2590820335fa22d8fb7319a825a82` | `columnDefinitions`, `rowDefinitions`, `layout`, `selectionEnabled`, `cellEditingEnabled`, `columnResizingEnabled`, `shadeAlternateRows`, `wrapCellContent` | `NOW_LIST#CELL_LINK_CLICKED`, `#ROW_SELECT_TOGGLED`, `#COLUMNS_REORDERED`, `#CELL_EDIT_SUBMITTED` and more |
| List (analytics, internal) | none | `7ff373544303121093711347efb8f23c` | `metrics`, `columns`, `table`, `groupBy`, `sortBy`, `limit`, `followFilters` | `NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`, `#VIEW_ALL_CLICKED` |
| Content tree | `now-content-tree` | `71baad1870878aa2e853a2d9a3373f84` | `items`, `selectedItems`, `expandedItems`, `select` (`single`, `multi`, `none`), `showActionsOnHover`, `dragdropConfig` | `NOW_CONTENT_TREE#ITEM_CLICKED`, `#SELECTED_ITEMS_SET`, `#EXPANDED_ITEMS_SET`, `#ACTION_CLICKED`, `#DRAGDROP_END` and more |

Three descriptions on our instance point to the bundle. They belong to List, List - Simple and List - Related. Each says: "Consider using the Record List bundle in place of this component." The List - Related text adds that all new features go to the bundle. [PDI] All three rows have `internal_component = true`. [PDI]

The Record list bundle "contains the components necessary to display a list of Glide records, including the header, list, and pagination". [PDI] A page that holds it has nodes named `record_list_header`, `resizable_panes`, `pagination_control` and `record_list_footer_container_1` under the bundle root. [PDI] A list controller on the page feeds them. To change the list, edit the list controller under the data resources. [VID 5c1Jn3ZhxgI 12:28]

The Horizon Design System site says the same in stronger words. [DOC] ([Horizon](https://horizon.servicenow.com/workspace/components/now-record-list-connected)) Three list components are in maintenance only since the Zurich release: `now-record-list-connected`, `now-record-list-connected-related` and `now-record-list-connected-snapshot`. Pages that hold them keep working. New pages should use the record list bundle, with the list type default, Related or Simple. Test UIBW-18 checked the old "List" (`now-record-list-connected`) on UI Builder 30.1.12. [TEST] It is an internal component. The three toolbox rows "List", "List - Related" and "List - Simple" have `sys_uib_toolbox_component.internal_component` = `true`. The editor's own cached component list marks all three `internalComponent: true`. So the toolbox does not offer them. "Record list" (the bundle) is not internal. A hand-made node still works. A node with `definition.id` `66ee7d86e81f696c9f9be19d8424cc0d` and the properties `table`, `query`, `columns` and `limit` rendered a list at run time (`now-record-list-connected` > `now-record-list` > `now-grid`). The editor opened the page with no repair prompt and no warning at page level. The tree showed "List 1". Limit: the node was not selected, so its configuration panel was not read. [UNSURE] Side fact: a second `sys_ux_lib_component` row with the tag `now-record-list-connected` exists with `deprecated` = true; the live row is another one. One of the three still has a use: the sys_id of "List - Simple" works as a widget component in a Fluent `Dashboard()` call (test UIBT-153, chapter 13, section 13.7.3). [TEST]

Two facts from test OPS-1. [TEST]

- **"List menu" is two components.** The row above, `d5119191a4d27b765b12d0b563e00ee6`, is the one with the toolbox label. The preset "List menu" `259c0fea9323ce154fa0d7f25995808e` belongs to another one: `9c14401e25035251d5ea66326d73bdfb` (`sn-now-list-menu`), with the List Controller `5865e308432021105571609dc7b8f23b`. The right pair drew in Chrome. A review found a wrong pair in the source before the install, and the build had given no error. Nobody opened the wrong pair in a browser. [UNSURE] Section 7.10.3 has the rule.
- **The Presentational List needs a fixed inner shape.** A wrong shape shows "One or more property values are invalid". The code reads the shape below. We did not see it draw. [UNSURE]

```json
{"columnDefinitions":{"columns":[{"key":"name","label":"Name","type":"string"}]},
 "rowDefinitions":{"rows":[{"key":"r1","cells":{"name":{"value":"DNS"}}}]}}
```

Facts about the older list components from the videos.

- List - Simple uses the table `task` by default. [VID -jd7_dDKKxU 8:17] "The simple list is for display plus click-through only." [VID bv0gbgIizDc 13:37]
- A **fixed filter** runs in the background. The user cannot change it. [VID Akpc0xarW6s 61:40] The property is `fixedQuery`. [PDI] A builder can bind it to a page property or a client state parameter. [VID Y8gfGxmj-zM 36:06]
- The property **Refresh requested** reloads the list when its value changes. One clip sets `Date.now()`. Another sets `{timestamp: Date.now()}`. [VID TiQIi9hLVug 0:49] [VID lzUVJGqse2E 0:52] The property name is `refreshRequested`. [PDI]
- A row click does nothing until a handler is added. [VID -jd7_dDKKxU 9:03]
- List - Simple has an event with the label "Reference link clicked". It fires on a click on any link or reference. The list reloads when its inputs change. [VID jFENqplU9bE 44:11] [VID ldZicE9rfmg 39:06]
- One presenter did not know a way to style list cells by a condition, as classic field styles do. [VID 9cmCOxE2gaY 30:05]
- A List with no table shows no declarative action buttons. [VID lTDa8nFRvmU 11:28]
- Visualizations fetch their own data. They do not read the filter of a list controller. [VID 0BHBzarHrT8 26:37]

### 7.4.10 Record and form components

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Form (bundle) | none | `d6c0f4f531825510f8773d3775164e01` | `table`, `sysId`, `query`, `fields`, `views`, `selectedTabIndex`, `extraParams`, `screen`, `userPrefs` | none on the bundle row |
| Form (internal) | `now-record-form-section-column-layout` | `cdf8d604a3fda59e69ccd6dd407263d6` | `table`, `sysId`, `view`, `sections`, `fields`, `relatedLists`, `formParams`, `labelValueLayout`, `isSectionTitleHidden`, `disableCollapse` and more | `NOW_RECORD_FORM_SECTION_COLUMN_LAYOUT#SET_VALUE`, `#EXECUTE_UI_ACTION`, `#REFRESH_REQUESTED`, `#PREVIEW_RECORD`, `#ADD_NOTIFICATIONS` and more |
| Display only form | `now-record-form-section-connected` | `f4d3254a798ef092d9023d408f257789` | `table`, `sysId`, `view`, `forcedViewName`, `query`, `readOnlyForm`, `workspaceConfigId`, `displayMode`, `labelValueLayout` | `NOW_RECORD_FORM_SECTION_CONNECTED#PREVIEW_RECORD`, `#REFERENCE_CLICKED` |
| Record Tabs | none (built in UI Builder) | `a04c00820f901010a326b6ade7767ef9` | `table`, `sysId`, `query`, `tabRoutes`, `detailsProps`, `selectedTabIndex`, `relatedListRefreshRequests`, `formMessages` | `RECORD_PAGE_TABS#TAB_SELECTED`, `#EXECUTE_UI_ACTION`, `#REFRESH_REQUESTED`, `#GFORM_SET_VALUE` and more |
| Record header | `now-record-common-header` | `4d537db98a05adaf55f9e219c50d1358` | `table`, `sysId`, `primaryValue`, `subHeadingValue`, `secondaryItems`, `headerImageItem`, `recordTags`, `headingLevel` | `NOW_RECORD_COMMON_HEADER#PREVIEW_RECORD` |
| Action bar | `now-record-common-uiactionbar` | `6759357892ba1957c0a25d74e5d2a4a4` | `actionNodes`, `daModel`, `daClientActionContract`, `size`, `fixedButtonNumber` (0, 1, 2), `width` | `NOW_RECORD_UI_ACTION_BAR#CLICKED` (label "UI action selected"), `#REFRESH_REQUESTED`, `#REDIRECT_REQUESTED`, `#CLIENT_SCRIPT_EXECUTION_REQUESTED`, `#ADD_NOTIFICATIONS` |
| Activity Stream | `now-activity-stream-connected` | `821dfc11da1d0fb007579ccb53738fd5` | `table`, `sysId`, `view`, `title`, `showTags`, `availableTags`, `tagsDataSource`, `showConversationFilter`, `showEmailOptions`, `enableEmailShowFullConversation`, `filterOptions`, `bare`, `refreshRequested`, `forceSortDirection` | `NOW_ACTIVITY_STREAM_CONNECTED#ACTIVITY_DETECTED`, `#PREVIEW_RECORD_REQUESTED`, `#EMAIL_ACTION_REQUESTED`, `#ATTACHMENT_PREVIEW_REQUESTED` and more |
| Activity Stream Compose | `now-activity-stream-compose-connected` | `77cb9632116e67049295c7c35d6a6147` | `table`, `sysId`, `fields`, `title`, `useTabs`, `journalFieldSettings`, `isRichTextEnabled`, `showPostButton`, `postButtonVariant` | `NOW_ACTIVITY_COMPOSE_CONNECTED#JOURNAL_ENTRY_POST_SUCCEEDED`, `#JOURNAL_ENTRY_POST_FAILED`, `#FIELD_VALUE_CHANGED`, `#DIRTY_STATE_CHANGED` and more |
| Attachments | `now-record-common-attachments-connected` | `0e238931bce36c9fe3b52475c69c85a3` | `table`, `sysId`, `isReadOnly`, `isAttachmentUploadDisabled`, `mode`, `maxFileSizeAllowed`, `allowedFileTypes`, `isMultiFileUpload`, `refreshRequested` | `NOW_RECORD_COMMON_ATTACHMENT_CONNECTED#UPLOAD_SUCCEEDED`, `#DELETE_SUCCEEDED`, `#RENAME_SUCCEEDED`, `#DOWNLOADED_ALL` |
| Ribbon | `sn-record-ribbon` | `70384114ef8d8eb4f9f5566feb0064e8` | `table`, `sysId`, `widgets`, `widgetsData`, `collapsed`, `orientation` | `SN_RECORD_RIBBON#ITEM_SELECTED`, `#PREVIEW_RECORD`, `#EXECUTED_UI_ACTION` and more |
| Record lookup | none (built in UI Builder) | `296a572a432321103a8c243d2bb8f21f` | `table`, `linkedRecordSysId`, `encodedQuery`, `searchFields`, `selectedFields`, `heading`, `allowEdit`, `allowUnlink`, `allowCreateNew` | `RECORD_LOOKUP#LINK_REQUESTED`, `#UNLINK_REQUESTED`, `#OPEN_RECORD_REQUESTED` and more |
| Agent assist | `sn-agent-assist-uib` | `cf203eb517e037bf0a780f0de3ae544e` | `table`, `sysId`, `fields`, `cxsTableConfig`, `isNewRecord` | `AGENT_ASSIST#OPEN_RECORD_REQUESTED`, `#SET_RECORD_VALUE_REQUESTED` and more |
| Record tags, Record templates, Form record presence, Form AI record indicator | see 7.4.16 | not read | not read | not read |

Facts from the videos.

- The old Form component took `table`, `sysId`, `view`, `sections` and `fields` from the Glide Form data resource by hand. A preset now does this. [VID K9bZxSGYVDU 4:08] [VID 7oKVhkdLDqE 20:54]
- Adding a Form with **Configure manually** brings an embedded Form controller with Table, Sys ID and view. [VID xKH5Yn9BLio 9:59]
- `sysId` of `-1` means a new record. [VID jPsoEgePh_I 22:44] The field did not accept a typed `-1` in one video. The speaker bound it to a client state parameter that holds `-1`. [VID K9bZxSGYVDU 4:08]
- Action bar, Activity Stream and Activity Stream Compose set themselves up against the Form controller. [VID 1Hcr4odti6A 16:34]
- The Activity Stream needs a journal field and the Activities formatter on the form view. [VID 0e8Xkr5okbM 32:57]
- An **Edit form** button on a selected form opens Form Builder inside UI Builder. [VID OwlxigbrcMU 35:39]
- Later releases add features to the Activity Stream. The videos show an Email tab, custom filter sets, a toggle "Expand activity stream items by default" and a "Posted by" filter. [VID PdfKkQXckoU 6:20] [VID _-SpcwCjVpU 24:02] [VID t24x-oH_-j0 11:34]
- A later record page has a Downloads component for attachments. [VID _-SpcwCjVpU 23:14] The toolbox table of our instance has no row with that label. [PDI]
- A second, display-only form in test OPS-1 showed the alert "This form has not been configured for Workspace" above its fields. [TEST] Its `view` was empty and the table had only the Default view. That is the likely cause. [UNSURE]

Chapter 8 describes the Form controller and the record page template. Chapter 9 describes the record page of a workspace.

### 7.4.11 Tabs, sidebar and navigation

| Toolbox label | Tag | Macroponent sys_id | Category | Main properties | Events |
|---|---|---|---|---|---|
| Tabs | `now-uxf-tab-set` | `b324da974cef96f2db1d484cfeda4e3e` | `viewport` | `items`, `selectedTab`, `selectedTabIndex`, `defaultRoute`, `dynamicTabData`, `viewportConfiguration`, `position` (`top`, `left`, `right`; default `top`), `size`, `maxWidth` (default 240), `fixedWidth`, `hideLabel`, `spaceBetweenItems`, `enableCollapsing`, `initiallyCollapsed`, `tabStyles`, `showInlinePadding`, `hidePadding`, `ariaLabel` | `UXF_TAB_SET#TAB_SELECTED` (payload `selectedTabIndex`, `selectedTab`, `isInitialPageLoad`, `selectedTabLabel`), `UXF_TAB_SET#TAB_COLLAPSED`, `UXF_TAB_SET#TAB_ITEMS_CHANGED`, `UXF_TAB_SET#TABS_RENDERED` |
| Contextual sidebar | `now-uxf-tab-set` | `a2f6b4fc282ec180d06e96c54a359e3d` | `viewport` | same list. Defaults differ: `position` `right`, `hideLabel` `true`, `enableCollapsing` `true`, `spaceBetweenItems` `sm`. | same four events |
| Legacy Contextual sidebar (internal) | `now-contextual-sidebar` | `5eaab08d6314088e41409c303674622a` | `viewport` | not read | not read |
| Tab filter | `sn-tab-filter` | `c505de775fd9dc81e0e2e485d1ec0ea9` | `primitives` | `searchFilters`, `selectedFilters`, `sortFilters`, `size` | `SN_TAB_FILTER#FILTER_SELECTED`, `#SORT_FILTER_SELECTED` |
| Link set, Link set group | `now-link-set`, `now-link-set-group` | `b83fb1af6e8e84e024d4057df053038b` (Link set) | `primitives` | `heading`, `links`, `browseLink`, `size`, `variant` | none |

Tabs and Contextual sidebar are two macroponents over the same custom element. Only their default values differ. [PDI] On a page the tab event is `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED`. [SHARE] Section 7.13 describes tabs in depth.

### 7.4.12 Data visualization, filters and dashboards

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Data visualization | `now-uxf-visualization-connected` | `67cf18a377c70010cb834a2a6910619a` | `label`, `chartType`, `dataConfigurations`, `styleConfigurations`, `variant`, `border`, `isRealtime`, `refreshInterval`, `followFilters`, `hideFiltersInfo`, `filterConfigurations`, `hideHeader` | `NOW_UXF_VIS_CONNECTED#ITEM_SELECTED`, `ITEM_SELECTED` |
| Single score and 19 other chart types | none | `d24d53f60350de7a652caf3188a46ed2` (Single score) | Single score: `scoreSize`, `scoreAlignment`, `headingPosition`, `sparklineStyle`, `scoreIcon`, `showScoreDate`, `showZero` | `NOW_VIS_WRAPPER#CLICKED`, `#CONTEXT_MENU_ITEM_CLICKED`, `#PROPERTY_OVERRIDE` |
| Saved data visualization | `sn-par-saved-data-visualization` | `03e311025c7d1ae665b297d338b6d364` | `sysId`, `filterConfigurations` | `SN_PAR_SAVED_DATA_VISUALIZATION#ITEM_CLICKED` |
| Filter | `sn-component-filter` | `226449101138d0dff1abe0e1566c8b2a` | `filterName`, `datasource`, `targets`, `defaultSelectedItems`, `allowedDateRanges`, `sort`, `maxElements`, `enableClearFilter`, `cascadingConfig` | `SN_COMPONENT_FILTER#APPLIED_ITEMS` |
| Quick Filter | `sn-quick-filter` | `539e8d91f1728c1db83a600e84c7eee4` | `filters`, `selectedFilters`, `defaultFilters` | `SN_QUICK_FILTERS#SELECTED_FILTERS_SET` |
| Condition Builder (internal) | `now-condition-builder-connected` | `9954dccfd63d28785f1b8392b19a73a2` | `tableName`, `encodedQuery`, `hideActionBar`, `hideSortBy`, `hideRelatedListQueryConditions`, `fieldInclusionList`, `fieldExclusionList` | `NOW_CONDITION_BUILDER#ENCODED_QUERY_SET` |
| Dashboard (internal) | `sn-dashboard` | `f552e6a932780394b6f06c14071aa115` | `dashboardSysId`, `defaultDashboard`, `editMode`, `experienceId`, `hideHeader`, `filterId`, `defaultDrilldowns`, `drilldownToCoreUI` | `DASHBOARD_DESIGNER#WIDGET_CLICKED`, `#DASHBOARD_LOADED`, `#TAB_SELECTED` and more |
| Dashboard overview, Calendar Report, Indicator scorecard, KPI Details, KPI targets, Analytics Q&A | various | not read | not read | not read |

The Data visualization group has 20 chart types. [PDI]

| `group_category` | Chart types |
|---|---|
| Bars | Horizontal bar, Vertical bar, Pareto |
| Scores | Single score, Dial, Gauge |
| Pie and donuts | Pie, Donut, Semi donut |
| Time series | Area, Column, Line, Scatter, Spline, Step |
| Multidimensional charts | Bubble, Heatmap, Pivot Table |
| Other | Boxplot, Geomap |

Each is a macroponent that extends `sn-par-visualization-base`. [PDI] Their 20 toolbox rows belong to the group "Data visualization". [PDI]

Horizon still lists an older pie chart component, `now-chart-donut-pie`, for the Brazil release. Horizon marks it for deprecation since San Diego and names `now-vis-pie-wrapper` as the replacement. [DOC] ([Horizon](https://horizon.servicenow.com/workspace/components)) So a generator should write the Pie chart of the Data visualization group, not the old tag. We did not look for the old tag on dev435256. [UNSURE]

Changing the type of a visualization replaces the component. A rename of the old component is lost. [VID BbkUbv8BfAI 16:56] This fits the records: each type has its own macroponent. [PDI]

The Share sample holds three visualization nodes. They use `d24d53f60350de7a652caf3188a46ed2` with the properties `dataSources`, `metrics`, `groupBy` and `chartSize`. [SHARE] These four names are not in the Single score `props` list on our instance. [PDI] Three of them come from the base macroponent (read-only case UIBT-135). [PDI] Single score has 12 props and `extends` = `54d57ebc7ae98192fa8b41659e0753ab`. That row is `sn-par-visualization-base`. It has 103 props, among them `dataSources`, `metrics` and `groupBy`. [PDI] `chartSize` is different. No `sys_ux_macroponent.props` field on the instance declares it. Instance pages still store `chartSize` on nodes. [PDI] It may be a prop of the web component only. [UNSURE]

**A chart written by hand.** Vertical bar, Column, Horizontal bar, Donut, Pivot table, Node map and Timeline drew in test OPS-1. [TEST] This Vertical bar is from test PV110-T13 (`tests/prompt-v1.10/results-T13-T14.md`). It counts the rows of a table for each player, and it drew. [TEST]

```json
{"dataSources":{"type":"LIST_CONTAINER","container":[{"type":"MAP_CONTAINER","container":{
   "id":{"type":"JSON_LITERAL","value":"src"},"sourceType":{"type":"JSON_LITERAL","value":"table"},
   "tableOrViewName":{"type":"JSON_LITERAL","value":"x_906694_uibm_k20_game"},
   "filterQuery":{"type":"STATE_BINDING","binding":{"address":["chart_query"]}},
   "allowRealTime":{"type":"JSON_LITERAL","value":true},"isDatabaseView":{"type":"JSON_LITERAL","value":false},
   "reportSourceSysId":{"type":"JSON_LITERAL","value":null},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Games"}}}}]},
 "metrics":{"type":"LIST_CONTAINER","container":[{"type":"MAP_CONTAINER","container":{
   "id":{"type":"JSON_LITERAL","value":"m1"},"dataSource":{"type":"JSON_LITERAL","value":"src"},
   "aggregateFunction":{"type":"JSON_LITERAL","value":"COUNT"},"axisId":{"type":"JSON_LITERAL","value":"primary"},
   "numberFormat":{"type":"JSON_LITERAL","value":{"customFormat":false}},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Games"}}}}]},
 "groupBy":{"type":"JSON_LITERAL","value":[{"groupBy":[{"dataSource":"src","groupByField":"player","isRange":false,"isPaBucket":false,"isChoice":false}],
   "maxNumberOfGroups":"ALL","numberOfGroupsBasedOn":"NO_OF_GROUP_BASED_ON_PER_METRIC","showOthers":false}]},
 "headerTitle":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Games per player"}},
 "showHeader":{"type":"JSON_LITERAL","value":true},"sortBy":{"type":"JSON_LITERAL","value":"value"},
 "sortByOrder":{"type":"JSON_LITERAL","value":"desc"},"applyDateRange":{"type":"JSON_LITERAL","value":false},
 "followFilters":{"type":"JSON_LITERAL","value":false},"enableDrilldown":{"type":"JSON_LITERAL","value":false},
 "colorConfig":{"type":"JSON_LITERAL","value":{"type":"default"}},"extensionType":{"type":"JSON_LITERAL","value":"bar"}}
```

The node also had `styles` = `{"default":{"height":"320px","width":"100%"}}`. For a choice field, `isChoice` is `true`. Nobody tried which of these keys can go. [UNSURE]

- **The chart reads again when its query changes.** `filterQuery` is bound to client state above. A change of the state made the bar grow from 1 to 2 with no reload (PV110-T13). [TEST]
- **Charts over time.** Column and Line in OPS-1 have `groupBy` `null` and this `trendBy`: `{"trendByFrequency":"date","trendByMinuteInterval":null,"trendByFields":[{"field":"<date field>","metric":"m1"}]}`. An area or line chart with only one day or one week drew nothing. Use a Column chart, or show a mark for each point. [TEST]
- **Whole numbers.** Scores showed two decimals (48129.00). This `numberFormat` took them away: `{"customFormat":true,"rounding":"HALF_UP","decimalPrecision":0,"abbreviationEnabled":false,"numberInTooltipsEnabled":true,"thousandSeparatorEnabled":true}`. [TEST] Nobody tried a shorter one. [UNSURE]
- **A chart that shows only its title.** The local storage of the browser for the instance can be full. In OPS-1 it held 5 MB, of which 4.1 MB was the platform key `headerMenuItems`. The chart writes to local storage, gets a `QuotaExceededError` and stops. The console says "Chart component threw exception" at the warning level only. With the error caught, all charts drew. PV110-T13 met the same case. A chart that failed once stays empty until a reload. [TEST] So test in a clean browser profile before you change the page.
- **A user who is not an admin sees the chart too.** An impersonated user with only `itil` opened the bar chart in both runs of PV110-T13 and saw the bars of all players (`tests/prompt-v1.10/results-N.md`). [TEST] The storage error was caught in the page, as above. Both tables have an ACL with the operation `report_view` for `itil`. A table without this ACL was not tested, so we do not know if the chart needs it. [UNSURE]

Facts from the videos.

- The configuration has sections for the header and border, the data source, the metric and the group by. [VID WqTcGjG9Gk8 0:48]
- A data source is a table with conditions, a saved visualization, or a Performance Analytics indicator. [VID 3SOiAN_1acE 41:05]
- The click event has the label "Visualization clicked". [VID NjvDtO5U8X0 9:34]
- The component does not reuse classic reports. [VID -jd7_dDKKxU 7:27]
- A Filter sends "Filter applied". On a plain page a client script must merge the filter into a client state parameter. Visualizations with **Follow filters** then react. [VID 5KX_W8jMy2E 24:14]
- Indicator visualizations follow two filters at most. They ignore date filters. The Filter has no cascading and no built-in "clear all" in that video. [VID 5KX_W8jMy2E 29:55] The Filter macroponent on our instance has a `cascadingConfig` property and an `enableClearFilter` property. [PDI] So a later release changed this.
- The Condition builder became a component of its own in a later release. Before that it was part of the list. [VID 42ZmioVMfzA 22:45]
- The Condition builder needs a table name. It sends the encoded query in `payload.value`. [VID BGqsCO4YC9M 16:49]
- A workspace home page can be one Dashboard component. A builder edits its content in the dashboard application. [VID -jd7_dDKKxU 16:26]

### 7.4.13 Calendar, board, playbook and other complex components

| Toolbox label | Tag | Macroponent sys_id | Main properties | Events |
|---|---|---|---|---|
| Calendar | `now-calendar` | `1de221250a27afba43b9b3b04594857f` | `events`, `contextDate`, `currentView`, `availableViews`, `timezone`, `availableTimezones`, `firstDayOfWeek`, `dateFormat`, `timeFormat`, `markSpans`, `security`, `enableNewButton`, `enableNewCalendarClick`, `popoverEnabled`, `popoverContentState`, `contextualPanelItems`, `sections`, `viewSettings` | `NOW_CALENDAR#EVENT_CLICKED`, `#EVENT_MOVED`, `#EVENT_RESIZED`, `#GRID_CLICKED_NEW_EVENT`, `#DRAG_END_NEW_EVENT`, `#VIEW_CHANGED`, `#RANGE_UPDATED`, `#POPOVER_OPENED`, `#POPOVER_CLOSED` and more |
| Kanban Board | `now-visual-board` | `4e24b0556fdcf0a629b41408a5b98d86` | `lanes`, `cards`, `swimlanes`, `cellHeaders`, `cardTag`, `laneHeaderTag`, `laneFooterTag`, `swimlaneHeaderTag`, `cardDraggable`, `laneDraggable`, `swimlaneDraggable`, `selectedCards`, `dependencyLines`, `styles`, `daActionMapping`, `daClientActionContract` | `NOW_VISUAL_BOARD#CARD_MOVED`, `#CARDS_MOVED`, `#LANE_MOVED`, `#SWIMLANE_MOVED`, `#MULTI_CARDS_CLICKED`, `#DEP_LINE_CLICKED`, `#NEW_DEPENDENCY_LINE_ACTION` |
| Playbook | `now-playbook-experience-connected` | `ed99051389038d7a6d57069eecc5a122` | `parentTable`, `parentSysId`, `playbookExperienceId`, `userId`, `recordGeneratorQuery`, `compactMode`, `activityView`, `onlyShowSelectedPlaybook`, `selectedPlaybookContextId`, `selectedLaneContextId`, `selectedActivityContextId` | `PLAYBOOK#OPEN_RECORD`, `#OPEN_LIST`, `#RECORD_GENERATED`, `#USER_INTERACT_ACTIVITY`, `#UPDATE_SELECTION`, `#ACTIVITY_SELECTED` and more |
| Playbook Activity Picker, Activity Viewer, Stage Picker, Form, Modals | `now-playbook-...` | not read | not read | not read |
| Timeline | `sn-component-timeline` | `d8e620ed91cdeed8b10d11849bde6f58` | `eventData`, `rangeData`, `formattedStartDate`, `formattedEndDate`, `markersConfig`, `displayPopover`, `popoverMacroponent`, `label`, `legendPosition` | `TIMELINE_CHART#DATA_SELECTED`, `#RANGE_CHANGED`, `#INITIALIZED` and more |
| Now Code Editor | `now-code-editor` | `9de82e1bcae8e921e27c300ec1cf86a6` | `content`, `language`, `isClientScript`, `readOnly`, `disableWordWrap`, `recordType`, `scriptField`, `sysId`, `editorMode`, `originalContent` | `NOW_CODE_EDITOR#CONTENT_CHANGED`, `#TEXT_EDITOR_FOCUS_CHANGED`, `#FULLSCREEN_TOGGLED`, `#SWITCHED_EDITOR_MODE` |
| Document display | `sn-document-display` | `928d9099c834b4b315b1d4dad8e7a9fe` | `documentType`, `htmlContent`, `enableEditing`, `attachmentType`, `attachmentId`, `hideToolbar`, `hideSearch`, `hideDownload` | `DOCUMENT_DISPLAY#CLOSE_ACTION_CLICKED`, `#DELETE_CONFIRMATION_SUBMITTED`, `#HTML_UPDATED` |
| Nested comments | `sn-nested-comments` | `556d420ecbb471307b6be5ccfa9beb22` | `comments`, `userInformation`, `actions`, `reactionLabel`, `reactionIcon`, `initialDisplayCount`, `indentationLimit` | `SN_NESTED_COMMENTS#COMMENT_SUBMITTED`, `#ACTION_SUBMITTED`, `#REACTION_TOGGLED` |
| Catalog Item | none (category `page`) | `afeef20635001010f877265d86f080df` | `sysId`, `requestedForId`, `mode`, `showCancelButton`, `submitPosition`, `variableValues` | `SN_CATALOG_FORM_CONNECTED#REQUEST_GENERATED`, `#ITEM_SUBMISSION_CANCELLED`, `#CATALOG_ITEM_READY` and more |
| Login | `now-login` | `b149d22fc772967dcde6c861d5e67397` | `logoUrl`, `heading`, `ssoLabel`, `destinationUrl` | `NOW_LOGIN#SUCCEEDED`, `#FAILED`, `#USER_ACTION_TAKEN` |
| Search results | `sn-search-results-container` | `78580cbc090d816f232d10e954f6dc74` | `searchResults`, `geniusResults`, `searchResultMetadata`, `searchContextConfigId`, `sortFilters`, `isLoading` | `SN_SEARCH_RESULTS_CONTAINER#SEARCH_EXECUTED`, `#PAGINATION_BUTTON_CLICKED`, `#DECLARATIVE_ACTION` and more |

Facts from the videos.

- The Calendar is "one of the most complex shipped components". Its `events` array needs `id`, `start`, `end`, `title` and `description` at least. [VID cGrj_NuyAX0 1:08] An event with a start after its end is not drawn, and no error shows. [VID hzLjmo577Ro 13:14]
- The Calendar has its own popover slot. It is not a page overlay. `popoverContentState` takes `empty`, `ready` or `destroyed`. A spinner that does not stop means the state did not reach `ready`. [VID p6mWrFEmpC0 2:52]
- "Grid clicked for new event" and "Drag end for new event" carry `newStartMS` and `newEndMS`. [VID hzLjmo577Ro 9:54]
- The Kanban Board needs all its data and actions from the page. A speaker calls this "a heavy lift". [VID PdfKkQXckoU 40:00] Without a handler a dragged card moves back. [VID klm-HJr7KVE 14:05]
- A Share page sets `laneHeaderTag` to `"sn-vtb-lane-header"`. [SHARE] A video sets the card template to `sn-vtb-card`. [VID lM-swfp8pN8 2:52] On a page the move event is `now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED`. [SHARE]
- A Kanban lane object has `id`, `title`, `name`, `styles` and `options`. A card object has `id`, `title`, `order`, a lane ID and a `record`. The exact key spellings are not confirmed. [VID klm-HJr7KVE 2:49] [UNSURE]
- In test OPS-1 a Kanban Board with no `cardTag` drew no card and gave no message. The default of `cardTag` is empty. [TEST] The code and stock rows use `cardTag` `sn-vtb-card`, `laneHeaderTag` `sn-vtb-lane-header` and `loadTagsFromUxf` `true`. A card there has `lane_id`, `order`, `attachments` (a list) and `record`. [PDI] The lane headers also stayed away in the test. The cause is not known, and no corrected board was seen. [UNSURE]
- Other card keys named in the videos are `options`, `labels`, `users`, `dueDate` and `dueDateDisplayValue`. Speakers disagree on how many keys a card needs. One says seven. Another names three. [VID klm-HJr7KVE 10:02] [VID lM-swfp8pN8 10:57] [UNSURE]
- Nested comments takes `comments` and `actions` as JSON arrays. A comment carries a sys_id, a date, a text, user details, a reaction flag and `children`. The exact keys are not confirmed. A wrong icon name in `actions` shows an ellipsis icon. [VID O4mu-BL92Yo 15:48] [UNSURE]
- The Playbook component supports deep links. Wire "update selection" to URL parameters. [VID PMGKlU5Komc 44:30]
- The Now Code Editor is the same editor that UI Builder uses for scripts. It has no built-in save. [VID mxQ0GZDhIWA 25:22]
- Document display shows HTML when the document type is HTML. No component renders Markdown. [VID F_QjTIF3m-E 26:01]
- The Catalog Item component needs `mode` set to `standalone` to submit. [VID FTy35uCRwkA 0:35]

### 7.4.14 Overlay components

| Toolbox label | Macroponent name | Tag | Macroponent sys_id | Category |
|---|---|---|---|---|
| Alert | Alert Modal | `now-uxf-page` | `05d8b1515b230010b913cbd59b81c71a` | `modal` |
| Confirm | Confirm Modal | `now-uxf-page` | `13ecfe155b630010b913cbd59b81c7d6` | `modal` |
| Confirm and destroy | Confirm-Destroy Modal | `now-uxf-page` | `637fc6a75b230010b913cbd59b81c779` | `modal` |
| Custom | Custom | `now-uxf-page-container` | `9c2e3b0978b3250ef3081204f151026a` | `modal` |
| Iframe | IFrame Modal | `now-uxf-page` | `e80108425b101010b913cbd59b81c771` | `modal` |
| Viewport Modal | Viewport Modal | `now-uxf-modal-viewport` | `61c315e9ccb8970546c30f3e2da41a32` | `modal` |
| Custom popover | Custom popover | `now-popover` | `de328a48e97cdcc50a5043e029bf0a66` | `popover` |
| Modeless Dialog | Modeless Dialog | `now-modeless-dialog` | `49f8386797ee87db5a39da2e3d7a39c3` | `modeless_dialog` |
| Modeless dialog | Modeless dialog | none | `50436e784311311011d75aaa3ab8f296` | `modeless_dialog_bundle` |

[PDI] A seventh modal macroponent, "Login Modal", has no toolbox row. [PDI] Section 7.14 gives the properties and events.

### 7.4.15 Components that work as data resources

Seven toolbox rows point to macroponents with `category = client_state_data_broker`. [PDI]

| Toolbox label | Tag |
|---|---|
| Component Data Broker for Form | `sn-form-data-connected` |
| Component Data Broker for Record Watcher | `sn-record-watcher` |
| Component Data Broker for Meeting Watcher | `now-meeting-watcher` |
| Component Data Broker for a Playbook Activity UI | `sn-playbook-activity-ui-data-broker` |
| Component Data Broker for Certificate Generator | `sn-cert-generator` |
| Playbook Data Broker | `now-playbook-data-broker` |
| Mobile app bridge | `now-mobile-app-bridge` |

[PDI] The choice label of this category is "Data Broker Proxy". [PDI] Chapter 5 describes how a page uses them as data resources of type `CLIENT_STATE`.

### 7.4.16 Other toolbox rows

These rows have `internal_component = false` on our instance and are not in the tables above. [PDI] The notes hold no property detail for them.

- Workspace and chat: Agent chat (`sn-agent-chat`), Collab Chat, Collab Chat Util Menu, Collab Create Chat Modal, Collaborate, Workspace global search tab, Stackable Side By Side Panel, Activity Timer.
- Email: Email composer, Email composer (mini), Email quick messages, Email viewer.
- Record side components: Record tags (`sn-record-tags-connected`), Record templates, Form record presence (`now-record-common-record-presence`), Form AI record indicator (`now-tag-line`), Related content, Knowledge content, Recommended Actions.
- Search: Search facets, Search result preview for Admin Console, AI Search UX Bundle. A facet of Search facets needs a key `data`, such as `{"count":1,"options":[{"label":"","value":"","count":1}]}`. We read this in the code. With another shape it drew nothing in test OPS-1, with no message. [TEST]
- Catalog and tasks: Catalog browse, Catalog Wizard, Create change, CAB Meeting.
- Analytics and tools: App Analytics Center, Usage Insights Funnel, Filter Overview, Predicate Builder, Node map, Comparator, Process Mining - Map, Spreadsheet.
- Other: Appointment calendar, Digital signature, Feedback, Guest OTP Verification, MFA setup, Schedule Recurrence, Color selector, ServiceNow context menu, PAR Share Dialog, Spacer.
- Trigger components: Now Trigger - Create, Now Trigger - Edit, SN Trigger Component and seven more trigger rows.
- Error Framework components in the Global scope: nine rows whose labels start with "EF". [PDI]

One row has the label "My Component" and the tag `sn-window-manager`. [PDI] "My Component" is the default label of a new `now-ui.json`. [VID ydtlrsFjwBA 57:12] [NPM] So this row looks like a default that was never changed. [UNSURE]

Speakers name more components. Our toolbox table does not list them under those names. They are Gantt, a Field Service map component and a QR code generator from a third party. [VID s9lgAOYkCvg 15:43] [VID ARmEdC5sf7U 2:29] Some components need a plugin or a licence. [VID qFDvGFJDQv8 32:32] Some components exist only inside specific out-of-box workspaces. [VID m8g-rq7ycQs 6:26]

**Components that the Store delivers.** The Horizon Design System site lists 192 components for the release "Brazil". [DOC] ([Horizon, components](https://horizon.servicenow.com/workspace/components)) It is the vendor's design documentation. We did not compare each page with Appendix E.

- Many Horizon pages say that they describe the latest version of the component, and tell the reader to check the Store. Examples: Activity Timer, AI Summary Card, Appointment Calendar, Boxplot, Carousel, Email composer, Gantt, Geomap, Kanban Board, Lookup, Node map and Quick Filter. [DOC]
- So these components can change with a Store update, between family releases. This agrees with section 16.9.1 of chapter 16: plugin and Store components update more often than the standard ones.
- Horizon marks Accordion and Accordion Item as code-only. They do not show in the UI Builder toolbox. [DOC]
- Two components carry the label "Tabs" on Horizon: `now-tabs`, for code, and `now-uxf-tab-set`, the "Tab set" of the toolbox. [DOC]
- The slug in a Horizon address is the tag name, for example `now-record-list-connected` or `now-uxf-tab-set`. [DOC]

## 7.5 The page body

A page is itself a macroponent. A page made in UI Builder has `category = page` and extends the macroponent "Page Template". [SHARE] [PDI] "Page Template" has the sys_id `19be392623033300f4b4c50947bf65ba`. Its root tag is `now-uxf-page`. 1,554 macroponents on our instance extend it. The count includes the pages of our write tests. [PDI]

The content tree shows the page as **Body**. One video describes the tree as body, then main, then components. [VID Akpc0xarW6s 29:54]

The Body has its own configuration. A video lists a label, a scroll bar setting (vertical, horizontal, both or none), a header level and a display setting for required parameters. [VID qzR_Rn-OJ7M 11:35] The Body also has the Styles and Events tabs. [PDI]

The root nodes of `sys_ux_macroponent.composition` are the children of the Body. Overlays are also root nodes. Section 7.14 explains the difference.

A blank page is a flexbox in the column direction. [VID QjHOqdHRybk 43:45] The stored layout of such a page confirms this:

```json
{"default":{"children":null,"isInline":null,"items":[{"element_id":"heading_1","styles":{}}],"root":null,"rules":null,
 "styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}
```

[SHARE]

A page that has no content yet is smaller. One repository holds three empty pages that UI Builder wrote at page creation. Their filled fields are `name`, `category = page`, `extends`, `props = []`, `form_factors = {}`, `required_translations = [ ]`, `schema_version = 1.0.0` and `disable_auto_reflow = false`. The fields `composition`, `data`, `layout` and `internal_event_mappings` are empty strings. They are not `[]` or `{}`. [GH] The first save with content writes JSON into them. [GH] Chapter 4 describes the page record in full. Test B1-11 adds one point: `form_factors` = `{}` is what **Build without responsive** writes. [TEST] A page made with **Build responsive** starts with one form factor (section 7.6.7).

### 7.5.1 The Utility panel and the Dock (test B1-09)

The content tree of a workspace page has two more roots: `Utility panel` and `Dock`. Test B1-09 added one component to each root and saved. [TEST] The test read what the builder writes. It did not check the runtime view.

The steps: hover the root, then click the **+** that shows. The editor makes a Container at once. Its label is "Utility panel container" or "Dock container". Then **Add content** puts a component in it.

No extra field holds these roots. Each one is an ordinary Container node at the top level of `sys_ux_macroponent.composition`. Its `definition.id` is `d356d14b6e293a3020a244b63d278d8f`. One node key makes it a utility panel or a dock: `hoistedContent`.

| Root | `elementId` | `hoistedContent` |
|---|---|---|
| Utility panel | `utility_panel_container` | `{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}` |
| Dock | `dock_container` | `{"id":"zoneThreeHoistTarget","position":"windowManager","type":"INJECTION_POINT_SOURCE"}` |

More facts from the test:

- The two Containers are not in the page `layout.default.items`. It stayed `[]`.
- The component inside sits in `overrides.composition` of the Container. `overrides.layout.default.items` names it, as in any Container.
- The node has 11 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `hoistedContent`, `isHidden`, `overrides`, `preset`, `propertyValues`, `slot` and `styles`. `slot`, `preset` and `styles` are `null`.
- The builder writes default styles to `overrides.layout.default.styles`. The utility panel is a flex column with `height` 100%. The dock is a flex row with `width` 100%.
- `sys_ux_screen.macroponent_config` gets the key `__hasUtilityPanel` = `{"type":"JSON_LITERAL","value":true}`. The builder writes no such key for the dock.

So the overlay rule of section 7.14.1 needs one more test: a root node outside the layout items is an overlay only when it has no `hoistedContent` key.

Not tested: which app shells offer the two roots. The test experience is a copy of "UIBM Gen C". In the editor preview the utility panel shows at the left of the body. The dock shows in a bar under the body.

## 7.6 Layouts

A layout says how a container places its children. UI Builder uses two CSS layout systems: flexbox and CSS grid. [VID QjHOqdHRybk 43:45] [DOC] Flexbox places items in one row or one column. Grid places items in rows and columns. [VID qFDvGFJDQv8 5:54]

### 7.6.1 What the builder picks

**Add content** on an empty place offers layouts first. [VID eB1Kr7kp1_4 43:00] The choices in the videos are these.

| Group | Choices | Evidence |
|---|---|---|
| Basic, "pre-configured column layouts" | Single column, 2, 3, 4 and 6 columns, side panel left, side panel right | [VID Ps2r2KlCA-U 8:44] |
| Advanced | Flexbox, Grid | [VID Ps2r2KlCA-U 8:44] |

The info text of Flexbox reads: "a container with vertical or horizontal layout structure... an advanced layout that is more configurable and flexible". [VID qzR_Rn-OJ7M 5:48] The same text is the description of the toolbox row "Grid Container" on our instance. [PDI]

Speakers give the limit of a column layout as six columns. [VID QjHOqdHRybk 43:45] [VID lkPvRoFqmXs 5:55]

Test B1-06 added all 10 entries of the tab **Layouts** on UI Builder 30.1.12. [TEST] The 8 column layouts are Single column, Two columns, Side panel left, Side panel right, Three columns, Side panels, Four columns and Six columns. The other 2 are Flexbox and Grid. Section 7.6.6 shows what the builder writes for each kind.

Column layouts work this way in the videos.

- Three columns start at 33% each. A fourth column changes all to 25%. [VID 7vlZu1c3ktI 1:00]
- The builder drags a column handle on the stage to set widths, such as 20 / 60 / 20. [VID 7vlZu1c3ktI 1:00]
- Right-click in the content tree adds columns, changes the layout or sets **Distribute columns evenly**. [VID A1Cun1VSUAY 28:40] [VID ZH2_iP08dk0 19:22]
- Column layouts nest. A flexbox container can sit inside a column. [VID eB1Kr7kp1_4 43:00]
- UI Builder does not convert existing pages to column layouts. [VID PdfKkQXckoU 13:07]
- A column has no "Hide component" setting. Wrap the content in a container to hide it. [VID 0e8Xkr5okbM 40:58]
- One speaker could not add padding on a column. [VID RcQJLoa5jLA 16:12]

Flexbox and grid settings in the Styles tab:

| Setting | Values | Evidence |
|---|---|---|
| Direction | row, row reverse, column, column reverse | [VID Akpc0xarW6s 27:29] |
| Align items, Justify content | start, centre, end, stretch, space evenly, space between, space around | [VID qzR_Rn-OJ7M 13:11] [VID V-wu7gaAzuc 79:08] |
| **Wrap child elements to multiple lines** | on or off | [VID 5FiBPnuB-Vc 25:44] |
| Gap | a size token or a custom value | [VID h24e-6Db9Y8 39:18] |
| Flex grow, shrink | per child | [VID qzR_Rn-OJ7M 13:11] |
| Grid columns and rows | a count such as 2, 3, 4, 6, or a size per column such as `2fr` | [VID qzR_Rn-OJ7M 13:11] [VID cHo_uWPeoec 39:48] |

A link **Show advanced layout options** opens more settings. [VID 5FiBPnuB-Vc 25:44] In flexbox, align items is the vertical axis and justify is the horizontal axis when the direction is row. [VID cHo_uWPeoec 39:48] The content tree shows whether a container is flex or grid. [VID qFDvGFJDQv8 5:54]

![The Styles tab of "Details Container" with the advanced layout options open. It shows Layout Type, Direction, Align items, Justify content and Gap.](../images/req-ch07-03.jpg)

A common recipe for a two-column page: a parent flex container in the row direction, with children of 80% and 20% width. [VID Lmdcura6wz4 21:46] One speaker prefers one flat grid to nested containers "so the browser doesn't have to do a lot of work". [VID D_zDqGQEJLY 2:45]

### 7.6.2 Where the page stores a layout

![The parts of the layout JSON and what they point to](../diagrams/ch07-layout-json.svg)

A page stores a layout in two places.

- `sys_ux_macroponent.layout` holds the layout of the root nodes of the page.
- `overrides.layout` of a container node holds the layout of its children. It has the same shape. [GH]

The second place matters for a Container. It draws an outer and an inner element, and the children stand in the inner one. `gap`, `flex-wrap`, `align-items` and `justify-content` in the node `styles` go to the outer element and do nothing. Write them in `overrides.layout.default.styles` (test OPS-1). [TEST] Chapter 4, section 4.4.7, has the detail.

The top keys of a layout object:

| Key | What it holds | Values seen |
|---|---|---|
| `default` | The layout part for the widest screen. | an object, see below |
| `version` | The layout model version. | `"3.0.0"`, `"3.1.0"`, or absent [SHARE] [GH] |
| `queries` | A list of overrides, one per breakpoint. | See 7.6.7 [SHARE] [PDI] |
| `disableAutoReflow` | Seen on node layouts. | `true` [SHARE] |

A layout with no content is `{}`. A wrapper macroponent has `layout = {}`. [SHARE]

**`version` is needed in `overrides.layout` too.** [TEST] The construct tests of prompt v1.0 (2026-11-29, dev435256, UI Builder 30.1.12) wrote Containers and a Custom modal whose `overrides.layout` had only the key `default`. The pages imported and installed with no error. At run time every child was 0x0 pixels: the children were in the DOM, inside the `sn-layout` element, but nothing showed, and the console had no error. UI Builder opened the page with no repair prompt, but the content tree showed an extra group node for each child, named after its `element_id` (for example Container 1 > "heading_1" > Heading 1). A PATCH that added `"version": "3.1.0"` to each `overrides.layout` made the children show. This was the cause of the failure in all six runs of tests T4, T5 and T6. The detail is in `tests/prompt-v1/T4/A/result.md`, `tests/prompt-v1/T5/A/result.md` and `tests/prompt-v1/T6/A/result.md`. So the rule "write `version`" holds for every layout object: the page `layout` and each `overrides.layout`. An `overrides.layout` of `null` is a different case: it worked on a repeater (test UIBT-33, section 7.11.2). [TEST]

The keys of a layout part:

| Key | What it holds | Values seen |
|---|---|---|
| `type` | The layout system. | `flex`, `grid` |
| `styles` | The CSS of the container. | `{"flex-direction":"column"}` |
| `items` | One entry per child. | `[{"element_id":"heading_1","styles":{}}]` |
| `templateId` | A 32-character ID of the layout template that the builder picked. | `5832fd4d53c31010e6bcddeeff7b12db` |
| `rules` | The CSS of the container in the old shape. `null` in new rows. | `null`, or an object |
| `children`, `root`, `isInline` | `null` in every sample. | `null` |

[SHARE] [GH] [PDI]

The keys of one item:

| Key | What it holds | Example |
|---|---|---|
| `element_id` | The `elementId` of the child node. | `"heading_1"` |
| `styles` | CSS for this child inside the layout. | `{"grid-area":"main"}`, `{"height":"66vh"}` |
| `rules` | Present on some items. | `{}`, `{"grid-area":"sidebar1"}` |
| `slotName` | In the old shape: a slot name in place of an element ID. | `"Main"` |

[SHARE] [GH]

In 438 layout parts of the Share sample, 347 are `flex` and 91 are `grid`. [SHARE] In 347 pages of the community repositories, 205 page layouts are `grid` and 142 are `flex`. [GH]

#### Template IDs

| `templateId` | Uses in the Share sample | What the notes say |
|---|---|---|
| `5832fd4d53c31010e6bcddeeff7b12db` | 313 | The default for both `flex` and `grid` parts. [SHARE] |
| (none) | 102 | Parts with no template. [SHARE] |
| `b09f467615f39010f87783c65626d825` | 9 | [SHARE] |
| `1afa9dc153c31010e6bcddeeff7b1280` | 4 | Used by a two-row grid on a portal landing page. [GH] |
| `f5ff467615f39010f87783c65626d829` | 4 | [SHARE] |
| `28bde4cd53431010e6bcddeeff7b12cc` | 3 | A single-column grid with the area `main`. [GH] [PDI] |
| `8374fc8153831010e6bcddeeff7b1267` | 1 | A two-column grid with areas `column1` and `column2`. [SHARE] |

The template records are not in any update set. [SHARE] On our instance a query of `sys_ux_macroponent` by these sys_ids returns no row. A query of `sys_metadata` also returns no row. [PDI] No table holds the templates. They live in the code of UI Builder (read-only case UIBT-135). [PDI] `5832fd4d53c31010e6bcddeeff7b12db` and `28bde4cd53431010e6bcddeeff7b12cc` are text constants in 6 UI Builder code assets (`sys_ux_lib_asset.content`) and in the script include `sn_uibtk_api.ComponentBuilderMetadata`. The first is the default of a container. The second is the default of a page. [PDI] The other ids of the table are in no asset. They most likely come from other releases of UI Builder. [UNSURE] Section 4.7.4 has the detail. A transpiler can copy a known `templateId` or leave the key out. 102 parts in the sample have none. [SHARE]

### 7.6.3 Flex layouts

A page with a full-height column:

```json
{"default":{"children":null,"isInline":null,"items":[{"element_id":"body_main","styles":{}}],"root":null,"rules":null,
 "styles":{"display":"flex","flex-direction":"column","height":"100%","min-height":"100%"},
 "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}
```

[PDI]

A repeater that centres its children with a gap from the theme:

```json
{"default":{"children":null,"items":[{"element_id":"favorite_button","styles":{}}],"root":null,"rules":null,
 "styles":{"align-items":"center","display":"flex","flex-direction":"column","gap":"var(--now-scalable-space--sm)"},
 "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}
```

[SHARE]

A generated column in version `3.1.0` has no `templateId`:

```json
"styles":{"align-items":"flex-start","box-sizing":"border-box","display":"flex","flex-direction":"column","height":"100%","justify-content":"flex-end","overflow":"auto"}
```

[GH]

### 7.6.4 Grid layouts

A grid inside a container:

```json
{"children":null,"items":[{"element_id":"app_file_categories","styles":{"height":"66vh"}},{"element_id":"new_app_file_right_side","styles":{}}],"root":null,"rules":null,
 "styles":{"box-sizing":"border-box","display":"grid","gap":"var(--now-scalable-space--xl)","grid-auto-columns":"1fr","grid-auto-rows":"1fr","grid-template-columns":"1fr 2fr","grid-template-rows":"1fr","overflow":"hidden"},
 "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"grid"}
```

[SHARE]

A grid with named areas. Each item sets its area in `styles`:

```json
{"default":{"items":[
   {"element_id":"6e4cb126c3121010f46b42583c40dd1c_Row_1","rules":{},"styles":{"background-color":"rgb(var(--now-color_grouped--blue-1))","background-image":"url(custom_portal_banner.svg)","background-position":"85% 100%","background-repeat":"no-repeat","background-size":"820px 382px","grid-area":"row1","height":"22rem","width":"100%"}},
   {"element_id":"container_1","rules":{},"styles":{"background-color":"rgb(var(--now-color_background--secondary))","grid-area":"row2"}}],
  "styles":{"grid-gap":"0px","grid-template-areas":"\"row1\" \"row2\"","grid-template-columns":"1fr","grid-template-rows":"auto 1fr","height":"100%","min-height":"400px"},
  "templateId":"1afa9dc153c31010e6bcddeeff7b1280","type":"grid"},"version":"3.0.0"}
```

[GH] In this example the first item ID is `<32 hex>_Row_1`. A grid from another template uses `<32 hex>_Column_1`. [SHARE]

The out-of-box List page uses one area: items `[{"element_id":"resizable_panes","styles":{"grid-area":"main"}}]` with `grid-template-areas: "main"`, `grid-template-columns: 1fr`, `grid-template-rows: minmax(400px,auto)` and `height: 100%`. [PDI]

An early video shows "CSS grid area" as a preview feature that an admin must turn on. [VID UdicyG8LdyY 24:50] [VID 42ZmioVMfzA 28:35]

### 7.6.5 The old slot-based shape

Older pages and layout templates name slots, not elements. The CSS of the container is in `rules`, and `styles` is `null`:

```json
{"default":{"children":null,"items":[{"rules":{"grid-area":"main"},"slotName":"Main","styles":{"display":"flex","flex-direction":"column"}}],
   "root":null,"rules":{"grid-gap":"1rem","grid-template-areas":"\"main\"","grid-template-columns":"1fr","grid-template-rows":"minmax(400px,auto)","height":"100%"},
   "styles":null,"templateId":"28bde4cd53431010e6bcddeeff7b12cc","type":"grid"}}
```

[GH] Root nodes of such a page choose their place with `"slot":"Main"`. In the new shape, nodes have `"slot":null` and the layout lists `element_id` values. [GH]

A page layout template with three slots:

```json
{"children":null,"items":[{"slotName":"Sidebar 1","rules":{"grid-area":"sidebar1"},"styles":{}},{"slotName":"Main","rules":{"grid-area":"main"},"styles":{"display":"flex","flex-direction":"column"}},{"slotName":"Sidebar 2","rules":{"grid-area":"sidebar2"},"styles":{}}],
 "root":null,"rules":{"grid-template-rows":"auto","grid-template-columns":"1fr 4fr 1fr","grid-template-areas":"\"sidebar1 main sidebar2\"","grid-gap":"0px 2rem","max-width":"90rem"},"styles":{"margin":"2rem auto 4rem auto"},"type":"grid"}
```

[SHARE] A video shows a page layout with the slots "sidebar 1", main and "sidebar 2". [VID qZfch57NrbY 13:11]

One repository ships such macroponents with a layout and no composition. Their names are "Fixed Width Two-One", "Fixed Width One-Four-One" and "Portal Page". They have `category = page`. [GH] A `sys_uib_template` row offers one of them in the page template picker: label "Portal Centered Column with Sidebars". [GH]

An older model existed before these. A community video names four layout systems: a 12-column row and column model, flexbox, grid and free placement. [VID h6upKLCfit4 0:48] The docs say pages on the oldest row and column model "are not upgradable and must be rebuilt". [DOC] Pages from two later releases show an **Update layout** button. The builder then picks **Keep new** or **Use old**. [DOC] [VID qFDvGFJDQv8 9:09]

### 7.6.6 Column layouts and `scratchPad`

A page stores a column layout as container nodes. UI Builder keeps extra editor data on these nodes in the key `scratchPad`. [SHARE] [GH]

The node of the column section:

```json
{"uib":{"layout":{"columnSection":{"breakpoints":[{"behavior":"stack","max-width":640,"styles":{"grid-template-columns":"1fr","height":"fit-content","max-height":"max-content","min-height":"min-content"}}],
 "children":[{"columnNumber":1,"unit":"%","width":50},{"columnNumber":2,"unit":"%","width":50}],
 "id":"UIB_COLUMN_SECTION_SINGLE_COLUMN_SECTION","styleConfig":{"external":{},"internal":{}}},"type":"columnSection"},"version":"1.0.0"}}
```

[SHARE]

Each column node under it:

```json
{"uib":{"layout":{"column":{"columnNumber":0,"id":"default","styleConfig":{"external":{},"internal":{}}},"type":"column"},"version":"1.0.0"}}
```

[SHARE] [GH]

Facts about these nodes.

- The column nodes use the Container macroponent. Their element labels are "Column 1" and so on. [GH]
- Their `elementId` has the form `__<random letters>__column_1`. [SHARE] [GH]
- The page layout names the section by its ID, such as `{"element_id":"column_layout_1"}`. [SHARE]
- The `overrides.layout` of the section is a grid. The layout stores two columns of 50% as `"grid-template-columns":"50fr 50fr"`. [SHARE]
- The section layout carries `"disableAutoReflow":true` and a `queries` entry for a width of 640 pixels. [SHARE]

A section with one column has the same shape. A page from a December 2025 export stores `"children":[{"columnNumber":1,"unit":"%","width":100}]` with the same `id` and the same `breakpoints` entry. [GH]

So the widths exist twice: as percent in `scratchPad` and as `fr` units in the layout styles. The runtime reads the layout styles. It does not need `scratchPad` (test UIBT-102). [TEST] The test wrote one column section two times, with the key and without it. Both pages showed the same two columns of 50 %. [TEST]

`scratchPad` is editor memory only. Without the key, UI Builder treats the section as a plain Container with grid settings. The tree shows the raw column labels. The canvas has no column width bar. With the key, the editor shows the column controls: the Columns stepper, "Distribute columns evenly" and Column gap. [TEST] So a transpiler should write both, to keep the page easy to edit.

**What the builder writes (test B1-06).** All 10 layouts use the Container definition `d356d14b6e293a3020a244b63d278d8f`. [TEST]

| Layout | Node | `scratchPad` | Properties written |
|---|---|---|---|
| The 8 column layouts | `column_layout_<n>` with child Containers. A child id is like `__<random>__column_1`. | `scratchPad.uib.layout.columnSection` | Only `hideEmptyStateUi` and `slotWrapperBehavior` |
| Flexbox | `container_1` | none | All 7 Container properties |
| Grid | `grid_container_1` | none | All 7 Container properties |

[TEST] The column widths are in `overrides.layout.default.styles["grid-template-columns"]`. The values seen are `50fr 50fr`, `20fr 80fr`, `33.33fr ...` and `16.66fr ...`. [TEST] So the builder writes `scratchPad` on column layouts only.

The pair `styleConfig.external` and `styleConfig.internal` matches a remark in a video. A container has an inner layer for its children and an outer layer for its place among other components. [VID 42ZmioVMfzA 27:40]

### 7.6.7 Responsive pages and breakpoints

The docs define three form factors. Desktop is 1281 pixels and wider. Tablet is 1280 pixels and smaller. Mobile is 500 pixels and smaller. A builder can "add up to three additional breakpoints". A custom breakpoint applies at its width and below. [DOC] A builder cannot edit the default form factors. [DOC]

A change at one form factor flows down to smaller form factors. It never flows up. [DOC] [VID X4SZxJBa-0w 5:16]

The builder chooses the mode when creating a page. UI Builder asks: "Would you like to build your page across breakpoints like desktop, tablet and mobile?" The two answers are **Build responsive** and auto reflow. [VID s9lgAOYkCvg 27:12] [VID WdDIT1QM7JM 11:18] On UI Builder 30.1.12 the two buttons are **Build responsive** (the default) and **Build without responsive**. [TEST]

Rules from the videos.

- Only new pages can use **Build responsive**. Existing pages and all templates stay on auto reflow. No conversion exists. [VID WdDIT1QM7JM 26:45] [VID s9lgAOYkCvg 27:12]
- A breakpoint selector sits at the top of the stage. [VID s9lgAOYkCvg 27:12]
- A value changed at a selected breakpoint is an override. An icon marks it, with a text such as "this value is specific to Mobile". [VID WdDIT1QM7JM 11:18]
- The structure of the page must be the same at all breakpoints. Styles and **Hide component** can differ. [VID X4SZxJBa-0w 5:16]
- Components must support the feature. [VID s9lgAOYkCvg 27:12]

![The breakpoint selector, open above the stage. It lists Default (Primary), Medium, Custom and Small, and the control "+ Add".](../images/req-ch07-04.jpg)

Test UIBT-42 read the same menu on UI Builder 30.1.12. [TEST] The entries are "Default (Primary) 1281px and up", "Medium (1280px) 1280px and below", "Custom (640px) 640px and below" and "Small (500px) 500px and below". The Custom entry is the form factor `custom_ff_1`. The test wrote `form_factors`, one `layout.queries` entry and one `CLIENT_RESPONSIVE_QUERY` value by hand. Both the layout and the property value switched at 640 px. [TEST] Chapter 4, sections 4.3.5 and 4.12.4, has the details.

The records store breakpoints in three places.

**1. `sys_ux_macroponent.form_factors`** names the breakpoints of the page:

```json
{
    "custom_ff_1": { "max-width": 640, "reference": "macroponent" },
    "custom_ff_2": { "max-width": 320, "reference": "macroponent" }
}
```

[GH] [PDI] The default value of the field is `{}`. [PDI] Older exports do not have this column. [SHARE]

A sample of 52 pages on our instance shows the range of values. The keys are `custom_ff_1`, `custom_ff_2`, `custom_ff_3` and, on one page, `custom_ff_narrow`. The `max-width` values are 320, 640, 768, 800, 900 and 1024. Every entry has `"reference":"macroponent"`. [PDI]

**2. `layout.queries`** overrides a layout part at a breakpoint:

```json
{"default":{"children":null,"items":[{"element_id":"column_layout_1"}],"root":null,"rules":null,"styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},
 "queries":[{"layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"},"queryId":"custom_ff_1"}],"version":"3.1.0"}
```

[SHARE] [GH] [PDI] A query names a `form_factors` key with `queryId`. Or it carries an inline `query` object, such as `"query":{"max-width":640}`. [SHARE]

**3. `styles.queries`** on a node overrides its CSS at a breakpoint:

```json
{"default": {"height": "100%", "overflow-y": "hidden"},
 "queries": [{"queryId": "custom_ff_1", "value": {"height": "auto"}}, {"queryId": "custom_ff_2", "value": {}}]}
```

[PDI]

A fourth place holds values that are not CSS. A property value or `isHidden` can differ per breakpoint. The page then stores the typed value `CLIENT_RESPONSIVE_QUERY`:

```json
"hideLabel": { "type": "CLIENT_RESPONSIVE_QUERY",
               "value": { "default": { "type": "JSON_LITERAL", "value": false },
                          "queries": [ { "queryId": "custom_ff_1", "value": { "type": "JSON_LITERAL", "value": false } },
                                       { "queryId": "custom_ff_2", "value": { "type": "JSON_LITERAL", "value": true } } ] } }
```

[GH]

| Key | What it holds |
|---|---|
| `value.default` | The typed value for the widest screen. |
| `value.queries[].queryId` | A breakpoint ID. |
| `value.queries[].value` | The typed value at that breakpoint. Any typed value can sit here, such as a `UNARY` or a `CLIENT_TRANSFORM_SCRIPT`. |

[GH] [PDI]

In the 52 pages of the sample, 204 property values and 37 `isHidden` values have this type. [PDI] So this type is how a page stores **Hide component** per breakpoint. One stored `isHidden`:

```json
{"type": "CLIENT_RESPONSIVE_QUERY", "value": {"default": {"type": "JSON_LITERAL", "value": null},
 "queries": [{"queryId": "custom_ff_1", "value": {"operation": {"operand": {"binding": {"address": ["showLeftMenu"]}, "type": "STATE_BINDING"}, "operator": "NOT"}, "type": "UNARY"}}]}}
```

[PDI]

Two kinds of `queryId` occur.

- A key of `form_factors` on the same page, such as `custom_ff_1`. [GH] [PDI]
- A built-in ID: `now_small` or `now_medium`. Pages use these IDs with `form_factors` set to `{}`. They occur in `layout.queries`, in `styles.queries` and in `CLIENT_RESPONSIVE_QUERY` values. [PDI]

The built-in IDs look like the default form factors of the docs. Test B1-11 settled the link. [TEST] A change at the menu entry "Medium (1280px)" writes the query id `now_medium`. A change at "Small (500px)" writes `now_small`. The docs call these two form factors Tablet and Mobile. [DOC] A third built-in ID, `now_default`, stands for the default value. It appears in the name of a client script that feeds one property. The name form is `<elementId>/<queryId>/<property>`, such as `stylized_text_1/now_default/text`. [GH]

The value `"reference":"macroponent"` is the same in every sample. One note reads it as a width that the runtime measures on the page, not on the browser window. [GH] Test UIBT-118 proved this reading and found a second value. [TEST]

| Value of `reference` | What the runtime measures |
|---|---|
| `macroponent` | The width of the page element |
| `page` | The width of the browser window |
| key left out | Nothing. The entry never matches. |

**Responsive edges (test UIBT-118).** The test changed the width of an iframe that held the page. [TEST]

| Query | Matches at | Switch seen between |
|---|---|---|
| `now_medium`, with `form_factors` = `{}` | 1280 px and below | 1280 and 1281 px |
| `now_small`, with `form_factors` = `{}` | 500 px and below | 500 and 501 px |
| A `form_factors` entry with `max-width` | Its width and below | |
| A `form_factors` entry with `min-width` 1000 | Never | |

- When `now_medium` and `now_small` both match, `now_small` wins. [TEST]
- `max-width` is the only condition that works. Other keys than `min-width` were not tried. [UNSURE]
- With the auto reflow flags `false` and no `queries`, flex rows become columns at 640 px and below. With the flags `true` they stay rows. That test did not split the three flags. Test AD2027 split the screen flag and the macroponent flag (section 7.6.8). [TEST AD2027]
- A binding works inside a `CLIENT_RESPONSIVE_QUERY`, as the default value and as a query value. [TEST]
- `default` and `queries` must stand inside the key `value`. Without that key the whole page is white and the browser console is empty. Only `syslog` shows a `NullPointerException` (test OPS-1; chapter 4, section 4.3.5). [TEST]

Layouts with `queries` have `"version":"3.1.0"` in the samples that were read by hand. [SHARE] [GH] [PDI]

`sys_ux_macroponent_variant` is a different feature. It maps a macroponent to a second macroponent for a device type (`mobile` or `tablet`). The fields are `default_macroponent`, `variant_macroponent`, `device_type` and `name`. The instance has one row. [PDI]

#### What the builder writes (test B1-11)

Test B1-11 made two pages in UI Builder 30.1.12 and answered the question each way. [TEST] Then the tester changed values at several breakpoints and read the rows after each Save. The test did not check the runtime at each width.

| Item | **Build responsive** | **Build without responsive** |
|---|---|---|
| `sys_ux_macroponent.form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` | `{}` |
| `layout.version` | `3.1.0` | `3.0.0` |
| `layout.queries` | One entry for `custom_ff_1` | The key is absent |
| `layout.default` | A flex column with `templateId` `5832fd4d53c31010e6bcddeeff7b12db` | The same |
| Editor | A breakpoint menu above the stage | No breakpoint menu. The stage shows 1366px |
| A component style, such as Width 300 | The node key `styles` = `{"default":{...},"queries":[{"queryId","value":{...}}]}` | `layout.default.items[]` = `{"element_id":"heading_1","styles":{"width":"300px"}}`. The node key `styles` stays `null` |
| A Body style at a breakpoint | A new `layout.queries[]` entry: `{"queryId","layout":{"items":[],"styles":{...},"type":"flex"}}` | Not possible |
| A property at a breakpoint | A `CLIENT_RESPONSIVE_QUERY` value | Not possible |
| **Hide component** at a breakpoint | `isHidden` as a `CLIENT_RESPONSIVE_QUERY` | Not possible |

The first `layout.queries` entry of a responsive page is `{"queryId":"custom_ff_1","layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"}}`. Both kinds of page have the same 7 keys in `sys_ux_screen.macroponent_config`.

**A custom breakpoint.** The tester clicked **+ Add** in the breakpoint menu and typed 900. The builder wrote `"custom_ff_2":{"max-width":900,"reference":"macroponent"}` to `form_factors`. The number in the key is the next free number. It does not follow the order of width. The builder wrote no `layout.queries` entry for the new breakpoint. That entry comes only when the author sets a Body style at the breakpoint. A Tabs component adds a breakpoint by itself: the editor shows "New breakpoint added" and writes `custom_ff_2` with `max-width` 320 (test B1-15).

**A property at a breakpoint.** The Heading level was 1. At the 900 px breakpoint the tester set it to 3. The builder wrote:

```json
{"type":"CLIENT_RESPONSIVE_QUERY",
 "value":{"default":{"type":"JSON_LITERAL","value":"1"},
          "queries":[{"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":"3"}}]}}
```

The builder wrote no `sys_ux_client_script` row for it. A literal value at a breakpoint is not a script. So the script name `<elementId>/<queryId>/<property>` does not exist for it.

**`isHidden` at a breakpoint.** **Hide component** at the 900 px breakpoint wrote the same type. The default is `null` and the query value is `true`:

```json
{"type":"CLIENT_RESPONSIVE_QUERY",
 "value":{"default":{"type":"JSON_LITERAL","value":null},
          "queries":[{"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":true}}]}}
```

**The built-in query ids.** The breakpoint menu had five entries after the change.

| Menu entry | `queryId` | In `form_factors` |
|---|---|---|
| Default (Primary), 1281px and up | none; the `default` part of each value | no |
| Medium (1280px), 1280px and below | `now_medium` | no |
| Custom (900px) | `custom_ff_2` | yes |
| Custom (640px) | `custom_ff_1` | yes |
| Small (500px), 500px and below | `now_small` | no |

A property change at Medium wrote a query with `"queryId":"now_medium"`. A change at Small wrote `"queryId":"now_small"`. A Body style at Small wrote a `layout.queries` entry with `"queryId":"now_small"`. A style at the default breakpoint goes to `styles.default` of the node.

**The cascade in the editor.** At Small the panel shows the 900 px values with a "900px" tag and the 1280 px value with a "1280px" tag. At Medium the 900 px values do not apply.

The empty pages that the Table API tests copy from "UIBM Gen C" have the same form as a **Build responsive** page. Not tested: the delete of a breakpoint, and item styles in `layout.queries`.

#### Row on wide, column on phone (prompt v1.0 test T5)

Test T5 of prompt v1.0 put three cards side by side on a wide screen and stacked them on a phone. [TEST] It ran on 2026-11-29 on dev435256, UI Builder 30.1.12. The tester measured the page in an iframe 1200 pixels wide and in an iframe 375 pixels wide, with `getBoundingClientRect`. The detail is in `tests/prompt-v1/T5/A/result.md`.

| Part | Form | Result |
|---|---|---|
| Row on wide, column on narrow | The page layout `default` is a flex row. One `layout.queries` entry for `custom_ff_1` sets `flex-direction: column`. | Works. Three cards in one row at 1200 px. One card per row at 375 px. [TEST] |
| Card padding | `padding: 16px` in the node `styles.default` of each card Container | Works. [TEST] |
| Equal widths | `flex: 1 1 0px` and `min-width: 0` on each card | Works on wide. On narrow it fails: in the column the basis 0 becomes a height basis, so each card is only 34 pixels high (its padding), and the 30-pixel heading overflows the card border. [TEST] |
| `disable_auto_reflow` = true on the screen | | No visible effect. The stacking came from the query. [TEST] |
| Cards with no `flex` (prompt v1.1 rerun) | Each card a Container with `padding: 16px`, no `flex` on the item | Works in both modes. In the row each card is as wide as its title (77.8, 76.1 and 92.4 pixels, all 88 pixels high), so the widths are **not** equal. At 375 px each card is 375 by 88 pixels, with the title inside: the cards keep their height. [TEST] `tests/prompt-v1.1/T5/A/result.md` |

So the row-to-column switch works with one `layout.queries` entry. Do not give the items `flex: 1 1 0px` when the parent turns into a column. No form for equal widths that also works in the column was tested. Two candidates are `flex: 1 1 auto` on the items, or a `queries` entry in the node `styles` that changes `flex` at `custom_ff_1`. [UNSURE] The rerun with prompt v1.1 used no `flex` at all: it settles the card height on a phone, but the row then has content widths (row "Cards with no `flex`" above). The cards in this test also needed `version` in their own `overrides.layout` (section 7.6.2).

The prompt v1.2 rerun of test T5 (2026-11-29) gave the same card sizes to 0.1 pixel, on both paths (update set and Fluent). [TEST] The window was 1512 pixels wide. The computed `flex` of each card was `0 1 auto`, and the gap was 16 pixels. So flex-row cards take their content width by default. Equal widths are still not tested. The detail is in `tests/prompt-v1.2/results-T5.md`.

[TEST] Prompt v1.9 test T5 (2026-11-30, path C) found the exact switch point of the `max-width: 640` query on `reference: macroponent`. In an iframe with no side frame, 900 px and 660 px gave the row, and 640 px gave the column (each card 640 by 88 pixels). So the query switches at a page area of 640 px (`tests/prompt-v1.9/results-T5.md`). Test PV110-T5 (2026-12-24, path C) measured the edge itself: a row at 641 px and a column at 640 px. At 768 px the page was still one row, with the same card widths as on a wide screen. [TEST]

### 7.6.8 Auto reflow

Auto reflow stacks a layout when the screen is narrow. The docs tie it to an accessibility rule: content must work at 400% zoom, which is 320 CSS pixels wide. [DOC] A community video says the same breakpoints serve tablets and phones. [VID NVLiXXY1BDc 42:00]

The switches for auto reflow:

| Level | Switch | Evidence |
|---|---|---|
| Instance | System property `glide.ux.autoreflow.disable` = `true`. The property exists on our instance with the value `false`. | [DOC] [PDI] |
| Experience | **Disable Auto Reflow** on `sys_ux_app_config`. The field is `sys_ux_app_config.disable_auto_reflow`, boolean, default `false`. | [DOC] [PDI] |
| Page | **Disable Auto Reflow** on `sys_ux_screen`. The field is `sys_ux_screen.disable_auto_reflow`, boolean, default `false`. | [DOC] [PDI] |
| Macroponent | `sys_ux_macroponent.disable_auto_reflow`, boolean, default `false` | [PDI] |
| Layout part | `"disableAutoReflow":true` in a node layout | [SHARE] [GH] |

A new page from UI Builder has `disable_auto_reflow = false` and `form_factors = {}`. [GH] Test B1-11: `form_factors` = `{}` is true for a page made with **Build without responsive**. [TEST] So auto reflow is on for a new page unless a switch turns it off.

**A window follows the switch of the macroponent.** [TEST AD2027] A page had `disable_auto_reflow` = `true` on `sys_ux_screen` and `false` on `sys_ux_macroponent`. At 390 px the rows of the page stayed rows. In a Custom modal of the same page every row and also a grid became one column. `flex: 1 1 240px` was then a height and left a hole of 240 px. With `true` on `sys_ux_macroponent` too, rows and grids in the modal stayed as written. In a window, give a part a `width` such as `min(100%, 240px)` and no flex basis in px.

The `breakpoints` entry in the column section `scratchPad` has `"behavior":"stack"` at `"max-width":640`. [SHARE] This matches the stacking of columns on a narrow screen.

Speakers in several years say that UI Builder experiences are "not responsive by default". [VID E-CFQsJgLKg 14:41] The docs state that Next Experience and workspaces do not support tablet or phone browsers. [DOC] Media queries in custom CSS are "not supported... yet". [VID h24e-6Db9Y8 40:55]

`sys_ux_layout_bounds` holds collected layout bounds per macroponent. Its fields are `macroponent`, `bounds` (json) and `macroponent_last_mod_count`. It is not an application file. The user `system` writes the rows. Our instance has three rows. [PDI] The three macroponents are "Quick link", "Experiences" and "Service desk landing page PAR SNC". [PDI] A transpiler does not write this table.

### 7.6.9 The auto reflow tables

Two tables hold the rules of auto reflow. `sys_ux_auto_reflow_engine` names an engine. `sys_ux_auto_reflow_rule` holds one rule for one component at one width. Both tables extend `sys_metadata`. Their package is "UX Framework". [PDI] So an update set captures their rows as application files.

![The auto reflow engine, its rules and the switches](../diagrams/ch07-auto-reflow.svg)

No Share update set and no repository in our sources ships a row of either table. [SHARE] [GH] The docs pages in our notes do not name the tables. All facts in this section come from our instance. [PDI]

#### `sys_ux_auto_reflow_engine` (UX Auto Reflow Engine)

| Field | Label | Type | What it holds | Value on the one row |
|---|---|---|---|---|
| `sys_ux_auto_reflow_engine.name` | Name | translated_field(255), mandatory | The engine name. | `Default Reflow Engine` |
| `sys_ux_auto_reflow_engine.active` | Active | boolean, default `true` | Turns the engine on. | `true` |
| `sys_ux_auto_reflow_engine.default` | Is Default | boolean, default `false` | Marks the default engine. | `true` |
| `sys_ux_auto_reflow_engine.description` | Description | translated_text(4000) | Free text. | empty |

[PDI] The instance has one row. Its sys_id is `3509a3597711211007e85e4aef5a993c`. It is in the Global scope. The user `admin` created it on 2023-02-28, and nothing changed it later. [PDI] All 18 rules point to this engine. [PDI]

The table allows more than one engine. No field on `sys_ux_app_config`, `sys_ux_screen` or `sys_ux_macroponent` has "reflow" in its name except `disable_auto_reflow`. [PDI] So the notes do not show how an experience would choose a second engine. [UNSURE]

#### `sys_ux_auto_reflow_rule` (UX Auto Reflow Rule)

| Field | Label | Type | What it holds |
|---|---|---|---|
| `sys_ux_auto_reflow_rule.name` | Name | translated_field(255) | The rule name. |
| `sys_ux_auto_reflow_rule.reflow_engine` | Auto Reflow Engine | reference to `sys_ux_auto_reflow_engine`, mandatory | The engine that owns the rule. |
| `sys_ux_auto_reflow_rule.type` | Type | choice, default `macroponent` | `macroponent` (label Macroponent) or `repeater` (label Repeater). |
| `sys_ux_auto_reflow_rule.component` | Component | reference to `sys_ux_macroponent`, mandatory in the dictionary | The component that the rule changes. Empty on the repeater rule. |
| `sys_ux_auto_reflow_rule.max_width` | Maximum Width | integer, mandatory | A width in pixels. The values are 640, 500 and 320. |
| `sys_ux_auto_reflow_rule.css` | CSS | json(8000) | The hint says: "JSON object for auto reflow CSS". |
| `sys_ux_auto_reflow_rule.property_values` | Property Values | json(8000) | The hint says: "JSON object for auto reflow property values". |
| `sys_ux_auto_reflow_rule.active` | Active | boolean, default `true` | Turns the rule on. `true` on all 18 rows. |
| `sys_ux_auto_reflow_rule.description` | Description | translated_text(4000) | Free text. Empty on all 18 rows. |

[PDI] Appendix A lists the same fields.

The label of `max_width` is "Maximum Width". A custom breakpoint in `form_factors` uses the same key name, `max-width`, and applies at that width and below. [DOC] So a rule most likely applies at its `max_width` and below. No source states this for the rule table. [UNSURE]

#### The 18 rules

| Rule name | Component (`sys_ux_macroponent.name`) | `type` | `max_width` | Fills | Rule scope |
|---|---|---|---|---|---|
| Default rule for Page | Page Template | `macroponent` | 640 | `css` | `global` |
| Default rule for Containers | Container | `macroponent` | 640 | `css` | `global` |
| Default rule for Collapsible Container | now-facade-container-collapsible | `macroponent` | 640 | `css` | `global` |
| Default rule for Repeaters | empty | `repeater` | 640 | `css` | `global` |
| Default rule for Resizable Panes | Resizable panes | `macroponent` | 640 | `css`, `property_values` | `global` |
| Default rule for Tabs | Tabs | `macroponent` | 640 | `css`, `property_values` | `global` |
| Default rule for Tabs Compact | Tabs | `macroponent` | 320 | `css`, `property_values` | `global` |
| Default rule for Contextual Sidebar | Legacy Contextual sidebar | `macroponent` | 640 | `css`, `property_values` | `global` |
| Default rule for Contextual Sidebar Compact | Legacy Contextual sidebar | `macroponent` | 320 | `css`, `property_values` | `global` |
| Default rule for Content Sidebar | sn-canvas-sidebar | empty | 640 | `property_values` | `global` |
| Default rule for Toolbar | sn-canvas-toolbar | `macroponent` | 640 | `property_values` | `global` |
| Default rule for Chat Shell | Agent Chat Shell | `macroponent` | 640 | `property_values` | `sn_omnich_interact` |
| Default rule for Inbox | Agent Inbox | `macroponent` | 640 | `property_values` | `sn_omnich_interact` |
| Default rule for Playbook Monolith | Playbook | `macroponent` | 640 | `css`, `property_values` | `sn_playbook_exp` |
| Default rule for Playbook Activity Viewer | Playbook Activity Viewer | `macroponent` | 640 | `css`, `property_values` | `sn_playbook_exp` |
| Auto reflow rule for email client composer connected | Email composer | `macroponent` | 640 | `css`, `property_values` | `now_email_client` |
| Auto reflow rule for email client viewer connected | Email viewer | `macroponent` | 640 | `css`, `property_values` | `now_email_client` |
| CMDB NLQ Search | CMDB NLQ Search Connected | `macroponent` | 500 | `property_values` | `sn_cmdb_ws` |

[PDI]

What the rows show.

- 11 rules are in the Global scope. 7 rules are in 4 other scopes. [PDI] So a plugin can ship a rule for its own component.
- A component can have two rules at two widths. Tabs has one rule at 640 and one at 320. Legacy Contextual sidebar has the same pair. [PDI]
- The rule "Default rule for Page" points to "Page Template" (`19be392623033300f4b4c50947bf65ba`). Every page from UI Builder extends that macroponent. Section 7.5 describes it.
- The rule "Default rule for Containers" points to the Container macroponent `d356d14b6e293a3020a244b63d278d8f`. [PDI]
- The repeater rule has no component. A repeater has no macroponent row, as section 7.3.2 explains. The `type` value `repeater` takes the place of the reference. [PDI]
- One rule has an empty `type`: "Default rule for Content Sidebar". [PDI]
- No rule points to the macroponent "Contextual sidebar" (`a2f6b4fc282ec180d06e96c54a359e3d`). The two sidebar rules point to "Legacy Contextual sidebar" (`5eaab08d6314088e41409c303674622a`). [PDI] A rule binds to one macroponent by the reference `sys_ux_auto_reflow_rule.component`. The table has no tag field (read-only case UIBT-135). [PDI] The two Tabs rules point to Tabs (`b324da974cef96f2db1d484cfeda4e3e`). So by reference, no rule covers the newer Contextual sidebar. [PDI] Tabs and the newer Contextual sidebar share one `root_component`, with the tag `now-uxf-tab-set`. If the engine matched by tag, the Tabs rules would cover the sidebar. The rows cannot show that. [UNSURE]

#### The `css` JSON

The value is a JSON object. It is not CSS text. Four keys occur.

| Key | What it holds | Values seen |
|---|---|---|
| `display` | The layout system of the container. | `"flex"` |
| `reference` | See below. | `"page"` |
| `styles` | CSS for the container. | `{"flex-direction":"column","min-width":null,"height":"auto"}` |
| `itemStyles` | CSS for each child. | `{"min-width":null,"height":"auto"}`, `{"height":"100%"}`, `{"min-width":null,"height":"100vh"}` |

[PDI]

The rule "Default rule for Containers", as stored:

```json
{
    "display":"flex",
    "reference":"page",
    "styles":{
        "flex-direction":"column",
        "min-width":null,
        "height":"auto"
    },
    "itemStyles":{
        "min-width":null,
        "height":"auto"
    }
}
```

[PDI] The repeater rule has the same value. The rules for Page and for Collapsible Container have the same value with no `itemStyles`. [PDI]

So the default rule turns a container into a flex column. It removes the minimum width and the fixed height of the container and of each child. A value of `null` appears to remove a style. [UNSURE]

These styles match a stored page. The Share sample in section 7.6.7 has a `layout.queries` entry with the styles `{"flex-direction":"column","height":"auto","min-width":null}` and the type `flex`. [SHARE] These are the three styles of the rules for Page and for Containers. Chapter 4 (4.12.4) reports the same match on a new page of our write tests. The width 640 of the rule is also the width of `custom_ff_1`. [PDI] [TEST] So **Build responsive** seems to copy the rule into the new page as `layout.queries`. No source states that. [UNSURE]

#### The `property_values` JSON

The value is a JSON object with two keys.

| Key | What it holds | Values seen |
|---|---|---|
| `reference` | See below. | `"page"` |
| `propertyValues` | A map from property name to a plain value. | see the table below |

[PDI]

The rule "Default rule for Tabs Compact", as stored:

```json
{
    "reference":"page",
	"propertyValues":{
    	"position":"top",
        "size":"md",
    	"hideLabel":true
	}
}
```

[PDI]

The values are plain JSON. They are not typed values such as `{"type":"JSON_LITERAL","value":true}`. [PDI] This differs from `propertyValues` on a composition node.

| Rule | `propertyValues` |
|---|---|
| Default rule for Tabs (640) | `"position":"top"`, `"size":"md"`, `"hideLabel":false` |
| Default rule for Tabs Compact (320) | `"position":"top"`, `"size":"md"`, `"hideLabel":true` |
| Default rule for Contextual Sidebar (640) | `"position":"top"`, `"hideLabel":false` |
| Default rule for Contextual Sidebar Compact (320) | `"position":"top"`, `"hideLabel":true` |
| Default rule for Resizable Panes | `"singleColumn":true` |
| Default rule for Content Sidebar | `"expand": true` |
| Default rule for Toolbar | `"horizontal": true` |
| Default rule for Chat Shell, Default rule for Inbox | `"fullWidth": true` |
| Default rule for Playbook Monolith, Default rule for Playbook Activity Viewer | `"compactMode":true` |
| The two email client rules | `"columnLayout": { "singleColumn":true }` |
| CMDB NLQ Search (500) | `"verticalLayout": true` |

[PDI]

The property names are properties of the component. `position`, `size` and `hideLabel` are properties of Tabs. `singleColumn` is a property of Resizable panes. `compactMode` is a property of Playbook. Section 7.4 lists them. [PDI] So a rule sets normal component properties when the screen is narrow.

The Tabs rules suggest what a user sees. At 640 pixels, tabs at the side move to the top. At 320 pixels, the tab labels hide and only the icons stay. Section 7.13.1 notes that a tab with no icon is then invisible.

The Tabs rules also match a stored page. The `CLIENT_RESPONSIVE_QUERY` sample in section 7.6.7 sets `hideLabel` to `false` at `custom_ff_1` and to `true` at `custom_ff_2`. That page defines `custom_ff_1` as 640 pixels and `custom_ff_2` as 320 pixels. [GH] These are the widths and the values of the two Tabs rules. [PDI] So on a responsive page UI Builder seems to copy the rule values into the node. No source states that. [UNSURE] Chapter 4 (4.3.5) shows the same match.

#### The key `reference`

Every rule has `"reference":"page"`. The key is inside `css` on rules with no `property_values`. It is inside `property_values` on the other rules. [PDI] A custom breakpoint in `form_factors` has `"reference":"macroponent"`. Section 7.6.7 shows it. So the key has at least two values. The likely reading is that it names the box that the runtime measures. [UNSURE] No source states what `page` and `macroponent` mean here.

#### What this means for a transpiler

- A transpiler does not need to write these tables for a normal page. The 18 rules ship with the platform and its plugins. [PDI]
- A page gets auto reflow with no extra record. The rules for Page Template, Container and the repeater cover the basic layout nodes. [PDI]
- To keep a fixed layout, use a switch from section 7.6.8.
- A custom component can ship its own rule. The rule needs `reflow_engine` = `3509a3597711211007e85e4aef5a993c`, `component` = the wrapper macroponent, `max_width`, and `css` or `property_values`. Seven plugin rows follow this form. [PDI] No write test has checked a customer rule. [UNSURE]
- A component in a rule must have the property that the rule sets. Declare the property in `sys_ux_macroponent.props`.

Three catalogue rows cover the switches: F-SET-033, F-PAGE-026 and F-WSP-046. Chapter 17 holds the catalogue.

## 7.7 Styles

### 7.7.1 The Styles tab

The Styles tab sets the CSS of the selected node. The sections in the videos are alignment, sizing, spacing (margin and padding), background, border and shadow. [VID jPsoEgePh_I 11:20] [VID qFDvGFJDQv8 12:58]

The screenshot in section 7.1 shows the tab for the page body. It has a **Spacing** box with margin and padding, a **Background** section with a plus, and a link **Show advanced configuration options**. [PDI]

Details from the videos.

- Margin and padding show as a box diagram. The builder sets all sides or each side. [VID eB1Kr7kp1_4 39:25]
- Sizes use tokens with names such as S, M, L, XL and 3XL. Custom values such as `rem` and `px` are allowed. [VID eB1Kr7kp1_4 39:25] [VID Ujw_Tm9_smI 2:24]
- Colours come from the theme of the experience. A change of theme later changes the page colours. A hex input covers colours outside the theme. [VID qFDvGFJDQv8 12:58]
- The plus on a section adds the property. The minus removes it. They do not expand or collapse the section. [VID qFDvGFJDQv8 15:35]
- **View and edit CSS** shows the CSS behind the sections. Edits go both ways. [VID qFDvGFJDQv8 15:35]
- The CSS editor completes property names and values. It completes theme variables when the builder types `--`. [VID Lmdcura6wz4 37:43] [VID mxQ0GZDhIWA 9:00]
- A property menu offers "use custom CSS value" in place of the picker. [VID Lmdcura6wz4 11:55]
- A page on the old layout model lacks these sections. Builders wrote container CSS by hand there. [VID qFDvGFJDQv8 12:23]

### 7.7.2 What the styles can reach

The Styles tab styles the host element of the component. It cannot style the inside of the component. [VID 3KDrbJK25FA 55:43] An example: `background-color: red` on a Button colours the host `now-button`, not the inner `<button>`. [VID 3KDrbJK25FA 55:43] A speaker adds that browser inspection is "not all that useful" because of the shadow DOM. [VID cGrj_NuyAX0 43:05]

Limits that the speakers state:

| Limit | Evidence |
|---|---|
| The styles are inline. Pseudo selectors such as `:hover` and `:active` are not available. | [VID cXkMWtMmHL8 8:55] |
| No odd and even row styling. | [VID cXkMWtMmHL8 8:55] |
| No data-bound styles: "you can't do any dynamic styling right now". | [VID BGqsCO4YC9M 43:14] |
| No media queries in custom CSS. | [VID h24e-6Db9Y8 40:55] |
| No stylesheet and no CSS library such as Bootstrap. | [VID 3KDrbJK25FA 53:00] [VID Lmdcura6wz4 27:37] |
| A builder cannot change the background colour of a button in UI Builder. The theme sets it. Hand-written styles changed the text colour of a bare button (section 7.7.4). | [VID QjHOqdHRybk 42:57] [TEST PONDLIGHT] |

Two later features loosen the limit on dynamic styling. A page can bind a style class, as section 7.7.5 shows. And styles can differ per breakpoint, as section 7.6.7 shows. [PDI]

The table is about the Styles tab. The property `css` of Stylized text is not under these limits. It took `::before` and `::after`, `@keyframes`, a `prefers-reduced-motion` query and a binding in test OPS-1. [TEST] Section 7.4.2 has the rules.

In an early release the Styles tab was one CSS block that started with `* { }`. Any other selector had no effect. The editor showed the message "Only global * CSS block will be considered." [VID Akpc0xarW6s 39:12]

The advised order of styling: the theme first, then the body or main container, then single components. [VID mxQ0GZDhIWA 40:06]

### 7.7.3 Where the page stores styles

CSS for one component can sit in three places.

| Place | What it holds | Example |
|---|---|---|
| `styles` of the node | CSS of the component host. | `{"width":"100%"}` [GH] |
| `items[].styles` in the layout of the parent | CSS of the component as a child of the layout. | `{"grid-area":"main"}`, `{"height":"66vh"}` [SHARE] |
| `styles` of a layout part | CSS of the container for its children. | `{"display":"flex","flex-direction":"column"}` [SHARE] |

The first row does not place children. For a Container, write `gap`, `align-items`, `justify-content` and `flex-wrap` in the third place (test OPS-1, section 7.6.2). [TEST]

The node key `styles` has five forms in the samples.

| Form | Example | Count in the Share sample |
|---|---|---|
| `null` | `"styles":null` | 308 |
| Empty object | `"styles":{}` | 240 |
| Flat CSS map | `{"width":"100%"}` | 244 |
| Wrapper with `default` | `{"default":{"margin-bottom":"var(--now-scalable-space--md)"}}` | 89 |
| Wrapper with `default` and `queries` | `{"default":{"height":"150px"},"queries":[{"queryId":"custom_ff_1","value":{"height":"auto"}}]}` | 2 |

[SHARE] [GH]

The CSS keys are plain CSS property names with hyphens. The values are strings. [SHARE] On our instance one page also uses logical properties such as `padding-block-start` and `padding-inline-end`. [PDI]

Test UIBS-13 sampled two controls on a responsive page. [TEST] **Flex item** and **Sizing** write to the node `styles.default`: Grow and Width 200 gave `{"default":{"flex":"1 0 auto","width":"200px"}}`. They did not write to `layout.default.items[].styles` or to `style_config`. The other controls were not sampled. [UNSURE] The Styles tab of a component has these groups, top to bottom: Style class (a picker of existing classes), Flex item (Flex None, Grow, Shrink, Custom; Alignment), Sizing (Width, Min. W, Max. W, Height, Min. H, Max. H) and Spacing (Margin, Padding). A safe rule for a transpiler: put host CSS in the node `styles`, and put grid placement in the parent `items[].styles`.

Test UIBT-41 adds one limit to this rule. [TEST] Write the node `styles` as the wrapper with `default`, such as `{"default":{"padding":"12px"}}`. The flat CSS map works at runtime. But UI Builder 30.1.12 does not show it on the stage, and the Styles panel shows Padding 0. The wrapper with `default` shows in both places. A style in `items[].styles` shows on the stage but not as node padding in the Styles panel. A plain Save kept the flat map. Chapter 4, section 4.4.7, has the table.

### 7.7.4 Theme variables and theme hooks

A theme hook is a CSS custom property that a theme sets and a component reads. Chapter 11 describes themes and hooks. Styles on a page use the same hooks.

Real values from stored styles:

| Value | Use | Evidence |
|---|---|---|
| `var(--now-scalable-space--sm)` | A gap or margin from the theme spacing scale | [SHARE] |
| `var(--now-scalable-space--xl)` | A larger gap | [SHARE] |
| `rgb(var(--now-color_background--secondary))` | A background colour | [GH] |
| `rgb(var(--now-color_grouped--blue-1))` | A colour from a grouped palette | [GH] |
| `RGB(var(--now-color--neutral-5))` | A text colour | [PDI] |
| `rgba(var(--now-color--primary-0), var(--now-opacity--least))` | A colour with an opacity from the theme | [PDI] |

Colour hooks hold three numbers for red, green and blue. So a style must wrap the hook in `rgb(...)` or `rgba(...)`. [GH] [PDI]

A custom component can define its own hooks. One Share component uses the tag as a prefix: `var(--x-363288-uib-drawer-background,var(--now-color_background--primary,255,255,255))`. [SHARE]

A speaker states the rule: the framework does not allow a stylesheet, and components expose theming hooks only. [VID 9cmCOxE2gaY 50:45] Hover styling of a component is possible only through its hook in the theme. [VID h24e-6Db9Y8 40:55] UI Builder uses the same theme variables as Theme Builder. [VID eB1Kr7kp1_4 39:25]

**A hook can also stand in the styles of a Container.** [TEST PONDLIGHT] It then reaches the stock components inside it, and no theme row is needed. The value is three numbers, and each state has its own name. This made the text of a bare button light on a black page:

```json
{"default": {"background": "#111111",
  "--now-button--bare_primary--color": "237, 237, 237",
  "--now-button--bare_primary--color--hover": "237, 237, 237",
  "--now-button--bare_primary--color--active": "237, 237, 237"}}
```

Test AD2027 did the same with hooks of the card, in the styles of the card itself (section 7.4.8). [TEST AD2027]

**A custom property of your own gives a page one size.** [TEST PONDLIGHT] Set it on a Container. It also reaches `var()` in the `css` of a Stylized text below it, and a query can change it for a narrow page. The page was looked at 1512, 844, 667 and 375 px wide:

```json
{"default": {"width": "100%", "height": "100%", "position": "relative", "overflow": "hidden",
   "--u": "calc(min(100vw / 48, (100vh - 52px - 64px) / 30))"},
 "queries": [{"queryId": "custom_ff_1", "value": {"--u": "calc(min(100vw / 48, (100vh - 52px - 132px) / 30))"}}]}
```

### 7.7.5 Style classes: `sys_ux_macroponent.style_config`

A page can define named style classes. A video shows the steps: **Styles > Style class**, add a named class, paste CSS, **Apply**. The builder then selects the class on other components. [VID gdUJabkvhUA 28:45]

![The Styles tab of "Details resizable panes". The field "Style class" is empty. Its "..." button is greyed in another scope.](../images/req-ch07-10.jpg)

The page stores the classes in `sys_ux_macroponent.style_config`. The default value of the field is `{}`. [PDI]

```json
{
    "classes": [
        {
            "default": {
                "base": {
                    "background-color": "rgba(var(--now-color--primary-0), var(--now-opacity--least))"
                }
            },
            "name": "background-light-blue"
        },
        {
            "default": {
                "base": {
                    "padding-top": "5rem"
                }
            },
            "name": "sgw-ai-top-spacing"
        }
    ],
    "rules": []
}
```

[PDI]

| Key | What it holds |
|---|---|
| `classes[]` | The list of classes. |
| `classes[].name` | The class name. |
| `classes[].default.base` | A CSS map. |
| `rules` | An array. Empty in every sample. [UNSURE] |

[PDI]

A node uses a class through the key `styleClass`. The value is a typed value that gives the class name. So a binding can switch the class:

```json
{"transform": {"operands": {"container": [
    {"binding": {"address": ["isAiMode"]}, "type": "STATE_BINDING"},
    {"type": "JSON_LITERAL", "value": "sgw-ai-gradient"},
    {"type": "JSON_LITERAL", "value": ""}], "type": "LIST_CONTAINER"}, "operator": "IF"}, "type": "CLIENT_TRANSFORM"}
```

[PDI] This node has the class `sgw-ai-gradient` when the client state parameter `isAiMode` is true. [PDI]

The app shell macroponent "Workspace App Shell" also uses `style_config`. Its classes are `display-chat-shell` and `hide-chat-shell`. The second sets `display:none`. [PDI]

The words `default` and `base` suggest other keys for breakpoints and states. No sample shows one. [UNSURE] Older exports do not have the `style_config` column. [SHARE]

### 7.7.6 CSS inside a component

Some components have a property for their own CSS. This CSS applies inside the component.

- Stylized text has the property `css` with the type `css` and the default `* { }`. [PDI] Its editor has a **Variables** tab that lists the theme variables. [VID mxQ0GZDhIWA 9:00]
- Tabs and Contextual sidebar have the property `tabStyles` with the type `css`. [PDI]
- The Kanban Board has a `styles` property. Its lane objects also take styles for parts of a lane. [PDI] [VID klm-HJr7KVE 2:49]
- Resizable panes has `dividerStyles`. [PDI]

Four properties on the toolbox macroponents of our instance have the type `css`. [PDI]

### 7.7.7 Background images

A background image is a CSS value in the styles. The stored form in one repository is `"background-image":"url(custom_portal_banner.svg)"`, with `background-position`, `background-repeat` and `background-size` next to it. [GH]

Videos report different forms that worked for the speaker. One used `url('<name>.jpg')` with an exact file extension. [VID Lmdcura6wz4 14:27] One needed a leading slash, like `url("/now_fitness_portal_background.jpg")`. [VID U0ypBJ72syQ 22:39] The image is first uploaded as an image record of the platform. [VID U0ypBJ72syQ 22:39]

One speaker met a bug. The plus on Background first adds a background colour. An image added after it stays hidden until the builder deletes the colour entry. [VID Lmdcura6wz4 14:27]

## 7.8 Component visibility

Every component has a section **Component visibility** in the Configure tab. The screenshot in section 7.1 shows it. [PDI] The property is **Hide component**. A value of true hides the component. [VID cfVUh14M268 6:50] [VID mEhtN5SslZ8 8:04]

The value can be a fixed value, a data binding, a formula or a script. [VID jFENqplU9bE 46:45] The property has a test value. The test value changes only the stage of the editor. [VID BGqsCO4YC9M 19:15] A hidden component also leaves the stage. Set the test value to false to edit it. [VID Akpc0xarW6s 33:56]

The content tree marks a component that has a hide condition with a crossed-out eye icon. [VID QZaDPqlX6mw 43:25] The screenshot shows an icon of this kind on "Workspace profile link" and "Heading shift text". [PDI]

The node stores the value in `isHidden`. It is a typed value.

| Stored value | Meaning | Count in the Share sample |
|---|---|---|
| `{"type":"JSON_LITERAL","value":null}` | Always visible. This is the default. | part of 731 `JSON_LITERAL` |
| `{"type":"STATE_BINDING","binding":{"address":["hideAISpecialist"]}}` | Hidden when the client state parameter is true. | 24 |
| `BINARY` | A comparison, such as a state value equal to a number. | 50 |
| `UNARY` | `NOT` of a value. | 29 |
| `CLIENT_TRANSFORM` | A formula. | 30 |
| `CLIENT_TRANSFORM_SCRIPT` | A script. | 12 |
| `CLIENT_RESPONSIVE_QUERY` | A different value per breakpoint. Section 7.6.7 shows a sample. | none in the Share sample [PDI] |

[SHARE] [PDI] `BINARY` and `UNARY` values nest. The copy of the standard record page in one repository has 87 `BINARY` and 11 `UNARY` values. The `isHidden` of its node `record_page_tabs` nests them four levels deep. The operators are `AND`, `OR`, `EQUAL`, `NOT_EQUAL` and `NOT`. [GH]

On 7 nodes of the Share sample the key holds `null` with no typed wrapper. [SHARE] On our instance one conditional node has `{"type":"JSON_LITERAL","value":""}`. [PDI]

A script for the property is named `evaluateProperty` and returns true to hide:

```js
function evaluateProperty({api, helpers}) {
  if (api.item.value.state.value == 6 || api.item.value.state.value == 7 || api.item.value.state.value == 8) {
    return true;   // true = hide
  } else {
    return false;
  }
}
```

[VID Y8gfGxmj-zM 108:09] The script reads the current repeater item through `api.item.value`. [VID cHo_uWPeoec 23:58]

Patterns from the videos.

- A page with several screens: three containers, each shown when a client state parameter is 1, 2 or 3. [VID SfudBJygD7g 4:56]
- Put the hide binding on a wrapping container when the component should stay simple. [VID BGqsCO4YC9M 18:27]
- Hide a component, do not delete it, when a page template may need it later. [VID foQ2zFjDTQI 10:40]
- Inside a repeater, the data picker did not offer the repeater value for **Hide component** in one video. The speaker used a script. [VID hJSDMHPIJSI 4:37]

**A press can hit what has just come under the mouse.** [TEST AD2027] Two columns stood in the same place, and `isHidden` swapped them with no pause. A player who pressed the button of the first column quickly hit a button of the second one with the next press, and a new game began. Two steps stopped it, seen in a browser before and after:

- Keep the place of the old button empty: give the new column a `min-height` and put its buttons elsewhere.
- Let the script ignore presses for one second after the change.

**Hide a text by the number of rows.** A text "No scores yet" whose `isHidden` looked at the number of rows of a look-up showed with no rows and was gone after the first row (the second run of test PV110-T13). [TEST]

A hidden component is still loaded with the page. A speaker prefers the conditional renderer for whole sections. [VID F_QjTIF3m-E 30:59]

Each tab of a Tabs component has its own **Hide tab** setting that can be bound. [VID QZaDPqlX6mw 41:01] A preset can also carry a hide rule in `sys_ux_component_preset.hide_component`. Section 7.10.2 gives examples. [PDI]

## 7.9 The conditional renderer

The conditional renderer shows one of several pieces of content. The builder adds conditions. Each condition has a name, a type and a condition. The type is "empty container" or "single component". The condition is **Always**, a bound boolean or a formula. [VID F_QjTIF3m-E 21:50]

The runtime checks the conditions from top to bottom. It renders only the first true one. Keep one **Always** container at the bottom. [VID F_QjTIF3m-E 21:50] A click on a condition in the content tree previews it on the stage. [VID F_QjTIF3m-E 31:47]

The page stores it as a node with `definition.type` `CONDITIONAL`:

```json
{"definition": {"id": null, "type": "CONDITIONAL"},
 "elementId": "conditional_cmdb_ai_search", "elementLabel": "Conditional CMDB AI Search",
 "eventMappings": [], "isHero": false, "isHidden": {"type": "JSON_LITERAL", "value": ""},
 "isNonDestructive": false, "overrides": null, "propertyValues": {}, "slot": null, "styles": null,
 "conditionals": [
   {"condition": { "...": "a typed value" },
    "item": {"definition": {"id": "d356d14b6e293a3020a244b63d278d8f", "type": "MACROPONENT"},
             "elementId": "cmdb_ai_search_result_container", "...": "a normal node"}}
 ]}
```

[PDI]

Each entry of `conditionals` has two keys. `condition` is a typed value. `item` is a normal composition node. [PDI] The condition in the sample is a `BINARY` with the operator `AND` over three `DATA_OUTPUT_BINDING` values. [PDI]

The children are under `conditionals[].item`, not under `overrides.composition`. `overrides` is `null` on the conditional node. [PDI]

A wider read of 34 pages on our instance found 60 conditional nodes with 92 entries. Every entry has exactly the two keys. The `condition` types are `BINARY` (47), `STATE_BINDING` (18), `CLIENT_TRANSFORM` (16), `CLIENT_TRANSFORM_SCRIPT` (5), `UNARY` (4) and `ELEMENT_BINDING` (2). [PDI] An `item` can be a viewport node. One app shell has an `item` with `definition.type` `MACROPONENT_VIEWPORT`. [PDI] A `condition` inside a repeater can use `REPEATER_ITEM_BINDING`. [PDI] So the conditional renderer works inside a repeater.

No entry in that read has a literal condition. So the samples do not show how the page stores an **Always** condition. [UNSURE]

Test OPS-1 wrote a `CONDITIONAL` node by hand as part of a floating window, and the window opened (section 7.14.7). [TEST] As a plain part of a page the node is still untested. The probe page that had one was white for another reason (chapter 4, section 4.3.5). [UNSURE]

In other samples the key `conditionals` is present on normal nodes with the value `null` or an empty value. [SHARE] [GH]

## 7.10 Presets on components

A preset is a stored set of property values and event handlers for one component. It binds the component to a controller on the page. [GH] [VID jPsoEgePh_I 12:58] Chapter 8 describes controllers and the presets of a controller. This section covers the component side.

### 7.10.1 What the builder sees

The Configure tab shows a preset banner at the top. The screenshot shows "You can enable a preset" with a **Browse** button and the text "Presets let you apply predefined settings". [PDI]

When a builder adds a component, UI Builder asks for a preset first. **None** is one choice. A later release moved **None** to the top of the list. [VID Y8gfGxmj-zM 8:07] [VID A1Cun1VSUAY 38:05] Another label for no preset is **Configure manually**. [VID jPsoEgePh_I 12:58]

![The picker "Select a preset", opened with Browse on a Heading. It has a search box, a scope filter and a Controller filter.](../images/req-ch07-09.jpg)

Problems that the speakers met.

- A text component took the list controller preset by default. [VID 0BHBzarHrT8 16:43]
- A text did not render until the builder chose a preset or none. [VID s9lgAOYkCvg 38:00]
- Card base container and Card base header needed the preset **None** before repeated data showed. [VID MtSkyAkJ-a8 3:15]

The docs state two limits. Sub-pages do not inherit controllers and cannot use presets. The docs give this limit for one named release. [DOC]

### 7.10.2 `sys_ux_component_preset` (UX Component Preset)

The instance has 576 rows. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_component_preset.name` | translated_field, mandatory | The preset name in the picker. |
| `sys_ux_component_preset.description` | translated_text | The text in the picker. |
| `sys_ux_component_preset.component` | reference to `sys_ux_macroponent`, mandatory in the dictionary | The component that the preset sets up. |
| `sys_ux_component_preset.controller` | reference to `sys_ux_controller` | The controller that feeds the component. |
| `sys_ux_component_preset.controller_dependencies` | json | Other controllers that the preset needs. |
| `sys_ux_component_preset.properties` | json | A map from property name to a typed value. |
| `sys_ux_component_preset.event_handlers` | json | An array of event mappings. |
| `sys_ux_component_preset.hide_component` | json | A typed value for **Hide component**. 188 rows fill it. Examples: `{"type":"JSON_LITERAL","value":false}` and a `UNARY` over a state binding. |
| `sys_ux_component_preset.is_repeater` | boolean | `true` when the preset is a repeater. |
| `sys_ux_component_preset.repeat_with` | json | The array binding of a repeater preset. |
| `sys_ux_component_preset.is_repeated_element` | boolean | `true` when the preset sits inside a repeater preset. 17 rows have `true`. |
| `sys_ux_component_preset.parent_repeater_preset` | reference to `sys_ux_component_preset` | The repeater preset that holds this preset. |
| `sys_ux_component_preset.allow_extended_component` | boolean | `false` in the samples. With `false`, the preset fits only a node whose `definition.id` equals `component` (section 7.10.3). The case `true` was not tested. [UNSURE] |
| `sys_ux_component_preset.required_translations` | json_translations, read only | Translations that the preset needs. |

[PDI]

The components with the most presets on our instance are Container (61), Stylized text (59), Heading (56), Button (42), Button iconic (39) and Select (16). [PDI] The controller named "Form" has 42 presets. "List Controller" has 25. The controller with the most presets is "Data Manager Policy Form" with 85. [PDI]

A real preset, "Record popover open record button":

```
component = d37ce8abca89d02905fed903c8e34d8e (Button)
controller = 029f04e053610110ac9bddeeff7b1294 (Form)
description = Provide a Open Record button inside a popover content
properties = {
  "disabled": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": [ "popoverNavigation", "buttonDisabled" ] } },
  "label": { "type": "TRANSLATION_LITERAL", "value": { "message": "Open record", "comment": "" } },
  "size": { "type": "JSON_LITERAL", "value": "sm" },
  "variant": { "type": "JSON_LITERAL", "value": "secondary" },
  "icon": { "type": "JSON_LITERAL", "value": "" },
  "tooltipContent": { "type": "JSON_LITERAL", "value": "" }
}
event_handlers = [ { "eventMappingId": "10ff72c6f5a9a07a2434532fa8771580", "isConfiguration": false, "offRowStorageId": null,
    "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED", "sourceEventCorrelationId": null,
    "sourceEventDefinition": { "apiName": "sn_button.NOW_BUTTON#CLICKED", "id": null, "type": "UXEVENT" },
    "sourceEventSysId": null,
    "targets": [ { "targetId": "71f69293d78177747124476f6a1e7eb6",
        "operation": { "dataBrokerId": "029f04e053610110ac9bddeeff7b1294", "operationName": "RECORD#NAV_ITEM_SELECTED",
          "payload": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": [ "popoverNavigation", "payload" ] } } },
        "type": "DATABROKER_OP" } ] } ]
```

[PDI]

Two rules follow from the samples.

- Inside a preset, a `DATA_OUTPUT_BINDING` address starts at an output name of the controller. It has no element ID in front. [GH] [PDI]
- The `dataBrokerId` of an operation target is the sys_id of the `sys_ux_controller` row. [GH] [PDI]

The preset for the Action bar binds `actionNodes` to the controller output `actions.items`. It maps `NOW_RECORD_UI_ACTION_BAR#REFRESH_REQUESTED` to the operation `CTRL_RECORD#REQUEST_REFRESH`. [PDI] This is why an Action bar works on a record page with no manual setup.

### 7.10.3 The `preset` key on a node

A node that uses a preset stores a reference:

```json
"preset": {"controllerElementId":"record","disabledEventTargetIds":[],"id":"e61aa04af8f8f7b18abc73e3f61ab4e8"}
```

[GH]

| Key | What it holds |
|---|---|
| `id` | The sys_id of the `sys_ux_component_preset` row. |
| `controllerElementId` | The `elementId` of the controller in `sys_ux_macroponent.data` of the page. |
| `disabledEventTargetIds` | A list of `targetId` values of preset handlers that the builder turned off. `[]` in the samples. |

[GH] [SHARE] [PDI]

A node with a preset usually has `"propertyValues":{}`. [GH] One node on our instance has a preset and also two values in `propertyValues`: `disableDismiss` and `size`. [PDI] So a node can set values next to its preset. A node value wins over a preset value. Test UIBT-123 proved it for `label` and `level` of a Heading with the preset "Record title". [TEST] Chapter 8, section 8.5.4, has the test.

**A preset fits one component.** `sys_ux_component_preset.component` must equal the `definition.id` of the node. The field `allow_extended_component` = `true` may lift this rule, but nobody tested it. [UNSURE] In test OPS-1 the preset "List menu" stood on another component with the same label. The build gave no error. A review found it before the install, so nobody saw what the wrong pair does on the page. [UNSURE] With the right component the menu drew. [TEST] Section 7.4.9 has the two ids.

In the Share sample 53 of 883 nodes carry a preset object. [SHARE]

### 7.10.4 Repeater presets

A preset can describe a repeater and the components inside it. 11 presets on our instance have `is_repeater = true`. Their `component` is empty. [PDI]

The preset "Record related list repeater" of the Form controller has this `repeat_with`:

```json
{ "binding": { "address": [ "relatedLists" ] }, "type": "DATA_OUTPUT_BINDING" }
```

[PDI]

A preset inside a repeater preset has `is_repeated_element = true` and a `parent_repeater_preset`. Its properties use `REPEATER_ITEM_BINDING`. The preset "Policy type highlighted value" binds `label` this way:

```json
"label": { "binding": { "address": [ "label" ], "category": "value" }, "type": "REPEATER_ITEM_BINDING" }
```

[PDI]

`sys_ux_client_script` has a field `preset` that points to a component preset. [PDI] So a preset can own client scripts.

A page uses a repeater preset on a repeater node. One repository holds a copy of the standard record page. Its repeater node for related lists has no `repeatWith` key and an empty `propertyValues`:

```json
{"definition": {"id": "REPEATER", "type": "REPEATER"},
 "elementId": "clbbkalijjhaabbggjjddfhhbbyjjjlzjia", "elementLabel": "RelatedList", "slot": "relatedLists",
 "propertyValues": {},
 "preset": {"controllerElementId": "record", "disabledEventTargetIds": [], "id": "8bbec89bce311554517350ae545d6a9b"},
 "overrides": {"composition": [ "list_related" ], "layout": null}}
```

[GH] The listing shortens the child node to its element ID. The preset supplies the array. The node itself names no data. [GH] So a repeater node is valid with a `preset` and no `repeatWith`.

On that page 29 of the 46 nodes carry a `preset` of this shape. The preset records are platform rows. The application does not ship them. [GH]

## 7.11 Repeaters

A repeater draws its child components once for each item of an array. Speakers call it "a for loop for UI Builder" and "just an iterator". [VID S0sCkwj_D8U 7:11] [VID RAT6Awh6QDY 36:42] An early release had no repeater. [VID ak2cGXClaJ0 21:18]

![How a repeater reads an array and feeds its children](../diagrams/ch07-repeater.svg)

### 7.11.1 What the builder sets

| Setting | Detail | Evidence |
|---|---|---|
| **Data array** | The array to repeat. A new repeater has "a hard-coded array of two objects". | [VID XnWAgdbmD6U 48:37] |
| Children | Any components placed inside the repeater node. A repeater with no child renders nothing. | [VID XnWAgdbmD6U 45:17] |
| **Enable styles** | In the Styles tab. Off by default. | [VID eOVuWMJaDrQ 27:04] |
| Preset | A preset menu appears when the builder adds a repeater. | [VID h81gYV03wCE 43:27] |

Typical bindings for **Data array** are `@data.look_up_multiple_records_1.results` and the `items` of a multi-table lookup. [VID RAT6Awh6QDY 36:42] [VID S0sCkwj_D8U 7:11]

![The Configure tab of the repeater "RelatedList" on the SOW Record page. Data array is bound to record > relatedLists.](../images/req-ch07-05.jpg)

Inside the repeater, the data picker offers the item **index** and **value**. [VID RcQJLoa5jLA 18:40] A binding to a field reads `@item.value.<field>.displayValue`. [VID S0sCkwj_D8U 7:11] A script reads `api.item.value`. [VID cHo_uWPeoec 23:58]

**Enable styles** changes what the repeater is. A speaker explains: with styles off, the repeater is "an invisible component" that adds nothing to the DOM. With styles on, it acts as a container with its own layout. [VID cXkMWtMmHL8 11:55] To place items side by side, turn styles on and set a grid with columns and a gap, or a flex row. [VID cHo_uWPeoec 22:49] Wrapping the children in another container does not place the copies side by side. [VID 0e8Xkr5okbM 17:41]

To repeat a row of several components, put one container inside the repeater and the components inside that container. [VID Lmdcura6wz4 28:30]

### 7.11.2 The repeater node

```json
{"definition":{"id":"REPEATER","type":"REPEATER"},"elementId":"favorites_repeater","elementLabel":"Favorites Repeater",
 "eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":null},
 "overrides":{"composition":[ ...1 child... ],"layout":{"default":{"children":null,"items":[{"element_id":"favorite_button","styles":{}}],"root":null,"rules":null,"styles":{"align-items":"center","display":"flex","flex-direction":"column","gap":"var(--now-scalable-space--sm)"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}},
 "preset":null,"propertyValues":{},"repeatWith":{"binding":{"address":["favorites"]},"type":"STATE_BINDING"},"slot":null,"styles":{}}
```

[SHARE]

| Key | Value on a repeater |
|---|---|
| `definition.type` | `REPEATER` |
| `definition.id` | `"REPEATER"` or `""`. Both occur. In one sample 10 nodes have each. [SHARE] Both occur on our instance. [PDI] |
| `repeatWith` | A typed value that gives the array. The key is absent when a preset gives the array. Section 7.10.4 shows such a node. [GH] |
| `propertyValues` | `{}` |
| `overrides.composition` | The child nodes. |
| `overrides.layout` | A layout for the children, or `null`. |

The types of `repeatWith` in the samples:

| `type` | Example | Evidence |
|---|---|---|
| `DATA_OUTPUT_BINDING` | `{"binding":{"address":["look_up_contacts","results"]},"type":"DATA_OUTPUT_BINDING"}` | [GH] |
| `STATE_BINDING` | `{"binding":{"address":["favorites"]},"type":"STATE_BINDING"}` | [SHARE] [PDI] |
| `CONTEXT_BINDING` | `{"type":"CONTEXT_BINDING","binding":{"address":["payload","children"],"category":"props"}}` | [PDI] |
| `CLIENT_TRANSFORM_SCRIPT` | A script that returns the array | [SHARE] |

`overrides.layout` is `null` on the two repeater nodes read from our instance and on one repository sample. [PDI] [GH] It holds a flex layout on the Share sample above. [SHARE] This fits the **Enable styles** switch: a repeater with styles has a layout. We did not test the switch itself. [UNSURE] At runtime the layout works. In tests OPS-1, PV110-T13 and PV110-T14 a repeater with a `grid` layout stood as a grid of 4 by 3 or 3 by 3 squares. [TEST] The value from PV110-T13:

```json
{"default":{"children":null,"items":[{"element_id":"square","styles":{}}],"root":null,"rules":null,
  "styles":{"grid-template-columns":"repeat(3, minmax(0, 1fr))","gap":"8px"},"type":"grid"},"version":"3.1.0"}
```

Test UIBT-33 wrote a repeater node by hand, and it works. [TEST] The node had `definition` = `{"id":"REPEATER","type":"REPEATER"}`, `repeatWith` = a `STATE_BINDING` on a client state parameter of type `json`, `propertyValues` = `{}` and one Heading in `overrides.composition`. `overrides.layout` was `null`. The page showed one Heading for each of the three items. UI Builder showed "Repeater 1" with Data array = `rows`. Delete and Undo worked in the editor.

**`repeatWith` is a key of the node, not a property.** [TEST] In test T3 of prompt v1.0 (2026-11-29) both generated answers put `repeatWith` inside `propertyValues`. Every check before run time was clean: preview, commit, build, install and the offline page checker. The page showed "No content available", and UI Builder showed Data array = `null`, with no repair prompt and no error. One hand fix moved `repeatWith` out of `propertyValues` to the top level of the `REPEATER` node, with `propertyValues` = `{}`. Then the ten cards showed. The same run confirmed four more parts of the repeater page: a Card Base Container with `interaction` = `click` fires `NOW_CARD#CLICKED`; a `NAV_ITEM_SELECTED` handler with a `REPEATER_ITEM_BINDING` of `["sys_id","value"]` opens the detail page of the clicked item; the card's `overrides.layout` in the root layout form works; and `encodedQuery` = `CONCAT("sys_id=", <page property sysId>)` works. The detail is in `tests/prompt-v1/T3/A/result.md`.

### 7.11.3 The item binding

A child reads the current item with `REPEATER_ITEM_BINDING`.

| Use | Stored value |
|---|---|
| One field of the item | `{"type":"REPEATER_ITEM_BINDING","binding":{"address":["name","displayValue"],"category":"value"}}` [GH] |
| The whole item | `{"binding":{"address":[],"category":"value"},"type":"REPEATER_ITEM_BINDING"}` [PDI] |
| The index of the item | `{"binding":{"address":[],"category":"index"},"type":"REPEATER_ITEM_BINDING"}` [SHARE] |

In the Share sample `category` is `value` on 122 bindings and `index` on 4. [SHARE]

Test UIBT-33 used both categories in one label. [TEST] The label was a `CONCAT` of `"Item "`, the index binding with an empty `address`, `": "` and a value binding with `address` = `["name"]`. The page showed "Item 0: Alpha", "Item 1: Beta" and "Item 2: Gamma". So the index starts at 0.

The binding also works in event handlers of the children. A handler in a repeater passes a field of the item to a data resource operation:

```json
"payload":{"container":{"appSysId":{"binding":{"address":["_row_data","uniqueValue"],"category":"value"},"type":"REPEATER_ITEM_BINDING"}},"type":"MAP_CONTAINER"}
```

[SHARE] A handler script reads the item from `event.context.item.value`. [VID Y8gfGxmj-zM 238:07] Tests PV110-T13 and PV110-T14 confirm it. One script served nine squares: `event.elementId` was `square` for each of them, and `event.context.item.value.id` told which one. [TEST]

The binding also works for the property `css` of a Stylized text. So each copy can have its own colour (OPS-1, PV110-T13, PV110-T14): [TEST]

```json
{"css":{"type":"REPEATER_ITEM_BINDING","binding":{"address":["css"],"category":"value"}}}
```

A repeater is fast enough for a game. In OPS-1, 600 of 600 writes to state were on the screen within 50 ms, with a median of 10 ms and a longest time of 22 ms. Fixed parts gave the same numbers. [TEST]

**99 cards are fast enough too.** [TEST AD2027] A repeater drew 11 by 9 Card Base Containers from one list in the page state, each with a Stylized text. When a press changed 2 of the 99 entries, the new picture stood after 18 ms in the middle and 34 ms at most (40 presses by a script). A change of all 99 entries took 24 to 34 ms (two presses). This was desktop Chrome on one fast computer. No phone was measured. Keep the entries that did not change as the same objects.

A repeater matches its children by their place in the list. So keep the list at one length when something in it moves, or its css transition breaks. [PDI]

One video says the repeater gives no row index. [VID EkVXnbJxhko 46:21] The stored `index` category shows that a later release has one. [SHARE]

### 7.11.4 Nested repeaters

Repeaters nest. The inner **Data array** binds to a field of the outer item, such as `@item.value.question_choices`. Inside the inner repeater, `@item` is the inner item. [VID cXkMWtMmHL8 14:00] The inner array must use `@item`, not `results[0]`. [VID EkVXnbJxhko 47:13] One video reports that the picker of an inner child offers the item and "parent". [VID cdXXnohwDyY 16:23]

Test UIBT-124 wrote nested repeaters by hand, and they work. [TEST] The client state `groups` held two groups, each with a `name` and an `items` array. The outer `REPEATER` had `repeatWith` = a `STATE_BINDING` to `groups`. The inner `REPEATER` had this `repeatWith`:

```json
{"type":"REPEATER_ITEM_BINDING","binding":{"address":["items"],"category":"value"}}
```

A node inside the inner repeater reads the OUTER item with the category `parent`:

```json
{"type":"REPEATER_ITEM_BINDING","binding":{"address":["value","name"],"category":"parent"}}
```

| Binding inside the inner repeater | Reads |
|---|---|
| category `value`, address `["t"]` | The field `t` of the inner item |
| category `index`, empty address | The index of the inner item |
| category `parent`, address `["value","name"]` | The field `name` of the outer item |
| category `parent`, address `["index"]` | The index of the outer item |
| category `parent`, address `["name"]` (no `value` part) | Nothing |

UI Builder opened the page with no repair prompt. Its tree showed the outer repeater, the inner repeater and their headings. [TEST]

Test UIBS-40 built nested repeaters by clicks and read what the builder writes. [TEST] It is the same shape as the hand-made one:

- Outer `repeater_1`: `repeatWith` = a `JSON_LITERAL` array, `[{"items":["a1","a2"],"name":"A"},{"items":["b1"],"name":"B"}]`.
- Inner `repeater_2`, in `repeater_1.overrides.composition`: `repeatWith` = `{"type":"REPEATER_ITEM_BINDING","binding":{"category":"value","address":["items"]}}`. Before a path is picked, `address` is `[]`.
- A heading inside the inner repeater, bound to the outer item: `{"type":"REPEATER_ITEM_BINDING","binding":{"category":"parent","address":["value","name"]}}`.
- No `overrides.layout` on either repeater. The children have `slot: null`.

At run time the headings read "A", "A", "B". The inner repeater ran twice for A and once for B, and the parent binding resolved. [TEST]

### 7.11.5 Behaviour in the editor

- Older editors drew only the first item on the stage. The content tree showed the item count. [VID XnWAgdbmD6U 24:38] [VID EkVXnbJxhko 45:30]
- A later stage draws every item. [VID m0IgJA-F8ew 18:29] With about 680 items the editor became very slow. [VID 1GkjLg4exsU 34:15]
- The repeater has no limit property. [VID 1GkjLg4exsU 43:20]
- A button inside a repeater repeats per item. Every copy opens the same modal. [VID MtSkyAkJ-a8 9:53]
- "No content available" on the stage means the array has no data yet. [VID EkVXnbJxhko 46:21]
- Duplicating a container that held a repeater copied only the container in one video. [VID foQ2zFjDTQI 41:44]

Other components take a repeater as a child. A Carousel shows one slide per repeated item. [VID bgENFoHisUc 1:00] A Tabs component can make its tabs from a repeater. [VID 42ZmioVMfzA 41:00] The landing page of Service Operations Workspace uses a repeater with a data visualization fed by JSON. [VID PdfKkQXckoU 20:00]

## 7.12 Viewports and sub-pages

A viewport is a place on a page where another page renders. Speakers call it "a page within a page". [VID svsT5rco43Q 44:39] The docs give its purpose: to "extend your experience without needing to own the parent page". [DOC]

The docs name three uses: the Viewport component, a tab that is a viewport, and a viewport in the Contextual sidebar. [DOC]

![How a viewport node, a nested route and a child page fit together](../diagrams/ch07-viewport.svg)

### 7.12.1 What the builder does

1. Add the **Viewport** component. It shows "No page collection added yet" with an **Add** choice. [VID d7mRHjudA7w 2:24]
2. Choose **Add** to attach a page collection. Or choose **Replace with viewport** to hold sub-pages. [VID P5yXGymOZPk 3:02]
3. For sub-pages: save, then **Edit content**. A dialog creates a child page under the parent screen. [VID Y8gfGxmj-zM 229:07]
4. Add a handler that loads a route into the viewport. Without it, the page shows "No content available". [VID PwZLd2phUZQ 6:18] Tests UIBT-12 and UIBT-117 confirm it: a viewport is filled only by a load handler. [TEST]

A page collection is a set of pages that other pages can host. Chapter 8 describes page collections. The exact label in step 2 differs between videos: "Replace with viewport" and "Replace with viewport configuration". [VID P5yXGymOZPk 3:02] [VID Y8gfGxmj-zM 229:07]

The stage on our instance shows a different empty state: "Viewport is ready for configuration. Please add a sub-page to the viewport to get started." [PDI] Test B1-15 did steps 1 to 3 on UI Builder 30.1.12. [TEST] The button is **Replace with viewport**, and the confirm dialog says "Replace with viewport configuration". Section 7.12.6 gives the rows that the builder writes.

The load handler is on the Body event **Page ready**. Its name in the docs is **UXF Macroponent Viewport Load Requested**. [DOC] [VID PwZLd2phUZQ 6:18] A script form of the payload, reconstructed from a video:

```js
function evaluateEvent({api, event}) {
  return {
    route: "category-content",
    fields: {},
    params: { id: event.context.item.value.sys_id.value },
    viewportElementId: "viewport_1"
  };
}
```

[VID Y8gfGxmj-zM 238:07] [UNSURE]

Test UIBT-12 settled the payload and the rule of step 4. [TEST] We wrote a parent page with a viewport node `viewport_1` and a child page on the nested route `child`. The results were:

| Case | URL | Result |
|---|---|---|
| No load handler | `/now/uibm-t12/home` | The parent heading shows. The viewport shows "No content available". |
| No load handler | `/now/uibm-t12/home/sub/child` | The child shows. The first reading was "the child loads into the viewport with no handler". That reading was wrong (see below). |
| With the load handler | `/now/uibm-t12/home` | Both headings show. |

**Correction (test UIBT-117).** The URL form `/<parent route>/sub/<child route>` does not load a page into a viewport. [TEST] The Workspace App Shell opens the child as its own full-size screen, a sub-tab. It hides the parent, with a size of 0 by 0. A sub-page route also opens alone as `/now/<path>/<child route>`. So the `/sub/` URL is not a way to fill a viewport.
The handler is what shows the child inside the viewport of the parent. The handler was one target under the key `MACROPONENT_READY` in `sys_ux_macroponent.internal_event_mappings` of the parent:

```json
{"MACROPONENT_READY":[{"type":"EVENT","targetId":"uibm_t12_load_child",
  "event":{"apiName":"sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED",
    "sysId":"f49aa75023071010b1e3c50947bf65de",
    "payload":{"type":"CLIENT_TRANSFORM_SCRIPT","script":{"apiVersion":"1.0.0",
      "controllerElementId":null,
      "inlineScript":"function evaluateEvent({api, event}) { return { viewportElementId: \"viewport_1\", route: \"child\", fields: null, params: null }; }",
      "scriptSysId":null,"target":null}}},
  "broker":null,"clientScript":null,"conditional":null,
  "declarativeAction":null,"operation":null}]}
```

The payload keys are `viewportElementId`, `route`, `fields` and `params`. `fields` and `params` may be `null`. The shape comes from store pages. [TEST] UI Builder showed the child page inside the viewport on the stage.

| Payload key | What it holds | Evidence |
|---|---|---|
| `route` | The route of the child page. It must be exact. A wrong route loads the wrong page. | [VID PwZLd2phUZQ 17:46] |
| `viewportElementId` | The `elementId` of the viewport node, such as `viewport_1`. The docs spell it `viewportElementID`. | [VID d7mRHjudA7w 2:24] [DOC] |
| `fields` | Values for the required parameters of the child page. A wrong key fails with no error. | [VID Y8gfGxmj-zM 278:39] |
| `params` | Values for the optional parameters of the child page. | [VID PwZLd2phUZQ 19:23] |

The same handler can run from a button click or a row click. It then changes the page in the viewport at run time. [VID PwZLd2phUZQ 29:52]

A page can also handle the event `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED`. It is a key of `sys_ux_macroponent.internal_event_mappings` on one Share page. [SHARE]

### 7.12.2 The viewport node

A plain viewport on a workspace page:

- `elementId` `viewport_1`, `elementLabel` "Viewport 1".
- `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`.
- `propertyValues` `{"pageCollectionMode":{"type":"JSON_LITERAL","value":false}}`.
- `isHidden` bound to a client state parameter.

[PDI]

Test UIBT-12 wrote this node by hand with `styles` = `null`. The layout named it with `{"element_id":"viewport_1","styles":{}}` in `layout.default.items`. The node worked at runtime and in the editor. [TEST]

The property `pageCollectionMode` is `false` here. The value `true` marks a viewport that holds a page collection. A read of 40 pages on our instance supports this. 56 viewport nodes there set the property. 45 have `true`, and 41 of those list an entry in `extensionPoints`. All 11 nodes with `false` have no entry in `extensionPoints`. [PDI] Two of the nodes with `true` have `definition.type` `MACROPONENT_VIEWPORT`. The others are `MACROPONENT_VIEWPORT_HEADLESS`. [PDI]

A viewport with a frame uses `definition.type` `MACROPONENT_VIEWPORT` and the sys_id of a viewport component. The viewport components on our instance:

| Macroponent name | Tag | sys_id |
|---|---|---|
| Tabs | `now-uxf-tab-set` | `b324da974cef96f2db1d484cfeda4e3e` |
| Contextual sidebar | `now-uxf-tab-set` | `a2f6b4fc282ec180d06e96c54a359e3d` |
| Legacy Contextual sidebar | `now-contextual-sidebar` | `5eaab08d6314088e41409c303674622a` |
| Canvas placeholder viewport | `sn-canvas-viewport` | `7e8779c3f2210eae87319409e1fefeb4` |
| sn-uxf-dashboard | `sn-uxf-dashboard` | `0767de767db842a6c372f1476bdf4afb` |
| Viewport Modal (category `modal`) | `now-uxf-modal-viewport` | `61c315e9ccb8970546c30f3e2da41a32` |

[PDI]

### 7.12.3 How a child page finds its viewport

The link from a child page to a viewport is a route. A nested route is a `sys_ux_app_route` row with two extra fields.

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_app_route.parent_macroponent` | The parent page macroponent. | "Service desk landing page PAR SNC" [PDI] |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | The `elementId` of the viewport node in that page. | `viewport_xio` [PDI] |

The Service Operations Workspace has 52 nested routes. [PDI] Examples:

- Parent "Service desk landing page PAR SNC": route `announcement` in `viewport_xio`, `quick-link` in `viewport_dbh`, `upcoming-task` in `viewport_usi`. [PDI]
- Parent "Record Information": `caller-contact` in `viewport_glu`, `caller-records` in `viewport_1`, and modals in `modal_viewport`. [PDI]
- Parent empty and the element ID set: `collaborate` and `requestor-info` with the element `contextual_sidebar`. [PDI]

Test UIBT-12 wrote these fields by hand and the nested page worked. [TEST] The route had `parent_macroponent` = the parent page, the element ID `viewport_1` and `app_config` = the experience. The `sys_ux_screen` row of the child had `parent_macroponent` = the Workspace App Shell, not the parent page. The nested screens of the Service Operations Workspace have the same form. [PDI] So the route and the screen of a nested page do not name the same parent in these rows. The builder writes another form. Test B1-15: for a sub-page that UI Builder 30.1.12 makes, `sys_ux_screen.parent_macroponent` names the parent page, like the route. [TEST] Both forms exist on the instance. Test UIBT-12 proved that the shell form works at runtime.

**Both forms of `sys_ux_screen.parent_macroponent` work.** Test UIBT-117 ran both. [TEST]

| `sys_ux_screen.parent_macroponent` of the sub-page | Who writes it | Loads into the viewport |
|---|---|---|
| The parent page | UI Builder (test B1-15) | yes |
| The app shell | Test UIBT-12; store rows of Service Operations Workspace | yes |

- The route decides. It must name the parent page in `sys_ux_app_route.parent_macroponent` and the viewport in `parent_macroponent_composition_element_id`. [TEST]
- The screen field made no difference at runtime. The same handler loaded both forms. [TEST]
- The sub-pages that UI Builder made load too. [TEST]
- One child page cannot serve two parents through two screen rows. In test OPS-1 one macroponent had two `sys_ux_screen` rows with two different values in `parent_macroponent`. It loaded under the first parent. The viewport of the second parent said "No content available." Give each parent its own macroponent, screen and route. [TEST]
- A route with an empty parent, or with a parent sys_id that no row has, added no tab to the viewport `contextual_sidebar`. [TEST]

The route then leads to a screen collection (`sys_ux_screen_type`), a screen (`sys_ux_screen`) and the child page macroponent. Chapter 3 describes these tables. So a child page has variants and audiences like any page. [VID svsT5rco43Q 44:39]

A child page that belongs to an extension point has `category = sub_page`. It points back with `sys_ux_macroponent.extension_point`. [GH] Our instance has 70 macroponents with `category = sub_page`. [PDI] Test B1-15 confirms it: the builder writes `category` `sub_page` only for a page of a page collection. [TEST] A sub-page of a viewport has `category` `page`.

The docs show one more use of the two route fields. A page variant can show in the modal of the record page. Its route needs **Parent Macroponent** set to the record page. The element ID must be `modalContainerViewport`. [DOC]

Test UIBT-205 confirms this at runtime. [TEST]

- A route into `modalContainerViewport` must name the page that holds the viewport. A route with an empty parent, or with a parent sys_id that no row has, opened nothing and logged no error.
- With two routes of one `route_type`, the modal used the nested route, and the URL used the plain route. The two routes can even point to two different screen collections.
- The test opened the modal by setting three properties of the viewport node: `bare` = true, `displayOptions` = `{size:'md'}` and `contents` = `{route, fields:{}, params:{}}`. These are the values that the shipped script "Record Modal" writes into client state.
- A `route` with no route row opened nothing and logged no error.

Chapter 3, section 3.8, has the detail.

### 7.12.4 Extension points on a viewport

A viewport can host page collections. A page collection is a `sys_ux_extension_point` row. Its fields are `name`, `app_shell`, `component`, `controller`, `controller_dependencies`, `type` and `description`. The choice list of `type` has one value, `viewport`. The instance has 41 rows. [PDI] A route in any scope joins the collection through `sys_ux_app_route.extension_point`. [PDI]

The viewport node lists its collections in `extensionPoints`. Two forms occur.

Short form:

```json
{"controllerElementId":"rpCtrl","name":"Record page modals","sysId":"e38960c1c30301103581a5a1d840dd45"}
```

[SHARE] One repository shows the same form with one more key, `"controllerDependencyMap":{}`. [GH]

Long form:

```json
{"appShell":"76a83a645b122010b913030a1d81c780","controller":"5865e308432021105571609dc7b8f23b","controllerElementId":"list_controller",
 "controllerName":"List Controller","inUse":false,"isControllerPresent":true,"name":"List Page Panes","subroutes":[],
 "sysId":"4d9e0c2143efa11041505119ebb8f270","sysScope":{"displayValue":"now-list-commons","scopeName":"sn_now_list_common","value":"015dd2fa796d247253ef940e685b9ebd"},"type":"viewport"}
```

[SHARE]

`sysId` is the sys_id of the `sys_ux_extension_point` row. `controllerElementId` names the controller on the parent page that the collection pages may use. [SHARE] [GH]

UI Builder 30.1.12 writes a third form. Test B1-15: the entry has three keys, and `controllerDependencyMap` takes the place of `controllerElementId`. [TEST] Section 7.12.6 shows it.

### 7.12.5 What a child page can see

Rules for pages in a page collection, from the docs:

- "These pages are sandboxed and do not have access to things like URL params or data resources from the page that is calling them." [DOC]
- They can use only the controller named on the page collection record. [DOC]
- The only way to change the calling page is to send an event that the calling page handles. [DOC]
- No page templates are available inside a page collection. [DOC]

Rules for sub-pages, from a video:

- Page properties are declared on the body of the sub-page. [VID 2EV9klT590g 33:33]
- The binding of a property value runs against the parent page. `@state.x` there means the state of the parent. [VID 2EV9klT590g 33:33]
- The child reads the value as `@context.props.<name>`. [VID 2EV9klT590g 33:33]

A speaker compares the two. A viewport sub-page is "a one-time use sort of thing" that takes properties from its parent. Page collections are reusable. [VID 2EV9klT590g 26:56] Sub-pages are bound to one component. [VID AnCKdeMMmdM 0:30]

Viewports nest. In test UIBT-117 a sub-page had its own viewport, and that viewport showed a second-level sub-page. [TEST] One video had left the point open. [VID PwZLd2phUZQ 57:47]
A sub-page takes parameters in two ways: from `params` of the load handler, and from the URL (`/params/word/<value>`). The route needs the name in `sys_ux_app_route.optional_parameters`. [TEST]

### 7.12.6 What the builder writes: viewport, sub-pages and page collection (test B1-15)

Test B1-15 ran on UI Builder 30.1.12 on 2026-11-28. [TEST] The tester made each thing in the editor, saved, and read the rows. No runtime check was run.

**The viewport node.** **Add content** > **Viewport** writes a node with 9 keys. Its `definition` is `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`. Its `propertyValues` is `{"pageCollectionMode":{"type":"JSON_LITERAL","value":true}}`. So a new viewport starts in page collection mode. **Replace with viewport** sets `pageCollectionMode` to `false` on the same node. The panel then shows "Sub-pages" and **Edit content**.

**A sub-page.** **Edit content** opens the sub-page overview. **Create new page** has no template step. It asks the responsive question. For each sub-page the builder writes one `sys_ux_screen_type` row, one `sys_ux_app_route` row, one `sys_ux_screen` row, one `sys_ux_macroponent` row and one `sys_uib_screen_test_values` row. The row of the parent page does not change. The viewport node holds no link to its sub-pages. The routes point up to the parent.

**A page collection.** In the viewport panel, **Page collections** > **Add** > **Create page collection** asks for a name, an app shell and a component. A second step, "Define controllers", asks for a controller, a label and an ID. The builder writes one `sys_ux_extension_point` row:

| Field | Value in the test |
|---|---|
| `sys_ux_extension_point.name` | "UIBM S10 Collection" |
| `sys_ux_extension_point.type` | `viewport` |
| `sys_ux_extension_point.app_shell` | UXR Base Experience Shell |
| `sys_ux_extension_point.component` | empty |
| `sys_ux_extension_point.controller` | empty |
| `sys_ux_extension_point.controller_dependencies` | `[{"definition":{"id":"88a307df7103a110f877d65dc8b01791","name":"UIBM ctrl"},"depKey":"uibm_ctrl"}]` |

The editor of the collection opens in a new browser tab at `/now/builder/ui/pc/<sys_id>`.

**The collection on the viewport.** When the author adds the collection to the viewport, the node gets the key `extensionPoints`:

```json
[{"controllerDependencyMap":{"uibm_ctrl":"ace_default_controller_1"},
  "name":"UIBM S10 Collection",
  "sysId":"282f895a83b41710d6401665eeaad3d7"}]
```

`controllerDependencyMap` maps each `depKey` of the collection to the `elementId` of a controller in `data`. The builder adds that controller to `data` at the same Save. `sys_ux_macroponent.extension_point` and `sys_ux_macroponent.ext_controller_dep` of the host page stay empty.

**Where `extension_point` is set.** The table compares the three kinds of page.

| Field | Sub-page of a viewport | Page of a page collection | Page that uses the collection |
|---|---|---|---|
| `sys_ux_macroponent.category` | `page` | `sub_page` | `page` |
| `sys_ux_macroponent.extension_point` | empty | the `sys_ux_extension_point` sys_id | empty |
| `sys_ux_app_route.extension_point` | empty | the `sys_ux_extension_point` sys_id | empty |
| `sys_ux_app_route.app_config` | the experience | empty | the experience |
| `sys_ux_app_route.parent_macroponent` | the parent page | the app shell of the collection | the app shell of the experience |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | the `elementId` of the viewport | empty | empty |
| `sys_ux_screen.parent_macroponent` | the parent page | the app shell of the collection | the app shell of the experience |
| `sys_ux_screen.app_config` | the experience | empty | the experience |

So the builder sets `extension_point` in two places, on `sys_ux_macroponent` and on `sys_ux_app_route`. It sets it only for a page of a page collection. A sub-page does not use it. The screen of a collection page also has `disable_auto_reflow` = `true`.

**Two kinds of collection.** The picker of a Viewport lists the collections with `type` `viewport`. The picker of the Tabs component lists other rows. Those rows have an empty `type` and `component` = `b324da974cef96f2db1d484cfeda4e3e`, the Tabs macroponent. So the test collection was not offered as a tab.

Not tested: a page collection as a tab, a page collection in a viewport modal, and every runtime check.

## 7.13 Tabs

The Tabs component is a viewport component. Its macroponent has `category = viewport`. A Tabs node has `definition.type` `MACROPONENT_VIEWPORT`. [PDI] [GH]

### 7.13.1 What the builder sets

In the first release of UI Builder, every tab was a viewport. The next release added container tabs on the same page and made them the default. [VID mxQ0GZDhIWA 43:19]

A new Tabs component has one tab named "Untitled". [VID RD7k3Gr-KD8 1:45] **Add** offers four kinds of tab: an empty container, a repeater, a related list and a page collection. [VID 42ZmioVMfzA 41:00] [VID cdXXnohwDyY 7:46] Tabs of different kinds can sit in one tab set. [VID 42ZmioVMfzA 20:25]

![The Configure tab of "Main Tab" on the SOW Record page. The Tabs list shows the kinds PAGE COLLECTION, Tab, RELATED LIST and REPEATER.](../images/req-ch07-06.jpg)

Each tab has a label, a tab ID that UI Builder generates, and an icon. [VID iJwIVgBoi8I 4:14] Each tab of the container kind is a container with its own layout. [VID Y8gfGxmj-zM 14:38] Tabs can be dragged to a new order. The settings of a tab offer **Delete** and **Hide tab**. [VID RD7k3Gr-KD8 1:45] [VID QZaDPqlX6mw 41:01]

A tab of the page collection kind takes its label from the name of the collection page. [VID T4s4rCz5iVw 25:45]

The selected tab is a property. So it can bind to a URL parameter, and the tab event can update the URL. [VID mxQ0GZDhIWA 49:53] The properties are `selectedTab` and `selectedTabIndex`. [PDI] The index counts from zero. [VID sOQzachwvCc 40:32]

**Replace with viewport tabs** turns the tabs into viewport tabs. The docs call it "permanent and one-way". The content of the old tabs is lost. [DOC] A speaker gives the reasons for viewport tabs. Each tab is a full page. The content is reusable. Plugins can add tabs. A tab can target an audience. [VID mxQ0GZDhIWA 48:16]

The setting "Hide tab labels" shows icons only. A tab with no icon then becomes invisible. [VID ZWvozg3cmHw 30:50]

### 7.13.2 The `items` key

The node stores the tab list in the key `items`, not in `propertyValues`:

```json
[{"icon":"hammer-payload-outline","id":"custom_apps_tab","label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Custom"}},"order":100,"type":"local"},
 {"icon":"document-certificate-outline","id":"store_apps_tab","label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Store"}},"order":200,"type":"local"}]
```

[SHARE]

| Item key | What it holds | Values seen |
|---|---|---|
| `id` | The tab ID. | A slug such as `custom_apps_tab`, or a generated ID such as `cl1kajg2y015e3f71kyb7f5qr` [SHARE] [GH] |
| `label` | A typed value. | `TRANSLATION_LITERAL` or `JSON_LITERAL` [SHARE] [GH] |
| `icon` | An icon name, `""` or `null`. | `hammer-payload-outline` [SHARE] |
| `order` | The order of the tab. | `0`, `100`, `200` [GH] [SHARE] |
| `type` | The kind of tab. | `local`, `template` [GH] |
| `conditional` | A typed value. Present on 14 of 19 items. | `{"type":"JSON_LITERAL","value":null}` [GH] [SHARE] |
| `extensionPoint` | Present on 13 of 19 items. | `null` [GH] [SHARE] |

A tab of type `local` holds content on the same page. The sample of type `template` has the label "RelatedList". [GH]

Test UIBT-36 wrote a Tabs node by hand with two `local` tabs, and it works. [TEST] The node key `items` held two entries with the ids `tab_one` and `tab_two`, a `TRANSLATION_LITERAL` label, `icon` = `null` and `order` 100 and 200. `propertyValues.items` was `{"type":"JSON_LITERAL","value":[]}`. Each tab had one Container child in `overrides.composition` with `slot` = the tab id. `overrides.layout` of the Tabs node was `null`. A click on "Tab two" changed the content. UI Builder showed both tabs and their children. The test covered container tabs only. It did not cover viewport tabs.

A copy of the standard record page shows both types on one Tabs node. The node `record_page_tabs` has three items: `details` (`local`), `relatedLists` (`template`) and `recordHistory` (`local`). The child for the `template` item is a repeater node with `"slot":"relatedLists"`. The repeater draws one tab per related list. [GH] So `template` marks a tab that a repeater fills. This matches the repeater kind and the related list kind of the **Add** dialog. Test B1-15 read both kinds as the builder writes them. [TEST] Both have `type` `template`. Only the child `REPEATER` node differs. Section 7.13.4 shows it. The notes hold no `type` value for a page collection tab. [UNSURE]

On the same node the macroponent property `items` is empty. The node stores `"propertyValues":{"items":{"container":[],"type":"LIST_CONTAINER"}}`. The tab list is only in the node key `items`. [GH]

The sidebar Tabs node of that page has four `local` items with generated IDs, such as `cl1kankhk01893f71opig588d`. Each child names its tab in `slot`. [GH]

Both Tabs nodes also carry the key `triggers`, such as `[{"id":"dd9c2e57a1c3010acbf1e113805ca3f6","type":"SHORTCUT"}]`. [GH] The ID is a `sys_ux_keyboard_shortcut_definition` row named "Go to Record Tab". [PDI] Its `action_key` is `ACTIVE_RECORD_PAGE_TAB_FOCUSED`. [PDI] Chapter 4 (4.4.13) describes keyboard shortcut triggers and their tables. The `conditional` key matches the **Hide tab** setting in name and shape. The notes do not confirm the link. [UNSURE]

The content of a local tab is a child node of the Tabs node. Two forms occur.

- The child has `"slot":"<item id>"`. [GH]
- The child has an `elementId` equal to the item `id`. It also has a `name` key, such as `{"name":"Untitled Tab","elementId":"custom_apps_tab","elementLabel":"Custom"}`. [SHARE]

The properties of the Tabs macroponent also include `items` (type `json`, default `[]`) and `dynamicTabData`. [PDI] The docs mention **Data driven tabs**. [DOC] A video gives a data array for repeater tabs. The speaker was not sure of the shape:

```json
[ {"label": "tab 1", "fields": {"name": "tab one name"}}, {"label": "tab 2", "fields": {"name": "tab two name"}} ]
```

[VID 42ZmioVMfzA 41:00] [UNSURE]

### 7.13.3 Tabs on the record page

The record page of a workspace uses Tabs for its main tabs and its sidebar tabs. [VID RAT6Awh6QDY 12:00] The tabs come from page collections. On our instance the extension points "SOW - Record tabs left/middle/right" and "SOW - Sidebar tabs top" have `component` = Tabs. [PDI] One repository shows an extension point with `component = b324da974cef96f2db1d484cfeda4e3e (Tabs)` and `controller = 029f04e053610110ac9bddeeff7b1294 (Record)`. [GH]

A Share page maps the tab event to a controller operation named `SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED`. [SHARE] Chapter 9 describes the record page.

The Contextual sidebar works the same way. Its tabs are viewports. UI Builder can add a tab there but has no remove. [VID sWBpJKOoWrs 30:59] A builder can also add a container tab on the sidebar tabs of the record page. One video adds a tab with a label and an icon, then a Container and a Contact card. [VID 4RE0EzG6bjk 19:15] A design guide advises five to eight icons in the sidebar. [VID FtimTB4JRHE 14:44]

### 7.13.4 What the builder writes for each tab kind (test B1-15)

**Only the selected tab is in the page at first.** [TEST] The prompt v1.1 rerun of test T6 (2026-11-29, UI Builder 30.1.12) put a headless viewport with a sub-page in the second of two tabs. Before the second tab was clicked, the viewport was not in the DOM at all. About 0.25 seconds after the click, the sub-page showed its count. After a tab had been shown once, its content stayed in the DOM at 0 by 0 pixels when the user went back to the first tab. The page loaded the viewport with a load request on its own `MACROPONENT_READY`, before the viewport existed, and that request still took effect. The v1.0 runs of the same test had seen the hidden tab's text in the DOM only because their broken layout drew every child at 0 by 0 pixels. So a check of a tab's content must click the tab first. The detail is in `tests/prompt-v1.1/T6/A/result.md` and `tests/prompt-v1.1/T6/C/result.md`.

**The sub-page data call goes out on the first click only.** [TEST] The prompt v1.2 rerun of test T6 (2026-11-29) watched the network on both paths. The sub-page in the second tab had a "Look up multiple records" data resource with `limit` 1000. Before the click there was no data call. About 20 ms after the first click, one `POST /api/now/v1/batch` call ran. The look-up did not use `graphql`. The `graphql` calls of the page load carried no incident data. A second click on the tab, after a visit to the first tab, made no new data call. The page showed `results.length` = 166, and the live count of active incidents was 166. So the count was not cut at the default page size of 100. The sub-page bundle (`/uxpf/en/<macroponent>.jsdbx`) was fetched at page load, before the click. The detail is in `tests/prompt-v1.2/T6/A/result.md` and `tests/prompt-v1.2/T6/C/result.md`. Test PV110-T6 saw the same: no data call before the click, and one on the first click only. [TEST] In round 2 the sub-page had an Aggregation Query (chapter 5, section 5.6.8), and the timing was the same on both paths. The tabs also worked with the keys: an arrow key, then Enter. [TEST] On path A, the runs with prompts v1.4, v1.5 and v1.9 had one extra batch call before the click on the first open after the commit. This run had none.

**Three kinds of tab ran in test OPS-1.** [TEST] Tabs from a page collection, fixed tabs and tabs from a repeater all worked on a hand-written page. The body of a tab is drawn as `inline`. So its top and bottom padding takes no space, and the first line touches the row of tabs. Put `"display":"block"` in `styles.default` of the Container that fills the tab.

Test B1-15 added a Tabs component and three kinds of tab in UI Builder 30.1.12. [TEST] The test read what the builder writes. It did not run the pages.

**The Tabs node.** Its `definition` is `{"id":"b324da974cef96f2db1d484cfeda4e3e","type":"MACROPONENT_VIEWPORT"}`. The node has 12 keys. Two of them are `items` and `extensionPoints` (`[]`). It has 19 `propertyValues`. `activeRoute` holds a copy of the first item with no type wrapper. `overrides.layout` is `null`. The children are in `overrides.composition`, each with `slot` = the tab id. When the tester added the component, the preset picker opened by itself. It offered "Record page main tabset" and "Record page sidebar tabset". On a responsive page the editor also added a breakpoint (section 7.6.7).

**The "Add tab" options.** The dialog offers four ways: start from an empty container, use a repeater, display related lists for a record, and a page collection. It has no "data driven tabs" entry. The Tabs node has the property `dynamicTabData` with the value `null`.

| Tab kind | `items[]` entry | Child node |
|---|---|---|
| Static tab (empty container) | `{"icon":"document-blank-outline","id":"untitled_tab_1","label":{...},"order":100,"type":"local"}` | A Container with `slot` = the tab id and the key `name`. It has its own `overrides.layout` with version `3.0.0` and `min-height` 300px |
| Repeater tab | `{"icon":null,"id":"rep_tab","label":{...},"order":200,"type":"template"}` | `{"definition":{"id":"REPEATER","type":"REPEATER"},"slot":"rep_tab","repeatWith":{"type":"JSON_LITERAL","value":[{"label":"Rep A"}]},"preset":null,"overrides":{"composition":[]}}` |
| Related list tab | `{"icon":null,"id":"rl_tab","label":{...},"order":200,"type":"template"}` | A `REPEATER` with `slot` = the tab id, `preset` null and `repeatWith` = `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","relatedLists"]}}` |

So there are two item types. `local` is a tab with content on the page. `template` is a tab that a repeater fills. The label is a `TRANSLATION_LITERAL` in every entry.

**The repeater tab.** The dialog asks for a placeholder tab label, a tab ID and a data array. The form editor of the array has the fields Icon, Label, Count and Fields. The array goes to `repeatWith` as a `JSON_LITERAL`.

**The related list tab.** This kind needs a Form controller on the page. On a page with no such controller the dialog says "Record/Form controller required. To finish building add the controller to your page". **Create** stays disabled. On a page with the Form bundle it works. The item has the same shape as a repeater tab item. It has no `conditional` key and no `extensionPoint` key. The `REPEATER` reads the related lists from the controller `record`. Its child is the node `related_record_list_1`. The `definition.id` of that node is `2f2db1afff0032105ad4ffffffffffd7`. Its properties are `REPEATER_ITEM_BINDING` values, such as `{"binding":{"address":["fixedQuery"],"category":"value"}}`.

The Standard record template holds another form of this tab (section 7.13.2). There the item has the keys `conditional` and `extensionPoint`. The repeater has a preset and no `repeatWith`. The child has the `definition.id` `3e6ce775e9b2140536acf1276b4d20bc`. [GH]

**A page collection as a tab (test UIBS-16).** [TEST] Tabs "+ Add" > "Add a page collection" > pick the collection > "Apply default configuration with added URL parameters" > Done > Save. The collection list showed only collections made for the component Tabs. The builder wrote all of this on the host page:

| Where | Value |
|---|---|
| Node `tabs_1`, key `items` | a second entry: `{"id":"uibm_t16_collection","type":"extension_point","extensionPoint":"<sys_id>","order":200,"icon":null,"label":{"type":"JSON_LITERAL","value":"UIBM T16 Collection"}}` |
| Node `tabs_1`, key `extensionPoints` | `[{"controllerDependencyMap":{"uibmRec":"record"},"name":"UIBM T16 Collection","sysId":"<sys_id>"}]` |
| Node `tabs_1`, `propertyValues.activeRoute` | the same object as the new `items` entry, with no type wrapper |
| A new child node `uibm_t16_collection` | `definition` = `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, the key `name`, and the key `metadata.extensionPointToUse` |
| `data` | one `CONTROLLER` entry `record` (Form) with a `preset`, `bundleLinks`, 5 event mappings and 24 `inputValues` keys |
| `bundles` | `[{"definitionId":"d6c0f4f531825510f8773d3775164e01","incomplete":true,"instanceId":"_1","name":"Form 1","useByReference":false}]` |
| Other new nodes | `modalcontainerviewport` (with its own `extensionPoints` entry "Record page modals") and `reference_info_popover` with 3 children, all with `bundleLink` |
| `props` | 11 entries: `table`, `sysId`, `query`, `views`, `activityLogs`, `extraParams`, `fields`, `screen`, `selectedTabIndex`, `userPrefs`, `sysparmView` |
| `sys_ux_app_route` of the host page | `fields` = `table,sysId`; `optional_parameters` = the other nine names |
| `sys_uib_screen_test_values` | a second row for the page, with `table` = `task` and a real task sys_id |

So there is a third item type, `extension_point`. One click pulls in the Form controller bundle, the URL parameters and the test values. `metadata.extensionPointToUse` is a working copy of the collection: `appShell`, `component`, `controllerDependencies[]`, `controllerName`, `inUse`, `isControllerPresent`, `name` and `subroutes[]`. Each `subroutes[]` entry has `fields`, `name`, `optionalParameters`, `routeType`, `screenType`, `screens[]` and `sysId`. Chapter 8, section 8.3.5, describes the collection.

**The tab label of a collection page is the route name.** [TEST] The stage and the runtime page showed the tabs "Untitled tab", "UIBM T16 Tab A" and "UIBM T16 Tab B". A rename of `sys_ux_app_route.name` with the Table API changed the tab label after a reload. This runtime check ran on `/now/uibm-t2c/p2/incident/-1`. The page property **Label** of a collection page writes `sys_ux_screen.macroponent_config.label` as a `TRANSLATION_LITERAL`. It does not change the tab.

Not tested: data driven tabs, the "Record Tabs" component, **Replace with viewport tabs** and hiding a tab. A later proof added a page to the collection on the contextual side panel of the SOW record page (chapter 9, section 9.6.10). [INST2]

## 7.14 Overlays: modals, modeless dialogs and popovers

### 7.14.1 Where overlays sit

The content tree lists overlays apart from the Body. The section name changed over time: "Modals", then "Modals and popovers", then "Overlays". [VID Q4BEYCAm_7c 2:33] [VID eB1Kr7kp1_4 51:00] [PDI]

![The Overlays section of the content tree on the SOW Record page. It holds three modals and one modeless dialog.](../images/req-ch07-07.jpg)

In the records, an overlay is a root node of `sys_ux_macroponent.composition`. It is next to the body nodes. But the page layout does not list it. One page on our instance has five root nodes: a viewport modal, a body component, two custom modals and a custom popover. Its `layout.default.items` lists only the body component. [PDI]

So the rule is: a root node that `layout.default.items` does not name is an overlay. [PDI]

Two more pages fit the rule. They are copies of platform page templates in one repository. [GH]

| Page | Root nodes | Named in `layout.default.items` | Not named |
|---|---|---|---|
| Copy of the list page | 2 | `resizable_panes` | `modalContainerViewport` (a viewport modal) |
| Copy of the standard record page | 8 | `top_container`, `ribbon_container`, `warning_messages_container`, `resizable_panes`, `domain_form_layout` | `confirm_modal`, `modalContainerViewport`, `reference_info_popover` |

[GH] On both pages every root node outside the layout is a modal or a popover. Every root node inside the layout is body content. [GH] So three pages now support the rule. Test UIBT-35 is a write test of the rule. A Custom modal was a root node that `layout.default.items` did not name. UI Builder listed it under Overlays > Modals. The runtime kept it hidden until an event opened it. [TEST] Test UIBT-102 checked the reverse case: a body component that the layout does not name. The node is in the DOM, but its box is 0 by 0 pixels. The user does not see it. UI Builder lists it under Body in the tree and does not show it on the canvas. No error shows. [TEST] So every visible root node must be in `layout.default.items`.

Test B1-08 added all 8 overlay kinds in the editor. [TEST] The records have no overlay field. The builder writes every overlay as a root node of `sys_ux_macroponent.composition`. The modals and the popover are not named in `layout.default.items`. The modeless dialog is an exception: its root is a `REPEATER` node, and the builder does name that node in `layout.default.items`. The Utility panel and the Dock are a second exception. They are root nodes outside the layout items too, but they are not overlays (section 7.5.1).

A speaker says: "A modal is basically a component but it works a little bit differently." [VID lWDXcAZCqfM 0:52]

### 7.14.2 Modal types

| Type | Macroponent | Properties | Events |
|---|---|---|---|
| Alert | Alert Modal | `headerLabel` (default "Modal header"), `content` (default "Modal body copy goes here"), `buttonLabel` (default "Got it"), `size`, `preventDefaultAction`, `hasNoMargin`, `defer`, resize properties | `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Confirm | Confirm Modal | `headerLabel`, `content`, `primaryButtonLabel` (default "Yes"), `secondaryButtonLabel` (default "Cancel"), `size`, `preventDefaultPrimaryAction`, `preventDefaultSecondaryAction`, `defer`, resize properties | `NOW_CONFIRM_MODAL#POSITIVE_BUTTON_CLICKED` (label "Primary button clicked"), `NOW_CONFIRM_MODAL#NEGATIVE_BUTTON_CLICKED` (label "Secondary button clicked"), `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Confirm and destroy | Confirm-Destroy Modal | as Confirm. Defaults: `content` "This can't be reversed.", `primaryButtonLabel` "Delete". | `NOW_CONFIRM_DESTROY_MODAL#CONFIRM_CLICKED`, `NOW_CONFIRM_DESTROY_MODAL#CANCEL_CLICKED`, `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Custom | Custom | `size`, `bare`, `disableDismiss`, `defer`, resize properties | `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Iframe | IFrame Modal | `headerLabel`, `src`, `params`, `size`, `disableSandbox`, `defer`, resize properties | `SN_CANVAS_IFRAME#CLOSED` (payload `action`, `params`), `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED` |
| Viewport Modal | Viewport Modal | `size`, `disableDismiss`, `contents` (default `{"route": "", "fields":{}}`), `displayOptions`, `bare` (default `true`), resize properties | `NOW_UXF_VIEWPORT_MODAL#MODAL_CONTENT_LOADED`, `CANVAS_MODAL#OPENED`, `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#RESIZED` |

[PDI]

![The "Modal" popover of Overlays > Modals. It offers Alert, Confirm, Confirm and destroy, Custom, Iframe and Viewport Modal.](../images/req-ch07-08.jpg)

Shared values:

- `size` is `sm`, `md`, `lg` or `fullscreen`. The default is `md`. [PDI] The docs give the labels Small, Medium, Large and Fullscreen. [DOC]
- `defer` has the default `true`. [PDI] The docs label is **Defer modal content loading**. When it is on, the modal content does not load with the page. [DOC]
- The resize properties are `enableResizable`, `resizableMinHeight` (default 133), `resizableMinWidth` (default 420), `resizableMaxHeight` and `resizableMaxWidth`. [PDI] A video shows the setting as **Enable resize** with a minimum and maximum size. [VID cXkMWtMmHL8 15:34]
- The `CANVAS_MODAL` events carry `modalInstanceId`. [PDI]

The Alert, Confirm, Confirm-Destroy and IFrame modals are built macroponents. Their compositions have 3, 4, 4 and 2 root nodes. Their root tag is `now-uxf-page`. [PDI] The Custom modal wraps `now-uxf-page-container`, the same tag as Stylized Container. [PDI]

The docs describe the iframe sandbox. With **disable sandbox** on, the frame gets allow-forms, allow-modals, allow-popups, allow-presentation, allow-same-origin, allow-scripts and allow-downloads. With it off, the frame gets allow-scripts only. [DOC] An iframe modal can show a UI page or another page that is not built in UI Builder. [VID EkVXnbJxhko 17:23]

All modals have a built-in close button. [VID lTDa8nFRvmU 3:13] A click on **Yes** in a Confirm modal closes the modal at once. [VID 9pZ3WQDjwVs 7:28] The properties `preventDefaultPrimaryAction` and `preventDefaultSecondaryAction` exist to stop that. [PDI] [DOC]

Horizon documents six modals for the release "Brazil": Alert, Confirm, Confirm and destroy, Custom Modal Container, IFrame Modal Container and Viewport Modal Container. [DOC] ([Horizon, modals](https://horizon.servicenow.com/workspace/modals)) The count agrees with the six modal rows of section 7.4.14. [PDI] Horizon has no page for the "Login Modal".

### 7.14.3 The custom modal node

A custom modal on a page:

```json
{"definition": {"id": "9c2e3b0978b3250ef3081204f151026a", "type": "MACROPONENT"},
 "elementId": "compatibility_check_status_modal", "elementLabel": "Compatibility Check Status Modal",
 "eventMappings": [], "isHidden": {"type": "JSON_LITERAL", "value": null},
 "overrides": {"composition": [ "header_1", "body_1", "footer_1" ], "layout": { "...": "a layout" }},
 "preset": null,
 "propertyValues": {"bare": {"type": "JSON_LITERAL", "value": false}, "defer": {"type": "JSON_LITERAL", "value": true},
   "disableDismiss": {"type": "JSON_LITERAL", "value": false}, "enableResizable": {"type": "JSON_LITERAL", "value": false},
   "resizableMaxHeight": {"type": "JSON_LITERAL", "value": null}, "resizableMaxWidth": {"type": "JSON_LITERAL", "value": null},
   "resizableMinHeight": {"type": "JSON_LITERAL", "value": 133}, "resizableMinWidth": {"type": "JSON_LITERAL", "value": 420},
   "size": {"type": "JSON_LITERAL", "value": "md"}},
 "slot": null, "styles": null}
```

[PDI] The listing shortens the three child nodes to their element IDs.

Videos say a custom modal has header, body and footer slots. [VID MtSkyAkJ-a8 9:04] The record shows three child nodes named `header_1`, `body_1` and `footer_1`. Each has `"slot":null`. The Custom macroponent has one slot, `@default`. [PDI] So the three parts are children in one slot, placed by the layout of the modal.

UI Builder names a new custom modal "Custom 1". [VID 9cmCOxE2gaY 34:13] The Share sample has the labels "Custom 3" and "Select App Modal". [SHARE]

Test UIBT-35 wrote this node by hand, and it works. [TEST] The node had `definition.id` = `9c2e3b0978b3250ef3081204f151026a`, the nine properties above and `styles` = `null`. Its two children were in `overrides.composition`, each with `slot` = `null`. The node had its own `overrides.layout`. UI Builder showed "Modal size Medium" and "Defer modal content loading" on. A deferred modal is in the DOM at load, with no size.

That `overrides.layout` must hold `"version": "3.1.0"`. [TEST] In test T4 of prompt v1.0 the generated Custom modal had an `overrides.layout` with no `version`. The modal opened with its header, but the body was empty: the Input and the Button were 0x0 pixels, so Save could not be clicked. After a PATCH that added `version`, the modal showed the field and the button, and Save created the incident. The node needed no other property than `size`. The detail is in `tests/prompt-v1/T4/A/result.md`. Section 7.6.2 has the general rule.

A modal can hold a Viewport component in place of a page collection. [VID PwZLd2phUZQ 57:47]

**Tabs and a Stepper work in a Custom modal.** [TEST AD2027] The modal had `defer` `true`. The Tabs had its own children, and the open tab stayed open when the data behind it changed. The Stepper had `manageSelectedItem` `true` and sent `sn_stepper.NOW_STEPPER#SELECTED_ITEM_SET`, so it can turn the pages of a file. In a narrow window it showed three steps and two arrows. Section 7.6.8 tells how to keep rows as rows in a modal on a phone.

On a responsive page, a narrow modal stacked a footer of two columns in one video. [VID NxDBVxHlNJU 50:53]

### 7.14.4 The viewport modal node

A viewport modal shows pages of a page collection. UI Builder 30.1.12 writes it as a Custom modal with a viewport child (test B1-08, section 7.14.8). [TEST] Older pages and the Record list bundle hold another form. That node has `definition.type` `MACROPONENT_VIEWPORT`:

```json
{"bundleLink": {"bundleInstanceId": "recordlist_1", "elementType": "member", "originalElementId": "list_viewport_modal"},
 "conditionals": null, "definition": {"id": "61c315e9ccb8970546c30f3e2da41a32", "type": "MACROPONENT_VIEWPORT"},
 "elementId": "list_viewport_modal", "elementLabel": "List Viewport Modal", "eventMappings": [],
 "extensionPoints": [{"controllerElementId": "list_controller", "name": "List page modals", "sysId": "33d76156b7312110a2cb18075e11a9d8"}],
 "isHidden": null, "overrides": {"composition": [], "layout": null},
 "preset": {"controllerElementId": "list_controller", "disabledEventTargetIds": [], "id": "431df4d94fc3e404af2a7a1604dd08d6"},
 "propertyValues": {"disableDismiss": {"type": "JSON_LITERAL", "value": false}, "size": {"type": "JSON_LITERAL", "value": "md"}},
 "slot": null, "styles": null}
```

[PDI] This modal came with the Record list bundle. A video notes that a viewport modal can already be on a page from a preset. [VID EkVXnbJxhko 17:23]

Limits from the docs: "Viewport modals are limited to one subroute per viewport modal." "Legacy viewport modals cannot be upgraded and must be recreated". [DOC]

One repository shows a viewport modal with the property `defaultRoute` set to `"list_modal_page"` and `size` `"md"`. [GH]

### 7.14.5 Opening a modal

The handler is **Open or close modal dialog**. The builder picks the modal and the operation. The modal must exist first. [VID MtSkyAkJ-a8 7:43] [DOC] The docs state that `helpers.modal.open` shows one modal at a time per page. [DOC]

A stored handler that opens a custom modal on page load:

```json
"event":{"apiName":"x_1738992_forge.MODAL_SELECTED_RELAY_fbf75eaac3d666900c8e9d777d013184",
  "payload":{"type":"JSON_LITERAL","value":{"bare":false,"displayOptions":null,"headerLabel":"Select an App","modalId":"[component-id$='select_app_modal']","preserveState":false,"showModal":true,"viewportElementId":null,"viewportFields":null,"viewportParams":null,"viewportRoute":null}},
  "sysId":"9f7de88fc3d6e6900c8e9d777d0131b7"}
```

[SHARE]

| Payload key | What it holds |
|---|---|
| `modalId` | A selector that ends with the `elementId` of the modal node: `[component-id$='select_app_modal']`. |
| `showModal` | `true` to open. |
| `headerLabel` | The title. |
| `bare`, `displayOptions` | Display options. |
| `preserveState` | `true` keeps the properties of the content at the close. See "A Custom modal puts old properties back" below. |
| `viewportElementId`, `viewportRoute`, `viewportFields`, `viewportParams` | For a viewport modal: the route to load. `null` here. |

[SHARE] The event in this sample is an event of the application itself, with a name that starts with `MODAL_SELECTED_RELAY_`. [SHARE] Chapter 6 describes event relays. Screens also map events to `sn_canvas_core.MODAL_SELECTED`. [SHARE]

The source event `sn_uxf_page.CANVAS_MODAL#CLOSED` appears six times in the Share sample. [SHARE] It fires on the node of the Custom modal, also when a script closed the modal (test PV110-PROBE). [TEST]

Test UIBT-35 wrote the whole chain by hand. [TEST] A relay row `MODAL_SELECTED_RELAY_<page sys_id>` was in `dispatched_events`. A button had an `EVENT` target to the relay with the ten-key payload. `modalId` was `[component-id$='custom_modal_1']`, `showModal` was `true` and `headerLabel` was the title. `sys_ux_screen.event_mappings` mapped the relay to `sn_canvas_core.MODAL_SELECTED` (sys_id `882eed4091382d3a41f1bb3f382ae089`) with ten pass-through keys. The modal opened with the header and the body. The same relay with `showModal` = `false` closed it. UI Builder showed the handler as "Open or close modal dialog" > "Open Custom modal 1".

**Two tested ways to open and close a custom modal.** [TEST] The prompt v1.1 rerun of test T4 (2026-11-29) used one way on each path, and both opened the modal with its field and Save button and closed it after the save:

| Form | Rows | Path in the test |
|---|---|---|
| A handled page event | One `sys_ux_event` row per action (`UIBM_Q4_OPEN_MODAL`, `UIBM_Q4_CLOSE_MODAL`, `props` `[]`), listed in the page's `handled_events`. The button fires the page event; the page's `internal_event_mappings` entry `global.<event_name>` fires `sn_canvas_core.MODAL_SELECTED` with a `JSON_LITERAL` payload of the ten keys. No relay row and no screen mapping. | Update set (T4/A) |
| The relay | The relay row `MODAL_SELECTED_RELAY_<page sys_id>` with ten `props` in the 7-key form (`fieldType`, `interfaceApiName`, `label`, `mandatory`, `name`, `readOnly`, `typeMetadata`), plus one `sys_ux_screen.event_mappings` entry that maps the relay to `sn_canvas_core.MODAL_SELECTED` with one `EVENT_PAYLOAD_BINDING` per key | Fluent (T4/C) |

The first form needs fewer rows. The detail is in `tests/prompt-v1.1/T4/A/result.md` and `tests/prompt-v1.1/T4/C/result.md`.

[TEST] A client script can close the modal through the relay too. In prompt v1.9 test T4 (2026-11-30), on path C, the success script called `api.emit` with the page's relay `MODAL_SELECTED_RELAY_<page sys_id>` and `showModal` = `false`, and the Custom modal closed after the good Save (`tests/prompt-v1.9/T4/C/result.md`).

[TEST] A script can open the modal too, with no click. In prompt v1.10 tests T13 (path C) and T14 (path A) a client script include opened a Custom modal from a timer, through the relay of the page (`tests/prompt-v1.10/results-T13-T14.md`). The same relay with `showModal` = `false` closed it. In T13 the include sent it. In T14 an event target of the button Play again sent it. The call that opens:

```js
api.emit('MODAL_SELECTED_RELAY_<page sys_id>', { bare: null, displayOptions: null, headerLabel: 'Time is up',
  modalId: "[component-id$='result_modal']", preserveState: null, showModal: true,
  viewportElementId: null, viewportFields: null, viewportParams: null, viewportRoute: null });
```

**A text in the modal can miss a change that comes with the close.** [TEST] In the second run of test PV110-T13, the button Play again ran one script. It closed the Custom modal through the relay and set the points to 0 in the same run. The text in the modal is bound to the points, and it did not get that change. It is sent again only when the value changes later. So the next game that ended with 0 points showed the points of an earlier game. This was seen 3 times. The page behind the modal and the saved row were right. A modal that is already closed does get changes: after a close with X and a press on Start 2 seconds later, the hidden text went from 1 to 0.

**A Custom modal puts old properties back when it closes.** This is the cause (test PV110-PROBE). [PDI] [TEST] When a Custom modal opens, it copies all properties of every component inside it. When it closes, it puts them back, unless the request that opened it had `preserveState` `true`. In the game the new 0 was written, and then the close put the old text back. The state stayed 0, so nothing was sent again. This is also why an Input is empty when the modal opens again, while the state keeps the text.

**The way out: send `preserveState` `true` with the request that opens the modal.** Nothing else has to change. A script played 14 games in a row, once with a pause of 700 ms and once with 130 ms. All 28 end windows were right. The old form was wrong in 4 of 14 games each time. Six games with real clicks were right too. It works with the relay and with the handled page event. [TEST] By the code, only the request that opens counts. The test sent `true` with the close too. [PDI] Not tested: `preserveState` `true` on a modal with a form. [UNSURE]

Other ways that were right in all 28 games: a state of its own for the text, written just before the window opens; the points in `headerLabel`; a new game that starts on `CANVAS_MODAL#CLOSED`. A later timer is not safe: with 0 ms, 3 of 14 games were wrong at the short pause. A timer of 600 ms was right at the long pause and was not tried at the short one. [TEST]

Three more facts from test OPS-1. [TEST]

- **An open modal can open again.** A second open event puts a second window over the first one. The user must close both. So send the event one time only.
- **A sub-page in a modal did not load with plain `sn_canvas_core.MODAL_SELECTED`.** The payload had the viewport keys, and the window said "No content available." In the code, the runtime reads the four viewport keys only when the event name has `MODAL_SELECTED_RELAY` in it. A corrected page was not seen. [UNSURE]
- Escape closes a window, with an animation of about one second. In T13 and T14 a first Escape closed the tooltip of the X, and the next one closed the window.

Deleting a modal leaves its handlers. The builder must point them to another modal. [VID EkVXnbJxhko 29:42]

### 7.14.6 Popovers

A popover is a panel that floats next to the element that opened it. A modal takes the focus. A popover is for information or a quick action. [VID PdfKkQXckoU 14:30] It closes when the user clicks outside. [DOC]

The toolbox row is "Custom popover". Its macroponent has `category = popover` and the tag `now-popover`. [PDI]

| Property | Type | Values |
|---|---|---|
| `positioningToTrigger` | choice | `auto` (default), `top`, `bottom`, `start`, `end` |
| `hideTail` | boolean | default `false` |
| `disableScroll` | boolean | |
| `positions` | json | A list of position pairs |
| `focusPanel` | boolean | default `false` |
| `opened` | boolean | default `false` |
| `configAria` | json | |

[PDI] The slot is `content`. The events are `NOW_POPOVER#OPENED_SET`, `NOW_POPOVER#CONTENT_VISIBLE` and `NOW_POPOVER#CONTENT_HIDDEN`. [PDI]

A popover node on a page:

```json
{"definition": {"id": "de328a48e97cdcc50a5043e029bf0a66", "type": "MACROPONENT"},
 "elementId": "custom_popover_1", "elementLabel": "Search popover", "eventMappings": [],
 "isHidden": {"type": "JSON_LITERAL", "value": null},
 "overrides": {"composition": [ "container_11 (slot content)" ], "layout": null}, "preset": null,
 "propertyValues": {"configAria": {"type": "JSON_LITERAL", "value": null}, "disableScroll": {"type": "JSON_LITERAL", "value": null},
   "focusPanel": {"type": "JSON_LITERAL", "value": false}, "hideTail": {"type": "JSON_LITERAL", "value": false},
   "positioningToTrigger": {"type": "JSON_LITERAL", "value": "bottom"},
   "positions": {"type": "JSON_LITERAL", "value": [{"content": "top-center", "target": "bottom-center"}]}},
 "slot": null, "styles": null}
```

[PDI] The listing shortens the child node. The child is a container with `"slot":"content"`. [PDI] A video says a custom popover comes with a container. [VID tIzhbxppOFU 15:14]

This popover node has the ID `custom_popover_1`. [PDI] A video gives the default name of a new popover as "custom popover 1". [VID xKH5Yn9BLio 13:14]

To open a popover, add the handler **Open popover** on the event of a component. The handler dialog can use an existing popover or create a new one. [DOC] [VID xJ3sfxzvcLM 0:06] The stored target event is `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` with the sys_id `f8988b50c3602110ebed34897940dd57`. [SHARE]

More facts from the videos.

- One popover can have several triggers. Each trigger has its own position. [VID xJ3sfxzvcLM 0:06]
- An icon in the content tree marks the trigger. An eye icon marks the trigger that the stage previews. [VID xJ3sfxzvcLM 0:06]
- A popover has no close handler. It closes on loss of focus. [VID tIzhbxppOFU 15:14]
- Opening a popover from inside the Form component "gets a little more complex". [VID eB1Kr7kp1_4 47:31]

**A popover on a hand-written page.** [TEST AD2027] A Button and a Button bare each opened it with the event above and this payload:

```json
{"popoverElementId": "[component-id$='settings_box']", "popoverTargetElementId": null, "popoverTriggerElement": null}
```

- It opens at the pressed button. With no room below, it opens above. Escape closes it, and the focus goes back to the button. Toggles in it work.
- The panel is at most 320 px wide.
- The component in the slot `content` loses its own padding and width. Put a second Container in it and style that one.
- With `disableScroll` `false`, two rows of 24 px got a scroll bar. With `true` they did not.

The Calendar and Timeline components have their own popover features. They are not page overlays. [VID p6mWrFEmpC0 2:52] [PDI]

### 7.14.7 Modeless dialogs

A modeless dialog is a window that floats over the page. The user can still work with the page behind it. The user can move it, resize it, minimise it and maximise it. [VID o_B8bIiOTOU 12:36] [DOC] Several can be open on one page. [DOC]

Two toolbox rows exist.

| Toolbox label | Macroponent | Category | Use |
|---|---|---|---|
| Modeless Dialog | `49f8386797ee87db5a39da2e3d7a39c3`, tag `now-modeless-dialog` | `modeless_dialog` | The element. |
| Modeless dialog | `50436e784311311011d75aaa3ab8f296`, no tag | `modeless_dialog_bundle` | The bundle that UI Builder adds from the Overlays section. |

[PDI] The description of the bundle row says: "Users can access minimized dialogs from a button on the page." [PDI]

The properties of the element:

| Property | Type | Values |
|---|---|---|
| `headingLabel`, `headingIcon` | string, json | The title bar |
| `variant` | choice | `initial`, `primary`, `secondary` |
| `size` | choice | `sm`, `md` |
| `width`, `height` | number | defaults 380 and 600 |
| `position` | choice | `unset`, `top-left`, `top-right`, `centered`, `bottom-right`, `bottom-left` |
| `offset` | array | default `[0,0]` |
| `opened`, `manageOpened` | boolean | defaults `false` and `true` |
| `enableDrag`, `canClose`, `canMinimize`, `canMaximize` | boolean | default `false` |
| `fitContent`, `enableFocus` | boolean | |
| `resizableConfig`, `autoResizableConfig` | json | |

[PDI] The slots are `actions`, `content` and `footer`. [PDI] A video names the top slot "action". [VID o_B8bIiOTOU 12:36]

The events are `NOW_MODELESS_DIALOG#OPENED_SET`, `#CLOSE`, `#MINIMIZE`, `#MAXIMIZE`, `#RESIZABLE_END`, `#CONTENT_VISIBLE`, `#CLICK`, `#DOUBLE_CLICK`, `#MOUSEDOWN` and `#MOUSEUP`. [PDI] A speaker notes that it has more options and events than a modal, and that UI Builder sets up some of its events by itself. [VID ZH2_iP08dk0 17:42]

A page that uses the bundle lists it in `sys_ux_macroponent.bundles`. The record page of Service Operations Workspace has:

```json
[{"definitionId":"50436e784311311011d75aaa3ab8f296", "instanceId":"modelessdialog_1", "name":"Modeless dialog 1", ...}]
```

[PDI] On a new page UI Builder 30.1.12 writes `instanceId` `"_1"` (test B1-08). [TEST] The bundle comes with a controller named "Modeless dialog". Five presets belong to that controller. One is a repeater preset named "Modeless dialog repeater". [PDI] So the page can open more than one dialog from one definition.

The open handler takes a title and a "single instance" ID. With no ID, each click opens another dialog. [VID o_B8bIiOTOU 12:36]

Test OPS-1 wrote a modeless dialog by hand on a plain page, and it opened. [TEST] The page had the structure of section 7.14.8: a root `REPEATER` with the preset `a571a832434d711025f01220bfb8f2f9`, in it a `CONDITIONAL`, and in that the element `49f8386797ee87db5a39da2e3d7a39c3` with the preset `31fdb4e14399311025f01220bfb8f2e6`. The controller `7cac5d4077343110c9d933c1fa5a99a6` was in `data`. A button ran its operation `UXF#OPEN_DIALOG` with this payload. `compositionId` is the literal in the condition.

```json
{"instanceId":"probe_dialog","compositionId":"floating_window","category":"probe","dialogTitle":"Floating window",
 "hideOthers":false,"minimizedTitle":"Floating","payload":{"word":"arrived"}}
```

Known problems from the videos: a button added to the action slot did not render. [VID o_B8bIiOTOU 12:36] While the builder edits a modeless dialog, the stage shows it as a modal. [VID o_B8bIiOTOU 41:19] The dialog stays inside the browser window. [VID sOQzachwvCc 40:32] After a later update of the Form controller, a second form can open in a modeless dialog. [VID WdDIT1QM7JM 14:33]

**A placeholder that breaks a record page (one report).** A practitioner reports a layout fault with the modeless dialog. [COMM] ([blog post](https://myuibcorner.com/2026/04/30/issue-modeless-dialog-container-is-disrupting-the-record-page-layout/), 2026-04-30)

- An author adds a modeless dialog to a record page for the first time. UI Builder then puts a placeholder container at the top level of the page.
- On that page the layout then broke when the user changed the related-list tab.
- The fix in the report: move the container into a page container, next to the action bar.
- Section 7.14.8 shows what our builder test wrote for a modeless dialog. That test did not switch tabs on a record page. Test UIBW-11 then added a modeless dialog to a Standard record page on UI Builder 30.1.12 (section 7.14.8). [TEST] The placeholder is a root `REPEATER` node and the last item of the page layout, as the report says. With the dialog closed, the page showed no extra space, and a switch of the related-list tabs changed nothing. The dialog was not opened, and the reported fault may need an open dialog. So the report is neither confirmed nor disproved for an open dialog. [UNSURE]

### 7.14.8 What the builder writes for each overlay (test B1-08)

Test B1-08 ran on UI Builder 30.1.12 on 2026-11-28. [TEST] The Overlays panel offers 8 kinds: six modals (Alert, Confirm, Confirm and destroy, Custom, Iframe, Viewport Modal), one modeless dialog and one popover (Custom popover). The tester added each one, saved, and read the page. No overlay was opened at runtime.

**The nodes.** An overlay node has 9 to 11 keys. None has `isHero`, `isNonDestructive` or `items`. On a modal and on the popover, `styles`, `slot` and `preset` are `null`.

| Overlay | `elementId` | `definition.id` | Properties that the builder writes | Children |
|---|---|---|---|---|
| Alert | `alert_1` | `05d8b1515b230010b913cbd59b81c71a` | 12: `headerLabel`, `content`, `buttonLabel`, `hasNoMargin`, `size`, `preventDefaultAction`, `defer`, `enableResizable` and four `resizable...` keys | none; no `overrides` key |
| Confirm | `confirm_1` | `13ecfe155b630010b913cbd59b81c7d6` | 14: as Alert, with `primaryButtonLabel`, `secondaryButtonLabel`, `preventDefaultPrimaryAction` and `preventDefaultSecondaryAction` in place of `buttonLabel` and `preventDefaultAction` | none |
| Confirm and destroy | `confirm_and_destroy_1` | `637fc6a75b230010b913cbd59b81c779` | the same 14 keys as Confirm | none |
| Custom | `custom_1` | `9c2e3b0978b3250ef3081204f151026a` | 9: `bare`, `defer`, `disableDismiss`, `enableResizable`, `size` and four `resizable...` keys | three Containers `header_1`, `body_1`, `footer_1`, each with `slot` null; `overrides.layout` lists them |
| Iframe | `iframe_1` | `e80108425b101010b913cbd59b81c771` | 11: `headerLabel`, `src`, `params`, `size`, `disableSandbox`, `defer`, `enableResizable` and four `resizable...` keys | none |
| Viewport Modal | `modal_viewport_1` | `9c2e3b0978b3250ef3081204f151026a`, the same id as Custom | the same 9 keys as Custom; the node also has `extensionPoints` | one node `viewport_1` of the type `MACROPONENT_VIEWPORT_HEADLESS`, with `pageCollectionMode` true |
| Custom popover | `custom_popover_1` | `de328a48e97cdcc50a5043e029bf0a66` | 7: `positioningToTrigger` "auto", `hideTail` false, `disableScroll` null, `focusPanel` false, `opened` false, `configAria` null, `positions` | one Container with `slot` "content"; no `overrides.layout` |
| Modeless dialog | `repeater_1` > `conditional_1` > `modeless_dialog_default` | a bundle; see below | none on the dialog node | one Container with `slot` "content" |

Three points on the table:

- The labels of a modal are `TRANSLATION_LITERAL` values. The defaults are the ones of section 7.14.2.
- A Custom modal has no `labelledby` property. Older samples hold that key.
- `positions` of the popover is `{"type":"JSON_LITERAL"}` with no `value` key. The child Container of the popover has a layout `width` of "250px".

**The Viewport Modal.** UI Builder 30.1.12 does not write the id `61c315e9ccb8970546c30f3e2da41a32` of section 7.14.4. It writes a Custom modal that holds a headless viewport. The old id may be the legacy viewport modal of the docs. This was not checked. [UNSURE]

**The modeless dialog is a bundle.** One click writes five things.

1. An entry in `sys_ux_macroponent.bundles`: `{"definitionId":"50436e784311311011d75aaa3ab8f296","instanceId":"_1","name":"Modeless dialog 1","useByReference":false}`.
2. A root node `repeater_1`. Its `definition` is `{"id":"REPEATER","type":"REPEATER"}`. It has the preset `a571a832434d711025f01220bfb8f2f9` and `scratchPad` = `{"uib":{"type":"modeless"}}`. The page layout names it: `{"element_id":"repeater_1"}`.
3. A child node `conditional_1`. Its `definition` is `{"id":"","type":"CONDITIONAL"}`. Its condition is a `BINARY` `EQUAL`. The left side is a `REPEATER_ITEM_BINDING` with the address `["compositionId"]`. The right side is the literal "modeless_dialog_default".
4. The dialog node `modeless_dialog_default`, as `conditionals[0].item`. Its `definition.id` is `49f8386797ee87db5a39da2e3d7a39c3`. It has the preset `31fdb4e14399311025f01220bfb8f2e6` and no `propertyValues` key. All values come from the preset. Its child is a Container with `slot` "content".
5. A controller in `sys_ux_macroponent.data`: `elementId` `modeless_dialog_controller`, `definition` `{"id":"7cac5d4077343110c9d933c1fa5a99a6","type":"CONTROLLER"}`, with `bundleLinks`, `dependencies` `{}` and `inputValues` `{}`.

Each bundle node has `bundleLink` = `{bundleInstanceId:"_1", elementType, originalElementId}`. `elementType` is `root` or `member`. Both presets have `controllerElementId` `modeless_dialog_controller` and `disabledEventTargetIds` `[]`. So the repeater draws one dialog for each open instance, and the conditional picks the dialog by its `compositionId`.

**How a handler names an overlay.** All handlers were on one Button.

| Handler | Target | How it names the overlay |
|---|---|---|
| Open or close modal dialog | `EVENT` to `global.MODAL_SELECTED_RELAY_<page sys_id>`; the screen maps it to `sn_canvas_core.MODAL_SELECTED` | `modalId` = `"[component-id$='<elementId>']"`, such as `"[component-id$='alert_1']"` |
| Open popover | `EVENT` to `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED`, with no relay | `popoverElementId` = `"[component-id$='custom_popover_1']"` |
| The five modeless dialog handlers | `DATABROKER_OP` on `modeless_dialog_controller` | the payload key `compositionId` (not filled in the test) |

The modal payload has 10 keys. The builder sets them like this:

- `showModal` is `true` to open and `false` to close. The tick box "Open modal dialog" sets it. This is the only difference between open and close.
- `bare` is `false` for Alert, Confirm, Confirm and destroy and Iframe. The builder sets `bare` to `true` for a Custom modal and a Viewport Modal. The node property `bare` stays `false`.
- For a Viewport Modal, `viewportElementId` is `"viewport_1"`. This is a plain element id, not a selector. `viewportRoute`, `viewportFields` and `viewportParams` are `null`.
- `displayOptions` and `headerLabel` are `null`. `preserveState` is `false`.

The popover handler is a direct event. `popoverTargetElementId` and `popoverTriggerElement` are `null` with defaults. "Create a new popover" in the handler form makes the popover node at once.

**The five operations of the modeless dialog.** The builder writes `DATABROKER_OP` targets, not `EVENT` targets. `parentResourceId` is `modeless_dialog_controller`. `dataBrokerId` is `7cac5d4077343110c9d933c1fa5a99a6`.

| Handler label | `operationName` | Payload keys |
|---|---|---|
| Open modeless dialog | `UXF#OPEN_DIALOG` | `category`, `compositionId`, `dialogTitle`, `hideOthers`, `instanceId`, `minimizedTitle`, `payload` |
| Close modeless dialog | `UXF#CLOSE_DIALOG` | `instanceId` |
| Minimize modeless dialog | `UXF#HIDE_DIALOG` | `instanceId` |
| Update modeless dialog | `UXF#UPDATE_DIALOG` | `category`, `compositionId`, `dialogTitle`, `instanceId`, `isDirty`, `minimizedTitle`, `payload` |
| Dirty modeless dialog | `UXF#DIRTY_DIALOG` | `instanceId`, `isDirty` |

The test added the five handlers with their defaults, so every payload value is `null`. The form that picks the dialog was not looked at.

The right panel of a modal and of the popover shows "Triggered by" with the components that open it.

Not tested: the handlers inside a modeless dialog (Close dialog, Set dirty state, Set heading), other popover positions, and the scope of the `CANVAS_MODAL#...` event rows.

**A modeless dialog on a record page (test UIBW-11).** [TEST] A practitioner reports a layout fault from a modeless dialog on a record page (section 7.14.7). [COMM] The test added one to a page made from the template "Standard record": Content > Overlays > Modeless dialogs > "+" > Modeless dialog, Save. The builder wrote the same structure as on a plain page.

| Field | What the builder added |
|---|---|
| `composition` | `repeater_1` (`definition` `{"id":"REPEATER","type":"REPEATER"}`, with a `preset`) as the last root node, after the 8 nodes of the template |
| Inside `repeater_1` | `conditional_1` (`CONDITIONAL`; condition `compositionId` EQUAL `modeless_dialog_default`) > `modeless_dialog_default` > a Container with `slot` `content` |
| `layout.default.items` | `{"element_id":"repeater_1","styles":{}}` at the end, after the 5 body items |
| `data` | `modeless_dialog_controller` (`CONTROLLER`) |
| `bundles` | one entry: `definitionId` `50436e784311311011d75aaa3ab8f296`, `instanceId` `_1`, name "Modeless dialog 1" |

The placeholder is not put into the tabs and not into `resizable_panes`. At run time, with the dialog closed, no DOM element had a `component-id` that ends with `repeater_1` or `conditional_1`. The page did not scroll. The tabs "Task SLAs", "Child Incidents" and "Details" gave the same sizes each time. So a closed dialog takes no space on 30.1.12. Limit: the dialog was never opened. The reported fault may need an open dialog. [UNSURE]

## 7.15 Limits and known gaps in behaviour

| Limit or rule | Evidence |
|---|---|
| Undo covers the previous 20 actions. It does not cover the data shelf. | [DOC] [VID eB1Kr7kp1_4 35:21] |
| Undo steps stay after Save. A browser refresh clears them. | [VID tIzhbxppOFU 21:46] |
| UI Builder flags problems per page variant, mostly on accessibility. One message: "button needs at least one event to function when clicked". | [VID 0BHBzarHrT8 14:40] |
| Up to three custom breakpoints. The default form factors cannot be edited. | [DOC] |
| One modal at a time per page with `helpers.modal.open`. | [DOC] |
| One sub route per viewport modal. | [DOC] |
| Sub-pages do not inherit controllers and cannot use presets. | [DOC] |
| Page collection pages cannot see the URL parameters or data resources of the parent. | [DOC] |
| The same controller cannot be used twice on a page. | [DOC] |
| "Only one GlideForm is supported per page". | [DOC] |
| A builder cannot take out part of a component. Only properties can hide parts. | [VID hzLjmo577Ro 21:29] |
| UI Builder does not save pages by itself. The builder must click Save. | [VID qzR_Rn-OJ7M 19:18] |
| The stage does not always match the run time. | [VID z27BOcWKqQM 18:20] |
| A JSON property with wrong inner keys gives an empty component, most of the time with no message. Appendix E, section E.2, has the cases. | [TEST] (test OPS-1) |
| Only base components are published on npm. Complex ones, such as the form and the calendar, are not. | [VID PdfKkQXckoU 10:55] |
| Next Experience and workspaces do not support tablet or phone browsers. | [DOC] |

## 7.16 What a transpiler must know from this chapter

The points below turn the chapter into test cases.

1. **Place a base component.** Write one node with `definition.type` `MACROPONENT` and the stable sys_id from section 7.4 or Appendix E. Use the 9 keys that the builder writes (section 7.3.6, test B1-06). [TEST] The 13 keys of the smallest Share node are an older form. [SHARE] [GH] Smaller nodes also render. An import test showed that a node renders with only `elementId`, `definition` and one property. A Save in UI Builder then adds `"preset": null` and the default property values, and no other key (test UIBT-102). [TEST] Write `"eventMappings": []` on every node, or the editor logs one error for the node on each open. [TEST] List the `elementId` in the layout items. A root node outside the layout items is not shown. [TEST]
2. **Set properties.** Use property names from `sys_ux_macroponent.props` of the component. Appendix E lists them with their defaults. The builder writes every property with its default (section 7.3.6). [TEST] Wrap each value in a typed value. Add each translated message to `required_translations`.
3. **Use a slot.** Set `slot` on the child to a name from `availableSlots`. Test Resizable panes (`left`, `right`), Input (`start`, `end`) and Custom popover (`content`). For a parent with named slots, write `overrides.composition` only and no `overrides.layout`. This is what the builder writes, and every child then sits in its slot (test UIBS-40, section 7.3.4). [TEST]
4. **Write a flex layout and a grid layout.** Write `overrides.layout` on the container, with `type`, `styles`, `items` and `version`.
5. **Write a column layout.** Write container nodes with `scratchPad`, a grid layout with `fr` units, and `disableAutoReflow`. The runtime needs only the grid layout. The editor needs `scratchPad` for its column controls (test UIBT-102). [TEST]
6. **Write a responsive override.** Fill `form_factors`, then `layout.queries` and `styles.queries` with the same `queryId`. Use version `3.1.0`. Test one property and one `isHidden` as `CLIENT_RESPONSIVE_QUERY`. Section 7.6.7 shows the exact shapes that the builder writes (test B1-11). [TEST]
7. **Style a node.** Test the five forms of `styles`. Use theme hooks in values.
8. **Define and use a style class.** Fill `style_config.classes` and set `styleClass` on a node, once as a literal and once as a formula.
9. **Hide a component.** Test `isHidden` as a literal, a state binding, a `BINARY`, a `UNARY` and a script.
10. **Write a conditional renderer.** Write a `CONDITIONAL` node with two entries in `conditionals`. Inside the repeater of a modeless dialog it works (test OPS-1). [TEST] Test it once as a plain part.
11. **Write a repeater.** Test `repeatWith` from a data resource, from client state and from a page property. Bind a child with `REPEATER_ITEM_BINDING` for `value` and `index`. Test with and without `overrides.layout`.
12. **Use a preset.** Set the `preset` key to a known preset of the Form controller, with the controller in `data`.
13. **Write a viewport with a sub-page.** Write a `MACROPONENT_VIEWPORT_HEADLESS` node with `pageCollectionMode` `false`, a nested `sys_ux_app_route`, a screen and a child page. Add the load handler on page ready. Then test a viewport with `pageCollectionMode` `true` and one entry in `extensionPoints`. Section 7.12.6 gives the builder's rows for both cases (test B1-15). [TEST]
14. **Write tabs.** Write a Tabs node with `items` and one child per local tab. For a repeater tab or a related list tab, write an item of the type `template` and a `REPEATER` child (section 7.13.4). [TEST]
15. **Write each overlay.** Write a root node that the layout does not list. Test the six modal types, a popover with a child in the `content` slot, and the modeless dialog bundle. Section 7.14.8 gives the node of each kind as the builder writes it (test B1-08). [TEST] Write a utility panel or a dock as a root Container with `hoistedContent` (section 7.5.1).
16. **Add a bundle.** Write `bundles`, the member nodes with `bundleLink`, and the controller with `bundleLinks`. This case needs a full copy of the bundle members, so it is the hardest. Appendix E holds the nodes of the nine toolbox bundles as the builder writes them (test B1-06). [TEST] Three bundles also need page properties and URL parameters on the route (section 7.3.5).
17. **Deploy a custom component.** Write the record set of section 7.2.5 in the newer form. Check that the toolbox shows the component and that its event shows in the Events tab. Write `name` for each action, and give `uiBuilder` a `label` and an icon. Keep the component in its own scope. The deploy option `--force` deletes every `sys_ux_macroponent` row in the scope that is not part of the build, and a page is such a row. [NPM] [TEST] Chapter 12 describes the option. A test did these steps on dev435256: the toolbox showed the component and the Events tab showed its event. [TEST]
18. **Read the auto reflow rules.** Query the 18 rows of `sys_ux_auto_reflow_rule`. Check that a new page stacks its containers at 640 pixels with no extra record. Then set one switch of section 7.6.8 and check again.
19. **Write a repeater with a preset.** Write a `REPEATER` node with a `preset` and no `repeatWith`, as section 7.10.4 shows.
20. **Walk a page.** Count the nodes of a page through `overrides.composition` and `conditionals[].item`. Check the count against the content tree.

Open points that need a write test on the instance:

- Closed: a node may leave out `isHero`, `isNonDestructive`, `extensionPoints` and `items`. The builder of UI Builder 30.1.12 writes none of them on a plain node (test B1-06). [TEST]
- What `isNonDestructive` = `true` does. Only app shell nodes have it. [PDI]
- Closed in part: such a page has `disable_auto_reflow` = `true` on the screen only. With these flags the rows of a page stayed rows at 390 px, and the rows in a Custom modal became columns (section 7.6.8). [TEST AD2027] The other rules of section 7.6.9 were not checked one by one.
- Whether a customer rule in `sys_ux_auto_reflow_rule` changes the runtime. No source shows one.
- Whether `sys_ux_auto_reflow_rule.max_width` is measured on the page or on the browser window.
- Whether `definition.id` of a repeater may be `""`. The builder writes `"REPEATER"` (test B1-06). [TEST]
- Closed: the runtime reads column widths from the layout. `scratchPad` is editor memory only (test UIBT-102). [TEST]
- Closed: `templateId` may be absent on a layout part. The grid of a repeater in tests PV110-T13 and PV110-T14 had none, and it drew. [TEST]
- Closed: `now_medium` is the Medium breakpoint (1280px and below) and `now_small` is the Small breakpoint (500px and below) (test B1-11). [TEST]
- How the page stores an **Always** condition of a conditional renderer.
- Closed in part: a root Heading outside the layout items is not shown at all (test UIBT-102). [TEST] So such a node is not always an overlay.
- Closed: a page collection tab has `items[].type` `extension_point` (test UIBS-16, section 7.13.4). [TEST] Closed for the other part: a repeater tab and a related list tab differ only in the child `REPEATER` node (test B1-15). [TEST]
- Closed: the sys_ids of a deployed custom component are the MD5 values that the package source gives. [TEST]
- Closed [TEST]: dev435256 has no table `sys_ux_lib_component_slot`. The preview of an update set with three slot rows gave three errors "Could not find a table sys_ux_lib_component_slot" (test UIBT-105). After "Skip remote update" on the three rows the set committed, and the component shows its three slots. UI Builder 30.1.12 reads slots from `root_component_definition.availableSlots` (section 7.2.3).
- ANSWERED [TEST] (test UIBS-40): the builder writes no `overrides.layout` for a parent with named slots. It writes it only for a parent whose children go to the default slot (section 7.3.4). On a hand-made page `overrides.layout` emptied the slots.
