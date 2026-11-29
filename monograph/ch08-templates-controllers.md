# Chapter 8. Page templates, page collections, controllers and presets

UI Builder has four tools that let an author reuse work. This chapter describes each one and its records.

- A **page template** is a ready-made page that UI Builder offers when you create a page.
- A **page collection** is a group of sub pages that a host page shows in tabs, in a viewport or in a modal.
- A **controller** is a data resource that packs data, logic and events behind one set of inputs and outputs.
- A **preset** is a saved set of property values and event handlers that links a component to a controller.

The chapter also covers the builders on the UI Builder home page and the **UI interaction** records.

A macroponent is the `sys_ux_macroponent` record that defines a page, a component or a controller. Chapter 4 describes it in full. A data resource is one entry in the `sys_ux_macroponent.data` array of a page. Chapter 5 describes data resources. A sys_id is the 32-character key of a record.

Facts marked [PDI] come from the instance dev435256. We read them with read-only queries.

## 8.1 The four tools and their tables

| Tool | Main table | Label of the table | Rows [PDI] | Other tables |
|---|---|---|---|---|
| Page template | `sys_uib_template` | Builder Template | 24 | `sys_uib_template_category` (8), `sys_uib_template_type` (4), `sys_ux_template_type` (4), `sys_ux_macroponent_type` (23) |
| Page collection | `sys_ux_extension_point` | UX Extension Point | 41 | `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_screen_condition` |
| Controller | `sys_ux_controller` | UX Controller | 76 | `sys_ux_macroponent` with `category` = `controller` or `ui_controller` |
| Component preset | `sys_ux_component_preset` | UX Component Preset | 576 | `sys_ux_client_script` |
| Controller preset | `sys_ux_controller_preset` | UX Controller Preset | 13 | `sys_ux_client_script` |
| UI interaction | `sys_ui_interaction` | UI interactions | 11 | `sys_ui_interaction_type` (3), `sys_ui_interaction_step_definition` (40) |

The official documents name the table behind a page collection: "Page Collections (sys_ux_extension_point) are groups of pages". [DOC] ServiceNow staff also use the two names for one thing: "we kind of refer to page collections internally as extension points". [VID EkVXnbJxhko 19:53]

All of these tables extend `sys_metadata`. [PDI] So each row is an application file. It has a scope and it goes into an update set.

Presets and controllers arrived in the Tokyo release. [VID svsT5rco43Q 21:05] [VID 42ZmioVMfzA 15:30] Page collections arrived in Tokyo too, under the name "viewport extensibility". [VID 42ZmioVMfzA 22:05] A Tokyo video also names an "extension point editor" for viewports and page collections. [VID UdicyG8LdyY 24:50] The Utah experience view lists page collections at the bottom. [VID jK1PO0mlar4 27:15]

## 8.2 Page templates

### 8.2.1 What a page template is

A page template is a `sys_uib_template` row. The row points to a page macroponent through `sys_uib_template.macroponent`. [PDI] UI Builder shows the row as a card when you create a page.

The help text in the Quebec builder said: "Page templates are predefined pages that can be customized to fit your needs. You can choose to reference or copy a page template." [VID Akpc0xarW6s 23:29] A template arrives with components that are already set up. It "may have some additional things like data resources and client scripts". [VID tsH0-pR1elo 0:00] Templates "usually include a layout, some components, and sometimes even data resources already connected". [VID 7e6VyXPOxAw 4:10]

The newer templates also carry controllers. The documents say: "Page templates include controllers that can be used with component presets." [DOC]

### 8.2.2 The template gallery in the builder

You reach the gallery from the page list of an experience. Click the plus icon in "Pages and variants". Then choose a template or choose "Create from scratch instead". [VID Ps2r2KlCA-U 1:32] [VID tsH0-pR1elo 0:00]

![The template gallery in UI Builder. The first row shows Standard record, CI record and Unified map](../images/11-page-templates.jpg)

The figure shows the gallery on the instance. The heading reads "First, select a template". The line under it reads "Templates are fully customizable and receive the latest improvements during system upgrades". [PDI] A search box sits at the top left. The button "Create from scratch instead" sits at the top right. Each card shows a picture and a label.

The gallery changed between releases. The sources report these states:

| Release named by the source | What the source reports | Evidence |
|---|---|---|
| Quebec | A "Page template" field with a help text. A 404 template existed. | [VID Akpc0xarW6s 23:29] [VID V-wu7gaAzuc 10:50] |
| Before Tokyo | Templates were a plain drop-down list. | [VID 42ZmioVMfzA 19:10] |
| Tokyo | A visual gallery with a picture and a description for each template. The top row held Standard record, 404 and Blank record. Older templates sat below. | [VID 42ZmioVMfzA 19:10] |
| Utah | The gallery has a search box. | [VID cHo_uWPeoec 13:00] |
| Vancouver | Newer templates at the top and "Legacy templates" below. There was no new list template. | [VID rYC-uvFaa_8 21:52] |
| Washington | A new list page template, a map template, a Dashboards template and a visualization designer template. | [VID OwlxigbrcMU 14:16] [VID q3kf0-f7wsY 12:41] |

The official documents list two entry points. Current templates use **Create new page > Use template**. Older ones use **View legacy templates**. [DOC]

### 8.2.3 `sys_uib_template`, field by field

| Field | Type | What it holds | Example [PDI] |
|---|---|---|---|
| `sys_uib_template.label` | translated_field, mandatory | The card label in the gallery. | `Standard record` |
| `sys_uib_template.description` | translated_text | The card description. | `This view includes in-depth record information, an interface for commu...` |
| `sys_uib_template.image` | reference to `db_image` | The preview picture on the card. | `97f5dc6b770301102d674a44be5a9924` |
| `sys_uib_template.macroponent` | reference to `sys_ux_macroponent` | The page macroponent that the template offers. | `cb098aac5b9e0110d78e9e7fb681c728` (Standard record page) |
| `sys_uib_template.macroponent_config` | json | Values for the properties of the macroponent. | See 8.2.5 |
| `sys_uib_template.required_properties` | json | The properties that become required URL fields. | See 8.2.5 |
| `sys_uib_template.optional_properties` | json | The properties that become optional URL parameters. | See 8.2.5 |
| `sys_uib_template.type` | string, default `layout` | The kind of template. Choices: `layout` = Layout, `page` = Page. | `page` |
| `sys_uib_template.template_categories` | glide_list to `sys_uib_template_category`, mandatory, default `other` | The gallery categories. | `c60c134b8f5111100ec943a20f71a46d` (Other) on "CI record" |
| `sys_uib_template.associated_types` | glide_list to `sys_uib_template_type` | Type tags of the template. | empty on all 24 rows |
| `sys_uib_template.order` | integer, default `0` | Sort order. | `0`; `200` on Error page |

All 24 rows on the instance have `type` = `page`. No row has `type` = `layout`. [PDI] Twenty rows use the category Other. Four rows have an empty `template_categories` field: "Standard record", "Error page", "Builder Editor Page" and "List Page Template". The dictionary marks the field as mandatory even so. [PDI]

The help text of `macroponent_config` explains its use: "Configuration of the macroponent properties. Those that point to URL fields and parameters should use @context.props bindings to the name of that field or parameter." [PDI]

The help text of `required_properties` reads: "A JSON object that defines properties that the user should be prompted to configure statically or UIB should create required fields on the screen to map them to." The help text of `optional_properties` says the same for optional parameters. [PDI]

### 8.2.4 The templates on the instance

| Label | Macroponent name | `category` of the macroponent | Scope | Required properties |
|---|---|---|---|---|
| Analytics center | Analytics center | `page` | `sn_app_analytics_w` | none |
| Attachment page | Attachment page macroponent | `page` | `global` | `attachmentld`, `targetAttachmentld` |
| Builder Editor Page | Builder Template | `page` | `sn_builder_core` | `macroponentId` |
| CAB meeting | CAB meeting template | `page` | `sn_mtg_cab` | `meetingId` |
| Calendar | Calendar template ex | `page` | `sn_app_ux_commons` | none |
| CI record | CI Record Default | `page` | `sn_cmdb_ws` | `table`, `sysId` |
| Dashboard library | Default | `page` | `sn_app_analytics_w` | none |
| Dashboards | Dashboards | `page` | `sn_app_analytics_w` | none |
| Data Visualization library | Default | `page` | `sn_app_analytics_w` | none |
| Error page | 404 | `page` | `sn_uib_base_aw` | none |
| Guided Setup Task page Template | playbook | `macroponent` | `sn_ads_setup` | `setupId` |
| IA configuration - Blank Container | IA - Configuration task template | `page` | `sn_ia_config` | none |
| KPI Details | KPI Details | `page` | `sn_app_analytics_w` | `uuid` |
| List Page Template | List Menu Template Page | `page` | `sn_now_list_common` | none (optional: `listId`) |
| Playbook: horizontal focused | Focused Horizontal | `macroponent` | `sn_playbook_exp` | `table`, `sysId` |
| Playbook: horizontal stacked | Stacked Horizontal | `macroponent` | `sn_playbook_exp` | `table`, `sysId` |
| Playbook: vertical focused | Focused Vertical | `macroponent` | `sn_playbook_exp` | `table`, `sysId` |
| Playbook: vertical stacked | Stacked Vertical | `macroponent` | `sn_playbook_exp` | `table`, `sysId` |
| Record page 3 column layout | Record page 3 column layout | `page` | `sn_km_uib` | `table`, `sysId` |
| Simple List Page Template | Simple List Page | `page` | `sn_now_list_common` | none |
| Standard record | Standard record page | `page` | `sn_record_page` | `table`, `sysId` |
| Theming preview | Theme Preview | `page` | `global` | none |
| Unified map | CMDB Unified Map | `page` | `sn_cmdb_ws` | none |
| Visualization designer | Visualization designer | `page` | `sn_app_analytics_w` | `sysid` |

All rows are [PDI]. "none" means that `sys_uib_template.required_properties` is empty. The property names `attachmentld` and `targetAttachmentld` are spelled with a lower-case letter l in the record. The Visualization designer row spells its property `sysid`, with a lower-case i.

Five templates point at a macroponent whose `category` is `macroponent`. That value is not in the choice list of `sys_ux_macroponent.category`. [PDI] The templates still work as gallery entries.

The template rows live in many scopes. A plugin or a store application adds its own templates by shipping `sys_uib_template` rows. [PDI] A community repository does the same for a portal application. It ships 12 rows such as `label` = `Portal Centered Column with Sidebars`. [GH]

A GitLab repository holds 15 more rows of the same family, in the scope `x_555051_incatec_0`. [GH] The rows use three labels: `Portal Centered Column with Sidebars`, `Portal Main Content with Right Rail` and `Portal Page with Background`. Each row fills `sys_uib_template.associated_types` with two sys_ids. The first is the type Portal (`f198e5625311101017caddeeff7b120d`). The second is Layout (`d5d732935301101017caddeeff7b12b3`) or Page (`dcc732935301101017caddeeff7b1255`). [GH] The sys_ids match the `sys_uib_template_type` rows in 8.2.6. [PDI] So portal templates use `associated_types`, while the 24 rows on the instance leave it empty. The exported rows hold no value for `type`, `template_categories`, `required_properties` or `macroponent_config`. [GH]

**The page templates that Horizon documents.** The Horizon Design System site has 17 page template pages for the release "Brazil". [DOC] ([Horizon, page templates](https://horizon.servicenow.com/workspace/page-templates)) The list is the vendor's design documentation. It is not the same as the `sys_uib_template` rows above.

| Group | Horizon slugs |
|---|---|
| Record and list | `record`, `record-page-vertical`, `related-records`, `standard-list`, `search-results`, `csm-interaction-record` |
| Knowledge | `knowledge-view`, `knowledge-article-template-selector-modal`, `knowledge-category-picker-modal`, `version-compare`, `request-translation`, `add-blocks` |
| Modals | `confirm-publish-modal`, `retire-confirmation-modal` |
| CMDB | `ci-infrastructure-relationships`, `ci-service-relationships` |
| Analytics | `kpi-details` |

- The grouping is ours. Horizon gives a flat list.
- Horizon says that the two CMDB templates come with the plugin `com.snc.cmdb.page.templates`, active by default from San Diego. [DOC]
- The Horizon page of the record template says that the Tabs component replaced Record Tabs in Tokyo. [DOC] ([Horizon, Record page template](https://horizon.servicenow.com/workspace/page-templates/record?release=brazil))
- We did not match the 17 slugs with the template rows of dev435256. [UNSURE]

### 8.2.5 The JSON in a template row

`sys_uib_template.required_properties` and `sys_uib_template.optional_properties` each hold a JSON array. Each item has up to three keys. [PDI] The "Attachment page" row leaves out `testValue`. The "Error page" row holds an empty array, `[]`. [PDI]

| Key | What it holds | Values seen |
|---|---|---|
| `name` | The name of a property of the template macroponent. | `table`, `sysId`, `uuid`, `query`, `meetingId`, `setupId`, `macroponentId`, `listId` |
| `testValue` | The value that UI Builder uses in the editor preview. | `"task"`, `"cmdb_ci"`, `"incident"`, `"-1"`, `""`, `null`, a fixed sys_id |
| `generator` | A rule that makes a test value. | `null`, `"gr:task"`, `"gr:cmdb_ci"` |

The Standard record template holds this in `sys_uib_template.required_properties`: [PDI]

```json
[
  { "name": "table", "testValue": "task", "generator": null },
  { "name": "sysId", "testValue": null, "generator": "gr:task" }
]
```

And this in `sys_uib_template.optional_properties`: [PDI]

```json
[
  { "name": "query", "testValue": "", "generator": null },
  { "name": "extraParams", "testValue": "", "generator": null },
  { "name": "views", "testValue": "", "generator": null },
  { "name": "selectedTab", "testValue": "", "generator": null }
]
```

The videos show the effect. The wizard fills the required parameters `table` and `sysId` and the optional parameters by itself. [VID 42ZmioVMfzA 19:10] [VID f9LgeUoMEE0 0:47] After you create the page, UI Builder says it "set some test values". [VID 42ZmioVMfzA 30:10] The editor preview uses `table = task` and a sample sys_id. [VID Eg39zYa-w9I 5:05]

The generator value `gr:task` appears next to a `null` test value. It tells UI Builder to pick a sample record from the table `task` (test UIBS-17). [TEST] With `generator` `gr:task`, the builder wrote the sys_id of an existing `task` record into the test values row when it created the page. The editor then showed "Test values (6)" and the hint "We set the test values for you".

The four Playbook templates declare `table` and `sysId` too. The two "focused" rows use a fixed test value: `sysId` = `"-1"` with `table` = `"incident"`. [PDI] The value `-1` means a new record. [VID YKHqQ7Rm-Wo 2:05]

Only one row on the instance fills `sys_uib_template.macroponent_config`. It is "Builder Editor Page". [PDI] The field uses the same typed value format as `sys_ux_screen.macroponent_config`:

```json
{
  "bare": { "type": "JSON_LITERAL", "value": true },
  "headerLevel": { "type": "JSON_LITERAL", "value": "1" },
  "scrollable": { "type": "JSON_LITERAL", "value": "y" },
  "applications": {
    "type": "ELEMENT_BINDING",
    "binding": { "address": ["uib_appshell_container", "allScopes"] }
  }
}
```

The block shows 4 of the 12 keys in that record. [PDI]

UI Builder keeps editor test values in another table. `sys_uib_screen_test_values` has the fields `screen`, `macroponent` and `macroponent_config`. It had 706 rows on the instance at our last count. The count grows when authors create pages. [PDI] A Share update set shows test values that are keyed by a controller sys_id: `{"029f04e053610110ac9bddeeff7b1294":{"inputTable":null,"isMappedToAppShell":true,...}}`. [SHARE]

An exported application shows the plain form of the test values. The application is "Cafeteria Management", in the scope `x_1183263_servic_0`. Its author made a record page from the Standard record template. [GH] [VID Eg39zYa-w9I 5:05] The `sys_uib_screen_test_values.macroponent_config` of that page holds this: [GH]

```json
{ "table": "task", "sysId": "56c940b6f8b6021008dd9cfea425acbd", "query": "", "extraParams": "", "views": "", "selectedTab": "" }
```

The keys are the required and the optional properties of the template, in one flat object. The value `task` equals the `testValue` in the template row. The sys_id comes from the generator `gr:task`. Test UIBS-17 confirmed it. [TEST] For a new page from the template "Standard record", the builder wrote this into `sys_uib_screen_test_values.macroponent_config`:

```json
{"table":"task","sysId":"08a027f0553743102ca070799200e812","query":"","extraParams":"","views":"","selectedTab":""}
```

The flat object has exactly the 2 required and the 4 optional names of the template. The sys_id is a real `task` record. A template with no generator gives `null` values: the Dashboards page got `{"sysId":null,"tabSysId":null,…}`. UI Builder writes one test value row for each screen. The row of a page with no parameters has an empty `macroponent_config`. [GH]

### 8.2.6 Categories and types

`sys_uib_template_category` has the fields `name` and `label`. All 8 rows are in the scope `global`. [PDI]

| `name` | `label` | sys_id |
|---|---|---|
| `record_page` | Record page | `2f6c1b4b8f5111100ec943a20f71a4fb` |
| `dashboard` | Dashboard | `556cd34b8f5111100ec943a20f71a4eb` |
| `search_results_page` | Search results page | `568c9b4b8f5111100ec943a20f71a42b` |
| `process_driven_page` | Process-driven page | `689c5b4b8f5111100ec943a20f71a41f` |
| `list_page` | List page | `797c5b4b8f5111100ec943a20f71a415` |
| `landing_page` | Landing page | `8b5cd34b8f5111100ec943a20f71a4e8` |
| `error_page` | Error page | `c08c5b4b8f5111100ec943a20f71a464` |
| `other` | Other | `c60c134b8f5111100ec943a20f71a46d` |

No template row on the instance uses a category other than Other. [PDI]

`sys_uib_template_type` has the fields `name` and `label`. All 4 rows are in the scope `global`. [PDI]

| `name` | `label` | sys_id |
|---|---|---|
| `workspace` | Workspace | `4a78e5625311101017caddeeff7b1205` |
| `layout` | Layout | `d5d732935301101017caddeeff7b12b3` |
| `page` | Page | `dcc732935301101017caddeeff7b1255` |
| `portal` | Portal | `f198e5625311101017caddeeff7b120d` |

A different table has a similar name. `sys_ux_template_type` (UX Template Type) describes a kind of template macroponent and the component types that it allows. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_template_type.name` | string, mandatory | Internal name. |
| `sys_ux_template_type.label` | string, mandatory | Display name. |
| `sys_ux_template_type.api_name` | string | Scope prefix plus name. |
| `sys_ux_template_type.base_macroponent` | reference to `sys_ux_macroponent`, mandatory | The base macroponent of this kind of page. |
| `sys_ux_template_type.composition_restriction_type` | choice: `allow`, `block` | How UI Builder reads the type list. Help text: "Interpretation of the defined restrictions". |
| `sys_ux_template_type.macroponent_type_restrictions` | glide_list to `sys_ux_macroponent_type` | The macroponent types that the rule names. |

| `api_name` | `label` | `base_macroponent` | Restriction | Types in the list |
|---|---|---|---|---|
| `global.record-page` | Record Page | Record Page Template | `allow` | Layout, Record Aware, Core |
| `global.screen` | screen | Page Template | `allow` | Core, Layout, Record Aware, Visualization |
| `global.landing-page` | Landing Page | Page Template | `allow` | Landing Page |
| `sn_uxf_dashboard.dashboard` | Dashboard | Dashboard Template | `allow` | Dashboard |

All four rows are [PDI].

`sys_ux_macroponent_type` (UX Macroponent Type) holds the type tags. A macroponent lists its tags in `sys_ux_macroponent.associated_types`. The table has the fields `name`, `label` and `api_name`. It has 23 rows on the instance. [PDI]

| `api_name` | `label` |
|---|---|
| `global.core` | Core |
| `global.layout` | Layout |
| `global.record-aware` | Record Aware |
| `global.visualization` | Visualization |
| `global.landing-page` | Landing Page |
| `global.root` | Root Type |
| `global.shared-page` | Shared Page |
| `sn_uxf_dashboard.dashboard` | Dashboard |
| `sn_ui_builder.inputs` | Inputs |
| `sn_ui_builder.controls` | Controls |
| `sn_ui_builder.messaging` | Messaging |
| `sn_ui_builder.utilities` | Utilities |
| `sn_ui_builder.data-visualization` | Data Visualization |
| `sn_ui_builder.containers` | Containers |
| `sn_ui_builder.navigation` | Navigation |
| `sn_ui_builder.content` | Content |
| `sn_cmpnt_builder.embeddable` | Embeddable |
| `sn_cmpnt_builder.ui_interaction` | UI Interaction |
| `sn_cmpnt_builder.modal` | Modal |
| `sn_cmpnt_builder.modeless` | Modeless |
| `sn_cmpnt_builder.variant` | Variant |
| `sn_chart_renderer.custom-chart-renderer` | Custom Chart Renderer |
| `sn_ne_menu_editor.simpleLayout` | Simple layout |

All rows are [PDI].

The tag Shared Page has a use that a video shows. Open the page definition from the UI Builder menu. The video uses **Developer > Open page definition**. On dev435256 the path is **Open related records > Open page definition**. [PDI] Set "Associated types" to "Shared page". The page then shows as a page template for other experiences. One place is the "Create tab" form of the contextual sidebar. [VID SfudBJygD7g 23:16] That form has a label, a page template, the option "Use original template", an icon and an order. The contextual sidebar supports one page for each tab. [VID SfudBJygD7g 24:23] [VID SfudBJygD7g 4:06] The tag is not needed when you create the page inside the target workspace. [VID SfudBJygD7g 23:16] The sys_id of the tag is `a094b3d2773210106e224a2a69106123`. [PDI]

### 8.2.7 The wizard, step by step

The steps below join several videos. Labels changed a little between releases.

1. Open the experience. Click the plus icon in "Pages and variants". [VID Ps2r2KlCA-U 1:32]
2. Choose "Create a new page". [VID gsV8oXPJ79U 1:15]
3. Search for the template and click it. UI Builder shows details and a preview. [VID UdicyG8LdyY 36:12]
4. Click "Use template". [VID 42ZmioVMfzA 30:10]
5. Type the page name. The URL path follows the name. Click Continue. [VID O9wzfnGujvY 12:26] [VID gsV8oXPJ79U 1:15]
6. Check the required and optional parameters. The template fills them. Click "Looks good". [VID fWcUhdM3sTk 1:22]
7. Name the variant. Add audiences and conditions if you need them. [VID Ps2r2KlCA-U 1:32]
8. Click Create. Then click "Open in editor". [VID eB1Kr7kp1_4 43:00]

A variant is one `sys_ux_screen` row of a page. Chapter 3 describes it. An audience is a `sys_ux_applicability` row that limits a variant to some users.

One source says you cannot add parameters inside the template wizard. [VID VEwmfs3HHwI 43:27]

A newer wizard adds a step named "build your page across breakpoints". It offers responsive or non-responsive. The speaker places it in Yokohama. [VID O9wzfnGujvY 13:38] A Xanadu video says that no template is responsive yet. [VID 1Hcr4odti6A 6:42]

You can also start a variant from a template. Choose "Add a variant to a page", pick the page, then pick the template. [VID fWcUhdM3sTk 4:13] [VID 3BPPa1GowNQ 0:00]

### 8.2.8 Reference or copy, and what an upgrade does

Older releases asked one more question after you picked a template. The sources give the two options with slightly different words.

| Option | Words in the source | Effect | Evidence |
|---|---|---|---|
| Reference | "Reference the page template and its data"; "Use the original page - customization will be limited"; "Use the original template" | The page opens read-only in UI Builder. The page changes when an upgrade brings a new version of the template. | [VID tsH0-pR1elo 0:48] [VID Eg39zYa-w9I 3:22] [VID cO9wiUCRY7k 3:35] [DOC] |
| Copy | "Copy the contents of the template"; "Copy contents of the page - fully customizable" | You own a copy and you can edit it. The copy does not change on upgrade. | [VID tsH0-pR1elo 0:48] [VID Eg39zYa-w9I 3:22] [VID 9cmCOxE2gaY 16:13] [DOC] |

The dialog title in one video is "How would you like to use this page?". [VID Eg39zYa-w9I 3:22] The documents require the role `admin` to create a page from a legacy template. [DOC] The dialog also has an "advanced settings" section. No source opens it. [VID tsH0-pR1elo 2:25]

One speaker compares the reference option to a route that maps to a shared page. [VID V-wu7gaAzuc 10:50] The records support that reading. A screen can point `sys_ux_screen.macroponent` at a page that another application ships. Ten screens in one Share update set do this. They point at platform pages such as "Search results", "Simple List" and "KPI Details". The pages themselves are not in the update set. [SHARE] So a reference needs only the route, the screen collection and the screen. A copy needs a new `sys_ux_macroponent` row as well.

One exported application proves the copy option record by record. The author of "Cafeteria Management" chose "Copy contents of the page - fully customizable" for a list page. [VID Eg39zYa-w9I 3:22] The export holds a new page macroponent in the scope of the application. Its `composition` has 66,996 characters. [GH] Section 8.2.11 lists all records of that copy.

![Records behind a template: the gallery entry, and the two ways a screen can use the template page](../diagrams/ch08-template-records.svg)

The sources do not agree on what current releases do.

- The official documents keep the two options only for legacy templates. Current templates have one button, "Use template". [DOC]
- A Tokyo video says that a page made from a template is a copy that you own. It does not change when the template changes. To adopt a newer template, create a new variant from it and repeat your changes. [VID UdicyG8LdyY 39:40]
- A Vancouver video still shows the choice between the original and "Copy contents of page". [VID rYC-uvFaa_8 21:52]
- The gallery on the instance says: "Templates are fully customizable and receive the latest improvements during system upgrades". [PDI]

The last statement fits the controller model. A copied page still points at shipped controllers and shipped presets by sys_id. ServiceNow can change those records in an upgrade. Speakers say that controller changes reach every page that uses the controller. [VID QjHOqdHRybk 56:18] Presets are called "upgradable" too. [VID QjHOqdHRybk 57:10] No source states that this is the meaning of the gallery text. [UNSURE]

Two more warnings come from the videos. Pages made from templates were not reliable in the past: "some things would work, some things wouldn't". [VID U0ypBJ72syQ 14:29] A template page can open blank after creation. Clear the UI Builder cache and reload. [VID q3kf0-f7wsY 12:41]

### 8.2.9 A template is not a duplicate variant

"Duplicate variant" copies an existing variant of a page. You find it on the menu of the variant. The dialog asks for a name, audiences and conditions. [VID UIpIx6n_uyg 38:59] A copied variant clones the layout, the components, the presets and the controllers. [VID sWBpJKOoWrs 28:09]

Most shipped pages are read-only. So an author duplicates the variant and sets the order so that the copy wins. The shipped variant stays in place and still receives updates. [VID rYC-uvFaa_8 6:38] [VID NjvDtO5U8X0 2:52]

The copy itself does not receive updates. A record on the instance says so. `sys_uib_hook` (UI Builder Hook) has one row. It belongs to the scope `sn_sow_record`. [PDI]

| Field | Type | Value in the row [PDI] |
|---|---|---|
| `sys_uib_hook.hook_type` | choice: `NOW_ALERT#DUPLICATE_BANNER` (the default), `NOW_MODAL#DUPLICATE_POPUP` | `NOW_MODAL#DUPLICATE_POPUP` |
| `sys_uib_hook.context_table_name` | table_name, mandatory | `sys_ux_screen` |
| `sys_uib_hook.context_table_document_id` | GUID, mandatory | `ddd9404843fa2110f20fff53e9b8f2bf` |
| `sys_uib_hook.hook_payload` | json, mandatory | See below |
| `sys_uib_hook.order` | integer, mandatory, default `100` | `100` |
| `sys_uib_hook.required_translations` | json_translations | The message text |

```json
{
  "message": "Duplicated variants will not automatically receive upgrades. Instead, you can configure the variants in the admin center for the latest, upgrade safe options.",
  "buttonText": "Go to SOW Admin Center",
  "url": "now/sow-admin/sow-configurations",
  "learnMoreUrl": "api/now/v1/context_doc_url/admin-center-sow"
}
```

The row ties a message to one screen record. The two hook types suggest when UI Builder shows it: as a banner or as a pop-up when an author duplicates that variant. We did not see the pop-up in the builder. No such pop-up showed on the five pages of test UIBS-17. [UNSURE]

### 8.2.10 Rules that come with specific templates

| Template | Rule | Evidence |
|---|---|---|
| Standard record | Required parameters `table` and `sysId`. Optional `query`, `extraParams`, `views`, `selectedTab`. | [PDI] [VID f9LgeUoMEE0 0:47] |
| Standard record | Give the page the path `record`. Then list rows open it by default. Another path "doesn't work". | [VID Xzd9dt6Lu-w 1:35] [VID yZVH38ikxcg 5:41] |
| Standard record | A new record uses `sysId` = `-1`. | [VID YKHqQ7Rm-Wo 2:05] |
| List | Arrives with a List controller, a Resizable panes component, a List menu and a default list menu configuration. | [VID yZVH38ikxcg 2:57] |
| List | Brings one optional parameter. The template row names it `listId`. A video caption gives `list-id`. | [PDI] [VID HR32lso2q1Y 2:58] |
| Simple list | The page must sit at the path `simple-list`. | [VID D_1qP3bbP34 35:04] |
| Simple List | Page parameters `table` (required), `listTitle`, `query`, `disableInlineEditing`. The template row on the instance declares no properties. | [DOC] [PDI] |
| Dashboards | No required parameters. Optional `sysId`, `tabSysId`, `filter`, `edit`, `element`, `unifiedFiltersParam`. | [PDI] |
| KPI Details | Required `uuid`. Path `ac-kpi-details`. The optional list starts with `scoreDate`, `breakdowns` and `domain`. | [PDI] [VID gsV8oXPJ79U 1:15] |
| Dashboards | Path `dashboards`. | [VID gsV8oXPJ79U 1:15] |
| Dashboard Overview | Path `all-dashboards`. Optional `filter`. The instance has no template row with this label. | [VID gsV8oXPJ79U 1:15] [PDI] |
| Visualization designer | Required `sysid` in the template row. The video says `sysId`. | [PDI] [VID gsV8oXPJ79U 1:15] |
| Dashboards | The template brings client scripts with it. | [VID A1Cun1VSUAY 35:50] |
| Dashboards (Platform Analytics set) | Paths must be exact, because the pages open each other by route name. | [VID gsV8oXPJ79U 6:09] |
| Theming preview | A page with many components, to check theme changes fast. | [VID mxQ0GZDhIWA 7:22] |
| Any | "Page templates are not supported inside a page collection." | [DOC] |

The route of a page is the `sys_ux_app_route.route_type` value. Chapter 3 covers routes.

The official documents name more templates. [DOC]

- Record page, Record page vertical, Related records
- List page, Standard list page, Simple List
- Search Results, Analytics Center, Knowledge view, Agent assist, CI infra relationships
- App shell with breadcrumb navigation, Header app shell

Record page vertical needs the plugin `sn_rec_pg_vertical`. [DOC]

### 8.2.11 Records that result from a template page

The official documents do not list the records that the wizard writes. [DOC] The record model gives the minimum set.

| Record | Reference mode | Copy mode |
|---|---|---|
| `sys_ux_app_route` | New row. `route_type` = the path. `fields` and `optional_parameters` come from the template properties. | Same |
| `sys_ux_screen_type` | New row. | Same |
| `sys_ux_screen` | New row. `macroponent` = the template macroponent. | New row. `macroponent` = the new copy. |
| `sys_ux_macroponent` | No new row. | New row that copies the template page. |
| `sys_ux_client_script` | No new row. | One new row for each client script of the template page. |
| `sys_ux_addon_event_mapping` | No new row. | One new row for each mapping of the template page. |
| Nested `sys_ux_app_route` | No new row. | One new row for each route in a viewport of the template page. |
| `sys_uib_screen_test_values` | New row with the test values. | Same |

The reference column rests on the Share evidence in 8.2.8 and on test UIBS-17. [TEST] The test used the legacy template "Knowledge View" with the option "Use the original page". The builder wrote 5 rows only: `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_uib_screen_test_values` (empty) and one `sys_uib_search_facet_item_m2m_element` row. `sys_ux_screen.macroponent` points at the shipped macroponent "Knowledge View" (`3094297373311010b29f2e46fbf6a7a1`). The builder made no macroponent and no client script. The editor opens with the banner "Read-only. The page definition and page are in different application scopes."

The copy column rests on an exported application, "Cafeteria Management". Its author made two pages from templates. The records date from October 2024. The time stamps of the records group them by builder step. [GH]

| Step in the video | Records written in the scope of the application [GH] |
|---|---|
| Page "list" from the List template, with "Copy contents of the page" [VID Eg39zYa-w9I 3:22] | 1 `sys_ux_screen_type`, 1 `sys_ux_app_route` (`route_type` = `list`), 1 `sys_ux_macroponent`, 11 `sys_ux_client_script`, 5 `sys_ux_addon_event_mapping`, 2 more `sys_ux_app_route` rows for modal pages, 1 `sys_ux_screen`, 1 `sys_uib_screen_test_values`. All within 4 seconds. |
| Page "record" from the Standard record template [VID Eg39zYa-w9I 5:05] | 1 `sys_ux_screen_type`, 1 `sys_ux_app_route`, 1 `sys_ux_macroponent`, 1 `sys_ux_client_script`, 1 `sys_ux_screen`, 1 `sys_uib_screen_test_values`. All within 3 seconds. |

The record route has `route_type` = `record`, `fields` = `table,sysId` and `optional_parameters` = `query,extraParams,views,selectedTab`. These are the required and optional properties of the template row in 8.2.5. The `props` of the copied page mark `table` and `sysId` with `"mandatory": true`. [GH]

A copy is a deep copy. It changes some references and it keeps others. [GH]

| Part of the copy | What the builder does | Evidence |
|---|---|---|
| Page macroponent | New sys_id. `extends` stays Page Template. No field points back at the `sys_uib_template` row. | [GH] |
| Client scripts | New sys_ids. The references inside the copy point at the new rows: `eventMappings[].targets[].clientScript.sysId`, `internal_event_mappings` and `scriptSysId`. | [GH] |
| `sys_ux_addon_event_mapping` rows | Copied. `parent_macroponent` = the copy. `source_da` still points at platform declarative actions. | [GH] |
| Routes inside the modal viewport of the page | Copied. `parent_macroponent` = the copy. `parent_macroponent_composition_element_id` = `modalContainerViewport`. `screen_type` still points at platform screen collections. | [GH] |
| Events | No new `sys_ux_event` rows. `handled_events` and `dispatched_events` point at platform events. | [GH] |
| Controllers and presets | Not copied. The page names them by sys_id. | [GH] |

One `sys_ux_addon_event_mapping` row ties a declarative action to a page event. Chapter 10 covers the table.

The copy has side effects that an author does not see. [GH]

- The cafeteria application now owns add-on event mappings for platform actions such as `create-new-uxf` and `sow_list_new_problem_task`.
- One copied modal route kept `app_config` = `4d69d0ed73c4301045216238edf6a7ea`. That is Service Operations Workspace. The other copied route has an empty `app_config`.
- The modal viewport has `defaultRoute` = `list_modal_page`. The application has no route with that `route_type`. Whether the platform resolves it at run time is not known. [UNSURE] Test UIBT-117 did not settle it: a hand-made Viewport Modal did not open in two forms. On dev435256 the component "Viewport Modal" declares no property `defaultRoute`. [PDI]
- Event names in the copy keep the sys_id of the source page. The list page fires `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. That sys_id is the page macroponent "List" in the scope `sn_uib_base_aw`. [GH] [PDI] No `sys_uib_template` row on our instance points at that page. [PDI]

The copied Standard record page shows the rule for controllers. Its `data` array holds the element `record` with `definition.id` = `029f04e053610110ac9bddeeff7b1294`. 29 of its 46 composition nodes carry a `preset` key with a platform preset sys_id. No preset record is in the application. [GH] So a copied page still follows upgrades of the controller and of the presets. This fits the gallery text in 8.2.8.

The evidence above covers the older dialog with the two options. Test UIBS-17 ran the current dialog of UI Builder 30.1.12. [TEST] Section 8.2.12 has the result: **Use template** on a modern template always makes a deep copy and asks nothing.

### 8.2.12 What "Use template" writes in UI Builder 30.1.12 (test UIBS-17)

Sweep T2 made five pages with **Create new page** in the experience "UIBM T2 Clicks". [TEST] It read the rows through `sys_update_xml`. This is what the builder writes. No upgrade was run.

**The dialog.**

- Pages "+" asks "What would you like to do?": **Create a new page**, **Add a variant to a page**, and under **Advanced**: **Add a page from another experience**. The last one was not run.
- The gallery says: "First, select a template. Templates are fully customizable and receive the latest improvements during system upgrades". It has a search box, "Create from scratch instead", and a block **Legacy templates**.
- A modern template has these steps: page details (Name, URL path, Type) > "Review URL parameters" (a locked list, button **Looks good**) > variant > **Create**. It asks no copy or reference question and no responsive question.
- A legacy template has one more question in the page details step: "How would you like to use the legacy page template?" The choices are **Use the original page (customization limited)**, which is the default, and **Copy contents of the page (fully customizable)**.

**The rows.**

| Template | Rows the builder wrote | Copy or reference |
|---|---|---|
| Standard record | `sys_ux_screen_type`; `sys_ux_app_route` (`fields` `table,sysId`; `optional_parameters` `query,extraParams,views,selectedTab`); one `sys_uib_search_facet_item_m2m_element` (Type); 3 `sys_ux_client_script` (type `transform`); `sys_ux_screen`; `sys_uib_screen_test_values`; `sys_ux_macroponent` (`extends` = Page Template `19be3926…`, 10 `props`, Form controller + one GraphQL resource). No `sys_ux_event` row. | copy |
| Simple List Page Template | screen type, route (`fields` and `optional_parameters` empty), facet row, 1 client script, macroponent (List Controller, `table` = `task`), screen, test values (`{}`) | copy |
| Theming preview | screen type, route, screen, test values (`{}`), macroponent. No facet row, no client script. | copy |
| Dashboards | screen type, route (6 optional parameters), facet row, 4 client scripts, macroponent (Dashboard controller, 7 props), screen, test values, and one new `sys_ux_event` named `NAV_ITEM_SELECTED_RELAY_<new macroponent sys_id>` | copy |
| Knowledge View (legacy), "Use the original page" | 5 rows; `sys_ux_screen.macroponent` = the shipped macroponent | reference |

So a modern template gives a deep copy: a new macroponent with new sys_ids. `extends` stays the Page Template. No field points back to the template. The gallery text "receive the latest improvements during system upgrades" has no record behind it for these copies. Only the legacy option "Use the original page" keeps a reference. The older text in this book said that a template copy makes no `sys_ux_event` row. That holds for three of the four copies; the Dashboards copy made one relay event row.

The Simple List dialog proposes the path `simple-list-page-template` and takes any path. The template gives no URL parameters. If a dashboard click finds the page only under the path `simple-list` was not tested. [UNSURE]

How to verify after creating a page from "Standard record":

```
now-sdk query sys_ux_screen -a pdi -q "screen_type.name=<page name>" -f "name,macroponent,macroponent.name,macroponent.sys_scope"
```

If `macroponent` is `cb098aac5b9e0110d78e9e7fb681c728`, the screen references the template page. If it is a new sys_id in your scope, the builder made a copy.

## 8.3 Page collections

### 8.3.1 What a page collection is

A page collection is a set of sub pages with its own routes. A host page shows these sub pages inside one component. The official documents call page collections "groups of pages". [DOC] A product speaker says: "a page collection allows you to create pages that you show within viewports or tabs on a workspace page. They can exist across workspaces." [VID ZWvozg3cmHw 15:39]

A viewport is a region of a page that loads another page by route. Chapter 7 covers the Viewport component.

A page collection solves one problem. Most shipped record pages are read-only. An author who wants one more tab would have to duplicate the whole page. With a page collection the author adds a page to the collection instead. The shipped page shows the new tab and still receives updates. [VID sOQzachwvCc 25:56] [VID RAT6Awh6QDY 13:14] Page collections are not read-only even when the page variant is. [VID RAT6Awh6QDY 3:17]

A page collection is reuse inside one instance. It is not an export feature. [VID 42ZmioVMfzA 24:55] A page collection is also a separate record from the host page. So two people can work at the same time. [VID EkVXnbJxhko 19:53] A sample update set named "Agent Scratchpad" from the developer site adds a page collection when you import it. [VID sWBpJKOoWrs 22:01]

Three kinds of host exist. The documents list them: Viewports, Viewport Modals and Tabs. [DOC] The platform form of the record is stricter: "only the Tab and Viewport component can be used". [DOC]

Each page collection has a type that follows its host component. A Tabs component only lists the collections that an author created for Tabs. [VID AnCKdeMMmdM 2:40]

### 8.3.2 `sys_ux_extension_point`, field by field

| Field | Type | What it holds | Example [PDI] |
|---|---|---|---|
| `sys_ux_extension_point.name` | translated_field, mandatory | Name of the page collection. | `SOW - Sidebar tabs top` |
| `sys_ux_extension_point.description` | translated_text | Free text. | `Record page modals` |
| `sys_ux_extension_point.component` | reference to `sys_ux_macroponent`, mandatory in the dictionary | The host component: Tabs or Viewport Modal. | `b324da974cef96f2db1d484cfeda4e3e` (Tabs) |
| `sys_ux_extension_point.type` | choice with one value: `viewport` = Viewport | Set when the host is a plain viewport. | `viewport` |
| `sys_ux_extension_point.controller` | reference to `sys_ux_controller` | The one controller that the sub pages may use. | `029f04e053610110ac9bddeeff7b1294` (Form) |
| `sys_ux_extension_point.controller_dependencies` | json | A list of controllers, when the sub pages may use more than one. | See below |
| `sys_ux_extension_point.app_shell` | reference to `sys_ux_macroponent`, default `76a83a645b122010b913030a1d81c780` | The app shell that the collection belongs to. | UXR Base Experience Shell |

An app shell is the macroponent that draws the frame of an experience. Chapter 2 covers it.

The 41 rows on the instance fall into three groups. [PDI]

| Kind | How the row says it | Rows |
|---|---|---|
| Tabs | `component` = Tabs (`b324da974cef96f2db1d484cfeda4e3e`), `type` empty | 15 |
| Viewport modal | `component` = Viewport Modal (`61c315e9ccb8970546c30f3e2da41a32`), `type` empty | 12 |
| Viewport | `type` = `viewport`, `component` empty | 14 |

The dictionary marks `component` as mandatory. Even so, 14 rows have an empty `component`. [PDI]

`app_shell` is UXR Base Experience Shell on 39 rows. It is Breadcrumb App Shell on 2 rows of CMDB Workspace. [PDI]

The controller side has two forms. 27 rows fill `controller`. 14 rows fill `controller_dependencies`. [PDI] The help text of the second field reads: "Set this field to define multiple controllers for an Extension Point". [PDI]

`sys_ux_extension_point.controller_dependencies` holds a JSON array. This is the value on "SOW - Sidebar tabs top": [PDI]

```json
[
  {
    "definition": { "id": "5c4bbb0f43687110cc25ff53e9b8f24e", "name": "SOW Record Ctrl" },
    "depKey": "sowrecordctrl"
  },
  {
    "definition": { "id": "029f04e053610110ac9bddeeff7b1294", "name": "Form Controller" },
    "depKey": "record"
  }
]
```

| Key | What it holds |
|---|---|
| `definition.id` | sys_id of a `sys_ux_controller` row. |
| `definition.name` | A label for the controller. It does not have to match the record name. |
| `depKey` | The name that sub pages and conditions use for this controller. |

The label is free text. Three rows point at the List Controller with the names "List Controller", "agent_list_controller" and "MID Server Set Up List Controller". [PDI]

A community repository holds an empty form of the field: `controller_dependencies = [ ]` with `type = viewport`. [GH]

### 8.3.3 The pages inside a collection

A page collection has routes, screen collections and screens, like an experience. [VID ML8okQ1a6EE 2:26] The routes point at the collection through `sys_ux_app_route.extension_point`. The help text of that field reads: "Extension point to use this router configuration". [PDI]

![Records of a page collection and the link to its host page](../diagrams/ch08-page-collection.svg)

137 routes on the instance have `extension_point` set. [PDI] Their other fields differ from the routes of an experience.

| Field | Value on collection routes [PDI] |
|---|---|
| `sys_ux_app_route.extension_point` | sys_id of the `sys_ux_extension_point` row. |
| `sys_ux_app_route.app_config` | Empty on 99 of 137 rows. |
| `sys_ux_app_route.parent_macroponent` | UXR Base Experience Shell on 91 rows. Empty on 33 rows. Another shell or page on 13 rows. |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | Empty on the rows that we read. |
| `sys_ux_app_route.route_type` | The path of the sub page inside the collection. |
| `sys_ux_app_route.fields` | Required parameters of the sub page, when it has any. |
| `sys_ux_app_route.order` | Position of the tab. Help text: "Order of routes when used in navigational constructs such as tab lists". |
| `sys_ux_app_route.icon` | Icon of the tab. Filled on 28 of 137 rows. |
| `sys_ux_app_route.screen_type` | The screen collection of the sub page. |

`sys_ux_app_config` is the record that ties routes to one experience. An empty `app_config` means that the route belongs to no single experience. That fits the statement "Page collections are shared across all workspaces". [VID NVLiXXY1BDc 26:50]

The routes of "SOW - Sidebar tabs top" show the pattern. [PDI]

| `route_type` | `name` | `order` | `icon` | Scope |
|---|---|---|---|---|
| `service-relationships` | Service Relationships | 100 | `tree-view-long-outline` | `sn_sow` |
| `record_info` | Record Information | 100 | `heartbeat-outline` | `sn_sow` |
| `requestor-info` | Requester information | 102 | `user-outline` | `sn_sow_interaction` |
| `next_best_action` | Recommendations | 200 | `bell-outline` | `sn_sow` |
| `infrastructure-relationships` | Infrastructure Relationships | 200 | `gear-outline` | `sn_sow` |
| `agent-assist` | Agent Assist | 300 | `graduation-cap-outline` | `sn_sow` |
| `collab-tab` | Collaborate | 500 | `conference-room-outline` | `sn_sow_collab` |
| `checklist` | Checklist | 600 | `checkbox-checked-outline` | `sn_sow` |
| `attachments` | Attachments | 700 | `paperclip-outline` | `sn_sow` |
| `response-templates` | Response Templates | 750 | `document-outline` | `sn_sow_itsm_common` |
| `templates` | Templates | 800 | `document-template-outline` | `sn_sow` |
| `playbooks` | Playbook | 870 | `playbook-fill` | `sn_sow_record` |
| `email-template` | Email template | 900 | `envelope-plus-outline` | `sn_sow` |

All 13 routes have an empty `app_config` and `parent_macroponent` = UXR Base Experience Shell. [PDI] The routes come from four scopes. Each scope adds a tab to the same sidebar without touching the record page. This shows how the extension model works.

Modal collections use `fields` to pass values. The collection "Record page modals" has 7 routes. One is `ref_lookup` with `fields` = `table,sysId,referenceField,label,serializedChanges,encodedRecord,size,...`. Another is `shn` with `fields` = `table,sysId`. [PDI]

The screens of a collection also have an empty `sys_ux_screen.app_config`. 203 screens on the instance have none. [PDI] Their `sys_ux_screen.parent_macroponent` is UXR Base Experience Shell on the rows that we read. [PDI]

The page macroponent of a sub page points back at its collection. `sys_ux_macroponent.extension_point` references `sys_ux_extension_point`. 71 macroponents have it set. 70 of them have `category` = `sub_page`. One has `category` = `page`. All 71 extend "Page Template". [PDI]

A community repository confirms the back reference on a `sub_page` macroponent. [GH] Not every sub page has it. The screens "Record Information SNC" and "Agent assist SNC" belong to the sidebar collection, and their macroponents have `category` = `page` and an empty `extension_point`. [PDI] So the route decides membership. The field on the macroponent is extra information.

Rules for pages in a collection:

- You cannot add an existing page to a page collection. You create pages inside it. [VID ZWvozg3cmHw 17:16]
- Each page gets a default variant. Later edits happen only in the page of the collection. [VID T4s4rCz5iVw 28:45]
- "Page templates are not supported inside a page collection." [DOC]
- Preview of page collection sub pages is not supported. [DOC]
- A video shows the warning "You're editing content in a page collection". [VID ZWvozg3cmHw 17:16] On dev435256 the message is a tip popover: "Did you know? You're editing a page collection". [PDI] One edit shows in every host. [VID ZWvozg3cmHw 17:16]
- No one has tested sub pages inside sub pages. The speaker advises against it. [VID RAT6Awh6QDY 49:21]
- Opening a big page collection in UI Builder can hang. [VID 4RE0EzG6bjk 14:10]

### 8.3.4 Tab order and tab icon

`sys_ux_app_route.order` sets the tab position. A new page in a collection gets order 0, so it shows as the first tab. [VID cYv7lIzy14M 7:46]

The sources disagree on where the tab icon lives.

- One video says the icon is "the `icon` field on the UX extension point record". [VID gIePb4VuGaY 2:44]
- Another says to set the icon by list edit "on the extension point's related list". [VID RAT6Awh6QDY 26:08]
- A third says that order and icon live on `sys_ux_app_route`. [VID cYv7lIzy14M 7:46]

The dictionary settles it. `sys_ux_extension_point` has no icon field. `sys_ux_app_route.icon` exists and holds values such as `paperclip-outline`. [PDI] The related list in the second video is the list of routes of the extension point.

The icon matters for sidebar tabs. A new page in a sidebar collection does not show without an icon. One speaker says UI Builder cannot set it. [VID RAT6Awh6QDY 26:08] A later video gives the reason. The tab is invisible while "Hide tab labels" is ticked on the sidebar Tabs component. [VID ZWvozg3cmHw 47:31]

The page configuration in the collection editor has a Label field. It is the tab label. [VID ZWvozg3cmHw 27:26]

### 8.3.5 How a host page loads a collection

The host page names the collection inside its `sys_ux_macroponent.composition` JSON. Composition is the tree of components on a page. Chapter 4 covers it.

Three parts of one composition node work together. The example is the sidebar of the page "SRP Record" in Service Operations Workspace. [PDI]

**Part 1: the node is a viewport.** The node `viewport_gph` has the label "Tab sidebar". Its definition is `{"id": "b324da974cef96f2db1d484cfeda4e3e", "type": "MACROPONENT_VIEWPORT"}`. The id is the Tabs macroponent. [PDI]

**Part 2: `extensionPoints` lists the collections.**

```json
[
  {
    "controllerDependencyMap": { "record": "record", "sowrecordctrl": "SOWRecordCtrl" },
    "controllerElementId": null,
    "name": "SOW - Sidebar tabs top",
    "sysId": "728ec88c43fa2110f20fff53e9b8f278"
  }
]
```

| Key | What it holds |
|---|---|
| `sysId` | sys_id of the `sys_ux_extension_point` row. |
| `name` | Name of the page collection. |
| `controllerElementId` | The `elementId` of the controller in the page `data` array. Used when the collection has one controller. |
| `controllerDependencyMap` | A map from each `depKey` of the collection to an `elementId` in the page `data` array. Used when the collection has several controllers. |

The map above joins `depKey` `sowrecordctrl` to the data element `SOWRecordCtrl`. It joins `depKey` `record` to the data element `record`. Both elements are controllers in the `data` array of "SRP Record". [PDI]

The single-controller form appears on the modal viewport of the Standard record page. The same node on "SRP Record" also carries an empty map, `"controllerDependencyMap": {}`. [PDI]

```json
[
  { "controllerElementId": "record", "name": "Record page modals", "sysId": "e38960c1c30301103581a5a1d840dd45" }
]
```

A Share update set holds a longer form with more keys: `appShell`, `controller`, `controllerName`, `inUse`, `isControllerPresent`, `subroutes`, `sysScope` and `type`. [SHARE] The builder writes this longer form itself, in another place (test UIBS-16). [TEST] It is the key `metadata.extensionPointToUse` of the `MACROPONENT_VIEWPORT_HEADLESS` child node that "Add a page collection" adds under a Tabs node. So the longer form is working data of the editor, not a second shape of `extensionPoints`. Chapter 7, section 7.13.4, lists everything that this click writes.

**Part 3: `items` lists the tabs.** Each item has the keys `id`, `label`, `icon`, `order` and `type`. Most items also have `extensionPoint`. Items of the types `local` and `template` have `conditional`. One `template` item has `repeatWith` in place of `extensionPoint`. [PDI] [SHARE]

| `type` of the item | Meaning | `extensionPoint` |
|---|---|---|
| `local` | A tab whose content sits in the host page. | `null` |
| `template` | A tab that the page repeats from data, such as one tab per related list. | `null` |
| `extension_point` | A place holder that expands into the pages of one collection. | sys_id of the collection |

The main Tabs node of "SRP Record" has seven items. [PDI]

| `order` | `type` | `extensionPoint` |
|---|---|---|
| 0 | `extension_point` | `493dc40c43fa2110f20fff53e9b8f238` (SOW - Record tabs left) |
| 100 | `local` | |
| 200 | `extension_point` | `353dc40c43fa2110f20fff53e9b8f206` (SOW - Record tabs middle) |
| 300 | `template` | |
| 400 | `template` | |
| 500 | `extension_point` | `d7ec000c43fa2110f20fff53e9b8f269` (SOW - Record tabs right) |
| 600 | `local` | |

So one Tabs component mixes its own tabs with the tabs of three collections. The item order decides where each collection lands: left, middle or right. A video describes the same thing: "One tabs component stacks items from several page collections". [VID ZWvozg3cmHw 30:50] Inside one collection, `sys_ux_app_route.order` sorts the pages.

An exported copy of the Standard record page gives one full `local` item: [GH]

```json
{
  "conditional": { "type": "JSON_LITERAL", "value": null },
  "extensionPoint": null,
  "icon": "",
  "id": "details",
  "label": {
    "type": "TRANSLATION_LITERAL",
    "value": { "code": null, "comment": "", "message": "Details" }
  },
  "order": 0,
  "type": "local"
}
```

A `conditional` with the value `null` means that the tab has no condition. The content of a `local` tab is a child node of the Tabs node. The child names the tab in its `slot` key: `slot` = the item `id`. A `template` item gets its content from a repeater node in the slot `relatedLists`. [GH]

The same node has two more keys. [GH]

| Key | Value in the export | Note |
|---|---|---|
| `triggers` | `[{"id": "dd9c2e57a1c3010acbf1e113805ca3f6", "type": "SHORTCUT"}]` | The id is a `sys_ux_keyboard_shortcut_definition` row named "Go to Record Tab". [PDI] See 4.4.13. |
| `propertyValues.items` | `{"container": [], "type": "LIST_CONTAINER"}` | The tab list is in the node key `items`, not in the property. |

Each `extension_point` item has a child node in the composition. The child has the definition type `MACROPONENT_VIEWPORT_HEADLESS` and a label equal to the collection name. [PDI]

The page "SRP Record" refers to six collections in total: two for modals, three for the main tabs and one for the sidebar. [PDI] Videos give other counts for other versions: "five page collections" and "four page collections". [VID sOQzachwvCc 25:56] [VID RAT6Awh6QDY 18:10]

A Tabs item can carry a condition. The Standard record page hides its "Record History" tab with a `conditional` object. The object joins `BINARY` and `UNARY` operations over `DATA_OUTPUT_BINDING` values such as `["record", "isNew"]`. [PDI]

### 8.3.6 What a sub page can reach

A sub page in a collection is closed off from its host. The documents say: "These pages are sandboxed and do not have access to things like URL params or data resources from the page that is calling them. All they have access to is the Controller record that is specified on the Page Collection record". [DOC]

The controller is the only channel in both directions.

- **Read.** The add-data-resource dialog of a sub page shows "inherited data resources". On a record page these are the Form controller and the SOW record controller. The sub page reads their outputs. [VID RAT6Awh6QDY 29:46]
- **Write.** The sub page fires controller operations as event handlers. Examples are add form messages, set field values and open a modal on the parent page. [VID RAT6Awh6QDY 38:08]
- **Change the host.** The only other way is to dispatch an event that the host page listens for, "because of the way seismic works". [DOC]

One speaker describes the path from a sidebar sub page to the main form as "up and over". [VID sWBpJKOoWrs 36:46]

It follows that "a page collection needs a controller". [VID T4s4rCz5iVw 28:05] Page collections are useful mainly on pages that have controllers. [VID RAT6Awh6QDY 49:45]

The official documents also say: "Sub-pages do not inherit controllers and are not able to use presets in Brazil." [DOC] This seems to conflict with the video, which shows "inherited data resources". The two statements may describe different kinds of sub page: a plain viewport sub page and a page collection page. No source resolves it. [UNSURE]

The screen records show how a sub page uses the controller. The screen "Record Information SNC" sets its `sys_ux_screen.macroponent_config` from a controller output: [PDI]

```json
{
  "bare": { "type": "JSON_LITERAL", "value": true },
  "fields": {
    "type": "DATA_OUTPUT_BINDING",
    "binding": { "address": ["record", "form", "fields"] }
  }
}
```

The first part of the address is `record`. That is the `depKey` of the Form controller in the collection.

Screen conditions use the controller too. The same screen has this `sys_ux_screen.screen_condition`: [PDI]

```
controller.sowrecordctrl.inputs.inputTable=incident^controller.sowrecordctrl.inputs.inputSysId!=-1^ORcontroller.sowrecordctrl.inputs.inputTable=interaction
```

The form is `controller.<depKey>.<path>`. A second screen uses a shorter path: `controller.sowrecordctrl.inputTable=incident`. [PDI] So a tab can show for some tables only. The condition syntax is an encoded query. Chapter 3 covers screen conditions.

A scripted condition can also read the controller. `sys_ux_screen_condition.conditions_params_mapping` maps controller outputs to the script input. Its help text reads: "Define mappings from controller output to script input object for scripted conditions". [PDI] The screen "Playbook SNC" uses this value: [PDI]

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "table": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["sowrecordctrl", "inputs", "inputTable"] } },
    "sysId": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["sowrecordctrl", "inputs", "inputSysId"] } }
  }
}
```

The script then reads `params.data.table` and `params.data.sysId`. [PDI] A short string form also exists: `{"table": "@data.table"}`. [PDI]

One more data path exists for viewports in general. The Body page properties of a host can map parent data to a sub page. [VID ldZicE9rfmg 55:10] Chapter 7 covers it.

### 8.3.7 How to create a page collection

**From the UI Builder home page.** Open the Page collections tab, or choose Create and then Page collection. [VID sYM2By6l5yw 2:26] The create form has these fields: Name, App shell UI, Component and Description. Then you choose a controller, plus any controller that it depends on, with a Label and an Id. Then you add pages with a Name, a Path, audiences and conditions. [DOC]

![The first step of the page collection create form. It has Name, App shell UI, Component, Description and Next.](../images/req-ch08-02.jpg)

A video shows the same form with other words. It asks what the collection works with: component = Tabs, then "viewport", then "no controller" or a controller. The speaker is not sure of the labels. [VID ZWvozg3cmHw 16:26] The video may be out of date. The dialog of UI Builder 30.1.12 has no "viewport" question and no "no controller" choice (test UIBS-16). [TEST]

**The dialog of UI Builder 30.1.12 and its fields (test UIBS-16).** [TEST] Step 1 has Name, App shell UI (default "UXR Base Experience Shell"), Component and Description. The Component list starts with "Frequently used": Viewport, Tabs, Viewport Modal. Step 2 is "Define controllers", with rows of Controller, Label and ID. At least one row is needed: **Create** stays off without it. The Controller list had 152 entries. Create wrote one `sys_ux_extension_point` row:

| Dialog input | Field |
|---|---|
| Name | `sys_ux_extension_point.name` |
| App shell UI | `sys_ux_extension_point.app_shell` (`76a83a645b122010b913030a1d81c780`) |
| Component | `sys_ux_extension_point.component` (`b324da974cef96f2db1d484cfeda4e3e` for Tabs) |
| Controller | `controller_dependencies[].definition.id`, a `sys_ux_controller` sys_id |
| Label | `controller_dependencies[].definition.name` |
| ID | `controller_dependencies[].depKey` |

```json
[{"definition":{"id":"029f04e053610110ac9bddeeff7b1294","name":"UIBM T16 Rec"},"depKey":"uibmRec"}]
```

`type` and `controller` stayed empty in this test. Test B1-15 saw `type` = `viewport` for a collection made from the viewport panel (chapter 7, section 7.12.6).

**A page of the collection.** The create dialog of a collection page has no template step. For each page the builder wrote `sys_ux_screen_type`, `sys_ux_app_route` (`extension_point` set, `app_config` empty, `parent_macroponent` = the app shell, `order` 0), `sys_ux_screen` (`app_config` empty), `sys_ux_macroponent` (`category` = `sub_page`, `extension_point` set) and `sys_uib_screen_test_values`. The editor URL is `/now/builder/ui/edit/pc/<extension point>/<route>/<screen>`. The tab label of the page is `sys_ux_app_route.name`. The page property **Label** writes `sys_ux_screen.macroponent_config.label` and does not change the tab (section 8.3.4).

**From a Tabs component.** Add a tab, choose the type page collection, and choose to create a new page collection with component = Tabs. [VID T4s4rCz5iVw 26:20]

**From the platform form.** Open `sys_ux_extension_point`. There "only the Tab and Viewport component can be used". You can select a controller or pass controller dependencies as JSON. [DOC]

An author needs the role `ui_builder_admin` to create a page collection. [DOC]

How the form fields map to the record:

| Form field | Field in `sys_ux_extension_point` |
|---|---|
| Name | `name` |
| Description | `description` |
| App shell UI | `app_shell` |
| Component | `component`, or `type` = `viewport` |
| Controller (one) | `controller` |
| Controllers (several), with Label and Id | `controller_dependencies[].definition.name` and `controller_dependencies[].depKey` |

Test B1-15 confirms the mapping. [TEST] The tester made a page collection in UI Builder 30.1.12 with the component Viewport and one controller with the Label "UIBM ctrl" and the ID `uibm_ctrl`. The builder wrote `type` = `viewport`, an empty `component`, an empty `controller` and `controller_dependencies` = `[{"definition":{"id":"88a307df7103a110f877d65dc8b01791","name":"UIBM ctrl"},"depKey":"uibm_ctrl"}]`. So the Label goes to `definition.name` and the ID goes to `depKey`. With one controller the builder still fills `controller_dependencies`, not `controller`.

Records that one new collection with one page needs:

1. `sys_ux_extension_point`: the collection.
2. `sys_ux_macroponent`: the sub page, with `category` = `sub_page`, `extends` = Page Template and `extension_point` = the collection.
3. `sys_ux_screen_type`: the screen collection of the sub page.
4. `sys_ux_screen`: the default variant, with an empty `app_config`.
5. `sys_ux_app_route`: `extension_point` = the collection, `route_type` = the path, `order` and `icon` for a tab.

Test B1-15 made one page in a new collection, and the builder wrote these five rows. [TEST] It also wrote one `sys_uib_screen_test_values` row. On the route and on the screen, `app_config` is empty and `parent_macroponent` is the app shell of the collection. The screen has `disable_auto_reflow` = `true`. The builder sets `extension_point` on the macroponent and on the route. Chapter 7, section 7.12.6 compares these rows with the rows of a viewport sub-page.

### 8.3.8 How to attach a collection to a host

| Host | Steps | Evidence |
|---|---|---|
| Tabs | Select the Tabs component. Choose Add tabs, then "Add page collection", then pick the collection. | [VID ZWvozg3cmHw 30:50] |
| Viewport | Add the Viewport component. Choose **+ Add** and pick a page collection. Note the viewport ID and the route. | [DOC] |
| Viewport modal | Click **+** next to Modals and choose **Viewport Modal**. Add a page collection. | [DOC] |
| Contextual side panel | Choose Add, then tab, then "based on Page collection". Pick the collection and click Continue. | [VID sWBpJKOoWrs 22:01] |

You open a viewport by event. Use the handler **UXF Macroponent Viewport Load Requested** with `viewportElementID`. [DOC] You open a viewport modal with the handler **Open or close modal dialog**. [DOC]

Limits from the documents:

- "Viewport modals are limited to one subroute per viewport modal." [DOC]
- "Legacy viewport modals cannot be upgraded and must be recreated". [DOC]
- **Replace with viewport tabs** on a Tabs component is "permanent and one-way". The existing tab content is lost. [DOC]

A collection shows only where a host page refers to it. To show it on another page you must own that page and add the viewport there. [VID RAT6Awh6QDY 45:33] A collection itself does not need you to own a page variant. [VID gIePb4VuGaY 6:49]

A different mechanism puts one page variant into the modal of a record page. Set on its route `sys_ux_app_route.parent_macroponent` = the record page definition and `sys_ux_app_route.parent_macroponent_composition_element_id` = `modalContainerViewport`. [DOC] This uses no extension point.

An exported application holds two routes of this kind. They came with a copy of the List template. [GH]

| `route_type` | `fields` | `parent_macroponent` | `app_config` |
|---|---|---|---|
| `kb_template_selector_modal` | `table` | The copied list page | empty |
| `interceptor` | `table,sysId,pageTitle,pageSubTitle,useDomain` | The copied list page | `4d69d0ed73c4301045216238edf6a7ea` (Service Operations Workspace) |

Both rows have `parent_macroponent_composition_element_id` = `modalContainerViewport`. Their `screen_type` values point at screen collections of the platform. [GH] So `sys_ux_app_route.app_config` can be empty, or can name another experience, on a route inside a page.

### 8.3.9 Editing a collection from a page

In the content tree, open the three-dot menu of a node such as "Record page tabs". Choose Edit and confirm. [VID Q2WfNusHfm4 1:10] "Edit component" on a sidebar tab opens the page of the collection. [VID sWBpJKOoWrs 22:01]

The collection editor has a "Test values" control at the top right. Controller data resolves only with test values. [VID ZWvozg3cmHw 27:26] The Settings view tells you where the collection is in use. It shows "This page collection is not included in any of the experiences" or "used by Service Operations Workspace". [VID ZWvozg3cmHw 27:26]

![A page collection overview in UI Builder. A tip popover reads "Did you know? You're editing a page collection".](../images/req-ch08-08.jpg)

The editor runs as its own experience. `sys_ux_page_registry` has a row with `path` = `build/pc` and `title` = "UI Builder - Page collection". [PDI]

### 8.3.10 The UI Builder home page is a page collection

The UI Builder home page uses the same mechanism. An extension point named "UIB Homepage" exists in the scope `sn_ui_builder`. Its `component` is Tabs and its `controller` is the controller "UIB Homepage". [PDI] Its routes are the tabs of the home page.

| `route_type` | `name` | `order` | `icon` | Scope of the route |
|---|---|---|---|---|
| `home` | Home | 0 | `home-outline` | `sn_ui_builder` |
| `recents` | Recents | 10 | `change-outline` | `sn_ui_builder` |
| `experiences` | Experiences | 20 | `window-dialog-outline` | `sn_ui_builder` |
| `components` | Components | 30 | `component-bundle-outline` | `sn_cmpnt_builder` |
| `page-collections` | Page collections | 40 | `documents-outline` | `sn_ui_builder` |
| `controllers` | Controllers | 50 | `database-outline` | `sn_cntrl_builder` |
| `preset` | Presets | 60 | `magic-outline` | `sn_preset_builder` |
| `interactions` | UI interactions | 70 | `spokes-outline` | `sn_interaction_bui` |

All rows are [PDI]. Four other applications add a tab each to the home page. Each ships its own route and its own sub page. Each tab has a `sub_page` macroponent with `extension_point` = "UIB Homepage". [PDI] This is a complete, small example of a page collection.

![The UI Builder home page. Each tab in the top bar is a route of the page collection "UIB Homepage"](../images/01-uib-home.jpg)

### 8.3.11 Scripted extension points are a different thing

The platform also has "System Extension Points". They use the tables `sys_extension_point` and `sys_extension_instance` and the API `GlideScriptedExtensionPoint`. [VID bQRrLFFzhDQ 4:10] They are server-side script hooks. They are not page collections. Chapter 10 covers the one that filters a modal on the record page.

## 8.4 Controllers

### 8.4.1 What a controller is

A controller is a data resource that contains other things. A product engineer calls it "a kind of folder that contains the data, business logic, and state information". The folder serves a page or a part of a page. [VID QjHOqdHRybk 49:39] It can hold any number of data resources, client scripts and client state parameters. UI Builder hides the inside. It shows one configuration form and one output. [VID QjHOqdHRybk 49:39]

The official glossary says a controller "Encapsulates data and event logic and enables presets for components." [DOC] A second glossary line calls it "A type of data resource that includes data and event logic and enables component presets". [DOC]

On a workspace record page the controller loads the form data and saves updates. It also handles UI actions, UI policies and view rules. [VID 8Q5gZMK_2Nk 3:08]

Another speaker draws it as three steps: input properties, then controller logic, then output properties. The controller can also dispatch events. [VID K1cJ5m9NsFg 4:51] The same speaker compares a controller to a flow action and to the server script of a Service Portal widget. [VID K1cJ5m9NsFg 4:51]

Reasons that the sources give:

- The record page before Tokyo showed about 20 data resources and about 30 client state parameters. The Form controller moved that logic into one entity with "a single output API". [VID DRFW2SRc2c8 17:15]
- ServiceNow controllers have an API contract. A change reaches every page that uses the controller on upgrade. [VID QjHOqdHRybk 56:18]
- A controller is a separate record from the page. Two developers do not overwrite each other. [VID K1cJ5m9NsFg 5:42]
- Components on one page can talk to each other through the controller. [VID sWBpJKOoWrs 17:39]

The documents name two kinds. An author can add **data controllers** by hand. Only page templates add **UI controllers**. [DOC] The `category` of the controller macroponent records the kind: `controller` or `ui_controller`. [PDI]

### 8.4.2 `sys_ux_controller`, field by field

| Field | Type | What it holds | Example [PDI] |
|---|---|---|---|
| `sys_ux_controller.name` | translated_field, mandatory | Name in pickers. | `Form` |
| `sys_ux_controller.description` | translated_text | Free text. | `Foundational logic for creating and managing a record` |
| `sys_ux_controller.controller_macroponent` | reference to `sys_ux_macroponent`, mandatory. Label: Definition | The macroponent that holds the logic. | `67ee2538534501108135ddeeff7b121b` (Form Controller) |
| `sys_ux_controller.controller_config_guidance` | json, default `{ }` | Hints for UI Builder on how to fill the inputs. | See 8.4.6 |

The record is thin. The content sits in the macroponent.

Of the 76 controllers on the instance, 41 point at a macroponent with `category` = `controller`. 35 point at one with `category` = `ui_controller`. [PDI]

The main controllers:

| `name` | sys_id | Macroponent name | `category` | Scope |
|---|---|---|---|---|
| Form | `029f04e053610110ac9bddeeff7b1294` | Form Controller | `controller` | `sn_now_record_form` |
| List Controller | `5865e308432021105571609dc7b8f23b` | List Controller | `controller` | `sn_now_list_common` |
| UI Controller Record Page | `0c3568c75bee0110d78e9e7fb681c784` | Record Page | `ui_controller` | `sn_record_page` |
| SOW Record Controller | `5c4bbb0f43687110cc25ff53e9b8f24e` | SOW Record Controller | `controller` | `sn_sow_record` |
| SOW Async Record Controller | `9413d766ff4a76107b51ffffffffff20` | SOW Async Record Controller | `controller` | `sn_sow_record` |
| Modeless dialog | `7cac5d4077343110c9d933c1fa5a99a6` | Modeless dialog | `controller` | `global` |
| Dashboard controller | `e7defb6dc340521020677602b4013173` | Dashboard controller | `controller` | `sn_dashboard` |
| UIB Homepage | `63fc05804326c210eeba83020cb8f25b` | UIB Homepage | `controller` | `sn_ui_builder` |
| Playbook Activity UI Controller | `8b16a4a343b33110ac8ba40f5bb8f21c` | Playbook Activity UI | `ui_controller` | `sn_playbook_exp` |
| Unified Map | `9585a6bf5b73011046f91c8fb681c7d6` | Unified Map | `controller` | `sn_app_ux_commons` |
| Schedules Controller | `661eecda53c53110b256ddeeff7b1291` | Schedules Controller Definition | `controller` | `sn_sow` |
| CAB Controller | `d1e9a07d9f71121065fe946eda0a1c42` | CAB Controller | `controller` | `sn_mtg_cab` |

All rows are [PDI]. CMDB Workspace (`sn_cmdb_ws`) owns 31 of the 76 controllers. The password reset components (`sn_uib_pwd_reset`) own 9. [PDI]

The names differ between sources. The record is named "Form". Its macroponent is named "Form Controller". Videos say "form controller", "record controller" and "Glide form controller" for the same thing. [VID DRFW2SRc2c8 17:15] [VID UdicyG8LdyY 41:46] The official documents use Record Controller, Form Controller and the id `gform`. [DOC] This chapter says **Form controller** for the record `029f04e053610110ac9bddeeff7b1294`.

### 8.4.3 The controller macroponent

A controller macroponent has no user interface. The Form Controller macroponent has an empty `composition`, an empty `layout` and no `extends` value. [PDI] The fields that matter are these.

| Field of `sys_ux_macroponent` | Role in a controller | Form Controller [PDI] |
|---|---|---|
| `props` | The inputs. Each item is one property that the page sets. | 27 properties |
| `data` | The data resources inside the controller. | 18 entries |
| `state_properties` | The client state inside the controller. | 56 entries |
| `output_prop_mapping` | The outputs. A JSON object: output name to a binding inside the controller. | 49 keys |
| `internal_event_mappings` | The operations. A JSON object: event name to targets inside the controller. | 98 keys |
| `handled_events` | The `sys_ux_event` rows that a page may send to the controller. | 100 events |
| `dispatched_events` | The `sys_ux_event` rows that the controller fires. | 27 events |
| `ext_controller_dep` | Other controllers that this controller needs. | empty |

The help text of `output_prop_mapping` reads: "Maps internal binding values to external API". [PDI]

Each output binds to something inside the controller. Two outputs of the Form Controller: [PDI]

```json
{
  "acl": {
    "type": "MAP_CONTAINER",
    "container": {
      "canCreate": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["glide_form_1", "nowRecordFormBlob", "canCreate"] } },
      "canRead": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["glide_form_1", "nowRecordFormBlob", "canReadRecord"] } }
    }
  },
  "actions": {
    "type": "MAP_CONTAINER",
    "container": {
      "items": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["glide_form_1", "nowRecordCommonUiactionbar", "actionNodes"] } }
    }
  }
}
```

`glide_form_1` is a data element inside the controller. Its type is `CLIENT_STATE`. [PDI] This matches the videos. The controller "is just a data resource automatically configured", the Glide Form data resource with slightly different properties. [VID 42ZmioVMfzA 35:10]

A custom controller in a community repository binds outputs to its own state instead: [GH]

```json
{ "currentScreenNumber": { "type": "STATE_BINDING", "binding": { "address": ["currentScreenNumber"] } } }
```

The same repository shows `internal_event_mappings` keyed by the operation names of the controller. Each key maps to a client script: [GH]

```json
{
  "x_snc_nf.CTRL_NEXTFORM#CHANGE_SCREEN_NEXT": [
    { "clientScript": { "sysId": "33a635a58717d110e942a9773cbb35a2" }, "type": "CLIENT_SCRIPT" }
  ]
}
```

The Form Controller follows the same plan. Its `internal_event_mappings` has three lifecycle keys: `MACROPONENT_READY`, `MACROPONENT_PROPERTY_CHANGED` and `MACROPONENT_POPOVER_ERROR_OCCURRED`. The other 95 keys are operation names such as `sn_now_record_form.CTRL_RECORD#SAVE_FORM`. [PDI]

The data resources inside the Form Controller: [PDI]

| `elementId` | `definition.type` |
|---|---|
| `transformFormDataBrokerInputs` | `SCRIPTLET` |
| `form_GQL_data_broker_output` | `GRAPHQL` |
| `glide_form_1` | `CLIENT_STATE` |
| `check_data_fabric_operation` | `TRANSFORM` |
| `form_related_list_fetcher` | `GRAPHQL` |
| `validate_openframe_configuration_1` | `TRANSFORM` |
| `get_special_handling_notes` | `GRAPHQL` |
| `getSidebarRatioPreference` | `COMPOSITE` |
| `setSidebarRatioPreference` | `GRAPHQL` |
| `create_record` | `GRAPHQL` |
| `dynamic_routing_record` | `COMPOSITE` |
| `resolve_route_parent_tables` | `TRANSFORM` |
| `get_field_recommendations` | `REST` |
| `generate_record_history_data` | `TRANSFORM` |
| `get_price_record_info` | `GRAPHQL` |
| `ai_get_current_executions` | `REST` |
| `ai_execution_plan_watcher` | `CLIENT_STATE` |
| `fetch_system_properties_1` | `TRANSFORM` |

### 8.4.4 How a controller appears in the page `data` array

A page uses a controller as one element of `sys_ux_macroponent.data`. The element has `definition.type` = `CONTROLLER`. The `definition.id` is the sys_id of the `sys_ux_controller` row. [PDI]

This is the Form controller on the Standard record page (`cb098aac5b9e0110d78e9e7fb681c728`). The block leaves out the `eventMappings` array. [PDI]

```json
{
  "definition": { "id": "029f04e053610110ac9bddeeff7b1294", "type": "CONTROLLER" },
  "dependencies": {},
  "elementId": "record",
  "elementLabel": "Form Controller",
  "inputValues": {
    "inputTable":  { "type": "CONTEXT_BINDING", "binding": { "address": ["table"], "category": "props" } },
    "inputSysId":  { "type": "CONTEXT_BINDING", "binding": { "address": ["sysId"], "category": "props" } },
    "inputQuery":  { "type": "CONTEXT_BINDING", "binding": { "address": ["query"], "category": "props" } },
    "inputExtraParams": { "type": "CONTEXT_BINDING", "binding": { "address": ["extraParams"], "category": "props" } },
    "forcedViewName": { "type": "CONTEXT_BINDING", "binding": { "address": ["views"], "category": "props" } },
    "view":        { "type": "CONTEXT_BINDING", "binding": { "address": ["view"], "category": "app" } },
    "fields":      { "type": "CONTEXT_BINDING", "binding": { "address": ["fields"], "category": "props" } },
    "screen":      { "type": "CONTEXT_BINDING", "binding": { "address": ["screen"], "category": "props" } },
    "userPrefs":   { "type": "CONTEXT_BINDING", "binding": { "address": ["userPrefs"], "category": "props" } },
    "activityLogs": { "type": "CONTEXT_BINDING", "binding": { "address": ["activityLogs"], "category": "props" } },
    "detailsContext": { "type": "CONTEXT_BINDING", "binding": { "address": ["activityLogs"], "category": "props" } },
    "isMappedToAppShell": { "type": "JSON_LITERAL", "value": true },
    "shouldSuppressGlobalEvents": { "type": "JSON_LITERAL", "value": true }
  },
  "preset": { "id": "c22a5b134fb2351043475c11b1ce0ba8" },
  "readEvaluationMode": "EAGER"
}
```

| Key | What it holds for a controller |
|---|---|
| `definition.id` | sys_id of the `sys_ux_controller` row. Not the sys_id of the macroponent. |
| `definition.type` | `CONTROLLER` |
| `elementId` | The id of the controller on this page. Scripts and bindings use it. |
| `elementLabel` | The label in the data panel. |
| `inputValues` | One typed value for each input property. |
| `dependencies` | A map from a dependency name to the `elementId` of another controller on the page. |
| `preset` | `{ "id": <sys_id> }` of a `sys_ux_controller_preset` row. Optional. |
| `eventMappings` | Event handlers for the events that the controller fires. |
| `readEvaluationMode` | `EAGER` on the rows that we read. |
| `requireExplicitEventMapping` | A key that the census of page data found. See 8.5.5. |
| `bundleLinks` | Present when a bundle added the controller. See 8.5.8. |

The inputs `table` and `sysId` come from the page properties. Those come from the URL fields of the route. A video states the same: the Form controller by default reads `table` and `sys_id` from the required URL parameters. [VID QjHOqdHRybk 58:00] The `view` input reads the UX page property `view` of the experience (`category` = `app`). A video says the same thing in words: the View is pre-bound to a UX page property. [VID 1Hcr4odti6A 21:31]

A page reads the outputs through the `elementId`. In a binding the form is `@data.record.form.header.primaryItem.displayValue`. [VID QjHOqdHRybk 53:47] In a script the form is `api.data.record.form.fields.<field>.displayValue`. [VID 4RE0EzG6bjk 21:49] The data inspector shows the same path under "top level outputs", for example `@data.gform.form.view`. [DOC]

![A controller in the data panel of UI Builder. The dialog shows the type CONTROLLER, the ID, the inputs and the output pills](../images/06-data-resource-controller.jpg)

The figure shows "Dashboard controller 1" on the home page of Service Operations Workspace. The badge reads CONTROLLER. The ID is `dashboard_controller_1`. The Configure tab lists the inputs `experienceId`, `dashboardSysId` and `filterId`. The right side shows the output as pills: `data (2)` and `inputs (3)`. The tabs Events and Usage sit next to Configure. [PDI]

The pill `inputs` matters. A controller gives its inputs back as outputs. The screen conditions in 8.3.6 use it: `controller.sowrecordctrl.inputs.inputTable`. [PDI]

Test UIBT-44 wrote a controller entry by hand, and it works. [TEST] The page was made with the Table API on UI Builder 30.1.12. The entry in `sys_ux_macroponent.data` was a Form controller:

| Key | Value in the test |
|---|---|
| `definition` | `{"id":"029f04e053610110ac9bddeeff7b1294","type":"CONTROLLER"}` |
| `elementId` | `record` |
| `preset` | `{"id":"c22a5b134fb2351043475c11b1ce0ba8"}` |
| `readEvaluationMode` | `EAGER` |
| `dependencies` | `{}` |
| `inputValues` | 12 literal values. `inputTable` = "incident", `inputSysId` = the sys_id of INC0000002, `isMappedToAppShell` = false, `shouldSuppressGlobalEvents` = true. The other values are empty strings or false. |

The set of inputs copies a real page, "CMDB Lite default". So a controller works with literal inputs and no route parameters. A Heading bound to `DATA_OUTPUT_BINDING` `["record","inputs","inputTable"]` showed "incident". This confirms that a controller gives its inputs back under `inputs`. [TEST] The Data resources panel of UI Builder listed "Form Controller". Only the user `admin` opened the page. No update set import ran.

**Dependencies.** One controller can need another one. The page states which element fills the need.

- A Share page has `"dependencies": {"gform": "record"}` on the element `rpCtrl` (UI Controller Record Page). The value names the Form controller element on the same page. [SHARE]
- The page "SRP Record" has `"dependencies": {"modeless_dialog_external": "modeless_dialog_controller"}` on the element `wrap_up`. [PDI]

The controller macroponent declares the need in `sys_ux_macroponent.ext_controller_dep`. The Record Page macroponent holds this (shortened): [PDI]

```json
[
  {
    "name": "gform",
    "label": "Form data controller",
    "controllerSysId": "029f04e053610110ac9bddeeff7b1294",
    "eventMappings": [
      {
        "eventMappingId": "srp_ui_ctrl_handle_data_fetch_completed",
        "sourceEventApiName": "sn_now_record_form.CTRL_RECORD#RECORD_DATA_FETCH_COMPLETED",
        "targets": [ { "clientScript": { "sysId": "..." } } ]
      }
    ]
  }
]
```

| Key | What it holds |
|---|---|
| `name` | The dependency name. It is the key in `data[].dependencies` on the page. |
| `label` | Display label. |
| `controllerSysId` | sys_id of the needed `sys_ux_controller`. |
| `eventMappings` | Handlers inside this controller for events of the needed controller. |

The controller builder calls this "external controller dependencies" with the fields Name, Label and Controller. [DOC]

On this instance the Standard record page has one controller only, the Form controller. [PDI] The Share page above is an older build that carries both `record` and `rpCtrl`. [SHARE] The Form Controller macroponent on the instance now handles the `SRP_UI_CTRL#...` events itself. [PDI] The UI controller logic appears to have moved into the Form controller. The system property in 8.4.11 supports this reading: it maps "UI Controller Record Page" to the Form Controller macroponent. [PDI] No source states the change in words. [UNSURE]

### 8.4.5 The Form controller: inputs

`sys_ux_macroponent.props` of the Form Controller has 27 items. [PDI]

![The Form Controller dialog on the SOW Record page, Configure tab. The badge reads CONTROLLER. Table, Sys ID and Query are bound to page properties.](../images/req-ch08-03.jpg)

| `name` | Label | `fieldType` | Mandatory |
|---|---|---|---|
| `inputTable` | Table | `table_name` | yes |
| `inputSysId` | Sys ID | `reference` | yes |
| `inputQuery` | Query | `string` | |
| `view` | View | `string` | |
| `forcedViewName` | Forced view name | `string` | |
| `detailsContext` | Details context | `json` | |
| `activityLogs` | Activity logs | `json` | |
| `inputExtraParams` | Extra params | `string` | |
| `screen` | Screen | `json` | |
| `fields` | Fields | `string` | |
| `userPrefs` | User preferences | `json` | |
| `delayRecommendationFetching` | Delay recommendation fetching | `boolean` | |
| `selectedTabIndex` | Selected tab index | `string` | |
| `inputActionLayoutId` | Action layout | `reference` | |
| `shouldDisplayFormErrorsAsPageAlerts` | Display form errors as page alerts | `boolean` | |
| `shouldSuppressGlobalEvents` | Suppress global events | `boolean` | |
| `requireExplicitEventMapping` | Require explicit event mapping | `boolean` | |
| `isMappedToAppShell` | Is mapped to app shell | `boolean` | |
| `overrideAppContextConfigIds` | Override app context configuration IDs | `boolean` | |
| `actionConfigId` | Action config ID | `reference` | |
| `headerConfigId` | Header config ID | `reference` | |
| `highlightedValueConfigId` | Highlighted values config ID | `reference` | |
| `ribbonConfigId` | Ribbon config ID | `reference` | |
| `viewRuleConfigId` | View rule config ID | `reference` | |
| `isLfpEnabled` | Is LFP Enabled | `boolean` | |
| `skipRelatedListEval` | Skip related list evaluation | `boolean` | |
| `sysparmView` | sysparmView | `string` | |

What the documents say about the main inputs:

| Input | Doc text or rule | Evidence |
|---|---|---|
| Type | "Controller is predefined as the type for all controllers." | [DOC] |
| Table | The table to pull data from. | [DOC] |
| Sys ID | The record sys_id, or `-1` for a new record. "The controller then generates a full GUID that you can use to store data against the record before it's saved". | [DOC] |
| Preset | The value **Form controller preset**. | [DOC] |
| Is mapped to app Shell | "Exactly one of your form controllers should have the **Is mapped to app Shell** property set to true". That one is the primary form. | [DOC] |
| Action layout | Under **Advanced**. A UX Form Actions Layout record. It selects the action bar. | [DOC] [VID 9Kldo72QG4I 12:19] |

Controller properties "are global and cannot be set per form factor". [DOC]

**The switches of the Form controller dialog (test UIBS-16).** [TEST] Each switch writes one key of `data[].inputValues` on the page.

| Label in the dialog | `inputValues` key | Before | After one click |
|---|---|---|---|
| Display form errors as page alerts | `shouldDisplayFormErrorsAsPageAlerts` | `null` | `true` |
| Suppress global events | `shouldSuppressGlobalEvents` | `true` | `false` |
| Is mapped to app shell | `isMappedToAppShell` | key absent | `true` |
| Override app context configuration IDs | `overrideAppContextConfigIds` | `false` | `true` |
| Delay recommendation fetching | `delayRecommendationFetching` | `""` | `true` |
| Skip related list evaluation | `skipRelatedListEval` | key absent | `true` |

`requireExplicitEventMapping` is in the entry with `null`. The dialog has no switch for it. No runtime check ran for these switches.

An author can fix the view name in a variant for one group of users. [VID sOQzachwvCc 32:22]

### 8.4.6 `controller_config_guidance`

`sys_ux_controller.controller_config_guidance` tells UI Builder how to fill the inputs when an author adds the controller. The Form controller holds this (first entries): [PDI]

```json
{
  "propMapping": {
    "inputTable": { "order": 0, "testValue": "task", "value": "@context.props.table", "valueType": "field" },
    "inputSysId": { "generator": "gr:task", "order": 100, "testValue": "", "value": "@context.props.sysId", "valueType": "field" },
    "inputQuery": { "order": 200, "testValue": "", "value": "@context.props.query", "valueType": "param" },
    "forcedViewName": { "order": 400, "testValue": "", "value": "@context.props.views", "valueType": "param" },
    "inputExtraParams": { "order": 600, "testValue": "", "value": "@context.props.extraParams", "valueType": "param" }
  }
}
```

| Key | What it holds |
|---|---|
| `propMapping.<input>` | One entry for each input that the builder should fill. |
| `value` | The binding to write, as a string. |
| `valueType` | `field` or `param`. |
| `testValue` | A value for the editor preview. |
| `generator` | A rule that makes a test value, such as `gr:task`. |
| `order` | Sort order of the entries. |

`valueType` = `field` appears on `inputTable` and `inputSysId`. These are the required URL fields. `valueType` = `param` appears on the optional ones. [PDI] This matches the "Form bundle" behaviour in a video: UI Builder asks to add the URL parameters of the controller to the page (table, sysId). [VID 1Hcr4odti6A 11:32] The exact rule is not documented. [UNSURE]

The List Controller adds a second block named `rules`: [PDI]

```json
{
  "propMapping": {
    "actionConfigId": { "order": 0, "testValue": "", "value": "@context.app.actionConfigId", "valueType": "param" },
    "appId": { "order": 0, "testValue": "", "value": "@context.app.appId", "valueType": "param" },
    "fuzzyCounts": { "order": 0, "testValue": "", "value": "@context.app.fuzzyCount", "valueType": "param" }
  },
  "rules": {
    "listControllerId": "setToUniqueId",
    "pageSysId": { "arguments": ["nowMacroponentSysId"], "functionName": "setToContextProp" }
  }
}
```

`@context.app.<name>` reads a UX page property of the experience. Chapter 9 lists those properties.

### 8.4.7 The Form controller: outputs

`sys_ux_macroponent.output_prop_mapping` of the Form Controller has 49 keys. [PDI]

```
acl, actions, activityStream, availableViews, bare, baseTable, contents, displayOptions,
displayValue, dynamicRouteMap, effectiveConfigIds, encodedRecord, form, formDividerPosition,
formLayoutConfig, isAudited, isCtiEnabled, isEmailClientEnabled, isLoading,
hasUserTypedEmailContent, isNew, isReadOnly, isRibbonCollapsed, isValid, lastRefreshed,
lastSubmitted, nowDsDomainId, nowDsDomainScope, nowDsRecordId, nowDsRecordTable,
popoverNavigation, recordHistoryData, related, relatedListRefreshRequests, relatedLists,
relatedListsStatus, relatedTabContent, ribbon, secondaryItems, shnContent,
showAiRecordIndicators, sidebarDisabled, sidebarDividerPosition, sidebarPaneContraints,
sysId, table, templatesRefresh, unsavedChanges, extraParams
```

Paths that the sources use:

| Path below the `elementId` | Used for | Evidence |
|---|---|---|
| `form.header.primaryItem.displayValue` | Record title | [PDI] [VID QjHOqdHRybk 53:47] |
| `form.fields.<field>.value` and `.displayValue` | Field values and choices | [VID WsJ4SX35LPA 8:02] [VID 4RE0EzG6bjk 21:49] |
| `form.sections` | Form sections | [PDI] |
| `form.view` | Current view | [DOC] |
| `table`, `sysId` | The record | [PDI] |
| `isNew`, `isAudited`, `isValid` | Record flags | [PDI] |
| `acl.canRead` | Read access | [PDI] |
| `relatedLists` | Related lists | [PDI] |
| `effectiveConfigIds.actionConfigId` | The action configuration in force | [PDI] |

The Form controller refreshes when a form value changes, before any save. Bound values follow. [VID gIePb4VuGaY 42:40]

### 8.4.8 The Form controller: operations and events

**Operations.** A page sends an event to the controller to make it act. UI Builder shows these as event handlers. [VID QjHOqdHRybk 58:00] The 100 `sys_ux_event` rows in `sys_ux_macroponent.handled_events` are the full set. [PDI] The table lists them by the group that their label gives.

| Group in the label | `event_name` values |
|---|---|
| [Field] | `CTRL_RECORD#SET_FIELD_VALUE`, `#CLEAR_FIELD_VALUE`, `#SET_FIELD_LABEL`, `#SET_FIELD_MANDATORY`, `#SET_FIELD_PLACEHOLDER`, `#SET_FIELD_READ_ONLY`, `#SET_FIELD_VISIBILITY`, `#SET_FIELD_INVALID`, `#SET_USER_VALUE`, `#INSERT_JOURNAL_VALUE`, `#ADD_CUSTOM_OPTION`, `#REMOVE_CUSTOM_OPTION`, `#RESET_OPTIONS`, `#TIME_WORKED_FIELD_UPDATED` |
| [Message] | `CTRL_RECORD#ADD_FORM_MESSAGE`, `#ADD_ERROR_MESSAGE`, `#ADD_INFO_MESSAGE`, `#ADD_WARNING_MESSAGE`, `#REMOVE_FORM_MESSAGE`, `#REMOVE_FORM_MESSAGES_BY_TYPE`, `#REMOVE_ALL_FORM_MESSAGES`, `#SHOW_FIELD_MESSAGE`, `#HIDE_FIELD_MESSAGE`, `#HIDE_ALL_FIELD_MESSAGES` |
| [Notification] | `CTRL_RECORD#ADD_NOTIFICATION`, `#REMOVE_NOTIFICATION`, `#REMOVE_ALL_NOTIFICATIONS` |
| [Form action] | `CTRL_RECORD#SAVE_FORM`, `#SUBMIT_FORM`, `#VALIDATE`, `#RELOAD_FORM`, `#EXECUTE_UI_ACTION`, `#UPDATE_UI_ACTION`, `#OPEN_PHONE` |
| [Form] | `CTRL_RECORD#REQUEST_REFRESH`, `#QUERY_CHANGED`, `#SET_SECTION_EXPANDED`, `#SET_SECTION_EXPANDED_USER_PREF`, `#SHOW_OR_HIDE_SECTION`, `#SHOW_OR_HIDE_ANNOTATION`, `#SET_TRANSACTION_SCOPE`, `#CLEAR_TRANSACTION_SCOPE`, `#RELAY_FORM_STATUS_CHANGE`, `#PRICE_RECORD_FETCH`, `#SHOW_FIELD_CONTEXT_MENU_DIALOG` |
| [Related list] | `CTRL_RECORD#SHOW_RELATED_LIST`, `#HIDE_RELATED_LIST`, `#SHOW_ALL_RELATED_LISTS`, `#HIDE_ALL_RELATED_LISTS`, `#RELATED_LIST_FETCH_SUCCEEDED`, `#RELATED_LIST_COUNT_UPDATED`, `#REQUEST_FETCH_RELATED_LISTS_ON_DEMAND`, `#MRA_ASNYC_FLOW_LISTENER` |
| [Attachment] | `CTRL_RECORD#ATTACHMENT_PREVIEW_REQUESTED`, `#ATTACHMENT_DOWNLOAD_REQUESTED`, `#ATTACHMENT_UPLOAD_REQUESTED` |
| [Template] | `CTRL_RECORD#APPLY_TEMPLATE_VALUE` |
| [Declarative actions] | `CTRL_RECORD#CLIENT_SCRIPT_EXECUTION_REQUESTED` |
| [Record] | `CTRL_RECORD#APPEND_RECORD_MEMBERS`, `#OPEN_SHN_MODAL` |
| [Record Page], `CTRL_RECORD` | `CTRL_RECORD#CLOSE_OPENED_MODAL`, `#PROPAGATE_ACTION`, `#REFRESH_ACTION_BAR`, `#TAB_ITEMS_CHANGED`, `#SET_RECORD_HAS_USER_TYPED_EMAIL_CONTENT` |
| [Record Page], `RECORD` | `RECORD#OPEN_MODAL`, `#CLOSE_MODAL`, `#NAV_ITEM_SELECTED`, `#GFORM_SET_VALUE`, `#GFORM_SHOW_FIELD_MESSAGE`, `#GFORM_HIDE_FIELD_MESSAGE`, `#GFORM_REMOVE_FORM_MESSAGE`, `#POPOVER_NAV_OPENED_CHANGED`, `#RELATED_LIST_REFRESH_REQUESTED`, `#REFRESH_SHN_REQUESTED`, `#ADD_CURRENT_USER`, `#REMOVE_CURRENT_USER`, `#OPEN_CALL` |
| [Record Page], `SRP_UI_CTRL` | `SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED`, `#HANDLE_UXF_TAB_SET#TAB_COLLAPSED`, `#HANDLE_NOW_RESIZABLE_PANES#PANE_SIZES#CHANGED`, `#HANDLE_NOW_DISPLAY_VALUE_BLOCK#LINK_CLICKED`, `#RECORD_LINK_CLICKED`, `#SAVE_USER_PREFERENCES`, `#RELATED_ITEM_CONTENT_SET` |
| [Activity stream] | `SRP_UI_CTRL#REFRESH_ACTIVITY`, `#REQUEST_EMAIL_ACTION`, `#COMPLETE_EMAIL_ACTION`, `#SET_ACTIVITY_STREAM_SETTING`, `#SET_COMPOSE_INITIAL_STATE`, `#SET_COMPOSE_VISIBILITY`, `#SET_SIDE_BY_SIDE_MODE` |
| No group | `CTRL_RECORD#RELAY_OPEN_RECORD` ("Relay open record"), `#HISTORY_ADDED`, `#REFRESH_NAVIGATOR`, `#SET_PERMALINK`, `#ADD_DECORATION`, `#REMOVE_DECORATION`, `#ADD_AI_DECORATIONS`, `#REMOVE_AI_DECORATIONS` |

The spelling `MRA_ASNYC_FLOW_LISTENER` is as stored. [PDI]

Notes on single operations from the videos:

- **Set value.** The handler takes a field name and a value, for example `work_notes` and `@state.notes`. [VID QjHOqdHRybk 58:00] Four Set value handlers changed four incident fields. The form became dirty. The demo showed no save handler. [VID WsJ4SX35LPA 8:02]
- **Relay open record.** It opens a record as a sub tab inside the current record page, next to Details. The payload has a table and a sys_id. A normal link handler would open a new top-level workspace tab. If the record is already open, nothing new opens. [VID gIePb4VuGaY 44:22]

**Events that the controller fires.** The 27 `sys_ux_event` rows in `sys_ux_macroponent.dispatched_events`: [PDI]

| `event_name` | Label |
|---|---|
| `CTRL_RECORD#RECORD_DATA_FETCH_STARTED` | [Record Page] Record data fetch started |
| `CTRL_RECORD#RECORD_DATA_FETCH_SUCCEEDED` | [Record Page] Record data fetch succeeded |
| `CTRL_RECORD#RECORD_DATA_FETCH_COMPLETED` | [Record Page] Record data fetch completed |
| `CTRL_RECORD#FIELD_VALUE_CHANGED` | [Field] Field value changed |
| `CTRL_RECORD#FIELD_RECOMMENDATION_APPLIED` | [Field] Field recommendations applied |
| `CTRL_RECORD#FORM_LOADING_STATE_CHANGED` | [Form] Form loading state changed |
| `CTRL_RECORD#FORM_SUBMIT_COMPLETED` | [Form] Form submit completed |
| `CTRL_RECORD#SCREEN_STATUS_CHANGED` | [Form] Form status changed |
| `CTRL_RECORD#VALIDATE_SUCCEEDED` | [Form] Validate form succeeded |
| `CTRL_RECORD#VALIDATE_FAILED` | [Form] Validate form failed |
| `CTRL_RECORD#UI_ACTION_EXECUTION_COMPLETED` | [Form] UI action execution completed |
| `CTRL_RECORD#UI_ACTION_REDIRECT_REQUESTED` | [Form] UI action redirect requested |
| `CTRL_RECORD#CLIENT_SCRIPT_EXECUTION_COMPLETED` | [Form] External client script execution completed |
| `CTRL_RECORD#POPOVER_OPEN_REQUESTED` | [Form] Record preview popover open requested |
| `CTRL_RECORD#RELATED_LIST_FETCH_STARTED` | [Related list] Related List Fetch Started |
| `CTRL_RECORD#RELATED_LIST_FETCH_COMPLETED` | [Related list] Related List Fetch Completed |
| `CTRL_RECORD#OPEN_RECORD_REQUESTED` | [Record Page] Open record requested |
| `CTRL_RECORD#PHONE_REQUESTED` | [Record Page] Phone requested |
| `CTRL_RECORD#PROPAGATE_ACTION_REQUESTED` | [Record Page] Propagate action requested |
| `CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUESTED` | [Record Page] Update configuration menu requested |
| `CTRL_RECORD#DOMAIN_PROPS_UPDATED` | [Record Page] Domain props updated |
| `CTRL_RECORD#MACROPONENT_PROPERTY_CHANGED` | [Record Page] Record property changed |
| `CTRL_RECORD#ADD_NOTIFICATION_REQUESTED` | [Notification] Add notification requested |
| `CTRL_RECORD#REMOVE_NOTIFICATION_REQUESTED` | [Notification] Remove notification requested |
| `CTRL_RECORD#REMOVE_ALL_NOTIFICATIONS_REQUESTED` | [Notification] Remove all notifications requested |
| `SRP_UI_CTRL#ADD_NOTIFICATIONS` | [Notification] Add Notifications |
| `CONTENT_ITEMS_SELECTED` | Content Items Selected |

The page maps these events in the `eventMappings` of the controller data element. One speaker calls these the "controller event mappings" of the page. [VID K1cJ5m9NsFg 4:51] The Standard record page maps five of them to `EVENT` targets: `CTRL_RECORD#POPOVER_OPEN_REQUESTED`, `#SCREEN_STATUS_CHANGED`, `#UPDATE_CONFIGURATION_MENU_REQUESTED`, `#PHONE_REQUESTED` and `#FORM_LOADING_STATE_CHANGED`. Each source name has the scope prefix `sn_now_record_form.` in the JSON. [PDI]

The documents list four of these as the events that the primary form handles when **Is mapped to app Shell** is true. [DOC] The documents write one of them as `CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUEST`. The record on the instance is `CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUESTED`. [PDI]

**The stored form of an operation call.** A handler that calls a controller operation is a target of type `DATABROKER_OP`. This one comes from the preset "Record form": [PDI]

```json
{
  "targetId": "b90cc2d9951d96ffa6aea44af4202c0e",
  "type": "DATABROKER_OP",
  "operation": {
    "dataBrokerId": "029f04e053610110ac9bddeeff7b1294",
    "operationName": "CTRL_RECORD#EXECUTE_UI_ACTION",
    "payload": {
      "type": "MAP_CONTAINER",
      "container": {
        "actionSysId": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["actionSysId"] } }
      }
    }
  }
}
```

| Key | Value for a controller |
|---|---|
| `operation.dataBrokerId` | sys_id of the `sys_ux_controller` row. [PDI] [GH] |
| `operation.operationName` | The `event_name` of a handled event, without the scope prefix. |
| `operation.parentResourceId` | The `elementId` of the controller in the page `data` array, when the handler sits on a page. [SHARE] [GH] |
| `operation.payload` | Typed values for the payload fields of the operation. |

An exported copy of the Standard record page holds the page form: `"dataBrokerId": "029f04e053610110ac9bddeeff7b1294"`, `"operationName": "SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED"` and `"parentResourceId": "record"`. [GH] The mapping around it has `eventMappingId` = `srp_related_list_tab_selected`. Its target has `targetId` = `srp_related_list_tab_selected_target_id`. [GH] So `eventMappingId` and `targetId` can be readable names. They are free strings. They must be unique on the page.

Share pages hold these controller operation names: `SRP_UI_CTRL#HANDLE_UXF_TAB_SET#TAB_SELECTED`, `SRP_UI_CTRL#SAVE_USER_PREFERENCES`, `SRP_UI_CTRL#RECORD_LINK_CLICKED`, `RECORD#NAV_ITEM_SELECTED`, `RECORD#CLOSE_MODAL`, `LIST_CTRL#NAV_ITEM_SELECTED` and `CTRL_RECORD#ADD_NOTIFICATION_REQUESTED`. [SHARE]

### 8.4.9 The List controller

The List controller is "a data resource that drives a presentational list". [VID 5c1Jn3ZhxgI 12:28] It came with the "Record list" bundle in Washington. A speaker calls it the "second big preset and controller component group ... after form in Tokyo". [VID OwlxigbrcMU 42:22]

Its macroponent (`1c65a308432021105571609dc7b8f2c7`) has 66 input properties, 8 data resources, 60 client state entries, 33 outputs, 91 handled events and 50 dispatched events. [PDI] Its `internal_event_mappings` has 93 keys. Three are lifecycle keys: `MACROPONENT_READY`, `MACROPONENT_PROPERTY_CHANGED` and `MACROPONENT_PERSISTED_STATE_ON_EXTERNAL_CHANGE`. [PDI]

**Inputs.** The 66 items of `sys_ux_macroponent.props`: [PDI]

| `name` | Label | `fieldType` |
|---|---|---|
| `listType` | Type | `choice` |
| `layouts` | Layouts | `choice` |
| `displayedLayout` | Displayed layout | `choice` |
| `table` | Table (mandatory) | `table_name` |
| `listTitle` | List title | `string` |
| `fixedFilter` | Fixed filter | `condition_string` |
| `filter` | Default filter | `condition_string` |
| `groupBy` | Group by | `field` |
| `view` | View | `reference` |
| `nestBy` | Nest by | `field_list` |
| `childrenRowLimit` | Number of child records to fetch | `number` |
| `enableBadgeCount` | Show child record count | `boolean` |
| `columns` | Columns | `field_list` |
| `columnLimit` | Number of columns to display | `number` |
| `rowLimit` | Number of records per page | `number` |
| `currentPage` | Displayed page | `number` |
| `enableColumnSorting` | Allow column sorting | `boolean` |
| `enableColumnFiltering` | Allow column filtering | `boolean` |
| `enableColumnGrouping` | Allow column grouping | `boolean` |
| `enableDataVisualization` | Enable data visualization | `boolean` |
| `enableColumnCalculations` | Allow column calculations | `boolean` |
| `showFilterOverview` | Show filter overview | `boolean` |
| `columnFilteringPopoverDisplay` | Column filtering popover display DO NOT USE | `choice` |
| `enableCellFiltering` | Allow cell filtering | `boolean` |
| `enableDeclarativeActions` | Allow header declarative actions | `boolean` |
| `actionConfigId` | Actions configuration for declarative actions | `string` |
| `allRecordsSelected` | Display all records as selected on initial load | `boolean` |
| `selectedRecords` | Records to display as selected | `json` |
| `exceptedRecords` | Records not to display as selected | `json` |
| `enableQuickEdit` | Allow quick edit | `boolean` |
| `enableContextDeclarativeActions` | Allow context declarative actions | `boolean` |
| `includeLegacyListLayout` | Include legacy list layout | `boolean` |
| `enableQuickFormNavigation` | Allow form navigation in quick edit | `boolean` |
| `enableCardClickOpen` | Allow opening record by clicking the card instead of card header action | `boolean` |
| `enableOnlySingleSelection` | Selection type | `choice` |
| `enforceViewRulesForQuickForm` | Enforce view rules in quick edit | `boolean` |
| `onlyEnableSelectionWhenRequiredByActions` | Only allow record selection when required by actions | `boolean` |
| `enableReferenceLinks` | Allow reference field links | `boolean` |
| `liveUpdates` | Let users get live updates | `choice` |
| `enableLiveList` | Turn on live list | `boolean` |
| `showListCreation` | Show 'My Lists' creation | `boolean` |
| `enableInfiniteScroll` | Turn on infinite scrolling | `boolean` |
| `enableRelatedHierarchy` | Allow viewing related lists inline | `boolean` |
| `recordCountLimit` | Record count limit | `number`. The editor field "Record count limit" writes this key: `{"type":"JSON_LITERAL","value":77}` (test UIBS-16). [TEST] It does not write `rowLimit` or `childrenRowLimit`. |
| `fetchHighlightedValues` | Fetch highlighted values | `boolean` |
| `highlightedValueConfigId` | Highlighted value configuration | `reference` |
| `enableDotWalk` | Allow dot walking when personalizing fields | `boolean` |
| `transformScriptSysId` | Transform script | not set |
| `cardFieldMapping` | Card field mapping | not set |
| `transformScriptArgs` | Customizations to run on data fetch | `json` |
| `aiGroupInfo` | AI group info | `json` |
| `listMenuConfigurationId` | List menu configuration ID | `reference` |
| `listId` | Selected list ID | `string` |
| `showListOpenedByLinkSection` | Show lists opened by link section | `boolean` |
| `enableColumnPinning` | Enable column pinning | `boolean` |
| `parentTable` | Related list parent table | `table_name` |
| `parentRecordSysId` | Parent record | `reference` |
| `isParentNewRecord` | Is parent record a new record | `boolean` |
| `isParentReadOnly` | Is parent record read-only | `boolean` |
| `relatedListName` | Related list name | `string` |
| `tinyId` | Tiny ID | `string` |
| `columnPreferenceKey` | Column preference key | `string` |
| `nowUxfPersistedState` | State persisted in the URL | `object` |
| `pageSysId` | Page system ID | `string` |
| `listControllerId` | List Controller ID | `string` |
| `customMenuActionItems` | Custom menu action items | `json` |

The official property page uses other labels and other bracket names for some inputs. It lists `[fixedQuery]`, `[query]` and `[groupByField]`. The instance has `fixedFilter`, `filter` and `groupBy`. [DOC] [PDI] The two sources may describe different versions.

Notes from the documents and videos:

- Current page: page 0 is the first page. [DOC]
- "List menu configuration ID" points at a `sys_ux_list_menu_config` record. "Use static input" opens a picker of all list menu configurations. [DOC] [VID yZVH38ikxcg 3:23]
- "Selected list ID" holds a `sys_ux_list` record or a list of the user. [DOC]
- The Table default is `task`. Bind Table to the page parameter `table` and the fixed filter to `query`. [VID TyFm1DI_8qE 0:05] [VID D_1qP3bbP34 16:56]

**Outputs.** The 33 keys of `sys_ux_macroponent.output_prop_mapping`: [PDI]

```
actionBarProps, aiListConfig, allowExtendedFields, areColumnsPersonalized, sidePanelState,
columnDefinitions, currencyDisplayMode, headersRequestCancelableId, current, editColumnsProps,
enableOmitCount, expandAllGroups, showBackButton, headerProps, isDBView, isLoading,
lastRefreshedText, listMenu, listProps, liveUpdatesCount, headerAlertConfig, modalProps,
omitCountData, overlayDefinition, paginationProps, paneProps, popoverDefinition, query,
queryConditionCount, queuedLiveListUpdates, rowDefinitions, selectionProps, tableLabel
```

**Events that the controller fires.** `sys_ux_macroponent.dispatched_events` holds 50 references. Our query returned 49 event names. All start with `LIST_CTRL#`. [PDI]

| Group | `event_name` after `LIST_CTRL#` |
|---|---|
| Data | `DATA_FETCH_INITIATED`, `DATA_FETCH_SUCCEEDED`, `DATA_FETCH_FAILED`, `DATA_FETCH_CANCELED`, `DATA_FETCH_CHILD_ROWS_SUCCEEDED`, `CALCULATION_ROWS_DATA_FETCH_SUCCEEDED`, `LIST_DATA_UPDATED`, `LIST_REFRESHED`, `LIVE_UPDATES_SUCCEEDED`, `LOADING_STATE_CHANGED` |
| Navigation | `REFERENCE_LINK_CLICKED`, `CREATE_NEW_RECORD`, `PREVIEW_RECORD_CLICKED`, `VIEW_ALL_CLICKED`, `ROW_FOCUSED` |
| State | `QUERY_UPDATED`, `PAGE_UPDATED`, `ROW_LIMIT_UPDATED`, `COLUMNS_UPDATED`, `RESET_COLUMN_WIDTHS`, `SELECTED_LIST_UPDATED`, `SELECTED_RECORD_COUNT_UPDATED`, `PAGE_CONFIG_ITEMS_UPDATED` |
| Notifications | `ADD_NOTIFICATIONS_REQUESTED`, `CLEAR_NOTIFICATIONS_REQUESTED` |
| Declarative actions | `DA_SCRIPT_SUCCESS`, `DA_SCRIPT_FAILED`, `DA_WRAPPED_CLICKED`, `DECLARATIVE_ACTION_CLIENT_SCRIPT_EXECUTION_REQUESTED_NEW`, `FORM_WRAPPED_ACTION_REQUESTED`, `ROW_ACTION_UI_INTERACTION_REQUESTED` |
| Editing | `CELL_EDIT_UPDATE_COMPLETED`, `INLINE_EDITING_UPDATE_RECORDS_REQUESTED` |
| List menu | `LIST_MENU_HEADER_ACTION_CLICKED`, `MENU_ITEM_SECONDARILY_CLICKED`, `CUSTOM_MENU_ACTION_CLICKED` |
| My lists | `MY_LIST_CREATION_REQUESTED`, `MY_LIST_CREATION_SUCCEEDED`, `MY_LIST_CREATION_FAILED`, `MY_LIST_DELETE_SUCCEEDED`, `MY_LIST_DELETE_FAILED`, `MY_LIST_RENAME_SUCCEEDED`, `MY_LIST_RENAME_FAILED`, `MY_LIST_SAVE_SUCCEEDED`, `MY_LIST_SAVE_FAILED`, `MY_LIST_SAVE_AS_SUCCEEDED`, `MY_LIST_SAVE_AS_FAILED`, `MY_LIST_SHARE_SUCCEEDED`, `MY_LIST_SHARE_FAILED` |

The documents name five List Controller events outside the preset. [DOC]

- **Add list notifications requested**
- **Clear all list notifications requested**
- **Reference link clicked**
- **Create new record**
- **Selected list id from list menu has been updated**

They match `ADD_NOTIFICATIONS_REQUESTED`, `CLEAR_NOTIFICATIONS_REQUESTED`, `REFERENCE_LINK_CLICKED`, `CREATE_NEW_RECORD` and `SELECTED_LIST_UPDATED`. The labels on the instance differ a little: "Reference link selected", "New record button selected" and "Selected list ID updated". [PDI]

On the List page template the event "Reference link clicked" is already mapped to the `record` route. [VID yZVH38ikxcg 7:36]

**Operations.** The 91 handled events also start with `LIST_CTRL#`. The ones that an author is most likely to call: [PDI]

| `event_name` | Label |
|---|---|
| `LIST_CTRL#REFRESH_REQUESTED` | Data refresh requested |
| `LIST_CTRL#SET_QUERY` | Set query |
| `LIST_CTRL#UPDATE_QUERY` | Update query |
| `LIST_CTRL#SET_PAGE` | Set page |
| `LIST_CTRL#SET_PAGE_SIZE` | Set page size |
| `LIST_CTRL#GROUP_BY_COLUMN` | Group by column |
| `LIST_CTRL#COLUMN_SORT_UPDATED` | Sort updated |
| `LIST_CTRL#SEARCH_REQUESTED` | List search requested |
| `LIST_CTRL#ADD_NOTIFICATIONS` | Add list notifications |
| `LIST_CTRL#CLEAR_NOTIFICATIONS` | Clear list notifications |
| `LIST_CTRL#OPEN_MODAL` | Open modal |
| `LIST_CTRL#CLOSE_MODAL` | Close modal |
| `LIST_CTRL#OPEN_PANEL` | Open panel |
| `LIST_CTRL#CLOSE_PANEL` | List close panel |
| `LIST_CTRL#SET_HIGHLIGHTED_ROWS` | Set highlighted rows |
| `LIST_CTRL#TOGGLE_SELECT_ALL_ROWS` | Toggle select all rows |
| `LIST_CTRL#NEW_BUTTON_CLICKED` | New button clicked |
| `LIST_CTRL#NAV_ITEM_SELECTED` | Nav item selected |

"Data refresh requested" refreshes the list after an update. [VID Y8gfGxmj-zM 211:05] The other operations take the events of the list components, such as `LIST_CTRL#CELL_EDIT_SUBMITTED` and `LIST_CTRL#ROW_SELECTION_UPDATED`. The presets wire them. [PDI] One stored name has a spelling error: `LIST_CTRL#NAVGATION_PANEL_CONTROL`. [PDI]

Advice from the product team: edit the List controller first (table, columns). Some properties exist only on the component, such as the related list name. [VID OwlxigbrcMU 42:22] "Most of the things you can control from the List controller itself." [VID yZVH38ikxcg 7:36]

### 8.4.10 Other controllers on the record page of Service Operations Workspace

The page "SRP Record" has four controllers in its `data` array. [PDI]

| `elementId` | `elementLabel` | `definition.id` | Inputs (`inputValues` keys) | `dependencies` |
|---|---|---|---|---|
| `record` | Form Controller | `029f04e053610110ac9bddeeff7b1294` | `activityLogs`, `delayRecommendationFetching`, `detailsContext`, `fields`, `forcedViewName`, `inputExtraParams`, `inputQuery`, `inputSysId`, `inputTable`, `screen`, `selectedTabIndex`, `shouldDisplayFormErrorsAsPageAlerts`, `skipRelatedListEval`, `userPrefs`, `view` | `{}` |
| `SOWRecordCtrl` | SOW Record Controller | `5c4bbb0f43687110cc25ff53e9b8f24e` | `extraParams`, `inputSysId`, `inputTable` | `{}` |
| `modeless_dialog_controller` | Modeless dialog | `7cac5d4077343110c9d933c1fa5a99a6` | none | `{}` |
| `wrap_up` | Wrap Up | `60fd29e877e012104e42ba79ae5a9972` | `enableOpenframeEvents`, `interactionActive`, `interactionAssignedTo`, `interactionState`, `interactionSysId`, `interactionType`, `isThirdPartyEnabled`, `supportExternalWrapUp`, `wrapUpModelessDialogId` | `{"modeless_dialog_external": "modeless_dialog_controller"}` |

The SOW team built the SOW record controller. It takes a table and a sysId. [VID RAT6Awh6QDY 46:57]

### 8.4.11 Rules for controllers

| Rule | Evidence |
|---|---|
| "Controllers are added by default when you use a UI Builder page template." | [DOC] |
| "You can add multiple controllers to a UI Builder page, but you can't use the same one twice." | [DOC] |
| More than one form controller on a page is possible. The documents describe it for multiple forms. | [DOC] [VID 1Hcr4odti6A 15:45] |
| Tokyo allowed one controller on a page. Utah allows several. | [VID jK1PO0mlar4 26:00] [VID DRFW2SRc2c8 24:05] |
| "The record controller is the only controller that you can add to a page in Brazil." | [DOC] |
| "Controllers cannot be deleted from pages created with a page template." | [DOC] |
| Controller properties "are global and cannot be set per form factor". | [DOC] |
| Pages built before Xanadu need the Form controller preset on the original form controller before a second form is added. | [DOC] |
| A controller "works exclusively with components". | [VID RAT6Awh6QDY 31:20] |
| An author needs the role `admin` to add, edit or delete a controller on a page. | [DOC] |

Some rows above seem to disagree on how many controllers a page may hold. The documents allow many controllers but not the same one twice. The same documents and a Xanadu video allow two form controllers. Treat multiple forms as the stated exception. [DOC]

The Form controller arrives with the Standard record template. A record page made from scratch gets it when the author adds a Form component. [VID gIePb4VuGaY 50:09]

To add a controller by hand: in the data panel choose "Add data resource", pick the controller and click Add. Its properties then appear like data resource properties. [VID K1cJ5m9NsFg 13:42] The documents give a search word: the add steps search for `form`, and the result is called "form controller". [DOC]

A system property can swap the macroponent of a controller. `glide.uxf.ux_controller.override.mapping` is in the scope `sn_record_page`. The description reads "UI Controller override mapping details of Record controller and its Macroponent details". The value is JSON keyed by a controller sys_id: [PDI]

```json
{
  "0c3568c75bee0110d78e9e7fb681c784": {
    "controllerMacroponent": "67ee2538534501108135ddeeff7b121b",
    "controller": "029f04e053610110ac9bddeeff7b1294",
    "defaultAliases": "gform"
  }
}
```

The key is the controller "UI Controller Record Page". The value names the Form Controller macroponent, the controller "Form" and the alias `gform`. So the property points the UI controller of the record page at the Form controller. [PDI] `gform` is also the dependency name in `ext_controller_dep` (see 8.4.4).

### 8.4.12 Custom controllers

Authors could not create a controller at first. In Tokyo only ServiceNow teams could author controllers and presets. [VID 42ZmioVMfzA 15:30] The same held in Vancouver. [VID RAT6Awh6QDY 50:58]

Later sources place controller building and preset building in Yokohama. [VID _-SpcwCjVpU 45:12] One names "Yokohama store release 1". [VID m8g-rq7ycQs 20:07]

The official documents disagree with themselves. One page describes **Create > Controller**. The glossary still says "Creating controllers isn't supported currently". [DOC]

**The controller builder.** Open it from the UI Builder home page or from the Controllers tab. [VID K1cJ5m9NsFg 15:18] **Create > Controller** asks for a Name and a Description. Then you add data resources, external controller dependencies (Name, Label, Controller), client state parameters and client scripts. [DOC] The editor "looks just like UI Builder except the center has been replaced by a pill view of what our controller outputs are". You can switch between pills and JSON. Properties of the controller show on a page as inputs that the page can bind. [VID K1cJ5m9NsFg 15:18]

![The controller builder with the controller "CI Record" open. The centre shows "Available data / Output values" in Pill view. A banner reads "Read-only. The controller has a protection policy."](../images/req-ch08-06.jpg)

![The preset builder with the preset "Add definition button" open. The component is Button. The controller is "Data Manager Settings Controller". A banner reads "Different application scope".](../images/req-ch08-06b.jpg)

**The manual recipe.** Before the builder, a developer made an empty controller by hand. Open the controller list and click New. Type a name. The **Definition** field needs a macroponent, so create one. The speaker says "it should be probably category controller but it doesn't matter", and "we just need an empty record". [VID T4s4rCz5iVw 26:40] The recipe served one purpose: a page collection needs a controller, and the page had no form or list controller.

**A complete custom controller.** A community repository holds one, in the scope `x_snc_nf`. [GH] Its records:

| Record | Content |
|---|---|
| `sys_ux_controller` | `name` = NextForm, `controller_macroponent` = `2fd4b4218753d110e942a9773cbb35a5` |
| `sys_ux_macroponent` | `category` = `controller`. No `composition`. No `layout`. |
| `sys_ux_macroponent.props` | One input: `nextFormSysId`, a mandatory string. |
| `sys_ux_macroponent.state_properties` | 16 entries, such as `currentScreenNumber`, `canGoNext`, `isLoading`, `fields`. |
| `sys_ux_macroponent.data` | Two `REST` data resources, with event mappings to client scripts. |
| `sys_ux_macroponent.output_prop_mapping` | Outputs bound to the state of the controller. |
| `sys_ux_macroponent.internal_event_mappings` | Operation names mapped to client scripts. |
| `sys_ux_macroponent.handled_events` | 8 `sys_ux_event` rows: the operations. |
| `sys_ux_macroponent.dispatched_events` | 4 `sys_ux_event` rows: the events it fires. |
| `sys_ux_component_preset` | One preset that binds the stock Form component to the controller. |
| Others | 2 REST data brokers, 12 events, 6 client scripts, 1 client script include. |

All rows are [GH]. No Share update set ships a controller, a preset, a template or an extension point. The 27 Share projects use platform controllers by sys_id only. [SHARE] The seven GitLab repositories that we cloned are the same. None holds a `sys_ux_controller`, a `sys_ux_component_preset` or a `sys_ux_extension_point` record. [GH] So this one GitHub repository is our only complete sample of a custom controller.

In Component Builder a data resource has a setting under **Advanced configurations**: **Inherit configurations from parent**. It connects the resource to a matching resource of the page. With no match, it creates one from its initial configuration. With one match, it connects. With several, it connects to the first. [DOC]

## 8.5 Presets

### 8.5.1 What a preset is

A preset is a stored configuration for one component. Product staff define it as "a set of configurations for a given use case, and they connect a component to a controller". [VID QjHOqdHRybk 57:10] Another speaker says: "A preset basically enables you to automatically configure a component based on a controller that's already on the page". [VID ZH2_iP08dk0 43:29]

A preset holds two things: property values and event handlers. The property values bind component properties to controller outputs. The event handlers send component events to controller operations. [PDI]

The reason is simple. Before Tokyo an author added a GlideForm data resource and a form component. Then the author mapped each output to each property by hand. [VID 42ZmioVMfzA 15:30] Presets also let internal teams ship ready configuration for components that need large JSON properties. [VID nJF6zyjL0M0 51:20]

"As of Xanadu, presets can configure controllers in addition to components." [VID QjHOqdHRybk 58:48] That is the second preset table, `sys_ux_controller_preset`.

![Records behind controllers and presets, and the keys on a page that point at them](../diagrams/ch08-controller-preset.svg)

### 8.5.2 `sys_ux_component_preset`, field by field

| Field | Type | What it holds | Example [PDI] |
|---|---|---|---|
| `sys_ux_component_preset.name` | translated_field, mandatory | Name in the preset picker. | `Record title` |
| `sys_ux_component_preset.description` | translated_text | Text in the picker. | `Defines the title of a record dynamically from the primary field for t...` |
| `sys_ux_component_preset.component` | reference to `sys_ux_macroponent`, mandatory in the dictionary | The component that the preset configures. | `1f6e0643eca7a637e36bd7833549ec9e` (Heading) |
| `sys_ux_component_preset.controller` | reference to `sys_ux_controller` | The controller that the preset reads. | `029f04e053610110ac9bddeeff7b1294` (Form) |
| `sys_ux_component_preset.controller_dependencies` | json | A list of controllers, when the preset needs several. Filled on 2 of 576 rows. | See below |
| `sys_ux_component_preset.properties` | json | Property name to typed value. | See 8.5.3 |
| `sys_ux_component_preset.event_handlers` | json | Array of event mappings. | See 8.5.3 |
| `sys_ux_component_preset.hide_component` | json | A condition that hides the component. | See 8.5.3 |
| `sys_ux_component_preset.is_repeater` | boolean | True when the preset configures a repeater. | `false` |
| `sys_ux_component_preset.repeat_with` | json | The data that the repeater loops over. | See 8.5.3 |
| `sys_ux_component_preset.is_repeated_element` | boolean | True when the preset configures a component inside a repeater. | `false` |
| `sys_ux_component_preset.parent_repeater_preset` | reference to `sys_ux_component_preset` | The repeater preset that the item belongs to. | `8bbec89bce311554517350ae545d6a9b` |
| `sys_ux_component_preset.allow_extended_component` | boolean | Not explained by any source. One row sets it to true: "Data Viz - Generic Preset". | `false` |
| `sys_ux_component_preset.required_translations` | json_translations, read-only | Text to translate. | |

A repeater is a component that draws its content once for each item of an array. Chapter 7 covers it.

The instance has 576 rows. [PDI] Counts by controller for the three most general ones:

| Controller | Component presets [PDI] |
|---|---|
| Form | 42 |
| List Controller | 25 |
| Modeless dialog | 5 |
| No controller | 2 |

Two presets have an empty `controller` field. They are "Compose in modeless dialog" and "Compose with modeless dialog experience". Both configure "Activity Stream Compose", in the scope `sn_activity_stream`. [PDI] These two presets are not free of controllers. They fill `sys_ux_component_preset.controller_dependencies` instead. The field has the same shape as `sys_ux_extension_point.controller_dependencies` in 8.3.2: [PDI]

```json
[
  {
    "definition": { "id": "029f04e053610110ac9bddeeff7b1294", "name": "Record controller dependency" },
    "depKey": "as_compose_record_ctrl"
  },
  {
    "definition": { "id": "7cac5d4077343110c9d933c1fa5a99a6", "name": "Modeless dialog dependency" },
    "depKey": "modeless_dialog_controller"
  }
]
```

So one preset can read two controllers: the Form controller and the Modeless dialog controller. The bindings in `properties` then start with the `depKey`: [PDI]

```json
{
  "table": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["as_compose_record_ctrl", "table"] } },
  "sysId": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["as_compose_record_ctrl", "sysId"] } }
}
```

Every preset on the instance names at least one controller, in `controller` or in `controller_dependencies`. [PDI] A composition node maps each `depKey` to a data element of the page with the key `preset.controllerDependencyMap`. Test UIBT-123 wrote such a preset and such a node by hand, and both work. [TEST]

```json
"preset": {
  "controllerDependencyMap": { "rec_a": "record", "rec_b": "record2" },
  "disabledEventTargetIds": [],
  "id": "<sys_id of the sys_ux_component_preset row>"
}
```

- The preset had two Form controllers in `controller_dependencies`, with the `depKey` values `rec_a` and `rec_b`. The page had two Form controllers in `data`: `record` and `record2`. [TEST]
- The heading showed the title of record A and of record B. A second node with the map the other way round showed the two texts in the other order. [TEST]
- So the first part of a binding address in such a preset is the `depKey`. The map of the node gives the data `elementId` for it. [TEST]
- A preset with one `controller` is different. Its address has no controller part, and `preset.controllerElementId` names the data element. [TEST]
- The stock two-controller preset "Compose with modeless dialog experience" is used the same way on real pages. There the names are equal on both sides of the map. [PDI]

**Presets for the Form controller.** [PDI]

| Preset `name` | Component | Scope |
|---|---|---|
| Record form | Form | `sn_now_record_form` |
| Record title | Heading | `sn_record_page` |
| Record subheading | Stylized text | `sn_record_page` |
| Record header image | Image | `sn_record_page` |
| Record secondary values | Display value block | `sn_record_page` |
| Record secondary values transformed | Display value block | `sn_record_page` |
| Record page not found message | Heading | `sn_record_page` |
| Record page security message | Heading | `sn_record_page` |
| Record page main tabset | Tabs | `sn_record_page` |
| Record page sidebar tabset | Tabs | `sn_record_page` |
| Record resizable panes | Resizable panes | `sn_record_page` |
| Record viewport modal | Viewport Modal | `sn_record_page` |
| Record history | List - Related | `sn_record_page` |
| Record agent assist | Agent assist | `sn_record_page` |
| Record agent assist with email templates | Agent assist | `sn_record_page` |
| Record actions | Action bar | `sn_scrptng_ui_cmp` |
| Record ribbon | Ribbon | `sn_now_record_side` |
| Record attachments | Attachments | `sn_now_record_side` |
| Record form template | Record templates | `sn_now_record_side` |
| Record presence | Form record presence | `sn_now_record_side` |
| Record tags | Record tags | `sn_now_record_side` |
| Record related list repeater | none (repeater) | `sn_now_record_side` |
| Record related list repeated item | List - Related | `sn_now_record_side` |
| Record activity stream | Activity Stream | `sn_activity_stream` |
| Record activity stream for activity stream combo | Activity Stream | `sn_activity_stream` |
| Record activity stream with dynamic titles | Activity Stream | `sn_as_csm_tile` |
| Record compose | Activity Stream Compose | `sn_activity_stream` |
| Record compose for activity stream combo | Activity Stream Compose | `sn_activity_stream` |
| Record stackable side by side panel for activity stream combo | Stackable Side By Side Panel | `sn_activity_stream` |
| Record domain form layout | Domain Form Layout | `sn_now_record_form` |
| Record popover display only form | Display only form | `sn_now_record_form` |
| Record popover open record button | Button | `sn_now_record_form` |
| Record reference info click popover | Custom popover | `sn_now_record_form` |
| Standard record page container | Container | `sn_now_record_form` |
| Standard record page resizable panes | Resizable panes | `sn_now_record_form` |
| Record lookup | Lookup | `sn_record_lookup` |
| Record playbook | Playbook | `now_playbook_exp` |
| Playbook form controller | Form | `now_playbook_exp` |
| Task SLAs | Task SLA cards | `sn_task_slas` |
| Record header for BA | Record header | `sn_ne_menu_editor` |
| Next Gen Form | Next Gen Right Sidebar layout | `sn_ne_menu_editor` |
| Next Gen Contextual Sidebar | Contextual sidebar | `sn_ne_menu_editor` |

**Presets for the List Controller.** [PDI]

| Preset `name` | Component |
|---|---|
| Connected list | Presentational List |
| Record list header | Record List Header |
| List menu | sn-now-list-menu |
| List menu resizable pane | Resizable panes |
| Horizontal list pane | Resizable panes |
| Vertical List Pane | Resizable panes |
| List pagination | Pagination control |
| List pagination for Playbook | Pagination control |
| List actions | Action bar |
| List title | Heading |
| List count | Badge |
| List last refreshed text | Stylized text |
| List condition builder | Condition Builder |
| List filter button | Button |
| List filter iconic button | Button iconic |
| List edit columns button | Button iconic |
| List refresh button | Button iconic |
| List close panel button | Button iconic |
| List next record button | Button iconic |
| List previous record button | Button iconic |
| Back button | Button iconic |
| List viewport modal | Viewport Modal |
| Simple list view all link | Text link |
| Data Viz - Generic Preset | sn-par-visualization-base |
| Next Gen list | Next Gen Right Sidebar Footer layout |

The documents list the presets on the standard list page: **List menu**, Record list header, Record list, Pagination control and **List menu resizable pane**. [DOC]

### 8.5.3 The JSON in a component preset

**`properties`.** A JSON object. Each key is a property of the component. Each value is a typed value in the same grammar as a page. This is the whole `properties` field of "Record title", with two literal keys left out: [PDI]

```json
{
  "label": {
    "type": "DATA_OUTPUT_BINDING",
    "binding": { "address": ["form", "header", "primaryItem", "displayValue"] }
  },
  "level": { "type": "JSON_LITERAL", "value": 1 },
  "variant": { "type": "JSON_LITERAL", "value": "header-primary" }
}
```

The address does not start with an `elementId`. It starts at the output name of the controller: `form`. This holds for a preset with one controller. A preset with `controller_dependencies` starts the address with a `depKey` (see 8.5.2). On a page the same binding would read `["record", "form", "header", ...]`. The page adds the element when it applies the preset. The community preset shows the same rule. [GH] [PDI]

The preset "Record form" sets 18 properties: `sections`, `fields`, `table`, `sysId`, `view`, `relatedLists`, `config`, `serializedChanges`, `encodedRecord`, `isNewRecord`, `userSession`, `formMessages`, `recordMembers`, `nowDsDomainId`, `nowDsDomainScope`, `nowDsRecordId`, `nowDsRecordTable` and `formParams`. [PDI]

The documents list what a preset binding may contain: "Controller output properties (@data)", "Event payloads (@payload)", "Session context (@context.session)" and "Complex formulas (client transforms)". [DOC] A community preset uses the session form: `{"type": "CONTEXT_BINDING", "binding": {"address": ["user"], "category": "session"}}`. [GH]

**`event_handlers`.** A JSON array of event mappings. The shape is the one that a composition node uses in `eventMappings`. Chapter 6 covers it. "Record form" has 54 mappings. "Connected list" has 18. [PDI] One mapping of "Connected list":

```json
{
  "eventMappingId": "812d535ae5b7b13b3eeed256f9d0901d",
  "isConfiguration": false,
  "offRowStorageId": null,
  "sourceEventApiName": "now_list.NOW_LIST#HEADER_CELL_TEXT_CLICKED",
  "sourceEventCorrelationId": null,
  "sourceEventDefinition": { "apiName": "now_list.NOW_LIST#HEADER_CELL_TEXT_CLICKED", "id": null, "type": "UXEVENT" },
  "sourceEventSysId": null,
  "targets": [
    {
      "targetId": "0b0c45fd905083c42adb77c0053d2825",
      "type": "DATABROKER_OP",
      "operation": {
        "dataBrokerId": "5865e308432021105571609dc7b8f23b",
        "operationName": "LIST_CTRL#COLUMN_SORT_UPDATED",
        "payload": {
          "type": "MAP_CONTAINER",
          "container": { "column": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["column"] } } }
        }
      }
    }
  ]
}
```

The component fires `NOW_LIST#HEADER_CELL_TEXT_CLICKED`. The preset sends it to the List Controller operation `LIST_CTRL#COLUMN_SORT_UPDATED`. The `dataBrokerId` is the sys_id of the `sys_ux_controller` row. [PDI]

The target has no `parentResourceId`. A preset does not know the `elementId` that a page will give the controller. The node on the page supplies it. See 8.5.4.

**`hide_component`.** A JSON condition. "Record title" hides the heading when the record is not valid or the user cannot read it: [PDI]

```json
{
  "type": "BINARY",
  "operation": {
    "operator": "OR",
    "left": {
      "type": "BINARY",
      "operation": {
        "operator": "NOT_EQUAL",
        "left": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["isValid"] } },
        "right": { "type": "JSON_LITERAL", "value": true }
      }
    },
    "right": {
      "type": "BINARY",
      "operation": {
        "operator": "NOT_EQUAL",
        "left": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": ["acl", "canRead"] } },
        "right": { "type": "JSON_LITERAL", "value": true }
      }
    }
  }
}
```

Operators seen in preset conditions: `OR`, `AND`, `NOT_EQUAL`. [PDI]

**Repeater presets.** Two presets work as a pair. [PDI]

- "Record related list repeater" has `is_repeater` = true and no `component`. Its `repeat_with` is `{"type": "DATA_OUTPUT_BINDING", "binding": {"address": ["relatedLists"]}}`.
- "Record related list repeated item" has `is_repeated_element` = true. Its `component` is "List - Related". Its `parent_repeater_preset` is the first preset. It sets 49 properties and 5 event handlers.

Together they draw one related list for each item in the `relatedLists` output of the Form controller. The Standard record page uses both: the first on a node with the definition `REPEATER`, the second on the child node `list_related`. [PDI]

### 8.5.4 How a preset appears on a page

A composition node names its preset in the key `preset`. This is the heading of the Standard record page: [PDI]

```json
"preset": {
  "controllerElementId": "record",
  "disabledEventTargetIds": [],
  "id": "e61aa04af8f8f7b18abc73e3f61ab4e8"
}
```

| Key | What it holds |
|---|---|
| `id` | sys_id of the `sys_ux_component_preset` row. |
| `controllerElementId` | The `elementId` of the controller in the page `data` array. |
| `disabledEventTargetIds` | The `targetId` values of preset event targets that the author switched off. Absent on some nodes. |

The key is `null` on nodes with no preset. In the Share projects, 53 of 369 nodes that carry the key have an object. [SHARE] In an exported copy of the Standard record page, 29 of 46 nodes have an object. [GH]

A repeater node can carry a preset too. The copy holds this node (shortened): [GH]

```json
{
  "definition": { "id": "REPEATER", "type": "REPEATER" },
  "elementLabel": "RelatedList",
  "slot": "relatedLists",
  "propertyValues": {},
  "preset": { "controllerElementId": "record", "disabledEventTargetIds": [], "id": "8bbec89bce311554517350ae545d6a9b" }
}
```

The node has no data binding in `propertyValues`. The preset "Record related list repeater" supplies the `repeat_with` value (see 8.5.3).

Test UIBT-44 wrote a node with a preset by hand, and it works. [TEST] The node was a Heading with `propertyValues` = `{}` and this key:

```json
"preset":{"controllerElementId":"record","disabledEventTargetIds":[],"id":"e61aa04af8f8f7b18abc73e3f61ab4e8"}
```

The id is the preset "Record title". The controller element `record` was the Form controller of section 8.4.4, on the record INC0000002. The Heading showed "Network file shares access issue". That is the primary header value of the record. The panel of UI Builder showed "Preset used: Record title" and "Controller: Form Controller". The preset values were locked, with an edit icon. [TEST] So a node with a preset needs no values in `propertyValues`.

Test UIBT-123 added three results for presets written by hand. [TEST]

- **A node value wins over the preset value.** A node with the preset "Record title" and `propertyValues` = `{"label": <literal>, "level": "3"}` showed the node label at level 3. The same preset with empty `propertyValues` showed the record title at level 1.
- **`disabledEventTargetIds` works when written by hand.** A Button preset had one click target with the `targetId` `uibm_t123_preset_target`. The button with an empty list showed the alert of the preset handler. The button with that `targetId` in the list showed no alert.
- **Own preset rows work.** The test made two `sys_ux_component_preset` rows through the Table API. UI Builder opened the page with no repair prompt and wrote nothing on open.

The upgrade test of 2026-11-28 read what UI Builder itself stores for a preset with one override. It is the same shape: the reference in `preset`, and only the overridden value in `propertyValues` (chapter 16, section 16.9.14). [TEST]

`controllerElementId` is what makes two forms on one page possible. Each form node names its own controller element. A video confirms that an author can change the controller of a component in its configuration. [VID 0e8Xkr5okbM 31:18]

`disabledEventTargetIds` matches a rule in the documents: "A preset's event mappings are read-only but can be set to **Disabled**." [DOC] Test B1-10 confirms the link. [TEST] A click on the circle-slash icon of a preset event wrote the target id into the key: `"disabledEventTargetIds":["c3e3e028ad529fed7925788722f1cc7c"]`. Nothing else changed.

The node does not copy the property values of the preset. The values stay in the preset record. That is why an upgrade of the preset changes every page that uses it. [VID QjHOqdHRybk 57:10] Where the node stores an override of one property is covered in chapter 4. Test B1-10: the override is one more key in `propertyValues` of the node, next to `preset` (section 8.5.10). [TEST]

### 8.5.5 `sys_ux_controller_preset`, field by field

A controller preset configures a controller instead of a component.

| Field | Type | What it holds | Help text or example [PDI] |
|---|---|---|---|
| `sys_ux_controller_preset.name` | translated_field, mandatory | Name. | `Form controller preset` |
| `sys_ux_controller_preset.description` | translated_text | Free text. | `Select this preset if used within Playbook Activity UI.` |
| `sys_ux_controller_preset.controller` | reference to `sys_ux_controller`, mandatory | The controller that the preset configures. | `029f04e053610110ac9bddeeff7b1294` (Form) |
| `sys_ux_controller_preset.properties` | json | Input name to typed value. | "JSON Object, specifying the Property Values this Preset applies to the Controller" |
| `sys_ux_controller_preset.event_handlers` | json | Handlers for the events that the controller fires. | "JSON Array, specifying the Event Handlers this Preset applies to the Controller's outbound Events" |
| `sys_ux_controller_preset.host_event_handlers` | json | Handlers for the page lifecycle events. | "JSON Object, specifying the Event Handlers this Preset applies to the Host Page's standard lifecycle Events, e.g. MACROPONENT_READY" |
| `sys_ux_controller_preset.connected_controller` | reference to `sys_ux_controller` | A second controller that the preset joins to the first. | `8b16a4a343b33110ac8ba40f5bb8f21c` (Playbook Activity UI Controller) |
| `sys_ux_controller_preset.connected_controller_event_handlers` | json | Handlers for the events of the connected controller. | "JSON Array, specifying the Event Handlers this Preset applies to the Connected Controller's outbound Events" |
| `sys_ux_controller_preset.require_explicit_event_mapping` | boolean, default `false` | See below. | "True if multiple controllers should be allowed into a page" |
| `sys_ux_controller_preset.required_translations` | json_translations, read-only | Text to translate. | `[ ]` |

The 13 rows on the instance: [PDI]

| `name` | `controller` | `connected_controller` | `require_explicit_event_mapping` | Scope |
|---|---|---|---|---|
| Form controller preset | Form | | true | `sn_now_record_form` |
| Playbook Form | Form | Playbook Activity UI Controller | true | `sn_playbook_exp` |
| Playbook List | List Controller | Playbook Activity UI Controller | false | `sn_playbook_exp` |
| Domain Separation | Playbook Custom Layout | Form | false | `sn_playbook_exp` |
| BA List Controller | List Controller | | false | `sn_ne_menu_editor` |
| Mobile Preset | List Controller | | false | `sn_now_list_common` |
| (CI) Properties UI Controller | Properties | Get Map Data | false | `sn_cmdb_ws` |
| COE Nodemap Controller | Unified Map | | false | `sn_cmdb_ws` |
| Get Map Data | Get Map Data | | false | `sn_cmdb_ws` |
| Map Search Filter UI Controller | Map Search Filter | Unified Map | false | `sn_cmdb_ws` |
| Map Search Filter UI Controller (bundle only) | Map Search Filter | Unified Map | false | `sn_cmdb_ws` |
| Timeline Controller | Unified Map Timeline | | false | `sn_cmdb_ws` |
| UM Sandbox 1 | Unified Map | | false | `sn_cmdb_ws` |

**The "Form controller preset".** Its `properties` field sets one input, `view`: [PDI]

```json
{
  "view": {
    "type": "CLIENT_TRANSFORM",
    "transform": {
      "operator": "IF",
      "operands": {
        "type": "LIST_CONTAINER",
        "container": [
          { "type": "CONTEXT_BINDING", "binding": { "address": ["sysparmView"], "category": "props" } },
          { "type": "CONTEXT_BINDING", "binding": { "address": ["sysparmView"], "category": "props" } },
          { "type": "CONTEXT_BINDING", "binding": { "address": ["view"], "category": "app" } }
        ]
      }
    }
  }
}
```

The formula reads: if the page property `sysparmView` has a value, use it. Otherwise use the UX page property `view` of the experience.

Its `event_handlers` field has 8 mappings. The first one sends the controller event `sn_now_record_form.CTRL_RECORD#DOMAIN_PROPS_UPDATED` to the page event `sn_uxf.MACROPONENT_DOMAIN_UPDATE_REQUESTED`. The mapping has a key that page mappings do not show elsewhere in our notes: `"stopPropagation": true`. [PDI]

The Standard record page applies this preset. Its controller data element has `"preset": {"id": "c22a5b134fb2351043475c11b1ce0ba8"}`. [PDI] The documents say the same: the Form Controller has a **Preset** property with the value **Form controller preset**. [DOC]

**`require_explicit_event_mapping`.** The help text ties it to pages with several controllers. Two presets set it to true, both for the Form controller. [PDI] The Form controller has an input with the same name, `requireExplicitEventMapping`. [PDI] The preset "Record form" reads it in its hide condition: `["inputs", "requireExplicitEventMapping"]`. [PDI] The exact run-time effect is not documented. A fair reading is this. With the flag on, the page must map controller events by itself. Then two forms do not both drive the app shell. [UNSURE]

**The "BA List Controller" preset.** Its `properties` begins with a literal and a context binding: `{"actionConfigId": {"type": "JSON_LITERAL", "value": "8ee90942ffc5b2502fdcffffffffff84"}, "appId": {"type": "CONTEXT_BINDING", "binding": {"address": ["appId"], "category": "app"}}, ...}`. Its `event_handlers` maps `sn_now_list_common.LIST_CTRL#ADD_NOTIFICATIONS_REQUESTED` to targets. [PDI]

### 8.5.6 Client scripts that belong to a preset

A preset can own client scripts. `sys_ux_client_script` has three fields for this. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_client_script.target` | choice, default `macroponent` | `macroponent` = Macroponent, `preset` = Preset, `controller_preset` = Controller Preset. Help text: "Whether the client script target is a Macroponent or a Preset". |
| `sys_ux_client_script.preset` | reference to `sys_ux_component_preset` | The component preset that owns the script. |
| `sys_ux_client_script.controller_preset` | reference to `sys_ux_controller_preset` | The controller preset that owns the script. |

A sample row has `preset` = `a41afa67e42b9d30cff2bc8170b6eb5c` (Playbook Dropdown) and `target` = Preset. [PDI] In the 224 client scripts of the Share projects, both fields are always empty. [SHARE] The 12 client scripts of the exported "Cafeteria Management" application are the same. All have `target` = `macroponent`. All came with a template copy. [GH]

A script transform inside a mapping can also name a controller. The object has the keys `apiVersion`, `controllerElementId`, `inlineScript`, `scriptSysId` and `target`. [SHARE]

### 8.5.7 Presets in the builder

![The configuration panel of a Heading component. The box at the top reads "You can enable a preset" with a Browse button](../images/05-component-configure-panel.jpg)

The figure shows a Heading on the home page of Service Operations Workspace. The box above the Configure tab reads "You can enable a preset". The line under it reads "Presets let you apply predefined settings". A Browse button sits on the right. [PDI] In the figure the page is open in another application scope, and the Browse button is grey.

The preset area sits at the top of the component configuration panel. [VID QjHOqdHRybk 57:10]

**When you add a component.**

- UI Builder offers a preset each time you add a preset-enabled component. [VID Y8gfGxmj-zM 8:07]
- The panel offers the preset or manual configuration. For a Form you choose "Record form", give a table name and a sys_id, and click "Use". [VID 42ZmioVMfzA 32:30]
- If the page has no controller, the preset adds one. The Heading preset **Record Title** added a form controller and walked through its setup. [VID QjHOqdHRybk 58:00] An early build asked: "do you want to add a controller". [VID ZWvozg3cmHw 6:45]
- If the page already has a matching controller, the component configures itself. The Action bar did so. [VID QjHOqdHRybk 58:48] [VID UdicyG8LdyY 41:46]
- A notice follows: "this component is using a preset, we went ahead and applied it automatically". [VID 1Hcr4odti6A 16:34] Another wording: "Did you know this component is using a preset?". [VID EkVXnbJxhko 2:38] The author closes it with "Got it". [VID RAT6Awh6QDY 9:21]
- The prompt did not appear inside a modal. [VID y03GPgfuNJA 24:34]
- The record presets need the record page parameters. Use a page from the Blank record or Standard record template. [VID y03GPgfuNJA 30:25]
- Older editors offered "using a controller" first when an author opened the Events tab of a button. [VID 5c1Jn3ZhxgI 24:08]
- Applying a preset to a configured Form warns that manual configuration "will be clobbered or erased". [VID G4k0SThJZl8 1:35]

**In the toolbox.** With a controller on the page, the component picker highlights the preset-enabled components that work with it. [VID RAT6Awh6QDY 11:38] One video gives colours. Green marks a preset-enabled component that fits a controller on the page. Yellow marks a bundle that also adds a controller and the page parameters. [VID G4k0SThJZl8 3:13]

**In the picker.** The Washington preset picker has None at the top and a search box. A filter limits the list to presets that match a controller on the page. [VID ZH2_iP08dk0 43:29]

![The picker "Select a preset" with the search box, the Application scope filter and the Controller filter. No "None" entry shows here.](../images/req-ch08-05.jpg)

**After the preset is on.**

- Properties arrive bound and read-only. [VID FSf0qUo4qPQ 15:12] Locked properties show their source. Click "Form controller" to open it. [VID G4k0SThJZl8 3:13]
- Preset values show as paths. The lock icon switches one property to an override. Then "you assume ownership of the component configuration and maintenance". [DOC]
- An override is for one property. Hover the property and click override. The value can be static, bound or scripted. The other properties stay under the preset. The override survives family upgrades. [VID QjHOqdHRybk 59:39]
- **Reset component** restores the preset. **Remove current preset** removes it. [DOC] Test B1-10: UI Builder 30.1.12 has no **Reset component** button. [TEST] The reset is for one property: the wand icon "Reapply preset value". The field toolbar has three icons: wand (preset value), pencil (static value) and data (bind data). The test saw the pencil icon, not a lock icon.
- Removing the preset loses upgrades and bindings. [VID QjHOqdHRybk 60:32]
- A preset can silently block your own binding until you remove the preset. [VID 0e8Xkr5okbM 46:54]
- A preset can bind to values that do not exist in the current place. Examples are a Playbook component on a record tab and a component inside a popover. Then remove the preset or replace its bindings. [VID nJF6zyjL0M0 18:00] [VID PdfKkQXckoU 43:30]

![The component "list Related" with a preset applied. A strip names the preset and the controller "Form Controller". The properties show as bound values.](../images/req-ch08-04.jpg)

Presets are optional. One developer says "I never use them". [VID m8g-rq7ycQs 15:45] Choose None to configure by hand. [VID RAT6Awh6QDY 10:34]

Roles: the documents require `admin` to select, override or reset a component preset and to disable preset event mappings. They require `ui_builder_admin` to create a custom preset. [DOC]

The Horizon Design System site adds upgrade statements about presets. [DOC] ([Horizon, Record list](https://horizon.servicenow.com/workspace/components/record-list?release=brazil)) About 30 component pages carry the same paragraph. It says that a preset sets properties and event handlers, and that one preset applies to one component instance. It says that a choice of a preset adds the needed controller to the page. It also says: "Preset values won't upgrade with updates". For the record list header and the presentational list, a value that the customer overrode is not updated at upgrade. Our upgrade test confirms one of them: the choice of a preset added the controller to the page data. [TEST] It also read the storage: the page holds a reference to the preset and only the overridden value (section 8.5.4). A second upgrade test updated the app that owns the presets (test UPGRADE-TEST2). [TEST]

- The update of CMDB Workspace (`sn_cmdb_ws` 9.3.2 to 9.7.1) changed `sys_ux_component_preset.properties` on 6 shipped rows. It deleted 1 preset row.
- The pages that use these presets store only `preset.id` for the changed values.
- UI Builder showed the new preset value on a page whose own row did not change. One example: the property "Table" of the preset "Work notes activity stream" went from a literal to a data binding.
- Overridden values stayed in the page.
- A preset row that the customer changed is skipped like any other record.

So presets DO follow an update, for every value that the customer did not override. That is the fact for UI Builder 30.1.12 in this monograph. [TEST] The test has two limits. It read the records and UI Builder, and it did not open the pages at run time. No page overrode a value that the vendor changed. [UNSURE]
The Horizon sentence "Preset values won't upgrade with updates" is a [DOC] statement. It may mean the overridden values, which is what Horizon's next sentence says. That reading is ours. [UNSURE] Chapter 16, sections 16.9.1, 16.9.14 and 16.9.15, have the detail.

### 8.5.8 Bundles add components, a controller and presets in one step

A bundle is a toolbox entry that adds several parts at once.

- The "Form bundle" adds several components plus the Form controller. It asks to add the URL parameters of the controller to the page (table, sysId). It adds overlays too: a modal container and a popover. [VID 1Hcr4odti6A 11:32] One demo put a Form bundle inside a modal. The author typed a fixed Table and bound `sysId` to `@state.activeEventId`. [VID cGrj_NuyAX0 43:57]
- "Record list" is a bundle of separate components. All are bound to a List controller that arrives with them. The list itself is a **presentational list** that no longer fetches data. You can unbind a part or put components between the parts. [VID OwlxigbrcMU 42:22]

The page records the bundle in `sys_ux_macroponent.bundles`: `[{"definitionId": "69785d8f4725211030576848946d43e3", "instanceId": "recordlist_1", "name": "Record List 1", "useByReference": false}]`. [SHARE] UI Builder 30.1.12 writes `instanceId` as a page counter, `"_1"` or `"_2"` (test B1-10, section 8.5.10). [TEST] Each member carries a link back.

| Where | Key | Example [SHARE] |
|---|---|---|
| Composition node | `bundleLink` | `{"bundleInstanceId": "recordlist_1", "elementType": "root", "originalElementId": "list_bundle"}` |
| Controller data element | `bundleLinks` | `[{"bundleInstanceId": "recordlist_1", "elementType": "controller", "originalElementId": "list_controller"}]` |
| Event target | `bundleLinks` | `[{"bundleInstanceId": "recordlist_1", "elementType": "eventMappingTarget"}]` |

The bundle definition is a macroponent. The sys_id `69785d8f4725211030576848946d43e3` is the `sys_ux_macroponent` row "Record List", with `category` = `bundle`, in the scope `sn_now_list_common`. [PDI] `sys_ux_macroponent.category` has the choices `bundle` and `modeless_dialog_bundle`. The instance has 11 macroponents with `category` = `bundle`. [PDI]

`sys_uib_bundle_extension` (Bundle Extension) extends `sys_metadata`. It has no rows on the instance. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_uib_bundle_extension.bundle` | reference to `sys_ux_macroponent` | The bundle macroponent that the row changes. |
| `sys_uib_bundle_extension.description` | translated_text, mandatory | Free text. |
| `sys_uib_bundle_extension.modifications` | json | The changes to the bundle. No sample exists. [UNSURE] |

The table name and the field names suggest a way to change a shipped bundle without a copy. No source describes it. [UNSURE]

### 8.5.9 Custom presets

**Create > Preset** asks for a Name, a Component, a Controller and a Description. Then you enter controller test values, configure properties, drag controller data to fields and add events. [DOC] The Presets tab of the home page comes from the scope `sn_preset_builder`. [PDI]

The form fields map to `sys_ux_component_preset.name`, `.component`, `.controller` and `.description`. The property work fills `.properties`. The event work fills `.event_handlers`.

A community repository shows a finished custom preset. It binds the stock Form component (`cdf8d604a3fda59e69ccd6dd407263d6`) to a custom controller: [GH]

```
component  = cdf8d604a3fda59e69ccd6dd407263d6 (Form)
controller = bc6738a18753d110e942a9773cbb3583 (NextForm)
properties = { "sections": { "type": "DATA_OUTPUT_BINDING", "binding": { "address": [ "currentSections" ] } },
               "fields":   { "type": "DATA_OUTPUT_BINDING", "binding": { "address": [ "fields" ] } },
               "table":    { "type": "JSON_LITERAL", "value": null } }
event_handlers = [ { "sourceEventApiName": "sn_now_record_form.NOW_RECORD_FORM_SECTION_COLUMN_LAYOUT#SET_VALUE",
    "targets": [ { "operation": { "dataBrokerId": "bc6738a18753d110e942a9773cbb3583",
                                  "operationName": "CTRL_NEXTFORM#SET_VALUE" } } ] } ]
```

### 8.5.10 What the builder writes for presets and bundles (test B1-10)

Test B1-10 ran on UI Builder 30.1.12 on 2026-11-28. [TEST] The tester did 8 steps on one page and read the `sys_ux_macroponent` row after each Save. The test shows what the builder writes. It did not check the runtime.

**The `bundles` entry.** Adding the Form bundle wrote this to `sys_ux_macroponent.bundles`:

```json
[{"definitionId":"d6c0f4f531825510f8773d3775164e01","instanceId":"_1",
  "name":"Form 1","useByReference":false}]
```

The entry has four keys. `definitionId` is a `sys_ux_macroponent` row with `category` = `bundle`. Here it is "Form Record Page". `instanceId` is a counter for the page. The Record list bundle came second and got `"_2"` and the name "Record list 1". The older samples of section 8.5.8 have `instanceId` values such as `"recordlist_1"`.

**`bundleLink` and `bundleLinks`.** The Form bundle wrote 7 nodes. Each node has the key `bundleLink`:

```json
{"bundleInstanceId":"_1","elementType":"root","originalElementId":"form_default"}
```

`elementType` is `root` or `member`. The Form bundle has two roots, `form_default` and `domain_form_layout`. `originalElementId` keeps the id from the bundle definition. One member has the `elementId` `modalcontainerviewport` and the `originalElementId` `modalContainerViewport`. The controller `record` in `data` has `bundleLinks` = `[{"bundleInstanceId":"_1","elementType":"controller","originalElementId":"record"}]`. Each target of its 5 event mappings has `bundleLinks` = `[{"bundleInstanceId":"_1","elementType":"eventMappingTarget"}]`.

The Form bundle also changed the page and the route. `props` got 11 entries. `sys_ux_app_route.fields` became `table,sysId`, and `sys_ux_app_route.optional_parameters` got the other 9. The builder wrote the test values `{"table":"task","sysId":"<a record>"}` to `sys_uib_screen_test_values`. The Record list bundle changed neither `props` nor the route.

**The `preset` object.** 6 of the 7 Form nodes have a preset:

```json
{"controllerElementId":"record","id":"<sys_ux_component_preset sys_id>","disabledEventTargetIds":[]}
```

The key `disabledEventTargetIds` is on three nodes only: `form_default`, `domain_form_layout` and `modalcontainerviewport`. The popover and its two preset children have the two-key form.

**What each editor action writes.**

| Editor action | What the Save wrote |
|---|---|
| Override a preset property: hover the field, click the pencil icon, type a value | One more key in `propertyValues` of the node. `preset` does not change. The node key `overrides` is not used. The test typed `[]`, and the builder wrote `"relatedLists":{"type":"JSON_LITERAL","value":"[]"}`, a string |
| Disable a preset event: **Events** tab, circle-slash icon | `preset.disabledEventTargetIds` = `["<target id>"]` |
| Reapply the preset value: hover the overridden field, click the wand icon | The key is removed from `propertyValues`. `disabledEventTargetIds` keeps its entry |
| **Remove current preset** (no confirm dialog) | `preset` = `null`. Every property that the preset supplied becomes a `JSON_LITERAL` key in `propertyValues`. The Form node went from 10 keys to 36 keys |
| **Remove current preset** on one bundle member (Pagination control) | Only that node: `preset` = `null` and 20 literal `propertyValues`. `bundleLink` stays |
| Delete one bundle member | The node and its layout item are removed. `bundles` does not change |

Four rules follow.

- An override is a `propertyValues` key. To read the full state of a preset node, join `sys_ux_component_preset.properties` with the keys of the node.
- The reset is per property. The 30.1.12 editor has no "Reset component" button.
- Removing a preset writes all properties as literals. The values are the sample values that the stage showed, such as "Example Section". The `disabledEventTargetIds` entry is lost with the preset. `bundleLink` stays, `bundles` stays, and the controller stays in `data`.
- The editor has no unbind action. The bundle panel has "View bundle content (N)" with one button, "Delete all bundle content". The tree menu of a member has Add before, Add after, Duplicate, Rename and Delete. A video speaks of unbinding a part; in the editor that is **Remove current preset** on the member.

The delete of a member shows a warning: "Pagination control is part of a bundle. Deleting it might break the functionality of the other components within the bundle."

Not tested: enabling the event again, "Use preset" after a removal, and what the target id `c3e3e028ad529fed7925788722f1cc7c` points to. No `sys_metadata` row has that sys_id.

## 8.6 The Standard record page: how the template, the controller and the presets fit

The Standard record page (SRP) is the most complete example. It is the record page template that most workspaces now use. [VID fDQNly4iVg0 1:41] [VID sOQzachwvCc 24:19] It uses the Form controller "instead of the older GF data resource". [VID sOQzachwvCc 24:19]

The link between the page and its controller is fully declarative. No client script on the page wires the form. Four record types carry the link. [PDI]

| Step | Record and field | Value |
|---|---|---|
| 1 | `sys_uib_template.macroponent` | `cb098aac5b9e0110d78e9e7fb681c728` (Standard record page) |
| 2 | `sys_uib_template.required_properties` | `table`, `sysId` become URL fields of the route |
| 3 | `sys_ux_macroponent.props` of the page | `table` and `sysId` (mandatory), plus `query`, `extraParams`, `views`, `selectedTab`, `screen`, `activityLogs`, `fields`, `userPrefs` |
| 4 | `sys_ux_macroponent.data[0]` of the page | A `CONTROLLER` element, `elementId` = `record`, `definition.id` = the Form controller |
| 5 | `data[0].inputValues` | `inputTable` and `inputSysId` bound to the page properties `table` and `sysId` |
| 6 | `data[0].preset.id` | The controller preset "Form controller preset" |
| 7 | `composition[].preset` on each component | `id` = a component preset, `controllerElementId` = `record` |
| 8 | `sys_ux_component_preset.properties` | Bindings that start at a controller output |
| 9 | `sys_ux_component_preset.event_handlers` | `DATABROKER_OP` targets on controller operations |
| 10 | `composition[].extensionPoints` on the modal viewport | The page collection "Record page modals", `controllerElementId` = `record` |

The page macroponent has `sys_policy` = `read` and `extends` = Page Template. Its `data` array has two elements only: the Form controller and one `GRAPHQL` resource for agent assist. [PDI] Compare that with the "more than 20" items before controllers. [VID QjHOqdHRybk 50:29]

The composition, with the preset on each node: [PDI]

| `elementId` | Label | Preset `name` |
|---|---|---|
| `modalContainerViewport` | Modal Container (Viewport) | Record viewport modal (`b76d5b8043432110379ea5dccbb8f297`) |
| `reference_info_popover` | Reference Info Popover | Record reference info click popover (`79ebea45f4861cca5a2606fb0217d3a6`) |
| `open_record_button` | Open Record Button | Record popover open record button (`2c9b775ba59d59482acacfd67c793517`) |
| `display_only_record_form` | Display Only Form | Record popover display only form (`d47e3591999fa213338037c11623e30f`) |
| `resizable_panes` | Resizable panes | Standard record page resizable panes (`e8db8b59f978c9e9329d1140af585dc7`) |
| `record_page_tabs` | Main Tab | Record page main tabset (`abc439a2c9c33b26a86ce612d541a42f`) |
| `details_resizable_panes` | Details resizable panes | Record resizable panes (`3ddc688e42bc07eff5a0984d93e1cbb0`) |
| `form` | Form | Record form (`187b98f917f400e17ab765dee8b4fb04`) |
| `stackable_side_by_side_panel` | Stackable Side By Side Panel | Record stackable side by side panel for activity stream combo (`9fe92d17e05fdb497036d3cb62d277fa`) |
| `activity_stream_compose` | Activity Stream Compose | Record compose for activity stream combo (`2d14943d858c1db31f4aaeb0f8f6a938`) |
| `activity_stream` | Activity Stream | Record activity stream for activity stream combo (`9cac0b2562f3b3bdd2039e0becc94f69`) |
| a `REPEATER` node | RelatedList | Record related list repeater (`8bbec89bce311554517350ae545d6a9b`) |
| `list_related` | list Related | Record related list repeated item (`4e106040332f87d1ac089faa2f01a491`) |
| `record_history_related_list` | Record History Related List | Record history (`a93554759c571d193bbe0083f3e1dd8d`) |
| `viewport_gph` | Tab sidebar | Record page sidebar tabset (`abcdd4a6c98b3d26c14c3a1bd54ea42e`) |
| `agent_assist` | Agent Assist tab item | Record agent assist (`87d83e39b38eae90b654532b737b2dc9`) |
| `attachment` | Attachment tab item | Record attachments (`91616e506c60c163a00d1ac6f5568746`) |
| `form_templates` | Form Template tab item | Record form template (`7288829a5f3eac46f3ba9b509e985f1e`) |
| `agent_assist_email_template` | Agent assist email template | Record agent assist with email templates (`bdc511a2c9c76b264867e612354cae24`) |
| `top_container`, `ribbon_container`, `warning_messages_container` | Containers | Standard record page container (`9aeb8ba90de3e59686276ced85f01329`), the same preset on all three |
| `header_image` | Header image | Record header image (`fb915bf1bad80b3097b5b2c76b35b215`) |
| `primary_field` | Primary field | Record title (`e61aa04af8f8f7b18abc73e3f61ab4e8`) |
| `record_tags` | Record tags | Record tags (`bb47e4096486f87229798213f0f2dd25`) |
| `subheading` | Subheading | Record subheading (`9586ab8504f82b150ece43f8152c4f25`) |
| `secondary_items` | Secondary items | Record secondary values (`06f0936926a6997bd5b952e61fea9290`) |
| `ui_action_bar` | Action bar | Record actions (`2def2c8299bd8376a39d3adfdb576b66`) |
| `form_record_presence` | Form record presence | Record presence (`9b4d683a06ba0776ae4fb859635deaa9`) |
| `ribbon` | Ribbon | Record ribbon (`1ec6e4584e27cec152a3aa1458d32ad3`) |
| `record_not_found` | Record not found | Record page not found message (`abceeaa72dc8c1f3b48eb274e3f6cab4`) |
| `security_constraints` | Security constraints | Record page security message (`abde2a176dbec6a2c889b214adf6c1ba`) |
| `domain_form_layout` | Domain Form Layout | Record domain form layout (`83581462835c111ce7b6f31b42c23b26`) |

Every preset names `controllerElementId` = `record`. [PDI] We matched each sys_id to its `sys_ux_component_preset.name`.

A tool that reads this composition must walk two places. A parent node on this page often has no `composition` key. Its children sit in `overrides`: `{"composition": [...], "layout": ...}`. Each child names its place in the key `slot`, for example `left`, `right`, `content`, `details` or `relatedLists`. [GH] A reader that follows only the top level finds 8 nodes on an exported copy of this page. The full walk finds 46. [GH] Chapter 4 covers the `overrides` key.

A few nodes have no preset: `confirm_modal`, the plain containers `header_title_row` and `top_right_container`, the tab content containers and `form_ai_record_indicator_1`. [PDI]

The two Tabs nodes are viewports. `record_page_tabs` ("Main Tab") has three items: Details (`local`, order 0), RelatedList (`template`, order 100) and Record History (`local`, order 300). `viewport_gph` ("Tab sidebar") has local items for Agent assist, Attachment, Template and Email template. [PDI] The plain template has no `extension_point` items in its tabs. A workspace team adds those, as the SOW page shows in 8.3.5.

How to recognise an SRP in the content tree: it has a "Form controller" data resource, a "Main tab" Tabs component and a "Tab sidebar". [VID I7Sxdtd55jA 1:30] The sidebar is "just another tab component", and not the older Contextual sidebar component. [VID ZWvozg3cmHw 7:33] [VID RAT6Awh6QDY 12:48]

The older record page ("Record SNC") differs. It has little in the content tree. Much sits inside one "Record page tabs" component. The form has a long list of properties set by hand. It has a Glide Form data resource. [VID ZWvozg3cmHw 5:58] The Share projects hold five pages with that data resource: a `CLIENT_STATE` element with the id `dc6e87a5232200100e4bc50947bf654b`. [SHARE]

Adoption took time. Product teams move to the SRP on their own schedule. A workspace created earlier keeps its old record page until its team changes it. [VID UIpIx6n_uyg 26:56] App Engine Studio in Tokyo still created the older record page. [VID UdicyG8LdyY 40:40]

Service Operations Workspace received its page "SRP Record" in a November store release, next to the older "Record SNC". The speaker was not sure of the version numbers. [VID RAT6Awh6QDY 18:10] [VID ZWvozg3cmHw 11:39]

Two limits to know: the SRP shows no activity stream unless the activity formatter is on the form. Work notes and comments must be form fields. [VID FSf0qUo4qPQ 12:39]

An author can add a tab to an SRP inside UI Builder. Select the main Tabs component and add a tab with an empty container. Type a label and click Create. Move the tab to the position that you want. Then add components to the container. [VID nJF6zyjL0M0 17:20] [VID FSf0qUo4qPQ 14:21] This needs a page variant that the author owns. A page collection does not (see 8.3.8). An older method edited `sys_ux_screen` records and JSON by hand. It no longer works on the Utah SRP. [VID nJF6zyjL0M0 16:00]

## 8.7 The Create menu and the builders

### 8.7.1 What the home page offers

The UI Builder home page has a tab bar and a Create button. The figure in 8.3.10 shows both. The tabs on the instance are Home, Recents, Experiences, Components, Page collections, Controllers, Presets and UI interactions. The figure shows the first seven and a "More" menu. The route list in 8.3.10 gives the eighth. [PDI]

Video sources list fewer tabs, because they show older versions: Experiences, Page collections, Controllers, Presets. [VID sYM2By6l5yw 2:26] [VID NXf4ynzcjXU 4:56]

The Create menu, by source:

| Menu item | Source that shows or names it | Builder scope [PDI] |
|---|---|---|
| Experience | **Create > Experience** [DOC] [VID NXf4ynzcjXU 4:56] | `sn_ui_builder` |
| Page collection | [VID sYM2By6l5yw 2:26] [VID XnWAgdbmD6U 14:12] | `sn_ui_builder` |
| Controller | **Create > Controller** [DOC] [VID sYM2By6l5yw 2:26] [VID NXf4ynzcjXU 4:56] | `sn_cntrl_builder` |
| Preset | **Create > Preset** [DOC] [VID sYM2By6l5yw 2:26] [VID NXf4ynzcjXU 4:56] | `sn_preset_builder` |
| Component | The home page has a Components tab. [PDI] The Create menu on dev435256 shows this item. [PDI] | `sn_cmpnt_builder` |
| UI interaction | The home page has a UI interactions tab. [DOC] [PDI] The documents name a platform menu item "Create new". [DOC] The Create menu on dev435256 shows this item. [PDI] | `sn_interaction_bui` |

![The Create menu of the UI Builder home page. It holds Experience, Component, Page collection, Controller, Preset and UI interaction.](../images/req-ch08-01.jpg)

### 8.7.2 What each item writes

| Item | Records that result | Evidence for the record set |
|---|---|---|
| Experience | `sys_ux_page_registry`, `sys_ux_app_config`, then routes and screens for each page. Chapter 3 gives the full set. | [PDI] |
| Page collection | `sys_ux_extension_point`. For each page: `sys_ux_app_route` with `extension_point`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_macroponent` with `category` = `sub_page`. | [PDI], read from shipped rows |
| Controller | `sys_ux_controller` and a `sys_ux_macroponent` with `category` = `controller`. Plus `sys_ux_event` rows, client scripts and data brokers that the author adds. | [PDI] [GH] |
| Preset | `sys_ux_component_preset`. Plus `sys_ux_client_script` rows with `target` = `preset` if the author adds scripts. | [PDI] [GH] |
| Component | A `sys_ux_macroponent` with `category` = `component`. Chapter 7 and chapter 12 cover components. | [GH] |
| UI interaction | `sys_ui_interaction`. See 8.8. | [PDI] |

The rows above come from reading shipped records. Sweep T2 then created four of the items through the builder of UI Builder 30.1.12 (tests UIBS-16 and UIBS-25). [TEST] The UI interaction was not created.

| Create > | Rows at Create | Detail |
|---|---|---|
| Page collection | 1 row: `sys_ux_extension_point` | Section 8.3.7 |
| Controller | 3 rows: `sys_ux_controller` (`name`, `controller_macroponent`, `controller_config_guidance` `{}`); `sys_ux_macroponent` (`category` `controller`, `extends` empty); `sys_uib_screen_test_values` (`macroponent` set, `screen` empty, `{"mcpTestValues":{},"dataTestValues":{}}`) | The editor is `/now/builder/ui/controller/<sys_ux_controller sys_id>`. It has the tabs Inputs, Outputs and Events. An input property goes to `sys_ux_macroponent.props`. An output mapping goes to `sys_ux_macroponent.output_prop_mapping`, for example `{"newOutputPropMapping1":null}`. |
| Preset | 1 row: `sys_ux_component_preset` (`name`, `component`, `controller`, `is_repeater` false, `is_repeated_element` false, `allow_extended_component` false, `required_translations` `[ ]`) | The editor is `/now/builder/ui/preset/<sys_id>`. No property was configured. |
| Component | 4 rows: `sys_ux_macroponent` (`category` `component`, two shipped `dispatched_events`, `disable_auto_reflow` true, layout `version` 3.1.0); `sys_uib_toolbox_component` (`icon` `Puzzle`, `internal_component` false, `external_configuration_sources` with an "Edit component" URL); `sn_ui_builder_props_config` (`target_table` `sys_ux_macroponent`, `target` = the macroponent); `sys_uib_screen_test_values` | The editor is `/now/builder/ui/component/<sys_ux_macroponent sys_id>`. The new component shows in the toolbox of every page. |

The first Save of a new controller also writes `composition` `[]`, `data` `[]`, `layout` (flex, `version` 3.0.0), `bundles` `[]`, `state_properties` `[]` and `internal_event_mappings` `{}`. The Settings view of a controller has a field "Input Property Defaults" that showed `{"propMapping":{}}`. It was not changed, so its field is not proven. [UNSURE] Not tested: App Engine Studio workspace and portal, Workspace Builder, a script on a preset.

### 8.7.3 Component Builder

Component Builder creates reusable components inside UI Builder, with no command line tool. [VID NVLiXXY1BDc 29:50] It started as early access behind a system property. The speaker did not say the name of the property. The speaker expected general access in "Zurich patch one of UIB", a store update. [VID NVLiXXY1BDc 29:50] After you enable it, a "Components" tab appears on the home page. [VID NVLiXXY1BDc 32:25] The instance has that tab. [PDI]

To edit a component, open it and choose "Edit in original scope". The editor works like the page editor. The component shows "example data" for its properties. After Save, use the clear-cache option in the header and reload. [VID NVLiXXY1BDc 33:20]

Editing a page collection from a page shows the title "Component Builder" in the title bar. [VID Q2WfNusHfm4 1:10]

A practitioner's blog reports a change in the records of the component builder. [COMM] ([blog](https://myuibcorner.com/2026/02/12/ui-builder-dock-for-servicenow-v1-0-17/)) Until early 2026, a component made there had a wrapper row in the table `sys_cb_metadata`. The editor URL held the sys_id of that row. By February 2026 the wrapper was gone, and the URL now holds the `sys_ux_macroponent` sys_id. A tool of the author that looked for the wrapper broke. Test UIBW-17 confirmed the report on dev435256. [TEST] The table `sys_cb_metadata` exists (label "Component Builder Metadata", scope `sn_cmpnt_builder`, extends `sys_metadata`). Its own columns are `macroponent`, `component`, `preview_image` and `usage_guidelines`. It has 25 rows, all shipped rows of store scopes. The newest is from 2025-09-02. A component made on 2026-11-28 with Create > Component got no `sys_cb_metadata` row. It got a `sys_uib_toolbox_component` row. The editor URL holds the `sys_ux_macroponent` sys_id. The new macroponent has `category` = `component` and an empty `root_component`. The blog also says that a macroponent with a root component is a code component and one without is a UI Builder component. This fits the one new row. It was not checked against all rows. [UNSURE]

An engineering pattern goes with it. Split a page into many small components, so a customer owns only the piece that they change. Keep the page nearly empty. Expose page-level events for navigation. [VID NVLiXXY1BDc 28:10]

### 8.7.4 Helper tables of the builders

UI Builder keeps some of its own settings in small tables. Most of them belong to the toolbox and the configuration panel. Chapter 7 covers those in section 7.2. This section gives the list, so that a reader of this chapter knows the names. All counts are [PDI].

| Table | Label | Rows | What it holds | Where to read more |
|---|---|---|---|---|
| `sys_uib_template`, `sys_uib_template_category`, `sys_uib_template_type` | Builder Template and its lists | 24, 8, 4 | The template gallery. | 8.2 |
| `sys_uib_screen_test_values` | UIB Test Values | 706 | Editor test values for a screen. | 8.2.5 |
| `sys_uib_hook` | UI Builder Hook | 1 | A message that UI Builder ties to one record. | 8.2.9 |
| `sys_uib_bundle_extension` | Bundle Extension | 0 | Changes to a bundle macroponent. | 8.5.8 |
| `sys_uib_config_component` | Custom Configuration Input | 14 | A macroponent that UI Builder uses as the editor of a property. | Below, and chapter 7 |
| `sys_ux_interface` | UX Interface | 18 | A JSON Schema that a component property can implement. | Below, and chapter 7 |
| `sys_ux_type` | UX Type | 4 | A JSON Schema for a property type, such as "Chrome Header Schema". | Chapter 7 |
| `sys_uib_toolbox_group` | Builder Component Group | 1 | A group of toolbox components with one base macroponent. | Chapter 7 |
| `sys_uib_search_facet`, `sys_uib_search_facet_item`, `sys_uib_search_facet_item_m2m_element` | UI Builder Search Facet and its items | 1, 14, 15 | Category tags for the search panel of UI Builder. | Chapter 7 |
| `sys_ux_layout_bounds` | UX Layout Bounds | 0 | Layout bounds that the platform collects for one macroponent. | Chapter 7 |

JSON Schema is a standard format that describes the shape of a JSON value.

Two of these tables explain a part of the builders in this chapter. `sys_uib_config_component` decides which input the configuration panel shows for a property. [PDI]

| Field | Type | What it holds | Example [PDI] |
|---|---|---|---|
| `sys_uib_config_component.name` | string, mandatory | Name. | `Modal Open/Close Event Interface` |
| `sys_uib_config_component.description` | string | Free text. | `Interface component for selecting a modal for the open/close event` |
| `sys_uib_config_component.applicable_interface` | reference to `sys_ux_interface`, mandatory | The interface that a property must implement. Help text: "Component Properties implementing this Interface can be configured with this custom input". | `dc3b29281c302110f8770b525cf99f39` (Modal) |
| `sys_uib_config_component.config_macroponent` | reference to `sys_ux_macroponent`, mandatory | The macroponent that works as the input. Help text: "Custom input used for configuring Component Properties that match this Interface". | `4aedb436b105a32d70f57506dc9f1446` |
| `sys_uib_config_component.order` | integer, default `500` | Sort order. | `500` |
| `sys_uib_config_component.active` | boolean, default `true` | On or off. | `true` |

Five of the 14 rows belong to the scope `sn_uibtk_events_pa`. That scope is the events pane of the builder. [PDI] The sample row gives the modal picker of the handler "Open or close modal dialog" in 8.3.8. The link between the row and that handler is a stored value (read-only case UIBT-135). [PDI] The row "Modal Open/Close Event Interface" (`76fa25281c302110f8770b525cf99fc7`) has `applicable_interface` = `global.modal`. The event `MODAL_SELECTED` (`882eed4091382d3a41f1bb3f382ae089`, label "Open or close modal dialog") names the same interface. Each of its `props` entries carries `"interfaceApiName":"global.modal"`. [PDI]

`sys_ux_interface` holds the other side. Its field `schema` has the help text "JSON Schema, describing the API for this Interface as properties that can be set and read externally. Must be a root object type." Its field `from_type` references `sys_ux_type`. [PDI] A macroponent lists the interfaces that it implements in `sys_ux_macroponent.interfaces`. The help text reads "Interfaces implemented by this macroponent". [PDI] No row fills that field (read-only case UIBT-135). [PDI] A query for `sys_ux_macroponent.interfaces` not empty gives 0 rows. So no controller and no preset fills it. The working link from a property to an interface is `interfaceApiName` inside `props` (section 7.2.12). [PDI]

## 8.8 UI interactions

### 8.8.1 What a UI interaction is

A UI interaction is a reusable flow of user interface steps and logic. A component event, a page event or a declarative action starts it. [DOC] A declarative action is a configured button or menu item on a form or a list. Chapter 10 covers it.

A video presents UI interactions as a new construct of the Australia release, beside declarative actions and UI actions. [VID t24x-oH_-j0 38:34] Authors build them in the "UI interaction builder within UI Builder". [VID OJsgx_6z1oU 26:20]

On dev435256 the UI interaction builder opens, but its canvas stays empty. [PDI] No interaction showed a step diagram or a toolbox. [PDI]

We tested three interactions as `admin`. [PDI] "Assign to me" has the type List. "DEMO Create new record" has the type Generic and is in a read-only scope. "UIBM test interaction" is a new empty row of the type Generic. We opened each one by the URL `/now/builder/ui/interaction/<sys_id>`. We also opened them from the UI Builder home page: More > UI interactions. We waited more than 60 seconds each time. [PDI]

The builder never creates its canvas. [PDI] The page mounts the diagram host element `sn-db-go-diagram`. Its component id is `INTERACTION_DIAGRAM_BUILDER_COMPONENT`. The page also loads the GoJS library, version 3.0.20. But the page has 0 canvas elements. The code renders the diagram container only when two values are true: the state `customShapesLoaded` and the property `canvasReady`. [PDI]

The console error is not the cause. [PDI] The error is `TypeError: Cannot read properties of undefined (reading 'allRecordsSelected')`. It shows only for interactions of the type List. The "Test values" code reads `actionBarProps.daModel` there, and that value is undefined. Generic interactions log no error, and their canvas is empty too. [PDI]

Only one network call fails. It is `/api/sn_uibtk_api/buildertoolkit/ai/nap_enabled`, with HTTP 400. [PDI]

Every UI Builder page on dev435256 shows this banner: "Update to the latest version of UI Builder in the ServiceNow Store to see new features." [PDI] So an outdated UI Builder store app looked like a likely cause. At that time the installed UI Builder (`sn_ui_builder`) was version 30.0.31, and the Store offered 30.1.12. [PDI] The toolkit apps (`sn_uibtk*`) were at 30.0.20, and the Store offered 30.1.3. [PDI]

The old version is not the cause. We updated the store apps on 2026-11-27. One call, `POST /api/sn_cicd/app/batch/install`, installed 63 packages. UI Builder went to 30.1.12. The 61 toolkit apps went to 30.1.3. `sn_uibtk_site_map` went from 30.0.4 to 30.1.1. The result was "Successfully installed batch". [PDI] `sys_store_app.update_available` still showed true afterwards, so that flag was stale. [PDI] After the update we opened "Assign to me" again. The canvas of the UI interaction builder was still empty, with 0 canvas elements. [PDI] Four things are ruled out: the UI Builder version (30.0.31 or 30.1.12), the browser extension, the user and the entry point. [TEST]

**The cause is found.** A read-only diagnosis of 2026-11-28 read the client code of the builder. [PDI] The notes are in `notes/instance/interaction-builder-diagnosis-2026-11-28.md`.

- At start, the builder asks for one fixed Diagram Builder record. It is the `sn_diagram_builder_instance` row with the `sys_id` `9e5cf921436352109d3da2e285b8f22c`. [PDI]
- The id is fixed in the asset `@devsnc/sn-interaction-builder/index`. The code of the asset is in `sys_ux_lib_asset.content`. [PDI]
- The row is not on the instance. It was never installed, and nobody deleted it. [PDI]
- So the server answers `null`, the diagram gets no configuration, and the property `canvasReady` stays false. The view draws nothing while it is false. [PDI]
- The builder shows no error. The page loads, the toolbox data loads, and the canvas stays empty. [PDI]
- 11 more fixed ids of the builder code are missing too. So the whole Diagram Builder data set of the UI interaction builder is missing. [PDI]

So the UI interaction builder depends on Diagram Builder data: the instance row, its `sn_diagram_builder_configuration` row, node types and shape templates. [PDI]

These things are not the cause: the HTTP 400 on `nap_enabled`, the custom shapes, a property or plugin or licence check, the 8 "Skipped Error" rows of the UI Builder update, and an old UI Builder store app. [PDI] The missing data is not part of the UI Builder app. That is why the update to 30.1.12 did not help.

Four store apps of the chain are behind: `sn_interaction_bui` (30.0.3, latest 30.0.6), `sn_diagram_builder` (30.1.0, latest 31.0.1), `sn_ui_interaction` (30.0.5, latest 30.0.7) and `sn_ui_int_modals` (30.0.5, latest 30.0.7). [PDI]
The proposed fix was to update these four apps and then to repair them if the row was still missing. Chapter 10, section 10.5.6, has the full chain of evidence.

**The final state: update and repair did not fix it.** [PDI] The owner agreed, and both steps ran on 2026-11-28. The notes are in `notes/instance/interaction-builder-fix-2026-11-28.md`. The evidence is in `tests/uibt/INTERACTION-FIX/result.md`.

1. One call, `POST /api/sn_cicd/app/batch/install`, updated the four apps. It took about one minute and pulled in no other app. [TEST]

| `sys_store_app.scope` | Version before | Version after |
|---|---|---|
| `sn_interaction_bui` | 30.0.3 | 30.0.6 |
| `sn_diagram_builder` | 30.1.0 | 31.0.1 |
| `sn_ui_interaction` | 30.0.5 | 30.0.7 |
| `sn_ui_int_modals` | 30.0.5 | 30.0.7 |

2. The row `9e5cf921436352109d3da2e285b8f22c` was still missing. The canvas was still empty, and `canvasReady` was still false. [TEST]
3. The upgrade log showed which app ships the missing records. It is `sn_ui_int_modals`, not `sn_interaction_bui` and not `sn_diagram_builder`. [TEST] The app holds 36 Diagram Builder files.

| Table of the file | Files |
|---|---|
| `sn_diagram_builder_instance` (the row `9e5cf921436352109d3da2e285b8f22c`) | 1 |
| `sn_diagram_builder_configuration` | 1 |
| `sn_diagram_builder_diagram_template` | 1 |
| `sn_diagram_builder_diagram_action` | 11 |
| `sn_diagram_builder_node_type` | 11 |
| `sn_diagram_builder_shape_template` | 11 |

4. The update logged all 36 files as "Unchanged" in `sys_upgrade_history_log`. But none of the 36 records exists on the instance. [TEST] The installer compares the new package file with the old package file. It does not check that the record is in the database.
5. The owner then ran "Repair Application" on the store app record of `sn_ui_int_modals`. The repair wrote a new `sys_upgrade_history` row with 48 log rows: 4 "Inserted", 43 "Updated" and 1 "Unchanged". None of the 36 Diagram Builder files is in that log. [PDI]
6. Nine minutes after the repair the row was still missing. `sn_diagram_builder_instance` still had 9 rows, none for the UI interaction builder. [PDI]

So neither an update nor a repair loads the 36 records on this instance. The UI interaction builder cannot draw its canvas on dev435256. [PDI]

- A likely reason for the missing records: `sn_ui_int_modals` was installed about 90 seconds before `sn_diagram_builder`. The Diagram Builder tables did not exist yet. `sys_store_app.dependencies` of `sn_ui_int_modals` is empty, so nothing forced the right order. The install order is a fact. The reason is a deduction. [UNSURE]
- Not tried: an uninstall and a new install of the app. It deletes the data of the app, and it is not easy to undo.
- Not tried: a ServiceNow support case.
- A second instance or a later release is the practical way to see the builder.
- Chapter 16, section 16.9.17, gives the general lesson: an update is not a repair.

We found these facts about the entry points. [PDI]

- The Create menu of UI Builder offers Experience, Component, Page collection, Controller, Preset and UI interaction. [PDI] An earlier check missed the last entry. Create > UI interaction opens a form with Name, Type and Description. We created "UIBM created in builder" this way on 30.1.12. The builder opened it, and its canvas stayed empty too. [TEST]
- A clean browser gives the same result. On 2026-11-28 the test user `uibm.t.session` opened "Assign to me" in a browser with no extensions, at 1600 x 900. The diagram host was mounted, and the page had 0 canvas elements. [TEST] So the Chrome extension "SN Utils" is not the cause. The user `admin` is not the cause either.
- The UI interactions list in UI Builder has no New button.
- The classic form `sys_ui_interaction.do?sys_id=-1` works for a new row.
- An interaction in a read-only scope shows this banner: "Private application scope. The UI interaction is in the <app> application scope and can't be edited."

![The UI interaction builder with "Assign to me" open. Only the "Test values" panel shows. The canvas stays empty on dev435256: no step diagram and no toolbox.](../images/req-ch08-07.jpg)

The figure is from UI Builder 30.0.31. The canvas is also empty on 30.1.12, and after the update and the repair of 2026-11-28. [PDI]

The link to this chapter is the controller. The documents give three types. **Generic** works with any component. **Form** needs a form controller. **List** needs a list controller. [DOC]

The documents state one benefit: "Declarative actions can be implemented as UI interactions instead of UXF client actions, since they work without page ownership or modification". [DOC]

### 8.8.2 The tables

Three tables hold the model. All extend `sys_metadata` and sit in the scope `global`. [PDI]

**`sys_ui_interaction_type`** (UI interaction type): 3 rows.

| `label` | `description` | sys_id |
|---|---|---|
| Generic | Use with any component | `2b618365ff7222109557fffffffffffd` |
| Form | Use with a form to support actions like form save, validate and scripting | `3d914765ff7222109557ffffffffffa9` |
| List | Use with a list to support actions like list refresh and scripting | `7b91c765ff7222109557ffffffffffc5` |

**`sys_ui_interaction`** (UI interactions): 11 rows.

| Field | Type | What it holds |
|---|---|---|
| `sys_ui_interaction.label` | translated_text, mandatory | Name. |
| `sys_ui_interaction.description` | translated_text | Free text. |
| `sys_ui_interaction.type` | reference to `sys_ui_interaction_type`, mandatory | Generic, Form or List. |
| `sys_ui_interaction.active` | boolean | On or off. |
| `sys_ui_interaction.inputs` | json | Array of input definitions. |
| `sys_ui_interaction.steps` | json | Object keyed by step id. |
| `sys_ui_interaction.on_start` | string | The id of the first step, or several ids with commas. |
| `sys_ui_interaction.step_definitions` | glide_list to `sys_ui_interaction_step_definition` | The step kinds that the interaction uses. |
| `sys_ui_interaction.required_translations` | json_translations | Text to translate at run time. |
| `sys_ui_interaction.required_builder_translations` | json_translations | Text to translate in the builder. |
| `sys_ui_interaction.sys_domain`, `sys_domain_path`, `sys_overrides` | domain fields | The table is domain-separated. |

The rows: [PDI]

| `label` | Type | Scope | `on_start` |
|---|---|---|---|
| Assign to me | List | `global` | `server_script_1` |
| Execute UI action and redirect | Form | `sn_now_record_form` | `execute_ui_action_1` |
| New form action | Form | `sn_ne_menu_editor` | `execute_client_script_1` |
| New list action | List | `sn_ne_menu_editor` | `server_script_1` |
| DEMO Create new record | Generic | `sn_interaction_bui` | `if_else_1` |
| DEMO Cascade delete | Generic | `sn_interaction_bui` | `if_else_1` |
| DEMO Reassign | List | `sn_interaction_bui` | `user_input_1` |
| DEMO Report knowledge gap | Form | `sn_interaction_bui` | `user_input_1` |
| DEMO Close incident | Form | `sn_interaction_bui` | `set_field_value_1,validate_1` |
| DEMO Open modal with record info | Form | `sn_interaction_bui` | `user_input_1` |
| DEMO Save form and close tab | Form | `sn_interaction_bui` | `save_1` |

`sys_ui_interaction.inputs` is a JSON array. Each item has keys such as `name`, `label`, `description`, `defaultValue`, `required` and `type`. [PDI] The documents list the input types: string, true/false, choice, reference and JSON. [DOC]

`sys_ui_interaction.steps` is a JSON object. Each key is a step id such as `form_1`. Each value has an `id` and an `inputs` object. The input values use the typed value grammar of pages: `JSON_LITERAL`, `TRANSLATION_LITERAL` and `MAP_CONTAINER`. [PDI] A shortened step:

```json
{
  "form_1": {
    "id": "form_1",
    "inputs": {
      "containerProperties": {
        "type": "MAP_CONTAINER",
        "container": {
          "canClose": { "type": "JSON_LITERAL", "value": true },
          "height": { "type": "JSON_LITERAL", "value": "600" },
          "position": { "type": "JSON_LITERAL", "value": "bottom-right" },
          "size": { "type": "JSON_LITERAL", "value": "md" }
        }
      }
    }
  }
}
```

A step has more keys than `id` and `inputs`. Read-only case UIBT-135 read all 43 steps of the 11 shipped `sys_ui_interaction` rows. [PDI]

| Key | What it holds |
|---|---|
| `id` | The id of the step |
| `label` | The label of the step |
| `inputs` | The input values |
| `stepDefinition` | The sys_id of a `sys_ui_interaction_step_definition` row. The field `sys_ui_interaction.step_definitions` lists the ones in use. |
| `nextSteps` | An object. Each key is an outcome of the step. Each value is a list of step ids to run. An end step has `{}`. |
| `nextStepsOrder` | A JSON string with the order of the outcome keys, for example `"[\"if\",\"else\"]"`. Only 4 steps have it, all in "Assign to me". |

All rows are [PDI]. Samples of `nextSteps`:

```json
{"success":["add_alert_notification_1","refresh_list_1"]}
{"else":["navigate_to_record_2"],"if":["form_1"]}
{"failure":["demo_close_record_modal_1"],"success":["save_2"]}
{"SN_USER_INPUT#PRIMARY_BUTTON_CLICKED":["server_script_1"]}
```

The first steps are in `sys_ui_interaction.on_start`, as step ids with commas between them. Examples: `if_else_1` and `set_field_value_1,validate_1`. [PDI]

**`sys_ui_interaction_step_definition`** (UI interaction step definition): 40 rows.

| Field | Type | What it holds |
|---|---|---|
| `label` | translated_text, mandatory | Name of the step in the toolbox. |
| `description` | translated_text | Free text. |
| `step_type` | choice, mandatory | `page`, `form`, `list`, `script`, `internal`, `display_content`, `flow`. |
| `toolbox_category` | choice, mandatory | `alert`, `navigation`, `field_action`, `form_action`, `list_action`, `logic`, `modal`, `modeless_dialog`, `script`, `flow_action`. |
| `associated_types` | glide_list to `sys_ui_interaction_type` | The interaction types that may use the step. Empty means all. |
| `input_definitions` | json | The inputs of the step. |
| `step_options` | json | Options of the step. |
| `events` | json | The events of the step. |
| `active` | boolean | On or off. |
| `required_builder_translations` | json_translations | Text to translate in the builder. |

The 40 step definitions: [PDI]

| `toolbox_category` | `step_type` | Types | Step labels |
|---|---|---|---|
| `alert` | `page` | all | Add alert notification |
| `navigation` | `page` | all | Close workspace tab, Navigate to record, Navigate to route, Navigate to URL |
| `logic` | `internal` | all | If/else |
| `script` | `script` | all | Server script |
| `modal` | `display_content` | all | Alert, Confirm, Confirm and destroy, Create modal, User input |
| `modeless_dialog` | `display_content` | all | Create modeless dialog, Form |
| `field_action` | `form` | Form | Add field message, Clear field message(s), Clear field messages by type, Clear field value, Set field invalid, Set field label, Set field placeholder value, Set field read-only, Set field required, Set field value, Set field visibility |
| `form_action` | `form` | Form | Add form alert, Clear all form alerts, Clear form alerts by type, Execute client script, Execute UI action, Refresh form, Save, Show/hide annotations, Submit form using UI action, Validate |
| `list_action` | `list` | List | Execute client script, Group by column, Refresh list, Set query, Sort |

The list matches the documents, with one difference. The documents also name a step "And". [DOC] The instance has no step definition with that label. [PDI] The choice values `flow` and `flow_action` exist, and no step definition uses them. [PDI]

The Server script step "Requires at least one user role". It has the outcomes Success and Error. [DOC]

The Form steps map closely to the Form controller operations in 8.4.8. "Set field value" matches `CTRL_RECORD#SET_FIELD_VALUE`. "Save" matches `CTRL_RECORD#SAVE_FORM`. "Validate" matches `CTRL_RECORD#VALIDATE`. The List steps match List controller operations such as `LIST_CTRL#SET_QUERY` and `LIST_CTRL#GROUP_BY_COLUMN`. That explains why a Form interaction needs a form controller. The link is our reading of the names. No source shows the step calling the operation. [UNSURE]

### 8.8.3 Where a UI interaction is used

**From a declarative action.** `sys_declarative_action_assignment.declarative_action_type` has the choice `interaction` = UI interaction. Two more fields carry the link. [PDI]

| Field | Type | Example [PDI] |
|---|---|---|
| `sys_declarative_action_assignment.interaction` | reference to `sys_ui_interaction` | DEMO Reassign |
| `sys_declarative_action_assignment.interaction_input_map` | json | `{"sysIDs": "{{sysIds}}", "table": "{{table}}"}` |

The steps in the form: set **Implemented as** = UI interaction, pick the interaction and fill **Configure inputs**. Dynamic values use double braces with names from `sys_declarative_action_model_definition`, for example `{{table}}`. No add-on event mapping is needed. [DOC] The choice is offered for form, list and related list actions only. [DOC]

Twelve action assignments on the instance use a UI interaction. [PDI]

**From a list controller.** The List controller fires `LIST_CTRL#ROW_ACTION_UI_INTERACTION_REQUESTED` ("Row action ui interaction requested"). [PDI]

**From a macroponent.** `sys_ux_macroponent.interactions` has the help text "JSON Array, describing interactive and automated behavior for this Macroponent". The field is empty on all 65 Service Operations Workspace pages that we sampled. [PDI] It is empty on every row of the table: a query for `interactions` not empty gives 0 rows (read-only case UIBT-135). [PDI] So on this instance the field does not hold UI interaction links. A page that calls a UI interaction stores an event-mapping target of type `INTERACTION` with `interaction.sysId`. [PDI] What the field is for cannot be read from an empty column. [UNSURE]

**A demo experience.** `sys_ux_page_registry` has a row "UI interactions demo workspace" at the path `demo/interactions`, in the scope `sn_interaction_bui`. [PDI]

### 8.8.4 Roles and menus

| Role | What the documents say |
|---|---|
| `ui_interaction_admin` | "Provides full CRUD permissions and is inherited by admin and ui_builder_admin." [DOC] |
| `ui_interaction_developer` | "Provides permissions to create, read, and update but not to delete UI interactions or their inputs." [DOC] |

Menus: **Now Experience Framework > UI interactions > All** and **Create new**. The UI Builder home page has the tab **UI interactions**. [DOC] "As of UI Builder version 29.2" the builder allows in-place editing of the UI interaction diagram. [DOC]

## 8.9 Points for a transpiler

This section lists what a writer of update-set XML must get right. Each row can become a test case.

| # | Case | Records to write | Checks |
|---|---|---|---|
| 1 | Page that references a shipped page | `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` with `macroponent` = the shipped page | The route `fields` must match the mandatory `props` of the page. For the Standard record page: `table,sysId`. |
| 2 | Page that uses the Form controller | `sys_ux_macroponent` with a `CONTROLLER` data element | `definition.id` = `029f04e053610110ac9bddeeff7b1294`. Bind `inputTable` and `inputSysId`. The target instance must have the scope `sn_now_record_form`. |
| 3 | Component with a preset | Composition node with `preset` = `{"controllerElementId", "disabledEventTargetIds", "id"}` | `id` must be a `sys_ux_component_preset` whose `component` equals the node `definition.id` and whose `controller` equals the controller of the element. |
| 4 | Controller with a controller preset | `data[].preset` = `{"id"}` | `id` must be a `sys_ux_controller_preset` whose `controller` matches. |
| 5 | Handler that calls a controller operation | Target of type `DATABROKER_OP` | `dataBrokerId` = the controller sys_id. `operationName` = a handled event name without the scope prefix. `parentResourceId` = the `elementId`. |
| 6 | Handler for a controller event | `data[].eventMappings[]` with `sourceEventApiName` | The name carries the scope prefix, for example `sn_now_record_form.CTRL_RECORD#FORM_SUBMIT_COMPLETED`. |
| 7 | New tab in a shipped page collection | `sys_ux_macroponent` (`sub_page`), `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_app_route` with `extension_point` | Leave `app_config` empty. Set `icon` for a sidebar tab. Set `order`. Read controller data through the `depKey`. |
| 8 | Tab that shows for one table only | `sys_ux_screen.screen_condition` | Form: `controller.<depKey>.inputs.inputTable=<table>`. |
| 9 | New page collection | `sys_ux_extension_point` | Set `component` or `type` = `viewport`. Set `controller` or `controller_dependencies`. Test B1-15: the builder writes `type` = `viewport` and `controller_dependencies` for a Viewport collection. [TEST] |
| 10 | Host that shows a page collection | Viewport node with `extensionPoints[]` and an `items[]` entry of `type` = `extension_point` | The controller map must name `data` elements that exist on the host. Test B1-15: on a Viewport node the builder writes `extensionPoints` = `[{"controllerDependencyMap":{"<depKey>":"<data elementId>"},"name","sysId"}]`. [TEST] |
| 11 | Custom controller | `sys_ux_controller` and a macroponent with `category` = `controller` | Fill `props`, `output_prop_mapping`, `internal_event_mappings`, `handled_events`, `dispatched_events`. |
| 12 | Custom preset | `sys_ux_component_preset` | Binding addresses start at the controller output name, with no `elementId`. |
| 13 | Declarative action that starts a UI interaction | `sys_declarative_action_assignment` with `declarative_action_type` = `interaction` | `interaction_input_map` keys must match the `inputs` names of the interaction. |
| 14 | Page that copies a template page | New `sys_ux_macroponent`, new `sys_ux_client_script` rows, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_uib_screen_test_values` | Point every script reference in the copy at the new script rows. Keep controller and preset sys_ids. Decide for each add-on event mapping and each nested route whether the copy needs it (8.2.11). |
| 15 | Test values for a template page | `sys_uib_screen_test_values.macroponent_config` | One flat JSON object. The keys are the route `fields` plus the `optional_parameters`. Test B1-14: the builder writes only the required parameters, in the row that has `screen` set. [TEST] |

General risks:

- **References by sys_id.** Controllers, presets, the Tabs macroponent and the Viewport Modal macroponent come from platform scopes. The sys_ids in this chapter are from one instance. Check that they exist on the target instance before import. Missing targets do not fail the import. They fail at run time. [SHARE]
- **Read-only shipped pages.** The Standard record page has `sys_policy` = `read`. [PDI] A transpiler should write a new page or a page collection page. It should not write over a shipped page.
- **Preset values are not on the node.** A reader of a page sees only `preset.id` on a node. The real property values are in `sys_ux_component_preset.properties`. A tool that explains a page must join the two.
- **Names differ by layer.** The controller input is `inputTable`. The page property is `table`. The URL field is `table`. The List controller input is `fixedFilter`, while the documents write `[fixedQuery]`.
- **A template copy brings rows that the author did not ask for.** The builder copies add-on event mappings and nested routes with the page. Some of them still point at other applications (8.2.11). [GH] A transpiler that imitates the copy should write only the rows that the new page needs.
- **Children can sit in `overrides.composition`.** A reader that walks only the `composition` key misses most nodes of a template page (8.6). [GH]
- **A component deploy with `--force` can delete controllers and sub pages.** The component command line tool is the npm package `@servicenow/cli`. Its command `deploy --force` deletes rows in the target scope that are not part of the component build. The list of tables includes `sys_ux_macroponent` and `sys_ux_event`. [NPM] A controller macroponent, a sub page and a bundle are `sys_ux_macroponent` rows. The operations of a controller are `sys_ux_event` rows. So keep custom components in a scope of their own. We read this rule in the code of version 24.0.1. A test with version 30.2.0 proved the delete. [TEST] It deleted one decoy `sys_ux_macroponent` row and one decoy `sys_ux_event` row. [TEST] It later deleted a real, live page variant in the scope. [TEST] The test used no controller and no sub page. Chapter 12 covers the tool.
- **A component deploy can also write presets.** Version 30.2.0 of the package names `sys_ux_component_preset` and `sys_ux_client_script` among its tables. [NPM] Which project file makes the tool write a preset is not in our notes. [UNSURE]

## 8.10 Open questions

1. Which mode does the current wizard use for a template page: a reference to the template macroponent or a copy? ANSWERED [TEST] (test UIBS-17, section 8.2.12): a modern template always gives a deep copy. Only a legacy template offers "Use the original page", which is a reference.
2. What exactly does `generator` = `gr:task` do in `sys_uib_template.required_properties` and in `controller_config_guidance`? ANSWERED [TEST] for a template (test UIBS-17): the builder writes the sys_id of an existing `task` record into `sys_uib_screen_test_values` (8.2.5). `controller_config_guidance` was not tested.
3. What do `sys_uib_template.associated_types` and the unused categories do in the gallery? All 24 rows on the instance leave `associated_types` empty. Portal templates in a GitLab repository fill it (8.2.4).
4. When does UI Builder show the `sys_uib_hook` message?
5. What is the run-time effect of `require_explicit_event_mapping` and of the input `requireExplicitEventMapping`?
6. Does `disabledEventTargetIds` on a node hold the targets that an author set to Disabled? Answered: yes (test B1-10, section 8.5.10). [TEST]
7. What does `sys_ux_component_preset.allow_extended_component` do? One row of 576 sets it to true: "Data Viz - Generic Preset".
8. Which fields of a `bundle` macroponent list its member components and its controller? We did not decode one.
9. How do the steps in `sys_ui_interaction.steps` link to each other, and how does a step reach a controller?
10. Do sub pages inherit controllers or not? The documents and a video seem to disagree (8.3.6).
11. Which items does the Create menu show on a current instance? Answered: Experience, Component, Page collection, Controller, Preset and UI interaction. [PDI]
12. Did the "UI Controller Record Page" logic move into the Form controller? The instance suggests it (8.4.4 and the system property in 8.4.11).
13. Does a copied modal viewport with `defaultRoute` = `list_modal_page` work when the application has no such route (8.2.11)?
14. What does `sys_uib_bundle_extension.modifications` hold? The table is empty on the instance (8.5.8).
15. Does `deploy --force` of the component tool delete controller macroponents and sub pages in the same scope on a current release (8.9)? Answered for pages: a forced deploy deleted a real, live page variant in the scope. [TEST] The `sys_ux_screen` row stayed with an empty `macroponent` field, and the runtime showed the next variant. [TEST] Still not tested: a controller macroponent and a sub page.
