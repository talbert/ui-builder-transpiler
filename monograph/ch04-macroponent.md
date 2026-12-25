# Chapter 4. Record model 2: sys_ux_macroponent and its JSON

## 4.1 What a macroponent is

A macroponent is one record in the table `sys_ux_macroponent`. [PDI]
The record describes one declarative unit of user interface. [PDI]
The table label is "UX Macroponent Definition". [PDI]
The parent table is `sys_metadata`, so every row is an application file. [PDI]
The table belongs to the package "UX Framework". [PDI]

UI Builder is the ServiceNow editor for pages. UI Builder writes one `sys_ux_macroponent` record for each page variant. [TEST]
A page variant is one version of a page for one audience or condition.
The record name is the variant name, for example "Home default". [TEST]

Most of a page lives in a few fields of this one record. Each of these fields holds JSON text. [PDI]
JSON (JavaScript Object Notation) is a text format for objects, arrays and values.
One speaker says: "Each page has a record on the platform and most of the page is just a big JSON." [VID mxQ0GZDhIWA 40:55]

The table does not hold pages only. It also holds components, app shells, controllers, viewports and modals. [PDI]
The field `sys_ux_macroponent.category` tells them apart. [PDI]

### 4.1.1 Counts on the instance

The instance dev435256 has 3732 rows in `sys_ux_macroponent`. [PDI]
The rows sit in 608 different application scopes. [PDI]

| `category` value | Choice label | Rows | In the choice list |
|---|---|---|---|
| `component` | Component | 1762 | yes [PDI] |
| `page` | Page | 1535 | yes [PDI] |
| `primitives` | Primitive | 143 | yes [PDI] |
| `sub_page` | Sub Page | 70 | yes [PDI] |
| `controller` | Controller | 41 | yes [PDI] |
| `primitive` | (none) | 39 | no [PDI] |
| `ui_controller` | UI Controller | 35 | yes [PDI] |
| `chrome` | App Shell UI | 32 | yes [PDI] |
| `macroponent` | (none) | 25 | no [PDI] |
| `bundle` | Bundle | 11 | yes [PDI] |
| `client_state_data_broker` | Data Broker Proxy | 10 | yes [PDI] |
| `modal` | Modal | 7 | yes [PDI] |
| `Component` | (none) | 6 | no [PDI] |
| `viewport` | Viewport | 5 | yes [PDI] |
| empty | (none) | 3 | no [PDI] |
| `PRIMITIVE` | (none) | 2 | no [PDI] |
| `shared` | (none) | 2 | no [PDI] |
| `modeless_dialog` | Modeless Dialog | 1 | yes [PDI] |
| `modeless_dialog_bundle` | Modeless Dialog Bundle | 1 | yes [PDI] |
| `popover` | Popover | 1 | yes [PDI] |
| `ai` | (none) | 1 | no [PDI] |

The field default is `component`. [PDI]
UI Builder wrote `page` for a new page in our test. [TEST]
Some shipped pages have the value `macroponent`, which is not in the choice list. [PDI]
An example is "Service desk manager landing page SNC" in Service Operations Workspace. [PDI]

The field `sys_ux_macroponent.sys_policy` is empty on 3169 rows. It is `read` on 561 rows and `protected` on 2 rows. [PDI]
A speaker says that shipped page records are read-only by protection policy. [VID ZWvozg3cmHw 9:11]
The editable copy is a duplicated variant, which is a new macroponent in your scope. [VID ZWvozg3cmHw 9:11]

### 4.1.2 How to open the record

In UI Builder, open the editor menu, then "Open related records", then "Open page definition". [PDI]
Older videos show the same item under a "Developer" menu. [VID 3KDrbJK25FA 10:11] [VID BU79zq1-L6g 14:19]
The platform form of the `sys_ux_macroponent` record opens. [VID E9FhNpk0Mwk 7:25]
You can also type `sys_ux_macroponent.list` in the filter navigator. [VID nJF6zyjL0M0 36:00]
One video names a module "UX Page Definition" under "Now Experience Framework". [VID d7mRHjudA7w 4:02] On dev435256 the title is plural: "UX Page Definitions". [PDI] The module lists `sys_ux_macroponent` with the filter `category=page` (read-only case UIBT-135).
Another video names the module "Macroponent Definitions". [VID sU6qnKndb0o 3:23] No module on this release has "Macroponent" in its title. [PDI] The nearest module is "UX Component Definitions", with the filter `category=component^ORcategory=`. A third module, "App Shell UIs", lists the rows with `category=chrome`. [PDI] The video may show an older release. [UNSURE]
A third way uses the current update set. The update of type "Macroponent definition" shows the record name. [VID gKSzs4LLdpA 14:03]
One speaker copies a page macroponent with a new name and "Insert and Stay". He then sets the new `sys_id` on the `sys_ux_screen` row. [VID T4s4rCz5iVw 8:20]

The editor of one variant has a fixed URL form in UI Builder 30.1.12. [TEST]

```text
/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>
```

A sub-page in a headless viewport needs a longer URL. [TEST] Prompt v1.2 test T6 (2026-11-29, UI Builder 30.1.12) showed this on both paths, Global and scoped. Add this suffix after the sub-page route and the sub-page screen:

```text
/params/is-headless-viewport/true/parent-screen-id/<parent sys_ux_screen sys_id>/parent-element-id/viewport_1
```

The last part is the element ID of the viewport, here `viewport_1`. Without the suffix, UI Builder opens the experience overview (`/now/builder/ui/experience/<registry>`). With it, the sub-page opens with no repair prompt. The detail is in `tests/prompt-v1.2/results-T6.md`.

Prompt v1.3 test T6 (2026-11-30) used the same suffix again, and the sub-page opened on both paths with no repair prompt. [TEST] On path A the first open stayed on "Loading..." for more than 60 seconds, and a reload opened it. Many testers used the instance at the same time, so the cause was probably the load on the instance, not the URL. The detail is in `tests/prompt-v1.3/results-T6.md`.

![The editor menu in UI Builder. "Open related records" holds Open page definition, Open variant collection record and Open variant record.](../images/req-ch04-02.jpg)

Many records share a name. Several macroponents are named "Record". [VID OzUPW2h_PSo 17:03]
A new variant is named "default" until someone renames it. [VID P5yXGymOZPk 4:19]
A generator must find a macroponent by `sys_id`, not by name. A `sys_id` is the 32-character key of a record.

![UI Builder editor. The content tree on the left shows the roots Overlays, Utility panel, Dock and Body.](../images/04-editor-overview.jpg)

### 4.1.3 What is inside the record and what is outside

Speakers name three or four main fields: layout, composition, data and events. [VID QjHOqdHRybk 31:09] [VID eUfMmTq0StU 16:52]
The record also holds the client state parameters, the page properties and the event lists. [VID QjHOqdHRybk 31:09]

Client scripts are not inside the record. A client script is a piece of browser JavaScript that a page event runs.
Each client script is a row in `sys_ux_client_script`. [VID QjHOqdHRybk 35:22]
The field `sys_ux_client_script.macroponent` points back to the page. [SHARE]
The page JSON names each script by its `sys_id`. [SHARE] [VID 47FcXL8MEJw 0:55]
So the link has two directions. [VID 47FcXL8MEJw 3:26]
The macroponent form shows the client scripts as a related list. [VID QjHOqdHRybk 35:22]
When an author removes a handler, UI Builder removes only the link. The client script record stays. [VID 2EV9klT590g 45:55]

A controller is also a macroponent. The field `sys_ux_controller.controller_macroponent` (label "Definition") points to a macroponent of category `controller`. [PDI] [VID T4s4rCz5iVw 27:15]

Everything else is on one record. Two people who edit the same page at the same time overwrite each other. [VID nJF6zyjL0M0 39:25] [VID eUfMmTq0StU 15:11]

![Records that a page macroponent points to, and records that point to it.](../diagrams/ch04-macroponent-refs.svg)

More tables point to a macroponent. The diagram does not show all of them. [PDI] [GH]

| Table and field | What it says about the macroponent |
|---|---|
| `sys_ux_screen.macroponent` | This macroponent is the content of that page variant. See Chapter 3. [TEST] |
| `sys_ux_client_script.macroponent` | The client script belongs to this page. [SHARE] |
| `sys_ux_app_route.parent_macroponent` | A nested route renders inside this macroponent. See 4.14. [PDI] |
| `sys_ux_addon_event_mapping.parent_macroponent` | A declarative action sends an event to this page. See Chapter 10. [GH] |
| `sys_ux_controller.controller_macroponent` | This macroponent is the definition of that controller. [PDI] |
| `sys_uib_toolbox_component.macroponent` | The component shows in the UI Builder toolbox. See Chapter 7. [NPM] [GH] |
| `sys_ux_keyboard_shortcut_definition.component` | The component registers a keyboard shortcut. See 4.4.13. [PDI] |
| `sys_ux_auto_reflow_rule.component` | A default rule for narrow screens applies to this component. See 4.12.4. [PDI] |
| `sys_ux_diagnostic_rule_dismiss.target_id` | An author dismissed a UI Builder warning on this page. See below. [GH] |

The table `sys_ux_diagnostic_rule_dismiss` stores dismissed warnings of the UI Builder check. [GH]
One row has `table_name` `sys_ux_macroponent` and `target_id` set to the page `sys_id`. [GH]
Its field `dismiss_targets` holds JSON. Each key is the `sys_id` of a rule. Each value is a list of dismissed elements. [GH]

```json
{"945ff4359f3b1210763d485bf90a1ccb":[
   {"record_list_footer_container_1":{"queryId":"now_default",
      "dismissTimestamp":"2025-12-03T16:02:45.743Z","dismissedBy":"6816f79cc0a8016401c5a33be04be441"}}]}
```

The inner key is a composition `elementId` of the page. [GH]
The row is an application file, so it travels with the app. A generator does not need to write it. [GH]
The rules themselves are rows of `sys_ux_diagnostic_rule` and its child table `sys_ux_macroponent_rule`. [PDI]
`sys_ux_macroponent_rule` has the fields `target_table`, `target_id`, `target_type`, `tests` and `run_once`. Its scope is `sn_uibtk_api`. [PDI]
Read-only case UIBT-135 read all 61 rows. [PDI] 59 rows are active. `target_table` is `sys_ux_macroponent` on 50 rows, `sys_ux_data_broker` on 7, `sys_ux_controller` on 2 and empty on 2. 46 rows fill `tests` with JSON. 14 rows fill `test_script` with a function `test(api)`. One row fills neither. [PDI] Chapter 16, section 16.14.1, has the grammar of `tests` and the meaning of `target_id`.

**Macroponents that a component deploy writes.** A custom component is also a `sys_ux_macroponent` row. A command-line tool writes it, not UI Builder. [NPM]
The tool is the npm package `@servicenow/cli`. People start it as `snc ui-component` or as `now-cli`. Chapter 12 covers it. [NPM]
Three facts from the package source matter for this table. [NPM]

1. The deploy fills only a few fields of the macroponent. They are `name`, `props`, `root_component`, `associated_types`, `category`, `dispatched_events` and `handled_events`. [NPM]
2. The deploy computes the `sys_id`. The instance does not assign it. The value is `md5("tectonic-mvp:<tag>:macroponent")`, where `<tag>` is the tag name of the component. [NPM]
3. The option `--force` deletes rows. It deletes every `sys_ux_macroponent` row in the target scope that is not part of the build. [NPM]

Fact 2 means that one tag gets the same macroponent `sys_id` on every instance. [NPM]
So a page can name a custom component by a `definition.id` that is known before the deploy.
A deploy test with version 30.2.0 confirmed the id for the tag `x-906694-uibm-hello`. [TEST]
The same test put the component on a page with a hand-made node. [TEST]
In that node, `definition.id` is the `sys_id` of the component's `sys_ux_macroponent` row, and `definition.type` is `MACROPONENT`. [TEST]
It is not the `sys_id` of the `sys_ux_lib_component` row. [TEST]
The page rendered the component, and UI Builder opened the page with no error. [TEST]
The page is in Global and the component is in an `x_` scope. [TEST]

Fact 3 is a safety rule. UI Builder pages are `sys_ux_macroponent` rows too. [NPM] [TEST]
A deploy with `--force` into a scope that holds pages deletes those pages. Keep custom components in a scope of their own. [NPM] [TEST]
We read this in the source of version 24.0.1. Version 30.2.0 lists the same table in its `DELETE_TABLES`. [NPM]
A test with version 30.2.0 proved it. A forced deploy deleted a decoy `sys_ux_macroponent` row of category `page`. [TEST]
A later forced deploy deleted a live page variant in the scope, with no warning. [TEST]
The forced deploy also deleted the component macroponent and created it again with the same `sys_id`. [TEST]

### 4.1.4 Editing the JSON by hand

ServiceNow speakers advise against hand edits. One says: "I would never suggest creating or editing a macroponent in core UI." [VID QjHOqdHRybk 30:18]
Another says that a typing mistake can corrupt a page. [VID nJF6zyjL0M0 37:05]

Hand edits do work. The evidence matters for a generator.

- A speaker pasted JSON into the layout and composition fields and saved. After a refresh, UI Builder showed the components. [VID 3KDrbJK25FA 11:00]
- A speaker changed a heading label inside `composition` on the record. After a refresh, UI Builder and the runtime both showed the new label. [VID QjHOqdHRybk 32:00]
- A speaker copied the layout and composition values from one record to another. The page structure came with them. [VID eUfMmTq0StU 16:52]
- A lab starts a blank page by pasting two JSON blocks into these two fields. [VID NxDBVxHlNJU 5:48]
- A speaker repaired a page that UI Builder refused to open by editing `composition`. He calls it an unsupported method. [VID T4s4rCz5iVw 19:25]
- We imported a page that a script wrote. It rendered and opened in UI Builder with no repair step (section 4.15.2). [TEST]
- The UIBT tests of 2026-11-27 wrote more than 35 pages by hand. Most went in through the Table API. Each page that we opened in UI Builder 30.1.12 opened with no repair step. [TEST]

These tests ran after a Store update of the instance. One call, `POST /api/sn_cicd/app/batch/install`, installed 63 packages. UI Builder (`sn_ui_builder`) went from 30.0.31 to 30.1.12. The 61 toolkit apps (`sn_uibtk*`) went from 30.0.20 to 30.1.3. `sn_uibtk_site_map` went from 30.0.4 to 30.1.1. The result was "Successfully installed batch". `sys_store_app.update_available` still showed true after the update, so that flag was stale. [PDI] The hand-made page "UIBM Gen C" still ran after the update. [TEST]

The tests showed these facts about the editor of UI Builder 30.1.12. [TEST]

- Opening a generated page writes nothing. We checked more than 35 pages.
- Save is disabled on a page that was only opened. Selecting a component enables Save. A delete followed by Undo enables it too.
- An issues badge sits next to Preview. One error is "Buttons need at least one event to work." One warning, in the category Performance, is about early evaluation of a data resource. An issue does not stop a Save.
- A new Button gave a badge count of 1. The count cleared when the Button got its first event handler (test UIBS-41). The badge text was not read again. [TEST]
- Dismissing an issue card counts as an edit.
- Section 4.15.2 lists what a Save writes.

The record has a "Versions" related list, like any application file. You can compare or revert versions there. [VID nJF6zyjL0M0 40:00]
A speaker shows a "Compare versions" view in UI Builder in the Yokohama release. It lists client scripts, variants, handled events and dispatched events. [VID _-SpcwCjVpU 46:49]

## 4.2 Every field of sys_ux_macroponent

The table below lists every field of the table on dev435256. [PDI]
"Fill" tells how often the field has a value in our evidence.
The fill counts for pages come from 65 `category=page` rows in `sn_sow*` scopes. [PDI]

| Field | Label | Type | What it holds | Fill and example |
|---|---|---|---|---|
| `name` | Name | string(255), mandatory | The record name. For a page it is the variant name. | `Home default` [TEST] |
| `category` | Category | choice, default `component` | The kind of macroponent. See 4.1.1. | `page` [TEST] |
| `extends` | Extends | reference to `sys_ux_macroponent` | A parent macroponent. The page takes the root element of the parent. See 4.13. | `19be392623033300f4b4c50947bf65ba` (Page Template) on 1550 rows [PDI] |
| `schema_version` | Schema version | string(40), mandatory | The schema version of the record. The default is a script that reads a system property. | `1.0.0` on every page we saw [PDI] [GH] [SHARE] |
| `description` | Description | translated_text | Free text. | Empty on new pages [TEST]. The List page has a long text [PDI] |
| `composition` | Composition | json | A JSON array. It is the tree of elements on the page. See 4.4. | Empty on a new page [TEST]. 458 KB on "SRP Record" [PDI] |
| `data` | Data | json | A JSON array. Each entry is one data resource on the page. See 4.6. | Filled on 62 of 65 pages [PDI] |
| `layout` | Layout model | json | A JSON object. It places the root elements. See 4.7. | Filled on a new page [TEST] |
| `props` | Properties | json | A JSON array. Each entry is one input property of the macroponent. See 4.8. | `[]` on a new page [TEST]. Filled on 47 of 65 pages [PDI] |
| `state_properties` | State | json | A JSON array. Each entry is one client state parameter. See 4.9. | Filled on 62 of 65 pages [PDI] |
| `internal_event_mappings` | Internal Event Mappings | json | A JSON object. Each key is an event name. Each value is a list of handler targets. See 4.10. | Filled on 57 of 65 pages [PDI] |
| `handled_events` | Handled Events | glide_list of `sys_ux_event` | A comma-separated list of `sys_id` values. The page can receive these events. See 4.11. | Filled on 43 of 65 pages [PDI] |
| `dispatched_events` | Dispatched Events | glide_list of `sys_ux_event` | A comma-separated list of `sys_id` values. The page can send these events to its parent. See 4.11. | Filled on 40 of 65 pages [PDI] |
| `required_translations` | Required translations | json_translations | A JSON array of the translatable messages on the page. See 4.12.1. | `[]` on a new page [TEST] |
| `root_component` | Root element definition | reference to `sys_ux_lib_component` | The web component that renders the root. Pages leave it empty. | `7a0345fb396f25924ed95fca57bc899c` (`now-uxf-page`) on Page Template [PDI] |
| `root_component_config` | Root element configuration | string(8000) | A JSON object. It sets properties of the root element. See 4.12.2. | Empty on a new page [TEST]. `{"bare": true}` on the List page [PDI] |
| `root_component_definition` | Root element metadata | string(8000) | A JSON object. It describes the root element. See 4.12.2. | `{"availableSlots":[]}` on a component [PDI]. `{"hasUtilityPanel": true}` on an app shell [PDI] |
| `bundles` | Bundles | json | A JSON array of bundle instances on the page. See 4.12.3. | Filled on 6 of 65 pages [PDI]. The builder writes `[{"definitionId","instanceId":"_1","name","useByReference":false}]` (test B1-10) [TEST] |
| `associated_types` | Associated types | glide_list of `sys_ux_macroponent_type` | Type tags for the macroponent. See 4.12.9. | `a094b3d2773210106e224a2a69106123` (Shared Page) [PDI] |
| `extension_point` | Extension Point | reference to `sys_ux_extension_point` | The page collection that a sub page belongs to. See 4.14.4. | Set on 71 rows [PDI] |
| `form_factors` | Form Factors | json, default `{}` | A JSON object of named screen-width queries. See 4.12.4. | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` on a page made with **Build responsive**. `{}` on a page made with **Build without responsive** (test B1-11) [TEST] |
| `style_config` | Style | json, default `{}` | A JSON object of named style classes. See 4.12.5. | `{}` on a new page [TEST] |
| `disable_auto_reflow` | Disable Auto Reflow | boolean, default `false` | A flag for the responsive layout. The name says that it turns the auto reflow rules off for this macroponent. See 4.12.4. | `false` on a new page [TEST]. `true` on 56 rows [PDI] |
| `keyboard_shortcuts` | Keyboard Shortcuts | json, default `{}` | A JSON object. The keys are keyboard shortcut `sys_id` values. The values are arrays of targets. See 4.4.13. | `{}` on a new page [TEST]. Two pages of our own test OPS-1 fill it. No stock row does [TEST] [PDI] |
| `ext_controller_dep` | External Controller Dependencies | json | A JSON array of controllers that this macroponent needs from its host. See 4.12.6. | 0 of 65 pages [PDI]. Filled on controllers and bundles [PDI] |
| `output_prop_mapping` | Output Prop Mapping | json | A JSON object. It maps inner values to named outputs. See 4.12.7. | 0 of 65 pages [PDI]. Filled on controllers [PDI] [GH] |
| `state_persistence_config` | State Persistence Config | json | A JSON array. It tells where to keep state values. See 4.12.8. | `[]` on some pages [PDI]. Filled on "List Controller" [PDI] |
| `required_sys_props` | Required System Properties | string(8000) | System property names, separated by commas, with no quotes. | `glide.installation.production,instance_name` [PDI] |
| `da_relay_models` | Action relay models | glide_list of `sys_declarative_action_model_definition` | The macroponent relays client actions of these models as its own dispatched events. | Two rows on the instance: "Related Records" and "Record Page Tabs" [PDI] |
| `interfaces` | Interfaces | glide_list of `sys_ux_interface` | Interfaces that the macroponent implements. | Empty on every row [PDI] |
| `interactions` | Interactions | json | The help text says: "JSON Array, describing interactive and automated behavior". | Empty on every row [PDI] |
| `component_dependencies` | Component dependencies | glide_list of `sys_ux_lib_component` | Components that the macroponent uses. | Three rows: "Record Page Template", "Resizable tabs", "Catalog item active helper" [PDI] |
| `macroponent_dependencies` | Macroponent dependencies | glide_list of `sys_ux_macroponent` | Macroponents that the macroponent uses. | Empty on every row [PDI] |

The table also has the usual `sys_metadata` fields. Examples are `sys_id`, `sys_name`, `sys_scope`, `sys_package`, `sys_policy` and `sys_update_name`. [TEST]
The value of `sys_update_name` is `sys_ux_macroponent_<sys_id>`. [TEST]
The value of `sys_name` is the same as `name`. [TEST]

UI Builder does not fill `component_dependencies` or `macroponent_dependencies` for pages. [PDI] [SHARE]
A page with 104 different component references still has both fields empty. [SHARE]

### 4.2.1 Column order in the update XML

An update set is a container of record changes that moves between instances.
In our test, the update XML of a new page listed the fields in this order. [TEST]

```
associated_types, bundles, category, component_dependencies, composition, da_relay_models,
data, description, disable_auto_reflow, dispatched_events, ext_controller_dep, extends,
extension_point, form_factors, handled_events, interactions, interfaces,
internal_event_mappings, keyboard_shortcuts, layout, macroponent_dependencies, name,
output_prop_mapping, props, required_sys_props, required_translations, root_component,
root_component_config, root_component_definition, schema_version, state_persistence_config,
state_properties, style_config, sys_class_name, sys_created_by, sys_created_on, sys_id,
sys_mod_count, sys_name, sys_package, sys_policy, sys_scope, sys_update_name,
sys_updated_by, sys_updated_on
```

The order is alphabetical. [TEST]
After the record element, the payload has one more element: [TEST]

```xml
<sys_translated_text action="delete_multiple" query="documentkey=8942f0b183f01310d6401665eeaad34d"/>
```

The query names the `sys_id` of the macroponent. [TEST]
The field type decides whether this element is present (read-only case UIBT-130). [PDI] `sys_ux_macroponent.description` has the type `translated_text`. A table with a field of type `translated_text` or `translated_html` gets the element. So on this release the element is always there: 154 of 154 payloads that the platform wrote have it. The 5 `DELETE` rows have it too. [PDI] In the shared files the element goes by file: all payloads of one file have it, or none has it. [SHARE] So the source instance decides there, not the record. Why older files lack it is not proven. [UNSURE]

Older exports do not have every column. We counted the columns in the XML of 625 file records. [GH] [SHARE] [TEST] [PDI]

| Column | Present in (of 625 file records) |
|---|---|
| `keyboard_shortcuts`, `required_sys_props` | 14. No GitHub or Share record has them. |
| `style_config` | 34 |
| `form_factors`, `disable_auto_reflow`, `state_persistence_config` | 58 |
| `bundles` | 231 |
| `extension_point` | 270 |
| `description`, `ext_controller_dep`, `output_prop_mapping` | 476 |

The 625 records are 559 GitHub records, 52 Share records, 2 test records and 12 instance dump records.
Those older records are valid pages. [SHARE]
Old GitHub records also have columns that the instance dictionary does not have now. [GH]
23 records have an empty column `<events/>`. 20 records have `sys_customer_update` and `sys_replace_on_upgrade`. [GH]
A reader must accept these three columns and ignore them.

### 4.2.2 JSON text format

The platform stores the JSON as text. Two text styles occur. [SHARE]

- An older style puts spaces around the colon: `"elementId" : "heading_1"`. Empty values are `[ ]` and `{ }`. [SHARE]
- A newer style uses 4-space indents and `": "`. [SHARE] [TEST]

Both styles are in working records, so the text style is free. [SHARE]
A new page from UI Builder used `[]` for `props` and `{}` for `style_config`. [TEST]
The same new page left `composition`, `data`, `state_properties` and `internal_event_mappings` fully empty. [TEST]
Other pages hold `[]`, `[ ]`, `{}` or `{ }` in these fields. [PDI] [SHARE]

A write through the Table API changes the text. [TEST] On UI Builder 30.1.12, an insert or an update stores every JSON field of `sys_ux_macroponent` again. The keys of every object are sorted by name. The indent is four spaces. The content stays the same. This also happens to JSON fields that a PATCH did not send. The tests saw it on `composition`, `layout`, `data`, `state_properties`, `props` and `internal_event_mappings`. `sys_ux_screen.event_mappings` gets the same form. We did not compare this with UI Builder 30.0.31. So a check of a written row must compare parsed JSON. A compare of the text fails.

Two business rules check a `sys_ux_macroponent` row before insert and update. [PDI]
The rule "Macroponent validator" reports problems but never stops the save. [PDI]
In our test it reported only one of four faults. [TEST]
The rule "Keyboard Shortcut Validator" can stop the save. [PDI]
Section 18.8 gives the details.

## 4.3 The typed value language

Many places in the record take a value. Examples are a component property and a data resource input.
The record does not store a plain value there. It stores a small object with a `type` key. [PDI] [GH] [SHARE]
This chapter calls that object a typed value.
Section 4.20 gives the grammar of every typed value in a macroponent and of every JSON field on one page.

Typed values appear in these places. [GH] [SHARE] [PDI]

- `composition[].propertyValues.<prop>`
- `composition[].isHidden`
- `composition[].styleClass`
- `composition[].repeatWith`
- `composition[].items[].label` and `.conditional`
- `composition[].conditionals[].condition`
- `data[].inputValues.<input>`
- `state_properties[].initialValue`
- the `payload` and `conditional` of every event target
- `output_prop_mapping.<name>`
- `state_persistence_config[].persistTo`
- `sys_ux_screen.macroponent_config.<prop>` (see Chapter 3)

### 4.3.1 Every type token seen

| `type` | Other keys | Meaning | Real example |
|---|---|---|---|
| `JSON_LITERAL` | `value` | A fixed value. It can be a string, number, boolean, `null`, object or array. | `{"type":"JSON_LITERAL","value":"section"}` [PDI] |
| `TRANSLATION_LITERAL` | `value` with `message`, `comment`, `code` | A text that the platform can translate. | `{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Details"}}` [PDI] |
| `MAP_CONTAINER` | `container` (object) | An object. Each member is a typed value. | `{"type":"MAP_CONTAINER","container":{"query":{"type":"JSON_LITERAL","value":null}}}` [GH] |
| `LIST_CONTAINER` | `container` (array) | An array. Each item is a typed value. | `{"type":"LIST_CONTAINER","container":[{"type":"JSON_LITERAL","value":"request="}]}` [GH] |
| `CONTEXT_BINDING` | `binding.address`, `binding.category` | A value from the context of the page. The category picks the source. See 4.3.2. | `{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}}` [PDI] |
| `STATE_BINDING` | `binding.address` | A client state parameter of this macroponent. The first address part is `state_properties[].name`. | `{"type":"STATE_BINDING","binding":{"address":["hideAISpecialist"]}}` [PDI] |
| `DATA_OUTPUT_BINDING` | `binding.address` | An output of a data resource. The first address part is `data[].elementId`. The rest is a path. | `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["get_base_dashboard","result","base_dashboard","value"]}}` [PDI] |
| `ELEMENT_BINDING` | `binding.address` | A property of another element. The address is `[elementId, property, ...]`. | `{"type":"ELEMENT_BINDING","binding":{"address":["list_nav","view"]}}` [PDI] |
| `EVENT_PAYLOAD_BINDING` | `binding.address` | A path into the payload of the event that started the handler. It is valid in event targets only. | `{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["selectedTab"]}}` [PDI] |
| `REPEATER_ITEM_BINDING` | `binding.address`, `binding.category` | The current item of a repeater. Category `value` reads the item. Category `index` reads its position. | `{"type":"REPEATER_ITEM_BINDING","binding":{"address":["name","displayValue"],"category":"value"}}` [GH] |
| `BINARY` | `operation.left`, `.operator`, `.right` | A formula with two operands. | See 4.3.3. |
| `UNARY` | `operation.operand`, `.operator` | A formula with one operand. | See 4.3.3. |
| `CLIENT_TRANSFORM` | `transform.operator`, `transform.operands` | A formula function. The operands are a `LIST_CONTAINER`. | See 4.3.3. |
| `CLIENT_TRANSFORM_SCRIPT` | `script` | A script that returns the value. | See 4.3.4. |
| `CLIENT_RESPONSIVE_QUERY` | `value.default`, `value.queries[]` | A value that changes with the screen width. | See 4.3.5. |

Counts help to rank the tokens. Three censuses exist.

| `type` | GitHub app repos (57 pages) | Share files (52 records) | Instance dump (55 records) |
|---|---|---|---|
| `JSON_LITERAL` | 6607 [GH] | 7337 [SHARE] | 2341 [PDI] |
| `TRANSLATION_LITERAL` | 746 [GH] | 832 [SHARE] | 176 [PDI] |
| `DATA_OUTPUT_BINDING` | 609 [GH] | 264 [SHARE] | 234 [PDI] |
| `BINARY` | 598 [GH] | 325 [SHARE] | 126 [PDI] |
| `MAP_CONTAINER` | 316 [GH] | 292 [SHARE] | 156 [PDI] |
| `EVENT_PAYLOAD_BINDING` | 313 [GH] | 141 [SHARE] | 98 [PDI] |
| `CONTEXT_BINDING` | 310 [GH] | 170 [SHARE] | 163 [PDI] |
| `STATE_BINDING` | 129 [GH] | 250 [SHARE] | 186 [PDI] |
| `UNARY` | 96 [GH] | 88 [SHARE] | 39 [PDI] |
| `REPEATER_ITEM_BINDING` | 82 [GH] | 126 [SHARE] | 13 [PDI] |
| `CLIENT_TRANSFORM_SCRIPT` | 80 [GH] | 175 [SHARE] | 79 [PDI] |
| `LIST_CONTAINER` | 76 [GH] | 170 [SHARE] | 43 [PDI] |
| `CLIENT_TRANSFORM` | 47 [GH] | 106 [SHARE] | 24 [PDI] |
| `ELEMENT_BINDING` | 1 [GH] | 0 [SHARE] | 149 [PDI] |
| `CLIENT_RESPONSIVE_QUERY` | not counted. One GitLab page has 3 [GH] | not counted | 1 [PDI] |

The instance dump holds 7 Service Operations Workspace macroponents and the app shell macroponents. [PDI]
A few records are in two dump files, so the dump counts them twice. [PDI]
The chapter writer counted the instance dump from the files in `sources/instance`. No note file holds these counts, and the checker did not count them again. [UNSURE]
The GitHub note gives 96 for `UNARY` and then 100 operator uses. The two numbers disagree. [GH]
App shells use `ELEMENT_BINDING` often. Pages made in UI Builder almost never use it. [PDI] [SHARE]

A later count read 625 file records and 1780 instance rows. [GH] [SHARE] [PDI]
In that count, 47 `TRANSLATION_LITERAL` values in 23 instance rows spell the key `comments`, not `comment`. A reader must accept both. [PDI]
The runtime does not show the text `${x}` inside a `TRANSLATION_LITERAL` message. Test UIBT-83 saw this by chance. Test UIBT-119 proved it on purpose, with seven forms. [TEST]
A `TRANSLATION_LITERAL` message is a template. `${name}` and `{0}` are placeholders. With no value they show as nothing. [TEST]

| Message as stored | Text that the page shows |
|---|---|
| `T119 A ${x} end` | `T119 A  end` |
| `T119 B {0} end` | `T119 B  end` |
| `T119 C $x end` | `T119 C $x end` |
| `T119 D ${} end` | `T119 D {} end` |
| `T119 E ${x.y} and ${z} end` | `T119 E {x.y} and  end` |
| `T119 F $${x} end` | `T119 F $ end` |
| `T119 G \${x} end` | `T119 G \ end` |

- `${}` and `${x.y}` are not full placeholders. They lose only the `$`. [TEST]
- A backslash or a second `$` does not protect the placeholder. [TEST]
- A `JSON_LITERAL` shows `${x}` as written. So write a text with such marks as a `JSON_LITERAL`. [TEST]
- UI Builder shows the stored text with `${x}` in the Label field. [TEST]
- The test ran in English only. [UNSURE for another language]
415 `TRANSLATION_LITERAL` values in 98 GitHub records have no `code` key. [GH]

No census holds a token named `PROPS_BINDING` or `CLIENT_STATE_BINDING`. [PDI] [GH] [SHARE]
A page property binding is a `CONTEXT_BINDING` with category `props`. [PDI]
A client state binding is a `STATE_BINDING`. [PDI]

Composite data brokers use two more tokens, `BROKER_INTERNAL_INPUT_BINDING` and `BROKER_INTERNAL_STATE_BINDING`. [PDI]
Those tokens live in broker records, not in macroponent records. Chapter 5 covers them.

Some uppercase `type` values are not typed values. They mark other objects. [PDI]

| Token | Where | Meaning |
|---|---|---|
| `MACROPONENT`, `MACROPONENT_VIEWPORT`, `MACROPONENT_VIEWPORT_HEADLESS`, `REPEATER`, `CONDITIONAL` | `composition[].definition.type` | The kind of element. See 4.4.2. [PDI] |
| `COMPOSITE`, `TRANSFORM`, `GRAPHQL`, `REST`, `CLIENT_STATE`, `CONTROLLER`, `SCRIPTLET` | `data[].definition.type` | The kind of data resource. See 4.6.2. [PDI] |
| `CLIENT_SCRIPT`, `EVENT`, `DATABROKER_OP` | `targets[].type` | The kind of event handler. See 4.5.2. [PDI] |
| `UXEVENT` | `sourceEventDefinition.type` | Marks the source event of a mapping. [PDI] |
| `SHORTCUT` | `composition[].triggers[].type` | A keyboard shortcut trigger. See 4.4.13. [PDI] |
| `INJECTION_POINT_TARGET`, `INJECTION_POINT_SOURCE` | `composition[].hoistedContent.type` | Hoisted content. See 4.4.12. [PDI] |

### 4.3.2 CONTEXT_BINDING categories

| `category` | Source | Addresses seen |
|---|---|---|
| `props` | The input properties of this macroponent (`props[].name`). For a page these are the URL parameters of the route. | `sysId`, `table`, `query`, `listId`, `tinyId`, `userPrefs`, `extraParams`, `selectedTab` [PDI] [GH] |
| `app` | The page properties of the experience (`sys_ux_page_property.name`) and values that the app shell gives. | `appId`, `actionConfigId`, `view`, `listConfigId`, `routeConfigId`, `ribbonConfigId`, `viewRuleConfigId`, `headerConfigId`, `highlightedValueConfigId`, `routeParentTables`, `relatedListLayout`, `tier1DefaultDashboard` [PDI] [GH] |
| `session` | The user session. | `["user"]`, `["user","sys_id"]`, `["user","firstName"]` [PDI] [SHARE] |
| `sysprops` | A system property. The name is in `sys_ux_macroponent.required_sys_props` of the same record. See 4.12.9. | `["instance_name"]` [PDI] |

The category `sysprops` has 8 uses in 4 instance rows and none in the files. [PDI]
A real example is on the page "Record" (`c48dc586ffc5b2502fdcffffffffffd8`). [PDI]

```json
{"binding":{"address":["instance_name"],"category":"sysprops"},"type":"CONTEXT_BINDING"}
```

`REPEATER_ITEM_BINDING` has a category too. The values are `value` and `index` (see 4.4.9). [GH] [SHARE]
Instance rows add `parent` (10 uses in 2 rows), `label` (2 uses) and `context` (1 use). [PDI]
`parent` reads the item of the outer repeater when repeaters nest. Test UIBT-124 proved it. [TEST] The address starts with `value` and then names the field, for example `["value","name"]`. The address `["index"]` gives the index of the outer item. An address with no `value` part gives nothing. Inside the inner repeater, the categories `value` and `index` mean the inner item. [TEST] Chapter 7, section 7.11.4, has the full example.

```json
{"binding":{"address":["value","lookup"],"category":"parent"},"type":"REPEATER_ITEM_BINDING"}
```

That value is on the page "Manual Create CI" (`f363ddbf7f4012105872e83f4d8665ab`). [PDI]

The first address part of a `props` binding is not always a declared prop.
79 `props` bindings in 55 file records name a prop that `props` does not list, for example `unifiedFilters`. [GH] [SHARE]

Four `app` addresses have no matching `sys_ux_page_property` row in the GitHub repos. They are `appId`, `headerConfigId`, `highlightedValueConfigId` and `routeParentTables`. [GH]
Either the value is unset there or the app shell supplies it. [UNSURE]
Test UIBT-31 settled this for `appId`. The shell supplies `appId` with no `sys_ux_page_property` row. Its value is the sys_id of the `sys_ux_page_registry` row. [TEST] Test UIBT-122 settled the other three. [TEST] `headerConfigId`, `highlightedValueConfigId` and `routeParentTables` are empty when the experience has no page property of that name. `api.context.app` holds the page properties of the experience plus `appId`, and nothing more. So the shell supplies `appId` only.

Test UIBT-31 also proved three categories in one hand-made page. [TEST]

| `category` | Address | Value at runtime |
|---|---|---|
| `props` | `["word"]` | The required URL parameter of the route |
| `session` | `["user","firstName"]`, `["user","sys_id"]` | The first name and the sys_id of the user |
| `app` | `["uibmT31Greeting"]` | The value of our own page property of type `string` |
| `app` | `["appId"]` | The `sys_ux_page_registry` sys_id |

Test UIBT-05 read two required URL parameters and one optional URL parameter with category `props`. [TEST] Chapter 3, section 3.8, has the `props` entry.

Share of each category: `props` 251, `app` 44, `session` 22 in the GitHub repos. [GH]
In the Share files it is `props` 142, `session` 19, `app` 9. [SHARE]
In the instance dump it is `props` 67, `session` 64, `app` 32. [PDI]

### 4.3.3 Formulas: BINARY, UNARY and CLIENT_TRANSFORM

A `BINARY` value compares or joins two typed values. [GH]

```json
{"type":"BINARY",
 "operation":{
   "left":{"type":"STATE_BINDING","binding":{"address":["hideForm"]}},
   "operator":"EQUAL",
   "right":{"type":"JSON_LITERAL","value":true}}}
```

| `BINARY` operator | Seen in |
|---|---|
| `OR` | [GH] 217, [SHARE] 90, [PDI] 43 |
| `EQUAL` | [GH] 184, [SHARE] 127, [PDI] 37 |
| `NOT_EQUAL` | [GH] 140, [SHARE] 60, [PDI] 20 |
| `AND` | [GH] 74, [SHARE] 37, [PDI] 24 |
| `>` | [GH] 1, [SHARE] 7 |
| `>=` | [PDI] 1 |
| `<=` | [SHARE] 1 |
| `SUB` | [SHARE] 2, [PDI] 1 |
| `ADD` | [SHARE] 1 |
| `<` | [GH] 13 uses in 7 records, [PDI] 39 uses in 30 rows |
| `MULTIPLY` | [PDI] 10 uses in 8 rows |
| `MOD` | [PDI] 2 uses in 1 row |

The last three rows come from a later count of 625 file records and 1780 instance rows. [GH] [PDI]
This real `<` is on the page "Home Stylized" of the photobooth repo. [GH]

```json
{"type":"BINARY","operation":{
  "left":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["clientX"]}},
  "operator":"<",
  "right":{"type":"JSON_LITERAL","value":250}}}
```

A `UNARY` value applies one operator to one typed value. [GH]

```json
{"type":"UNARY",
 "operation":{
   "operand":{"type":"STATE_BINDING","binding":{"address":["phoneNumber"]}},
   "operator":"NOT"}}
```

The operator `NOT` has 99 uses and `NEGATE` has 1 use in the GitHub repos. [GH]

A `CLIENT_TRANSFORM` value calls a named function. The operands are a `LIST_CONTAINER`. [GH]

```json
{"type":"CLIENT_TRANSFORM",
 "transform":{
   "operator":"CONCAT",
   "operands":{"type":"LIST_CONTAINER","container":[
     {"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","displayValue"]}},
     {"type":"JSON_LITERAL","value":" has been created."}]}}}
```

| `CLIENT_TRANSFORM` operator | Operands in the examples | Seen in |
|---|---|---|
| `IF` | condition, value when true, value when false | [GH] 24, [SHARE] 50, [PDI] 11 |
| `CONCAT` | parts to join | [GH] 16, [SHARE] 18, [PDI] 3 |
| `LEN` | one array; the result is the number of items [TEST] | [GH] 6, [SHARE] 25 |
| `EMPTY` | one value | [SHARE] 5, [PDI] 8 |
| `INDEXOF` | value, search text | [GH] 1, [SHARE] 6, [PDI] 1 |
| `INCLUDES` | not shown in our notes | [GH] 2 |
| `SLICE` | not shown in our notes | [GH] 1 |
| `STRING` | not shown in our notes | [SHARE] 2 |
| `GET` | object, key | [PDI] 1 |

The later count of 1780 instance rows found 20 more operators. No file record has them. [PDI]
The table gives the number of operands and the uses. We did not test what each operator does. [UNSURE]

| `CLIENT_TRANSFORM` operator | Operands | Uses on the instance |
|---|---|---|
| `WITH` | 3 | 57 [PDI] |
| `LOWERCASE` | 1 | 28 [PDI] |
| `UPPERCASE` | 1 | 14 [PDI] |
| `KEYS` | 1 | 11 [PDI] |
| `LASTINDEXOF` | 2 | 11 [PDI] |
| `WHERE_ONEOF` | 3 | 10 [PDI] |
| `SUM` | 1 | 7 [PDI] |
| `ENTRIES` | 1 | 5 [PDI] |
| `WHERE_EQ` | 3 | 4 [PDI] |
| `PICK` | 2 | 3 [PDI] |
| `ANY_GT` | 3 | 3 [PDI] |
| `VALUES` | 1 | 2 [PDI] |
| `ALL_EQ` | 3 | 2 [PDI] |
| `PARSE` | 1 | 1 [PDI] |
| `REPLACE` | 3 | 1 [PDI] |
| `REPLACEALL` | 3 | 1 [PDI] |
| `ALL_EMPTY` | 2 | 1 [PDI] |
| `ANY_EQ` | 3 | 1 [PDI] |
| `TRIM` | 1 | 1 [PDI] |

The same count has `GET` 83 times on the instance: 61 with 2 operands and 22 with 3 operands. [PDI]
`SLICE` takes 3 operands and `INCLUDES` takes 2. [GH] [PDI]
`CONCAT` takes from 1 to 24 operands. [GH]

Test UIBT-29 ran five formulas in a hand-made page. [TEST]

| Formula | Result |
|---|---|
| `CONCAT` | Joins the parts. It reacts to a state change. |
| `IF` | Shows the second operand when the state is true. It shows the third operand after the state changes. |
| `BINARY` with `EQUAL` in `isHidden` | Hides the node while the state equals the value. |
| `UNARY` with `NOT` in `isHidden` and in a payload | Works in both places. |
| `LEN` of an array with 3 items | 3 |
| `LEN` of a string state value or of a string literal | 0 |

So `LEN` counts the items of an array. It does not give the length of a string. For a string length, add `length` to the address path. This binding gave 3 for the state value "abc": [TEST]

```json
{"type":"STATE_BINDING","binding":{"address":["name","length"]}}
```

Test UIBT-22 showed a `STATE_BINDING` inside `CONCAT`. [TEST]

An operand of `CONCAT` must be a text or a number, not an object. In test OPS-1 (2026-12-24, a native game of many pages on dev435256) an operand was a whole field of a look-up, which is an object with `value` and `displayValue`. The whole text was empty, and no error showed. [TEST] Bind the last value:

```json
{"type":"DATA_OUTPUT_BINDING","binding":{"address":["shift_record","results",0,"number","displayValue"]}}
```

Formulas can nest. This real value reads the number of menu items and subtracts 1. [SHARE]

```json
{"type":"BINARY","operation":{
  "left":{"type":"CLIENT_TRANSFORM","transform":{"operator":"LEN",
     "operands":{"type":"LIST_CONTAINER","container":[
        {"type":"STATE_BINDING","binding":{"address":["settings","menu_items"]}}]}}},
  "operator":"SUB",
  "right":{"type":"JSON_LITERAL","value":1}}}
```

This real `GET` reads one user preference from a page property. [PDI]

```json
{"type":"CLIENT_TRANSFORM","transform":{"operator":"GET",
  "operands":{"type":"LIST_CONTAINER","container":[
    {"type":"CONTEXT_BINDING","binding":{"address":["userPrefs"],"category":"props"}},
    {"type":"JSON_LITERAL","value":"workspace.showAgentAssist"}]}}}
```

This real `IF` picks one of two icon names from a state value. [SHARE]

```json
{"type":"CLIENT_TRANSFORM","transform":{"operator":"IF",
  "operands":{"type":"LIST_CONTAINER","container":[
    {"type":"STATE_BINDING","binding":{"address":["navHidden"]}},
    {"type":"JSON_LITERAL","value":"panel-display-left-expand-outline"},
    {"type":"JSON_LITERAL","value":"panel-display-left-collapse-outline"}]}}}
```

### 4.3.4 CLIENT_TRANSFORM_SCRIPT

A `CLIENT_TRANSFORM_SCRIPT` value runs a script in the browser and uses the result. [GH] [SHARE]
The script is inline text, a reference to a `sys_ux_client_script` row, or both together. [GH]

By reference, newer shape with 5 keys: [SHARE]

```json
{"type":"CLIENT_TRANSFORM_SCRIPT",
 "script":{"apiVersion":"2.0.0","controllerElementId":null,"inlineScript":null,
           "scriptSysId":"9c7539a8c3a6a2100c8e9d777d0131a2","target":null}}
```

Inline, older shape with 3 keys: [GH]

```json
{"type":"CLIENT_TRANSFORM_SCRIPT",
 "script":{"apiVersion":"1.0.0",
   "inlineScript":"function evaluateProperty({\n    api\n}) {\n    return api.state.flagArticleContent && api.state.flagArticleContent.length > 0 ? false : true;\n}",
   "scriptSysId":null}}
```

| `script` key | Meaning |
|---|---|
| `apiVersion` | `1.0.0` or `2.0.0`. Both occur. [GH] |
| `inlineScript` | The script text, or `null`. [GH] |
| `scriptSysId` | The `sys_id` of a `sys_ux_client_script` row whose `type` is `transform`, or `null`. [SHARE] |
| `controllerElementId` | `null` in every example. [SHARE] [UNSURE] |
| `target` | `null` in every example. [SHARE] [UNSURE] |

The inline function for a property value is named `evaluateProperty`. [GH] [SHARE]
The inline function for an event payload is named `evaluateEvent`. It takes `{api, event}`. [GH] [SHARE]
In the GitHub repos, 63 values use `scriptSysId` and 19 use an inline script. [GH]

A later count read all 559 GitHub records and all 52 Share records. [GH] [SHARE]

| Filled keys | GitHub | Share |
|---|---|---|
| `scriptSysId` only | 594 values in 103 records | 101 values in 22 records |
| `inlineScript` only | 276 values in 72 records | 74 values in 6 records |
| Both | 346 values in 17 records | 0 |

So a value can hold the script row id and a copy of the script text together. [GH]
One example is the page `62806a2b47f9f51008d27748c26d43e4` of the 911 Dispatcher Workspace repo. [GH]
On the instance, 916 values in 206 rows have both. [PDI]
24 GitHub values in 12 records have only the keys `apiVersion` and `inlineScript`. They have no `scriptSysId` key. [GH]
A generator should fill exactly one of the two keys. A reader must accept both filled and a missing `scriptSysId` key.

### 4.3.5 CLIENT_RESPONSIVE_QUERY

One record in the instance dump holds this token. It is "Next Experience Landing Page". [PDI]
The value has a `default` typed value and a list of `queries`. Each query names a `queryId` and its own typed value. [PDI]

```json
{"type":"CLIENT_RESPONSIVE_QUERY",
 "value":{
   "default":{"type":"JSON_LITERAL","value":"* {\n\n    color: rgb(var(--now-unified-nav_nav-menu-trigger--color));\n    font-weight: 600;\n ... }"},
   "queries":[
     {"queryId":"now_medium",
      "value":{"type":"JSON_LITERAL","value":"* {\n\n    color: rgb(var(--now-unified-nav_nav-menu-trigger--color));\n ... }"}}]}}
```

The example shortens the two style texts with `...`. [PDI]
`now_medium` is a built-in query id. Pages use it while `form_factors` is `{}`. Chapter 7 (7.6) lists the built-in ids. [PDI] Test B1-11: the builder writes `now_medium` for a change at the Medium breakpoint (1280px and below) and `now_small` at the Small breakpoint (500px and below). [TEST] The builder writes `isHidden` at a breakpoint with the same token: the default is `null` and the query value is `true`.

**A value with no `value` key makes the whole page white.** In test OPS-1 one property had `default` and `queries` directly beside `type`, with no key `value`. The page stayed white and the browser console was empty. Only the server log (`syslog`) had a line: a `NullPointerException` in `UxValueTransformers`. [TEST] The right form, with `default` and `queries` inside `value`, then worked at 390 px, for `isHidden` and for a text. [TEST] A white page with an empty console is a reason to look in `syslog`.

The token is not rare on the instance. A read-only query found 52 macroponents with `CLIENT_RESPONSIVE_QUERY` in `composition`. [PDI]

| Key | Type | Meaning |
|---|---|---|
| `type` | string | Always `CLIENT_RESPONSIVE_QUERY`. [PDI] [GH] |
| `value.default` | typed value | The value when no query matches. [PDI] [GH] |
| `value.queries` | array | One entry for each screen-width query. [PDI] [GH] |
| `value.queries[].queryId` | string | A key of `sys_ux_macroponent.form_factors` of the same record, or a built-in id. [GH] [PDI] |
| `value.queries[].value` | typed value | The value while that query matches. [PDI] [GH] |

A page in a GitLab repo shows the token on a page that UI Builder made in December 2025. [GH]
The page record has two form factors. [GH]

```json
{
    "custom_ff_1": { "max-width": 640, "reference": "macroponent" },
    "custom_ff_2": { "max-width": 320, "reference": "macroponent" }
}
```

One node of that page is the tab viewport `tabs_1`. Three of its property values use the token. [GH]

```json
"hideLabel":{"type":"CLIENT_RESPONSIVE_QUERY","value":{
   "default":{"type":"JSON_LITERAL","value":false},
   "queries":[{"queryId":"custom_ff_1","value":{"type":"JSON_LITERAL","value":false}},
              {"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":true}}]}},
"position":{"type":"CLIENT_RESPONSIVE_QUERY","value":{
   "default":{"type":"JSON_LITERAL","value":"top"},
   "queries":[{"queryId":"custom_ff_1","value":{"type":"JSON_LITERAL","value":"top"}},
              {"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":"top"}}]}},
"size":{"type":"CLIENT_RESPONSIVE_QUERY","value":{
   "default":{"type":"JSON_LITERAL","value":"md"},
   "queries":[{"queryId":"custom_ff_1","value":{"type":"JSON_LITERAL","value":"md"}},
              {"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":"md"}}]}}
```

So each `queryId` is a key of `form_factors` of the same record. [GH]
The page has 3 values of this type. No other page in that repo has one. [GH]

These three values match two platform rows on the instance. The rows are auto reflow rules for the Tabs component. [PDI]
An auto reflow rule is a `sys_ux_auto_reflow_rule` row. It gives one component new values below a screen width. See 4.12.4.

| `sys_ux_auto_reflow_rule.name` | `max_width` | `property_values` |
|---|---|---|
| Default rule for Tabs | 640 | `{"reference":"page","propertyValues":{"position":"top","size":"md","hideLabel":false}}` [PDI] |
| Default rule for Tabs Compact | 320 | `{"reference":"page","propertyValues":{"position":"top","size":"md","hideLabel":true}}` [PDI] |

The widths 640 and 320 are the widths of `custom_ff_1` and `custom_ff_2`. The property values are the same too. [PDI] [GH]
So UI Builder seems to copy the rule values into the node when the page is responsive. No source states that. [UNSURE] Test UIBS-03 does not support this reading for a plain component. A Heading added to a responsive page got `styles` = `null`, and the `custom_ff_1` query layout got no item. [TEST] The test did not add Tabs.

The same repo has a client script for a scripted property. Its `sys_ux_client_script.name` is `stylized_text_1/now_default/text`. [GH]
The name has the form `<elementId>/<queryId>/<property>`. The id `now_default` stands for the default query. [GH]
That script row has `type` `transform`, `target` `macroponent` and `script_api_version` `2.0.0`. [GH]

A generator that writes no responsive values does not need this token. A plain typed value applies at every width. [GH] [SHARE]

Test UIBT-42 wrote this token by hand and it works. [TEST] The label of a Heading had the default "UIBM T42 wide value" and one query for `custom_ff_1` with "UIBM T42 narrow value". `form_factors` gave `custom_ff_1` a `max-width` of 640. At 1800 px the wide text showed. At 606 px and at 500 px the narrow text showed. So the value switches at 640 px. UI Builder shows a breakpoint icon next to such a property. Section 4.12.4 has the layout half of the test.

### 4.3.6 Short string forms and plain values

Some fields hold a short string in place of a typed object. [PDI]

| Form | Where it was seen |
|---|---|
| `@context.props.appId` | A data input in the "Workspace App Shell" record. [PDI] |
| `@context/label` | `root_component_config` of "Page Template". [PDI] |
| `@state.RelatedRecordTabs` | `repeatWith` of a tab item in "SRP Record". [PDI] |
| `@data.table` | `sys_ux_screen_condition.conditions_params_mapping`. [PDI] |
| `@context.app.actionConfigId` | `sys_ux_controller.controller_config_guidance`. [PDI] |

In the UI Builder editor, people read page parameters as `@context.props.<name>`. [VID PwZLd2phUZQ 41:45]
They read a data resource as `@data.<id>`, for example `@data.look_up_high_incident_record.results`. [VID Y8gfGxmj-zM 50:14]
Pages that UI Builder saved store the typed object form. [GH] [SHARE]

A few values are plain where a typed value is normal. [PDI]

- A `JSON_LITERAL` can have no `value` key at all: `{"type":"JSON_LITERAL"}`. This form is common: 63 values in 22 file records and 1234 in 354 instance rows. [GH] [SHARE] [PDI]
- A tab item `label` can be the plain string `"SOW - Record tabs right"`. [PDI]
- A tab item `conditional` can be the plain boolean `true`. [PDI]
- A viewport property `options` in the "Workspace App Shell" record holds a plain nested object with no `type`. [PDI]
- A member of `propertyValues` can be plain `null`: 152 values in 52 file records. [GH] [SHARE]
- A member of `propertyValues` can also be a plain string (37 values in 20 records), a boolean (26) or `{}` (26). [GH] [SHARE]
- A data input value can be plain `null`: 28 values in 9 file records. [GH] [SHARE]
- `state_properties[].initialValue` can be plain `null`: 41 entries in 21 file records. [GH] [SHARE]
- `isHidden` can be plain `null`: 23 nodes in 6 file records. [GH] [SHARE]
- A member of a `MAP_CONTAINER` can be plain `null` (20 values in 15 file records). [GH] [SHARE]
- The payload of an `EVENT` target can be the plain object `{}`: 39 targets in 38 file records. [GH] [SHARE]

One plain string in `propertyValues` is `"fullheight"`, on the page `63d60411c3d59a10bbce341d05013193`. [GH]
The Tabs viewport has two property values that are never typed objects. [GH]
`activeRoute` holds a raw copy of one tab item with an extra key `routeType`: 46 values in 24 GitHub pages. `defaultRoute` is plain `null`. [GH]
Section 4.14.3 shows the tab item keys.

A generator should write the typed object form every time.
A reader must accept `null` and plain values in each of these places. [GH] [SHARE] [PDI]

## 4.4 composition

The field `sys_ux_macroponent.composition` holds a JSON array. [PDI]
Each item of the array is a node. A node is one element on the page.
A node can have child nodes. The children sit under the key `overrides.composition`. [GH] [SHARE]
So the field is a tree. It is "the same tree" as the content tree in UI Builder. [VID T4s4rCz5iVw 18:35]

The tree stores the components, their property values, their styles and their event mappings. [VID QjHOqdHRybk 32:00] [VID nJF6zyjL0M0 38:00]
It also stores the `sys_id` of every component definition. [VID nJF6zyjL0M0 38:00]

A useful search follows from this. To find every page that uses a component, filter the list with "Composition contains <sys_id of the component>". [VID nJF6zyjL0M0 40:20]

### 4.4.1 Node keys

Three censuses counted the keys of a node. [GH] [SHARE] [PDI]

| Key | GitHub (884 nodes) | Share (883 nodes) | Instance dump (384 nodes) | Meaning |
|---|---|---|---|---|
| `elementId` | 884 | 883 | 384 | The id of the node. It is unique in the page. See 4.4.3. |
| `elementLabel` | 884 | 883 | 384 | The label in the content tree of UI Builder. |
| `definition` | 884 | 883 | 384 | An object `{"id","type"}`. It names what the node is. See 4.4.2. |
| `propertyValues` | 884 | 883 | 343 | An object. Each key is a property name. Each value is a typed value. |
| `eventMappings` | 884 | 883 | 262 | An array of event mappings. See 4.5. |
| `isHidden` | 880 | 883 | 240 | A typed value. When it is true, the node is hidden. See 4.4.5. |
| `slot` | 883 | 883 | 355 | `null` or the name of a slot of the parent. See 4.4.6. |
| `styles` | 884 | 883 | 241 | Style rules for the node. See 4.4.7. |
| `overrides` | 756 | 708 | 219 | `null`, `{}`, or `{"composition":[...],"layout":{...}}`. See 4.4.4. |
| `preset` | 379 | 369 | 140 | `null` or a link to a preset. See 4.4.8. |
| `isNonDestructive` | 698 | 561 | 169 | A boolean. See below. |
| `isHero` | 694 | 561 | 136 | A boolean. `false` on almost every node. `true` on the Record List Header node of a list bundle. See below. |
| `extensionPoints` | 590 | 412 | 75 | `[]` or a list on viewport nodes. See 4.14.4. The builder writes `[{"controllerDependencyMap","name","sysId"}]` (test B1-15). [TEST] |
| `items` | 590 | 410 | 71 | `[]` or the tab list on a tab viewport. See 4.14.3. |
| `conditionals` | 81 | 5 | 61 | `null`, empty, or a list of `{condition, item}` on a `CONDITIONAL` node. See 4.4.10. |
| `bundleLink` | 37 | 9 | 2 | Marks the node as a member of a bundle instance. See 4.12.3. The builder writes `{bundleInstanceId, elementType, originalElementId}` (test B1-10). [TEST] |
| `scratchPad` | 29 | 17 | 1 | Editor memory of UI Builder. See 4.4.14. |
| `repeatWith` | 14 | 20 | 5 | On a `REPEATER` node, the array to repeat over. See 4.4.9. |
| `name` | 2 | 6 | 6 | A second label on some tab content nodes. |
| `styleClass` | 0 | 0 | 5 | A typed value that gives a class name. See 4.4.7. |
| `hoistedContent` | 0 | 0 | 4 | Hoisted content. See 4.4.12. The builder writes it on the root Container of the Utility panel and of the Dock (test B1-09). [TEST] |
| `triggers` | 0 | 0 | 2 | Keyboard shortcut triggers. See 4.4.13. |

The key `triggers` also occurs on 12 nodes in the community repos. [GH]

`isNonDestructive` is `false` on every page node in the GitHub and Share files but one. [GH] [SHARE]
That node is the tab viewport `record_page_tabs_1_ckiiwfdnffoaaaabbbbddghhdamgvmbbbba` on the copied page "Record" of the UIB-Examples repo. [GH]
It is also `true` on 7 nodes in 5 instance pages. [PDI]
It is `true` on eight nodes of the "Workspace App Shell" record: four viewport nodes and four `MACROPONENT` nodes. [PDI]
Its meaning is not stated in any source. [UNSURE]
A page node may leave the key out. An imported Heading node without it rendered and opened in the editor. [TEST]

Shipped records do not always have every key. One viewport node in the "Workspace App Shell" record has 6 keys. [PDI]

Test B1-06 shows what the builder of UI Builder 30.1.12 writes for a new node. [TEST] It added all 196 toolbox entries and read the nodes back. The rules are these.

- 153 of 197 single nodes have exactly 9 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `isHidden`, `preset`, `propertyValues`, `slot` and `styles`.
- 27 nodes have 8 keys. They have no `preset` key, because the component has no preset.
- A node with a child or slot content adds `overrides`. Tabs and Contextual sidebar add `overrides`, `extensionPoints` and `items`.
- A column layout adds `overrides` and `scratchPad`. A Conditional renderer adds `conditionals`.
- No plain node has `isHero`, `isNonDestructive`, `extensionPoints` or `items`.
- The constant values are `eventMappings` = `[]`, `isHidden` = `{"type":"JSON_LITERAL","value":null}`, `slot` = `null`, `preset` = `null` and `styles` = `null`.

So the 13 keys of the older exports are not what the current builder writes. Chapter 7, section 7.3.6 has the full rules. Appendix E has the node of every component.

The builder also writes every property of the definition with its default (178 of 184 plain nodes). [TEST] A translatable property is a `TRANSLATION_LITERAL`. Its `code` is `global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>`. A JSON default that holds translatable text becomes a `MAP_CONTAINER` or a `LIST_CONTAINER`. A component whose definition has `extends` also gets the properties of the parent. [TEST]

The builder makes the `elementId` from the toolbox label. It makes the label lower case. It replaces each character that is not a letter or a digit with `_`. Then it adds `_` and a number. "Now Trigger - Create" gives `now_trigger___create_1`. [TEST]

One key is needed for a clean editor: `eventMappings` (test UIBT-102, section 4.15.2). [TEST]
`isHero` is `true` on 5 nodes in 2 GitHub pages and on 165 nodes in 78 instance rows. [GH] [PDI]
Each one is the Record List Header node of the list bundle, for example `record_list_header_1`. [GH] [PDI]
The meaning of the key is not stated in any source. [UNSURE]
A page node may leave out `isHero` too. The same holds for `extensionPoints` and `items` on a leaf node. [TEST]
The first Save in UI Builder adds `"preset": null` to a node that has no `preset` key, but only when that node was selected in the editor. [TEST] Tests UIBT-20 and UIBT-32 showed the limit on UI Builder 30.1.12. A node that was never selected stays byte for byte the same. A selected node gets its default property values and `"preset": null`. Section 4.15.2 has the details.

A later count read every node of 625 file records and 1780 instance rows. It found node keys that the table above does not have. [PDI]
No file record has these keys, except the last one. They are on instance rows.

| Key | Nodes / rows on the instance | Value |
|---|---|---|
| `responsiveStyles` | 124 / 39 | Always `null`. [PDI] |
| `renderStrategy` | 20 / 10 | `null` in the rows counted. It sits on the same two top nodes in each row: `breadcrumbs` and `ace_content_manager_1`. [PDI] Test UIBS-19 found the writer and one value. [TEST] In UI Builder 30.1.12, editor menu > **Manage performance settings** > tab **Priority** > **Make high priority** writes `"renderStrategy": "priority"` on the node. The runtime effect was not measured. A generator can leave the key out. |
| `defaultRoute` | 20 / 18 | A key on the node itself, on tab viewport nodes. [PDI] |
| `layout` | 11 / 9 | A layout on the node itself, outside `overrides`. [PDI] |
| `addonExtensionPoints` | 10 / 5 | Always `[]`, on the nodes `breadcrumbs` and `ace_content_manager_1`. [PDI] |
| `category` | 10 / 5 | Always `null`, on the same 10 nodes. [PDI] |
| `controllerDependencyMap` | 10 / 5 | Always `{}` as a key of the node itself, on the same 10 nodes. The same word is also a key inside `extensionPoints[]` and `preset` on 84 rows. [PDI] |
| `metadata` | 7 / 5 | `{"extensionPointToUse":{...},"isExtensionPoint":true}` on 7 viewport nodes of type `MACROPONENT_VIEWPORT_HEADLESS`. `extensionPointToUse` is a copy of the page collection record. It holds user names and dates, so a generator should not write it. [PDI] |
| `composition` | 1 / 1, and 1 GitHub page | Child nodes on an old `REPEATER` node. See 4.4.4. [GH] [PDI] |

One example row for most of these keys is "New IFL Policy default" (`00ab8ff9fffb72100d60ffffffffffed`). [PDI]
A generator does not write these keys. A reader must keep them when it copies a node.

The values are not always of the kind that the first table names. [GH] [SHARE] [PDI]
`isHidden` is plain `null` on 23 nodes in 6 file records and on 843 nodes in 215 instance rows.
`propertyValues` is `null` on 7 nodes in the files.
A member of `propertyValues` can be `null` or a plain value. See 4.3.6.

The most common node form in the Share files has 13 keys (351 of 883 nodes). This heading is one. [SHARE]
The smallest Share nodes have 9 keys (170 nodes). Section 4.15.1 shows that form. [SHARE]

```json
{ "elementId":"heading_1", "elementLabel":"Heading 1",
  "propertyValues":{
    "hasNoMargin":{"type":"JSON_LITERAL","value":false},
    "level":{"type":"JSON_LITERAL","value":"1"},
    "variant":{"type":"JSON_LITERAL","value":"header-primary"},
    "wontWrap":{"type":"JSON_LITERAL","value":false},
    "label":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["rest_api_1","output"]}} },
  "eventMappings":[], "slot":null,
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "overrides":null, "isHidden":{"type":"JSON_LITERAL","value":null},
  "isHero":false, "extensionPoints":[], "isNonDestructive":false, "items":[], "styles":{} }
```

### 4.4.2 definition

The key `definition` is an object with `id` and `type`. [GH]

| `definition.type` | `definition.id` | Meaning | Counts |
|---|---|---|---|
| `MACROPONENT` | The `sys_id` of a `sys_ux_macroponent` row. | A component. The row can have any component category, also `modal`. | [GH] 831, [SHARE] 844, [PDI] 324 |
| `MACROPONENT_VIEWPORT` | The `sys_id` of a `sys_ux_macroponent` row with category `viewport` or `modal`. | A viewport. A viewport is a place where another page renders. See 4.14. | [GH] 35, [SHARE] 17, [PDI] 23 |
| `MACROPONENT_VIEWPORT_HEADLESS` | The literal text `MACROPONENT_VIEWPORT_HEADLESS`. | A viewport with no visible frame of its own. | [GH] 4, [SHARE] 2, [PDI] 12 |
| `REPEATER` | The literal text `REPEATER`, or `""`. | A repeater. It renders its children once for each array item. | [GH] 14, [SHARE] 20, [PDI] 6 |
| `CONDITIONAL` | The literal text `CONDITIONAL`, `""`, `null`, or no `id` key. | A wrapper that renders an item when a condition is true. See 4.4.10. | [PDI] 19 in the dump, 69 on the instance |

No page in our GitHub and Share files has a `CONDITIONAL` node. [GH] [SHARE]
On the instance, 69 `CONDITIONAL` nodes sit in 43 macroponents. 40 of them are in 28 `category=page` rows. [PDI]
So the node is not an app shell form only. Section 4.4.10 gives the counts.

The component names behind the most used ids are in the next table. We read the names from `sys_ux_macroponent.name` on the instance. [PDI]

| `definition.id` | `name` | `category` | Scope |
|---|---|---|---|
| `d356d14b6e293a3020a244b63d278d8f` | Container | `component` | `sn_uxf_page` [PDI] |
| `1f6e0643eca7a637e36bd7833549ec9e` | Heading | `primitives` | `sn_heading` [PDI] |
| `4335ba6dca80378f7ba7a67cd6667bec` | Stylized text | `primitives` | `sn_stylized_text` [PDI] |
| `d37ce8abca89d02905fed903c8e34d8e` | Button | `primitives` | `sn_button` [PDI] |
| `07b0bb09419d26f0af681796bc548f19` | Resizable panes | `component` | `now_resizable_pane` [PDI] |
| `f552e6a932780394b6f06c14071aa115` | Dashboard | `component` | `sn_dashboard` [PDI] |
| `9c2e3b0978b3250ef3081204f151026a` | Custom | `modal` | `sn_uxf_page` [PDI] |
| `61c315e9ccb8970546c30f3e2da41a32` | Viewport Modal | `modal` | `sn_uxf_page` [PDI] |
| `b324da974cef96f2db1d484cfeda4e3e` | Tabs | `viewport` | `now_uxf_tab_set` [PDI] |
| `7e8779c3f2210eae87319409e1fefeb4` | Canvas placeholder viewport | `viewport` | `sn_canvas_chrome` [PDI] |
| `49f8386797ee87db5a39da2e3d7a39c3` | Modeless Dialog | `modeless_dialog` | `sn_modeless_dialog` [PDI] |

The Container is the most used definition. It has 331 uses in the GitHub repos and 343 in the Share files. [GH] [SHARE]
The Share notes list more ids with names taken from default labels. Those names are inferred. [SHARE]

The component records are never part of an app export. Every `definition.id` points outside the update set. [SHARE]

### 4.4.3 elementId and elementLabel

The `elementId` is the "Component ID" in UI Builder. The `elementLabel` is the "Component label". [VID jPsoEgePh_I 10:33] [VID Akpc0xarW6s 33:56]

These id patterns occur. [GH] [SHARE] [PDI]

| Pattern | Example | Where from |
|---|---|---|
| Component name, underscore, number | `heading_1`, `dropdown_1`, `viewport_1`, `dashboard_1`, `repeater_1` | UI Builder default [VID OzUPW2h_PSo 15:06] [SHARE] |
| A name that an author typed | `body_main`, `list_nav`, `modalContainerViewport`, `interaction_confirm_modal` | Author [PDI] |
| `viewport_` plus three letters | `viewport_xio`, `viewport_dbh`, `viewport_usi`, `viewport_gph` | UI Builder [PDI] |
| A long random string | `clbbkalijjhaabbggjjddfhhbbyjjjlzjia`, `cllamwiinzaabbjjuddbhhszilacpim` | UI Builder [PDI] [GH] |
| Double underscore, random string, double underscore, `column_<n>` | `__JoempPYCAENSeeddBsDeoRnjYnG__column_1` | UI Builder column layout [SHARE] |
| 32 hex characters, underscore, name | `6e4cb126c3121010f46b42583c40dd1c_Row_1` | Template layout [GH] |

Newer UI Builder fills the id from the label. [VID xKH5Yn9BLio 4:08]
When a name is taken, UI Builder adds a number, for example `agent_chat_shell_1`. [VID sU6qnKndb0o 9:36]
The editor wants snake_case with no spaces and no dashes. [VID o_B8bIiOTOU 31:41]
Shipped records break that rule: `modalContainerViewport` and `wsLayout` use mixed case. [PDI]

The id must be unique in the page. Duplicate component ids are a known fault. [VID 06CGO3sGKBI 13:03]

**Never use the id `root`.** [TEST AD2027] The platform calls the top node of every page `root`. With a part of the same name the browser code calls itself without an end. Three pages showed the header, the theme and "Loading...", and nothing else. The console was empty, all requests gave 200, and the page file was right. All three worked after one change, `root` to `page_root`. The hidden message is `Fragment generator failed for <page>: RangeError: Maximum call stack size exceeded`. Chapter 16, section 16.14.2, shows how to see such a message.

Other records and other keys refer to the `elementId`. [GH] [PDI]

- `layout.default.items[].element_id` and the same key in `overrides.layout` [GH]
- `ELEMENT_BINDING.binding.address[0]` [PDI]
- `sys_ux_app_route.parent_macroponent_composition_element_id` [PDI]
- `sys_ux_addon_event_mapping.source_element_id` [GH] [VID ktoBZ_GBg3I 50:33]
- `viewportElementId` in payloads and viewport options [PDI]
- client scripts that test `event.elementId` [VID NjvDtO5U8X0 9:34]
- the modal selector `[component-id$='<elementId>']` [GH] [SHARE]

UI Builder does not update references when someone renames an id later. [VID h81gYV03wCE 46:54] [VID 1Hcr4odti6A 36:49]

At run time, the page shows a `component-id` attribute on each element. Its value ends with the `elementId`. [VID LQ55UUudd24 12:33] [SHARE]

### 4.4.4 overrides: children and their layout

A container node holds its children in `overrides`. [GH]

```json
"overrides":{
  "composition":[ { ...child node... }, { ...child node... } ],
  "layout":{ "default":{ ... }, "version":"3.0.0" }
}
```

| Key | Meaning |
|---|---|
| `overrides.composition` | The array of child nodes. Each child has the same node shape. [GH] |
| `overrides.layout` | The layout of the children. It has the same shape as the page `layout`. See 4.7. [GH] |

`overrides` is `null` on a node with no children. [SHARE]
It is `{}` on the modal viewport node of the shipped List page. [PDI]
In the Share files, 437 nodes have `overrides.composition` and 416 have `overrides.layout`. [SHARE]
`overrides` can have `composition` and no `layout` key: 49 nodes in 26 file records and 946 nodes on the instance. [GH] [SHARE] [PDI]

A program that reads a page must walk `overrides.composition` at every depth. [GH]
The copied pages of the Cafeteria app show why. A walk of the top level finds 2 nodes on the list page. The full walk finds 4. [GH]
On the record page the numbers are 8 and 46. [GH]
A child node normally has no key named `composition` of its own. [GH]
Two records break that. An old `REPEATER` node there keeps its children in a `composition` key on the node itself, and `overrides` is `null`. [GH] [PDI]
One is the node `repeated_cards` on the 2022 page "Asset lifecycle" (`1987970ba1c3c1107f449182c2d2a15c`) of the hacktoberfest22-recipes repo. [GH]

```json
{"definition":{"id":"","type":"REPEATER"},"overrides":null, ...,
 "composition":[{"elementId":"card_base_container_1", ...}]}
```

The other is the node `removal_list_bundle` on the instance page "Home" (`f89de272ff842210fb6afffffffffff7`). [PDI]
A reader must also walk `node.composition`. A reader that walks only `overrides.composition` loses those children.
A generator must not write `node.composition`. It writes children in `overrides.composition`.
Test UIBT-32 wrote this form by hand. A flex row Container held a Heading and a grid Container. Each Container had its children in `overrides.composition` and their layout in `overrides.layout`. The page rendered as written. UI Builder showed the two Containers as Flexbox and Grid with 2 columns. An `overrides.layout` with `version` `3.0.0` worked inside a page layout with `version` `3.1.0`. [TEST]
A `CONDITIONAL` node holds nodes in a third place, `conditionals[].item`. See 4.4.10. [PDI]

The name comes from the idea that the page overrides the empty content of the component. That reading is ours. [UNSURE]

### 4.4.5 isHidden

`isHidden` is a typed value. [GH]
The visible state is `{"type":"JSON_LITERAL","value":null}`. [GH] [SHARE]
Many nodes use `{"type":"JSON_LITERAL","value":""}` for the same state. [GH] [SHARE] [PDI]
3294 of 7866 literal `isHidden` values in exported pages are `""`. The `null` form has 4348. [GH] [SHARE]
The `""` form is the main one in pages from 2022 and 2023. [GH]
`isHidden` can also be plain `null` with no typed object: 23 nodes in 6 file records. [GH] [SHARE]

Type split of `isHidden` in the Share files: `JSON_LITERAL` 731, `BINARY` 50, `CLIENT_TRANSFORM` 30, `UNARY` 29, `STATE_BINDING` 24, `CLIENT_TRANSFORM_SCRIPT` 12. [SHARE]

A simple real example hides a viewport from a state value. [PDI]

```json
"isHidden":{"type":"STATE_BINDING","binding":{"address":["hideAISpecialist"]}}
```

### 4.4.6 slot

A slot is a named place inside a parent component where child content goes.
The Input component has two named slots, `start` and `end`. [VID ak2cGXClaJ0 15:35]
A custom modal has header, body and footer areas. [VID ak2cGXClaJ0 15:35]

The key `slot` on a child node names the slot of its parent. [GH]

| `slot` value | Meaning | Count |
|---|---|---|
| `null` | The node sits in the default content of its parent. | [GH] 715, [SHARE] 780 |
| A slot name such as `"left"`, `"right"`, `"start"`, `"Main"` | The node sits in that named slot. | [GH] 169 strings, [SHARE] 103 strings |
| A tab item id such as `"cl1kali8f01683f712up7uv9s"` | The node is the content of that tab of a tab viewport. See 4.14.3. | [GH] [PDI] |

A wrong slot makes the component vanish, or the whole page. [VID T4s4rCz5iVw 20:50]
A component copied from another page keeps its old slot. Set it to `null` when the new parent has no slots. [VID T4s4rCz5iVw 31:55]

**What the builder writes for slots (test UIBS-40).** [TEST] UI Builder 30.1.12 was used by clicks on four parents with named slots: the custom Drawer, the custom Clickable Wrapper, stock Resizable panes and the stock Card base header. For each it wrote `overrides.composition` only, with `slot:"<name>"` on each child, and no `overrides.layout`. At runtime every child sat in its slot. For a default-slot parent, the Card base container, it wrote `overrides.composition` and `overrides.layout`, and the child got `slot: null`. Every node carries the key `slot`. Chapter 7, section 7.3.4, shows the table and the layout JSON. Two headings in the Card base header slots rendered with a height of 0. The cause is not known. [UNSURE]

On old pages, root nodes use `"slot":"Main"` and the page layout lists slots. [GH]
On new pages, root nodes use `"slot":null` and the page layout lists element ids. [GH]
Section 4.7 shows both layout shapes.

### 4.4.7 styles and styleClass

The key `styles` holds style rules for the node. Five shapes occur. [SHARE]

| Shape | Example | Share count |
|---|---|---|
| `null` | `"styles":null` | 308 |
| Empty object | `"styles":{}` | 240 |
| Flat CSS map | `"styles":{"width":"100%"}` | 244 |
| Wrapper with `default` | `"styles":{"default":{"margin-bottom":"var(--now-scalable-space--md)"}}` | 89 |
| Wrapper with `default` and `queries` | `"styles":{"default":{"height":"150px"},"queries":[{"queryId":"custom_ff_1","value":{"height":"auto"}}]}` | 2 |

CSS (Cascading Style Sheets) is the style language of web pages.
In the `queries` shape, `queryId` names a key of `sys_ux_macroponent.form_factors`. [SHARE] Test B1-11: on a responsive page the builder writes this shape for every component style. [TEST] A style at a 900 px breakpoint became `{"default":{},"queries":[{"queryId":"custom_ff_2","value":{"width":"300px"}}]}`. A style at the default breakpoint goes to `styles.default`. `queryId` can also be `now_medium` or `now_small`. On a page made with **Build without responsive** the node `styles` stays `null`. The style goes to the `layout.default.items[]` entry of the node.

A speaker says that the style block of a component becomes the inline `style` attribute of its host element. [VID Akpc0xarW6s 43:43]

The shapes are not equal in UI Builder. Test UIBT-41 wrote three Headings by hand on UI Builder 30.1.12. [TEST]

| Where the style is | Runtime | Stage of the editor | Styles panel |
|---|---|---|---|
| Node `styles`, flat CSS map | Styled | Not shown | Padding 0 |
| Node `styles`, wrapper with `default` | Styled | Shown | Padding 12px |
| `layout.default.items[].styles`, with node `styles` = `{}` | Styled | Shown | Padding 0 |

At runtime each host element got an inline style with the values. So the speaker's statement holds. [TEST] The editor does not read the flat CSS map. A plain Save kept the flat map. An edit in the Styles panel drops it (test UIBS-13). [TEST] The node had `"styles":{"color":"red","font-size":"20px"}`. We set Flex item **Grow** and Sizing **Width** 200 in the Styles tab and saved. The builder wrote `"styles":{"default":{"flex":"1 0 auto","width":"200px"}}`. The flat keys `color` and `font-size` were gone. So the builder rewrites the node `styles` as the wrapper with `default`, with only the keys of its own controls. On this responsive page the flex item style went to the node `styles.default`, not to `layout.default.items[].styles`. A generator should write the wrapper with `default`:

```json
"styles":{"default":{"padding":"12px","background-color":"rgb(200, 230, 255)"}}
```

**The node `styles` of a Container does not place its children.** A Container draws two elements, one inside the other. `styles` goes to the outer element. The children stand in the inner element, and that one reads only `overrides.layout.default.styles`. In test OPS-1, `gap`, `flex-wrap`, `align-items` and `justify-content` in `styles.default` did nothing. The build and the page gave no error. [TEST] So write size, padding, border and background in `styles.default`, and write `flex-direction`, `gap`, `align-items`, `justify-content`, `flex-wrap` and the grid columns in `overrides.layout.default.styles`.

The key `styleClass` is a typed value that returns a class name. [PDI]
The class names come from `sys_ux_macroponent.style_config` of the same record. [PDI]
The "Workspace App Shell" record uses it to show or hide the chat area. [PDI]

```json
"styleClass":{"type":"CLIENT_TRANSFORM","transform":{"operator":"IF",
  "operands":{"type":"LIST_CONTAINER","container":[
    { ...a UNARY NOT condition... },
    {"type":"JSON_LITERAL","value":"hide-chat-shell"},
    {"type":"JSON_LITERAL","value":"display-chat-shell"}]}}}
```

The example shortens the condition. The two class names match the two classes in `style_config` (see 4.12.5). [PDI]
In the instance dump we saw `styleClass` on 5 nodes, all in app shell records. [PDI]
A count of 1780 instance rows shows that pages use it too. [PDI]
`styleClass` is set on 121 nodes in 30 rows. 103 of those nodes are in 22 `category=page` rows. [PDI]
One example is the node `stylized_text_2` on "New IFL Policy default" (`00ab8ff9fffb72100d60ffffffffffed`). [PDI]
No GitHub or Share record has the key. [GH] [SHARE]
A layout object can carry a top key `styleClass` too. See 4.7.1. [PDI]

### 4.4.8 preset

A preset is a saved set of property values and event handlers for one component that works with one controller.
A controller is a macroponent with no user interface that holds data and logic for a page. Chapter 8 covers controllers.

A node links to a preset with this object. [GH] [PDI]

```json
"preset":{"controllerElementId":"record","disabledEventTargetIds":[],"id":"b76d5b8043432110379ea5dccbb8f297"}
```

| Key | Meaning |
|---|---|
| `id` | The `sys_id` of a `sys_ux_component_preset` row. [PDI] [GH] |
| `controllerElementId` | The `data[].elementId` of the controller on this page. [GH] [PDI] |
| `disabledEventTargetIds` | A list of target ids. It is `[]` in every file record. It has ids on 65 instance nodes in 42 rows. [GH] [SHARE] [PDI] |

A real preset with a filled list is on "Data Manager Default" (`0ccb2a084327211017b739603ab8f2c9`). [PDI]

Test UIBT-44 wrote a node with a preset by hand. [TEST] The node was a Heading with `propertyValues` = `{}` and this `preset`:

```json
"preset":{"controllerElementId":"record","disabledEventTargetIds":[],"id":"e61aa04af8f8f7b18abc73e3f61ab4e8"}
```

The id is the preset "Record title". The page had a Form controller in `data` with `elementId` `record`. The Heading showed the header value of the record. UI Builder showed "Preset used: Record title" and "Controller: Form Controller". So a node with a preset can have empty `propertyValues`. Chapter 8, sections 8.4.4 and 8.5.4, has the controller entry.

```json
{"controllerElementId":"dmOverviewController","disabledEventTargetIds":["clqmzddbxyaabbuahhyhhvzbbckddxcco"], ...}
```

The example shortens the object. Other key sets occur. [GH] [PDI]

- 39 presets in 12 GitHub records have no `disabledEventTargetIds` key. They have `controllerElementId` and `id` only. [GH]
- 9 instance presets have no `controllerElementId` key. [PDI]
- Instance presets can add `disabledConnectedControllerEventTargetIds` and `disabledHostEventTargetIds`. One example row is `00ab8ff9fffb72100d60ffffffffffed`. [PDI]
- 24 instance presets add `controllerDependencyMap`. [PDI]

On the instance, 87 presets in 29 rows name a `controllerElementId` that is not in `data` of the same row. The controller comes from the host there. [PDI]

We checked three ids on the instance. `b76d5b8043432110379ea5dccbb8f297` is the `sys_ux_component_preset` "Record viewport modal". [PDI]
`e61aa04af8f8f7b18abc73e3f61ab4e8` is "Record title". `31fdb4e14399311025f01220bfb8f2e6` is "Modeless dialog". [PDI]

A node with a preset often has `"propertyValues":{}`. The preset supplies the values. [GH]
A node can also add its own values to the preset values. The "Modal Container (Viewport)" node in "SRP Record" has a preset and 5 own property values. [PDI]

A speaker says: "Preset overrides are stored in the macroponent record you're editing." [VID QjHOqdHRybk 60:32]
A handler that comes from a preset is locked in the editor. [VID eUfMmTq0StU 26:47]
The name `disabledEventTargetIds` fits a list of preset handlers that the page turns off. No source confirms that. [UNSURE]

In the Share files, 53 nodes have a preset object. [SHARE]

### 4.4.9 Repeater nodes

A repeater node has `definition.type` `REPEATER` and a `repeatWith` typed value. [GH] [SHARE] [TEST]
`repeatWith` is a top-level key of the node. It is not a key of `propertyValues`. Written inside `propertyValues`, it imports and builds with no error, but the page shows "No content available" and UI Builder shows Data array `null` (prompt v1.0 test T3, `tests/prompt-v1/T3/A/result.md`). [TEST]
Test UIBT-33 wrote a repeater by hand with `REPEATER_ITEM_BINDING` values of category `value` and `index`. It showed "Item 0: Alpha", "Item 1: Beta" and "Item 2: Gamma". [TEST] Chapter 7, section 7.11, has the node.

```json
{"definition":{"id":"REPEATER","type":"REPEATER"},
 "elementId":"favorites_repeater","elementLabel":"Favorites Repeater",
 "eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":null},
 "overrides":{"composition":[ ...1 child... ],
   "layout":{"default":{"children":null,"items":[{"element_id":"favorite_button","styles":{}}],
      "root":null,"rules":null,
      "styles":{"align-items":"center","display":"flex","flex-direction":"column","gap":"var(--now-scalable-space--sm)"},
      "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}},
 "preset":null,"propertyValues":{},
 "repeatWith":{"type":"STATE_BINDING","binding":{"address":["favorites"]}},
 "slot":null,"styles":{}}
```

`definition.id` is `"REPEATER"` on 10 nodes and `""` on 10 nodes in the Share files. [SHARE]
In the GitHub records it is `""` on 60 nodes in 55 records and `"REPEATER"` on 20 nodes in 17 records. [GH]
Every repeater saved in 2022 and 2023 has the empty id. `"REPEATER"` appears from 2024 on. [GH] [SHARE]
A generator should write `"REPEATER"`. A reader must accept both.
`repeatWith` types seen: `STATE_BINDING`, `DATA_OUTPUT_BINDING` and `CLIENT_TRANSFORM_SCRIPT`. [SHARE]

Inside the children, `REPEATER_ITEM_BINDING` reads the current item. [GH]

```json
{"type":"REPEATER_ITEM_BINDING","binding":{"address":["name","displayValue"],"category":"value"}}
{"type":"REPEATER_ITEM_BINDING","binding":{"address":[],"category":"index"}}
```

Category `value` has 122 uses and `index` has 4 uses in the Share files. [SHARE]

A repeater can have no `repeatWith` key. A preset then supplies the array. [GH]
The copied record page of the Cafeteria app has this repeater for related lists. [GH]

```json
{"definition":{"id":"REPEATER","type":"REPEATER"},
 "elementId":"clbbkalijjhaabbggjjddfhhbbyjjjlzjia","elementLabel":"RelatedList",
 "eventMappings":[],"extensionPoints":[],"isHero":false,
 "isHidden":{"type":"JSON_LITERAL","value":null},"isNonDestructive":false,"items":[],
 "overrides":{"composition":[ ...1 child, list_related... ],"layout":null},
 "preset":{"controllerElementId":"record","disabledEventTargetIds":[],"id":"8bbec89bce311554517350ae545d6a9b"},
 "propertyValues":{},"slot":"relatedLists","styles":{}}
```

The node has 14 keys. The example shortens only the child list. [GH]

The preset is tied to the controller data entry `record`. The preset record is not part of the app. [GH]
On that page, 29 of 46 nodes have a preset of this shape. [GH]
Note `"layout":null` inside `overrides`. That form is valid too. [GH] Test UIBT-33 wrote a repeater with `overrides.layout` = `null`, and it worked. [TEST]

A repeater can stand as a grid. Test OPS-1 (4 by 3 squares) and the prompt v1.10 tests T13 and T14 (PV110-T13 and PV110-T14, 3 by 3 squares, `tests/prompt-v1.10/results-T13-T14.md`) gave the `REPEATER` node an `overrides.layout` of type `grid`. The copies stood in the grid. [TEST] The value of T13, which has no `templateId`:

```json
{"default":{"children":null,"items":[{"element_id":"square","styles":{}}],"root":null,"rules":null,
  "styles":{"grid-template-columns":"repeat(3, minmax(0, 1fr))","gap":"8px"},"type":"grid"},
 "version":"3.1.0"}
```

A script finds the pressed copy in the event. In T13 and T14 one client script served nine cards. `event.elementId` was the id of the child node (`square`), and `event.context.item.value` was the item of that copy. [TEST]

### 4.4.10 CONDITIONAL nodes

A `CONDITIONAL` node has no component of its own. It has a list `conditionals`. Each entry has a `condition` and an `item`. [PDI]
The `condition` is a typed value. The `item` is one full node. [PDI]

This real node is in the "Workspace App Shell" record. The example shortens the inner item. [PDI]

```json
{"definition":{"type":"CONDITIONAL"},
 "elementId":"wsConditionalInboxSidebar",
 "conditionals":[
   {"condition":{"type":"STATE_BINDING","binding":{"address":["preloadInbox"]}},
    "item":{"definition":{"id":"7e8779c3f2210eae87319409e1fefeb4","type":"MACROPONENT_VIEWPORT"},
            "elementId":"wsInboxSidebar",
            "elementLabel":"Workspace App Shell Viewport for Inbox",
            "isNonDestructive":true,
            "propertyValues":{ ... },
            "slot":null}}]}
```

In the GitHub and Share files, the key `conditionals` is `null` or empty on every node. [GH] [SHARE]
The instance is different. A count of 1780 rows found 69 `CONDITIONAL` nodes in 43 macroponents. [PDI]

| `category` of the row | `CONDITIONAL` nodes | Rows |
|---|---|---|
| `page` | 40 | 28 |
| `chrome` | 13 | 4 |
| `sub_page` | 12 | 7 |
| `component` | 4 | 4 |

So shipped pages and sub pages use `CONDITIONAL` nodes too. It is not an app shell form only. [PDI]
UI Builder writes them. Two facts show that. [PDI]

- The nodes have UI Builder default ids such as `conditional_1` (row `a2fa109d439412102280698f38b8f26e`).
- 46 nodes carry the editor marker `scratchPad.uib.conditional`. The marker is on the item node. See 4.4.14.

`definition.id` has four forms on the 69 nodes. [PDI]

| `definition` | Nodes |
|---|---|
| `{"id":"CONDITIONAL","type":"CONDITIONAL"}` | 33 |
| `{"id":"","type":"CONDITIONAL"}` | 20 |
| `{"type":"CONDITIONAL"}` with no `id` key | 12 |
| `{"id":null,"type":"CONDITIONAL"}` | 4 |

So the form with no `id`, as in the app shell example above, is the smaller group.
A generator that writes a `CONDITIONAL` node should write the id `"CONDITIONAL"`. A reader must accept all four forms.

This real node is on the page "KM Properties Page" (`0131097d47083210e4fe4ec4416d43e9`). The example shortens the inner item. [PDI]

```json
{"conditionals":[
   {"condition":{"type":"BINARY","operation":{
       "left":{"type":"REPEATER_ITEM_BINDING","binding":{"address":["type"],"category":"value"}},
       "operator":"EQUAL",
       "right":{"type":"JSON_LITERAL","value":"boolean"}}},
    "item":{"definition":{"id":"aad020b8b826fc5b585082458b66ea33","type":"MACROPONENT"},
            "elementId":"toggle_input","elementLabel":"Toggle Input",
            "scratchPad":{"uib":{"conditional":{"description":{"type":"JSON_LITERAL","value":null}}}},
            "slot":"toggle_type", ... }}],
 "definition":{"id":"CONDITIONAL","type":"CONDITIONAL"},
 "elementId":"conditional_renderer_toggle","elementLabel":"Conditional renderer toggle",
 "eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":null},
 "preset":null,"propertyValues":{},"slot":null,"styles":null}
```

The `CONDITIONAL` node itself has 10 keys there. It has no `overrides` key. Its child nodes are the `item` values. [PDI]
A reader must walk `conditionals[].item` as well as `overrides.composition`.

No exported app has a `CONDITIONAL` node. [GH] [SHARE] In tests, two cases are known.

- As part of a modeless dialog it works. UI Builder writes it there (test B1-08, 4.4.11). Test OPS-1 wrote the same structure by hand: a `REPEATER`, in it a `CONDITIONAL` with the condition `REPEATER_ITEM_BINDING` `["compositionId"]` `EQUAL` a literal, and in that the dialog node. The dialog opened. [TEST]
- As a plain part of a page it is not tested. A probe page of OPS-1 had one, but that page was white for another reason (4.3.5). So the probe says nothing about the node. [UNSURE]

For a plain part, a generator should use `isHidden`. It is the form that every exported page uses. [GH] [SHARE]

### 4.4.11 Overlays: modals, modeless dialogs and popovers

The content tree of UI Builder has a root named "Overlays" with Modals, Modeless dialogs and Popovers. [VID ZH2_iP08dk0 39:27]
The first figure of this chapter shows it.

In the JSON, an overlay is a root node of `composition`. [PDI] [TEST]
Test UIBT-35 wrote a custom modal as a root node that `layout.default.items` does not name. UI Builder listed it under Overlays > Modals. The runtime kept it hidden until an event opened it. [TEST] Chapter 7, section 7.14, has the node and the payload.
The page `layout` does not list it. [PDI]

The "SRP Record" page shows this. Its `composition` has 10 root nodes. [PDI]

| Root `elementId` | `definition.type` | In `layout.default.items` |
|---|---|---|
| `utility_panel_container` | `MACROPONENT` | no [PDI] |
| `confirm_modal` | `MACROPONENT` | no [PDI] |
| `modalContainerViewport` | `MACROPONENT_VIEWPORT` | no [PDI] |
| `resizable_panes` | `MACROPONENT` | yes [PDI] |
| `top_container` | `MACROPONENT` | yes [PDI] |
| `ribbon_container` | `MACROPONENT` | yes [PDI] |
| `warning_messages_container` | `MACROPONENT` | yes [PDI] |
| `interaction_confirm_modal` | `MACROPONENT` | no [PDI] |
| `reference_info_popover` | `MACROPONENT` | no [PDI] |
| `repeater_1` | `REPEATER` | yes [PDI] |

A custom modal node uses definition `9c2e3b0978b3250ef3081204f151026a`, the macroponent "Custom" with category `modal`. [PDI]

```json
{"definition":{"id":"9c2e3b0978b3250ef3081204f151026a","type":"MACROPONENT"},
 "elementId":"interaction_confirm_modal","elementLabel":"Interaction Confirm Modal",
 "eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":null},
 "overrides":{"composition":[ ...3 Container nodes... ],"layout":{ ... }},
 "preset":null,
 "propertyValues":{
   "bare":{"type":"JSON_LITERAL","value":true},
   "defer":{"type":"JSON_LITERAL","value":true},
   "disableDismiss":{"type":"JSON_LITERAL","value":false},
   "enableResizable":{"type":"JSON_LITERAL","value":false},
   "labelledby":{"type":"JSON_LITERAL","value":""},
   "resizableMaxHeight":{"type":"JSON_LITERAL","value":null},
   "resizableMaxWidth":{"type":"JSON_LITERAL","value":null},
   "resizableMinHeight":{"type":"JSON_LITERAL","value":133},
   "resizableMinWidth":{"type":"JSON_LITERAL","value":420},
   "size":{"type":"JSON_LITERAL","value":"sm"}},
 "slot":null,"styles":null}
```

Its three children are Container nodes with the ids `interaction_confirm_modal_header`, `interaction_confirm_modal_body` and `interaction_confirm_modal_footer`. [PDI]
All three have `"slot":null`. The `overrides.layout` of the modal lists the three ids in order. [PDI]

The default label of a new modal is "Custom 1", "Custom 3" and so on. Its default id is `custom_<n>`. [SHARE] [VID 3LUiJsKmdd0 7:04]

A page opens a custom modal with an event. The payload names the modal by a selector on the id. [GH] [SHARE]

```json
{"type":"JSON_LITERAL","value":{"bare":true,"displayOptions":null,
  "modalId":"[component-id$='custom_3']","showModal":true,
  "viewportElementId":null,"viewportFields":null,"viewportRoute":null}}
```

A popover uses the same selector form: `[component-id$='reference_info_popover']`. [GH]
Deleting a modal leaves handlers that point at nothing. [VID Y8gfGxmj-zM 94:00]

A modeless dialog comes in as a bundle. See 4.12.3. [PDI]
Test UIBW-11 added a modeless dialog to a Standard record page. [TEST] The builder wrote the same structure as on a plain page: a root `REPEATER` node `repeater_1` as the last root node of `composition`, and `{"element_id":"repeater_1","styles":{}}` as the last item of `layout.default.items`. It did not put the node into the tabs or into `resizable_panes`. Chapter 7, section 7.14.8, has the detail.

Test B1-08 added all 8 overlay kinds in UI Builder 30.1.12. [TEST] The record has no overlay field. Each overlay is a root node of `composition`. The page `layout` does not name the modals and the popover. The modeless dialog differs. Its root is a `REPEATER` node that the page `layout` does name. Under it sit a `CONDITIONAL` node and the dialog node, and `data` gets a `CONTROLLER` entry. A handler names a modal or a popover with the selector form `[component-id$='<elementId>']`. Chapter 7, section 7.14.8, has the node of each kind.

### 4.4.12 hoistedContent

Two shapes of the key `hoistedContent` occur. [PDI]

On the app shell, the utility panel element is the target: [PDI]

```json
"hoistedContent":{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_TARGET"}
```

On the "SRP Record" page, a Container node is the source: [PDI]

```json
"hoistedContent":{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}
```

The source node has the id `utility_panel_container` and the label "Utility panel container". [PDI]
The two objects share the `id` `utilityPanel`. [PDI]
So a page gives content, and the app shell shows it in its utility panel. That reading fits the names and the "Utility panel" root in the content tree. [PDI] [UNSURE]
The source node is a root node that the page layout does not list. [PDI]

Test B1-09 saw the builder write both source values. [TEST] The tester added one component under the root "Utility panel" and one under the root "Dock". The builder wrote two root Container nodes:

```json
"hoistedContent":{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}
"hoistedContent":{"id":"zoneThreeHoistTarget","position":"windowManager","type":"INJECTION_POINT_SOURCE"}
```

The first is on the node `utility_panel_container`. The second is on the node `dock_container`. Neither node is in `layout.default.items`. The component sits in `overrides.composition` of the Container. The builder also writes `__hasUtilityPanel` = `{"type":"JSON_LITERAL","value":true}` to `sys_ux_screen.macroponent_config`. It writes no such key for the dock. The test did not check the runtime view. Chapter 7, section 7.5.1, has the details.

### 4.4.13 triggers

A node can have a list `triggers`. [PDI] [GH]

```json
"triggers":[{"id":"dd9c2e57a1c3010acbf1e113805ca3f6","type":"SHORTCUT"}]
```

The id is a `sys_ux_keyboard_shortcut_definition` row named "Go to Record Tab" in scope `now_uxf_tab_set`. [PDI]
The node is the tab viewport `record_page_tabs`. [PDI]
The same id occurs in a community repo page. [GH]
The copied record page of the Cafeteria app has it too, on the same tab viewport. [GH]
`SHORTCUT` is the only trigger type seen. [PDI] [GH]

Four tables hold keyboard shortcuts. All four are in the package "UX Keyboard Shortcut". [PDI]

| Table | Rows | What one row is |
|---|---|---|
| `sys_ux_keyboard_shortcut_definition` | 62, before test OPS-1 | An action that a component can run from a shortcut. A node `triggers[].id` names this row. [PDI] |
| `sys_ux_keyboard_shortcut` | 61, before test OPS-1 | The keys that start one definition. [PDI] |
| `sys_ux_keyboard_shortcut_applicability` | 1 | A link from one shortcut to one definition. [PDI] |
| `sys_ux_keyboard_shortcut_deny_list` | 24 | A key combination that is on the deny list, for example `CTRL/CMD + TAB`. Fields: `name`, `shortcut`, `description`, `active`. [PDI] |

Fields of `sys_ux_keyboard_shortcut_definition`: [PDI]

| Field | Type | Meaning | Value on "Go to Record Tab" |
|---|---|---|---|
| `name` | translated_field, mandatory | The name of the definition. | `Go to Record Tab` |
| `action_key` | string(100), mandatory | The action to start. The component code registers it. | `ACTIVE_RECORD_PAGE_TAB_FOCUSED` |
| `action_payload` | json | A JSON object that the action gets. The help text says it does not support data binding. | empty |
| `component` | reference to `sys_ux_macroponent`, mandatory | The component that registers the shortcut and handles the action. | `b324da974cef96f2db1d484cfeda4e3e` (Tabs) |

Other rows show the same pattern. The definition "Toggle the List Split View" has `action_key` `OPEN_LIST_SPLIT_VIEW` and `action_payload` `{ "context": "hotkey" }`. [PDI]

Fields of `sys_ux_keyboard_shortcut`: [PDI]

| Field | Type | Meaning |
|---|---|---|
| `name`, `label` | translated_field, mandatory | The name and the label of the shortcut. |
| `description` | translated_text | A longer text. |
| `definition` | reference to `sys_ux_keyboard_shortcut_definition`, mandatory | The action that the keys start. |
| `shortcut` | json, mandatory | The keys for each operating system, for example `{"mac":{"shiftKey":true,"altKey":true,"metaKey":false,"key":"G"}, ...}`. |
| `type` | choice, default `global` | `global` or `page_level`. |
| `category` | choice, default `general` | `general`, `global_navigation`, `page_navigation` or `page_actions`. |
| `order` | integer, mandatory, default `0` | The highest value wins when two shortcuts use the same keys. |
| `active` | boolean, default `true` | Turns the shortcut on or off. |

Fields of `sys_ux_keyboard_shortcut_applicability`: `keyboard_shortcut`, `keyboard_shortcut_definition` and `label`. The one row is "Go to Contextual Sidebar". [PDI]

So two links join a page to a shortcut. [PDI]

- A node names a definition in `triggers`. The definition names the component in `component`. In our example, both are the Tabs viewport.
- The field `sys_ux_macroponent.keyboard_shortcuts` is the second link. Its help text says the keys are shortcut `sys_id` values and the values are arrays of event objects.

**A shortcut of one page.** No stock macroponent fills `keyboard_shortcuts`. [PDI] Test OPS-1 filled it on two pages of the game, and the keys worked in Chrome on a Mac: Alt+P stops the clock, Alt+1 closes a change, Alt+2 adds a step. [TEST] It needs three things:

1. A `sys_ux_keyboard_shortcut_definition` row. `component` and `action_key` are mandatory, but this kind of shortcut does not use them. The game names the stock Button.
2. A `sys_ux_keyboard_shortcut` row with `type` = `page_level`, `category` = `page_actions` and `order` = `0`.
3. The `sys_id` of the shortcut row as a key in `keyboard_shortcuts` of the page. Its value is a list of targets. They have the shape of 4.5.2, with no mapping wrapper, as in `internal_event_mappings`.

The `shortcut` of Alt+P: [TEST]

```json
{"mac":{"shiftKey":false,"altKey":true,"metaKey":false,"key":"P"},
 "windows":{"shiftKey":false,"altKey":true,"ctrlKey":false,"key":"P"}}
```

`keyboard_shortcuts` of one page of the game, as the row on the instance has it. The first shortcut runs a client script. The second sends an event of the page. Both kinds worked. [TEST]

```json
{"7102d3428919ba51fe7833a826c90e27":[
   {"type":"CLIENT_SCRIPT","targetId":"page_shortcut_1_1",
    "clientScript":{"sysId":"cc7c509338f137891a2c19b9b8f2f155","payload":{"type":"JSON_LITERAL","value":{}}},
    "event":null,"operation":null,"broker":null,"declarativeAction":null,"conditional":null}],
 "63d0df6c472094eb3419cb91f8f7b616":[
   {"type":"EVENT","targetId":"page_shortcut_2_1",
    "event":{"apiName":"x_906694_opsfloor.OPSFLOOR_SHIFT#CHOICE","sysId":"77bf549c75f7604ff02d3a1878ebba27",
             "payload":{"type":"JSON_LITERAL","value":{"choice":"close"}}},
    "clientScript":null,"operation":null,"broker":null,"declarativeAction":null,"conditional":null}]}
```

What the test showed: [TEST]

- **A client script that only this field names does not run.** It is not in the page code that the browser gets. The page takes the key and gets an event `PAGE_LEVEL_SHORTCUT_<sys_id of the shortcut>`. Then nothing happens, and no error shows. Use a script that a component event or a page event of the same page also names, or send an event that the page handles.
- The keys work only on a page that names the shortcut. On another page of the game Alt+P did nothing, and a field still got the letter.
- The entry shows in the shortcut help of every page, also where it does nothing.
- The keys need Alt, Ctrl or Cmd. The rule on the table and the browser code both ask for one.

To remove a shortcut, first empty the field of the page, then delete the shortcut row, then the definition row. Windows, a held key and a user who is not an admin were not tested. [UNSURE]

A generator should write `{}` in `keyboard_shortcuts` when the page has no shortcut of its own. It should write `triggers` only when it copies a platform node that has it. [PDI] [GH]
Chapter 11 covers how a user sees and changes shortcuts.

### 4.4.14 scratchPad

`scratchPad` holds editor memory of UI Builder. Three forms occur. [GH] [SHARE] [PDI]

A column of the column layout: [GH] [SHARE]

```json
{"uib":{"layout":{"column":{"columnNumber":0,"id":"default","styleConfig":{"external":{},"internal":{}}},"type":"column"},"version":"1.0.0"}}
```

A column section with its breakpoints: [SHARE]

```json
{"uib":{"layout":{"columnSection":{
   "breakpoints":[{"behavior":"stack","max-width":640,
      "styles":{"grid-template-columns":"1fr","height":"fit-content","max-height":"max-content","min-height":"min-content"}}],
   "children":[{"columnNumber":1,"unit":"%","width":50},{"columnNumber":2,"unit":"%","width":50}],
   "id":"UIB_COLUMN_SECTION_SINGLE_COLUMN_SECTION",
   "styleConfig":{"external":{},"internal":{}}},
  "type":"columnSection"},"version":"1.0.0"}}
```

A marker on the repeater of a modeless dialog: `{"uib":{"type":"modeless"}}`. [PDI]

A count of 1780 instance rows found more forms. No file record has them. [PDI]

| Form | Nodes / rows | Example |
|---|---|---|
| `{"uib":{"conditional":{...},"version":"1.0.0"}}` | 28 / 12 | Row `97bec1503369e2507207ff889d5c7bfc`. [PDI] |
| `{"uib":{"conditional":{...}}}` with no `version` | 18 / 10 | `{"uib":{"conditional":{"description":{"type":"JSON_LITERAL","value":null}}}}` on "KM Properties Page". [PDI] |
| `{"uib":{"hideDelete":...,"version":...}}` | 14 / 2 | Row `c48dc586ffc5b2502fdcffffffffffd8`. [PDI] |
| `{"uib":{"hideAddButtons":...,"hideDelete":...,"version":...}}` | 2 / 2 | The same row. [PDI] |
| `{"simpleMode":...}` with no `uib` key | 4 / 4 | The same row. [PDI] |

The `conditional` form marks the item of a `CONDITIONAL` node. See 4.4.10. [PDI]
Read-only case UIBT-135 read the values of the last three forms. Every value is `true`. [PDI] `hideDelete` is on 14 nodes of the pages "Record" (`c48dc586ffc5b2502fdcffffffffffd8`) and "New record" (`f914bc22ff6532103cecffffffffff84`). `hideAddButtons` is on the Contextual sidebar viewport of those two pages. `simpleMode` is on 4 nodes, in the pages "List", "Simple list default", "Record" and "New record". [PDI] The code of UI Builder names the pages List, Record and New record as one constant list. So these are the platform's own pages. [PDI] What the editor does with the three flags was not seen. [UNSURE]

The runtime does not need `scratchPad` (test UIBT-102). [TEST] The test wrote a column section two times: one page with the key and one page without it. Both pages showed the same two columns of 50 %. The widths come from `grid-template-columns` in `overrides.layout`. [TEST]
So `scratchPad` is editor memory only. Without it, UI Builder shows the section as a plain Container with grid settings and raw column labels. With it, UI Builder shows the column controls. [TEST]
The builder writes `scratchPad` on column layouts only. A Flexbox Container and a Grid Container have none (test B1-06). [TEST]
The test covered the two column forms. It did not cover the other forms of this section. [UNSURE]

## 4.5 Event mappings and targets

An event mapping joins one source event to a list of handlers. The JSON calls each handler a target. [GH]
Event mappings sit in three places of the record. [GH] [PDI]

| Place | Source of the event | Shape |
|---|---|---|
| `composition[].eventMappings` | The component of that node. | An array of mapping objects. |
| `data[].eventMappings` | The data resource of that entry. | An array of mapping objects. |
| `internal_event_mappings` | The page itself. | An object. Each key is an event name. Each value is an array of targets with no mapping wrapper. See 4.10. |

![Three sources of events and three kinds of target.](../diagrams/ch04-events.svg)

![The Events tab of the page (Body) in UI Builder. Each block is one key of internal_event_mappings.](../images/07-page-event-mappings.jpg)

### 4.5.1 The mapping object

A mapping has 8 keys in every Share page. [SHARE]
GitHub pages that UI Builder saved also hold shorter forms. [GH]

| Mapping key set | GitHub | Share |
|---|---|---|
| All 8 keys | 2116 mappings in 327 records | 343 mappings in 36 records |
| 7 keys, no `sourceEventCorrelationId` | 167 mappings in 64 records | 0 |
| 3 keys: `eventMappingId`, `sourceEventApiName`, `targets` | 115 mappings in 23 records | 0 |

The 7-key form is on older pages, for example a 2023 page of the 911 Dispatcher Workspace repo. [GH]
The 3-key form is on controller entries in `data` of pages copied from a record page template. [GH]
One example is the mapping `srp_on_load_notification` on "Contact Record Page" (`a05d7fa3830f42107d786970ceaad303`). [GH]
A generator writes all 8 keys. A reader must accept the shorter forms.

```json
{"eventMappingId":"clltccwhhahaaccluddeehhwaajcggqfftii",
 "isConfiguration":false,
 "offRowStorageId":null,
 "sourceEventApiName":"now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED",
 "sourceEventCorrelationId":null,
 "sourceEventDefinition":{"apiName":"now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED","id":null,"type":"UXEVENT"},
 "sourceEventSysId":null,
 "targets":[ ... ]}
```

| Key | Meaning | Values seen |
|---|---|---|
| `eventMappingId` | An id for the mapping. It is a free string. | Random lowercase strings that start with `c` (326), mixed-case letters (80), readable names such as `srp_on_load_notification` (25) [SHARE] |
| `sourceEventApiName` | The API name of the source event. | `sn_button.NOW_BUTTON#CLICKED` [GH]. `null` on 20 mappings in 5 GitHub pages; `sourceEventDefinition.apiName` is `null` there too [GH] |
| `sourceEventDefinition` | The same event again as an object `{apiName, id, type}`. | `id` is `null` and `type` is `UXEVENT` in every example [GH] [SHARE] [PDI] |
| `sourceEventSysId` | The `sys_id` of the source `sys_ux_event`. | `null` on every UI Builder page [GH] [SHARE]. Set on 4 mappings of "Portal App Shell", which have no API name [PDI] |
| `sourceEventCorrelationId` | Not explained by any source. | `null` everywhere [GH] [SHARE] [UNSURE] |
| `isConfiguration` | Not explained by any source. | `false` everywhere in the files [GH] [SHARE]. `true` on 1 instance mapping [PDI] [UNSURE] |
| `offRowStorageId` | Not explained by any source. | `null` everywhere [GH] [SHARE] [UNSURE] |
| `stopPropagation` | Not explained by any source. No file record has the key. Test UIBT-134 found no effect: the handler ran for `null`, `true` and `false`. A mapping on a parent node does not get the event of a child in any case. | 165 mappings in 55 instance rows: `null` on 155, a boolean on 10 [PDI] [TEST] [UNSURE] |
| `targets` | The list of handlers. They run in list order in the one case a source describes. | See 4.5.2 [SHARE] |

One row with a boolean `stopPropagation` is "Attach and share article" (`19b60abe438f8290041904836ab8f25a`). [PDI]
One mapping with a `null` API name is `13bb8fc97313101036fe41244ef6a751` on the page "Record" of the hacktoberfest22-recipes repo. [GH]

Older shipped records have a shorter mapping too. The "Workspace App Shell" record has mappings with 4 keys only. [PDI]
Copies of record page templates in apps have the short form as well, as the table above shows. [GH]

```json
{"eventMappingId":"selectedContentChanged",
 "sourceEventApiName":"sn_canvas_core.MAIN_SELECTED_CONTENT_CHANGED",
 "sourceEventSysId":null,
 "targets":[{"broker":null,"clientScript":{"sysId":"cde6a86343851610db435014cfb8f213"},
   "declarativeAction":null,"event":null,"operation":null,
   "targetId":"ckmaamvikuaaaaaameaechhqiieejjddrhhldf","type":"CLIENT_SCRIPT"}]}
```

Source event names follow the form `<namespace>.<COMPONENT>#<EVENT>`. [GH]
The most used source events are these. [GH] [SHARE]

| Source event | GitHub | Share |
|---|---|---|
| `sn_button.NOW_BUTTON#CLICKED` | 50 | 52 |
| `sn_button.NOW_BUTTON_ICONIC#CLICKED` | | 38 |
| `sn_uxf.DATA_FETCH_SUCCEEDED` (data) | 34 | 37 |
| `sn_uxf.DATA_OP_SUCCEEDED` (data) | 19 | 20 |
| `now_resizable_pane.NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED` | 17 | 7 |
| `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED` | 17 | 7 |
| `sn_now_record_form.CTRL_RECORD#FORM_LOADING_STATE_CHANGED` | 12 | |
| `sn_input.NOW_INPUT#VALUE_SET` | 10 | 8 |
| `sn_input.NOW_INPUT#INPUT` | | 11 |
| `sn_card.NOW_CARD#CLICKED` | 8 | |
| `sn_uxf_page.CANVAS_MODAL#CLOSED` | 8 | 6 |
| `sn_toggle.NOW_TOGGLE#CHECKED_SET` | | 6 |
| `sn_dropdown.NOW_DROPDOWN#ITEM_CLICKED` | 3 | |

The Share files hold 80 different source event names. [SHARE]

### 4.5.2 The target object

Most targets have the same 8 keys: 3395 of 5214 targets in the files. [GH] [SHARE]
The 8 keys are the first 8 rows of the table. Only one of the handler keys has a value. [GH] [SHARE]
Older targets lack `conditional` (533 targets in GitHub pages). [GH]
Some targets add `clientTransformScript`, `clientTransformScriptUxValue` or `bundleLinks`. [GH] [SHARE]
Test B1-07: a target that UI Builder 30.1.12 writes has 10 keys. [TEST] They are the 8 keys, `clientTransformScript` and `interaction`. A target in `sys_ux_screen.event_mappings` has another set of 10 keys: `clientTransformScriptUxValue` takes the place of `interaction`. An `INTERACTION` target has 9 keys, because it has no `broker` key.

| Key | Meaning |
|---|---|
| `type` | `CLIENT_SCRIPT`, `EVENT` or `DATABROKER_OP`. It says which handler key has the value. [GH] The instance also has `INTERACTION`. See below. [PDI] |
| `targetId` | An id for the target. It is a free string. [SHARE] |
| `clientScript` | Set when `type` is `CLIENT_SCRIPT`. [GH] |
| `event` | Set when `type` is `EVENT`. [GH] |
| `operation` | Set when `type` is `DATABROKER_OP`. [GH] |
| `broker` | `null` in every target. [GH] [SHARE] [PDI] |
| `declarativeAction` | `null` in every target. [GH] [SHARE] [PDI] |
| `conditional` | `null` or a typed value. The target runs only when the value is true. [GH] [SHARE] The builder writes `null` for "Always". For "Conditionally" with the typed text `true` it wrote `{"type":"JSON_LITERAL","value":"true"}`, a string (test B1-07). [TEST] |
| `clientTransformScript` | Optional. A second copy of an inline payload script, or `""`. See below. [SHARE] It is `null` on 40 instance targets. [PDI] The builder always writes it: `""` in form mode and `javascript(<script>)` in script mode (tests B1-07 and B1-13). [TEST] |
| `bundleLinks` | Optional. Marks the target as part of a bundle instance. See 4.12.3. [GH] [SHARE] |
| `clientTransformScriptUxValue` | Optional. Always `null`. It is on 91 targets in `sys_ux_screen.event_mappings` (68 GitHub, 23 Share) and on 39 instance macroponent targets. [GH] [SHARE] [PDI] |
| `interaction` | Optional. Set when `type` is `INTERACTION`. `null` on 110 other instance targets. No file record has the key. [PDI] The builder writes the key on every target (test B1-07). [TEST] |
| `sysId` | Optional. A string on 40 instance targets in 21 rows. No file record has the key. [PDI] [UNSURE] |

Old targets leave out `conditional`. [PDI]

The target type `INTERACTION` has 8 uses in 5 instance rows. [PDI]
One row is "List actions" (`1ab0d265fff003107410ffffffffffc9`). The example shortens the input values. [PDI]

```json
"interaction":{"controllerDependencyMap":{"list":"list_controller"},"inputValues":{ ... }}
```

Test B1-07 found the editor step. [TEST] The builder writes an `INTERACTION` target when the author picks a UI interaction in the handler list. A UI interaction is a row of `sys_ui_interaction`. The builder wrote `"interaction":{"controllerDependencyMap":{},"inputValues":{"type":"JSON_LITERAL","value":{}},"sysId":"<sys_ui_interaction sys_id>"}`. The test did not run the target. Test UIBT-204 ran two such targets. [TEST] The runtime loads the interaction by `interaction.sysId` from an "interaction response registry". For one test interaction the load failed with three console errors, and nothing happened. For the shipped "DEMO Create new record" there was no error, and the click called `POST /api/now/uxf/databroker/exec`. Nothing visible opened on that page. In both cases the next target of the same mapping still ran. What a working interaction shows was not seen, so a generator should not write it. [UNSURE] Chapter 6, section 6.11.13, lists every handler with its target.

Counts of `type`: [GH] [SHARE] [PDI]

| `type` | GitHub | Share (nodes + data) | Instance dump |
|---|---|---|---|
| `CLIENT_SCRIPT` | 167 | 94 + 54 | 140 |
| `EVENT` | 159 | 226 + 71 | 111 |
| `DATABROKER_OP` | 148 | 70 + 13 | 24 |

#### CLIENT_SCRIPT target

```json
{"broker":null,
 "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"b313e2239735311055cbb8d0f053af28"},
 "conditional":null,"declarativeAction":null,"event":null,"operation":null,
 "targetId":"clntffddiitwaaccfcddbbzhhzvzkmiy","type":"CLIENT_SCRIPT"}
```

`clientScript.sysId` is the `sys_id` of a `sys_ux_client_script` row. [GH]
Older rows hold `{"sysId": ...}` only. Newer rows add `payload`. [GH] [SHARE]
In the Share files, 75 targets have the short form and 19 have the form with `payload`. [SHARE]

#### EVENT target

```json
{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
 "event":{"apiName":"sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
          "payload":{"type":"JSON_LITERAL","value":{"propName":"startSelection","value":null}},
          "sysId":"32408b42ff7a10109046e490703bf176"},
 "operation":null,"targetId":"clnnhuqbbfaabbarddbhhotddkoweeqcc","type":"EVENT"}
```

| `event` key | Meaning |
|---|---|
| `apiName` | The API name of the event to send. [GH] |
| `sysId` | The `sys_id` of the `sys_ux_event` row. It is `null` on 8 targets that have an API name. [SHARE] The key is absent on 121 targets in 42 file records. [GH] [SHARE] |
| `payload` | A typed value. It is the payload of the event. [GH] It is the plain object `{}` on 39 targets in 38 file records. [GH] [SHARE] |

A real event with no `sysId` key and a plain `{}` payload is in the Share app "Domain Hierarchy View in Workspace". [SHARE]

```json
"event":{"apiName":"sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS","payload":{}}
```

A generator writes `sysId` and a typed payload. A reader must accept both short forms.

This example is the stored form of "Update client state parameter". [GH]
The event `32408b42ff7a10109046e490703bf176` is a `sys_ux_event` row in scope `sn_uxf`. Its `event_name` is `MACROPONENT_STATE_UPDATE_REQUESTED`. Its `label` is "Set client state parameter". [PDI]
The GitHub note, the official docs and the videos call the handler "Update client state parameter". The instance label differs. [GH] [DOC] [VID 2EV9klT590g 45:55]

The payload of that event takes three forms. [SHARE] All three work in a hand-made page (test UIBT-24). [TEST]

1. A literal: `{"type":"JSON_LITERAL","value":{"propName":"codeSearchInProgress","value":true}}`. 85 uses. [SHARE]
2. A map with bindings: `{"type":"MAP_CONTAINER","container":{"propName":{...},"value":{...}}}`. 67 uses. [SHARE]
3. A script: `{"type":"CLIENT_TRANSFORM_SCRIPT","script":{...}}`. 69 uses. [SHARE]

A real map form sets the state `baseDashboard` from a data output. [PDI]

```json
"payload":{"type":"MAP_CONTAINER","container":{
   "propName":{"type":"JSON_LITERAL","value":"baseDashboard"},
   "value":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["get_base_dashboard","result","base_dashboard","value"]}}}}
```

With the script form, the target has the same code a second time in many real pages. The copy is in `clientTransformScript`. It is wrapped as `javascript(...)`. [SHARE] [PDI]
The copy is not required. Test UIBT-24 sent a script payload and no `clientTransformScript` key at all. The handler ran. UI Builder opened it in Script mode with the code. [TEST] Real rows for the event `MACROPONENT_TRACK_USAGE_REQUESTED` have no such key either. [PDI] We did not test what a Save does to this target.

```json
"clientTransformScript":"javascript(/**\n* @param {params} params ... function evaluateEvent({api, event}) {...})"
```

The function is named `evaluateEvent` and returns `{propName, value}`. [SHARE]
When a target has no script, newer files write `"clientTransformScript":""`. [SHARE]
A speaker confirms that an inline script on this handler lives with the handler. Deleting the handler deletes the script. [VID 2EV9klT590g 45:55]

Platform events that pages target, with their `sys_id`: [SHARE]

| `event.apiName` | `event.sysId` | Uses in Share files |
|---|---|---|
| `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | `32408b42ff7a10109046e490703bf176` | 221 |
| `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` | `0404f68486f1baab1dc7ef2a27a3de50` | 14 |
| `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS` | `49fe7d575f983bb3f8eea3fa8d40694c` (3 uses) or `null` (5 uses) | 8 |
| `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` | `f8988b50c3602110ebed34897940dd57` | 3 |
| `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS`, `sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` | `null` | 3 |
| `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | `66375ab240edff20524ba9b56584fad0` | seen in a shipped page [PDI] |

`sys_ux_screen.event_mappings` targets three more platform events. [SHARE]

| `event.apiName` | `event.sysId` | Uses |
|---|---|---|
| `sn_canvas_core.NAV_ITEM_SELECTED` | `8b82bf18e5276c8e423b6e4e0889b463` | 42 screens |
| `sn_canvas_core.MODAL_SELECTED` | `882eed4091382d3a41f1bb3f382ae089` | 22 screens |
| `sn_canvas_core.CONTENT_UPDATED` | `75f3815fb0d9c38bb6df1626a0f284c4` | 3 screens |

The instance gives the `sys_ux_event.label` of these ids. [PDI]

| `event.sysId` | `sys_ux_event.event_name` | `sys_ux_event.label` |
|---|---|---|
| `32408b42ff7a10109046e490703bf176` | `MACROPONENT_STATE_UPDATE_REQUESTED` | Set client state parameter |
| `0404f68486f1baab1dc7ef2a27a3de50` | `NOW_UXF_PAGE#SET_LOADING_STATE` | Set loading state |
| `49fe7d575f983bb3f8eea3fa8d40694c` | `NOW_UXF_PAGE#ADD_NOTIFICATIONS` | Add alert notifications |
| `1ec283e2d558a88b2ffcb09147b04e70` | `NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` | Remove alert notifications |
| `e1270f814da9399ec7c51a2cf36ecfa8` | `NOW_UXF_PAGE#CLEAR_NOTIFICATIONS` | Clear alert notifications |
| `f8988b50c3602110ebed34897940dd57` | `MACROPONENT_POPOVER_OPEN_REQUESTED` | Open popover |
| `66375ab240edff20524ba9b56584fad0` | `MACROPONENT_TRACK_USAGE_REQUESTED` | Add event tracking |
| `8b82bf18e5276c8e423b6e4e0889b463` | `NAV_ITEM_SELECTED` | Open page or URL |
| `882eed4091382d3a41f1bb3f382ae089` | `MODAL_SELECTED` | Open or close modal dialog |
| `75f3815fb0d9c38bb6df1626a0f284c4` | `CONTENT_UPDATED` | Add parameters to URL |

So the Share files write `null` for REMOVE_NOTIFICATIONS and CLEAR_NOTIFICATIONS, although both rows exist on the instance. [SHARE] [PDI]

Test UIBT-101 checked `event.sysId` = `null`. [TEST]

- At runtime `null` works. The test proved it for two events: set client state parameter and add alert notifications.
- The runtime follows `event.apiName`. With a wrong `sysId` it still ran the event that `apiName` names.
- The Events tab of UI Builder names the handler by `sysId` when one is there. With the wrong `sysId` it showed "Open page or URL".
- UI Builder reports one error issue for each `EVENT` target with `sysId` = `null`. The text is "Your macroponent is referencing a sys_ux_event record with ID null, that no longer exists in this instance."
- A Save keeps the `null`. It does not fill the id.

Test UIBT-204 checked `null` for ten more platform events. [TEST] Each worked at runtime with `"sysId": null`, with no console error:

- `sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` and `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS`;
- `sn_uxf.MACROPONENT_FOCUS_ELEMENT_REQUESTED` (payload `{"elementId":"b_add"}`; the focus moved);
- `sn_uxf.SEISMIC_ARIA_LIVE_REGION_UPDATE_REQUESTED` (the message went into a live region);
- `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED` (the sub page showed in the viewport);
- the relay `MODAL_SELECTED_RELAY_<page sys_id>`, and the screen target `sn_canvas_core.MODAL_SELECTED`, both with `null` (the modal opened and closed);
- `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` (on and off);
- `sn_canvas_core.CONTENT_UPDATED` (the URL got `/params/word/null1`);
- `sn_canvas_core.NAV_ITEM_SELECTED` (the page `p2` opened).

With test UIBT-101 that makes 12 events with no failure. So `null` works at runtime for the events a generator uses. [TEST] Not every event of the instance was tried. UI Builder still shows one error issue for each page-level `null` target: 12 targets gave 12 errors. A `null` in `sys_ux_screen.event_mappings` gives no error. A relay target with `sysId` `null` shows "This handler is not valid" in the Events tab. [TEST] So a generator should still write the real `sysId`.

The payload `{"items":[{"id":"<alert id>"}]}` on "Remove alert notifications" removes the alert with that id (test UIBT-204). [TEST] A direct `EVENT` target to `sn_canvas_core.CONTENT_UPDATED` or `sn_canvas_core.NAV_ITEM_SELECTED` on the page works too. The builder writes these handlers as relay events. [TEST]

The ids `eventMappingId` and `targetId` are free texts. Short ids such as `m3` and `t4` worked at runtime, in the editor and through a Save. [TEST] Test UIBT-204 repeated ids inside one node. [TEST] Two mappings with one `eventMappingId` both run. Two targets with one `targetId` both run. A Save keeps all of them. The Events tab shows only the first of two mappings with one id, but shows both targets with one id. Editing one of them in the editor was not tried. [UNSURE]

A page also targets its own relay events. Section 4.11 explains them.

#### DATABROKER_OP target

```json
{"broker":null,"clientScript":null,"clientTransformScript":"","conditional":null,
 "declarativeAction":null,"event":null,
 "operation":{"dataBrokerId":"2f217af2c3ae6e100c8e9d777d01316e",
   "operationName":"EXECUTE",
   "parentResourceId":"switch_app_scope",
   "payload":{"type":"MAP_CONTAINER","container":{
      "appSysId":{"type":"REPEATER_ITEM_BINDING","binding":{"address":["_row_data","uniqueValue"],"category":"value"}}}}},
 "targetId":"eehhhggtbeehhjVBUkWeeddKAPzDhwFfFq","type":"DATABROKER_OP"}
```

| `operation` key | Meaning |
|---|---|
| `parentResourceId` | The `data[].elementId` of the data resource on this page. [GH] [SHARE] |
| `dataBrokerId` | The `definition.id` of that data resource. For a controller it is the `sys_ux_controller` `sys_id`. [GH] [SHARE] |
| `operationName` | The operation to call. [GH] |
| `payload` | A typed value with the inputs of the operation. [GH] |

Operation names seen: [GH] [SHARE] [PDI]

| `operationName` | Used on | Counts |
|---|---|---|
| `REFRESH` | Any data resource. | [GH] 29, [SHARE] 29, [PDI] 21 in `sn_sow*` pages |
| `EXECUTE` | Data resources that run on demand, such as Update Record. | [GH] 8, [SHARE] 12 |
| `SAVE` | The Glide Form data resource `dc6e87a5232200100e4bc50947bf654b`. Payload `{}`. | [GH] 11, [SHARE] 12 |
| `SET_MANDATORY` | Glide Form. Payload `{"fieldName":"comments","mandatory":true}`. | [GH] 6, [SHARE] 7 |
| `ADD_WARNING_MESSAGE` | Glide Form. Payload `{"message":"Settings Updated"}`. | [GH] 1, [SHARE] 1 |
| `SET_VALUE` | Glide Form or a controller. | [SHARE] 1, [PDI] |
| `SUBSCRIBE`, `UNSUBSCRIBE` | The record watcher data resource. | [SHARE] 2 each |
| `RECORD#NAV_ITEM_SELECTED`, `RECORD#CLOSE_MODAL`, `RECORD#OPEN_MODAL` | Controller operations. | [GH] 19 and 8, [PDI] |
| `SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED`, `SRP_UI_CTRL#HANDLE_NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED`, `SRP_UI_CTRL#SAVE_USER_PREFERENCES`, `SRP_UI_CTRL#RECORD_LINK_CLICKED` | Record page controller operations. | [GH] 16, 16, 8, 8 |
| `LIST_CTRL#NAV_ITEM_SELECTED` | List Controller operation. | [SHARE] |
| `CTRL_RECORD#ADD_NOTIFICATION_REQUESTED` | Form controller operation. | [SHARE] |

A controller operation name has the form `<CONTROLLER>#<OPERATION>`. [GH] [SHARE]

Test UIBT-26 ran `EXECUTE` and `REFRESH` from a hand-made page. [TEST] A click ran `EXECUTE` on a Create Record entry and made one `incident` row. The payload was a `MAP_CONTAINER` with the keys `table`, `templateFields` and `useSetDisplayValue`. `templateFields` held an encoded query of the form `field=value`. The count of a Look Up Records entry on the same page stayed at 0. A second button ran `REFRESH` on that entry, and the count went to 1. So an `EXECUTE` does not refresh other data resources. The page must send a `REFRESH`. Nothing was written on page load or in the editor.

#### Conditional targets

In the Share files, 31 targets have a `conditional`. It is a `BINARY` or `UNARY` on 24, a plain binding on 4, and a `CLIENT_TRANSFORM` on 3. [SHARE]

```json
"conditional":{"type":"BINARY","operation":{
   "left":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["dividerPosition"]}},
   "operator":">",
   "right":{"type":"JSON_LITERAL","value":5}}}
```

Test UIBT-43 wrote a `conditional` by hand on a `CLIENT_SCRIPT` target. [TEST]

```json
"conditional":{"type":"BINARY","operation":{
   "left":{"type":"STATE_BINDING","binding":{"address":["enabled"]}},
   "operator":"EQUAL",
   "right":{"type":"JSON_LITERAL","value":true}}}
```

The target did not run while `enabled` was false. It ran on each click after `enabled` became true. UI Builder showed the badge "Conditional" on the handler. [TEST]

## 4.6 data

A data resource is a named source of data on a page. The platform record behind it is a data broker. Chapter 5 covers both.
The field `sys_ux_macroponent.data` holds a JSON array. Each entry puts one data resource on the page. [PDI] [VID QjHOqdHRybk 34:34]
A speaker says the entries look "very like components" but have no user interface. [VID QjHOqdHRybk 48:48]

One shipped record breaks the array rule. The `data` field of "WDF Unified Hub App Shell" holds an object that looks like `internal_event_mappings`. [PDI]
Treat that as a fault in one record. [UNSURE]

### 4.6.1 Entry keys

| Key | Meaning | Counts |
|---|---|---|
| `elementId` | The id of the data resource on this page. Scripts read it as `api.data.<elementId>`. | All entries [PDI] [GH] [SHARE] |
| `elementLabel` | The label in UI Builder. | All entries |
| `definition` | An object `{"id","type"}`. See 4.6.2. | All entries |
| `inputValues` | An object. Each key is an input name. Each value is a typed value. The builder writes every input of the data broker with its default as `JSON_LITERAL`; it writes `{}` only for a broker with no inputs (test UIBS-07, chapter 5, section 5.7.4). [TEST] | All entries |
| `eventMappings` | An array of event mappings, as in 4.5. | All entries |
| `readEvaluationMode` | `EAGER` or `EXPLICIT`. See 4.6.3. | [PDI] 125 `EAGER`, 89 `EXPLICIT` of 216. [GH] 77 and 45. [SHARE] 73 and 42 |
| `dependencies` | An object. It names other data resources that a controller needs. See 4.6.5. | [SHARE] 60 of 115, mostly `{}` |
| `cachePolicy` | `null` or a cache rule. See 4.6.6. | [SHARE] 34, all `null`. One real value [PDI]. Written by the builder in test UIBS-19 [TEST] |
| `headers` | An object of HTTP headers for the request of this data resource. Each key is a header name. Each value is a typed value. See 4.6.6. | Written by the builder in test UIBS-19 [TEST] |
| `preset` | A link to a controller preset. | Rare [GH] [PDI] |
| `bundleLinks` | Marks the entry as part of a bundle instance. | Rare [GH] [SHARE] [PDI] |
| `def` | A second copy of the definition as `{"sysId","type"}`. | One controller example [GH] |
| `headers` | Not explained by any source. | 108 entries in 58 instance rows, always `null`. No file record has it [PDI] [UNSURE] |
| `requireExplicitEventMapping` | Not explained on the entry. A controller preset has a field of this name. | 83 entries in 45 instance rows, always `null`. No file record has it [PDI] [UNSURE] |
| `deferred` | A boolean. Not explained by any source. Test UIBT-134 found no effect: with `true` the value is there at load, and a `REFRESH` asks the server as for a plain entry. | 7 entries in 7 instance rows. One more entry spells it `defer` [PDI] [TEST] [UNSURE] |

One row with `headers` and `deferred` is "New IFL Policy default" (`00ab8ff9fffb72100d60ffffffffffed`). [PDI]

A later count of all file records and 1780 instance rows adds these facts. [GH] [SHARE] [PDI]

- A member of `inputValues` can be plain `null`: 28 values in 9 file records and 204 in 71 instance rows. One example is the page "Login" of the freelance-platform repo.
- `preset` is `null` on 47 GitHub entries. It is `{"id": ...}` on 9 GitHub entries.
- On the instance, a data `preset` can also have `controllerElementId` or `disabledEventTargetIds` (7 entries).
- `bundleLinks` is `[]` on 72 instance entries.
- 2 page entries in the files have no `readEvaluationMode`. On the instance, 19 entries in 14 pages have none.

In app shell records, 35 of 93 data entries have no `readEvaluationMode`. [PDI]

Default ids follow the label: `look_up_records_1`, `update_record_1`, `create_record_1`, `rest_api_1`, `glide_form_1`. [VID tEdB-0AZzyU 25:38] [VID Y8gfGxmj-zM 121:20] [SHARE]
Older releases wrote `lookup_records_1`. A newer release wrote `look_up_multiple_records_1`. [VID jPsoEgePh_I 46:31] [VID rK7JuNJrLEw 31:51]
The label and the id are separate. Changing the label keeps the id. [VID mEhtN5SslZ8 22:00]
Controller ids that authors and templates use: `record`, `rpCtrl`, `ribbonCtrl`, `list_controller`. [GH] [SHARE]

### 4.6.2 definition types

| `definition.type` | `definition.id` points to | GitHub | Share | `sn_sow*` pages [PDI] |
|---|---|---|---|---|
| `TRANSFORM` | `sys_ux_data_broker_transform` (a server script) | 2 | 31 | 109 |
| `COMPOSITE` | `sys_ux_data_broker_composite` | 54 | 50 | 23 |
| `GRAPHQL` | `sys_ux_data_broker_graphql` | 41 | 20 | 23 |
| `CONTROLLER` | `sys_ux_controller` | 20 | 6 | 23 |
| `REST` | `sys_ux_data_broker_rest` | 0 | 1 | 19 |
| `CLIENT_STATE` | `sys_ux_data_broker_proxy` | 7 | 7 | 18 |
| `SCRIPTLET` | `sys_ux_data_broker_scriptlet` | 0 | 0 | 1 |

The target tables come from the broker examples on the instance and in the repos. [PDI] [GH]
For `CONTROLLER`, the id `029f04e053610110ac9bddeeff7b1294` is the `sys_ux_controller` named "Form". [PDI]

Platform data resources that pages use most: [SHARE]

| `definition.id` | `type` | Default label | `inputValues` keys |
|---|---|---|---|
| `b997a84053021010cbc2ddeeff7b1228` | `COMPOSITE` | Look Up Records | `table`, `encodedQuery`, `returnFields`, `orderBy`, `sortType`, `limit`, `offset`, `queryCategory`, `returnFieldMetadata` |
| `9664d48053461010cbc2ddeeff7b128e` | `COMPOSITE` | Look Up Record | `table`, `recordId`, `returnFields`, `returnFieldMetadata`, `returnTableMetadata` |
| `9b4b978353211010cbc2ddeeff7b1245` | `GRAPHQL` | Update Record | none |
| `beda4252770300108d070d74c810618f` | `GRAPHQL` | Create Record | none |
| `e6af35d9dbb810106b3982c9689619e5` | `COMPOSITE` | EVAM Data Resource | `evamDefinitionId`, `filterPreference`, `pageCursor`, `pageNumber`, `pageSize` |
| `dc6e87a5232200100e4bc50947bf654b` | `CLIENT_STATE` | Glide Form | `table`, `sysId`, `view`, `query`, and more |
| `029f04e053610110ac9bddeeff7b1294` | `CONTROLLER` | Form Controller | `inputTable`, `inputSysId`, `inputQuery`, `view`, and more |
| `0c3568c75bee0110d78e9e7fb681c784` | `CONTROLLER` | UI Controller Record Page | `table`, `sysId`, `query`, `screen`, and more |
| `5865e308432021105571609dc7b8f23b` | `CONTROLLER` | List Controller | many list options |

The labels in this table are UI Builder default labels. [SHARE]
Chapter 5 gives the full input lists.

### 4.6.3 readEvaluationMode

Two values occur, `EAGER` and `EXPLICIT`. [PDI] [GH] [SHARE]

The examples show how each value behaves.

- The Update Record and Create Record entries are `EXPLICIT`. The inputs arrive with an `EXECUTE` operation. [SHARE] [GH] [TEST] `EXECUTE` uses only the operation payload and ignores the stored `inputValues` (test UIBT-208). [TEST]
- The builder writes Create, Update, Delete, Update Multiple and Delete Multiple as `EXPLICIT`, and every other stock data resource as `EAGER` (test UIBS-07, chapter 5, section 5.7.4). [TEST]
- A Create Record entry is not without `inputValues`. Real rows on the instance carry three keys: `table`, `templateFields` and `useSetDisplayValue`. The values are empty. [PDI] Test UIBT-26 wrote these three keys with `table` and `templateFields` = `""` and `useSetDisplayValue` = `null`. The entry worked. The test did not try an entry with empty `inputValues`. [TEST]
- A Look Up Records entry is `EAGER` and has all its inputs on the entry. [SHARE]
- In one Share app, an `EAGER` transform has two inputs bound to client state. When the state changes, the transform runs again. [SHARE]

So `EAGER` loads the data with the page and again when an input changes. `EXPLICIT` waits for an operation. [SHARE] [TEST] Tests UIBT-25 and UIBT-26 confirmed both modes.
Chapter 5 has the details.

### 4.6.4 Examples, small to large

The smallest entry. It is the whole `data` array of one Share page. [SHARE]

```json
[{"definition":{"id":"039a1499db552110e527c586059619f4","type":"TRANSFORM"},
  "dependencies":{},
  "elementId":"rest_api_1","elementLabel":"Rest API 1",
  "eventMappings":[],"inputValues":{},"readEvaluationMode":"EAGER"}]
```

An entry that waits for an operation: [GH]

```json
{"definition":{"id":"9b4b978353211010cbc2ddeeff7b1245","type":"GRAPHQL"},
 "elementId":"update_record_1","elementLabel":"Update Record 1",
 "eventMappings":[],"inputValues":{},"readEvaluationMode":"EXPLICIT"}
```

UI Builder 30.1.12 does not write `inputValues` `{}` here. It writes the four inputs with defaults (test UIBS-07): [TEST]

```json
"inputValues":{"recordId":{"type":"JSON_LITERAL","value":""},
  "table":{"type":"JSON_LITERAL","value":""},
  "templateFields":{"type":"JSON_LITERAL","value":""},
  "useSetDisplayValue":{"type":"JSON_LITERAL","value":null}}
```

A full Look Up Records entry with literal inputs: [SHARE]

```json
{"definition":{"id":"b997a84053021010cbc2ddeeff7b1228","type":"COMPOSITE"},
 "elementId":"get_custom_apps","elementLabel":"Get Custom Apps","eventMappings":[],
 "inputValues":{
   "encodedQuery":{"type":"JSON_LITERAL","value":""},
   "limit":{"type":"JSON_LITERAL","value":"1000"},
   "offset":{"type":"JSON_LITERAL","value":null},
   "orderBy":{"type":"JSON_LITERAL","value":"sys_updated_on"},
   "queryCategory":{"type":"JSON_LITERAL","value":""},
   "returnFieldMetadata":{"type":"JSON_LITERAL","value":false},
   "returnFields":{"type":"JSON_LITERAL","value":"name,active,sys_created_on,logo,scope,sys_updated_on,version"},
   "sortType":{"type":"JSON_LITERAL","value":"desc"},
   "table":{"type":"JSON_LITERAL","value":"sys_app"}},
 "readEvaluationMode":"EAGER"}
```

Test UIBT-25 wrote a Look Up Records entry by hand and read its output with `DATA_OUTPUT_BINDING`. [TEST] The address of one field of one row has five parts:

```json
{"type":"DATA_OUTPUT_BINDING","binding":{"address":["look_up_records_1","results",0,"number","displayValue"]}}
```

The parts are the `elementId` of the data entry, `results`, the row index, the field name and `displayValue`. The index works as the number `0` and as the string `"0"`. The address `["look_up_records_1","results","length"]` gave the number of rows. [TEST]

An entry with a bound input and an event mapping. It is the whole `data` array of the shipped page "Impacted locations SNC". [PDI]

```json
[{"definition":{"id":"69ceb6a4537031102f10ddeeff7b1249","type":"TRANSFORM"},
  "dependencies":{},
  "elementId":"impact_details_1","elementLabel":"Impact Details 1",
  "eventMappings":[{"eventMappingId":"cltsdobfftaacccmddbhhpvffughhcsgg","isConfiguration":false,"offRowStorageId":null,
     "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED","sourceEventCorrelationId":null,
     "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},"sourceEventSysId":null,
     "targets":[{"broker":null,
        "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"f32f820043410210aca28772d9b8f2bc"},
        "conditional":null,"declarativeAction":null,"event":null,"operation":null,
        "targetId":"cltsdobfftaacccnddbhhpuaaiddysed","type":"CLIENT_SCRIPT"}]}],
  "inputValues":{"sysId":{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}}},
  "readEvaluationMode":"EAGER"}]
```

The entry reads the page property `sysId`. When the fetch succeeds, the client script `f32f8200...` runs. [PDI]

An input built with a formula: [GH]

```json
"encodedQuery":{"type":"CLIENT_TRANSFORM","transform":{"operator":"CONCAT",
   "operands":{"type":"LIST_CONTAINER","container":[
      {"type":"JSON_LITERAL","value":"request="},
      {"type":"STATE_BINDING","binding":{"address":["requestSysId"]}}]}}}
```

A controller entry. This is the Form controller of a record page. The example shortens repeated inputs. [GH]

```json
{"bundleLinks":[{"bundleInstanceId":"form_1","elementType":"controller"}],
 "def":{"sysId":"029f04e053610110ac9bddeeff7b1294","type":"CONTROLLER"},
 "definition":{"id":"029f04e053610110ac9bddeeff7b1294","type":"CONTROLLER"},
 "dependencies":{},
 "elementId":"record","elementLabel":"Form Controller",
 "eventMappings":[ ...6 mappings... ],
 "inputValues":{
   "inputTable":{"type":"CONTEXT_BINDING","binding":{"address":["table"],"category":"props"}},
   "inputSysId":{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}},
   "actionConfigId":{"type":"CONTEXT_BINDING","binding":{"address":["actionConfigId"],"category":"app"}},
   "view":{"type":"JSON_LITERAL","value":"amoore-coder Contact entry"},
   "isMappedToAppShell":{"type":"JSON_LITERAL","value":true},
   "overrideAppContextConfigIds":{"type":"JSON_LITERAL","value":false},
   "shouldSuppressGlobalEvents":{"type":"JSON_LITERAL","value":true},
   "inputActionLayoutId":{"type":"JSON_LITERAL","value":null}},
 "preset":{"id":"c22a5b134fb2351043475c11b1ce0ba8"},
 "readEvaluationMode":"EAGER"}
```

This entry shows two chains. A URL parameter becomes a page property and then a controller input. An experience page property becomes an `app` context value and then a controller input. [GH]
The `preset.id` is the `sys_ux_controller_preset` named "Form controller preset". [PDI]

### 4.6.5 dependencies

`dependencies` is an object. Each key is a name that the controller expects. Each value is the `elementId` of another data entry on the page. [GH] [SHARE]

```json
{"definition":{"id":"0c3568c75bee0110d78e9e7fb681c784","type":"CONTROLLER"},
 "dependencies":{"gform":"record"},
 "elementId":"rpCtrl","elementLabel":"UI Controller Record Page", ...}
```

Here the record page controller needs the Form controller, which has the id `record`. [SHARE]
A second example is `{"getMapDataController":"get_map_data_1"}`. [GH]
The expected names come from `sys_ux_macroponent.ext_controller_dep` of the controller macroponent. See 4.12.6. [PDI]

### 4.6.6 cachePolicy

One shipped entry has a cache rule. [PDI]

```json
{"cachePolicy":{"active":true,"policy":"CACHE_ONLY","ttl":300000},
 "definition":{"id":"aa5144d0531531108f2bddeeff7b12ff","type":"TRANSFORM"},
 "dependencies":{},
 "elementId":"associated_record_page_tabs",
 "elementLabel":"[SOW] Get Record Page Tabs",
 "eventMappings":[],"inputValues":{},"readEvaluationMode":"EAGER"}
```

`CACHE_ONLY` is the only `policy` value seen. [PDI] It works. Test UIBT-134 gave one look-up `"cachePolicy": {"active":true,"policy":"CACHE_ONLY","ttl":300000}`. A `REFRESH` inside the `ttl` sent no server call for that entry. The other two look-ups of the same click were asked again. [TEST] Test UIBT-208 measured the unit: `ttl` is in milliseconds. [TEST] 1000 was about 1 s, 5000 about 5 s and 300000 about 300 s. So 300000 is 5 minutes. The cache survived a page reload in the same tab. `DATA_FETCH_SUCCEEDED` fires for a cache hit too. One odd result: an entry with `ttl` 5 also came from the cache after 3 s. Treat very small values as unreliable. [UNSURE]

Test UIBS-19 found the editor steps in UI Builder 30.1.12. [TEST] Open the editor menu > **Manage performance settings** > tab **Cache and headers**. For each data resource the tab has **Activate data policy**, **Policy** (Cache or Network), **TTL (time-to-live)** and **+ Add header** (Name, Value). **Apply** turns Save on. With Policy = Cache and TTL = 60, and one header, the builder wrote these two keys on the `data[]` entry:

```json
"cachePolicy": {"active": true, "policy": "CACHE_ONLY", "ttl": 60},
"headers": {"X-UIBM-T2": {"type": "JSON_LITERAL", "value": "one"}}
```

The builder stores the typed number as it is. It does not convert a unit. The key `headers` is new in this book. No runtime check ran for the header.

Test UIBS-41 saved the policy "Network" with Delay = 45. [TEST] The builder wrote:

```json
"cachePolicy": {"active": true, "delay": 45, "policy": "NETWORK_ONLY"},
"headers": {}
```

So Network stores `delay`, not `ttl`. The dialog writes `headers` `{}` with both policies, even when no header is added. The runtime effect of `delay` is not known. The look-up call started about 1.3 s after the page started to load, so 45 is not seconds. [UNSURE]

### 4.6.7 Data resource events

A data resource sends events of its own. Pages map them in `data[].eventMappings`. [GH]

| Event | Uses in `sn_sow*` pages |
|---|---|
| `sn_uxf.DATA_FETCH_SUCCEEDED` | 94 [PDI] |
| `sn_uxf.DATA_OP_SUCCEEDED` | 22 [PDI] |
| `sn_uxf.DATA_FETCH_FAILED` | 7 [PDI] |
| `sn_record_watcher.RECORD_WATCHER#MESSAGE_RECEIVED` | 7 [PDI] |
| `sn_uxf.DATA_FETCH_INITIATED` | seen [GH] [SHARE] |
| `sn_uxf.DATA_OP_INITIATED` | seen [GH] [SHARE] |
| `sn_uxf.DATA_OP_FAILED` | seen [GH] [SHARE] |

A controller sends its own events, for example `sn_now_list_common.LIST_CTRL#CREATE_NEW_RECORD`. [PDI]

Test UIBT-28 wrote a mapping on `sn_uxf.DATA_FETCH_SUCCEEDED` in `data[].eventMappings` by hand. The mapping ran a client script after the first fetch. [TEST] The mapping wrapper is the same eight-key wrapper as on a component. UI Builder showed it as "Data Fetch Succeeded" under the events of the data resource.

A real mapping shows a loading message while a fetch starts. [SHARE]

```json
{"eventMappingId":"mDaarqeehhRjjDEhhTjjeMEusmgaaxbbeedd","isConfiguration":false,"offRowStorageId":null,
 "sourceEventApiName":"sn_uxf.DATA_FETCH_INITIATED","sourceEventCorrelationId":null,
 "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_INITIATED","id":null,"type":"UXEVENT"},"sourceEventSysId":null,
 "targets":[{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
   "event":{"apiName":"sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE",
     "payload":{"type":"JSON_LITERAL","value":{"action":null,"label":"Loading App Files","loading":true,"nonBlocking":false}},
     "sysId":"0404f68486f1baab1dc7ef2a27a3de50"},
   "operation":null,"targetId":"zinbbLPmJDkGQeeddMABeeddGvGgeeWQ","type":"EVENT"}]}
```

## 4.7 layout

The field `sys_ux_macroponent.layout` holds a JSON object. Its label is "Layout model". [PDI]
It places the root elements of the page and gives the style of the page body. [VID QjHOqdHRybk 31:09]
Styling the body in UI Builder changes this field. [VID QjHOqdHRybk 31:09]
The field is small even for a complex page. [VID nJF6zyjL0M0 37:35]

The same shape appears in `overrides.layout` of every container node. [GH]

### 4.7.1 Top keys

| Key | Meaning | Counts |
|---|---|---|
| `default` | The layout part that applies when no query matches. | On every filled layout [GH] [SHARE] |
| `version` | The version of the layout model. | `3.0.0` on 49 pages and `3.1.0` on 4 pages in the GitHub repos. 4 pages have no version. [GH] |
| `queries` | A list of layout parts for narrow screens. See 4.7.5. | 1 page and 9 nodes in the Share files [SHARE]. 15 in the instance dump [PDI] |
| `disableAutoReflow` | A boolean on some node layouts. | 3 nodes [SHARE] |
| `styleClass` | `null` or a typed value that gives a class name. See 4.4.7. | 9 layouts in 5 instance rows. No file record has it [PDI] |

A later count read every layout in the records, at page level and in `overrides.layout`. [GH] [SHARE] [PDI]

| `version` | GitHub | Share | Instance |
|---|---|---|---|
| `3.0.0` | 2575 layouts in 281 records | 368 in 40 | 12311 layouts |
| `3.1.0` | 74 in 10 | 67 in 7 | 4041 layouts |
| `2.0.0` | 145 in 26 | 0 | 190 in 43 rows |
| `1.0.0` | 0 | 0 | 94 in 14 rows |

A `2.0.0` layout has the old slot shape of 4.7.3. Its items have `slotName`. [GH]
One example is the page "Allocate" (`9d77930ba1c3c1107f449182c2d2a16e`) of the hacktoberfest22-recipes repo. [GH]
A generator writes `3.0.0` or `3.1.0`. A reader must accept `1.0.0`, `2.0.0` and no version.
A generator must not leave the key out. In our import tests a new-shape layout with no `version` was blank at runtime. [TEST]
UI Builder opened that page in the old layout mode with a red "Update layout" button. [TEST]
The same layout with `"version": "3.1.0"` rendered. Section 4.15.2 has the cases. [TEST]
The rule holds for `overrides.layout` too. [TEST] In the construct tests T4 to T6 of prompt v1.0 (2026-11-29), a Container or Custom modal whose `overrides.layout` had no `version` drew its children at 0x0 pixels, with no error anywhere. Adding `"version": "3.1.0"` fixed every case. Chapter 7, section 7.6.2, has the detail; the evidence is in `tests/prompt-v1/T4/A/result.md`.

One real layout with a top `styleClass` is in `overrides.layout` of a node on row `15591b1f43773510d56abf5ff7b8f2ce`. [PDI]

```json
{"styleClass":{"type":"JSON_LITERAL","value":"overflow-hidden"}, ...}
```

A speaker says the newest model version added responsive design. His demo page showed `3.1.0`. [VID QjHOqdHRybk 31:09]
A new page from UI Builder had `3.1.0` in our test. [TEST]
Test B1-11 found what decides the version. [TEST] A page made with **Build responsive** gets `3.1.0` and one `layout.queries` entry for `custom_ff_1`. A page made with **Build without responsive** gets `3.0.0` and no `queries` key. A Body style at a breakpoint adds one more `layout.queries` entry, such as `{"queryId":"now_small","layout":{"items":[],"styles":{"padding-top":"var(--now-scalable-space--md)"},"type":"flex"}}`. A new custom breakpoint adds no entry by itself. A component added to a responsive page goes into `layout.default.items` only. Test UIBS-03 added one Heading: `layout.default.items` became `[{"element_id":"heading_1"}]`, and `layout.queries[0].layout.items` stayed `[]`. [TEST]
"Page Template" itself has `layout` `{}`. [PDI]

### 4.7.2 Keys of a layout part

| Key | Meaning | Values |
|---|---|---|
| `type` | `flex` or `grid`. | [GH] `grid` 38 and `flex` 19 at page level. [SHARE] `flex` 347 and `grid` 91 over all parts. Community repos: `grid` 205 and `flex` 142 pages [GH] |
| `items` | The list of placed elements. | See 4.7.3 |
| `styles` | A flat CSS map for the layout container. | `{"flex-direction":"column"}` [TEST] |
| `rules` | The same idea in the old shape. `null` in new rows. | [GH] |
| `templateId` | The id of the layout template that the author picked. | See 4.7.4 |
| `children` | `null` in every row. | [GH] [SHARE] [UNSURE] |
| `root` | `null` in every row. | [GH] [SHARE] [UNSURE] |
| `isInline` | `null` in every row where the key is present. | [GH] [SHARE] [UNSURE] |

The later count shows more values in real layout parts. [GH] [SHARE] [PDI]

- `styles` is `null` on 722 parts in 217 GitHub records. Those are old-shape parts, where `rules` holds the CSS. One example is the page "Default" (`2d4aa16a4742f110984fc88bd36d433a`). [GH]
- `templateId` is `null` on 772 parts in 292 file records. So the key is absent, `null` or 32 hex characters. [GH] [SHARE]
- On the instance, `type` is `rowColumn` on 11 parts in 9 rows. `root` is an object there, not `null`. [PDI]
- On the instance, `type` is `block` on 5 parts in 4 rows. [PDI]
- A CSS value in `styles` is a string in most cases. It is a number on 14 item styles in 10 file records, for example `{"flex-grow":1.5}`. [GH] [SHARE]

A generator writes `flex` or `grid`, a `styles` object and string CSS values. A reader must accept the other forms.

### 4.7.3 Items: new shape and old shape

New shape. Each item names a root element by its `elementId`. [GH]

```json
{"element_id":"dashboard","styles":{}}
```

Some items add `"rules":{}`. [GH]
Each item can carry CSS for that element inside the layout, for example `{"grid-area":"main"}` or `{"width":"100%"}`. [PDI]

Old shape. Each item names a slot. Root nodes then choose a slot with their `slot` key. [GH]

```json
{"slotName":"Main","rules":{"grid-area":"main"},"styles":{"display":"flex","flex-direction":"column"}}
```

Item key counts in the Share files: `element_id` 796, `styles` 663, `rules` 209, `slotName` 6. [SHARE]

Old slot items do not always have all three keys. The GitHub records hold these key sets. [GH]

| Old item key set | GitHub |
|---|---|
| `{slotName, rules, styles}` | 1116 items in 203 records |
| `{slotName, styles}` | 147 items in 85 records |
| `{slotName, rules}` | 5 items in 5 records |

One `{slotName, styles}` item is on the page "Attachment" (`8015e22b6b7211105c28426bf043cc66`) of the freelance-platform repo. [GH]
An item `rules` value can also be `null`. [GH]
In a query part, a query can be `{"max-width", "reference"}`: 9 queries in 3 instance rows. [PDI]

A video shows the old shape in the editor. The author opens Body, then the three-dot menu, then "Edit layout code". [VID D_zDqGQEJLY 3:55]
He describes `items` as slots with a name and styles, `rules` as CSS for the whole layout, and `type` with `flex` as the default. [VID D_zDqGQEJLY 3:55]
A later release replaced that hand-written code with the layout panel. [VID qFDvGFJDQv8 10:48]
A page variant is on the old layout system or on the new one. A wizard converts a variant. [VID 42ZmioVMfzA 26:50]

### 4.7.4 templateId

`templateId` is a 32-character id. It can also be `null` or absent. [GH] [SHARE]

| `templateId` | Seen with | Uses in Share files |
|---|---|---|
| `5832fd4d53c31010e6bcddeeff7b12db` | `flex` and `grid` parts. A new page has it. [TEST] | 313 |
| (none) | Generated columns and query parts. | 102 |
| `b09f467615f39010f87783c65626d825` | | 9 |
| `1afa9dc153c31010e6bcddeeff7b1280` | A two-row portal grid. [GH] | 4 |
| `f5ff467615f39010f87783c65626d829` | | 4 |
| `28bde4cd53431010e6bcddeeff7b12cc` | A one-column grid with area `main`. The List page has it. [PDI] | 3 |
| `8374fc8153831010e6bcddeeff7b1267` | A two-column grid with areas `column1 column2`. | 1 |
| `1fcf827615f39010f87783c65626d83b`, `7579b58153071010e6bcddeeff7b1290` | | 1 each |

No app export ships a record with one of these ids. [GH] [SHARE]
We looked for four of the ids on dev435256 in `sys_metadata`, `sys_ux_macroponent`, `sys_uib_template` and `sys_ux_lib_component`. No row has them. [PDI]

**No table holds a layout template. The ids are constants in the code of UI Builder.** [PDI] Read-only case UIBT-135 proved this in three steps:

- All 8 ids give 0 rows in 12 tables, among them `sys_metadata`, `sys_uib_template`, `sys_ux_children_layout` and `sys_ux_layout_bounds`. [PDI]
- `5832fd4d53c31010e6bcddeeff7b12db` is a text constant in 6 client code assets (`sys_ux_lib_asset.content`), for example `@servicenow/sn-builder-core/index` and `sn-ui-builder/index`. [PDI]
- The script include `sn_uibtk_api.ComponentBuilderMetadata` (`d6254a8e53231210526a657920e5e6d3`) holds the same id in `RESPONSIVE_DEFAULT_CONTAINER_LAYOUT`. [PDI]

The code names two ids. `5832fd4d53c31010e6bcddeeff7b12db` is the default of a container ("slotted-component"). `28bde4cd53431010e6bcddeeff7b12cc` is the default of a page. [PDI] The other six ids of the table are in no asset and in no row of dev435256. They most likely come from other releases of UI Builder. [UNSURE] So a generator has no template record to ship. It writes the id as a plain value.
A generator should copy `5832fd4d53c31010e6bcddeeff7b12db`, which UI Builder wrote in our test. [TEST]
The key is not needed. An imported page with no `templateId` rendered and opened in the editor. [TEST]

### 4.7.5 Examples, small to large

The layout of a new empty page: [TEST]

```json
{
    "default": {
        "children": null,
        "items": [],
        "root": null,
        "rules": null,
        "styles": {
            "flex-direction": "column"
        },
        "templateId": "5832fd4d53c31010e6bcddeeff7b12db",
        "type": "flex"
    },
    "queries": [
        {
            "layout": {
                "items": [],
                "styles": {
                    "flex-direction": "column",
                    "height": "auto",
                    "min-width": null
                },
                "type": "flex"
            },
            "queryId": "custom_ff_1"
        }
    ],
    "version": "3.1.0"
}
```

A page with one element, model `3.0.0`: [SHARE]

```json
{"default":{"children":null,"isInline":null,"items":[{"element_id":"heading_1","styles":{}}],"root":null,"rules":null,
 "styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}
```

A one-area grid from a page template: [GH]

```json
{"default":{"children":null,"isInline":null,
   "items":[{"element_id":"dashboard","styles":{}}],
   "root":null,"rules":null,
   "styles":{"grid-gap":"var(--now-static-space--lg)","grid-template-areas":"\"main\"","grid-template-columns":"1fr","grid-template-rows":"minmax(400px,auto)","height":"100%"},
   "templateId":"28bde4cd53431010e6bcddeeff7b12cc","type":"grid"},
 "version":"3.0.0"}
```

The value of `grid-template-areas` holds quotes inside the string. The JSON escapes them. [GH] [VID D_zDqGQEJLY 12:53]

The page layout of "SRP Record". Five root elements sit in a one-column grid. [PDI]

```json
{"default":{"children":null,"isInline":null,
   "items":[
     {"element_id":"top_container","styles":{}},
     {"element_id":"ribbon_container","styles":{"width":"100%"}},
     {"element_id":"warning_messages_container","styles":{"width":"100%"}},
     {"element_id":"resizable_panes","styles":{"flex":"none","min-width":"880px","width":"100%"}},
     {"element_id":"repeater_1","styles":{}}],
   "root":null,"rules":null,
   "styles":{"display":"grid","grid-template-columns":"1fr",
             "grid-template-rows":"max-content max-content max-content minmax(0px, 1fr)",
             "height":"100%","overflow-x":"auto","width":"100%"},
   "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"grid"},
 "version":"3.0.0"}
```

An old slot-based layout with three slots. It has no `version`. [SHARE]

```json
{"children":null,
 "items":[
   {"slotName":"Sidebar 1","rules":{"grid-area":"sidebar1"},"styles":{}},
   {"slotName":"Main","rules":{"grid-area":"main"},"styles":{"display":"flex","flex-direction":"column"}},
   {"slotName":"Sidebar 2","rules":{"grid-area":"sidebar2"},"styles":{}}],
 "root":null,
 "rules":{"grid-template-rows":"auto","grid-template-columns":"1fr 4fr 1fr","grid-template-areas":"\"sidebar1 main sidebar2\"","grid-gap":"0px 2rem","max-width":"90rem"},
 "styles":{"margin":"2rem auto 4rem auto"},"type":"grid"}
```

That example is the `default` part of a page named "Fixed Width One-Four-One". The page has a layout and no composition. [SHARE] [GH]
Such layout-only pages are the page layout templates of an app. A `sys_uib_template` row points to each one. [GH]

A responsive node layout. A query is either a `queryId` or an inline `query` object. [SHARE]

```json
{"default":{ ...grid with "grid-template-columns":"50fr 50fr"... },
 "disableAutoReflow":true,
 "queries":[{"layout":{"children":null,"isInline":null,"items":[],"root":null,"rules":null,
     "styles":{"grid-template-columns":"1fr","height":"fit-content","max-height":"max-content","min-height":"min-content"},
     "type":"grid"},
   "query":{"max-width":640}}],
 "version":"3.1.0"}
```

A `queryId` names a key of `sys_ux_macroponent.form_factors`. [SHARE] [TEST]

## 4.8 props

The field `sys_ux_macroponent.props` holds a JSON array. Each entry declares one input property. [PDI]
For a page, the inputs are the page properties. For a component, they are the component properties. [GH] [SHARE]

Each route parameter of the page appears as one entry. The names match `sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters`. [SHARE] [PDI]
A record page has `table` and `sysId`. [VID BU79zq1-L6g 4:14]
Test UIBS-03 made a page with one required and one optional parameter in the create page dialog. [TEST] The required name went into `sys_ux_app_route.fields`. The optional name went into `sys_ux_app_route.optional_parameters`. Each name also got one `props` entry. Both entries have `readOnly` = `true` and `mandatory` = `false`. So `mandatory` is `false` for the required parameter too. Section 4.8.2 has the entry.
In UI Builder, the author adds a page property on Body, under Configure. [VID 2EV9klT590g 32:43]

![The Configure tab of "Page configuration" in UI Builder. The Properties list shows the page properties. Edit is greyed in another scope.](../images/req-ch04-03.jpg)

### 4.8.1 Entry keys

| Key | Meaning | Share count (100 entries) |
|---|---|---|
| `name` | The property name. Bindings use it. | 100 |
| `label` | The label in UI Builder. | 100 |
| `fieldType` | The type for the editor: `string`, `json`, `boolean`, `number`, `choice`, `table_name`, `object`, or `null`. More values are below. | 100 |
| `valueType` | The stored value type. Mostly `"string"`, also when `fieldType` is `boolean`, `number` or `json`. Also `number`, `json`, `boolean` or `null`. | 100 |
| `description` | Help text or `null`. | 99 |
| `readOnly` | A boolean. | 94 |
| `mandatory` | A boolean. | 93 |
| `selectable` | A boolean. `false` in every example. [UNSURE] | 93 |
| `typeMetadata` | `null`, or extra data for the editor such as `choices`, `schema`, `translatable`, `variant`. | 93 |
| `defaultValue` | The default value. | 86 |
| `disabled` | A boolean. | 77 |
| `id` | A random id. Newer UI Builder adds it. | 14 |
| `inherited` | `false` on properties that the page owns. Newer UI Builder adds it. | 14 |

`fieldType` and `valueType` pairs in the GitHub repos: string/string 134, json/string 26, string/number 8, number/string 2, boolean/string 1, json/null 2. [GH]

A later count of all file records and 1780 instance rows found more values and keys. [GH] [SHARE] [PDI]

| What | Files | Instance |
|---|---|---|
| `valueType` `json` | 4 entries in 4 GitHub records | 74 entries |
| `valueType` `boolean` | 2 entries in 2 GitHub records | 71 entries |
| `valueType` `object`, `array` | 0 | 87 and 5 entries |
| `fieldType` `table_name` | 5 entries in 2 GitHub records | 16 entries |
| `fieldType` `object` | 3 entries in 2 dump records | 28 entries |
| `fieldType` `reference`, `condition_string`, `field`, `field_list`, `icon`, `textarea`, `html`, `array`, `integer` | 0 | 19, 8, 6, 5, 3, 3, 2, 3 and 2 entries |
| Entry key `icon` | 10 entries in 2 GitHub records | 180 entries |
| Entry keys `translatable`, `variant` at the entry level | 1 and 2 GitHub entries | 101 and 3 entries |
| Entry key `required` | 0 | 159 entries in 24 rows |
| Entry keys `actions`, `currentName`, `managed`, `originalId`, `interfaceApiName` | 0 | 38, 25, 13, 11 and 4 entries |
| `label` `null` | 3 GitHub entries | 13 entries |
| `typeMetadata.reference` | 2 GitHub entries | 18 entries |
| `typeMetadata.table`, `.emptyStateBehavior`, `.referenceFilter` | 0 | 13, 15 and 3 entries |

A real prop with `valueType` `json` is `confs` on "SHN Page" (`8887570ba1c3c1107f449182c2d2a136`). [GH]

```json
{"name":"confs","fieldType":"json","valueType":"json", ...}
```

The props `childTable` and `parentRecord` of the UIB Helper repo have `fieldType` `table_name`, an `icon` key and `typeMetadata.reference`. [GH]
A generator for pages writes `string`, `json`, `boolean`, `number` or `choice`. A reader must accept the others.

### 4.8.2 Examples

Old shape: [SHARE]

```json
{"name":"screen","label":"screen","fieldType":"json","typeMetadata":null,"valueType":"string",
 "mandatory":false,"defaultValue":null,"description":null,"readOnly":false,"selectable":false,"disabled":false}
```

New shape: [SHARE]

```json
{"description":"","fieldType":"string","id":"WyeeddGzfiIDkpYjjeehhcNaaeeKPEfqu","inherited":false,
 "label":"scope","mandatory":false,"name":"scope","readOnly":false,"selectable":false,
 "typeMetadata":null,"valueType":"string"}
```

A URL parameter that the page cannot change: [GH]

```json
{"defaultValue":"","description":null,"fieldType":"string","label":"tinyId","mandatory":false,
 "name":"tinyId","readOnly":true,"selectable":false,"typeMetadata":null,"valueType":"string"}
```

A required URL parameter, as the create page dialog of UI Builder 30.1.12 wrote it (test UIBS-03): [TEST]

```json
{"name":"reqParam","label":"reqParam","fieldType":"string","valueType":"string",
 "defaultValue":"","description":null,"mandatory":false,"readOnly":true,
 "disabled":false,"selectable":false,"typeMetadata":null}
```

The entry for the optional parameter `optParam` has the same shape. Only `name` and `label` differ. The label is the parameter name.

The property `screen`. The app shell fills it. Test OPS-1 and the tests T13 and T14 declared it to learn when the user leaves the page and comes back (4.10.1): [TEST]

```json
{"name":"screen","label":"screen","description":null,"readOnly":false,"fieldType":"json",
 "mandatory":false,"defaultValue":null,"valueType":"string","typeMetadata":null,"selectable":false}
```

A choice property of a custom component: [SHARE]

```json
{"name":"theme","label":"Theme","fieldType":"choice","readOnly":false,
 "typeMetadata":{"variant":"dropdown","choices":[{"label":"Default","value":"default"},{"label":"Blue","value":"blue"}]},
 "defaultValue":"default","description":"Choose a base theme","valueType":"string","mandatory":false}
```

The example shortens the choice list. [SHARE]

The "SRP Record" page declares 11 properties: `screen`, `activityLogs`, `extraParams`, `fields`, `table`, `sysId`, `query`, `userPrefs`, `views`, `selectedTabIndex`, `selectedTab`. [PDI]
The route `record` has the fields `table,sysId` and the optional parameters `query,extraParams,views,selectedTabIndex,selectedTab`. [PDI]

A new page with no URL parameters has `props` `[]`. [TEST]

## 4.9 state_properties

The field `sys_ux_macroponent.state_properties` holds a JSON array. Its label is "State". [PDI]
Each entry is one client state parameter. A client state parameter is a named value that lives in the browser while the page is open.

### 4.9.1 Entry keys

| Key | Meaning | Share count (165 entries) |
|---|---|---|
| `name` | The parameter name. `STATE_BINDING` and `api.state.<name>` use it. | 165 |
| `valueType` | `string`, `boolean`, `number`, `json`, or `""`. | 165. Empty 49, `json` 38, `string` 35, `boolean` 25, `number` 18 |
| `initialValue` | A typed value. | 165 |
| `shape` | `""` in every entry. [UNSURE] | 165 |
| `fieldType` | The same type again for the editor. | 153 |
| `label` | A label. It can stay at the editor default while `name` is the real name. | 138 |
| `description` | Text, `""` or `null`. | 138 |
| `id` | A random id, or `""`. | 27 |

A speaker says to treat the name as a JavaScript property name with no spaces. [VID V-wu7gaAzuc 67:39]

A later count of all file records adds three facts. [GH] [SHARE]

- `initialValue` is plain `null` on 41 entries in 21 file records. On the instance it is `null` on 695 entries in 209 rows. [PDI]
- `valueType` and `fieldType` are `null` on 32 entries in 4 GitHub records, for example row `e61b665e477df510b5927104836d4379`.
- `description` can be `null`.

A real entry with a plain `null` is on the page `e590c57a8315d21041919f60deaad305`. [GH]

```json
{"id":"","initialValue":null,"name":"searchTerm","shape":"","valueType":"string"}
```

Some pages bind to a state name that `state_properties` does not list.
The main case is `parFilters`. 37 real pages bind `filterConfigurations` of a data visualization node to it. [GH] [SHARE]

```json
{"type":"STATE_BINDING","binding":{"address":["parFilters"]}}
```

None of those pages declares `parFilters`. "Page Template" has an empty `state_properties`, so the name does not come from the parent. [PDI]

**The name comes from the component, not from the page.** [PDI] Read-only case UIBT-135 found it. The prop `filterConfigurations` is read-only and has `"defaultValue":"@state.parFilters"`. 13 component macroponents carry that default, among them `sn-par-visualization-base` (`54d57ebc7ae98192fa8b41659e0753ab`), Data Visualization, Filter and List. UI Builder writes the default as the state binding above. [PDI]

On the instance, 148 `sys_ux_macroponent` rows hold the name in `composition`. 124 of them do not declare it; they hold 508 such bindings. 23 rows do declare it, for example "Overview" (`199138c70b91301021fd092db4673a08`). [PDI] So a page declares the state `parFilters` only when it wants to hold filters itself:

```json
{"name":"parFilters","fieldType":"json","valueType":"json",
 "initialValue":{"type":"JSON_LITERAL","value":[]}}
```

A generator should keep such a binding when it copies a node. A checker should not flag it.

### 4.9.2 Examples

```json
{"name":"cardDetails","label":"cardDetails","fieldType":"json","valueType":"json","shape":"","description":"",
 "initialValue":{"type":"JSON_LITERAL","value":[]}}
```

```json
{"name":"id","label":"id","fieldType":"","valueType":"","shape":"","description":"",
 "initialValue":{"type":"JSON_LITERAL","value":null}}
```

The first two examples are from one Share app. [SHARE]

The shortest valid entry has 5 keys. Its `initialValue` has no `value` key. [SHARE]

```json
{"id":"BjodU47RIDEqd43CoKYR2u8c3y","initialValue":{"type":"JSON_LITERAL"},
 "name":"selectedAppSysId","shape":"","valueType":"string"}
```

An entry whose label is still the editor default: [PDI]

```json
{"description":null,"fieldType":"boolean","initialValue":{"type":"JSON_LITERAL","value":true},
 "label":"newClientStateParam1","name":"hideAISpecialist","shape":"","valueType":"boolean"}
```

An entry that starts from an experience page property: [PDI]

```json
{"id":"MEZmKPHcC0J19bsOTNUU9lDS",
 "initialValue":{"type":"CONTEXT_BINDING","binding":{"address":["tier1DefaultDashboard"],"category":"app"}},
 "name":"visibleDashboard","shape":"","valueType":"string"}
```

### 4.9.3 Reading and writing state

A page reads state with `STATE_BINDING` or, in a script, with `api.state.<name>`. [GH]
A page writes state in a script with `api.setState(name, value)`. [GH]
A page writes state without a script with the event `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`. The payload is `{"propName": ..., "value": ...}`. [GH] [SHARE]

**`api.state` is a copy.** A script gets the state of the moment when it started. In test OPS-1, a timer callback read `api.state` after another write, and it saw the old value in 720 of 720 cases. [TEST] To change a value that depends on the value of now, give `setState` a function:

```js
api.setState('count', ({ currentValue }) => currentValue + 1);
```

The function gets the value of now and ran one time for each call. When it returns the same value, nothing changes. [TEST] It runs at once, before the next line of the script. [TEST PONDLIGHT] Only compute in this function. Start other work after it, for example with `helpers.timing.setTimeout`.
Writes are fast. In OPS-1, 600 of 600 writes were on the screen within 50 ms. The median was 11 ms or less and the longest 22 ms. [TEST] Chapter 6, section 6.5.2, has the script side.

## 4.10 internal_event_mappings

The field `sys_ux_macroponent.internal_event_mappings` holds a JSON object. [PDI]
Each key is an event name. Each value is an array of targets. [GH] [SHARE]
The targets have the shape of 4.5.2. There is no mapping wrapper around them. [GH] [SHARE]
In UI Builder, these are the "Page event mappings" on Body. [VID x08tAVE3SbQ 3:58]

### 4.10.1 Keys seen

| Key | Meaning | Counts |
|---|---|---|
| `MACROPONENT_READY` | The page is ready. UI Builder shows "Page ready". A hand-made entry with this key ran a client script on load (test UIBT-37). [TEST] | [GH] 7 pages, [SHARE] 8 pages |
| `MACROPONENT_PROPERTY_CHANGED` | A page property changed. UI Builder shows "Page property changed". The payload is `{"name": ..., "value": ..., "previousValue": ...}` (test OPS-1). [TEST] | [GH] 5, [SHARE] 6 |
| `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED` | It fires once at page load, after `MACROPONENT_READY`. Its payload is `{"__uxfCompositionElId":"<sys_ux_screen sys_id>"}`. It does not fire when a sub-page loads later (test UIBT-134). The label in the editor was not read. | [SHARE] 1. At least 20 macroponents on the instance [PDI] [TEST] |
| `MACROPONENT_VIEWPORT_LOAD_COMPLETED` | It fires after each load into a viewport. Its payload has `viewportElementId` and `route`. Three loads gave three events (test UIBT-134). The label in the editor was not read. | At least 20 macroponents on the instance [PDI] [TEST] |
| `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` | An event that the root element of the page sends. See 4.13. | [GH] 8, [SHARE] 1, [PDI] 2 |
| `<scope>.<EVENT>` | A handled event of the page, by API name. | [SHARE] 24 keys of this kind |

Speakers name the first two as "Macroponent ready" and "Macroponent property changed". [VID QjHOqdHRybk 47:56]
The labels "Page ready" and "Page property changed" are in the figure in 4.5. [PDI]

**A page in the app shell stays alive after the user leaves it.** The shell keeps the state of the page, and its timers go on (test OPS-1). [TEST] The page learns of it through the property `screen` (4.8.2). `MACROPONENT_PROPERTY_CHANGED` fires with `name` = `screen`. `value.isActive` is `false` when the user leaves and `true` when the user comes back. [TEST]
The shell sends `screen` often, also after a press inside the open page, with the same `isActive`. So act only when `isActive` is not equal to the last value. Keep that value in a state parameter. In T13 and T14 a user left a running game for 5 to 15 seconds. After the return the game went on from the same second with the same points (`tests/prompt-v1.10/results-T13-T14.md`). [TEST]
`MACROPONENT_READY` does not run again for a page that is still open. A new value of an optional URL parameter comes as a property change too. We read this in the code. We did not see it in a browser. [UNSURE]

Handled event keys seen in shipped records: `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED`, `sn_uib_base_aw.LIST#OPEN_MODAL`, `sn_sow_record.SOW_RECORD#NAV_ITEM_SELECTED`, `sn_sow_record.SOW_RECORD#OPEN_FORM_MODAL_V2`, `sn_sow.SHOW_ANNOUNCEMENT`. [PDI]
Handled event keys seen in apps: `x_759224_menu_bu_0.MY_TASKS_APPROVE`, `x_104095_dashboa_0.MY_TASKS_APPROVE`. [GH] [SHARE]

A controller macroponent uses the same field. Its keys are the operation names of the controller. [GH]

```json
"x_snc_nf.CTRL_NEXTFORM#CHANGE_SCREEN_NEXT":[
  {"clientScript":{"sysId":"33a635a58717d110e942a9773cbb35a2"},"type":"CLIENT_SCRIPT", ...}]
```

### 4.10.2 Examples

One script on a property change: [SHARE]

```json
{"MACROPONENT_PROPERTY_CHANGED":[
  {"broker":null,"clientScript":{"sysId":"e71837822f1129101dc093acf699b61a"},"conditional":null,
   "declarativeAction":null,"event":null,"operation":null,
   "targetId":"cletjbmlqaacchtddbbmcyqrgbqv","type":"CLIENT_SCRIPT"}]}
```

A refresh of a data resource on a property change: [PDI]

```json
{"MACROPONENT_PROPERTY_CHANGED":[
  {"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,"event":null,
   "operation":{"dataBrokerId":"b997a84053021010cbc2ddeeff7b1228","operationName":"REFRESH",
                "parentResourceId":"look_up_activity_execution_records",
                "payload":{"type":"JSON_LITERAL","value":{}}},
   "targetId":"clewrgnxccaaddaalddbhhuixaffyhhaff","type":"DATABROKER_OP"}]}
```

A page-ready handler with a condition. It opens a modal when the page property `scope` is empty. [SHARE]

```json
{"MACROPONENT_READY":[
  {"broker":null,"clientScript":null,"clientTransformScript":"",
   "conditional":{"type":"UNARY","operation":{
      "operand":{"type":"CONTEXT_BINDING","binding":{"address":["scope"],"category":"props"}},
      "operator":"NOT"}},
   "declarativeAction":null,
   "event":{"apiName":"x_1738992_forge.MODAL_SELECTED_RELAY_fbf75eaac3d666900c8e9d777d013184",
     "payload":{"type":"JSON_LITERAL","value":{"bare":false,"displayOptions":null,"headerLabel":"Select an App",
        "modalId":"[component-id$='select_app_modal']","preserveState":false,"showModal":true,
        "viewportElementId":null,"viewportFields":null,"viewportParams":null,"viewportRoute":null}},
     "sysId":"9f7de88fc3d6e6900c8e9d777d0131b7"},
   "operation":null,"targetId":"hhYZBkeehhmKDUeeIjjccYBtwomcRYN","type":"EVENT"}]}
```

A handled event that passes a navigation request to the app shell. It is on the shipped List page. [PDI]

```json
"sn_uib_base_aw.LIST#NAV_ITEM_SELECTED":[
  {"broker":null,"clientScript":null,"declarativeAction":null,
   "event":{"apiName":"sn_canvas_core.NAV_ITEM_SELECTED",
     "payload":{"type":"MAP_CONTAINER","container":{
        "route":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["route"]}},
        "fields":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["fields"]}},
        "params":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["params"]}},
        "title":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["title"]}},
        "targetRoute":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["targetRoute"]}},
        "redirect":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["redirect"]}},
        "external":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["external"]}},
        "multiInstField":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["multiInstField"]}},
        "passiveNavigation":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["passiveNavigation"]}}}},
     "sysId":"8b82bf18e5276c8e423b6e4e0889b463"},
   "operation":null,"targetId":"ckgcbbbvpjaaaaaagddghhanwwsqhsk","type":"EVENT"}]
```

One handled event can run several targets. A Share page runs a client script, then a `DATABROKER_OP` `SET_MANDATORY`, then an `EVENT` that opens a modal. [GH] [SHARE]

## 4.11 handled_events, dispatched_events and relay events

Both fields are plain lists of `sys_ux_event` `sys_id` values, separated by commas. They are not JSON. [GH] [SHARE]
A `sys_ux_event` row defines one event with a name, a label and payload fields. Chapter 6 covers the table.

### 4.11.1 handled_events

A handled event is an event that the page can receive. [VID ktoBZ_GBg3I 42:18]
The author adds it on Body, under Events, in "Handled events". He gives a name, a label and payload fields. [VID UFCEPJwwsLc 9:25] [VID lM-swfp8pN8 15:03]
UI Builder stores the event name in capital letters. [VID x08tAVE3SbQ 3:10]
Test UIBT-38 wrote a handled event by hand. A button fired `global.UIBM_T38_PING`. The page entry in `internal_event_mappings` ran a client script with the payload. [TEST] Chapter 6, section 6.13.1, has the parts.
The author can start from a payload template, for example "open or close modal dialog". [VID gKSzs4LLdpA 9:52]

The list has two effects. [GH]

- An event in the list can be a key of `internal_event_mappings`.
- A declarative action or a `sys_ux_addon_event_mapping` row can send that event to the page. [GH] [VID E9FhNpk0Mwk 10:40]

A `sys_ux_addon_event_mapping` row stores the page `sys_id` as "Parent macroponent" and picks one handled event as "Target event". [VID ktoBZ_GBg3I 50:33]
Chapter 10 covers that table.

A child page and its parent connect by event name. The dispatched event of the child and the handled event of the parent must have the same name. [VID PwZLd2phUZQ 44:58]

Two faults are known. A handled event name with an apostrophe broke the chain. [VID gIePb4VuGaY 31:45]
Renaming a payload field breaks every caller. The callers then send `undefined`. [VID ktoBZ_GBg3I 58:12]

### 4.11.2 dispatched_events

A dispatched event is an event that the macroponent sends to its parent. [PDI]
For a custom component, a developer adds the `sys_ux_event` rows to this field by hand. Only then does UI Builder offer the events. [VID fyBVjuAY1wo 4:08] [VID kiT_9OGvX5A 9:11]
For a page, UI Builder fills the field. [GH]

![The Events tab of the page with the "Edit event" dialog. The dispatched event is "Screen Close Confirmed". It has no payload fields.](../images/req-ch04-04.jpg)

### 4.11.3 Relay events

A page cannot navigate or open a route modal alone. The app shell does that. [VID QjHOqdHRybk 33:44]
A relay event passes an event from the page to its parent. [VID QjHOqdHRybk 33:44]

The stored form has four parts. [GH] [SHARE] [PDI]

1. A `sys_ux_event` row in the scope of the page. Its API name ends with the page `sys_id`, for example `x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee`. [GH]
2. The `sys_id` of that row in `sys_ux_macroponent.dispatched_events` of the page. [GH]
3. An `EVENT` target on the page that names the relay event by `apiName` and `sysId`. [GH]
4. A mapping in `sys_ux_screen.event_mappings` from the relay event to an app shell event such as `sn_canvas_core.NAV_ITEM_SELECTED`. [PDI] [SHARE]

Relay name stems seen: `NAV_ITEM_SELECTED_RELAY_`, `MODAL_SELECTED_RELAY_`, `CONTENT_UPDATED_RELAY_`. [GH] [SHARE] [PDI]

Test UIBT-34 wrote the four parts by hand, and the link opened the other page. [TEST] Two shorter forms also work. In both, a target names `sn_canvas_core.NAV_ITEM_SELECTED` directly and `sys_ux_screen.event_mappings` is empty. [TEST] Chapter 6, sections 6.12.1 to 6.12.6, has the shapes.

A script can send a relay too, with `api.emit` and the plain event name with no scope. In tests T13 and T14 an include opened a result window from a timer with `api.emit('MODAL_SELECTED_RELAY_<page sys_id>', payload)`. [TEST] Chapter 7, section 7.14.5, has the payload.

In a nested page, the screen maps the relay of the child to an event of the parent page. The parent page then relays again. [SHARE]
The screen mapping passes each payload key on with an `EVENT_PAYLOAD_BINDING` of the same name. [SHARE]

A real example from a shipped page. The page "Service desk manager landing page SNC" has the `sys_id` `83a322289cd37ad0f877a29a1627c841`. [PDI]
Its `dispatched_events` holds `8edd23e8c9000310f877870b790e7bba`. [PDI]
That `sys_ux_event` row is named "Open page or URL Relay (Service desk manager landing page SNC)". [PDI]
A target on its Dashboard node sends `sn_sow_itsm_common.NAV_ITEM_SELECTED_RELAY_83a322289cd37ad0f877a29a1627c841` with that `sysId`. [PDI]

A simple relay payload for navigation: [GH]

```json
"payload":{"type":"MAP_CONTAINER","container":{
   "route":{"type":"JSON_LITERAL","value":"home"},
   "params":{"type":"MAP_CONTAINER","container":{"sysId":{"type":"JSON_LITERAL","value":"834dfba3820f421094dbd7d057046c09"}}},
   "fields":{"type":"JSON_LITERAL","value":null},
   "external":{"type":"JSON_LITERAL","value":null},
   "title":{"type":"JSON_LITERAL","value":null}}}
```

The GitHub example has more keys of the same kind. Our notes shorten them. [GH]

**A copied template page breaks the four-part form.** The Cafeteria app has a list page that UI Builder copied from the platform List template. [GH]
Three facts differ from the form above. [GH]

- The relay event names keep the `sys_id` of the template, not of the copy. The copy is `d347a46d536552109dac70c0a0490e8a`. It sends `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. [GH]
- The copy made no `sys_ux_event` rows. Its `handled_events` and `dispatched_events` hold ids of platform events. [GH]
- All five screens of the app have empty `sys_ux_screen.event_mappings`. [GH]

The page still bridges one event itself. Its `internal_event_mappings` maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED`. [GH]
The relay events of that copy have no screen mapping. The page does not need one for navigation. Test UIBT-34 proved it on a test page: a mapping in `internal_event_mappings` to `sn_canvas_core.NAV_ITEM_SELECTED` reaches the app shell with an empty `sys_ux_screen.event_mappings`. [TEST] UIBT-34
The videos of that app show that navigation works. [GH]
So the suffix of a relay name is a naming habit. The runtime finds the event by its `sys_ux_event` row. Test UIBT-110 proved this reading. [TEST] A relay with the plain name `UIBM_T110_GO` navigated. A relay needs three things: the `sys_ux_event` row, its sys_id in `dispatched_events`, and a mapping in `sys_ux_screen.event_mappings`. Without the entry in `dispatched_events` the screen mapping is not used. Without the screen mapping nothing happens, and no error shows. [TEST] Chapter 6, section 6.13, has the nine cases of the test.
A generator should still follow the four-part form for pages that it makes from nothing.

The same copy shows what "copy the page contents" does to references. [GH]

- The macroponent and each client script get a new `sys_id`. [GH]
- `clientScript.sysId`, the targets in `internal_event_mappings` and `scriptSysId` point at the new script ids. [GH]
- `extends` stays Page Template. No field of the copy points back to the template. [GH]
- Literal inputs come over as they are. One data input `applicationId` holds the literal `"1122345"`. [GH]

### 4.11.4 Examples of the two lists

| Page | `handled_events` | `dispatched_events` |
|---|---|---|
| New empty page | empty [TEST] | empty [TEST] |
| Conference notes "Home" | not in our notes | 1 id: its navigation relay [GH] |
| Shipped "List" | 3 ids, such as `8c1321d50f1310107d20409dc4767e52` (`LIST#NAV_ITEM_SELECTED`) [PDI] [GH] | 5 ids [PDI] |
| Shipped "SRP Record" | 5 ids [PDI] | 3 ids [PDI] |
| "Page Template" | 4 ids [PDI] | 5 ids [PDI] |

A copy of a platform page keeps the platform event ids in `handled_events`. [GH]

## 4.12 The other fields

### 4.12.1 required_translations

The field holds a JSON array. Each entry is `{"message": ..., "comment": ...}`. [GH] [SHARE]

```json
[{"message":"Expect to hear from a team member soon.","comment":""},
 {"message":"Return to home","comment":""},
 {"message":"Submitted!","comment":""},
 {"message":"View request","comment":""}]
```

The list holds every `TRANSLATION_LITERAL` message of the page. [GH] [SHARE]
The list is sorted in most records, but not in all. Of 356 file records with 2 or more entries, 301 are sorted. [GH] [SHARE]
The other 55 are older portal pages. One is "Preferences" (`8c15e22b4e7211104047cc70b163c066`) of the freelance-platform repo. [GH]
Its order is "Your portal preferences", "Save", "Save form". So the platform does not need the sort order.
We checked the next two claims on 459 macroponent files of the community repos. [GH]
In all 459, every non-empty message in `composition` is also in `required_translations`. [GH]
In all 459, no message is in the list twice. A text that two components use has one entry. [GH]
The Share files have 376 entries of this shape. [SHARE]
On `sys_ux_client_script` rows the entries have a third key `code`. [SHARE]
Newer macroponent rows can have the key `code` too. 56 entries in 5 GitHub records have it, with the value `""`. [GH]
One is "Integration Log Record Page" (`ff2a6f9e53ebe210030191e0a0490e73`): `{"message":"Activity","code":"","comment":""}`. [GH]
On the instance, 11063 entries in 550 rows have the 3-key form. [PDI]
The first Save in UI Builder added `"code": ""` to each entry of an imported page. The key order was `message`, `code`, `comment`. [TEST]
That page came in by update set. A Table API insert adds the key at once, before any Save. [TEST]
The business rule "Extract translations from UX Macroponent" rebuilds the whole list on a Table API insert. Test UIBT-40 sent one of two messages. The stored list had both: [TEST]

```json
[{"message":"UIBM T40 translated button","code":"","comment":""},
 {"message":"UIBM T40 translated heading","code":"","comment":""}]
```

So the rule does not trust the value that was sent. The rule does not run on an update set commit or on a Fluent install. A generator must write the list itself for those two paths. [TEST] Chapter 18, section 18.6.3, has the evidence.
The instance also breaks the two claims above. 41 rows miss a message and 9 rows have a message twice. [PDI]
A new page has `[]`. [TEST]

### 4.12.2 root_component, root_component_config and root_component_definition

These three fields describe the root element. The root element is the web component that wraps everything in the macroponent.

`root_component` is a reference to `sys_ux_lib_component`. That table holds the web components that a browser can load. [PDI]
A component macroponent sets it. A page leaves it empty and gets its root from `extends`. [PDI] [GH] [SHARE]

`root_component_config` is JSON in a string field. It sets properties of the root element. [PDI]
A value of the form `@context/<name>` passes one property of the macroponent to the root element. [PDI] [SHARE]

| Record | `root_component_config` |
|---|---|
| A custom component | `{"theme":"@context/theme"}` [SHARE] |
| "Page Template" | `{"label":"@context/label","bare":"@context/bare","headingLevel":"@context/headerLevel", ...}` (full text in 4.13) [PDI] |
| A new page | empty [TEST] |
| Shipped "List" and "SRP Record" | `{"bare": true}` [PDI] |
| Other pages | `{}` or `{ }` [GH] [SHARE] |

`root_component_definition` is JSON in a string field. It holds facts about the root element. [PDI]

| Record | `root_component_definition` |
|---|---|
| A custom component with no slots | `{"availableSlots":[]}` [PDI] [GH] |
| A custom component with one slot | `{"availableSlots":["content"]}` [SHARE] |
| A custom component with three slots (Drawer, committed on 2026-11-28) | `{"availableSlots":["header","content","footer"]}` [TEST]. UI Builder 30.1.12 reads the slots from this field. The table `sys_ux_lib_component_slot` does not exist on this release (test UIBT-105). |
| "Page Template" | `{"dispatchedEvents":[{"apiName": ...}], "handledEvents":[{"apiName": ...}]}` (full text in 4.13) [PDI] |
| "Workspace App Shell" | `{"hasUtilityPanel": true}` [PDI] |
| A new page | empty [TEST] |

### 4.12.3 bundles

A bundle is a packaged set of a controller, member components and event targets. UI Builder adds the set to a page as one unit. [GH]
The field `sys_ux_macroponent.bundles` lists the bundle instances of the page. [PDI]

```json
[{"definitionId":"50436e784311311011d75aaa3ab8f296","instanceId":"modelessdialog_1","name":"Modeless dialog 1","useByReference":false}]
```

| Key | Meaning |
|---|---|
| `definitionId` | The `sys_id` of a `sys_ux_macroponent` row with category `bundle` or `modeless_dialog_bundle`. [PDI] |
| `instanceId` | The id of this instance on the page, for example `form_1`, `recordlist_1`, `modelessdialog_1`. [GH] [SHARE] [PDI] UI Builder 30.1.12 writes a counter for the page: `_1`, then `_2` (tests B1-08 and B1-10). [TEST] |
| `name` | A label. Some rows leave it out. [SHARE] The builder writes it: "Form 1", "Record list 1", "Modeless dialog 1". [TEST] |
| `useByReference` | `false` in every example. [GH] [SHARE] [PDI] The builder writes `false` (test B1-10). [TEST] What `true` does is not known. [UNSURE] |

We checked three definition ids on the instance. [PDI]

| `definitionId` | `sys_ux_macroponent.name` | `category` | Scope |
|---|---|---|---|
| `50436e784311311011d75aaa3ab8f296` | Modeless dialog | `modeless_dialog_bundle` | `sn_uibtk_uxfassets` |
| `69785d8f4725211030576848946d43e3` | Record List | `bundle` | `sn_now_list_common` |
| `d6c0f4f531825510f8773d3775164e01` | Form Record Page | `bundle` | `sn_record_page` |

The Share notes did not know which table holds a bundle definition. The instance answers it: `sys_ux_macroponent`. [PDI]

The members of an instance carry a tag with the same `bundleInstanceId`. [GH] [SHARE] [PDI]

| Where | Tag |
|---|---|
| A composition node | `"bundleLink":{"bundleInstanceId":"modelessdialog_1","elementType":"root","originalElementId":"modeless_dialog_default"}` [PDI] |
| Other composition nodes | The same with `"elementType":"member"`. [GH] [SHARE] |
| A data entry | `"bundleLinks":[{"bundleInstanceId":"modelessdialog_1","elementType":"controller","originalElementId":"modeless_dialog_controller"}]` [PDI] |
| An event target | `"bundleLinks":[{"bundleInstanceId":"form_1","elementType":"eventMappingTarget"}]` [GH] |

`elementType` values seen: `root`, `member`, `controller`, `eventMappingTarget`. [GH] [SHARE] [PDI]
A Save in UI Builder 30.1.12 writes `[]` to an empty `bundles` field. Five tests saw this: UIBT-04, UIBT-20, UIBT-32, UIBT-40 and UIBT-41. [TEST]
`originalElementId` is the id of the element inside the bundle definition. That reading comes from the name. Test B1-10 fits it: one member has the `elementId` `modalcontainerviewport` and the `originalElementId` `modalContainerViewport`. [TEST]

Test B1-10 added the Form bundle in UI Builder 30.1.12. [TEST] The builder wrote this entry:

```json
[{"definitionId":"d6c0f4f531825510f8773d3775164e01","instanceId":"_1","name":"Form 1","useByReference":false}]
```

It wrote `bundleLink` on 7 nodes, `bundleLinks` on the controller `record` and `bundleLinks` on each target of the 5 controller event mappings. Removing the preset of a member, or deleting a member, does not change `bundles`. The `bundleLink` of a member stays when its preset is removed. Chapter 8, section 8.5.10, has every step.

### 4.12.4 form_factors

The field holds a JSON object of named width queries. The default is `{}`. [PDI]
A new page from UI Builder has one entry. [TEST] Test B1-11 made this exact: a page made with **Build responsive** has the one entry below. A page made with **Build without responsive** has `{}`. [TEST]

```json
{
    "custom_ff_1": {
        "max-width": 640,
        "reference": "macroponent"
    }
}
```

Some pages have two entries: `custom_ff_1` with `max-width` 640 and `custom_ff_2` with `max-width` 320. [PDI] [GH]
Some components have only `custom_ff_2`, with `max-width` 640. [PDI]
`max-width` is the only condition seen. [PDI] [GH] It is also the only condition that worked in test UIBT-118: an entry with `min-width` 1000 never matched. Other keys were not tried. [TEST] [UNSURE]
`reference` is `macroponent` in every `form_factors` example of the samples. [PDI] [GH] [TEST]
The GitLab note reads that value as "measure the width of the page, not of the browser window". [GH] Test UIBT-118 confirms it. [TEST]

| `reference` | What it measures | Evidence |
|---|---|---|
| `macroponent` | The width of the page element | [TEST] UIBT-118 |
| `page` | The width of the browser window | [TEST] UIBT-118 |
| no `reference` key | Nothing. The entry never matches. | [TEST] UIBT-118 |

The proof was one arrangement. The window was 1198 px wide, and the page element was 600 px wide. The entry with `macroponent` switched. The entry with `page` did not. [TEST]
So `page` is a second working value of `reference` in `form_factors`.

Grammar of the field: [TEST] [GH]

| Key | Type | Meaning |
|---|---|---|
| `<queryId>` | object | One named width query. The ids that UI Builder writes are `custom_ff_<n>`. `<n>` is the next free number, not the order of width (test B1-11). |
| `<queryId>.max-width` | number | The query matches at this width or below. Values seen: 640 and 320. Test B1-11 added 900. |
| `<queryId>.reference` | string | `macroponent` in every example. |

Four places of the same record use a key of `form_factors` as `queryId`. [SHARE] [TEST] [GH]

| Place | Shape | Evidence |
|---|---|---|
| `layout.queries[]` of the page | `{"layout":{...},"queryId":"custom_ff_1"}` | [TEST] [GH] |
| `composition[].styles.queries[]` | `{"queryId":"custom_ff_1","value":{"height":"auto"}}` | [SHARE] [GH] |
| A `CLIENT_RESPONSIVE_QUERY` typed value | `{"queryId":"custom_ff_2","value":{...typed value...}}` | [GH] |
| The name of a transform client script | `<elementId>/<queryId>/<property>` | [GH] |

A node layout in `overrides.layout.queries[]` does not use a `queryId` in our files. It holds an inline `query` object such as `{"max-width":640}`. [SHARE] [GH]
The column layout of UI Builder writes that form on every column section. [GH]

Three kinds of `queryId` exist. [PDI] [GH]

- A key of `form_factors`, such as `custom_ff_1`.
- A built-in id, `now_small` or `now_medium`. Pages use these ids while `form_factors` is `{}`. See Chapter 7 (7.6). Test B1-11: `now_medium` is the Medium breakpoint (1280px and below). `now_small` is the Small breakpoint (500px and below). Neither is a key of `form_factors`. A responsive page uses them next to its `custom_ff_<n>` keys. [TEST]
- `now_default`, which stands for the default value. It occurs in script names and in `sys_ux_diagnostic_rule_dismiss.dismiss_targets`. [GH]

**Where the values come from: auto reflow rules.** Two platform tables hold default rules for narrow screens. [PDI]
Both tables are in the package "UX Framework". Chapter 7 covers the responsive layout.

| Table | Label | Rows | Fields |
|---|---|---|---|
| `sys_ux_auto_reflow_engine` | UX Auto Reflow Engine | 1 | `name`, `active`, `default`, `description` [PDI] |
| `sys_ux_auto_reflow_rule` | UX Auto Reflow Rule | 18 | `name`, `active`, `component`, `max_width`, `css`, `property_values`, `reflow_engine`, `description` [PDI] |

The one engine row is "Default Reflow Engine". It has `default` `true` and `active` `true`. [PDI]
Each rule points to one component in `sys_ux_auto_reflow_rule.component`, a reference to `sys_ux_macroponent`. [PDI]
Of the 18 rules, 15 have `max_width` 640, two have 320 and one has 500. [PDI]

The rule "Default rule for Page" points to the Page Template record `19be392623033300f4b4c50947bf65ba`. [PDI]
Its `max_width` is 640. Its `css` field holds this JSON. [PDI]

```json
{
    "display":"flex",
    "reference":"page",
    "styles":{
        "flex-direction":"column",
        "min-width":null,
        "height":"auto"
    }
}
```

The three `styles` values are the same as `layout.queries[0].layout.styles` of a new page. The width 640 is the width of `custom_ff_1`. [PDI] [TEST]
So "Build responsive" seems to copy this rule into the new page as the form factor `custom_ff_1`. No source states that. [UNSURE] Test UIBS-03 confirms the stored result: "Build responsive" writes `custom_ff_1` with these styles, and "Build without responsive" writes neither. [TEST] The source of the values is still not proven.

Test UIBT-42 wrote the responsive form by hand. [TEST] `form_factors` was `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}`. `layout.default` was a flex row with two Headings. `layout.queries[0]` had `queryId` `custom_ff_1` and a flex column with the same two items. At 1800 px the Headings were in one row. At 606 px and at 500 px they were in one column. So the layout switches at the `max-width` of the form factor. The 606 px check used a real browser tab. The 500 px check used an iframe.

The breakpoint menu of the editor in UI Builder 30.1.12 has four entries. [TEST]

| Entry | Width |
|---|---|
| Default (Primary) | 1281 px and up |
| Medium (1280px) | 1280 px and below |
| Custom (640px) | 640 px and below; this is `custom_ff_1` |
| Small (500px) | 500 px and below |

Test UIBT-118 proved that Medium and Small are the query ids `now_medium` and `now_small`. [TEST] With `form_factors` = `{}`, `now_medium` switched between 1280 and 1281 px, and `now_small` switched between 500 and 501 px. When both match, `now_small` wins. [TEST]
The rules use `"reference":"page"`. That is a second value of the key `reference`, but in a rule and not in `form_factors`. [PDI]

Other rules give a component new property values. The rule for Resizable panes sets `singleColumn` to `true`. The rule for Toolbar sets `horizontal` to `true`. [PDI]
The rules for Containers and Repeaters add `itemStyles` with `min-width` `null` and `height` `auto`. [PDI]
The Tabs rules are in 4.3.5.

The field `sys_ux_macroponent.disable_auto_reflow` is `true` on 56 macroponents of the instance. [PDI]
A node layout can carry its own flag `"disableAutoReflow": true` (see 4.7.1). [SHARE] [GH]
Test UIBT-118 tested the case of a `false` flag and no `queries`. [TEST] Auto reflow applies: flex rows become columns at 640 px and below. With the flags `true` the rows stay rows. The test set three flags together: the page field, the screen field and the node layout key. It did not split them.
Test AD2027 split two of them. [TEST AD2027] With `true` on the screen and `false` on the macroponent, at 390 px, the rows of the page stayed rows, but the rows and a grid inside a Custom modal became columns. With `true` on both, the modal kept its rows too. The node layout key alone is not tested. [UNSURE]

### 4.12.5 style_config

The field holds a JSON object of named style classes. The default is `{}`. [PDI]

```json
{
    "classes": [
        {"default": {"base": {}}, "name": "display-chat-shell"},
        {"default": {"base": {"display": "none"}}, "name": "hide-chat-shell"}
    ],
    "rules": []
}
```

That example is the "Workspace App Shell" record. [PDI]
A page example has the class `sub-text-style-class-when-no-sso-plugin` with `{"color":"RGB(var(--now-color--neutral-5))"}` under `default.base`. [PDI]
`rules` is `[]` in most rows. [PDI]
On the instance, 45 rows have a `style_config` with `classes`. 3 of them have a filled `rules` list. [PDI]
One is "Hardening Score Comparison default" (`cad476c493ab0210d08813473289188d`). [PDI]

```json
"rules":[{"rule":".style-rule-1","styles":{}}]
```

So an entry of `rules` has a `rule` (a CSS selector) and a `styles` object. [PDI]
No GitHub or Share record has `classes` or `rules`. [GH] [SHARE]
A node picks a class with its `styleClass` key (see 4.4.7). [PDI]

### 4.12.6 ext_controller_dep

The field holds a JSON array. Each entry names one controller that the macroponent expects from the page that hosts it. [PDI]

```json
[{"controllerSysId":"6de5e4974343611017b739603ab8f2c1","eventMappings":[],
  "label":"Get Related Items Data Controller","name":"getRelatedItemsDataController"},
 {"controllerSysId":"07811f1077a31110960ced43ba5a9949","eventMappings":[],
  "label":"Map Search Filter UI Controller","name":"mapSearchFilterController"}]
```

That example is the `ui_controller` macroponent "Unified Map Timeline". [PDI]

| Key | Meaning |
|---|---|
| `controllerSysId` | The `sys_id` of the needed controller. [PDI] |
| `name` | The name of the dependency. It has the form of the keys in `data[].dependencies` on a host page. [PDI] [GH] |
| `label` | A label. [PDI] |
| `eventMappings` | Event mappings on the events of that controller, in the shape of 4.5. [PDI] |

The bundle "Guided Layout" has an entry for the Form controller `029f04e053610110ac9bddeeff7b1294` with event mappings. [PDI]
No page in `sn_sow*` scopes fills this field. [PDI]
The `name` is the key in `data[].dependencies` of the host page. Read-only case UIBT-135 checked all rows. [PDI] 18 rows fill `ext_controller_dep`, with 20 entries. 64 data entries on the instance have a `dependencies` object that is not empty. 69 of their 70 keys equal a `name` in the `ext_controller_dep` of the controller's macroponent. [PDI] Example: "Record Page" needs `gform`, and 19 pages have `{"gform":"record"}`. In 53 cases the value is the `elementId` of a data entry in the same row. One key does not match: `unifiedMapTimeline` on one "Map Search Filter" entry. [PDI]

### 4.12.7 output_prop_mapping

The field holds a JSON object. Each key is an output name. Each value is a typed value. [PDI] [GH]
A controller uses it to publish values to the page. [GH]

```json
{"currentScreenNumber":{"type":"STATE_BINDING","binding":{"address":["currentScreenNumber"]}},
 "canGoNext":{"type":"STATE_BINDING","binding":{"address":["canGoNext"]}}}
```

That example is a custom controller in a community repo. The notes shorten it. [GH]
A shipped controller maps outputs from state, from its own props and from formulas. [PDI]

```json
{"aiPluginActive":{"type":"BINARY","operation":{
    "left":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["ui_generation_init_1","output","pluginActive"]}},
    "operator":"EQUAL","right":{"type":"JSON_LITERAL","value":true}}},
 "allRecords":{"type":"CONTEXT_BINDING","binding":{"address":["allItems"],"category":"props"}},
 "displayMode":{"type":"STATE_BINDING","binding":{"address":["displayMode"]}}}
```

That example is the start of the controller "UIB Homepage". [PDI]
The page reads an output as `DATA_OUTPUT_BINDING` with the address `[<controller elementId>, <output name>]`. [GH] [PDI]
No page fills this field. [PDI]

### 4.12.8 state_persistence_config

The field holds a JSON array. Some pages hold `[]`. [PDI]
The "List Controller" macroponent has a filled value. [PDI]

```json
[{"name":"query","delegateToComponent":true,
  "persistTo":{"type":"JSON_LITERAL","value":"URL"},
  "stateMapping":"query"},
 {"name":"currentPage","delegateToComponent":true,
  "persistTo":{"type":"CLIENT_TRANSFORM","transform":{"operator":"IF",
     "operands":{"type":"LIST_CONTAINER","container":[
        {"type":"CONTEXT_BINDING","binding":{"address":["enableInfiniteScroll"],"category":"props"}},
        {"type":"JSON_LITERAL","value":0},
        {"type":"JSON_LITERAL","value":"URL"}]}}},
  "stateMapping":"currentPage"}]
```

The record has four entries: `currentPage`, `query`, `rowLimit` and `groupBy`. The example shows two. [PDI]
`URL` is the only target value seen in `persistTo`. [PDI]
No source states the effect of each key. Test UIBT-134 found the effect of two keys on a page. [TEST]

| Key | Effect | Evidence |
|---|---|---|
| `name` | The name of the client state parameter to keep | [TEST] UIBT-134 |
| `persistTo` = `URL` | Each change of the parameter rewrites the address. The value goes into the URL parameter `__state__`. On load, the page restores the parameter from it. | [TEST] UIBT-134 |
| `delegateToComponent` | No difference on a page between `true` and `false` | [TEST] [UNSURE] |
| `stateMapping` | Always equal to `name` in the test and in the stock row | [UNSURE] |

**The `__state__` URL parameter.** [TEST]

- The address becomes `/now/<path>/<route>/params/__state__/b64~<base64>`.
- The base64 text is JSON, keyed by the sys_id of the `sys_ux_screen` row: `{"<sys_ux_screen sys_id>":{"_":{"counter":1,"word":"wx"}}}`.
- A load of that URL restores the listed parameters. A parameter with no entry in `state_persistence_config` starts again at its initial value.
- A plain URL parameter does not set the state. `/params/counter/7/word/zz` changed nothing.
- "List Controller" is the only shipped row with a filled `state_persistence_config`. [PDI]

### 4.12.9 associated_types, extension_point, da_relay_models, required_sys_props

`associated_types` is a list of `sys_ux_macroponent_type` `sys_id` values. [PDI]
The table `sys_ux_macroponent_type` has 23 rows on the instance. Each row has `name`, `label` and `api_name`. [PDI]

| `sys_id` | Label | Seen on |
|---|---|---|
| `a094b3d2773210106e224a2a69106123` | Shared Page | Pages "Knowledge View" and "Compare Article Versions" [PDI] |
| `33099ec073000010f7353c78caf6a705` | Record Aware | Pages "Record" (`sn_uib_base_aw`) and "Catalog Item", and some components [PDI] |
| `d8899a0473000010f7353c78caf6a750` | Core | Custom components [PDI] [SHARE] |
| `c1251a89db4c1010793ddf6b5e96199c` | Landing Page | Components such as "Heading" and "Image" [PDI]. Custom components [SHARE] [GH] |

The `api_name` values of the four rows are `global.shared-page`, `global.record-aware`, `global.core` and `global.landing-page`. [PDI]

A video shows the value "Shared page" on a page definition. [VID SfudBJygD7g 23:16]
A new page has an empty list. [TEST]

`extension_point` is a reference to `sys_ux_extension_point`. A sub page sets it to join a page collection. See 4.14.4. [PDI] [GH]

`da_relay_models` is a list of `sys_declarative_action_model_definition` `sys_id` values. [PDI]
The component "Related Records" holds `d91731a9534723003eddddeeff7b121c`, the model "Related List". [PDI]
The component "Record Page Tabs" holds that id and `15920e6d534723003eddddeeff7b1244`. [PDI]
The help text says the macroponent relays client actions of these models as its own dispatched events. [PDI]

`required_sys_props` is a plain string. Four pages in scope `sn_ne_menu_editor` hold `glide.installation.production,instance_name`. [PDI]
The four pages are "Dashboard default", "List", "Record" and "New record". No other macroponent fills the field. [PDI]
A page reads those properties with a `CONTEXT_BINDING` of category `sysprops`. See 4.3.2. [PDI]
The four pages hold 8 such bindings, for example with the address `["instance_name"]`. [PDI]

## 4.13 How a page extends the Page Template

Almost every page that UI Builder makes has `extends` set to `19be392623033300f4b4c50947bf65ba`. [TEST] [GH] [SHARE]
That record is the macroponent "Page Template". [PDI]
On the instance, 1550 macroponents extend it. [PDI]
591 of 592 `category=page` records in the files extend it. [GH] [SHARE] [TEST]

Pages can extend other templates. [GH] [PDI]

- One GitHub page, "INCATech Help Desk", extends "Dashboard Template" (`33f0d274b7321010f1feb81cde11a969`, scope `sn_uxf_dashboard`). Its `composition` is `[ ]`. [GH]
- 74 instance pages extend "Base" (`814b032ec7653010bfbaf89f51c2608b`, scope `sn_playbook_exp`). One is "UM Preview app upgrade UI". [PDI]
- 3 instance pages extend "Technical dashboard template". 3 more extend other components. 4 have `extends` empty. [PDI]

These counts cover the 1509 instance pages that have a filled `composition`. [PDI]
A generator still writes the Page Template id (rule 3 in 4.17).

Other parents also exist for other kinds of record. [PDI]

| `extends` target | Rows |
|---|---|
| empty | 2020 |
| Page Template | 1550 |
| Base | 74 |
| Component Template | 40 |
| sn-par-visualization-base | 20 |
| UXR Base Experience Shell | 12 |
| UXR Blank AppShell (DEPRECATED) | 5 |
| UXR Base Unified AppShell | 3 |

An app shell extends another app shell. "Workspace App Shell" extends "UXR Base Experience Shell". [PDI]

### 4.13.1 The Page Template record

| Field | Value on "Page Template" |
|---|---|
| `sys_id` | `19be392623033300f4b4c50947bf65ba` [PDI] |
| `category` | `component` [PDI] |
| `sys_scope` | `global` [PDI] |
| `sys_policy` | `read` [PDI] |
| `extends` | empty [PDI] |
| `root_component` | `7a0345fb396f25924ed95fca57bc899c`, the `sys_ux_lib_component` `now-uxf-page` [PDI] |
| `composition` | `[]` [PDI] |
| `layout` | `{}` [PDI] |
| `data`, `state_properties`, `internal_event_mappings` | empty [PDI] |
| `schema_version` | empty [PDI] |
| `handled_events` | 4 ids: `49fe7d575f983bb3f8eea3fa8d40694c`, `1ec283e2d558a88b2ffcb09147b04e70`, `e1270f814da9399ec7c51a2cf36ecfa8`, `0404f68486f1baab1dc7ef2a27a3de50` [PDI] |
| `dispatched_events` | 5 ids: `00ff54220f3f59e59e1bf4872fb67ca9`, `6288f9404ccdc73d40f5d3b13100ffb5`, `76871bd3cc986e3342598c3f4936c68b`, `be9e9ddc2cc6a561a6fe2ab70995023a`, `b94818a0cc2cebbe41369181e4c8d6a6` [PDI] |

Its `props` declare 7 properties. [PDI]

| `name` | `label` | `fieldType` | `defaultValue` | Notes |
|---|---|---|---|---|
| `label` | Label | `string` | `""` | "Heading for the page". `typeMetadata` has `translatable: true`. |
| `bare` | Bare | `boolean` | `true` | "Toggling pre-bundled styling for the component". |
| `scrollable` | Scrollable | `choice` | `"y"` | Choices `y` Vertical, `x` Horizontal, `both` Both, `none` None. |
| `headerLevel` | Header Level | `string` | `"1"` | The heading level of the page heading. |
| `headingOnlyVisibleToScreenReaders` | Heading level only visible to screen readers | `boolean` | `false` | |
| `interceptNotifications` | Intercept notifications | `boolean` | `false` | The page handles or hides notifications itself. |
| `propagateNotifications` | Propagate notifications | `boolean` | `false` | A parent page handles the notifications. |

Every entry has `valueType` `"string"`. [PDI]

Its `root_component_config` passes each property to the root element. [PDI]

```json
{"label":"@context/label","bare":"@context/bare","headingLevel":"@context/headerLevel","headingOnlyVisibleToScreenReaders": "@context/headingOnlyVisibleToScreenReaders","interceptNotifications":"@context/interceptNotifications","propagateNotifications":"@context/propagateNotifications", "scrollable": "@context/scrollable"}
```

Note one rename: the property `headerLevel` feeds the root attribute `headingLevel`. [PDI]

Its `root_component_definition` names the events of the root element. [PDI]

```json
{
  "dispatchedEvents": [
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#NOTIFICATIONS_UPDATED"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#NOTIFICATION_ACTION_CLICKED"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#LOADING_STATUS_CHANGED"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#LOADER_ACTION_CLICKED"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED"}
  ],
  "handledEvents": [
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS"},
    {"apiName": "sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE"}
  ]
}
```

### 4.13.2 What the page gets from the parent

The page record does not repeat these values. A new page has empty `root_component`, `root_component_config` and `root_component_definition`. [TEST]
Its `props` is `[]`. It does not list the 7 template properties. [TEST]

Three facts show that the page still has them.

- The variant record `sys_ux_screen.macroponent_config` sets the 7 template properties for a new page. [TEST]
- Pages send the four handled events of the template, such as `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS`, as `EVENT` targets. [GH] [SHARE]
- Pages use the dispatched event `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` as a key of `internal_event_mappings`. [GH] [PDI]

Two of the template `handled_events` ids match ids that pages write in `event.sysId`. `49fe7d57...` is ADD_NOTIFICATIONS and `0404f684...` is SET_LOADING_STATE. [PDI] [SHARE]

The `macroponent_config` that UI Builder wrote for the new page was this. [TEST]

```json
{
    "bare": {"type": "JSON_LITERAL", "value": true},
    "headerLevel": {"type": "JSON_LITERAL", "value": "1"},
    "headingOnlyVisibleToScreenReaders": {"type": "JSON_LITERAL", "value": false},
    "interceptNotifications": {"type": "JSON_LITERAL", "value": false},
    "label": {"type": "JSON_LITERAL", "value": ""},
    "propagateNotifications": {"type": "JSON_LITERAL", "value": false},
    "scrollable": {"type": "JSON_LITERAL", "value": "y"}
}
```

A page can also set a root property in its own `root_component_config`. The shipped List page has `{"bare": true}`. [PDI]

**`root_component_config` wins over `sys_ux_screen.macroponent_config`.** Test UIBT-122 proved the join rule on four pages. [TEST]

| `sys_ux_macroponent.root_component_config` | `sys_ux_screen.macroponent_config` | `label` shown |
|---|---|---|
| `label` "LABEL FROM PAGE" (plain value) | `label` "LABEL FROM SCREEN" | LABEL FROM PAGE |
| `label` "LABEL FROM PAGE" | only `scrollable` | LABEL FROM PAGE |
| `label` as a `JSON_LITERAL` object | only `scrollable` | The typed label of the page |
| empty | `label` "LABEL FROM SCREEN" | LABEL FROM SCREEN |

- The rule is: the page value first, then the screen value, key by key. [TEST]
- A plain value and a typed value both work in `root_component_config`. [TEST]
- The test did not isolate the default of the Page Template. [UNSURE]
- At run time, `api.context.props` holds the root values of the screen and `nowMacroponentSysId`. [TEST]

A page's own `props` entries carry `"inherited": false` in newer files. [SHARE]
No file in our evidence has an entry with `"inherited": true`. [GH] [SHARE] The instance has one such row (read-only case UIBT-135). [PDI] It is "Data Manager Policies" (`36c810d953943110fdadddeeff7b128e`), with `category` = `ui_controller` and an empty `extends`. Two of its four props have `"inherited": true`: `selectedTabIndex` and `subSelectedTabIndex`. So the value exists on a controller macroponent, not on a page. [PDI]

## 4.14 How viewports and modals nest

A viewport is a node where another page renders. The other page is a full macroponent of its own.
The link from the inner page to the viewport is not in the macroponent of the outer page. It is in a route. [PDI]

![A page hosts sub pages through viewport nodes. Routes make the link.](../diagrams/ch04-nesting.svg)

### 4.14.1 The link

A route is a `sys_ux_app_route` row. Chapter 3 covers the table. Two of its fields make the nesting. [PDI]

| Field | Value for a nested route |
|---|---|
| `sys_ux_app_route.parent_macroponent` | The `sys_id` of the outer macroponent. |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | The `elementId` of the viewport node inside the outer macroponent. |

The route decides. The screen of a nested page can name either parent. Test UIBT-117 proved it. [TEST]

- In test UIBT-12 the route named the parent page in `parent_macroponent`. The `sys_ux_screen` row of the child named the Workspace App Shell there. The nested page worked. The nested screens of Service Operations Workspace have the same form. [TEST] [PDI]
- UI Builder writes the parent page in both rows (test B1-15). [TEST]
- Both forms load into the viewport with the same handler. `sys_ux_screen.parent_macroponent` made no difference at runtime. The builder-made sub-pages load too. [TEST]
- **One sub-page under two parents did not work.** Test OPS-1 used one inner macroponent for the viewports of two pages. It had two `sys_ux_screen` rows, with two different values in `parent_macroponent`. The sub-page loaded under the first page. The viewport of the second page said "No content available." [TEST] A macroponent, a screen and a route of its own for each parent worked. The cause is not proven. [UNSURE]

So the rule "route and screen name the same parent" is strict for a top-level page only.

The route then leads to a screen collection, a screen and the inner macroponent, as for any page. [PDI]

Real examples from Service Operations Workspace: [PDI]

| Outer macroponent | Viewport `elementId` | Nested route |
|---|---|---|
| Service desk landing page PAR SNC | `viewport_xio` | `announcement` |
| Service desk landing page PAR SNC | `viewport_dbh` | `quick-link` |
| Service desk landing page PAR SNC | `viewport_usi` | `upcoming-task` |
| Record Page Tabs | `ckiiwfdnffoaaaabbbbddghhdamgvmbbbba` | `incident-overview`, `sow-playbook` |
| Record Information | `modal_viewport` | `sowformmodal`, `sowformmodalv2`, `additional-collaborators` |
| Workspace App Shell | `wsSidepanel` | `notificationtray` |
| Workspace App Shell | empty | `home`, `record`, `list` and 29 more |

A route with the app shell as parent and an empty element id renders in the main content area. [PDI]
Service Operations Workspace has 85 routes. Of these, 32 have "Workspace App Shell" as parent and no element id. [PDI]
A further 51 routes name an element id. [PDI]
The instance note counts 52 nested routes. It does not say how it counted. [PDI]

Five of these routes seemed to have no parent macroponent, and they still name an element id. The ids are `contextual_sidebar` and `modalContainerViewport`. [PDI]
A later read corrects this for two of them. [PDI] The routes `collaborate` and `requestor-info` do not have an empty parent. Their rows and their screens store the parent sys_id `fc319b36537030102d05ddeeff7b12bd`. No `sys_ux_macroponent` row on dev435256 has that sys_id.
Test UIBT-117 tested what such a route does. [TEST] It made two routes for the viewport `contextual_sidebar` of a record page. One had an empty parent. One had a parent sys_id that no row has. Neither added a tab. The route of test UIBT-64, which names the page, does add a tab.
So there is no app-level rule that resolves a route with no parent. The route must name the page. [TEST] This holds for `contextual_sidebar`. Test UIBT-205 found the same for `modalContainerViewport`. [TEST] A route with an empty or dangling parent did not open in the modal. With two routes of one `route_type`, the modal used the route that names the page, and the URL used the plain route (chapter 3, section 3.8).

### 4.14.2 Viewport node kinds

| Node | `definition` | Typical `propertyValues` |
|---|---|---|
| Plain viewport | `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}` | `pageCollectionMode` [PDI]; written by hand in test UIBT-12 with `pageCollectionMode` = `false` [TEST] |
| Tab viewport | `{"id":"b324da974cef96f2db1d484cfeda4e3e","type":"MACROPONENT_VIEWPORT"}` (Tabs) | `activeRoute`, `defaultRoute`, `items`, `selectedTab`, `selectedTabIndex`, `position` [SHARE] [PDI] |
| Modal viewport | `{"id":"61c315e9ccb8970546c30f3e2da41a32","type":"MACROPONENT_VIEWPORT"}` (Viewport Modal) | `bare`, `contents`, `defaultRoute`, `disableDismiss`, `displayOptions`, `dynamicTabData`, `size` [PDI] [GH] |
| App shell viewport | `{"id":"7e8779c3f2210eae87319409e1fefeb4","type":"MACROPONENT_VIEWPORT"}` (Canvas placeholder viewport) | `options`, `preload`, `activeParentId` [PDI] |

The default id of a new Viewport component is `viewport_1` or `viewport_` plus three letters. [VID 2EV9klT590g 31:02] [PDI]

![A Viewport component selected on the SOW Record page. Its ID is `modalContainerViewport`. The Configure tab lists "Page collections".](../images/req-ch04-05.jpg)

A real plain viewport, from the page "Service desk landing page PAR SNC": [PDI]

```json
{"definition":{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"},
 "elementId":"viewport_1","elementLabel":"AI worker","eventMappings":[],
 "isHidden":{"type":"STATE_BINDING","binding":{"address":["hideAIWorkers"]}},
 "preset":null,
 "propertyValues":{"pageCollectionMode":{"type":"JSON_LITERAL","value":false}},
 "slot":null,"styles":null}
```

A real modal viewport on the shipped List page: [PDI]

```json
{"definition":{"id":"61c315e9ccb8970546c30f3e2da41a32","type":"MACROPONENT_VIEWPORT"},
 "elementId":"modalContainerViewport","elementLabel":"Modal Container (Viewport)",
 "eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":""},
 "isNonDestructive":false,"overrides":{},
 "propertyValues":{
   "bare":{"type":"STATE_BINDING","binding":{"address":["bare"]}},
   "contents":{"type":"STATE_BINDING","binding":{"address":["contents"]}},
   "defaultRoute":{"type":"JSON_LITERAL","value":"list_modal_page"},
   "disableDismiss":{"type":"JSON_LITERAL","value":false},
   "displayOptions":{"type":"STATE_BINDING","binding":{"address":["displayOptions"]}},
   "dynamicTabData":{"type":"JSON_LITERAL","value":""},
   "size":{"type":"JSON_LITERAL","value":"md"}},
 "slot":null,"styles":{}}
```

The node reads three state parameters: `bare`, `contents` and `displayOptions`. [PDI]
A page opens a route in that viewport with a relay event. The payload keys include `viewportElementId`, `viewportRoute`, `viewportFields` and `viewportParams`. [SHARE]
The screen maps the relay to `sn_canvas_core.MODAL_SELECTED`. [SHARE]

So two kinds of modal exist. [PDI] [SHARE]

| Kind | Content | Opened with |
|---|---|---|
| Custom modal (definition "Custom", 4.4.11) | Child nodes inside the same page. | A payload with `modalId` set to a selector. |
| Viewport modal (definition "Viewport Modal") | Another page, through a nested route. | A payload with `viewportRoute` and its fields. [UNSURE for the exact keys needed] Test UIBT-205 opened `modalContainerViewport` of a copied Record page with three node properties: `bare` = true, `displayOptions` = `{size:'md'}`, `contents` = `{route, fields:{}, params:{}}`. [TEST] |

### 4.14.3 Tab viewports and items

A tab viewport has a list `items`. Each item is one tab. [GH] [SHARE] [PDI]

```json
[{"icon":"hammer-payload-outline","id":"custom_apps_tab",
  "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Custom"}},
  "order":100,"type":"local"},
 {"icon":"document-certificate-outline","id":"store_apps_tab",
  "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Store"}},
  "order":200,"type":"local"}]
```

| Item key | Meaning | Values |
|---|---|---|
| `id` | The id of the tab. | A name such as `custom_apps_tab`, or a random string such as `cl1kajg2y015e3f71kyb7f5qr` [SHARE] [PDI] |
| `label` | A typed value for the tab label. | `JSON_LITERAL` or `TRANSLATION_LITERAL` [GH] [PDI] |
| `order` | The sort order. | 0, 100, 200, 300 [PDI] |
| `icon` | An icon name, `""` or `null`. | [SHARE] |
| `type` | The kind of tab. | `local`, `template`, `extension_point` [GH] [PDI] |
| `conditional` | A typed value. The tab shows when it is true. | `{"type":"JSON_LITERAL","value":null}` or a `BINARY` [PDI] |
| `extensionPoint` | For type `extension_point`, the `sys_id` of a `sys_ux_extension_point` row. Else `null`. | `493dc40c43fa2110f20fff53e9b8f238` [PDI] |
| `repeatWith` | One item in "SRP Record" has `"@state.RelatedRecordTabs"`. | [PDI] |
| `actions` | A list of `{icon, id, label, tooltipString}`. | 2 items in 2 GitHub pages, 9 items in 8 instance rows [GH] [PDI] |
| `colors` | A list of color strings. | The same items [GH] [PDI] |
| `isDraggable`, `isExpanded`, `isSelected` | Booleans. | The same items [GH] [PDI] |
| `modifierLabel` | A string. | The same items [GH] [PDI] |
| `count` | A typed value. | 4 items in 2 instance rows [PDI] |
| `routeType` | Only on the item copy in `propertyValues.activeRoute`. See 4.3.6. | 46 values in 24 GitHub pages [GH] |

`icon` can also be a typed value: 28 items in 16 instance rows, for example row `0838fdc2ff1c721096b3ffffffffffa2`. [PDI]
A real item with the six extra keys is on "Deliverable Record Page" (`d80f6dbd473a75505d6c8fd4f16d437d`). The example shortens it. [GH]

```json
{"actions":[{"icon":"sliders-outline","id":"SN_UIB_LOCAL_TAB_SETTINGS#CLICKED","label":"Settings","tooltipString":"Settings"}],
 "colors":["rgb(var(--now-color--neutral-18))"], ...}
```

We do not know what writes the six extra keys. A generator should leave them out. [UNSURE]

The content of a tab is a child node of the viewport. The child points to its tab in one of two ways. [GH] [SHARE]

- The child has `"slot":"<item id>"`. [GH] [PDI]
- The child has an `elementId` equal to the item id. [SHARE]

A real item with a condition on an experience page property: [PDI]

```json
{"conditional":{"type":"BINARY","operation":{
    "left":{"type":"CONTEXT_BINDING","binding":{"address":["relatedListLayout"],"category":"app"}},
    "operator":"NOT_EQUAL",
    "right":{"type":"JSON_LITERAL","value":"horizontal"}}},
 "extensionPoint":null,"icon":null,"id":"cl1kali8f01683f712up7uv9s",
 "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"RelatedList"}},
 "order":300,"type":"template"}
```

A real item that brings in a page collection: [PDI]

```json
{"extensionPoint":"493dc40c43fa2110f20fff53e9b8f238","icon":null,"id":"cllamw8nu019t3b7s2xj330yv",
 "label":{"type":"JSON_LITERAL","value":"SOW - Record tabs left"},"order":0,"type":"extension_point"}
```

The child node for that item is a headless viewport in page collection mode. [PDI]

```json
{"definition":{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"},
 "elementId":"cllamwiinzaabbjjuddbhhszilacpim","elementLabel":"SOW - Record tabs left",
 "eventMappings":[],"extensionPoints":[],"isHidden":{"type":"JSON_LITERAL","value":null},
 "name":"SOW - Record tabs left","preset":null,
 "propertyValues":{"pageCollectionMode":{"type":"JSON_LITERAL","value":true}},
 "slot":"cllamw8nu019t3b7s2xj330yv","styles":null}
```

### 4.14.4 Extension points and sub pages

A page collection is a set of pages that other apps can add to. Its record is a `sys_ux_extension_point` row. [PDI] [VID nJF6zyjL0M0 39:25]
Chapter 8 covers the table.

A viewport node lists the page collections that it shows in `extensionPoints`. Two forms occur. [GH] [SHARE] [PDI]

Short form: [PDI]

```json
"extensionPoints":[
  {"controllerDependencyMap":{},"controllerElementId":"record","name":"SOW Record page modals","sysId":"2dc9d29a43372110361dff53e9b8f267"},
  {"controllerDependencyMap":{},"controllerElementId":"record","name":"Record page modals","sysId":"e38960c1c30301103581a5a1d840dd45"}]
```

With a controller map: [PDI]

```json
{"controllerDependencyMap":{"record":"record","sowrecordctrl":"SOWRecordCtrl"},
 "controllerElementId":null,"name":"SOW - Record tabs left","sysId":"493dc40c43fa2110f20fff53e9b8f238"}
```

Long form: [SHARE]

```json
{"appShell":"76a83a645b122010b913030a1d81c780","controller":"5865e308432021105571609dc7b8f23b",
 "controllerElementId":"list_controller","controllerName":"List Controller","inUse":false,
 "isControllerPresent":true,"name":"List Page Panes","subroutes":[],
 "sysId":"4d9e0c2143efa11041505119ebb8f270",
 "sysScope":{"displayValue":"now-list-commons","scopeName":"sn_now_list_common","value":"015dd2fa796d247253ef940e685b9ebd"},
 "type":"viewport"}
```

| Key | Meaning |
|---|---|
| `sysId` | The `sys_id` of the `sys_ux_extension_point` row. [GH] [PDI] |
| `name` | The name of the page collection. [PDI] |
| `controllerElementId` | The `data[].elementId` of the controller that the collection pages share, or `null`. [PDI] The key is absent on 27 instance entries and on 2 GitHub long-form entries. [PDI] [GH] |
| `controllerDependencyMap` | An object. It maps a controller name of the collection to a data `elementId` of this page. [PDI] |
| `appShell`, `controller`, `controllerName`, `inUse`, `isControllerPresent`, `subroutes`, `sysScope`, `type` | Extra keys of the long form. They copy facts of the extension point row. [SHARE] |

A page joins a collection from the other side in two ways. [PDI] [GH]

- Its route sets `sys_ux_app_route.extension_point`. On the instance, 137 routes do so. One instance note says 136. [PDI]
- Its macroponent sets `sys_ux_macroponent.extension_point`. On the instance, 71 macroponents do so. [PDI]

Of these 71 macroponents, 70 have category `sub_page`. One has category `page`: "Add Multiple Records" in the collection "Record page modals". [PDI]
All 71 extend "Page Template". [PDI]
Examples are "share-list" and "new-list-modal" in the collection "List page modals". [PDI]
**A collection page needs `sys_ux_app_route.extension_point`.** Test UIBT-117 tested four pages of one page collection at runtime. [TEST]

| Page | `sys_ux_app_route.extension_point` | `sys_ux_macroponent.extension_point` | Loads |
|---|---|---|---|
| `pcboth` | set | set | yes |
| `pcroute` | set | empty | yes |
| `pcmp` | empty | set | no |
| `pcnone` | empty | empty | no |

So the runtime needs the route field only. The macroponent field alone does not load the page. [TEST] A collection page is not a top-level URL: its route has no `app_config`, and the URL gives "Page not found". [TEST]
Test B1-15 shows what the builder writes. [TEST] For a page of a page collection it sets both fields. The macroponent has category `sub_page`. For a sub-page of a viewport it sets neither field, and the macroponent has category `page`.

UI Builder 30.1.12 writes a fourth form of the `extensionPoints` entry, with three keys and no `controllerElementId` (test B1-15): [TEST]

```json
"extensionPoints":[{"controllerDependencyMap":{"uibm_ctrl":"ace_default_controller_1"},
  "name":"UIBM S10 Collection","sysId":"282f895a83b41710d6401665eeaad3d7"}]
```

The key of the map is a `depKey` from `sys_ux_extension_point.controller_dependencies`. The value is the `elementId` of a `CONTROLLER` entry that the builder adds to `data`. A new Viewport node has `pageCollectionMode` `true`. **Replace with viewport** sets it to `false`.

## 4.15 The minimal page that UI Builder wrote

We made a page in UI Builder on dev435256 and read the update XML. [TEST]
The steps were: Create new page, "Create from scratch instead", name "Home", no URL parameters, variant "Home default", no audience, "Build responsive", Create. [TEST]
We added nothing to the page and never pressed Save. [TEST]
We ran the test in a scoped application and again in Global. [TEST]
Both runs wrote the same values in every field, apart from the ids, the times and the scope. [TEST]

![The top of the `sys_ux_macroponent` form of "Home default". Extends is "Page Template" and Category is "Page".](../images/req-ch04-01.jpg)

The macroponent record of the scoped run: [TEST]

| Field | Value |
|---|---|
| `sys_id` | `8942f0b183f01310d6401665eeaad34d` |
| `name` | `Home default` |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` (Page Template) |
| `schema_version` | `1.0.0` |
| `props` | `[]` |
| `required_translations` | `[]` |
| `layout` | The JSON in 4.7.5, first example |
| `form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` |
| `keyboard_shortcuts` | `{}` |
| `style_config` | `{}` |
| `disable_auto_reflow` | `false` |
| `composition` | empty |
| `data` | empty |
| `state_properties` | empty |
| `internal_event_mappings` | empty |
| `handled_events`, `dispatched_events` | empty |
| `root_component`, `root_component_config`, `root_component_definition` | empty |
| `associated_types`, `bundles`, `component_dependencies`, `da_relay_models`, `description`, `ext_controller_dep`, `extension_point`, `interactions`, `interfaces`, `macroponent_dependencies`, `output_prop_mapping`, `required_sys_props`, `state_persistence_config` | empty |
| `sys_name` | `Home default` |
| `sys_update_name` | `sys_ux_macroponent_8942f0b183f01310d6401665eeaad34d` |
| `sys_scope`, `sys_package` | `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) |
| `sys_policy` | empty |
| `sys_mod_count` | `0` |

In the Global run, `sys_scope` and `sys_package` were both `global`. [TEST]

The record element as UI Builder wrote it, with the system fields left out: [TEST]

```xml
<record_update table="sys_ux_macroponent">
  <sys_ux_macroponent action="INSERT_OR_UPDATE">
    <associated_types/><bundles/>
    <category>page</category>
    <component_dependencies/><composition/><da_relay_models/><data/><description/>
    <disable_auto_reflow>false</disable_auto_reflow>
    <dispatched_events/><ext_controller_dep/>
    <extends display_value="Page Template">19be392623033300f4b4c50947bf65ba</extends>
    <extension_point/>
    <form_factors>{
    "custom_ff_1": {
        "max-width": 640,
        "reference": "macroponent"
    }
}</form_factors>
    <handled_events/><interactions/><interfaces/><internal_event_mappings/>
    <keyboard_shortcuts>{}</keyboard_shortcuts>
    <layout>{ ...see 4.7.5... }</layout>
    <macroponent_dependencies/>
    <name>Home default</name>
    <output_prop_mapping/>
    <props>[]</props>
    <required_sys_props/>
    <required_translations>[]</required_translations>
    <root_component/><root_component_config/><root_component_definition/>
    <schema_version>1.0.0</schema_version>
    <state_persistence_config/><state_properties/>
    <style_config>{}</style_config>
    <sys_class_name>sys_ux_macroponent</sys_class_name>
    <sys_id>8942f0b183f01310d6401665eeaad34d</sys_id>
    <sys_name>Home default</sys_name>
    <sys_update_name>sys_ux_macroponent_8942f0b183f01310d6401665eeaad34d</sys_update_name>
  </sys_ux_macroponent>
  <sys_translated_text action="delete_multiple" query="documentkey=8942f0b183f01310d6401665eeaad34d"/>
</record_update>
```

The line breaks between elements in this listing are ours. The real payload has no line breaks between elements. [TEST]

The same step wrote four more records: `sys_ux_screen_type` "Home", `sys_ux_app_route` "Home", `sys_ux_screen` "Home default" and one `sys_uib_screen_test_values` row. [TEST]
The `sys_ux_screen` row has `disable_auto_reflow` `true`, while the macroponent has `false`. [TEST]
Chapter 3 covers those records.

At run time, the experience opened and the body showed "No content available." [TEST]
So a page with an empty `composition` is valid. [TEST]

An older minimal page looks different. A GitHub page "Home" has `data` `[]`, `state_properties` `[]`, `internal_event_mappings` `{}` and `root_component_config` `{}`. [GH]
Both forms work. [GH] [TEST]

The Cafeteria app holds three more empty pages from UI Builder. They agree with our test. [GH]
Their `composition`, `data`, `layout` and `internal_event_mappings` are empty strings. Their `form_factors` is `{}`. [GH]
So the author of that app did not pick "Build responsive", or that release had no such choice. We cannot tell which. [UNSURE]
The first save with content turned `data` into `[]` and `internal_event_mappings` into `{}`. [GH]

### 4.15.1 The smallest page with content

The smallest real page with content in our files has one node. It is the variant "Managers View" of the Cafeteria app. [GH]
The author put one Stylized text component on the page and saved. [GH]
These are all the filled fields of the record `08458df5536512109dac70c0a0490eb6`. [GH]

| Field | Value |
|---|---|
| `name` | `Managers View` |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` |
| `schema_version` | `1.0.0` |
| `props` | `[]` |
| `data` | `[]` |
| `internal_event_mappings` | `{}` |
| `form_factors` | `{}` |
| `disable_auto_reflow` | `false` |
| `composition` | see below |
| `layout` | see below |
| `required_translations` | see below |

`state_properties`, `handled_events`, `dispatched_events` and `root_component_config` are empty. [GH]
The export has no `style_config` column and no `keyboard_shortcuts` column. [GH]

`composition`: [GH]

```json
[{"definition":{"id":"4335ba6dca80378f7ba7a67cd6667bec","type":"MACROPONENT"},
  "elementId":"stylized_text_1","elementLabel":"Stylized text 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
    "configAria":{"type":"JSON_LITERAL","value":{}},
    "css":{"type":"JSON_LITERAL","value":"* { }"},
    "tag":{"type":"JSON_LITERAL","value":"h1"},
    "text":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Managers View"}}},
  "slot":null,"styles":null}]
```

`layout`: [GH]

```json
{"default":{"children":null,"items":[{"element_id":"stylized_text_1","styles":{}}],"root":null,"rules":null,
   "styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},
 "version":"3.0.0"}
```

`required_translations`: [GH]

```json
[{"message":"Managers View","comment":""}]
```

Four things make this page work. A generator must keep all four. [GH]

1. The node has 9 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `isHidden`, `preset`, `propertyValues`, `slot`, `styles`.
2. The layout lists the node by its `elementId`.
3. The one translatable text is also in `required_translations`.
4. The record extends Page Template and has category `page`.

The node has no `overrides`, `isHero`, `isNonDestructive`, `extensionPoints` or `items`. [GH]
So those five keys are not needed on a leaf node in this release. [GH]
Our import tests confirm this on dev435256 and go further (section 4.15.2). [TEST]
Section 4.19 builds a larger page on this base, one step at a time.

### 4.15.2 The minimal page that we imported

We wrote a page by script and imported it as update set XML on dev435256. [TEST]
The set had 10 rows. The preview showed 0 problems. The page rendered and opened in UI Builder. [TEST]
Chapter 18, section 18.2.1, has the full result. This section gives the page record.

The page row had these filled fields: `name`, `category` `page`, `extends`, `schema_version` `1.0.0`, `props` `[]`, `composition`, `layout` and `required_translations`. [TEST]
`data`, `state_properties`, `internal_event_mappings` and `bundles` were empty. [TEST]

The full node of the older exports has 13 or 14 keys. Test B1-06 showed that the builder of UI Builder 30.1.12 writes 9 keys for a new plain node (section 4.4.1). [TEST] The smallest node that worked has three. [TEST]

```json
[{"elementId":"heading_1",
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "propertyValues":{"label":{"type":"JSON_LITERAL","value":"UIBM IT 3D works"}}}]
```

The tests removed keys in three steps. [TEST]

| Node form | Keys left out | Runtime | Editor |
|---|---|---|---|
| a | `isHero`, `isNonDestructive`, `extensionPoints`, `items` | renders | opens, normal |
| b | the keys of form a, and `eventMappings`, `slot`, `overrides`, `isHidden`, `styles`; only the property `label` | renders | opens, normal |
| c | all keys but `elementId`, `definition` and `propertyValues.label` | renders, when the layout has `version` | opens; the tree row has no name |

Form c gave one console error in the editor: "Scripted Rule unexpectedly failed". [TEST]
A UI Builder assistant rule expects a key that the node lacks. The key is `eventMappings` (test UIBT-102). [TEST]
The rule row is `sys_ux_macroponent_rule` `b9411a0efff82210763dffffffffff70`, "Remove orphaned page event handlers". Its script calls `forEach` on `eventMappings` of every node. [TEST]
The error did not stop the editor. But it comes back on every open. [TEST]
So write `"eventMappings": []` on every node. The key is optional for the runtime only.
The same rule looks up the `sys_ux_event` row of each `EVENT` target by `event.sysId`. It reports a `null` id as an error issue (section 4.5.2). [TEST]

Test UIBT-102 also saved a page with the three-key node in UI Builder. [TEST] After the Save the node is:

```json
{"definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},"elementId":"heading_1","preset":null,
 "propertyValues":{"align":{"type":"JSON_LITERAL","value":"start"},"hasNoMargin":{"type":"JSON_LITERAL","value":false},
  "label":{"type":"JSON_LITERAL","value":"P5 smallest node"},"level":{"type":"JSON_LITERAL","value":"1"},
  "variant":{"type":"JSON_LITERAL","value":"header-primary"},"wontWrap":{"type":"JSON_LITERAL","value":false}}}
```

The Save added `preset` and the default property values. It added no other key: no `elementLabel`, no `eventMappings`, no `isHidden`, no `slot` and no `styles`. [TEST]
So a Save does not complete a small node.
The key `scratchPad` is tested too: the runtime does not need it (section 4.4.14). [TEST]

The layout needs the key `version`. [TEST]

| `layout` | Runtime | Editor |
|---|---|---|
| The builder form with `queries` | renders | opens, normal |
| `default` with `items`, `styles`, `templateId`, `type`, and `"version":"3.1.0"` | renders | opens, normal |
| The same without `templateId` | renders | opens, normal |
| The same without `version` | **blank** | old layout mode, red "Update layout" button |
| `{"default":{"items":[{"element_id":"heading_1"}],"type":"flex"}}` | **blank** | old layout mode |
| That small form plus `"version":"3.1.0"` | renders as a row item, 180 pixels wide | opens, normal |
| That small form plus item `styles`, a `flex-direction` style or `templateId`, with no `version` | **blank** | not opened |
| The field `layout` empty | renders | opens, but the canvas shows "Ready, set, build" and no heading |

In the blank cases the Heading is in the page, but the layout element `sn-layout` has no size. [TEST]

The first Save in UI Builder rewrote the imported row. [TEST]

| Field | After the first Save |
|---|---|
| `composition` | The keys of every object are sorted by name. The node has the new key `"preset": null`. `propertyValues` has the new entry `"align": {"type": "JSON_LITERAL", "value": "start"}`. |
| `required_translations` | Each entry has the new key `"code": ""`. The key order is `message`, `code`, `comment`. |
| `data`, `state_properties`, `bundles` | `[]` in place of empty |
| `internal_event_mappings` | `{}` in place of empty |
| `layout`, `form_factors`, `props` | no change |

We pressed Save with no property changed. [TEST]
`align` came from selecting the component, not from the Save (test UIBS-09). [TEST] The test page had two Heading nodes that held only `label`. We clicked "Heading 1" in the content tree, did not touch "Heading 2", and saved. The selected node got all default properties (`align` "start", `hasNoMargin` false, `level` "1", `variant` "header-primary", `wontWrap` false) and the new key `"preset": null`. The node that was never selected stayed as it was: `label` only, no `preset` key. The Save itself wrote `bundles` `[]`, `sys_ux_screen.event_mappings` `[]` and one test values row.

The UIBT tests repeated the Save on UI Builder 30.1.12, on pages from the Table API. They make the table more exact. [TEST]

| What the Save in UI Builder 30.1.12 does | Tests |
|---|---|
| Writes `sys_ux_macroponent.bundles` = `[]` | UIBT-04, 20, 32, 40, 41 |
| Writes `sys_ux_screen.event_mappings` = `[]` | UIBT-04, 20, 32, 40, 41 |
| Inserts one `sys_uib_screen_test_values` row with `macroponent` = the page, an empty `screen` and `macroponent_config` = `{}`. It does this even when a row with `screen` set exists. | UIBT-04, 20, 32, 40, 41 |
| On an empty page: writes `[]` to `composition`, `data` and `state_properties`, and `{}` to `internal_event_mappings` | UIBT-04 |
| Leaves a node that was never selected byte for byte the same. It adds no `preset` key. | UIBT-20, 32 |
| Rewrites a node that was selected in the editor. The node gets its default property values and `"preset": null`. | UIBT-32 |
| Leaves `layout`, `required_translations` and `overrides.layout` as they are | UIBT-20, 32, 40, 41 |

In test UIBT-32 the selected Container got seven default `propertyValues`. They were `ariaRegionHeadingLevel`, `ariaRegionName`, `ariaRole`, `hideEmptyStateUi`, `includeAriaHeading`, `slotWrapperBehavior` and `type`. The other four nodes of the page did not change. [TEST]

So the first table of this section mixes two causes. The sorted keys and the `code` key come from the write path. A Table API insert makes both before any Save. The `preset` key and the default values come from selecting a node. No `align` key appeared in the saves of UIBT-40 and UIBT-41. The origin of `align` is still open. [UNSURE]

Save is disabled on a page that was only opened. So a Save "with no change" needs one action first. Selecting a component is enough. A delete followed by Undo also works. [TEST]
A second Save with a new label changed only the `message` in `composition` and in `required_translations`. [TEST]

## 4.16 A rich real page, annotated

This section walks through one shipped page. It is "Service desk manager landing page SNC". [PDI]
It is the Home variant with order 50 in Service Operations Workspace. [PDI]
Its `composition` is 35 KB. The listings below shorten long parts with `...`. [PDI]

### 4.16.1 Record fields

| Field | Value | Note |
|---|---|---|
| `sys_id` | `83a322289cd37ad0f877a29a1627c841` | [PDI] |
| `category` | `macroponent` | Not in the choice list. UI Builder writes `page`. [PDI] [TEST] |
| `extends` | `19be392623033300f4b4c50947bf65ba` | Page Template. [PDI] |
| `schema_version` | `1.0.0` | [PDI] |
| `props` | `[]` | The route `home` has no parameters. [PDI] |
| `root_component_config` | `{}` | [PDI] |
| `internal_event_mappings` | `{}` | No page-level handlers. [PDI] |
| `handled_events` | empty | [PDI] |
| `dispatched_events` | `8edd23e8c9000310f877870b790e7bba` | Its navigation relay event. [PDI] |
| `required_translations` | `[ ]` | [PDI] |
| `form_factors` | `{}` | [PDI] |
| `bundles` | `[]` | [PDI] |

### 4.16.2 layout

```json
{"default":{"children":null,"isInline":null,
   "items":[{"element_id":"body_main","styles":{}}],
   "root":null,"rules":null,
   "styles":{"display":"flex","flex-direction":"column","height":"100%","min-height":"100%"},
   "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},
 "version":"3.0.0"}
```

The page has one root element, `body_main`. The layout is a `flex` column that fills the height. [PDI]

### 4.16.3 state_properties

The page has three client state parameters. Section 4.9.2 shows two of them in full. [PDI]

| `name` | `valueType` | `initialValue` | Use |
|---|---|---|---|
| `visibleDashboard` | `string` | `CONTEXT_BINDING` to `app` address `tier1DefaultDashboard` | Starts from an experience page property. Feeds the data resource `get_base_dashboard`. |
| `hideAISpecialist` | `boolean` | `JSON_LITERAL` `true` | Hides the viewport `viewport_1`. |
| `baseDashboard` | (key absent) | `JSON_LITERAL` `null` | Set by a handler on `get_base_dashboard`. |

The third entry has `fieldType` `string`, `id` `""` and no `valueType` key. [PDI]

### 4.16.4 data

The page has three data entries. [PDI]

A controller with one literal input and one `app` input:

```json
{"definition":{"id":"e7defb6dc340521020677602b4013173","type":"CONTROLLER"},
 "dependencies":{},
 "elementId":"dashboard_controller","elementLabel":"Dashboard controller",
 "eventMappings":[],
 "inputValues":{
   "dashboardSysId":{"type":"JSON_LITERAL","value":"9d3cf2d553c7ba1056643fa350f7b403"},
   "experienceId":{"type":"CONTEXT_BINDING","binding":{"address":["appId"],"category":"app"}},
   "filterId":{"type":"JSON_LITERAL","value":null}},
 "readEvaluationMode":"EAGER"}
```

A transform with no inputs. When the fetch succeeds, a client script runs.

```json
{"definition":{"id":"0856b36d2b3f3210245ffe886e91bf7f","type":"TRANSFORM"},
 "elementId":"ai_specialist_enabled","elementLabel":"AI specialist enabled",
 "eventMappings":[{"eventMappingId":"vKjpeefbbeCEyVjjlkChhbpebZLi","isConfiguration":false,"offRowStorageId":null,
    "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED","sourceEventCorrelationId":null,
    "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},
    "sourceEventSysId":null,
    "targets":[{"broker":null,
       "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"ad33b3252b3f3210245ffe886e91bfb3"},
       "clientTransformScript":"","conditional":null,"declarativeAction":null,"event":null,"operation":null,
       "targetId":"ZOTanfHIDaaBoeeddOAIjjcFbtVjO","type":"CLIENT_SCRIPT"}]}],
 "inputValues":{},"readEvaluationMode":"EAGER"}
```

A Look Up Record whose `recordId` comes from client state. When the fetch succeeds, a handler writes one field of the result into client state.

```json
{"definition":{"id":"9664d48053461010cbc2ddeeff7b128e","type":"COMPOSITE"},
 "elementId":"get_base_dashboard","elementLabel":"Get Base Dashboard",
 "eventMappings":[{"eventMappingId":"bTrABPIhCUaAjjUAORiicSaaBddL","isConfiguration":false,"offRowStorageId":null,
    "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED","sourceEventCorrelationId":null,
    "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},
    "sourceEventSysId":null,
    "targets":[{"broker":null,"clientScript":null,"clientTransformScript":"","conditional":null,"declarativeAction":null,
       "event":{"apiName":"sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
          "payload":{"type":"MAP_CONTAINER","container":{
             "propName":{"type":"JSON_LITERAL","value":"baseDashboard"},
             "value":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["get_base_dashboard","result","base_dashboard","value"]}}}},
          "sysId":"32408b42ff7a10109046e490703bf176"},
       "operation":null,"targetId":"TUBDneehhZiiDaaXhjjhhQOggOgJfZpu","type":"EVENT"}]}],
 "inputValues":{
   "recordId":{"type":"STATE_BINDING","binding":{"address":["visibleDashboard"]}},
   "returnFieldMetadata":{"type":"JSON_LITERAL","value":false},
   "returnFields":{"type":"JSON_LITERAL","value":"base_dashboard"},
   "returnTableMetadata":{"type":"JSON_LITERAL","value":false},
   "table":{"type":"JSON_LITERAL","value":"par_dashboard"}},
 "readEvaluationMode":"EAGER"}
```

The second entry has no `dependencies` key. The first has `{}`. Both forms are valid. [PDI]

### 4.16.5 composition

The tree has three nodes. [PDI]

```
body_main      Container (d356d14b...)                 MACROPONENT
  viewport_1   MACROPONENT_VIEWPORT_HEADLESS           isHidden <- state hideAISpecialist
  dashboard    Dashboard (f552e6a9...)                 MACROPONENT, 2 event mappings
```

The root node, with its children shortened:

```json
[{"definition":{"id":"d356d14b6e293a3020a244b63d278d8f","type":"MACROPONENT"},
  "elementId":"body_main","elementLabel":"Body main",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "overrides":{
    "composition":[ { ...viewport_1... }, { ...dashboard... } ],
    "layout":{"default":{"children":null,
        "items":[
          {"element_id":"viewport_1","styles":{
             "border-bottom":"1px solid RGB(var(--now-color_border--tertiary, var(--now-color--neutral-3)))",
             "padding-bottom":"var(--now-scalable-space--lg)",
             "padding-left":"var(--now-scalable-space--lg)",
             "padding-right":"var(--now-scalable-space--lg)",
             "padding-top":"var(--now-scalable-space--xxl)"}},
          {"element_id":"dashboard","styles":{}}],
        "root":null,"rules":null,
        "styles":{"display":"flex","flex-direction":"column"},
        "templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},
      "version":"3.0.0"}},
  "preset":null,
  "propertyValues":{
    "ariaRegionHeadingLevel":{"type":"JSON_LITERAL","value":"1"},
    "ariaRegionName":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":""}},
    "ariaRole":{"type":"JSON_LITERAL","value":""},
    "hideEmptyStateUi":{"type":"JSON_LITERAL","value":true},
    "includeAriaHeading":{"type":"JSON_LITERAL","value":false},
    "slotWrapperBehavior":{"type":"JSON_LITERAL","value":"fullheight"},
    "type":{"type":"JSON_LITERAL","value":"section"}},
  "slot":null,"styles":null}]
```

Notes on the root node: [PDI]

- It has 10 keys. It has no `isHero`, `isNonDestructive`, `extensionPoints` or `items`.
- The style of each child inside the container is in `overrides.layout.default.items[].styles`, not on the child node.
- The seven property values are the usual set of a Container.

The viewport child:

```json
{"definition":{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"},
 "elementId":"viewport_1","elementLabel":"Viewport 1","eventMappings":[],
 "isHidden":{"type":"STATE_BINDING","binding":{"address":["hideAISpecialist"]}},
 "preset":null,
 "propertyValues":{"pageCollectionMode":{"type":"JSON_LITERAL","value":false}},
 "slot":null,"styles":{}}
```

A nested route with this page as parent and `viewport_1` as element id renders here (see 4.14.1). [PDI]

The Dashboard child, with 20 property values. Seven are shown. [PDI]

```json
{"definition":{"id":"f552e6a932780394b6f06c14071aa115","type":"MACROPONENT"},
 "elementId":"dashboard","elementLabel":"Dashboard",
 "eventMappings":[ ...2 mappings, see below... ],
 "isHidden":{"type":"JSON_LITERAL","value":null},
 "preset":null,
 "propertyValues":{
   "dashboardSysId":{"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}},
   "defaultDashboard":{"type":"JSON_LITERAL","value":""},
   "experienceId":{"type":"CONTEXT_BINDING","binding":{"address":["appId"],"category":"app"}},
   "globalFilters":{"type":"CONTEXT_BINDING","binding":{"address":["unifiedFilters"],"category":"props"}},
   "userInfo":{"type":"CONTEXT_BINDING","binding":{"address":["user"],"category":"session"}},
   "hideHeader":{"type":"JSON_LITERAL","value":false},
   "editMode":{"type":"JSON_LITERAL","value":""},
   ... },
 "slot":null,"styles":null}
```

This one node uses all three `CONTEXT_BINDING` categories. [PDI]
It binds `props` addresses `sysId` and `unifiedFilters`, although the page `props` is `[]`. [PDI]
So a binding to an undeclared property does not stop the page. Test UIBT-102 showed what value it gives: none. [TEST] `CONCAT` writes it as an empty text. A `label` bound to it is `null`. `EMPTY` gives `true`. The console shows no error. [TEST]

The two event mappings of the Dashboard node: [PDI]

| Source event | Target | `event.apiName` | `event.sysId` | Payload |
|---|---|---|---|---|
| `sn_dashboard.DASHBOARD_DESIGNER#WIDGET_CLICKED` | `EVENT` | `sn_sow_itsm_common.NAV_ITEM_SELECTED_RELAY_83a322289cd37ad0f877a29a1627c841` | `8edd23e8c9000310f877870b790e7bba` | `CLIENT_TRANSFORM_SCRIPT` |
| same | `EVENT` | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | `66375ab240edff20524ba9b56584fad0` | `CLIENT_TRANSFORM_SCRIPT` |
| same | `EVENT` | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | `66375ab240edff20524ba9b56584fad0` | `CLIENT_TRANSFORM_SCRIPT` |
| `sn_dashboard.DASHBOARD_DESIGNER#DASHBOARD_LOADED` | `EVENT` | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | `32408b42ff7a10109046e490703bf176` | `CLIENT_TRANSFORM_SCRIPT` |
| same | `EVENT` | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` | `66375ab240edff20524ba9b56584fad0` | `CLIENT_TRANSFORM_SCRIPT` |

The first target is the navigation relay of this page. Its payload script builds a route object. [PDI]
The start of that script shows the shape that the app shell expects. [PDI]

```js
function evaluateEvent({
    api,
    event
}) {
    ...
        var payload = {
            route: 'kpi-details',
            fields: {
                dataSourceId: params.kpiSysId || params.indicatorSysid,
                dataSource: params.kpiSysId ? 'analyticalmodel' : 'kpid'
            },
            params: {
                breakdowns: params.breakdowns,
                aggregate: params.aggregate,
                scoreDate: params.scoreDate,
                domain: params.domain
            },
            title: 'KPI Details'
        };
    ...
}
```

The route `kpi-details` has the fields `dataSource,dataSourceId` and the optional parameters `aggregate,breakdowns,scoreDate,domain,startDate,endDate`. [PDI]
So `fields` carries the required route fields and `params` carries the optional parameters. [PDI]

Each of these targets has the script twice: once in `event.payload.script.inlineScript` and once in `clientTransformScript`. [PDI]

### 4.16.6 How the parts connect

1. The experience page property `tier1DefaultDashboard` gives the first value of the state `visibleDashboard`. [PDI]
2. The data entry `get_base_dashboard` reads `visibleDashboard` and looks up one `par_dashboard` record. [PDI]
3. Its success handler writes the field `base_dashboard` into the state `baseDashboard`. [PDI]
4. The Dashboard node shows the dashboard. A click on a widget sends the relay event. [PDI]
5. The relay event is in `dispatched_events`. The screen maps it to the app shell, which navigates. [PDI]
6. The state `hideAISpecialist` starts as `true` and hides `viewport_1`. A client script can change it after `ai_specialist_enabled` loads. [PDI]

Read-only case UIBT-135 read the script of step 6. [PDI] It is "Load AI specialist viewport" (`sys_ux_client_script` `ad33b3252b3f3210245ffe886e91bfb3`). The data entry calls it on the event `sn_uxf.DATA_FETCH_SUCCEEDED`. The script sets the state and loads a route in the viewport:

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

## 4.17 Rules a generator must follow

Each rule names its evidence. A rule with [UNSURE] is a safe default, not a proven need.

### Record

1. Write one `sys_ux_macroponent` record for each page variant. Set `sys_ux_screen.macroponent` to its `sys_id`. [TEST] [SHARE]
2. Set `category` to `page`. [TEST]
3. Set `extends` to `19be392623033300f4b4c50947bf65ba`. The Page Template record must exist on the target. It is a platform record in Global with `sys_policy` `read`. [TEST] [PDI]
4. Set `schema_version` to `1.0.0`. The field is mandatory. [TEST] [PDI]
5. Leave `root_component`, `root_component_config` and `root_component_definition` empty on a page. [TEST] On 602 real pages, `root_component_config` is `{}` on 412, `{"bare":true}` on 85 and empty on 104. A reader must accept all three. [GH] [SHARE] A practitioner's blog agrees and adds one use of the field. A macroponent with a root component is a code component of the UX Framework. A macroponent without one is a component or page made in UI Builder. The blog knows no other mark that separates the two kinds. [COMM] ([blog](https://myuibcorner.com/2026/02/12/ui-builder-dock-for-servicenow-v1-0-17/))
6. Set `sys_update_name` to `sys_ux_macroponent_<sys_id>` and `sys_name` to the value of `name`. [TEST]
7. Use the same `sys_scope` and `sys_package` as the other records of the experience. In Global both are `global`. [TEST]
8. The columns `keyboard_shortcuts`, `required_sys_props`, `style_config`, `form_factors`, `disable_auto_reflow`, `state_persistence_config`, `bundles`, `extension_point`, `description`, `output_prop_mapping` and `ext_controller_dep` can be absent. Real exports work without them. A reader must ignore the old columns `events`, `sys_customer_update` and `sys_replace_on_upgrade`. Section 4.2.1 has the counts. [GH] [SHARE]
9. Do not fill `component_dependencies` or `macroponent_dependencies`. UI Builder leaves them empty for pages. [PDI] [SHARE]
10. Write valid JSON. The text style and the indent are free. [SHARE] [TEST] Nothing checks the JSON at import: see rule 82. [TEST]

### Ids

11. Give every composition node an `elementId` that is unique in the whole page, at any depth. [VID 06CGO3sGKBI 13:03] [GH] Never use the name `root`: the top node of the page has it, and the page stays at "Loading..." (4.4.3). [TEST AD2027]
12. Give every data entry an `elementId` that is unique in `data`. Scripts and bindings use it as a key. [GH] [VID tEdB-0AZzyU 25:38]
13. Use the UI Builder pattern for ids: lower case, words joined by underscores, a number at the end, for example `heading_1` and `look_up_records_1`. [VID o_B8bIiOTOU 31:41] [SHARE]
14. Give every event mapping an `eventMappingId` and every target a `targetId`. Both are free strings. Make each one unique in the page. Unique ids are the safe choice, but the platform does not enforce them. 52 file records repeat an `eventMappingId` and 61 repeat a `targetId`, and they work. In 60 of 61 checked cases the same id sits on two nodes, after someone duplicated a component. One example is the page "Home" of the Share app Dev Base: `home_button` and `collapse_button` share one `eventMappingId`. A checker must not reject repeated ids on input. [GH] [SHARE]
15. Give the state entry `name` and the props entry `name` a form that is a valid JavaScript property name. [VID V-wu7gaAzuc 67:39]
16. Do not use an apostrophe in a handled event name. [VID gIePb4VuGaY 31:45]

### References inside the page

17. Every `layout.default.items[].element_id` must be the `elementId` of a root node of `composition`. [GH] [PDI]
18. Every `overrides.layout.default.items[].element_id` must be the `elementId` of a child in the same `overrides.composition`. [GH] [PDI]
19. Do not list overlay roots in the page layout. Custom modals, modal viewports and popovers are root nodes outside `layout.default.items`. [PDI]
20. The first address part of a `DATA_OUTPUT_BINDING` must be a `data[].elementId`. [GH]
21. The first address part of a `STATE_BINDING` must be a `state_properties[].name`. [GH] Exception: `parFilters`. Data visualization nodes bind `filterConfigurations` to `STATE_BINDING` `["parFilters"]` with no `state_properties` entry (37 real pages). Keep such a binding when you copy it. Do not flag it. See 4.9.1. [GH] [SHARE]
22. A `CONTEXT_BINDING` with category `props` should name a `props[].name`, or a property of Page Template. [GH] [PDI] An undeclared name does not fail, at runtime or in the editor. It gives an empty value (test UIBT-102). [TEST]
23. A `CONTEXT_BINDING` with category `app` should name a `sys_ux_page_property.name` of the experience, or a value that the app shell gives, such as `appId`. [GH] [PDI]
24. The first address part of an `ELEMENT_BINDING` must be an `elementId` of the page. [PDI]
25. Use `EVENT_PAYLOAD_BINDING` in event targets only. [GH]
26. Use `REPEATER_ITEM_BINDING` only below a `REPEATER` node. [GH]
27. In a `DATABROKER_OP` target, `parentResourceId` must be a `data[].elementId`, and `dataBrokerId` must equal the `definition.id` of that entry. [GH] [SHARE]
28. A node `preset.controllerElementId` must be the `elementId` of a `CONTROLLER` entry in `data`. [GH] [PDI]
29. A `dependencies` value must be the `elementId` of another data entry. [GH] [SHARE]
30. A child `slot` must be `null`, a slot name of the parent component, or a tab item `id` of the parent viewport. [GH] [VID T4s4rCz5iVw 20:50] For a parent with named slots, write no `overrides.layout` on the parent node (rule 134). [TEST]
31. A modal selector `[component-id$='<id>']` must name the `elementId` of a modal node of the page. [GH] [SHARE]
32. A `queryId` in `layout.queries`, in `styles.queries` or in a `CLIENT_RESPONSIVE_QUERY` value must be a key of `form_factors`. The only other ids seen are the built-in ids `now_small` and `now_medium`. [SHARE] [TEST] [GH] [PDI]
33. A `styleClass` value must return a class name that `style_config.classes[].name` declares. [PDI]
34. Every `TRANSLATION_LITERAL` message must also be an entry of `required_translations`. [GH] [SHARE]
35. Every key of `internal_event_mappings` must be one of three things. It is a lifecycle name such as `MACROPONENT_READY`, an event of the root element, or the API name of an event in `handled_events`. [GH] [PDI]

### References to other records

36. Every `composition[].definition.id` of type `MACROPONENT` or `MACROPONENT_VIEWPORT` must be the `sys_id` of a `sys_ux_macroponent` row on the target. [PDI] [SHARE]
37. For `MACROPONENT_VIEWPORT_HEADLESS`, set `definition.id` to the text `MACROPONENT_VIEWPORT_HEADLESS`. For `REPEATER`, set it to `REPEATER`. For `CONDITIONAL`, set it to `CONDITIONAL`. The builder of UI Builder 30.1.12 writes these three type names as ids (test B1-06). [TEST] Older pages have the empty id `""` or `null`. Accept all forms on input. [GH] [SHARE] [PDI]
38. Every `data[].definition.id` must be the `sys_id` of a data broker row of the right child table, or of a `sys_ux_controller` row for type `CONTROLLER`. [PDI] [GH]
39. Every `clientScript.sysId` and every `scriptSysId` must be the `sys_id` of a `sys_ux_client_script` row. That row must be in the same update set or already on the target. [SHARE]
40. Each such client script row should set `sys_ux_client_script.macroponent` to this page. [SHARE]
41. A `scriptSysId` must point to a client script whose `type` is `transform`. [SHARE]
42. Every id in `handled_events` and `dispatched_events` must be the `sys_id` of a `sys_ux_event` row. [GH]
43. Every `event.sysId` should be the `sys_id` of the `sys_ux_event` row with that `apiName`. Use the known platform ids in 4.5.2. [SHARE] A `null` id works at runtime for 12 events tested (tests UIBT-101 and UIBT-204, list in 4.5.2). [TEST] But UI Builder then shows one error issue for each such target, and a relay target with `null` shows "This handler is not valid". [TEST] Other events are not tried. [UNSURE] Two forum posts report the same editor issue for ids that are not `null` and whose `sys_ux_event` row exists. [COMM] One post saw it after an upgrade to Zurich; plugin repair did not help ([thread](https://www.servicenow.com/community/app-engine-forum/after-zurich-upgrade-my-ui-builder-page-is-not-working-error-is/m-p/3455264)). The other saw it after the author added and removed events in the component builder ([thread](https://www.servicenow.com/community/developer-forum/ui-builder-component-error-quot-your-macroponent-is-referencing/m-p/3431240)). There one event id stood 5 times in the page definition, while the editor showed 2 events. So this issue does not always mean a missing row. Test UIBW-08 did not reproduce the left-over id on UI Builder 30.1.12. [TEST] We added a dispatched event in the component editor, mapped it and deleted it there. After the Save the builder had removed the id from `dispatched_events`, removed the mapping that used it, and deleted the `sys_ux_event` row. A search of all fields of the macroponent row gave 0 hits. The error text of the forum post did not show, also not with a stale id that we wrote by hand. The issues badge said only: "Buttons need at least one event to work." So for 30.1.12 the builder cleans up on this path. The forum report may be out of date. Limit: an event that an outer page maps from outside was not tested. [UNSURE] The component editor also accepted a hand-made `EVENT` target on the component's own dispatched event, with `event.apiName` `global.<EVENT_NAME>` and `event.sysId`. [TEST] One more case came from a Share page of 2023 (rule 136): a mapping to an event that is no longer in `dispatched_events` of the component is hidden in the Events tab, and the editor raises no issue. [TEST]
44. For a relay event, write the `sys_ux_event` row, add its id to `dispatched_events`, and add a mapping to `sys_ux_screen.event_mappings`. The API name ends with the page `sys_id`. [GH] [PDI]
45. A node `preset.id` must be a `sys_ux_component_preset` `sys_id`. A data `preset.id` must be a `sys_ux_controller_preset` `sys_id`. [PDI]
46. A `bundles[].definitionId` must be a `sys_ux_macroponent` `sys_id` with category `bundle` or `modeless_dialog_bundle`. [PDI]
47. An `extensionPoints[].sysId`, an item `extensionPoint` and the field `extension_point` must be `sys_ux_extension_point` `sys_id` values. [PDI] [GH]
48. A nested route must set `sys_ux_app_route.parent_macroponent` to the outer page and `parent_macroponent_composition_element_id` to the `elementId` of a viewport node in it. [PDI]
49. A page that depends on a store application will fail where that application is missing. Examples are the list bundle and the record page controllers. [SHARE]

### Shapes

50. Write every value as a typed object. Do not write the short string forms. [GH] [SHARE]
51. Write the visible state as `"isHidden":{"type":"JSON_LITERAL","value":null}`. A reader must also accept the value `""` and a plain `null`. See 4.4.5. [GH] [SHARE]
52. Write all 8 mapping keys and all 8 target keys, with `null` in the unused ones. UI Builder does so in every Share page. A reader must accept the shorter forms of 4.5.1 and 4.5.2. [SHARE] [GH]
53. In a target, fill exactly one of `clientScript`, `event` and `operation`, and set `type` to match. Leave `broker` and `declarativeAction` `null`. [GH] [SHARE]
54. When a payload is an inline script, also write the code in `clientTransformScript` as `javascript(...)`. Otherwise leave the key out or write `""`. Both forms are in real pages. The form with no key is the usual one: 8 keys on 3395 of 5214 targets. [SHARE] [GH] [PDI] The copy is not needed: test UIBT-24 ran a script payload with no `clientTransformScript` key. [TEST]
55. Use the new layout shape: `items` with `element_id`, `styles` on the part, `rules` `null`, and root nodes with `"slot":null`. [GH] [TEST]
56. Use `templateId` `5832fd4d53c31010e6bcddeeff7b12db` and `version` `3.0.0` or `3.1.0`. [TEST] [SHARE] The key `version` is a need: see rule 77. [TEST]
57. Give each data entry a `readEvaluationMode`. Use `EXPLICIT` for a resource that only runs from an operation. [SHARE] [GH] `EAGER` on a resource whose inputs have a `STATE_BINDING` gives an editor warning on UI Builder 30.1.12: "This data broker is not eligible for early evaluation with its current configuration." The resource still works. For a resource whose inputs come from client state, test another mode before you write `EAGER` (Share Kanban page of 2023). [TEST]
58. Declare each route field and each optional route parameter as a `props` entry with the same name. [SHARE] [PDI]
59. Do not write `hoistedContent` targets, `styleClass` or a `CONDITIONAL` node in a page until a test proves them. One use of `CONDITIONAL` is proven: the structure of a modeless dialog (test OPS-1, 4.4.10). [TEST] Test B1-09 saw the builder write `hoistedContent` sources on a page (rule 98). [TEST] Only shipped shells and shipped pages use them. No exported app has them. Shipped pages use `CONDITIONAL` (40 nodes in 28 pages) and `styleClass` (103 nodes in 22 pages), so both are test cases. [PDI]

### Process

60. Copy client scripts with care. A copy of a page that keeps the old `clientScript.sysId` values still runs the scripts of the source page. [SHARE]
61. Do not ship a page with a `clientScript.sysId` that has no record. Export does not report it. [SHARE]
62. Expect UI Builder to rewrite the record on the next save. Two editors on one page overwrite each other. [VID nJF6zyjL0M0 39:25]

### How often real pages break a rule

Rules 11, 14, 17, 18, 20, 21, 22, 27 and 66 are rules for writing. Pages that UI Builder saved break each of them.
The table counts the breaks in the 625 file records. The last column counts them in 1780 instance rows. [GH] [SHARE] [PDI]

| Rule | Break | File records | Instance rows |
|---|---|---|---|
| 11 | A node `elementId` is on the page twice. | 1 page (`container_3` on "Asset lifecycle") | 7 rows |
| 14 | An `eventMappingId` is in one record twice. | 52 records | 203 rows |
| 14 | A `targetId` is in one record twice. | 61 records | 251 rows |
| 17 | A page layout item names no root node. | 13 items in 10 records | 1090 items in 115 rows |
| 18 | An `overrides.layout` item names no child of that node. | 96 items in 65 records | 346 items in 138 rows |
| 20 | A `DATA_OUTPUT_BINDING` names no data entry. | 78 bindings in 20 records | 284 in 54 rows |
| 21 | A `STATE_BINDING` names no declared state. | 179 bindings in 43 records | 773 in 216 rows |
| 22 | A `props` binding names no declared prop. | 79 bindings in 55 records | 1457 in 244 rows |
| 27 | A `parentResourceId` names no data entry. | 21 targets in 12 records | 44 in 37 rows |
| 28 | A node preset names a controller that is not in `data`. | 0 | 87 presets in 29 rows |
| 34 | A message is missing from `required_translations`. | 0 | 41 rows |
| 66 | `required_translations` is not sorted. | 55 records | 40 rows |

Examples from the files. [GH]

- Rule 14: the id `cktancggnbaaaabbpddhhhsrteeelago` is on "Contact Record Page" (`a05d7fa3830f42107d786970ceaad303`) twice.
- Rule 17: the stale item `heading_1` on "Dashboard card default" (`e63c09591b034910b00dddf6b04bcbf8`).
- Rule 20: the binding `["get_approver_sysid_1","output"]` on the page "Tasks" (`a622bd04aaa93110a3fecae94c280d94`).
- Rule 21: `["parFilters"]` on the page `bb1d5e17c3d596109511bb2ed4013199`. Its `state_properties` has only `selectedLocationId`.
- Rule 22: `["unifiedFilters"]` on the page "Home" (`034dbba3d60f42107487b2169cc93fee`).

Most stale layout items name a node that sits in another place of the page. A few name a node that no longer exists. [GH]
For rule 27, the other 798 of 819 `DATABROKER_OP` targets match, and `dataBrokerId` matches too. [GH] [SHARE]

Write by the rules. When you read a page, treat a break of these rules as a warning, not as an error.
A reader or a round-trip tool must accept stale layout items, bindings to undeclared names and repeated ids.

### Rules added in the revision

The numbers go on from 62, so the older numbers stay the same.

63. For a page with no responsive values, write `form_factors` `{}` and a `layout` with no `queries`. Real pages have this form. [GH] [PDI]
64. For a responsive page, write the form that UI Builder wrote. Set `form_factors` to `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}`. Add one `layout.queries` entry with `queryId` `custom_ff_1`. [TEST]
65. Write a `CLIENT_RESPONSIVE_QUERY` only for a property that changes with the width. Give it a `default` and one `queries` entry for each key of `form_factors`. [GH] Put both inside the key `value`. Without that key the page is white and the console is empty (test OPS-1, 4.3.5). [TEST]
66. Put each translatable message in `required_translations` one time only. Sort the list by message. The sort is a convention, not a need: 55 file records are not sorted. [GH] [SHARE]
67. When a property stops being a `TRANSLATION_LITERAL`, remove its message from `required_translations`, unless another value still uses it. [GH] [UNSURE whether an extra entry does harm]
68. Write `keyboard_shortcuts` as `{}` when the page has no shortcut of its own. For a page shortcut, use the shape of 4.4.13 (test OPS-1). Name only a client script that another event of the page also names. No GitHub or Share export has the column. Write a node `triggers` list only on a copied platform node that had one. [TEST] [PDI] [GH]
69. Write child nodes through `overrides.composition` at every depth. Do not give a node a `composition` key. A reader must also walk `node.composition` and `conditionals[].item`. Old `REPEATER` nodes keep their children in `node.composition` (4.4.4). [GH] [PDI]
70. Write the 9 node keys that the builder of UI Builder 30.1.12 writes (test B1-06, rule 110). [TEST] The example in 4.19 uses this form, and test UIBT-100 proved that example. [TEST] The 13 node keys of the older exports in 4.4.1 are a second accepted form. [SHARE] [GH] In that form, add `overrides` on a node with children. Test B1-03 in Chapter 18 ran on dev435256. No form is needed: a leaf node with only `elementId`, `definition` and one property rendered and opened in the editor. [TEST] Rule 74 lists the optional keys.
71. Never run a component deploy with `--force` in a scope that holds pages. It deletes `sys_ux_macroponent` rows that the build does not own. [NPM] [TEST]
72. A custom component macroponent gets its `sys_id` from its tag: `md5("tectonic-mvp:<tag>:macroponent")`. Use that value as `definition.id` when a page uses the component. [NPM] [TEST] Two Share components confirm it: a build of 2023 (`x-827743-clickable-wrapper`) and a CLI build of 2025 (`x-363288-uib-drawer`). [TEST] A hand-made node with this `definition.id`, the type `MACROPONENT` and two `propertyValues` rendered and opened in UI Builder. [TEST]
73. Do not copy a relay event name from a template page. Build the name from the `sys_id` of the new page and write the `sys_ux_event` row. [GH] [PDI]

### Rules proven by the import tests

These rules come from the import tests on dev435256 (Chapter 18, section 18.2.1). All are [TEST]. The numbers go on from 73.

74. A leaf node needs only `elementId`, `definition` and the properties that differ from the default. The keys `isHero`, `isNonDestructive`, `extensionPoints`, `items`, `eventMappings`, `slot`, `overrides`, `isHidden` and `styles` are optional on a leaf node. This is true for the runtime only. The editor needs `eventMappings`: see rule 111 (test UIBT-102). We first tested this with a Heading only. Test UIBT-32 then wrote two Containers with children and empty `propertyValues`. Both rendered and opened in the editor. The same batch confirmed it for a Button with few properties.
75. Write `elementLabel` on every node. Without it the page renders, but the row in the content tree of UI Builder has no name.
76. A plain string property may be a `JSON_LITERAL`. A Heading `label` as a `JSON_LITERAL` string rendered.
77. Write `"version": "3.1.0"` in `layout`. Without the key `version` the page is blank at runtime. The editor then opens in the old layout mode and shows a red "Update layout" button. Test UIBT-102 wrote `3.0.0` in our own file. The page renders, and the editor opens with no "Update layout" button. But the editor toolbar then has no breakpoint picker. Keep `3.1.0` for a responsive page (rule 99). A real Share export of 2023 with `3.0.0` showed the same on 2026-11-28: it renders, with no "Update layout" button and no breakpoint picker. [TEST] Write `version` in every `overrides.layout` object as well. Without it the children of a Container or Custom modal are 0x0 pixels at run time, and the editor shows an extra group node per child (prompt v1.0 tests T4 to T6, `tests/prompt-v1/T5/A/result.md`). [TEST]
78. Do not leave `layout` empty on a page with content. The runtime renders the content, but the editor canvas shows "Ready, set, build" and no content.
79. Write `"styles": {"flex-direction": "column"}` on `layout.default` when the content must stack. Without it a heading was a row item of 180 pixels.
80. `templateId`, `queries`, item `styles` and the keys `children`, `root` and `rules` are optional in `layout`. The smallest layout that worked is `{"default":{"items":[{"element_id":"heading_1"}],"type":"flex"},"version":"3.1.0"}`. This changes rule 56: `templateId` is a safe default and not a need.
81. To make the first Save in UI Builder change nothing, write what the Save writes. Sort the keys of every object by name. Write `"preset": null` on each node. Write `"code": ""` in each `required_translations` entry, in the key order `message`, `code`, `comment`. Write `[]` in `data`, `state_properties` and `bundles`. Write `{}` in `internal_event_mappings`. Write `[]` in `sys_ux_screen.event_mappings`. None of this is needed to run. The UIBT tests add two limits. A node gets `"preset": null` only when someone selects it in the editor. A Table API write sorts the keys by itself (section 4.2.2).
82. Check that every JSON field parses before you write the file. An update set preview and commit accept broken `composition` text with no message. The runtime then shows "No content available."
83. No `sys_uib_screen_test_values` row is needed. The editor opens without it and the first Save inserts one. The Save inserts its row even when a row with `screen` set exists (test UIBT-04).

The UIBT tests of 2026-11-27 add these rules. All are [TEST].

84. Write node `styles` in the form `{"default":{...}}`. UI Builder 30.1.12 does not show a flat CSS map (test UIBT-41).
85. Do not use `LEN` for the length of a string. Use the address path `[..., "length"]` (test UIBT-29).
86. A script payload needs no copy in `clientTransformScript` (test UIBT-24). This changes rule 54: the copy is optional. The builder does write the copy (test B1-13).
87. After an `EXECUTE` that writes a record, send a `REFRESH` to each data resource that must show the change (test UIBT-26).
88. Compare parsed JSON after a Table API write. The instance stores the text again with sorted keys and an indent of four.
89. On the Table API path the instance rebuilds `required_translations`. On the update set path and the Fluent path, write the full list (test UIBT-40).

The interactive sweeps of 2026-11-28 add these rules. All are [TEST]. They say what UI Builder 30.1.12 writes on Save. The sweeps did not check the runtime, so each rule is a rule for a file that looks like the builder's file.

90. To copy the builder, write 10 keys on a target: `broker`, `clientScript`, `clientTransformScript`, `conditional`, `declarativeAction`, `event`, `interaction`, `operation`, `targetId` and `type`. Write `clientTransformScript` as `""` when the payload is not a script (test B1-07). The 8-key form of rule 54 still works.
91. For a handler whose event belongs to the shell, write three things (test B1-07). The first is a `sys_ux_event` relay row named `<EVENT_NAME>_RELAY_<page sys_id>`, with its `sys_id` in `dispatched_events`. The second is a target with `event.apiName` `<scope>.<EVENT_NAME>_RELAY_<page sys_id>`. The third is a mapping in `sys_ux_screen.event_mappings`. The shell scopes seen are `sn_canvas_core`, `polaris_app_shell` and `sn_app_shell_aw`. Use one relay row for all handlers of the same kind on a page.
92. Write a direct target for an `sn_uxf.*` event and for an `sn_uxf_page.NOW_UXF_PAGE#...` event. They need no relay (test B1-07).
93. In a form-mode payload, write one `JSON_LITERAL` with every payload key of the event. Write `null` for a key with no value (test B1-07).
94. Name a modal or a popover in a payload with the selector `[component-id$='<elementId>']`. Name a viewport with the plain `elementId` (test B1-08).
95. For the five outer modeless dialog handlers, write a `DATABROKER_OP` target on the controller `modeless_dialog_controller`. Do not write an `EVENT` target (test B1-08).
96. A script on a component property is a `sys_ux_client_script` row of the type `transform` plus `scriptSysId`. Name the row `<elementId>/now_default/<property>`. A script on a handler payload is `inlineScript` with no row (test B1-13).
97. When a generator removes a node with a property script, it must also delete the `sys_ux_client_script` row. The builder does so (test B1-13).
98. Write a utility panel or a dock as a root Container with `hoistedContent`. Do not name the node in `layout.default.items`. For a utility panel, also write `__hasUtilityPanel` in `sys_ux_screen.macroponent_config` (test B1-09).
99. Write `layout.version` `3.1.0` with `form_factors` and `layout.queries` for a responsive page. Write `3.0.0`, `form_factors` `{}` and no `queries` for a page without responsive (test B1-11). This makes rules 63 and 64 exact.
100. On a responsive page, write a component style in the node key `styles` as `{"default":{...},"queries":[...]}`. On a page without responsive, write it in the `layout.default.items[]` entry (test B1-11).
101. A `queryId` is a key of `form_factors`, or `now_medium`, or `now_small`. Do not add `now_medium` or `now_small` to `form_factors` (test B1-11). This confirms rule 32.
102. Write a `bundles` entry with the four keys `definitionId`, `instanceId`, `name` and `useByReference`. The builder writes `instanceId` as `_1`, `_2` and so on (test B1-10). Older pages with `form_1` still exist, so a reader must accept both.
103. Write an override of a preset property as a key in `propertyValues`. Leave `preset` as it is. Write a disabled preset event as a target id in `preset.disabledEventTargetIds` (test B1-10).
104. A page of a page collection needs `extension_point` on its `sys_ux_macroponent` row and on its `sys_ux_app_route` row, and the category `sub_page`. A sub-page of a viewport needs neither. It has the category `page` (test B1-15).
105. On a host viewport, write `extensionPoints` as `[{"controllerDependencyMap":{"<depKey>":"<data elementId>"},"name","sysId"}]` and add the controller to `data` (test B1-15).
106. Write a repeater tab or a related list tab as an `items[]` entry of the type `template` plus a child `REPEATER` node with `slot` = the tab id. Write a static tab as the type `local` (test B1-15).
107. Write a URL parameter as a name in `sys_ux_app_route.fields` (required) or `sys_ux_app_route.optional_parameters` (optional), plus one `props` entry with `readOnly` = `true` and `mandatory` = `false` (test UIBS-03). This makes the `props` rule for route parameters exact.
108. On a responsive page, name a new component in `layout.default.items` only. Leave `layout.queries[].layout.items` as `[]` (test UIBS-03).
109. Write `sys_ux_screen.disable_auto_reflow` = `true` for a responsive page and `false` for a page without responsive. UI Builder writes `sys_ux_macroponent.disable_auto_reflow` = `false` (test UIBS-03). When a modal of the page must keep its rows on a phone, write `true` there and on the screen (4.12.4). [TEST AD2027]

The toolbox sweep (test B1-06) and the backlog tests UIBT-100 to UIBT-102 of 2026-11-28 add these rules. All are [TEST]. The rules from B1-06 say what the builder writes on Save. The rules from the UIBT tests come from runtime and editor checks.

110. To copy the builder, write 9 keys on a plain node: `definition`, `elementId`, `elementLabel`, `eventMappings` (`[]`), `isHidden` (`JSON_LITERAL` `null`), `preset` (`null`), `propertyValues`, `slot` (`null`) and `styles` (`null`). Leave `preset` out when the component has no preset. Add `overrides` on a node with a child (test B1-06).
111. Write `"eventMappings": []` on every node. Without the key the editor rule "Remove orphaned page event handlers" fails on each open, and a Save does not add the key (test UIBT-102). This changes rule 74.
112. To copy the builder, write every property of the definition with its default in `propertyValues`. Appendix E lists the properties and defaults of each component. The runtime needs only the properties that differ from the default (test B1-06, test UIBT-102).
113. Write a translatable property as a `TRANSLATION_LITERAL` with `code` = `global.uxf.<sys_ux_app_config sys_id>.<page sys_ux_macroponent sys_id>.<elementId>.<property>`. Write a JSON default with translatable text inside as a `MAP_CONTAINER` or a `LIST_CONTAINER` (test B1-06).
114. Make an `elementId` the way the builder does. Take the toolbox label in lower case. Replace each character that is not a letter or a digit with `_`. Add `_` and a number (test B1-06).
115. For a component whose definition has `extends`, write the properties of the parent too (test B1-06).
116. Write a column layout as a Container with `scratchPad.uib.layout.columnSection` and child Containers. Write the widths in `overrides.layout.default.styles["grid-template-columns"]`. Write a Flexbox or a Grid as a Container with no `scratchPad` (test B1-06). The runtime does not need `scratchPad`. The editor needs it to show its column controls (test UIBT-102).
117. Write the real `sys_ux_event` sys_id in `event.sysId`. A `null` id runs, but UI Builder shows one error issue for each such target. Never write a wrong id: the runtime follows `apiName`, and the Events tab follows `sysId` (test UIBT-101).
118. `eventMappingId` and `targetId` are free texts. A generator can choose its own strings. Two nodes with the same ids both worked, but keep the ids unique on the page (test UIBT-101).
119. Name every visible root node in `layout.default.items`. A root node that the layout does not name gets a box of 0 by 0 pixels (test UIBT-102).
120. Declare every name that a `props` binding uses. An undeclared name gives an empty value and no error (test UIBT-102). This makes rule 22 exact.
121. Do not write a plain string in the translatable key `content` of a stored alert payload. A UI Builder Save rewrites it to the text `translate(<text>)` (test UIBT-101). Which form survives a Save is not tested. [UNSURE]
122. Offer an event as a trigger only when its `sys_ux_event` row exists. 25 of 1,781 `dispatched_events` references on dev435256 point to no row, and the editor does not list them (test B1-06).
123. When a generator adds a Form bundle, a Playbook bundle or the Activity stream compose bundle the way the builder does, it must also write the page properties and the route parameters. The builder dialog "Select configuration for ..." adds 11 page `props`, `sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters` (test B1-06).

The backlog batches K and L of 2026-11-28 add these rules. All are [TEST].

124. Do not put `${x}` or `{0}` into a `TRANSLATION_LITERAL` message. Both are placeholders and show as nothing. Write such a text as a `JSON_LITERAL` (test UIBT-119, 4.3.1).
125. The before rule "Extract translations from UX Macroponent" rebuilds `required_translations` on every insert and update. A commit does not run it. So rule 89 stays: write the full list on the update set path (test UIBT-119).
126. A custom relay needs the `sys_ux_event` row, its sys_id in `dispatched_events`, and a mapping in `sys_ux_screen.event_mappings`. Its name is free. This makes rule 91 exact (test UIBT-110).
127. For a page of a page collection, `sys_ux_app_route.extension_point` is the field that the runtime needs. Still write both fields, as the builder does. This makes rule 104 exact (test UIBT-117).
128. In `form_factors`, write `max-width` and a `reference`. `macroponent` measures the page element. `page` measures the browser window. `min-width` and an entry with no `reference` never match (test UIBT-118).
129. `root_component_config` of the page wins over `sys_ux_screen.macroponent_config`, key by key. Do not write the same key with two values (test UIBT-122).
130. In a nested repeater, write the inner `repeatWith` as a `REPEATER_ITEM_BINDING` with the category `value`. Read the outer item with the category `parent` and an address that starts with `value` (test UIBT-124). The builder writes the same: inner `{category:"value", address:["items"]}`, outer item `{category:"parent", address:["value","name"]}`, and no `overrides.layout` on either repeater (test UIBS-40). [TEST]
131. For a sub-page, the route must name the parent page and the viewport. `sys_ux_screen.parent_macroponent` can hold the parent page or the app shell. Write the parent page, as the builder does (test UIBT-117).
132. To keep a client state parameter in the URL, write a `state_persistence_config` entry with `persistTo` = `URL`. The page then writes the URL parameter `__state__` (test UIBT-134).
133. `stopPropagation` and `deferred` can be left out. No effect was found for either (test UIBT-134).
134. For a parent with named slots, write the children in `overrides.composition` with a `slot` on each child, and write no `overrides.layout`. [TEST] This is exactly what UI Builder 30.1.12 writes for such a parent, custom or stock, and at runtime every child sat in its slot (test UIBS-40). [TEST] For a default-slot parent the builder does write `overrides.layout`, with children `slot: null`. With `overrides.layout` the run time puts all children into one `sn-layout` element. That element is the only child of the component and has no `slot` attribute. The children keep their `slot` attribute inside `sn-layout`, where the component cannot see them. Every slot stays empty. After a PATCH that removed `overrides.layout`, every slot filled. Seen on two custom components (Drawer with three slots, Clickable Wrapper with one) on a hand-made page of 2026-11-28. Test UIBS-40 later read what the builder writes, for custom and stock parents (see the first sentences of this rule). The stock Custom popover node of the builder has one child with `slot` "content" and no `overrides.layout` (chapter 7, section 7.14), which fits this rule. [TEST]
135. **Compatibility: a reader must accept the old page shapes.** A Share page exported in 2023 was committed unchanged on UI Builder 30.1.12 on 2026-11-28. It rendered, and it opened in UI Builder with no repair prompt. [TEST] It has all of these old shapes:
    - composition nodes with 13 keys (rule 70), with `overrides` `null` and `styles` `null`;
    - no `form_factors`, `keyboard_shortcuts` or `style_config` column in the payload; all three are stored empty (rules 8 and 63);
    - layout `version` `3.0.0`, with `isInline` in `layout.default` and no `queries` (rule 77);
    - `root_component_config` `{ }` (rule 5) and Java-style JSON text such as `"key" : value` (rule 10);
    - old columns in the payload: `component_dependencies`, `macroponent_dependencies`, `da_relay_models`, `interactions`, `interfaces`, `output_prop_mapping`, `ext_controller_dep`, `extension_point`, all empty;
    - event mappings with 8 mapping keys and 8 target keys, `null` in the unused ones, and a `clientScript` target with `sysId` only (rule 52);
    - `data[]` entries with `cachePolicy` `null` and `dependencies` `{ }`;
    - `state_properties[]` entries with empty `fieldType` and `valueType`;
    - `sys_ux_screen.macroponent_config.label` as a `TRANSLATION_LITERAL` with `code` `null` and an empty message;
    - `sys_ux_app_config.landing_path` with the full path `now/kanban-board-project/home`. The page was opened at its full URL. Test UIBT-138 shows that a full path fails for the bare URL of a new experience;
    - `sys_ux_page_property.unique_name` without the `.global.` part, and an empty `sys_ux_page_property.order`.

    A writer must still use today's shapes. The editor differs for the old ones: layout `3.0.0` hides the breakpoint picker. [TEST]
136. **Component drift is silent, so check it yourself.** [TEST] The same 2023 page sets 2 properties that its component no longer has, and it lacks 9 that the component has now. Its event mapping names an event row that now has the label "[Deprecated]" and is not in `dispatched_events` of the component. The Events tab hides that mapping. No preview problem, no editor issue and no console error reports any of this. A checker compares `propertyValues` keys with `sys_ux_macroponent.props`, and each event mapping with `dispatched_events` (chapter 16, section 16.9.16).
137. Address the event of a custom component as `<scope name>.<sys_ux_event.event_name>` in `sourceEventApiName`, for example `x_827743_clickab_0.CLICKABLE_WRAPPER#CLICKED`. Write the `sys_ux_event` sys_id in `sourceEventSysId` and in `sourceEventDefinition.id`. That mapping ran and showed in the Events tab. [TEST]
138. Write node `styles` as `{"default":{…}}`, never as a flat CSS map. An edit in the Styles panel of UI Builder 30.1.12 drops a flat map and keeps only the keys of its own controls (test UIBS-13). [TEST]
139. Write all default properties and `"preset": null` on a node if you want a stable diff. The builder adds them to each node that a user selects, and only to that node (test UIBS-09). [TEST]
140. The three performance keys are optional: `renderStrategy` = `"priority"` on a node, `cachePolicy` and `headers` on a `data[]` entry. The loading mode is not in the macroponent. It is in `sys_ux_screen_attrs.advanced_performance_settings` (test UIBS-19, chapter 3, section 3.12). [TEST] When you write that row, write `required_translations` as `[]`; the builder writes a broken text there.
141. A hand-made `EVENT` target on a component's own dispatched event needs `event.apiName` = `global.<EVENT_NAME>` and `event.sysId` (test UIBW-08). [TEST]
142. Write `gap`, `flex-direction`, `align-items`, `justify-content`, `flex-wrap` and grid columns of a Container in `overrides.layout.default.styles`. In the node `styles` they do nothing, and no error shows (test OPS-1, 4.4.7). [TEST]
143. Give each parent page its own macroponent, screen and route for a sub-page. Do not use one inner macroponent under two parents (test OPS-1, 4.14.1). [TEST]
144. Bind an operand of `CONCAT` to a last value such as `displayValue`, not to a field object (test OPS-1, 4.3.3). [TEST]
145. In a page with a clock or a timer, declare the property `screen` and act on a change of `value.isActive` (tests OPS-1, PV110-T13 and PV110-T14, 4.10.1). [TEST]

Section 4.19 applies these rules to one page. Section 4.20 gives the grammar that the rules refer to.

## 4.18 Open questions

- ANSWERED [PDI]: no table holds layout templates. The ids `5832fd4d53c31010e6bcddeeff7b12db` and `28bde4cd53431010e6bcddeeff7b12cc` are constants in the code of UI Builder (read-only case UIBT-135, section 4.7.4).
- ANSWERED [PDI]: the state name `parFilters` comes from the prop default `@state.parFilters` of `filterConfigurations` (UIBT-135, section 4.9.1).
- What `reference` in `form_factors` means, and whether it has a value other than `macroponent` there. Auto reflow rules use `page`. [PDI] [UNSURE]
- Which screen width the built-in query ids `now_medium` and `now_small` mean. ANSWERED [TEST]: `now_medium` is 1280px and below, and `now_small` is 500px and below (test B1-11).
- Whether "Build responsive" copies the auto reflow rules into the page, as the equal values suggest. [PDI] [TEST] [UNSURE]
- How the relay events of a copied template page reach the app shell when `sys_ux_screen.event_mappings` is empty. [GH] ANSWERED [TEST] UIBT-34: the relay is not needed. A target that names `sn_canvas_core.NAV_ITEM_SELECTED` directly reaches the shell with an empty field (test UIBT-34). Chapter 6, section 6.12.6, has the forms.
- ANSWERED [TEST]: the page of section 4.19 imports and opens as written (test UIBT-100). It works by Table API and by update set. It runs, and UI Builder opens it with no repair prompt.
- Closed: a deployed custom component gets the md5 `sys_id` of 4.1.3. The deploy test showed it for one tag. [NPM] [TEST]
- Whether `event.sysId` can always be `null` when `event.apiName` is set. ANSWERED [TEST] for the events a generator uses: it works at runtime for 12 events (tests UIBT-101 and UIBT-204, section 4.5.2). UI Builder shows one error issue for each such target. Other events of the instance are not tried. [UNSURE]
- What an `INTERACTION` target does at runtime. PARTLY ANSWERED [TEST] (test UIBT-204): the runtime loads the interaction from a registry by `interaction.sysId`, and the next target still runs. What a working interaction shows was not seen. [UNSURE]
- What `isHero`, `isNonDestructive`, `isConfiguration`, `offRowStorageId`, `sourceEventCorrelationId`, `shape`, `selectable`, `children`, `root` and `isInline` do. [UNSURE]
- ANSWERED [PDI]: a field of type `translated_text` or `translated_html` on the table or an ancestor decides the trailing `sys_translated_text` element (read-only case UIBT-130, section 4.2.1). Why older shared files lack it is not proven. [UNSURE]
- ANSWERED [TEST]: a page made only by a generator, with no UI Builder save, opens in UI Builder without a repair step. We proved this for a page with one Heading (section 4.15.2). A later test proved it for set C of section 18.6.3, a page with a button, a data resource and a client script. [TEST] Test UIBT-100 proved it for the page of section 4.19. [TEST]
- ANSWERED [TEST]: the UI Builder assistant rule `b9411a0efff82210763dffffffffff70` expects the key `eventMappings` on every node (test UIBT-102). The rule is "Remove orphaned page event handlers".
- Whether `"align"` in `propertyValues` of a Heading comes from the Save or from selecting the component. [TEST] [UNSURE] The saves of UIBT-40 and UIBT-41 added no `align` key. Test UIBT-32 showed that selecting a node adds its default property values. So selecting is the likely cause. [UNSURE]
- ANSWERED [TEST] (test UIBS-13): an edit in the Styles panel drops a flat `styles` map. The builder rewrites the node `styles` as `{"default":{…}}` (4.4.7).
- What `LEN` does with a value that is not an array. Test UIBT-29 got 0 for a string. [TEST]
- How the platform joins `root_component_config` of the page, `sys_ux_screen.macroponent_config` and the Page Template defaults. PARTLY ANSWERED [TEST]: the page value wins over the screen value, key by key (test UIBT-122, 4.13.2). The Page Template default was not isolated. [UNSURE]
- What the fields `interfaces` and `interactions` hold. They are empty on all 3732 rows. [PDI] [UNSURE]
- ANSWERED [TEST] (test OPS-1): the non-empty form of `keyboard_shortcuts` is an object. Each key is the `sys_id` of a `sys_ux_keyboard_shortcut` row, and each value is a list of targets (4.4.13).
- Whether a sub page needs `sys_ux_macroponent.extension_point`, `sys_ux_app_route.extension_point`, or both. ANSWERED [TEST]: the builder sets both for a page of a page collection and neither for a sub-page of a viewport (test B1-15). The runtime needs `sys_ux_app_route.extension_point` only (test UIBT-117, 4.14.4).
- ANSWERED [TEST]: the runtime does not need `scratchPad` for a column section (test UIBT-102). The key is editor memory.
- Which form of a translatable alert `content` survives a UI Builder Save. A plain string does not (test UIBT-101). [UNSURE]
- Whether a hand-written `CONDITIONAL` node works as a plain part of a page. It works inside a modeless dialog (4.4.10). [UNSURE]

## 4.19 A worked example, built step by step

This section builds one page in six steps. It shows every JSON field in full after each step.
The page has a heading, a button, a data resource, a client state parameter, a client script and three event targets.

### 4.19.1 What the page does and how sure we are

The page shows the number of open incidents in a heading. A button named "Refresh" loads the data again.
While the data loads, the button is disabled.

We put this page together from real pieces. We did not get it from UI Builder as one record.
Test UIBT-100 wrote this page word for word on dev435256. [TEST] It works as written, by Table API and by update set.
It runs. The Refresh button is disabled during the refresh and enabled after it. UI Builder opens the page with no repair prompt and no console error. [TEST]
The test pressed no Save in UI Builder. So we do not know what UI Builder itself would write for this page. [UNSURE]
Every piece has a real source. The table lists them.

| Piece | Copied from | Evidence |
|---|---|---|
| Record fields of an empty page | Our UI Builder test, 4.15 | [TEST] |
| Node with 9 keys | The Cafeteria page in 4.15.1 | [GH] |
| Heading definition `1f6e0643eca7a637e36bd7833549ec9e` and its 5 property keys | 4.4.1 and a community repo page | [SHARE] [GH] |
| Button definition `d37ce8abca89d02905fed903c8e34d8e` and its 7 property keys | 307 of 322 Button nodes in our files have exactly these 7 keys | [SHARE] [GH] |
| Look Up Records `b997a84053021010cbc2ddeeff7b1228` and its 9 input keys | 4.6.4 | [SHARE] |
| Output path `results` and `results.length` | 25 and 12 bindings in our files | [SHARE] [GH] |
| `CONCAT` formula | 4.3.3 | [GH] |
| State entry with 7 keys | 4.9.2 | [PDI] |
| Mapping with 8 keys, target with 8 keys | 4.5 and 4.16.4 | [SHARE] [PDI] |
| `REFRESH` operation with payload `{}` | 4.10.2 | [PDI] |
| Event `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED`, id `32408b42ff7a10109046e490703bf176` | 4.5.2 | [SHARE] [PDI] |
| Client script record fields | Two GitLab exports | [GH] |
| `api.setState(name, value)` | 4.9.3 | [GH] |

The example needs two new `sys_id` values. We made them up for the text. A generator must create real ones.

| Record | `sys_id` in this example |
|---|---|
| The page, `sys_ux_macroponent` | `11111111111111111111111111111111` |
| The client script, `sys_ux_client_script` | `22222222222222222222222222222222` |

![The parts of the worked example and the references between them.](../diagrams/ch04-worked-example.svg)

### 4.19.2 Step 0: the empty page

Start with the record of 4.15. These fields never change in the six steps. [TEST]

| Field | Value |
|---|---|
| `name` | `Home default` |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` |
| `schema_version` | `1.0.0` |
| `props` | `[]` |
| `form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` |
| `keyboard_shortcuts` | `{}` |
| `style_config` | `{}` |
| `disable_auto_reflow` | `false` |

At this point `composition`, `data`, `state_properties` and `internal_event_mappings` are empty. [TEST]
`required_translations` is `[]`. `layout` is the first example of 4.7.5. [TEST]

### 4.19.3 Step 1: add a heading

In UI Builder the author adds the Heading component and types the label "Open incidents".
Three fields change.

- `composition` gets one node.
- `layout.default.items` gets one entry with the same `elementId`.
- `required_translations` gets the label text.

The first save with content also turns `data` into `[]` and `internal_event_mappings` into `{}`. [GH]

`composition`:

```json
[
 {
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "elementId":"heading_1",
  "elementLabel":"Heading 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "hasNoMargin":{"type":"JSON_LITERAL","value":false},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Open incidents"}},
   "level":{"type":"JSON_LITERAL","value":"1"},
   "variant":{"type":"JSON_LITERAL","value":"header-primary"},
   "wontWrap":{"type":"JSON_LITERAL","value":false}},
  "slot":null,
  "styles":null}]
```

`layout`:

```json
{
 "default":{
  "children":null,
  "items":[{"element_id":"heading_1","styles":{}}],
  "root":null,
  "rules":null,
  "styles":{"flex-direction":"column"},
  "templateId":"5832fd4d53c31010e6bcddeeff7b12db",
  "type":"flex"},
 "queries":[
  {
   "layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"},
   "queryId":"custom_ff_1"}],
 "version":"3.1.0"}
```

`required_translations`:

```json
[{"message":"Open incidents","comment":""}]
```

The query part of the layout keeps `"items":[]`. A real responsive page has the same form. [GH]

### 4.19.4 Step 2: add a button

The author adds the Button component below the heading and types the label "Refresh".
The same three fields change.

`composition`:

```json
[
 {
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "elementId":"heading_1",
  "elementLabel":"Heading 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "hasNoMargin":{"type":"JSON_LITERAL","value":false},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Open incidents"}},
   "level":{"type":"JSON_LITERAL","value":"1"},
   "variant":{"type":"JSON_LITERAL","value":"header-primary"},
   "wontWrap":{"type":"JSON_LITERAL","value":false}},
  "slot":null,
  "styles":null},
 {
  "definition":{"id":"d37ce8abca89d02905fed903c8e34d8e","type":"MACROPONENT"},
  "elementId":"button_1",
  "elementLabel":"Button 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "configAria":{"type":"MAP_CONTAINER","container":{}},
   "disabled":{"type":"JSON_LITERAL","value":false},
   "icon":{"type":"JSON_LITERAL","value":null},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "size":{"type":"JSON_LITERAL","value":"md"},
   "tooltipContent":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "variant":{"type":"JSON_LITERAL","value":"primary"}},
  "slot":null,
  "styles":null}]
```

`layout`:

```json
{
 "default":{
  "children":null,
  "items":[{"element_id":"heading_1","styles":{}},{"element_id":"button_1","styles":{}}],
  "root":null,
  "rules":null,
  "styles":{"flex-direction":"column"},
  "templateId":"5832fd4d53c31010e6bcddeeff7b12db",
  "type":"flex"},
 "queries":[
  {
   "layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"},
   "queryId":"custom_ff_1"}],
 "version":"3.1.0"}
```

`required_translations`:

```json
[{"message":"Open incidents","comment":""},{"message":"Refresh","comment":""}]
```

The button uses the text "Refresh" twice, as `label` and as `tooltipContent`. The list holds it once. [GH]
The button has no event mapping yet. A click does nothing.

### 4.19.5 Step 3: add a data resource and bind the heading

The author adds the data resource "Look Up Records". He sets the table `incident` and the condition `active=true`.
He then binds the heading label to a formula. The formula joins a text and the number of records.
Three fields change.

- `data` gets one entry. Its `elementId` is `look_up_records_1`.
- The `label` of `heading_1` becomes a `CLIENT_TRANSFORM` value.
- `required_translations` loses "Open incidents". The text is now a `JSON_LITERAL` inside the formula. Test UIBT-119 watched this. [TEST] The before rule "Extract translations from UX Macroponent" rebuilds the list on every insert and update of the row. It removes an entry that no node uses, and it adds a missing message. A UI Builder Save and a Table API write both run it. An update set commit does not: the list stays as the file has it. A wrong list did not change the page in English. [TEST]

`composition`:

```json
[
 {
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "elementId":"heading_1",
  "elementLabel":"Heading 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "hasNoMargin":{"type":"JSON_LITERAL","value":false},
   "label":{
    "type":"CLIENT_TRANSFORM",
    "transform":{
     "operator":"CONCAT",
     "operands":{
      "type":"LIST_CONTAINER",
      "container":[
       {"type":"JSON_LITERAL","value":"Open incidents: "},
       {"type":"DATA_OUTPUT_BINDING","binding":{"address":["look_up_records_1","results","length"]}}]}}},
   "level":{"type":"JSON_LITERAL","value":"1"},
   "variant":{"type":"JSON_LITERAL","value":"header-primary"},
   "wontWrap":{"type":"JSON_LITERAL","value":false}},
  "slot":null,
  "styles":null},
 {
  "definition":{"id":"d37ce8abca89d02905fed903c8e34d8e","type":"MACROPONENT"},
  "elementId":"button_1",
  "elementLabel":"Button 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "configAria":{"type":"MAP_CONTAINER","container":{}},
   "disabled":{"type":"JSON_LITERAL","value":false},
   "icon":{"type":"JSON_LITERAL","value":null},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "size":{"type":"JSON_LITERAL","value":"md"},
   "tooltipContent":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "variant":{"type":"JSON_LITERAL","value":"primary"}},
  "slot":null,
  "styles":null}]
```

`data`:

```json
[
 {
  "definition":{"id":"b997a84053021010cbc2ddeeff7b1228","type":"COMPOSITE"},
  "elementId":"look_up_records_1",
  "elementLabel":"Look Up Records 1",
  "eventMappings":[],
  "inputValues":{
   "encodedQuery":{"type":"JSON_LITERAL","value":"active=true"},
   "limit":{"type":"JSON_LITERAL","value":"100"},
   "offset":{"type":"JSON_LITERAL","value":null},
   "orderBy":{"type":"JSON_LITERAL","value":"sys_updated_on"},
   "queryCategory":{"type":"JSON_LITERAL","value":""},
   "returnFieldMetadata":{"type":"JSON_LITERAL","value":false},
   "returnFields":{"type":"JSON_LITERAL","value":"number,short_description"},
   "sortType":{"type":"JSON_LITERAL","value":"desc"},
   "table":{"type":"JSON_LITERAL","value":"incident"}},
  "readEvaluationMode":"EAGER"}]
```

`required_translations`:

```json
[{"message":"Refresh","comment":""}]
```

The binding address is `["look_up_records_1","results","length"]`. The first part is the `elementId` of the data entry. [SHARE] [GH]
The entry has `readEvaluationMode` `EAGER`. So the data loads with the page. [SHARE]
`layout` does not change. A data resource has no place on the screen.

The text "Open incidents: " is no longer translatable. That is a limit of this simple formula.
To keep the translation, a real page would use a script with `helpers.translate`. Chapter 6 covers that.

### 4.19.6 Step 4: add a client state parameter and bind the button

The author adds a client state parameter named `isLoading`. Its type is boolean and its first value is `false`.
He then binds the button property `disabled` to the parameter.
Two fields change.

`state_properties`:

```json
[
 {
  "description":null,
  "fieldType":"boolean",
  "initialValue":{"type":"JSON_LITERAL","value":false},
  "label":"isLoading",
  "name":"isLoading",
  "shape":"",
  "valueType":"boolean"}]
```

`composition`:

```json
[
 {
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "elementId":"heading_1",
  "elementLabel":"Heading 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "hasNoMargin":{"type":"JSON_LITERAL","value":false},
   "label":{
    "type":"CLIENT_TRANSFORM",
    "transform":{
     "operator":"CONCAT",
     "operands":{
      "type":"LIST_CONTAINER",
      "container":[
       {"type":"JSON_LITERAL","value":"Open incidents: "},
       {"type":"DATA_OUTPUT_BINDING","binding":{"address":["look_up_records_1","results","length"]}}]}}},
   "level":{"type":"JSON_LITERAL","value":"1"},
   "variant":{"type":"JSON_LITERAL","value":"header-primary"},
   "wontWrap":{"type":"JSON_LITERAL","value":false}},
  "slot":null,
  "styles":null},
 {
  "definition":{"id":"d37ce8abca89d02905fed903c8e34d8e","type":"MACROPONENT"},
  "elementId":"button_1",
  "elementLabel":"Button 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "configAria":{"type":"MAP_CONTAINER","container":{}},
   "disabled":{"type":"STATE_BINDING","binding":{"address":["isLoading"]}},
   "icon":{"type":"JSON_LITERAL","value":null},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "size":{"type":"JSON_LITERAL","value":"md"},
   "tooltipContent":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "variant":{"type":"JSON_LITERAL","value":"primary"}},
  "slot":null,
  "styles":null}]
```

The address of the `STATE_BINDING` is `["isLoading"]`. It is the `name` of the state entry. [PDI]
Nothing sets the parameter yet. The button stays enabled.

### 4.19.7 Step 5: add a client script

The author creates a client script named "Start refresh". The script sets `isLoading` to `true`.
This step changes no field of the macroponent. It adds one `sys_ux_client_script` row. [SHARE] [GH]

```xml
<record_update table="sys_ux_client_script">
    <sys_ux_client_script action="INSERT_OR_UPDATE">
        <controller_preset/>
        <includes/>
        <macroponent display_value="Home default">11111111111111111111111111111111</macroponent>
        <name>Start refresh</name>
        <preset/>
        <required_translations>[]</required_translations>
        <script><![CDATA[/**
 * @param {params} params
 * @param {api} params.api
 * @param {any} params.event
 * @param {any} params.imports
 */
function handler({api, event, helpers, imports}) {
    api.setState('isLoading', true);
}]]></script>
        <script_api_version>2.0.0</script_api_version>
        <sys_class_name>sys_ux_client_script</sys_class_name>
        <sys_id>22222222222222222222222222222222</sys_id>
        <sys_name>Start refresh</sys_name>
        <sys_update_name>sys_ux_client_script_22222222222222222222222222222222</sys_update_name>
        <target>macroponent</target>
        <type>default</type>
    </sys_ux_client_script>
</record_update>
```

The listing leaves out the scope fields and the audit fields. They follow the page record.
The field list and the comment block come from two real exports. [GH]
A handler script has `type` `default`. Its function is named `handler`. [GH]
Chapter 6 covers every field of `sys_ux_client_script`.

### 4.19.8 Step 6: map the events

The author opens the Events tab of the button. He adds two handlers to the click event `sn_button.NOW_BUTTON#CLICKED`.
The first handler runs the client script. The second handler refreshes the data resource.
He then opens the data resource. He adds one handler to the event `sn_uxf.DATA_FETCH_SUCCEEDED`.
That handler sets `isLoading` back to `false`.
Two fields change.

- The `eventMappings` of `button_1` gets one mapping with two targets.
- The `eventMappings` of `look_up_records_1` gets one mapping with one target.

`composition`:

```json
[
 {
  "definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},
  "elementId":"heading_1",
  "elementLabel":"Heading 1",
  "eventMappings":[],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "hasNoMargin":{"type":"JSON_LITERAL","value":false},
   "label":{
    "type":"CLIENT_TRANSFORM",
    "transform":{
     "operator":"CONCAT",
     "operands":{
      "type":"LIST_CONTAINER",
      "container":[
       {"type":"JSON_LITERAL","value":"Open incidents: "},
       {"type":"DATA_OUTPUT_BINDING","binding":{"address":["look_up_records_1","results","length"]}}]}}},
   "level":{"type":"JSON_LITERAL","value":"1"},
   "variant":{"type":"JSON_LITERAL","value":"header-primary"},
   "wontWrap":{"type":"JSON_LITERAL","value":false}},
  "slot":null,
  "styles":null},
 {
  "definition":{"id":"d37ce8abca89d02905fed903c8e34d8e","type":"MACROPONENT"},
  "elementId":"button_1",
  "elementLabel":"Button 1",
  "eventMappings":[
   {
    "eventMappingId":"button_1_clicked",
    "isConfiguration":false,
    "offRowStorageId":null,
    "sourceEventApiName":"sn_button.NOW_BUTTON#CLICKED",
    "sourceEventCorrelationId":null,
    "sourceEventDefinition":{"apiName":"sn_button.NOW_BUTTON#CLICKED","id":null,"type":"UXEVENT"},
    "sourceEventSysId":null,
    "targets":[
     {
      "broker":null,
      "clientScript":{"payload":{"type":"JSON_LITERAL","value":{}},"sysId":"22222222222222222222222222222222"},
      "conditional":null,
      "declarativeAction":null,
      "event":null,
      "operation":null,
      "targetId":"button_1_clicked_start_refresh",
      "type":"CLIENT_SCRIPT"},
     {
      "broker":null,
      "clientScript":null,
      "conditional":null,
      "declarativeAction":null,
      "event":null,
      "operation":{
       "dataBrokerId":"b997a84053021010cbc2ddeeff7b1228",
       "operationName":"REFRESH",
       "parentResourceId":"look_up_records_1",
       "payload":{"type":"JSON_LITERAL","value":{}}},
      "targetId":"button_1_clicked_refresh_data",
      "type":"DATABROKER_OP"}]}],
  "isHidden":{"type":"JSON_LITERAL","value":null},
  "preset":null,
  "propertyValues":{
   "configAria":{"type":"MAP_CONTAINER","container":{}},
   "disabled":{"type":"STATE_BINDING","binding":{"address":["isLoading"]}},
   "icon":{"type":"JSON_LITERAL","value":null},
   "label":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "size":{"type":"JSON_LITERAL","value":"md"},
   "tooltipContent":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Refresh"}},
   "variant":{"type":"JSON_LITERAL","value":"primary"}},
  "slot":null,
  "styles":null}]
```

`data`:

```json
[
 {
  "definition":{"id":"b997a84053021010cbc2ddeeff7b1228","type":"COMPOSITE"},
  "elementId":"look_up_records_1",
  "elementLabel":"Look Up Records 1",
  "eventMappings":[
   {
    "eventMappingId":"look_up_records_1_fetch_succeeded",
    "isConfiguration":false,
    "offRowStorageId":null,
    "sourceEventApiName":"sn_uxf.DATA_FETCH_SUCCEEDED",
    "sourceEventCorrelationId":null,
    "sourceEventDefinition":{"apiName":"sn_uxf.DATA_FETCH_SUCCEEDED","id":null,"type":"UXEVENT"},
    "sourceEventSysId":null,
    "targets":[
     {
      "broker":null,
      "clientScript":null,
      "conditional":null,
      "declarativeAction":null,
      "event":{
       "apiName":"sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
       "payload":{"type":"JSON_LITERAL","value":{"propName":"isLoading","value":false}},
       "sysId":"32408b42ff7a10109046e490703bf176"},
      "operation":null,
      "targetId":"look_up_records_1_fetch_succeeded_set_state",
      "type":"EVENT"}]}],
  "inputValues":{
   "encodedQuery":{"type":"JSON_LITERAL","value":"active=true"},
   "limit":{"type":"JSON_LITERAL","value":"100"},
   "offset":{"type":"JSON_LITERAL","value":null},
   "orderBy":{"type":"JSON_LITERAL","value":"sys_updated_on"},
   "queryCategory":{"type":"JSON_LITERAL","value":""},
   "returnFieldMetadata":{"type":"JSON_LITERAL","value":false},
   "returnFields":{"type":"JSON_LITERAL","value":"number,short_description"},
   "sortType":{"type":"JSON_LITERAL","value":"desc"},
   "table":{"type":"JSON_LITERAL","value":"incident"}},
  "readEvaluationMode":"EAGER"}]
```

Notes on this step:

- The mapping ids and target ids are readable names. Real pages use random strings or readable names. Both work. [SHARE] [GH]
- The first target names the client script by `sysId`. The script row of step 5 names the page in `macroponent`. So the link has two directions. [SHARE]
- In the second target, `parentResourceId` is the `elementId` of the data entry. `dataBrokerId` is its `definition.id`. [GH] [SHARE]
- The third target sets state with no script. Its payload has `propName` and `value`. [SHARE]
- The targets of one mapping are in list order: script first, refresh second. [SHARE]

### 4.19.9 The finished record

The page record now has these values. Every other field is empty.

| Field | Value after step 6 |
|---|---|
| `name` | `Home default` |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` |
| `schema_version` | `1.0.0` |
| `props` | `[]` |
| `composition` | The JSON of step 6: 2 root nodes |
| `layout` | The JSON of step 2 |
| `data` | The JSON of step 6: 1 entry |
| `state_properties` | The JSON of step 4: 1 entry |
| `required_translations` | `[{"message":"Refresh","comment":""}]` |
| `internal_event_mappings` | `{}` |
| `form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` |
| `keyboard_shortcuts` | `{}` |
| `style_config` | `{}` |
| `disable_auto_reflow` | `false` |
| `handled_events`, `dispatched_events` | empty |

The page has no page-level handler. So `internal_event_mappings` is `{}`, as on saved pages with content. [GH]
The page sends no event to its parent. So it needs no relay event and no `sys_ux_event` row.

The example writes two records: one `sys_ux_macroponent` and one `sys_ux_client_script`.
A page also needs a screen, a route and an experience. Chapter 3 covers those records.

### 4.19.10 Check against the rules

| Reference in the example | Points to | Rule in 4.17 |
|---|---|---|
| `layout.default.items[].element_id` `heading_1`, `button_1` | Root nodes of `composition` | 17 |
| `layout.queries[0].queryId` `custom_ff_1` | Key of `form_factors` | 32, 64 |
| `DATA_OUTPUT_BINDING` address part 1 `look_up_records_1` | `data[0].elementId` | 20 |
| `STATE_BINDING` address `isLoading` | `state_properties[0].name` | 21 |
| `clientScript.sysId` `2222...` | The `sys_ux_client_script` row of step 5 | 39, 40 |
| `operation.parentResourceId` `look_up_records_1` | `data[0].elementId` | 27 |
| `operation.dataBrokerId` `b997a840...` | `data[0].definition.id` | 27 |
| `event.sysId` `32408b42...` | Platform `sys_ux_event` row | 43 |
| `event.payload.value.propName` `isLoading` | `state_properties[0].name` | 21 |
| `definition.id` of both nodes | Platform `sys_ux_macroponent` rows Heading and Button | 36 |
| `data[0].definition.id` | Platform `sys_ux_data_broker_composite` row | 38 |
| Message "Refresh" | Entry of `required_translations`, one time | 34, 66 |
| Each target | Exactly one of `clientScript`, `event`, `operation` is set | 53 |

### 4.19.11 What should happen at run time

1. The page loads. The data resource runs, because its mode is `EAGER`. [SHARE]
2. The fetch succeeds. The handler sets `isLoading` to `false`. It was `false` already.
3. The heading shows "Open incidents: " and the number of records.
4. The user clicks "Refresh". The script sets `isLoading` to `true`. The button is disabled.
5. The `REFRESH` operation runs the data resource again.
6. The fetch succeeds. The handler sets `isLoading` to `false`. The button is enabled again.

Test UIBT-100 ran these six steps. [TEST] The event `sn_uxf.DATA_FETCH_SUCCEEDED` does fire after a `REFRESH`. The button was enabled again after each refresh, and only the handler of this event sets `isLoading` to `false`. [TEST] On the Table API page the button was disabled for 168 ms. The heading read "Open incidents: 100", because the limit is 100. Test UIBT-28 had proved the event for the first fetch of an `EAGER` data resource only. [TEST]
A failed fetch would leave the button disabled. A real page would add the same handler to `sn_uxf.DATA_FETCH_FAILED`. [GH] [SHARE]
The input `limit` is 100. So the heading never shows more than 100. [SHARE]

### 4.19.12 The same page with no client script

The first target of step 6 can be an `EVENT` target. Then the page needs no `sys_ux_client_script` row.
This target does the same work as the script of step 5. [SHARE]

```json
{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
 "event":{"apiName":"sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
          "payload":{"type":"JSON_LITERAL","value":{"propName":"isLoading","value":true}},
          "sysId":"32408b42ff7a10109046e490703bf176"},
 "operation":null,"targetId":"button_1_clicked_set_loading","type":"EVENT"}
```

A generator should prefer this form when a handler only sets state. It writes one record less. That advice is ours.

## 4.20 Grammar summary

This section puts the grammar of the JSON fields in one place. Sections 4.3 to 4.12 hold the evidence.
A generator can use this section as a checklist.

The notation is simple.

- `"key"!` is a key that UI Builder always writes in the files we read.
- `"key"?` is a key that some files have and others do not.
- `A | B` means one of the two.
- `[ X, ... ]` is an array of X. `{ <name>: X, ... }` is an object with free key names.
- `TV` is a typed value.
- A line that starts with `reader:` lists forms that real records hold. A reader must accept them. A generator does not write them.

### 4.20.1 Typed value

```text
TV = { "type"!: "JSON_LITERAL",        "value"?: any JSON value }
   | { "type"!: "TRANSLATION_LITERAL", "value"!: { "message"!: string, "comment"!: string, "code"?: null | string } }
   | { "type"!: "MAP_CONTAINER",       "container"!: { <name>: TV, ... } }
   | { "type"!: "LIST_CONTAINER",      "container"!: [ TV, ... ] }
   | { "type"!: "CONTEXT_BINDING",     "binding"!: { "address"!: [ string, ... ], "category"!: "props" | "app" | "session" | "sysprops" } }
   | { "type"!: "STATE_BINDING",       "binding"!: { "address"!: [ stateName, pathPart, ... ] } }
   | { "type"!: "DATA_OUTPUT_BINDING", "binding"!: { "address"!: [ dataElementId, pathPart, ... ] } }
   | { "type"!: "ELEMENT_BINDING",     "binding"!: { "address"!: [ elementId, property, ... ] } }
   | { "type"!: "EVENT_PAYLOAD_BINDING", "binding"!: { "address"!: [ payloadKey, ... ] } }
   | { "type"!: "REPEATER_ITEM_BINDING", "binding"!: { "address"!: [ pathPart, ... ], "category"!: "value" | "index" | "parent" } }
   | { "type"!: "BINARY", "operation"!: { "left"!: TV, "operator"!: binaryOp, "right"!: TV } }
   | { "type"!: "UNARY",  "operation"!: { "operand"!: TV, "operator"!: "NOT" | "NEGATE" } }
   | { "type"!: "CLIENT_TRANSFORM", "transform"!: { "operator"!: transformOp, "operands"!: LIST_CONTAINER } }
   | { "type"!: "CLIENT_TRANSFORM_SCRIPT", "script"!: SCRIPT }
   | { "type"!: "CLIENT_RESPONSIVE_QUERY", "value"!: { "default"!: TV, "queries"!: [ { "queryId"!: queryId, "value"!: TV }, ... ] } }

binaryOp    = "EQUAL" | "NOT_EQUAL" | "AND" | "OR" | ">" | ">=" | "<" | "<=" | "ADD" | "SUB" | "MULTIPLY" | "MOD"
transformOp = "IF" | "CONCAT" | "LEN" | "EMPTY" | "INDEXOF" | "INCLUDES" | "SLICE" | "STRING" | "GET"
            | "WITH" | "LOWERCASE" | "UPPERCASE" | "KEYS" | "LASTINDEXOF" | "WHERE_ONEOF" | "SUM" | "ENTRIES"
            | "WHERE_EQ" | "PICK" | "ANY_GT" | "VALUES" | "ALL_EQ" | "PARSE" | "REPLACE" | "REPLACEALL"
            | "ALL_EMPTY" | "ANY_EQ" | "TRIM"
SCRIPT      = { "apiVersion"!: "1.0.0" | "2.0.0", "inlineScript"!: string | null, "scriptSysId"?: sys_id | null,
                "controllerElementId"?: null, "target"?: null }
queryId     = key of form_factors | "now_small" | "now_medium"      (builder-written: test B1-11)

reader: TRANSLATION_LITERAL value with the key "comments" in place of "comment"
reader: REPEATER_ITEM_BINDING category "label" | "context"
reader: a plain null or a plain JSON value in a place that takes a TV (4.3.6)
```

The operator lists hold the operators that we saw. Other operators can exist. [GH] [SHARE] [PDI]
The operator `<` has 13 uses in 7 GitHub records and 39 uses on the instance. [GH] [PDI]
`MULTIPLY`, `MOD` and the last 19 `transformOp` values are on instance rows only. Section 4.3.3 has the counts. [PDI]
`GET` takes 2 or 3 operands. [PDI]
In `SCRIPT`, at least one of `inlineScript` and `scriptSysId` has a value. [GH] [SHARE]
A generator should fill exactly one of them.
Real pages also hold both together: 346 values in 17 GitHub records. The script text sits next to the id of its `sys_ux_client_script` row. [GH]
Old `apiVersion` `1.0.0` values can lack the `scriptSysId` key: 24 values in 12 GitHub records. [GH]
The categories `sysprops` and `parent` are on instance rows only. See 4.3.2. [PDI]

Two more types occur outside the macroponent fields. This grammar does not cover them.
`AUTH_ROUTE_BINDING` occurs in `sys_ux_page_property.value`, for example in a portal `chrome_header`. [GH]
`APP_PROPERTY` occurs in `sys_ux_app.shell_root_config`. [PDI] Chapter 3 gives both shapes.

### 4.20.2 composition

```text
composition = [ NODE, ... ]

NODE = { "elementId"!:    string, unique in the page
         "elementLabel"!: string
         "definition"!:   { "id"!: sys_id, "type"!: "MACROPONENT" | "MACROPONENT_VIEWPORT" }
                        | { "id"!: "MACROPONENT_VIEWPORT_HEADLESS", "type"!: "MACROPONENT_VIEWPORT_HEADLESS" }
                        | { "id"!: "REPEATER" | "", "type"!: "REPEATER" }
                        | { "id"?: "CONDITIONAL" | "" | null, "type"!: "CONDITIONAL" }
         "propertyValues"!: { <property>: TV | null | plain JSON value, ... } | null
         "eventMappings"!:  [ MAPPING, ... ]
         "isHidden"!:       TV | null
         "slot"!:           null | slotName | tabItemId
         "styles"!:         null | {} | { <css property>: string, ... }
                          | { "default"!: { <css property>: string, ... },
                              "queries"?: [ { "queryId"!: queryId, "value"!: { <css property>: string, ... } }, ... ] }
         "preset"?:         null | { "id"!: sys_id, "controllerElementId"?: dataElementId,
                                     "disabledEventTargetIds"?: [ targetId, ... ],
                                     "disabledConnectedControllerEventTargetIds"?: [ ... ],
                                     "disabledHostEventTargetIds"?: [ ... ],
                                     "controllerDependencyMap"?: { ... } }
         "overrides"?:      null | {} | { "composition"!: [ NODE, ... ], "layout"?: LAYOUT | null }
         "isHero"?:         boolean
         "isNonDestructive"?: boolean
         "extensionPoints"?: [ EXTENSION_POINT, ... ]
         "items"?:          [ TAB_ITEM, ... ]
         "repeatWith"?:     TV
         "conditionals"?:   null | [ { "condition"!: TV, "item"!: NODE }, ... ]
         "bundleLink"?:     { "bundleInstanceId"!: string, "elementType"!: "root" | "member", "originalElementId"?: string }
         "triggers"?:       [ { "id"!: sys_id, "type"!: "SHORTCUT" }, ... ]
         "scratchPad"?:     { "uib"!: { "layout"!: { ... }, "version"!: string }
                                     | { "conditional"!: { ... }, "version"?: string }
                                     | { "hideDelete"!: ..., "hideAddButtons"?: ..., "version"!: string }
                                     | { "type"!: string } }
                          | { "simpleMode"!: ... }
         "styleClass"?:     TV
         "hoistedContent"?: { "id"!: string, "position"!: string, "type"!: "INJECTION_POINT_TARGET" | "INJECTION_POINT_SOURCE" }
         "name"?:           string }

reader: NODE keys "responsiveStyles"?: null, "renderStrategy"?, "defaultRoute"?, "layout"?: LAYOUT,
        "addonExtensionPoints"?, "category"?, "controllerDependencyMap"?, "metadata"?   (instance rows only, 4.4.1)
reader: NODE key "composition"?: [ NODE, ... ]   (legacy; old REPEATER nodes keep their children there, 4.4.4)

TAB_ITEM = { "id"!: string, "label"!: TV, "order"!: number, "type"!: "local" | "template" | "extension_point",
             "icon"?: string | null | TV, "conditional"?: TV, "extensionPoint"?: sys_id | null, "repeatWith"?: string,
             "actions"?: [ { "icon"!: string, "id"!: string, "label"!: string, "tooltipString"!: string }, ... ],
             "colors"?: [ string, ... ], "isDraggable"?: boolean, "isExpanded"?: boolean, "isSelected"?: boolean,
             "modifierLabel"?: string, "count"?: TV,
             "routeType"?: string   (only in the item copy in propertyValues.activeRoute) }

EXTENSION_POINT = { "sysId"!: sys_id, "name"!: string, "controllerElementId"?: dataElementId | null,
                    "controllerDependencyMap"?: { <controller name>: dataElementId, ... } }
```

A generator writes `isHidden` as a `TV`, every member of `propertyValues` as a `TV`, and the `CONDITIONAL` id as `"CONDITIONAL"`. [GH] [PDI]
A parser must accept `null` and plain values there. The property values `activeRoute` and `defaultRoute` of the Tabs viewport are known members that are not typed values (4.3.6, 4.14.2). [GH]
A preset has no `disabledEventTargetIds` key on 39 nodes in 12 GitHub records. The list has ids on 65 instance nodes. [GH] [PDI]
`overrides` has `composition` and no `layout` key on 49 nodes in 26 file records. [GH] [SHARE]
`isHero` is `true` on the Record List Header node of the list bundle. [GH] [PDI]
One 2022 page has a `REPEATER` node with a `composition` key of its own. A reader should walk it. A generator must not write it. [GH]

The first 8 keys with `!` and the key `preset` are the 9 keys of the smallest real node (4.15.1). [GH]
Old shipped nodes can lack some of them (4.4.1). [PDI] A generator writes the 13 keys of 4.4.1 by default. The 9-key form is the second accepted form (rule 70 in 4.17). [SHARE] [GH]

### 4.20.3 Event mappings and targets

```text
MAPPING = { "eventMappingId"!:           string
            "sourceEventApiName"!:       eventApiName | null
            "sourceEventDefinition"!:    { "apiName"!: eventApiName | null, "id"!: null, "type"!: "UXEVENT" }
            "sourceEventSysId"!:         null
            "sourceEventCorrelationId"!: null
            "isConfiguration"!:          false
            "offRowStorageId"!:          null
            "stopPropagation"?:          null | boolean
            "targets"!:                  [ TARGET, ... ] }

reader: MAPPING with no "sourceEventCorrelationId" (7 keys), or with only "eventMappingId", "sourceEventApiName", "targets"
reader: "isConfiguration": null | true

TARGET = { "type"!:              "CLIENT_SCRIPT" | "EVENT" | "DATABROKER_OP"
           "targetId"!:          string
           "clientScript"!:      null | { "sysId"!: sys_id, "payload"?: TV }
           "event"!:             null | { "apiName"!: eventApiName, "sysId"?: sys_id | null, "payload"!: TV | {} }
           "operation"!:         null | { "parentResourceId"!: dataElementId, "dataBrokerId"!: sys_id,
                                          "operationName"!: string, "payload"!: TV }
           "broker"!:            null
           "declarativeAction"!: null
           "conditional"!:       null | TV
           "clientTransformScript"?: "" | null | "javascript(...)"
           "clientTransformScriptUxValue"?: null
           "bundleLinks"?:       [ { "bundleInstanceId"!: string, "elementType"!: "eventMappingTarget" }, ... ] }

reader: TARGET "type": "INTERACTION" with "interaction"?: null | { "controllerDependencyMap"!: { ... }, "inputValues"!: { ... }, ... }
reader: TARGET "sysId"?: string   (instance rows only)

internal_event_mappings = { <event name>: [ TARGET, ... ], ... }
```

The 5 mapping keys `sourceEventDefinition`, `sourceEventSysId`, `sourceEventCorrelationId`, `isConfiguration` and `offRowStorageId` have `!` for writing.
New UI Builder writes them. A reader must accept a mapping without them (4.5.1). [GH] [PDI]
`sourceEventApiName` is `null` on 20 mappings in 5 GitHub pages. `isConfiguration` is `null` on 45 mappings. [GH]
`stopPropagation`, `INTERACTION`, `interaction` and the target key `sysId` are on instance rows only. [PDI] Test B1-07: UI Builder 30.1.12 writes the key `interaction` on every target, and it writes the type `INTERACTION` for a UI interaction handler. [TEST]
`clientTransformScriptUxValue` is mostly on targets in `sys_ux_screen.event_mappings`. [GH] [SHARE]
`event.sysId` is absent on 121 targets in 42 file records. `event.payload` is a plain `{}` on 39 targets. [GH] [SHARE]

The key `conditional` is missing on old targets (4.5.2). New targets have it. [PDI] [SHARE]
`internal_event_mappings` holds targets with no `MAPPING` wrapper. [GH] [SHARE]

### 4.20.4 data

```text
data = [ DATA_ENTRY, ... ]

DATA_ENTRY = { "elementId"!:    string, unique in data
               "elementLabel"!: string
               "definition"!:   { "id"!: sys_id,
                                  "type"!: "COMPOSITE" | "TRANSFORM" | "GRAPHQL" | "REST" | "CLIENT_STATE" | "CONTROLLER" | "SCRIPTLET" }
               "inputValues"!:  { <input>: TV | null, ... }
               "eventMappings"!: [ MAPPING, ... ]
               "readEvaluationMode"?: "EAGER" | "EXPLICIT"
               "dependencies"?: { <controller name>: dataElementId, ... }
               "cachePolicy"?:  null | { "active"!: boolean, "policy"!: "CACHE_ONLY", "ttl"!: number }
                                      | { "active"!: boolean, "policy"!: "NETWORK_ONLY", "delay"!: number }
               "preset"?:       null | { "id"!: sys_id, "controllerElementId"?: string, "disabledEventTargetIds"?: [ ... ] }
               "bundleLinks"?:  [ { "bundleInstanceId"!: string, "elementType"!: "controller", "originalElementId"?: string }, ... ]
               "def"?:          { "sysId"!: sys_id, "type"!: string }
               "headers"?:      null
               "requireExplicitEventMapping"?: null
               "deferred"?:     boolean }
```

`readEvaluationMode` is on 1345 of 1347 data entries in the files. Some app shell entries lack it. [GH] [SHARE] [PDI]
`bundleLinks` can be an empty list. [PDI]
`headers`, `requireExplicitEventMapping` and `deferred` are on instance rows only. The longer `preset` forms are too. [PDI]

### 4.20.5 layout

```text
LAYOUT = {}
       | { "default"!: PART,
           "version"?: "1.0.0" | "2.0.0" | "3.0.0" | "3.1.0",
           "queries"?: [ { "layout"!: PART, "queryId"!: queryId }
                       | { "layout"!: PART, "query"!: { "max-width"!: number, "reference"?: string } }, ... ],
           "disableAutoReflow"?: boolean,
           "styleClass"?: null | TV }

PART = { "type"!:  "flex" | "grid"
         "items"!: [ ITEM, ... ]
         "styles"!: null | { <css property>: string | number | null, ... }
         "rules"?: null | { <css property>: string, ... }
         "templateId"?: null | 32 hex characters
         "children"?: null
         "root"?: null | object
         "isInline"?: null }

reader: PART "type": "rowColumn" | "block"   (instance rows only; "root" is an object on "rowColumn" parts)

ITEM = { "element_id"!: elementId, "styles"?: { <css property>: string | number, ... }, "rules"?: { ... } }
     | { "slotName"!: string, "rules"?: null | { ... }, "styles"?: { ... } }
```

A generator writes `version` `3.0.0` or `3.1.0` (rule 56). The versions `1.0.0` and `2.0.0` are for a reader. [GH] [PDI]
`2.0.0` is on 145 layouts in 26 GitHub records. Those layouts have the old slot shape. [GH]
`styles` is `null` on 722 old-shape parts. `templateId` is `null` on 772 parts. [GH] [SHARE]
147 old slot items have no `rules` key and 5 have no `styles` key. [GH]
The layout key `styleClass` is on 9 layouts in 5 instance rows. [PDI]

The second `ITEM` form is the old slot layout. A generator should write the first form. [GH]
An item with only `element_id` is valid. A page from December 2025 has such items. [GH]

### 4.20.6 props and state_properties

```text
props = [ PROP, ... ]

PROP = { "name"!: string, "label"!: string | null
         "fieldType"!: "string" | "json" | "boolean" | "number" | "choice" | "table_name" | "object" | null
         "valueType"!: "string" | "number" | "json" | "boolean" | null
         "description"?: string | null
         "mandatory"?: boolean, "readOnly"?: boolean, "selectable"?: false, "disabled"?: boolean
         "typeMetadata"?: null | { "choices"?: [ { "label"!: string, "value"!: string }, ... ], "variant"?: string,
                                   "translatable"?: boolean, "schema"?: object, "reference"?: string, "table"?: string }
         "defaultValue"?: any JSON value
         "id"?: string, "inherited"?: false
         "icon"?: string, "required"?: boolean, "translatable"?: boolean, "variant"?: string }

reader: PROP "fieldType": "reference" | "condition_string" | "field" | "field_list" | "icon" | "textarea" | "html"
        | "array" | "integer"; "valueType": "object" | "array"   (instance rows only, 4.8.1)

state_properties = [ STATE, ... ]

STATE = { "name"!: string
          "initialValue"!: TV | null
          "valueType"!: "string" | "boolean" | "number" | "json" | "" | null
          "shape"!: ""
          "fieldType"?: string | null
          "label"?: string
          "description"?: string | null
          "id"?: string }
```

One shipped state entry has no `valueType` key (4.16.3). The Share files have it on all 165 entries. [PDI] [SHARE]

### 4.20.7 The small fields

```text
required_translations    = [ { "message"!: string, "comment"!: string, "code"?: string }, ... ]
form_factors             = { <queryId>: { "max-width"!: number, "reference"!: "macroponent" }, ... }
style_config             = {} | { "classes"!: [ { "name"!: string, "default"!: { "base"!: { <css property>: string, ... } } }, ... ],
                                  "rules"!: [ { "rule"!: string, "styles"!: { ... } }, ... ] }
bundles                  = [ { "definitionId"!: sys_id, "instanceId"!: string, "name"?: string, "useByReference"!: false }, ... ]
keyboard_shortcuts       = {} | { <sys_id of a sys_ux_keyboard_shortcut row>: [ TARGET, ... ], ... }
ext_controller_dep       = [ { "controllerSysId"!: sys_id, "name"!: string, "label"!: string, "eventMappings"!: [ MAPPING, ... ] }, ... ]
output_prop_mapping      = { <output name>: TV, ... }
state_persistence_config = [ { "name"!: string, "delegateToComponent"!: boolean, "persistTo"!: TV, "stateMapping"!: string }, ... ]
root_component_config    = { <root property>: JSON value | "@context/<prop name>", ... }
root_component_definition = { "availableSlots"?: [ string, ... ], "dispatchedEvents"?: [ { "apiName"!: eventApiName }, ... ],
                              "handledEvents"?: [ { "apiName"!: eventApiName }, ... ], "hasUtilityPanel"?: boolean }
handled_events           = sys_id,sys_id,...     (plain text, not JSON)
dispatched_events        = sys_id,sys_id,...     (plain text, not JSON)
```

A page from a generator needs only the first two lines of this block. The other fields stay empty or `{}`. [TEST] [GH]
The fields `interactions` and `interfaces` have no grammar here. They are empty on every row. [PDI]
