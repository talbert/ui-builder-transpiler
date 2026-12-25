# Chapter 16. Lifecycle: update sets, upgrades, testing, debugging, performance

This chapter follows UX records after a developer makes them.
A UX record is a row in one of the `sys_ux_*`, `sys_uib_*` or `sys_declarative_*` tables.
The chapter covers how the records move between instances, and how upgrades treat them.
It also covers tests, debugging tools, performance, accessibility and limits.

The evidence tags are the same as in the other chapters.
All instance facts come from the instance dev435256. [PDI]
A video tag gives the video and a time near the statement.
The notes sometimes group several statements under several times. Then the tag gives one of those times.
Some facts come from the published source code of the npm package `@servicenow/cli`. These facts carry the tag [NPM].
The tag [GH] also covers repositories on GitLab. The sentence then names GitLab.

## 16.1 Terms used in this chapter

| Term | Meaning |
|---|---|
| application file | A row in a table that extends `sys_metadata`. The platform tracks it as part of an application. |
| `sys_metadata` | The parent table of all application files. It gives each row `sys_scope`, `sys_package`, `sys_policy`, `sys_update_name` and `sys_name`. |
| update set | A named group of recorded changes. The table is `sys_update_set`. |
| `sys_update_xml` | The table that holds one recorded change. Each row holds the full record as XML in `sys_update_xml.payload`. |
| retrieved update set | An update set loaded from a file or another instance. The table is `sys_remote_update_set`. |
| scope | The application that owns a row. `sys_metadata.sys_scope` points to a `sys_scope` row. |
| package | The product that delivered a row. `sys_metadata.sys_package` points to a plugin, a store app or a custom app. |
| protection policy | The value in `sys_metadata.sys_policy`. It limits reading or editing of a shipped row. |
| store app | An application delivered through the ServiceNow Store. The table is `sys_store_app`. |
| family release | A named platform release, such as Washington or Xanadu. |
| variant | One `sys_ux_screen` row. A screen collection (`sys_ux_screen_type`) can hold many variants of one page. |
| macroponent | A `sys_ux_macroponent` row. It holds the content of one page or one component as JSON. |
| data broker | A `sys_ux_data_broker` row or a child class row. UI Builder calls it a data resource. |
| ACL | Access control list rule. The table is `sys_security_acl`. |
| ATF | Automated Test Framework. It is the test tool of the platform. |
| PDI | Personal developer instance. Here it is dev435256. |
| OOB | Out of the box. It means shipped by ServiceNow. |

## 16.2 Which UX tables travel

### 16.2.1 The count

The instance has 157 tables whose names start with `sys_ux_`, `sys_uib_` or `sys_declarative_`. [PDI]
Each of them has a `sys_dictionary` collection row. [PDI]
A collection row is the `sys_dictionary` row that describes the table itself.
`sys_dictionary.audit` is `false` on all 157 collection rows. [PDI]

| Group | Tables | What it means |
|---|---|---|
| `sys_db_object.super_class` is `sys_metadata` | 128 | Each row is an application file. [PDI] |
| `sys_db_object.super_class` is a child of `sys_metadata` | 16 | Each row is an application file too. [PDI] |
| No parent table | 13 | The rows are data. They are not application files. [PDI] |

The 16 tables in the second group are these. [PDI]

- The data broker classes: `sys_ux_data_broker_simple`, `sys_ux_data_broker_transform`, `sys_ux_data_broker_rest`, `sys_ux_data_broker_rest_external`, `sys_ux_data_broker_graphql`, `sys_ux_data_broker_scriptlet`, `sys_ux_data_broker_composite` and `sys_ux_data_broker_proxy`.
- `sys_ux_macroponent_rule`.
- The page element child tables.
- Four `var_dictionary` child tables.

### 16.2.2 The 13 tables that are not application files

These tables have no parent table. [PDI]
Their rows have no `sys_scope` and no `sys_package` from `sys_metadata`.

| Table | `update_synch=true` in the collection attributes | Note |
|---|---|---|
| `sys_declarative_action_group` | Yes | The platform records it in update sets, but it is not an application file. [PDI] |
| `sys_ux_layout_bounds` | No | Empty attributes. [PDI] |
| `sys_ux_banner_announcement` | No | Empty attributes. [PDI] |
| `sys_ux_m2m_banner_announcement` | No | Empty attributes. [PDI] |
| `sys_ux_banner_announcement_config` | No | Empty attributes. [PDI] |
| `sys_ux_my_list` | No | Empty attributes. [PDI] |
| `sys_ux_search_result_component` | No | Empty attributes. [PDI] |
| `sys_ux_sitemap_definition` | No | Empty attributes. [PDI] |
| `sys_ux_seo_sitemap_config` | No | Empty attributes. [PDI] |
| `sys_ux_asset_cache_buster` | No | Empty attributes. [PDI] |
| `sys_ux_metrics_app` | No | Empty attributes. [PDI] |
| `sys_ux_embeddable_log` | No | Attributes are `no_archive=true,no_audit_delete=true,no_text_index=true`. [PDI] |
| `sys_ux_user_override` | No | Attributes are `no_text_index=true`. [PDI] |

An update set does not record a change to the 12 tables marked "No".
A developer must move those rows as data, for example by an XML export of the rows.

`sys_declarative_action_group` has no scope columns of its own. [PDI]
Its dictionary holds only `group`, `order`, `active` and six system fields. [PDI]
The six system fields are `sys_id`, `sys_created_by`, `sys_created_on`, `sys_mod_count`, `sys_updated_by` and `sys_updated_on`. [PDI]
So a row of this table has no `sys_scope`, no `sys_package` and no `sys_update_name`. [PDI]
The platform does track the table (read-only case UIBT-130). [PDI] The collection entry of `sys_declarative_action_group` in `sys_dictionary` has `attributes` = `update_synch=true`. The table does not extend `sys_metadata`. [PDI] One change is recorded. Its `sys_update_xml.name` is `sys_declarative_action_group_f723938f7a1dcf64880f51f2c00087b4`, so the form is `<table>_<sys_id>`. Its `type` is "Declarative Action Group". Its payload has no `sys_scope`, no `sys_update_name` and no trailing child. [PDI] That row is the commit copy of the file of test UIBT-114. A change made on the instance by form or Table API is not recorded yet. So the payload that the platform itself writes is not seen. [UNSURE]

Two more table families hold run-time data and never travel as application files.

- The usage tables `sys_uxa_*` have no parent table. [PDI]
- `sys_uxf_snapshot` and `sys_client_interaction` have no parent table. [PDI]

### 16.2.3 The `update_synch` attribute

`update_synch=true` is a table attribute.
It tells the platform to record each change to the table in the current update set.
145 of the 157 collection rows have it. 12 do not. [PDI]
This chapter stands on these counts: 157 tables, 145 with the attribute and 12 without. [PDI]

| Collection `attributes` value | Tables | Which tables |
|---|---|---|
| `no_text_index=true,update_synch=true` | 62 | Many. [PDI] |
| `all_tables.text_index_translations=true,no_text_index=true,update_synch=true` | 56 | Many. [PDI] |
| `update_synch=true` | 13 | For example `sys_declarative_action_group`, `sys_ux_dynamic_route_config`, `sys_ux_dynamic_route_mapping`. [PDI] |
| `all_tables.text_index_translations=true,update_synch=true` | 6 | `sys_ux_highlighted_value_config`, `sys_ux_ribbon_config`, `sys_declarative_action_render_mode`, `sys_declarative_action_model_definition`, `sys_declarative_action_payload_definition`, `sys_declarative_action_payload_mapping`. [PDI] |
| `all_tables.text_index_translations=true,no_table_trace=true,no_text_index=true,update_synch=true` | 2 | `sys_ux_lib_component`, `sys_ux_page`. [PDI] |
| `no_text_index=true,synch_attachments=true,update_synch=true` | 2 | `sys_ux_lib_source_script`, `sys_ux_lib_asset`. [PDI] |
| `all_tables.text_index_translations=true,no_text_index=true,synch_attachments=true,update_synch=true` | 1 | `sys_ux_theme_asset`. [PDI] |
| `domain_master=ribbon,no_text_index=true,update_synch=true` | 1 | `sys_ux_ribbon_config_setting`. [PDI] |
| `domain_master=screen,no_text_index=true,update_synch=true` | 1 | `sys_ux_screen_attrs`. [PDI] |
| `enforce_dot_walk_cross_scope_access=true,no_text_index=true,update_synch=true` | 1 | `sys_ux_widget`. [PDI] |
| Empty | 10 | See 16.2.2. [PDI] |
| `no_archive=true,no_audit_delete=true,no_text_index=true` | 1 | `sys_ux_embeddable_log`. [PDI] |
| `no_text_index=true` | 1 | `sys_ux_user_override`. [PDI] |

The first ten rows add up to 145. The last three rows add up to 12.

`synch_attachments=true` is on the three tables whose rows carry file attachments. [PDI]
The payloads of `sys_ux_theme_asset` in the shared files carry `sys_attachment` children. Section 16.4.5 shows this. [SHARE]
The meaning of `domain_master` is not confirmed. [UNSURE]

All 25 main UX tables have `update_synch=true`. [PDI]
The 25 main tables include these:

- `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`
- `sys_ux_macroponent`, `sys_ux_page_property`
- `sys_ux_client_script`, `sys_ux_client_script_include`, `sys_ux_event`, `sys_ux_controller`, `sys_ux_data_broker`
- `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability`
- `sys_declarative_action_assignment`
- `sys_ux_theme`, `sys_ux_style`
- `sys_ux_lib_component`, `sys_ux_lib_source_script`, `sys_ux_lib_asset`, `sys_uib_toolbox_component`

Chapter 14 gives the full list with counts by scope.

Two framework tables also have `update_synch=true`, and no other chapter covers their lifecycle. [PDI]
They are `sys_ux_libuxf_endpoint` and `sys_ux_managed_service_worker`.
Both extend `sys_metadata`, so their rows are application files. [PDI]
Both have the collection attributes `all_tables.text_index_translations=true,no_text_index=true,update_synch=true`. [PDI]
Section 16.2.6 describes the first table. Section 16.11.4 describes the second.

### 16.2.4 The metadata fields on every application file

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_metadata.sys_scope` | reference to `sys_scope` | The owning application. | `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) [TEST] |
| `sys_metadata.sys_package` | reference to `sys_package` | The delivering product. | Same sys_id as the scope for a custom app. [TEST] |
| `sys_metadata.sys_policy` | string | The protection policy. Empty, `read` or `protected`. | empty [TEST] |
| `sys_metadata.sys_update_name` | string | The key of the record in update sets. | `sys_ux_screen_5142f0b183f01310d6401665eeaad38d` [TEST] |
| `sys_metadata.sys_name` | string | The display value of the record. | `Home default` [TEST] |
| `sys_metadata.sys_class_name` | string | The table of the record. | `sys_ux_screen` [TEST] |

A sys_id is the 32-character key of a row.

Rules seen on the instance:

- `sys_update_name` is `<table>_<sys_id>` on every UX row. [PDI]
- The update name holds no scope prefix. [PDI] [TEST]
- A child class uses its own table name: `sys_ux_data_broker_transform_<sys_id>`, `sys_ux_data_broker_graphql_<sys_id>`, `sys_row_action_assignment_<sys_id>`. [PDI]
- `sys_name` is the plain display value, with no scope prefix. Examples are `MFA Dashboard`, `Page Template` and `chrome_footer`. [PDI]
- Two shipped rows have a malformed update name. One is `sys_ux_client_script_3da4e3d5532fa5056848ec230e5e6a1`, which has 31 characters after the table name. The other is `sys_ux_event_2cj8of548711211069a7ddeeff7b12c3`, which is not hexadecimal. [PDI]

### 16.2.5 How the records travel

![The paths a UX record can take to another instance](../diagrams/ch16-travel-paths.svg)

The sources name three supported ways to move UI Builder work.

1. Update sets. [VID UIpIx6n_uyg 25:10] [VID rYC-uvFaa_8 33:31]
2. The application repository. [VID UIpIx6n_uyg 25:10]
3. Source control. It stores each application file as one XML file in a Git repository. [VID 5FiBPnuB-Vc 8:26]

One speaker says update sets capture all UI Builder and workspace configuration. [VID rYC-uvFaa_8 33:31]
Another speaker says update sets also capture Form Builder changes and guided tours. [VID A1Cun1VSUAY 22:11] [VID K9jJ3SybEoA 23:00]
A third speaker says a scoped app makes promotion easier. [VID rYC-uvFaa_8 35:13]
Section 16.2.2 shows the limit of the first statement: update sets do not record 12 UX tables.

One class video shows the classic steps for an update set. [VID 9CVzoJrA3_I 81:35]

1. Open Local Update Sets, choose New, and choose "Submit and make current".
2. Do the work. Then set the update set to Complete.
3. Choose "Export to XML".
4. On the target instance, open Retrieved Update Sets and choose "Import update set from XML". That link opens `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set`. Without `sysparm_target=sys_remote_update_set` the same page says "File ... uploaded" but makes no retrieved update set and no attachment. [TEST] (prompt v1.1 reruns, `tests/prompt-v1.1/results-T5.md`) Only one commit can run at a time on an instance. A second Commit fails at once with "Another update operation is being performed"; the set stays Previewed, and a retry works (prompt v1.6 test T10/A, `tests/prompt-v1.6/T10/A/result.md`). [TEST]
5. Choose Preview, and then Commit.

Section 16.4 describes the file that step 3 makes.

"Export > XML" on a record form or a list is a different file. [TEST] Tests T7 and T8 of prompt v1.0 (2026-11-29) exported a workspace record page (`sys_ux_macroponent`) that way. The export URL is `sys_ux_macroponent_list.do?UNL&...`. The file is a plain `<unload>` record file: `<unload unload_date="..."><sys_ux_macroponent action="INSERT_OR_UPDATE">...`, the record itself, with no `sys_remote_update_set` element and no `sys_update_xml` rows. A tool that reads only update set files finds no page in it. An update set export of the same page would need the user to make a set current and capture the page first. So say which of the two exports a step needs, and let a tool that reads exports accept both forms. The detail is in `tests/prompt-v1/T7/A/result.md`.
ServiceNow ships some learning content in this form.
The "UI Builder 101" articles come with an update set. [VID DRFW2SRc2c8 23:36]
The "Agent Scratchpad" page collection ships as an update set too. [VID sWBpJKOoWrs 23:39]

Whole experiences can move between instances. A speaker says moving parts of an experience is "not really supported". [VID 42ZmioVMfzA 24:55]
A page collection is not an export feature. [VID enjB3abGMjs 37:00]

### 16.2.6 `sys_ux_libuxf_endpoint`: the endpoint list of the framework

`sys_ux_libuxf_endpoint` has the label "Embeddables Endpoint". [PDI]
Each row names one server address that the UX framework may call. [PDI]
Chapter 2 lists the main rows and explains the calls. This section covers the lifecycle facts.

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_libuxf_endpoint.endpoint_name` | string(80), mandatory | A name for the address. | `DataBroker Rest Service` [PDI] |
| `sys_ux_libuxf_endpoint.http_method` | string(40), default `GET` | The HTTP method. The choices are `GET`, `POST`, `PUT`, `PATCH` and `DELETE`. | `POST` [PDI] |
| `sys_ux_libuxf_endpoint.path` | string(2048), mandatory | The path on the instance. It can end with `*` parts. | `/api/now/uxf/databroker/exec` [PDI] |
| `sys_ux_libuxf_endpoint.type` | choice, mandatory | `rest` (label REST) or `processor` (label Processor). | `rest` [PDI] |

Facts about the 38 rows on the PDI:

- All 38 rows are in scope `global`, and all have an empty `sys_policy`. [PDI]
- 22 rows have `type=rest` and 16 have `type=processor`. [PDI]
- Three plugins deliver the rows. "UX Framework" delivers 31, "Asynchronous Message Bus" delivers 4 and "Usage Insights" delivers 3. [PDI]
- `sys_created_by` is `admin` on 36 rows and `maint` on 2 rows. [PDI]
- `sys_update_name` is `sys_ux_libuxf_endpoint_<sys_id>`. [PDI]

Rows that matter for this chapter: [PDI]

| `endpoint_name` | `http_method` | `path` | Topic |
|---|---|---|---|
| UX Asset Provider | GET | `/uxasset/externals/*` | Component assets. Four more rows add one `/*` part each. |
| Ux Asset Bundle Provider Path | GET | `/uxab/*` | Asset bundles. |
| UX Theme Asset Provider | GET | `/uxta/*` | Theme assets. |
| UX Page Fragment Service | GET | `/uxpf/*` | Page fragments. |
| App Immutables processor | GET | `/$uxappimmutables.do` | Cached application data. The exact content is not confirmed. [UNSURE] |
| UXA Metric API Call | POST | `/uxa/now/web/metric` | User Experience Analytics. See 16.15.9. |
| UXA Config Call | GET | `/api/now/analytics/config` | User Experience Analytics. |
| Asynchronous Message Bus (AMB) | GET and POST | `/amb` | Live updates. Two rows, one per method. |

The `http_method` values in this table come from the rows on the PDI. [PDI]
The topic column is our reading of the names. [UNSURE]

The label says "Embeddables". An embeddable is a UX page that another web site shows.
So the table may be an allow list for embedded pages only. We did not test this. [UNSURE]
No shared file and no community repository holds a row of this table. [SHARE] [GH]
A transpiler does not write this table.

## 16.3 What UI Builder writes to an update set

We tested this on the PDI. [TEST]
We made one experience and one empty page in UI Builder, first in a scoped app and then in Global.
The scoped app was TT10 Scoped Test, with the scope string `x_906694_tt10`.
We never pressed Save. Then we read `sys_update_xml`.

### 16.3.1 Records by step

| Step in UI Builder | Records written | Evidence |
|---|---|---|
| Create > Experience | `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl` (type `ux_route`, operation `read`), `sys_security_acl_role` | [TEST] |
| First open of the experience | Two `sys_ux_page_property` rows: `chrome_header` and `chrome_footer`, both of type `json` | [TEST] |
| Create page | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` | [TEST] |

The same tables appear in both scopes. [TEST]
Each run wrote 11 UX and ACL rows to `sys_update_xml`. [TEST]
All 22 rows have `sys_update_xml.action=INSERT_OR_UPDATE`. [TEST]

![The Customer Updates list of the update set Default, with 18 rows. The Type column names the UX record types.](../images/req-ch16-05.jpg)

The scoped run wrote one more row, and that row went to the Global "Default" update set. [TEST]
Its `sys_update_xml.type` is "ECC Queue Authorization Policy" and its table is `ecc_queue_authorization_policy`. [TEST]
The user `system` created it one second before the ACL role row. [TEST]
The payload names `sn_uibtk_api` in `initiator_package` and in `scope`. [TEST]
`sn_uibtk_api` is a store app scope. It owns UI Builder tables such as `sys_uib_hook` and `sys_ux_diagnostic_rule`. [PDI]
So one Create > Experience step in a scoped app can leave a row in a Global update set. [TEST]
The Global run shows no such row. We did not find the reason. [UNSURE]

### 16.3.2 Which update set gets the rows

Every row went to the current "Default" update set of the selected application. [TEST]
`sys_update_xml.application` held the scope `x_906694_tt10` for the scoped run and `global` for the Global run. [TEST]
So the application picker in the UI Builder header decides the scope of new rows. [TEST]
The header also holds an update set picker. [VID 5IPB9g8aDjk 14:18]
Speakers advise picking the scope and the update set before any change. [VID gIw06ID_1KY 41:29] [VID M4mFgnW8Uhw 0:04]

One speaker notes that changes to Service Operations Workspace can touch four scopes. [VID UIpIx6n_uyg 25:10]
He advises batching the update sets. A batch is a parent update set with child update sets.
Section 16.4.3 shows the XML form of a batch.

### 16.3.3 UI Builder writes without Save

Two findings matter for clean update sets.

- Create steps write records at once. Save was never pressed in the test, and 11 rows still appeared. [TEST]
- Opening an existing experience can write records. [TEST]

The second finding needs detail.
We opened Service Operations Workspace in UI Builder while TT10 Scoped Test was the selected application.
UI Builder then created a `sys_ux_page_property` row named `chrome_footer` on the Service Operations Workspace registry. [TEST]
The row has sys_id `300ee07983b01310d6401665eeaad3ff` and scope `x_906694_tt10`. [TEST]
So a visit to the builder is not read-only when the experience lacks a chrome property. [TEST]
The row lands in the application that the picker shows at that moment. [TEST]

The Share files show the same effect in the field.
One shared app ships two `chrome_footer` rows that belong to "CMDB Workspace" and "Adoption Services Builder". [SHARE]
The author's update set recorded them by accident. [SHARE]

A generated experience that already holds its chrome rows is different. [TEST] The write tests of 2026-11-27 opened more than 35 generated pages in UI Builder 30.1.12. UI Builder wrote nothing on open. No row changed, and no `sys_uib_screen_test_values` row appeared. The batch results of tests UIBT-01 to UIBT-64 hold the row checks.

### 16.3.4 What Save records

A speaker says every change to a page goes into the current update set. [VID gKSzs4LLdpA 14:03]
The update set then shows a "Macroponent definition" entry for the page. [VID gKSzs4LLdpA 14:03]
One page is one `sys_ux_macroponent` record. [VID eUfMmTq0StU 15:11]
A payload holds the full record. So an update set holds the whole page, not a difference. [SHARE]
Chapter 4 describes which fields of the row hold the page.

Our import tests show what the first Save of an imported page records. [TEST]
The page was hand-made and had no `sys_uib_screen_test_values` row.

- With nothing touched, the Save button is disabled. [TEST] UI Builder 30.1.12 does the same (tests UIBT-32, UIBT-40 and UIBT-41). [TEST] Section 16.10.1 lists what turns Save on.
- The first Save wrote three rows to the current update set, the Global "Default" set. [TEST]
- The first row is the `sys_ux_macroponent` row of the page. The Save sorted the JSON keys and filled five empty fields. Chapter 4, section 4.15.2, lists the changes. [TEST]
- The second row is the `sys_ux_screen` row. Its `event_mappings` changed from empty to `[]`. [TEST]
- The third row is a new `sys_uib_screen_test_values` row. Its `macroponent` names the page, its `screen` is empty and its `macroponent_config` is `{}`. [TEST]
- A second Save wrote the `sys_ux_screen` row again with no field change. Only `sys_mod_count` went from 1 to 2. [TEST]

So the editor does not need a test values row to open a page. It makes one on the first Save. [TEST] The Save inserts this row even when a test values row with `screen` set exists (test UIBT-04). [TEST] The new row has `macroponent` set and an empty `screen`.
Opening the imported experience and the page in UI Builder wrote nothing. The set already held `chrome_header` and `chrome_footer`. [TEST]

### 16.3.5 What an app install records

We installed two Fluent apps with `now-sdk install`. [TEST]
Fluent is the ServiceNow SDK language that defines records as code.
Each app made 35 application files. 33 are UX rows and 2 are `sys_module` rows of the SDK. [TEST]

| Check | Result | Evidence |
|---|---|---|
| `sys_update_set` rows for the app | 0 | [TEST] |
| `sys_update_xml` rows for the app | 0 | [TEST] |
| `sys_update_version` rows | 35 per app, all `state=current`, `source_table=sys_upgrade_history` | [TEST] |
| `sys_upgrade_history` rows | 1 per app | [TEST] |
| `sys_rollback_context` rows | 1 per app, state `recorded` | [TEST] |

So an SDK install is an application install. It is not a customer change in an update set. [TEST]
The result is the same for a scoped app and for a named app in global scope. [TEST]
A row that leaves the Fluent source comes back in the next build as a DELETE row. Search `dist/app` for `action="DELETE"` before each install. This was seen in test OPS-1, a native game of 16 pages in a scoped Fluent app (dev435256, UI Builder 30.1.12, desktop Chrome, 2026-12-24). [TEST]
Later tests changed installed rows on the instance. [TEST]

- A Table API write in the application scope made one `sys_update_xml` row per changed row. The rows went to the update set "Default" of the application (tests UIBT-83 and UIBT-132). [TEST]
- A real Save in UI Builder did the same (test UIBT-83). [TEST]
- A second install then overwrites every field that the source sets. It gives no warning (test UIBT-132). [TEST]
- The overwrite keeps the `sys_update_xml` row. It does not change `sys_mod_count` or `sys_updated_on` of the row. [TEST]
- The install leaves alone a field that the source does not set. [TEST]
- A second install of a source that equals the instance changes no row. [TEST]

So `sys_mod_count` and `sys_updated_on` do not show what an install changed. And a `sys_update_xml` row can describe a change that a later install has removed. [TEST]
A change on a classic form is not tested. The form opens read-only outside the application scope, and the test session could not change the scope. [UNSURE]

A custom component deploy behaves in a different way. [TEST]
One speaker says a `now-cli` deploy creates no update set. [VID aq5Ww9NPXEc 32:34]
Another says a deploy "shows on the instance in an update set / as a new application". [VID LJRnEvM7JFM 14:10]
The two statements disagree. Our deploy test of 2026-11-27 settles the point. [TEST]
The tool makes no update set call. So the first speaker is right about the tool. [NPM]
The instance still records every write in an update set. So the second speaker is right about the instance. [TEST]

The source code of the npm package `@servicenow/cli` settles part of the question. [NPM]
`now-cli` is the command-line tool for custom components. Chapter 12 describes it.
The command `snc ui-component` runs the same package as an extension of the `snc` tool. [NPM]
We read two versions: 24.0.1, which has readable source, and 30.2.0, which is one bundle. [NPM]

- The deploy sends the records with plain REST calls: the Table API, the attachment API and `/api/now/appcreator`. [NPM]
- The tool does not create an update set and does not pick one. [NPM]
- The package cannot show what the instance does with those writes. The test shows it: the instance records them in `sys_update_xml`. [TEST]
- The tool computes each sys_id as an MD5 hash of a fixed text and the component tag. It does not let the instance assign the sys_id. [NPM]
- Two examples are `md5("tectonic-mvp:component:<tag>")` for the component and `md5("tectonic-mvp:<tag>:macroponent")` for the macroponent. [NPM]
- So a second deploy updates the same rows, and one tag gets the same sys_ids on every instance. [NPM]
- The test proved the first part with version 30.2.0. A second deploy without `--force` updated every row in place. [TEST]
- Two scopes on one instance that deploy the same tag address the same rows. [NPM]
- The payload of 24.0.1 sets `sys_created_by` and `sys_updated_by` to `tectonic`. [NPM]
- On the test deploy with 30.2.0, `sys_created_by` was `admin`, the login user. [TEST]
- With `--force`, version 24.0.1 deletes every `sys_ux_macroponent` row in the target scope that is not part of the component build. [NPM]
- UI Builder pages are `sys_ux_macroponent` rows. So a developer should keep components in a scope that holds no pages. [NPM]
- Round 2 of our test proved the `--force` delete with version 30.2.0. It deleted two decoy rows of the scope. [TEST]
- Round 3 proved it against a real, live page variant in the scope. The deploy gave no warning. [TEST]

The delete list of `--force` in version 24.0.1 holds nine tables. [NPM]
They are `sys_ux_lib_component_slot`, `sys_ux_lib_component_action`, `sys_ux_lib_component_attr`, `sys_ux_macroponent`, `sys_uib_toolbox_component`, `sys_ux_lib_component`, `sys_ux_lib_source_script`, `sys_attachment` and `sys_ux_event`. [NPM]
Version 30.2.0 names the list `DELETE_TABLES` and adds five tables. [NPM]
The five are `sys_ux_lib_asset`, `sys_ux_lib_component_m2m_asset`, `db_image`, `sys_ux_keyboard_shortcut` and `sys_ux_keyboard_shortcut_definition`. [NPM]
Version 30.2.0 also has the list `FORCE_UPDATE_TABLES` with `sys_ux_lib_component` and `sys_ux_lib_asset`. [NPM]

| Case | Without `--force` | With `--force` | Evidence |
|---|---|---|---|
| The row is on the instance and in the new build | The deploy updates it. | The deploy updates `sys_ux_lib_component` and `sys_ux_lib_source_script` rows. It deletes the rows of the other component tables and creates them again with the same sys_id. | [NPM] |
| The row is in the scope and not in the new build | The deploy deletes it only when it is a `sys_attachment` row. | The deploy deletes it when its table is in the delete list. | [NPM] |
| The row is only in the new build | The deploy creates it. | The deploy creates it. | [NPM] |

The table describes version 24.0.1. We did not trace these cases in the 30.2.0 bundle. [UNSURE]
The test proved the first row for 30.2.0, without `--force` and with `--force`. [TEST]
With `--force`, version 30.2.0 updates `sys_ux_lib_component` and `sys_ux_lib_asset` rows in place. [TEST]
The test also proved the second row with `--force`: the deploy deleted a `sys_ux_macroponent` row and a `sys_ux_event` row. [TEST]
Version 30.2.0 wrote the code to `sys_ux_lib_asset`. It wrote no `sys_ux_lib_source_script` row. [TEST]

Three more deploy facts matter for a clean target instance.

- A deploy has no rollback. It logs an error for one record and goes on with the next. [NPM]
- So the end message "Finished deploying!" does not prove that every row exists. [NPM]
- Version 23.0.0 stopped when the scope already held component records, unless `--force` was set. Version 24.0.1 only warns and updates the records. [NPM]

The same package has a second command, `generate-update-set`. Version 24.0.0 added it. [NPM]
It writes the file `.now-cli/sys_remote_update_set_<32 hex>.xml`. [NPM]
The file holds a `sys_remote_update_set` element with `sys_update_xml` children. A developer imports it as a retrieved update set. [NPM]
Each `sys_update_xml` child has the action `INSERT_OR_UPDATE`. [NPM]
One shared file has this file name pattern and the creator `CLI`. Section 16.4.7 describes it. [SHARE]

| Option of `generate-update-set` in 30.2.0 | Alias | What it does | Evidence |
|---|---|---|---|
| `--fetch-assets-from-instance` | `--fa` | The help text says: "Fetch the assets of optional dependency packages from the configured instance." What it fetches in detail is not known. [UNSURE] | [NPM] [TEST] |
| `--offline` | none | The command does not connect to the instance and skips validation. | [NPM] |
| `--type-check` | `-tc` | It turns the type check of the build on or off. | [NPM] |

The first two options cannot be combined. [NPM]

So a custom component has two ways to reach another instance. [NPM]

1. Run `deploy` against each instance. The md5 rule gives the same sys_ids on each one.
2. Run `generate-update-set` once, and import the file on each instance.

This project has a test component for the open points. Its folder is `tests/custom-component/uibm-hello`, and its scope is `x_906694_uibm_cc`.
The deploy test ran on dev435256 on 2026-11-27, with version 30.2.0. [TEST]
It ran the deploy two times and never used `--force`. [TEST]
The file `notes/instance/component-deploy-test.md` holds the test notes.

The main result is about update sets. [TEST]

- The app creator made a new update set with the name `Default` for the application `uibm-hello`. [TEST]
- Its state is `in progress`, and `sys_update_set.is_default` is true. [TEST]
- `sys_update_xml` has 12 rows in that set. Each row has `action` = `INSERT_OR_UPDATE`. [TEST]
- The rows are 1 Custom Application, 2 UX Asset, 1 UX Component Definition and 2 Component Attribute. [TEST]
- The other rows are 2 Field Label, 1 UX Event, 1 UX Macroponent Definition, 1 Builder Component and 1 UX Component Assets. [TEST]
- `sys_update_version` has 16 rows for the same names. [TEST]
- The second deploy updated the same 12 rows. It added none. [TEST]

So a component deploy is a normal customer update on the instance. [TEST]
This differs from `now-sdk install`, which wrote no `sys_update_xml` rows in our test. [TEST]
The `Default` update set may be a third way to move the component. We did not test that move. [UNSURE]
The test did not run `generate-update-set`.

Round 2 of the test ran a third deploy with `--force`. It adds a second update set result. [TEST]

- Each delete of the forced deploy wrote one `sys_update_xml` row with `action` = `DELETE`. There are 8 such rows. [TEST]
- These 8 rows went to the Global `Default` update set, `sys_update_set` `0f069bb055b703102ca070799200e85d`. [TEST]
- The field `sys_update_xml.application` on these rows still names the component application. [TEST]
- The `INSERT_OR_UPDATE` rows stayed in the `Default` update set of the application. [TEST]
- After the run, the application has 22 `sys_update_xml` rows: 14 `INSERT_OR_UPDATE` rows and 8 `DELETE` rows. [TEST]

So one record name can have a `DELETE` row in one set and an `INSERT_OR_UPDATE` row in another set. [TEST]
A move by update set after a forced deploy needs care with the commit order.

Round 3 ran a fourth deploy with `--force` against a real page. [TEST]

- The scope held a live page variant: one `sys_ux_macroponent` row and one `sys_ux_screen` row with `order` = -10. [TEST]
- The forced deploy deleted the `sys_ux_macroponent` row. [TEST]
- The `sys_ux_screen` row stayed. Its `macroponent` field is now empty, and `active` is still true. [TEST]
- The runtime skipped that screen and showed the next variant. The page showed no error. [TEST]

So a forced deploy can leave orphan `sys_ux_screen` rows on an instance. [TEST]
We did not test what UI Builder shows for such a variant. [UNSURE]
We did not test controllers, sub pages or the pages of a Fluent application. [UNSURE]
Chapter 12, sections 12.7.14 to 12.7.16, gives the full record list.

### 16.3.6 Install skips some business rules

Two name fields stayed empty after the Fluent install. [TEST]

| Field | After UI Builder create | After Fluent install |
|---|---|---|
| `sys_ux_page_property.unique_name` | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_footer` [TEST] | empty [TEST] |
| `sys_ux_data_broker_transform.api_name` | not tested | empty [TEST] |
| `sys_ux_applicability.api_name` | not tested | A read shows `x_906694_uibm_a.UIBM Scoped Audience`. The value is calculated, not stored (test UIBT-226). [TEST] Correction: this is for a source that does not write `api_name`. A written value is stored as written (prompt v1.3 test T10). [TEST] |
| `sys_ux_client_script_include.api_name` | not tested | A read shows `x_906694_uibm_a.UIBMProbeInclude`. The value is calculated, not stored (test UIBT-226). [TEST] |

The business rules "UxPage Property Unique Name" and "Calculate Data Broker API Name" did not run on install. [TEST] Test UIBT-226 saw no business rule run in five Fluent installs. [TEST] The install does apply dictionary defaults; a commit does not. Chapter 18, section 18.8.1, compares the write paths.
Both rules are active on the PDI. Both run before insert and before update, in scope `global`. [PDI]
The first is on `sys_ux_page_property`. The second is on `sys_ux_data_broker`, the parent table of `sys_ux_data_broker_transform`. [PDI]
`sys_ux_data_broker_transform` inherits `api_name` from `sys_ux_data_broker`. [PDI]
The pattern of `unique_name` is `<scope string>.<registry sys_id>.root.global.<property name>`. [TEST]
In the Global run the value starts with `global.`. [TEST]
An update set commit behaves like an install here. [TEST]
We committed a set with an empty `api_name` on a transform data broker and an empty `unique_name` on two page properties.
All three fields were still empty after the commit. `sys_mod_count` was 0. [TEST]
So these two before-insert business rules did not act on the commit.
Test UIBT-104 tested two more rules on a commit. [TEST] "Enforce unique URL path" runs before insert. "Update Ux Route ACLs" runs after update. Neither acted. The fill of `required_translations` did not happen either.
So four of four rules tested do not act on a commit. One field looked like an exception: a read after the commit showed `sys_ux_applicability.api_name`. The commit did not store it. The field is a calculated field (test UIBT-226). [TEST] Test UIBT-201 tested two more rules: "Disallow >1 page registries per UX App" and "Check base url path depth". Neither acts on a commit. [TEST] So six of six rules tested do not act on a commit. The other business rules on the UX tables are not tested. [UNSURE] Section 16.4.11 has the detail.
The page rendered with the empty `unique_name` values, and UI Builder opened the experience. [TEST]
A broker with an empty `api_name` runs (test UIBT-108). [TEST] A page that binds the broker by sys_id gets its output. A call of the broker by API name from a script is not tested. [UNSURE]
`sys_ux_data_broker.api_name` has a unique index. [TEST] A second broker with the same name is refused: the Table API answers 403, and the form makes no row. The business rule adds no `_2` to the name. Two rows with an empty `api_name` can exist side by side.
A writer of update set XML should fill both fields in the payload.

## 16.4 The update set XML form

This section describes the XML file that "Export to XML" makes from an update set.
The facts come from 27 files from ServiceNow Share and from our own test rows. [SHARE] [TEST]
We read the Share files. We never imported them.
We did import 30 files that our own generator wrote. Section 16.4.9 gives what those imports prove. [TEST]
The 27 files hold 35 `sys_remote_update_set` elements and 1369 `sys_update_xml` rows. [SHARE]

![The parts of an update set XML file](../diagrams/ch16-update-set-xml.svg)

### 16.4.1 The envelope

```xml
<?xml version="1.0" encoding="UTF-8"?><unload unload_date="2023-02-28 16:01:35">
<sys_remote_update_set action="INSERT_OR_UPDATE"> ... </sys_remote_update_set>
<sys_update_xml action="INSERT_OR_UPDATE"> ... </sys_update_xml>
<sys_update_xml action="INSERT_OR_UPDATE"> ... </sys_update_xml>
</unload>
```

- Every `sys_remote_update_set` element comes first in all 27 files. [SHARE]
- The `sys_update_xml` rows follow. [SHARE]
- The rows have no dependency order. A route can come before its screen collection. An ACL role can come before its ACL. [SHARE]
- Within one update set, the platform writes the rows in ascending order of `sys_update_xml.sys_id`. [SHARE]
- The rows of one set stand together. This holds in all 29 platform-written sets. [SHARE]
- The only exception is the Drawer component file, which a CLI tool wrote. Section 16.4.7 describes it. [SHARE]
- A batch file is sorted inside each child set, and not across the whole file. [SHARE]
- Each `sys_update_xml.name` occurs once in a set. No set has a duplicate. [SHARE]
- A generator that wants byte-level likeness sorts the rows by that id. It does not use dependency order. [SHARE]

The files suggest that a writer does not need to order the rows.
Our import test confirms it. A file with reversed and rotated rows, with child rows before parents, previewed clean and committed. [TEST]
One `<unload>` element may hold several sets. Each `sys_remote_update_set` element loads as its own retrieved set. [TEST]

### 16.4.2 `sys_remote_update_set` fields

The files show 28 fields. 34 of the 35 elements have all of them. [SHARE]

| Field | What the files show | Example |
|---|---|---|
| `sys_remote_update_set.name` | The update set name. | `Forge IDE - Scoped` [SHARE] |
| `sys_remote_update_set.description` | Free text. | `Automatically created by the CLI` [SHARE] |
| `sys_remote_update_set.state` | `loaded` on 30 elements, `in_hierarchy` on 5. | `loaded` [SHARE] |
| `sys_remote_update_set.application` | The app sys_id, with a `display_value` attribute. | `<application display_value="Global">global</application>` [SHARE] |
| `sys_remote_update_set.application_name` | The app name. | `Global` [SHARE] |
| `sys_remote_update_set.application_scope` | The scope string. `global` on 20 elements. | `x_1738992_forge` [SHARE] |
| `sys_remote_update_set.application_version` | The app version. Empty for Global. | empty [SHARE] |
| `sys_remote_update_set.sys_id` | The id that each `sys_update_xml.remote_update_set` points to. | `2a459c70...` [SHARE] |
| `sys_remote_update_set.remote_sys_id` | Present. Rows do not point to it. | [SHARE] |
| `sys_remote_update_set.origin_sys_id` | Present. The notes do not describe its value. | [SHARE] |
| `sys_remote_update_set.parent` | The parent set in a batch. Empty on a single set. | `22459c70...` [SHARE] |
| `sys_remote_update_set.remote_base_update_set` | The top set of the batch. | `22459c70...` [SHARE] |
| `sys_remote_update_set.remote_parent_id` | Present. The notes do not describe its value. | [SHARE] |
| `sys_remote_update_set.update_set` | Present. The notes do not describe its value. | [SHARE] |
| `sys_remote_update_set.update_source` | Present. The notes do not describe its value. | [SHARE] |
| `sys_remote_update_set.collisions`, `commit_date`, `deleted`, `inserted`, `updated`, `release_date`, `summary` | Present. The notes do not describe their values. | [SHARE] |
| `sys_remote_update_set.sys_class_name` | The table name. | `sys_remote_update_set` [SHARE] |
| `sys_created_by`, `sys_created_on`, `sys_mod_count`, `sys_updated_by`, `sys_updated_on` | The usual system fields. | `CLI` as creator in one file [SHARE] |

### 16.4.3 Batch files: one file for two scopes

Three shared files hold several update sets in one file. [SHARE]
This is how one file ships records for two scopes.
The Forge IDE file shows the shape. [SHARE]

| `name` | `state` | `sys_id` | `parent` | `remote_base_update_set` | `application_scope` |
|---|---|---|---|---|---|
| Forge IDE - Batch Parent | `loaded` | `22459c70...` | empty | `22459c70...` (itself) | `x_1738992_forge` |
| Forge IDE - Scoped | `in_hierarchy` | `2a459c70...` | `22459c70...` | `22459c70...` | `x_1738992_forge` |
| Forge IDE - Global | `in_hierarchy` | `ae451cb0...` | `22459c70...` | `22459c70...` | `global` |

- 168 rows point to the scoped child. 3 rows point to the Global child. [SHARE]
- The parent holds no rows. [SHARE]
- The rows of one child stand together in the file. [SHARE]
- The parent element appears more than once in all three files. The reason is not known. [UNSURE]

### 16.4.4 `sys_update_xml` fields

The files show 24 fields. 1349 of the 1369 rows have all of them. [SHARE]

| Field | What the files show | Example |
|---|---|---|
| `sys_update_xml.name` | `<table>_<sys_id>` for every UX table. It equals the record's `sys_update_name`. This form is a need: the preview finds a referenced row of the same set by this name (test UIBT-105, section 16.4.11). [TEST] | `sys_ux_macroponent_8942f0b183f01310d6401665eeaad34d` [TEST] |
| `sys_update_xml.type` | The table label, not the table name. See 16.4.6. | `UX Screen` [TEST] |
| `sys_update_xml.action` | `INSERT_OR_UPDATE` on 1332 rows, `DELETE` on 17. | `INSERT_OR_UPDATE` [SHARE] |
| `sys_update_xml.target_name` | The record's display value. Empty for many-to-many rows. | `Home default` [TEST] |
| `sys_update_xml.category` | `customer` on 1367 rows, `retrieved` on 2. | `customer` [SHARE] |
| `sys_update_xml.table` | Empty on 1086 rows. Filled when the record is about a table. | `task` on a `sys_ux_list` row [SHARE] |
| `sys_update_xml.payload` | The record as XML. See 16.4.5. | [SHARE] |
| `sys_update_xml.payload_hash` | A signed integer as text. The import does not check it (16.4.9). [TEST] | `573573052` [SHARE] |
| `sys_update_xml.remote_update_set` | The `sys_remote_update_set.sys_id` of its set, with `display_value`. | [SHARE] |
| `sys_update_xml.update_set` | Present and empty in a real export. The shared export file `Forge_IDE_v1.0.0.xml` has `<update_set display_value=""/>` on 171 of 171 rows, with `remote_update_set` filled. [SHARE] On dev435256 all 799 rows of loaded files have `update_set` empty and `remote_update_set` filled. All 2,552 local rows have the reverse. [PDI] (read-only case UIBT-130) | `<update_set display_value=""/>` [SHARE] [PDI] |
| `sys_update_xml.application` | The app sys_id, with `display_value`. | `global` [SHARE] |
| `sys_update_xml.update_domain` | `global` on every full row. | `global` [SHARE] |
| `sys_update_xml.replace_on_upgrade` | `false` on every full row. | `false` [SHARE] |
| `sys_update_xml.view` | Empty on 1346 rows. | empty [SHARE] |
| `sys_update_xml.update_guid` | 32 hexadecimal characters on 394 rows, empty on 975. An empty value imports (16.4.9). [TEST] | [SHARE] |
| `sys_update_xml.update_guid_history` | A comma-separated list of pairs `<update_guid>:<payload_hash>`, newest first. A second import of a changed row needs the earlier `update_guid` in this list (16.4.10). [TEST] | [SHARE] [TEST] UIBT-00e |
| `sys_update_xml.comments` | Present. The notes do not describe its value. | [SHARE] |
| `sys_update_xml.sys_recorded_at` | Present on full rows. | [SHARE] |
| `sys_id`, `sys_created_by`, `sys_created_on`, `sys_mod_count`, `sys_updated_by`, `sys_updated_on` | The usual system fields. | [SHARE] |

More facts about these fields:

- The element attribute is always `action="INSERT_OR_UPDATE"`, even when the field `sys_update_xml.action` is `DELETE`. [SHARE]
- 1332 plus 17 gives 1349. The other 20 rows are the tool-written rows of 16.4.7, which have no `action` field. [SHARE]
- `sys_update_xml.table` holds the ACL name on `sys_security_acl` and `sys_security_acl_role` rows. For a data broker ACL that name is the broker sys_id. [SHARE]
- `sys_update_xml.table` is filled on `sys_ux_list`, `sys_ux_composite_datasource`, `sys_ux_composite_data_template_predicate`, `sys_declarative_action_assignment`, `sys_ux_form_action*` and `sys_dictionary` rows. [SHARE]
- The classic name-keyed tables do not use `<table>_<sys_id>` names. They are `sys_dictionary`, `sys_documentation`, `sys_ui_list`, `sys_ui_section` and `sys_ui_related`. [SHARE]

### 16.4.5 The payload

Every one of the 1369 payloads has this wrapper. [SHARE]

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update table="sys_ux_macroponent"><sys_ux_macroponent action="INSERT_OR_UPDATE"> ...fields... </sys_ux_macroponent><sys_translated_text action="delete_multiple" query="documentkey=736a9059db552110e527c5860596198b"/></record_update>
```

**Escaping.** The payload sits inside the `payload` element in one of two forms. [SHARE]

| Form | Files |
|---|---|
| Mix of `<payload><![CDATA[...]]></payload>` and entity-escaped `<payload>&lt;?xml ...` | 17 [SHARE] |
| Only CDATA | 6 [SHARE] |
| Only entities | 4 [SHARE] |

**`record_update` attributes.**

| Attributes | Rows | Where |
|---|---|---|
| `table` only | 1046 | Most UX tables. [SHARE] |
| `sys_domain="global"` and `table` | 280 | Tables that have a `sys_domain` field. [SHARE] |
| None | 43 | The classic name-keyed tables and the tool-written file. [SHARE] |

The `sys_domain="global"` attribute appears on these tables. [SHARE] [TEST]

- `sys_ux_screen`: 57 of 57 shared rows, and both test rows.
- `sys_ux_page_property`: 14 of 14 shared rows, and all four test rows.
- `sys_ux_addon_event_mapping`: 9 of 9.
- `sys_ux_list`, `sys_ux_list_category`, `sys_ux_applicability`, `sys_declarative_action_assignment`.
- `m2m_app_config_theme`, `sys_ux_theme`, `sys_ux_style`, `m2m_theme_style`.
- All `par_dashboard*` tables.

It does not appear on `sys_ux_macroponent`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_app_config`, `sys_ux_page_registry`, `sys_ux_client_script`, `sys_ux_event` or `sys_ux_data_broker_transform`. [SHARE] [TEST]

**The inner record element.** Its name is the table name. Its `action` attribute is `INSERT_OR_UPDATE` or `DELETE`. [SHARE]

**The trailing `sys_translated_text` element.** It follows the record on some tables.

| Table | Shared files | Our test |
|---|---|---|
| `sys_ux_screen` | 57 of 57 [SHARE] | Yes [TEST] |
| `sys_ux_screen_type` | 56 of 56 [SHARE] | Yes [TEST] |
| `sys_ux_app_route` | 52 of 52 [SHARE] | Yes [TEST] |
| `sys_ux_page_property` | 14 of 14 [SHARE] | Yes [TEST] |
| `sys_ux_app_config` | 9 of 9 [SHARE] | Yes [TEST] |
| `sys_ux_data_broker_transform` | 19 of 19 [SHARE] | Yes: 4 of 4 payloads that the platform wrote [PDI] |
| `sys_ux_data_broker_rest` | 1 of 1 [SHARE] | No platform-written row here. Yes by the rule below (same ancestor `sys_ux_data_broker`). [UNSURE] |
| `sys_ux_event` | 74 of 76 [SHARE] | Yes: 32 of 32 [PDI] |
| `sys_ux_macroponent` | 10 of 52 [SHARE] | Yes [TEST] |
| `sys_ux_client_script` | 0 [SHARE] | No: 0 of 45 [PDI] |
| `sys_ux_page_registry` | Not counted in the notes | No [TEST] |
| `sys_uib_screen_test_values` | Not counted in the notes | No [TEST] |
| `sys_security_acl`, `sys_security_acl_role` | Not counted in the notes | No [TEST] |

**The rule for the trailing element is the field type.** Read-only case UIBT-130 found it. [PDI] The case read all 3,351 `sys_update_xml` rows of dev435256. It counted only payloads that the platform wrote: local rows whose `name` never occurs in a loaded file.

- The platform adds the element when the table has a field of type `translated_text` or `translated_html`.
- A field of an ancestor table counts too.
- A field of type `translated_field` alone does not add the element.
- The content of the record does not matter. The element is there with an empty `description`, on `INSERT_OR_UPDATE` rows and on `DELETE` rows.

| Table | With the element | Without | Translated fields (own table or ancestor) |
|---|---|---|---|
| `sys_ux_macroponent` | 154 | 0 | `description` translated_text |
| `sys_ux_screen` | 151 | 0 | `description` translated_text, `name` translated_field |
| `sys_ux_app_route` | 142 | 0 | `description` translated_text, `name` translated_field |
| `sys_ux_screen_type` | 142 | 0 | `description` translated_text, `name` translated_field |
| `sys_ux_page_property` | 102 | 0 | `description` translated_text |
| `sys_ux_app_config` | 48 | 0 | `description` translated_text, `name` translated_field |
| `sys_ux_event` | 32 | 0 | `description` translated_text, `label` translated_field |
| `sys_properties` | 58 | 0 | `description` translated_text |
| `sys_script` | 14 | 0 | `message` translated_html |
| `sys_ux_form_action` | 6 | 0 | `name` translated_text |
| `sys_declarative_action_assignment` | 5 | 0 | `label`, `tooltip`, `confirmation_message` translated_text |
| `sys_uib_toolbox_component` | 4 | 0 | `description`, `group_category` translated_text |
| `sys_ux_data_broker_transform` | 4 | 0 | ancestor `sys_ux_data_broker`: `description` translated_text |
| `sys_ux_page_registry` | 0 | 48 | only `title` translated_field |
| `sys_ux_client_script` | 0 | 45 | none |
| `sys_uib_screen_test_values` | 0 | 143 | none |
| `sys_security_acl` | 0 | 82 | none |
| `sys_ux_form_action_layout_item` | 0 | 6 | only `label` translated_field |
| `sys_ux_style` | 0 | 4 | only `name` translated_field |
| `sys_ux_theme`, `sys_ux_applicability`, `sys_ux_addon_event_mapping`, the `sys_declarative_action_payload_*` tables, all many-to-many tables | 0 | all | none |
| `sn_sow_cfg_stg` | 0 | 2 | `translated_text` translated_text. The one exception. |

All rows are [PDI]. The rule fits all rows but two. Both are `sn_sow_cfg_stg` rows that `system` wrote in the upgrade of 2026-10-05. [PDI]

So on this release a macroponent payload always has the element: 154 of 154. [PDI] The shared files differ: only 10 of 52 macroponent payloads have it. There the element goes by file. In the 12 shared files with macroponent payloads, every payload of one file has it or every payload lacks it. [SHARE] So the source instance decides, not the record. Why older instances left it out is not proven. [UNSURE]

**Extra child elements.**

- 4 `sys_ux_data_broker_transform` payloads and 2 `sys_declarative_action_assignment` payloads carry a second child `<sys_es_latest_script action="INSERT_OR_UPDATE">`. [SHARE]
- **The `sys_es_latest_script` child is a copy of the record's row in the table `sys_es_latest_script`** (read-only case UIBT-130). [PDI] That table has the fields `id`, `table` and `use_es_latest`. The payload carries the child when such a row exists for the record.
- A form save of a script record makes the row. So the child is present after a form save. A Table API write makes no row. So the child is absent after a Table API write. [PDI]
- The check: 3 of 3 records with the child have a `sys_es_latest_script` row, and 6 of 6 without the child have none. Payloads that the platform wrote with the child: `sys_script` 5 of 14, `sysevent_script_action` 4 of 9, `sys_ux_data_broker_transform` 1 of 4. [PDI] Section 5.15.5 has a sample.
- `sys_app` and `sys_ux_theme_asset` payloads carry `sys_attachment` and `sys_attachment_doc` children. [SHARE]

**Field rules.**

- A reference field holds the target sys_id as text and the target display value in a `display_value` attribute. [SHARE] [TEST]
- An empty field is a self-closed element, for example `<description/>`. [SHARE] [TEST]
- The fields of a record stand in alphabetical order by element name in all 23 test payloads. [TEST]
- So the `sys_*` fields stand together in this order: `sys_class_name`, `sys_created_by`, `sys_created_on`, `sys_id`, `sys_mod_count`, `sys_name`, `sys_package`, `sys_policy`, `sys_scope`, `sys_update_name`, `sys_updated_by`, `sys_updated_on`. [SHARE]
- They stand at the end of the record unless a field name sorts after `sys_`. [TEST]
- Tables with a domain add `sys_domain` and `sys_domain_path` in the same alphabetical run. Tables with an override field add `sys_overrides` too. [TEST]
- `sys_ux_page_property` has no `sys_overrides` field, so its payload has none. [PDI] [TEST]

**Scope and package in the payload.**

| Case | `sys_package` | `sys_scope` | Evidence |
|---|---|---|---|
| Global, made in UI Builder | `<sys_package display_value="Global" source="global">global</sys_package>` | `<sys_scope display_value="Global">global</sys_scope>` | [SHARE] [TEST] |
| Scoped app | The `sys_app.sys_id`, with `source` = the scope string | The same `sys_app.sys_id` | [SHARE] [TEST] |
| Named app in global scope | The `sys_app.sys_id` | The same `sys_app.sys_id` | [SHARE] (CodeNow) |
| One app exported to GitLab in December 2025 | `<sys_package display_value="Global" source="global">global</sys_package>` | The `sys_app.sys_id` | [GH] |

The last row is the only case where package and scope differ on a customer row.
All 31 records of that GitLab repository have this form, and each has a `sys_claim` sibling. Section 16.7.2 describes `sys_claim`. [GH]
We did not see this form on the PDI. The cause is not known. [UNSURE]

**A real payload.** This is the `sys_ux_screen` row from our scoped test. [TEST]
The update set was "Default", `type` was `UX Screen` and `target_name` was `Home default`. [TEST]

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update sys_domain="global" table="sys_ux_screen"><sys_ux_screen action="INSERT_OR_UPDATE"><active>true</active><app_config display_value="UIBM UIB Scoped">96e1f47183f01310d6401665eeaad33f</app_config><description/><disable_auto_reflow>true</disable_auto_reflow><disable_interoperable>false</disable_interoperable><event_mappings/><macroponent display_value="Home default">8942f0b183f01310d6401665eeaad34d</macroponent><macroponent_config>{
    "bare": {
        "type": "JSON_LITERAL",
        "value": true
    },
    "headerLevel": {
        "type": "JSON_LITERAL",
        "value": "1"
    },
    "headingOnlyVisibleToScreenReaders": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "interceptNotifications": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "label": {
        "type": "JSON_LITERAL",
        "value": ""
    },
    "propagateNotifications": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "scrollable": {
        "type": "JSON_LITERAL",
        "value": "y"
    }
}</macroponent_config><name>Home default</name><order>0</order><parent_macroponent display_value="Workspace App Shell">c276387cc331101080d6d3658940ddd2</parent_macroponent><required_translations>[ ]</required_translations><rollback_screen/><screen_condition/><screen_type display_value="Home">4142f0b183f01310d6401665eeaad31c</screen_type><sys_class_name>sys_ux_screen</sys_class_name><sys_created_by>admin</sys_created_by><sys_created_on>2026-11-27 06:19:33</sys_created_on><sys_domain>global</sys_domain><sys_domain_path>/</sys_domain_path><sys_id>5142f0b183f01310d6401665eeaad38d</sys_id><sys_mod_count>0</sys_mod_count><sys_name>Home default</sys_name><sys_overrides/><sys_package display_value="TT10 Scoped Test" source="x_906694_tt10">8d3077db83e41310d6401665eeaad336</sys_package><sys_policy/><sys_scope display_value="TT10 Scoped Test">8d3077db83e41310d6401665eeaad336</sys_scope><sys_update_name>sys_ux_screen_5142f0b183f01310d6401665eeaad38d</sys_update_name><sys_updated_by>admin</sys_updated_by><sys_updated_on>2026-11-27 06:19:33</sys_updated_on></sys_ux_screen><sys_translated_text action="delete_multiple" query="documentkey=5142f0b183f01310d6401665eeaad38d"/></record_update>
```

Points to read from this payload:

- JSON fields keep their line breaks and spaces inside the element. [TEST]
- The platform writes the empty JSON array as `[ ]` with one space. [TEST]
- `sys_ux_screen.disable_auto_reflow` is `true` on this page. We chose "Build responsive" in the wizard. [TEST]
- The Global run gave the same value `true`. The two `sys_ux_macroponent` rows and the two `sys_ux_app_config` rows have `false`. [TEST]
- We did not make a page with the other wizard answer, so the link to "Build responsive" is not confirmed. [UNSURE]

A second real payload shows a page property. This is the `chrome_footer` row from the same scoped test. [TEST]

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update sys_domain="global" table="sys_ux_page_property"><sys_ux_page_property action="INSERT_OR_UPDATE"><choices/><description/><name>chrome_footer</name><order>1000</order><page display_value="UIBM UIB Scoped">2ae1f47183f01310d6401665eeaad345</page><required_translations>[ ]</required_translations><route/><suffix/><sys_class_name>sys_ux_page_property</sys_class_name><sys_created_by>admin</sys_created_by><sys_created_on>2026-11-27 06:18:25</sys_created_on><sys_domain>global</sys_domain><sys_domain_path>global</sys_domain_path><sys_id>7402b87183f01310d6401665eeaad355</sys_id><sys_mod_count>0</sys_mod_count><sys_name>chrome_footer</sys_name><sys_package display_value="TT10 Scoped Test" source="x_906694_tt10">8d3077db83e41310d6401665eeaad336</sys_package><sys_policy/><sys_scope display_value="TT10 Scoped Test">8d3077db83e41310d6401665eeaad336</sys_scope><sys_update_name>sys_ux_page_property_7402b87183f01310d6401665eeaad355</sys_update_name><sys_updated_by>admin</sys_updated_by><sys_updated_on>2026-11-27 06:18:25</sys_updated_on><type>json</type><unique_name>x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_footer</unique_name><value>{
    "public_page": {
        "enable_footer_topbar": false,
        "footer_topbar_options": {},
        "enable_footer_bar": false,
        "footer_bar_options": {}
    }
}</value></sys_ux_page_property><sys_translated_text action="delete_multiple" query="documentkey=7402b87183f01310d6401665eeaad355"/></record_update>
```

Points to read from this payload:

- `sys_domain_path` holds the text `global` here. The `sys_ux_screen` payload holds `/`. [TEST]
- All four `sys_ux_page_property` test payloads hold `global`. Both `sys_ux_screen` test payloads hold `/`. [TEST]
- The shared files show both values on `sys_ux_page_property`: `global` on 8 rows and `/` on 6. [SHARE]
- The two values are the dictionary defaults. The default of `sys_ux_page_property.sys_domain_path` is `global`. The default of `sys_ux_screen.sys_domain_path` is `/`. [PDI]
- On the instance, 419 `sys_ux_page_property` rows hold `global` and 28 hold `/`. [PDI]
- Why those 28 rows and the 6 shared rows hold `/` is not known. [UNSURE]
- A generator writes `global` on `sys_ux_page_property` and `/` on `sys_ux_screen`. [TEST] [PDI]
- The `sys_*` fields do not stand at the end here. `type`, `unique_name` and `value` follow them, because the fields are in alphabetical order. [TEST]

### 16.4.6 `sys_update_xml.type` values for UX tables

The `type` field holds the table label. [SHARE]

| Payload table | `sys_update_xml.type` |
|---|---|
| `sys_ux_page_registry` | UX Application |
| `sys_ux_app_config` | UX App Configuration |
| `sys_ux_app_route` | UX App Route |
| `sys_ux_screen_type` | UX Screen Collection |
| `sys_ux_screen` | UX Screen |
| `sys_ux_macroponent` | UX Macroponent Definition |
| `sys_uib_screen_test_values` | UIB Screen Test Values in the shared files [SHARE]; UIB Test Values in our test [TEST] |
| `sys_ux_page_property` | UX Page Property |
| `sys_ux_client_script` | UX Client Script |
| `sys_ux_client_script_include` | UX Client Script Include |
| `sys_ux_event` | UX Event |
| `sys_ux_data_broker_transform` | Data Broker Server Script |
| `sys_ux_data_broker_rest` | REST Data Broker |
| `sys_ux_registry_m2m_category` | UX Application Category M2M |
| `sys_ux_addon_event_mapping` | UX Add-on Event Mapping |
| `sys_ux_applicability` | Audience |
| `sys_ux_applicability_m2m_list` | List Applicability |
| `sys_ux_applicability_m2m_screen` | Screen Applicability |
| `sys_ux_list_menu_config` | UX List Menu Configuration |
| `sys_ux_list_category` | UX List Category |
| `sys_ux_list` | UX List |
| `sys_ux_ribbon_config` | UX Ribbon Configuration |
| `sys_ux_composite_data` | EVAM Definition |
| `sys_ux_composite_datasource` | EVAM Datasource |
| `sys_ux_composite_data_m2m_datasource` | EVAM Datasource M2M |
| `sys_ux_composite_data_template` | View Template |
| `sys_ux_composite_data_template_predicate` | EVAM View Config |
| `sys_ux_composite_data_template_predicate_bundle` | EVAM View Config Bundle |
| `sys_ux_composite_data_m2m_predicate_bundle` | EVAM View Config Bundle M2M |
| `sys_ux_predicate_m2m_action_assignment` | EVAM View Config Action Assignment M2M |
| `sys_declarative_action_assignment` | Action Assignment |
| `sys_declarative_action_payload_definition` | Action Payload Definition |
| `sys_declarative_action_payload_field` | Action Payload Field |
| `sys_declarative_action_payload_mapping` | Action Payload Mapping |
| `sys_ux_form_action` | UX Form Actions |
| `sys_ux_form_action_layout_item` | UX Form Actions Layout Item |
| `sys_ux_m2m_action_layout_item` | Sys Ux M2m Action Layout Item |
| `sys_ux_m2m_action_assignment_action_config` | M2m Action Assig Ux Action Config |
| `sys_ux_theme` | UX Theme |
| `sys_ux_style` | UX Style |
| `m2m_theme_style` | UX Theme Style |
| `m2m_style_asset` | UX Style Assets |
| `m2m_app_config_theme` | UX App Theme |
| `sys_ux_theme_asset` | UX Theme Asset |
| `sys_ux_theme_m2m_asset` | UX Theme Assets |
| `sys_ux_lib_component` | UX Component Definition |
| `sys_ux_lib_component_attr` | Component Attribute |
| `sys_ux_lib_component_slot` | Component Slot |
| `sys_ux_lib_component_action` | Component Action |
| `sys_ux_lib_source_script` | UX Source Code |
| `sys_ux_lib_asset` | UX Asset |
| `sys_ux_lib_component_m2m_asset` | UX Component Assets |
| `sys_uib_toolbox_component` | Builder Component |
| `par_dashboard` | PAR Dashboard |
| `par_dashboard_tab` | PAR Dashboard Tab |
| `par_dashboard_canvas` | PAR Dashboard Page Canvas |
| `par_dashboard_widget` | PAR Dashboard Widget |
| `par_dashboard_visibility` | PAR Dashboard Visibility |
| `sys_security_acl` | Access Control |
| `sys_security_acl_role` | Access Roles |
| `sys_user_role` | Role (test UIBT-09) |
| `sys_scope_privilege` | Cross scope privilege |
| `sys_app` | Custom Application |

The two sources disagree on the label of `sys_uib_screen_test_values`.
`sys_db_object.label` for this table is "UIB Test Values" on the PDI. [PDI]
The shared files are older than the PDI release. So the label probably changed between releases. [UNSURE]
A writer should read the label from `sys_db_object.label` on the target release.
A wrong label does no harm (test UIBT-105). [TEST] A file with "UIBM Wrong Label" in every `sys_update_xml.type` previewed with 0 problems and committed, and the page ran. The wrong text stays in the local `sys_update_xml` rows. A person reads it in lists there.

EVAM means Entity View Action Mapper. Chapter 5 describes it.

### 16.4.7 The smallest envelope seen

A tool wrote one shared file. The platform unload did not write it. [SHARE]
It is the Drawer component file. Its `sys_created_by` is `CLI`. [SHARE]
Its description is "Automatically created by the CLI". [SHARE]

| Element | Fields present |
|---|---|
| `sys_remote_update_set` | 13 fields: `application`, `application_name`, `application_scope`, `application_version`, `description`, `name`, `state` (`loaded`), `sys_class_name`, `sys_id`, and the four created and updated fields. Its fields are not in alphabetical order: `sys_id` stands before `sys_created_by`. [SHARE] |
| `sys_update_xml` (20 rows) | `application`, `category`, `name`, `payload`, `remote_update_set`, `sys_id`, `target_name`, `type`, and the four created and updated fields. [SHARE] |
| `record_update` | No `table` attribute. [SHARE] |

The rows have no `action`, `table`, `update_domain`, `payload_hash` or `sys_recorded_at`. [SHARE]
This is the smallest envelope in the 27 files.
Test UIBT-105 loaded that Share file as it is. [TEST] It loaded with no message, in state `loaded`, with 20 rows.
The platform filled the same four wrapper fields as for our own small file. The preview gave 3 errors. All three read "Could not find a table sys_ux_lib_component_slot this update requires". dev435256 has no such table. No problem named the envelope or the missing fields. [TEST]
The first run of the test did not commit the file, by the rule of that day: a commit would install a third-party application. The retrieved set was gone after the test.

The owner allowed preview and commit of Share update sets on dev435256 on 2026-11-28. The same file was then uploaded again, unchanged, and committed (test UIBT-105, now PASS; batch "P-share"). [TEST]

- The preview gave the same 3 errors. The preview rows of the three slot records have `proposed_action` `skip` and `disposition` `table_not_found`. The other 17 have `commit` / `insert`.
- For this kind of error the list "Update Set Preview Problems" offers one action only: **Skip remote update**. "Accept remote update" is not offered.
- While a problem is open, the form of the retrieved set has no commit button. After the three skips it shows "Commit Update Set" and "Collisions 3".
- The commit said "Update set committed - Succeeded in 2 Seconds". Inserted 17, Collisions 3, Total 20. The rest of the file committed.
- The component works. The Drawer renders, closes on a backdrop click and shows its three slots at run time and in UI Builder.

So the smallest envelope commits. It needs no `action`, no `payload_hash`, no `update_guid` and no audit dates. Section 16.4.12 has the full account of this file and three more.
But our own file in the same small form loaded, previewed with 0 problems, committed and rendered. [TEST]
Its `<unload>` element had no `unload_date`. Its payloads had no `table` attribute on `record_update`. [TEST]
After the load the platform had set `sys_recorded_at`, `update_domain` = `global`, `replace_on_upgrade` = `false` and `sys_mod_count` = `0`. [TEST]
The fields `action`, `payload_hash` and `update_guid` stayed empty. [TEST]

### 16.4.8 Deletes

An update set ships a delete as a row with `sys_update_xml.action=DELETE`. [SHARE]
17 of the 1369 shared rows are deletes. [SHARE]
They cover 10 `sys_security_acl_role` rows, 2 `sys_security_acl` rows, 1 `m2m_theme_style` row and 4 catalog rows. [SHARE]
They are remains of the author's edits. On commit they delete by sys_id on the target. [SHARE]

Source control ships a delete in another form. Section 16.7.2 describes it.

### 16.4.9 What our import tests prove

We loaded, previewed and committed 30 generated sets on dev435256 on 2026-11-27. [TEST]
The notes are in `notes/instance/import-tests.md`. Chapter 18, section 18.2.1, gives the full result.

**Preview and commit.**

- Every set had 0 rows in `sys_update_preview_problem`. [TEST]
- Every row had `insert` and `commit` in `sys_update_preview_xml`. [TEST]
- Every commit ended with "Succeeded". [TEST]
- A commit makes a local update set with the name of the retrieved set. [TEST]
- The rows of that local set keep the `payload_hash` and `update_guid` of the file. [TEST]
- The committed records keep `sys_created_on`, `sys_updated_on`, `sys_created_by` and `sys_mod_count` from the payload. They do not get the commit time. [TEST]
- A set for a scoped app, uploaded while the session scope was Global, made its local update set in that app. [TEST]
- [TEST] An upload of a file whose remote sys_id is already in `sys_remote_update_set` (state `loaded`) made no second retrieved set. Prompt v1.9 test T3 saw this once, on 2026-11-30; it is not proved as a rule. Open the loaded set and preview it instead (`tests/prompt-v1.9/results-T3.md`).
- **Previews and commits of several people wait for each other.** [TEST] In round 2 of the PV110 tests, several previews at one time stood in a queue, with a text "Waiting for another job ... to finish". While another preview or commit runs, the form of a retrieved set has no Preview or Commit button. A blue message says "Update set preview and commit are unavailable because another operation is running". Reload the form after some seconds, and the buttons are back (PV110-T7 and PV110-T8, round 2). In PV110-T4, round 2, the form showed only Update and Delete after a preview, and a reload brought the Commit button. That another job was the cause there is a guess. [UNSURE] An open preview problem also hides the Commit button (section 16.4.7).

**What the import does not check.**

| Variant of the file | Load | Preview | Commit | Page renders |
|---|---|---|---|---|
| Every `payload_hash` = `12345` | ok | 0 problems | ok | yes |
| `update_guid` and `update_guid_history` empty | ok | 0 problems | ok | yes |
| Rows reversed and rotated | ok | 0 problems | ok | yes |
| Every empty element left out of each payload | ok | 0 problems | ok | yes |
| No `sys_update_name` in the payloads | ok | 0 problems | ok | yes |
| No trailing `sys_translated_text` element | ok | 0 problems | ok | yes |
| The smallest envelope of 16.4.7 | ok | 0 problems | ok | yes |

All rows: [TEST].

- Nothing checks `payload_hash`. The wrong value `12345` stayed in the retrieved row. The commit copied it to the local `sys_update_xml` row. [TEST]
- With no `sys_update_name` in the payload, the committed rows had `<table>_<sys_id>` in that field. The platform computes the value. It does not copy `sys_update_xml.name` (test UIBT-105). [TEST] When the payload has its own `sys_update_name`, the record keeps that text, also when it differs from `sys_update_xml.name`. [TEST]
- A commit does not fill `api_name` or `unique_name` (section 16.3.6). [TEST]
- A commit does not check page JSON. A `sys_ux_macroponent` row with cut-off `composition` text previewed with 0 problems and committed. [TEST]
- The commit dialog showed no validation message for that row. A `syslog` query for rows above the level info returned no rows. [TEST]
- The platform stored the cut text as it was. The runtime showed "No content available." The editor showed "No URL and/or Screen". [TEST]

**The formula of `payload_hash`** is still not known. [UNSURE]
It is not the Java `String.hashCode` of the payload. We checked this on three rows that the platform wrote itself. [TEST]
Two saved versions of one screen row differ only in `sys_mod_count` and `sys_updated_on`. They have the same hash. [TEST]
So the hash ignores at least those two fields. [TEST]

**Tested later (test UIBT-105).** A wrong `display_value` and a wrong `sys_update_xml.type` are both harmless. Neither gives a preview problem or a commit problem. [TEST] Section 16.4.11 has the result. Test UIBT-00e later tested a second import of a changed row under the same sys_id. Section 16.4.10 holds the result. [TEST]

### 16.4.10 A second import of the same rows (tests UIBT-23-XML and UIBT-00e)

Two more import tests ran on 2026-11-27 on dev435256. [TEST]

**Test UIBT-23-XML: a first import with an ACL pair.** The file held 12 rows. Ten rows were a generated page with its experience. Two rows were the route ACL pair: one `sys_security_acl` row and one `sys_security_acl_role` row. The preview showed 0 problems. The commit ended with "Update set committed". The page ran and opened in UI Builder. [TEST]

- The ACL pair went in with the commit. The user needed no elevated role. The Table API refuses the same insert with HTTP 403. [TEST]
- The file used `sys_update_xml.type` = "UX Client Script" and "UIB Test Values" for two tables. These are the `sys_db_object` labels (16.4.6). [TEST]

**Test UIBT-00e: a second import of a changed row.** The second file held the same 12 sys_ids. One row had a change: the `layout` of the `sys_ux_macroponent` row. Each row had a new `update_guid`. Each `update_guid_history` held only that new value. The dates were newer than the dates of the first import. [TEST]

| File | Preview | Commit |
|---|---|---|
| File 2: `update_guid_history` holds only the new value | 1 error on the changed row: "Found a local update that is newer than this one". The row has the state `collision_update`. The other 11 rows are clean. | Not possible until a person resolves the problem. We did not commit. |
| File 3: `update_guid_history` also names the `update_guid` of the first import | "Succeeded", 0 problems | "Update set committed" |

The only difference between file 2 and file 3 was `update_guid_history`. In file 3 the changed row held this value.

```xml
<update_guid_history>cb962a279336dd115e25dff0d6c3a5e7:1143094619,23eb5d72fafc241f6b3e8d940582524e:890803227</update_guid_history>
```

The first pair is the new `update_guid` with its hash. The second pair is the `update_guid` of the first import with its hash.

These rules follow. [TEST]

- The error does not come from the dates. The file row was newer than the local row, and the preview still reported the error.
- A changed row previews clean when its `update_guid_history` names the `update_guid` of the local version.
- An unchanged row never collides. This held with a new `update_guid`, another `payload_hash` and other dates.
- A commit of a second import overwrites `sys_created_on` with the value of the payload. Test T11 of prompt v1.0 (2026-11-29) saw this on a real change of a page. The writer put the generation time into `sys_created_on` and `sys_updated_on` and `0` into `sys_mod_count`. The commit stored all three, so the page's created date moved from the T2 create time to the T11 generation time, and `sys_mod_count` stayed 0 (`tests/prompt-v1/T11/A/result.md`). [TEST] So for a changed row, write `sys_created_on` and `sys_created_by` as the target holds them. Whether a payload with no dates keeps the target's created date on an update is not tested; on a new row it gets the commit time (section 16.4.11). [UNSURE] After an import, `sys_mod_count` is not a change marker. Test PV110-T11 did it that way: its file named the old and the new `update_guid`, kept the created date of the target and wrote 1 into `sys_mod_count`. The preview had 0 problems (Inserted 1, Updated 1, Collisions 0), and the page kept `sys_created_on`. [TEST]
- So `update_guid` is optional for a first import only. A generator must keep the `update_guid` of each row that it wrote. It needs the value for the next file.

**Seen again in test UIBT-142.** A file that switched two ACL rows off had no `update_guid_history` of the local rows. The preview gave 4 errors "Found a local update that is newer than this one". A second file with the local pairs committed clean. [TEST] `sys_update_preview_problem.status` cannot be set through the Table API: the answer is 200, and the value does not change. [TEST] The first retrieved set, "UIBM T142 public off", stays in the state `previewed` and must not be committed.

**Test UIBT-113: the three open cases.** The test ran on 2026-11-28 on the page of test UIBT-23-XML. Each file held only the page row, with a changed heading text, a new `update_guid` and a new `payload_hash`. [TEST]

| Case | `update_guid_history` in the file | Preview | Commit |
|---|---|---|---|
| 1 | Only the new pair | 1 error: "Found a local update that is newer than this one" | We opened the problem and chose "Accept remote update". The problem got `status` = `ignored`. Then the commit worked. |
| 2 | The old pair first, the new pair last | 0 problems | "committed" |
| 3a | After a Save in UI Builder with no edit: the new pair, then the pair of the last IMPORTED version | 1 error, the same text | Not committed |
| 3b | After the same Save: the new pair, then the pair that the Save wrote | 0 problems | "committed" |

These rules follow. [TEST]

- The preview asks one thing. Does `update_guid_history` in the file hold the `update_guid` of the CURRENT local version of the row?
- The place of the pair in the list does not matter (case 2).
- The pair of an older version does not help (case 3a).
- A Save in UI Builder makes a new local `update_guid`, even with no edit. So the generator's own last pair is not enough after a person saved the page.
- Before a second import, read the current pair on the target. It is in `sys_update_xml`, with `name` = `<table>_<sys_id>`: the newest row that has an `update_set`. Read `update_guid` and `payload_hash`.
- "Accept remote update" is a full way around a missing history. The commit then writes the remote row.
- After the accept, the platform put the old local history behind the history of the file by itself.
- A commit of a second import replaces the whole row. It removes hand edits with no warning when the history names them. In case 3b the default properties that the Save had added were gone, and `sys_mod_count` was 0.

Not tested: a wrong hash inside a history pair. [UNSURE]

The retrieved set of file 2 is still on dev435256. Its name is "UIBM T00e re-import changed layout". It has the state `previewed` with one open problem.

### 16.4.11 What a commit does and does not do (tests UIBT-104 and UIBT-105)

Two tests of 2026-11-28 changed one thing in each file and committed it on dev435256. [TEST] Each file was the 12-row page of test UIBT-23-XML under new sys_ids.

**A commit applies no dictionary default (test UIBT-104).** One file left out every element with a non-empty dictionary default: 20 elements on 7 tables. The preview showed 0 problems, and the commit succeeded. [TEST]

| Field left out | Dictionary default | Stored after the commit |
|---|---|---|
| `sys_ux_app_config.active`, `sys_ux_page_registry.active`, `sys_ux_screen.active` | `true` | `false` |
| `sys_ux_app_config.landing_path` | `home` | empty |
| `sys_ux_app_route.order`, `sys_ux_screen.order` | `0` | empty |
| `sys_ux_page_property.order` | `1000` | empty |
| `sys_ux_client_script.script_api_version` | a script that gives `2.0.0` | empty |
| `sys_ux_client_script.target`, `sys_ux_client_script.type` | `macroponent`, `default` | empty |
| `sys_ux_macroponent.schema_version` | a script that gives `1.0.0` | empty |
| `sys_ux_macroponent.keyboard_shortcuts`, `sys_ux_macroponent.style_config` | `{}` | empty |
| `sys_ux_page_property.sys_domain_path` | `global` | `/` |

[TEST] A boolean with no element reads `false`, also when its default is `true`. Text, integer and JSON fields stay empty. The experience then showed "Page not found", because the registry row was not active. So a generator must write every field.

Only the two domain fields got a value. `sys_domain_path` got `/` on both tables. So a commit with no `sys_domain_path` element stores `/` on `sys_ux_page_property`, not the dictionary default `global`. [TEST]

**What a commit runs (test UIBT-104).**

| Thing | On an update set commit | Evidence |
|---|---|---|
| Business rule "Enforce unique URL path" on `sys_ux_page_registry` | Does not run. Two experiences then share one `path`. | [TEST] |
| Business rule "Update Ux Route ACLs" on `sys_ux_app_route` | Does not run. The ACL keeps the old name. A Table API `PATCH` does run it. | [TEST] |
| Fill of `required_translations` on `sys_ux_macroponent` and `sys_ux_page_property` | Does not happen. The field stays empty. | [TEST] |
| Fill of `sys_ux_applicability.api_name` | Shown, not stored. A read gives `global.UIBM T104A Audience`. The field is a calculated field (`sys_dictionary.virtual` = `true`), and the stored column is empty (test UIBT-226). | [TEST] |
| Business rule "Disallow >1 page registries per UX App" on `sys_ux_page_registry` | Does not run (test UIBT-201). A second registry row with the same `admin_panel` is stored. Both paths open the same app config, each with its own title. | [TEST] |
| Business rule "Check base url path depth" on `sys_ux_page_registry` | Does not run (test UIBT-201). A `path` of 3 parts (`uibm-t201b/x/y`) is stored. The experience then gives "Page not found" on every URL. Keep `path` at 2 parts or fewer. | [TEST] |
| A raw role name in `sys_ux_applicability.roles` | Stored as written (test UIBT-201). `itil` and `uibm_no_such_role,itil` stay text and do not become sys_ids. The preview shows no problem, also for a name that no role has. `role_names` stays empty. Whether the runtime matches such an audience for a user without `admin` is not tested. | [TEST] [UNSURE for runtime] |
| A second commit of a row with an empty `<sys_policy/>` | Runs as an update of the other fields, but `sys_ux_macroponent.sys_policy` stays `read` (test UIBT-201, section 16.8.3). | [TEST] |

**The wrapper (test UIBT-105).**

| Change in the file | Preview | Commit | Stored rows |
|---|---|---|---|
| A wrong `display_value` on all 18 reference fields | 0 problems | ok | Every reference holds the sys_id of the payload. |
| "UIBM Wrong Label" in every `sys_update_xml.type` | 0 problems | ok | The local update rows keep the wrong text. |
| Payload fields in reverse alphabetical order | 0 problems | ok | Equal to the payload. |
| Payload `sys_update_name` = another text | 0 problems | ok | The record keeps the text of the payload. |
| No payload `sys_update_name`, and `sys_update_xml.name` = another text, 12 rows | 10 errors | no Commit button | none |
| The same, one row with no reference field | 0 problems | ok | `sys_update_name` = `<table>_<sys_id>` |

[TEST] The 10 errors are of one kind: "Could not find a record in `<table>` for column `<column>` referenced in this update". The rows that these columns point to are in the same file. So **`sys_update_xml.name` must be `<table>_<sys_id>`**. The preview finds a referenced row of the same set by this name. [TEST]

The other three changes are harmless: a wrong `display_value`, a wrong type label and another field order. When the payload has no `sys_update_name`, the platform computes `<table>_<sys_id>`. [TEST]
Not tested: what a later change writes for a record whose `sys_update_name` differs from `sys_update_xml.name`. [UNSURE]

**Two fields got a value that the payload does not have (batch "P-share", 2026-11-28).** [TEST] This stands against the first statement of this section, so both facts are stated here.

| Fact | Evidence |
|---|---|
| A commit applied no dictionary default to the 20 elements that test UIBT-104 left out. | [TEST] UIBT-104, table above |
| `sys_security_acl.decision_type` = `allow` was stored on three ACLs of a Share file. The payloads have no such element. The commit did not set it. The script action "Update ACL default decision_type" set it about 10 seconds later (test UIBT-F2, text below this table). | [TEST] Share import, section 16.4.12; UIBT-F2 |
| `sys_app.license_model` = `none` was stored on the application row of a Share file. The payload has no such element. Test UIBT-F2 did not look into this field. One read: the dictionary default `none` is on `sys_package.license_model`. The cause is open. [UNSURE] | [TEST] Share import, section 16.4.12 |

**The cause for `decision_type` is found (test UIBT-F2).** [TEST] The commit applies no dictionary default, also not on `sys_security_acl`. A script action fills the field some seconds later.

- The dictionary default of `sys_security_acl.decision_type` is `allow`. The choices are `allow` ("Allow If") and `deny` ("Deny Unless"). No business rule on the table sets the field.
- The script action "Update ACL default decision_type" (`4324661db742021066102181ce11a9d5`) reacts to the event `loader.tables.processed`. When the loaded tables include `sys_security_acl`, it runs a `GlideMultipleUpdate` that sets `decision_type` = `allow` on every ACL with an empty value.
- The test committed three `ux_route` ACLs. About 10 seconds after the commit, `decision_type` was empty on all three. One minute later it was `allow` on all three. This also happened for a payload with an empty element `<decision_type/>`.
- `sys_mod_count` stayed 0 and `sys_updated_on` stayed the payload value. `sys_audit` has no row for the field. `GlideMultipleUpdate` runs no business rule and does not change the audit fields.
- The system log has this line, 10 seconds after the commit: "Update ACL default decision_type event, Updated 3 ACLs with null decision types to have decision_type=allow".
- One ACL of the test left out `active`, `admin_overrides`, `advanced` and `local_or_existing` too. They got no default: `active` and `admin_overrides` stayed `false`, although their dictionary defaults are `true`.

So the statement "a commit applies no dictionary default" holds. `decision_type` is a special case with its own script action. A reader who looks in the first seconds after a commit sees an empty value.

**Rule for a generator.** Always write `decision_type`, `active` and `admin_overrides` on an ACL row. Do not rely on the script action: an ACL meant as "Deny Unless" that arrives with an empty value becomes "Allow If".

`sys_app.license_model` = `none` was not looked into. One read: the dictionary default `none` is on `sys_package.license_model`. The cause stays open. [UNSURE] After a commit, read the rows back, because the platform can add a value.

The same imports showed three more fills that are not dictionary defaults. [TEST]

- A payload with no `sys_created_on` and no `sys_updated_on` gets the commit time in both.
- A missing or empty `sys_name` is computed, for example "Drawer closed".
- A number field with the text `NaN` is stored empty, with no message. Seven `sys_ux_lib_component_attr.order` values of the Drawer file had `NaN`.

Test UIBT-116 adds the list of name fields for a commit. [TEST] Test UIBT-226 corrected two cells of it on 2026-11-28. [TEST]

| Field | After a commit that leaves the field out |
|---|---|
| `sys_ux_client_script_include.api_name` | Shown, not stored. A read gives `global.UIBM T116 IncAuto`. The query `api_name=global.UIBM T116 IncAuto` finds no row. |
| `sys_ux_applicability.api_name` | Shown, not stored. A read gives `global.UIBM T116 Aud`. The query by `api_name` finds no row. |
| `sys_ux_data_broker*.api_name` | Not filled. It stays empty. |
| `sys_ux_page_property.unique_name` | Not filled. It stays empty. |

Both "shown" fields are calculated fields: `sys_dictionary.virtual` is `true`. A read computes `<scope>.<name>`, and a query does not. Only a Table API insert stored the value. So write `api_name` on an include in the payload. Whether a page finds an include by a computed name is not tested. [UNSURE]

**A commit can drop a row and still say "committed" (test UIBT-116).** [TEST] `sys_ux_data_broker` (with its child tables) and `sys_ux_client_script_include` have a unique database index on `api_name`. When a file holds a row whose `api_name` already exists on another row, the preview shows 0 problems. The commit does not write the row. The retrieved set says "committed". The error stands only in `sys_update_set_log` of the local update set: `java.sql.BatchUpdateException: Duplicate entry 'global.UIBM T116 Lanes' for key 'api_name'`. The local update set still holds a `sys_update_xml` row for the missing record. So read `sys_update_set_log` after each commit. Chapter 14, section 14.7, has the detail.

### 16.4.12 Four Share update sets committed as a learning exercise

The owner allowed preview and commit of ServiceNow Share update sets on dev435256 on 2026-11-28. Before that day the rule was: load and preview, never commit a third-party file. Batch "P-share" then committed four Share files, between 16:50 and 16:52 Denver time. [TEST] The instance has UI Builder 30.1.12, family release Brazil. The detail is in `tests/uibt/SHARE-IMPORT/result.md` and `notes/instance/share-import-2026-11-28.md`.

**The pre-check method.** Each file was read as text before the upload. Nothing from a file was run on the computer. The read looked for six kinds of content: a scheduled job, a fix script, an outbound REST or email configuration, a system property, a business rule, and a change to a stock record. A file with one of these was refused. The read also listed every table, every server-side script and every ACL of the file.

**Summary.** [TEST]

| # | Share project | Kind | Export date | Scope | Rows | Server-side script | Preview | Commit | Run time | UI Builder |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Next Experience - Drawer Component | custom component, CLI build (`sys_ux_lib_asset`) | 2025-11-04 | new application `x_363288_uib_drawr` | 20 | none | 3 errors "Could not find a table sys_ux_lib_component_slot this update requires"; all skipped | 17 inserted, 3 skipped | works: renders, closes, 3 slots fill | in the picker with its icon; 3 slots in the tree; no issue |
| 2 | Configure Kanban UI component with dynamic cards and lanes | page with 2 transform data resources and 1 client script | 2023-08-27 | Global | 22 | 2 transform data brokers. "Lanes" updates `incident.state` when a card is moved. | 0 problems | 21 inserted, 1 delete of an absent row | works: 5 lanes with incident cards. A card move was not tested. | opens, no repair prompt; 1 warning; no breakpoint picker; Events tab of the board is empty |
| 3 | Clickable Wrapper Component for UI Builder | custom component, older model (`sys_ux_lib_source_script`) | 2023-12-07 | new application `x_827743_clickab_0` | 10 | none | 0 problems | 10 inserted | works: the click event runs a client script | in the picker (generic icon); slot and event show; no issue |
| 4 | Servicenow Next Experience themes | theme without the link row | 2022-10-15 | Global | 24 | none | 0 problems | 23 inserted, 1 delete of an absent row | no effect: nothing links the theme to the shell | not opened |

None of the four XML files states the release of its source instance.

**Files refused or not chosen, and why.** Five files were refused by the pre-check. A sixth was allowed and not chosen.

| Share project | Why not |
|---|---|
| UI Builder REST API Integration | It holds `sys_rest_message`, `sys_rest_message_fn` and `sys_rest_message_fn_headers` rows. That is an outbound REST configuration. |
| Next Experience UI (Polaris) Theme Pack | It holds two `sys_properties` rows that change the whole instance: `glide.ui.polaris.theme.custom` and `glide.ui.polaris.dark_themes_enabled`. |
| Next Experience / Polaris - Red Dark Mode | Its `m2m_theme_style` row adds a style to the stock theme "Polaris". File 4 makes its own theme and touches no stock theme. |
| Switch to Service Operation Workspace from Incident | One `sys_ui_action` on the task table `incident`, in the scope of a store application (`sn_sow_inc`). |
| Esignature Approvals for Workspaces | A client-callable script include with access `public`, a UI page with a stock name, and an ACL. It is not small and not about UI Builder. |
| Domain hierarchy view in Workspace | No server script. Its route needs Service Operations Workspace, and it is from 2026. So it teaches less about upgrades than the Kanban file of 2023. |

**Lessons.** [TEST]

1. **A `table_not_found` preview error offers only "Skip remote update", and the rest commits.** The Drawer file is newer than the instance. Its CLI build of 2025 writes three rows of `sys_ux_lib_component_slot`. The preview gives one error for each row and hides the commit button until each error is handled. After three skips the other 17 rows commit. The retrieved set counts the skipped rows as "Collisions". So a component built with a current CLI cannot be installed on this instance as a clean update set.
2. **The table `sys_ux_lib_component_slot` does not exist on this release.** The Table API answers "Invalid table". The tables with this name prefix here are `sys_ux_lib_component`, `sys_ux_lib_component_attr`, `sys_ux_lib_component_prop`, `sys_ux_lib_component_action`, `sys_ux_lib_component_endpoint` and `sys_ux_lib_component_m2m_asset`. UI Builder 30.1.12 reads the slots from `sys_ux_macroponent.root_component_definition`, for example `{"availableSlots":["header","content","footer"]}`. The skipped slot rows are not missed. On a release that has the slot table, the three rows would be missing if someone moved the committed local set on.
3. **A preview does not look inside JSON.** The Kanban page names a store component, an app shell, two data brokers and a client script inside `composition` and `data`. The preview reported 0 problems without checking any of them.
4. **Old page shapes still run, and UI Builder opens them with no repair prompt.** The Kanban page of 2023 has all of these: composition nodes with 13 keys; no `form_factors`, `keyboard_shortcuts` or `style_config` column in the payload; layout `version` `3.0.0`; `root_component_config` `{ }`; Java-style JSON text; `landing_path` with the full path; `unique_name` without the `.global.` part; a screen `label` of the type `TRANSLATION_LITERAL`. The page rendered five lanes with incident cards. Section 16.9.16 lists what the editor shows differently.
5. **About `landing_path`.** The Share experience keeps `landing_path` = `now/kanban-board-project/home`. The page was opened at the full URL `/now/kanban-board-project/home`, and it rendered. The import notes do not say that the bare URL `/now/kanban-board-project` was opened. Test UIBT-138 wrote a full path on a new experience and opened the bare URL: it landed on "Page not found". So the old value does not stop the page at its full URL. It is not proof that the full-path form lands. Write the `route_type` only (chapter 3, section 3.5).
6. **Component drift is silent.** Section 16.9.16 has the three kinds: removed and added properties, a deprecated event row, and a hidden event mapping.
7. **`overrides.layout` on a parent with named slots empties the slots.** The first hand-made test page wrote the children with `overrides.composition` and an `overrides.layout` on the Drawer node and on the Clickable Wrapper node. Every slot was empty at run time. The run time put all children into one `sn-layout` element with no `slot` attribute. After a PATCH that removed `overrides.layout`, every slot filled. This is a test on a hand-made page. What the builder writes for such a parent is not tested. [UNSURE] Chapter 4, section 4.17, has the rule.
8. **The event of a custom component is addressed as `<scope name>.<sys_ux_event.event_name>`**, for example `x_827743_clickab_0.CLICKABLE_WRAPPER#CLICKED`. The mapping also carries the `sys_ux_event` sys_id in `sourceEventSysId` and `sourceEventDefinition.id`. That mapping ran and showed in the Events tab.
9. **The id of a component macroponent can be computed**: `md5("tectonic-mvp:<tag>:macroponent")`. This held for the 2023 component and the 2025 component.
10. **A theme set alone has no effect.** File 4 has the theme, its styles and their links. It has no `m2m_app_theme` row. It imports clean and changes nothing (chapter 11, section 11.13.11).
11. **`mutates_server_data` is not enforced.** The "Lanes" transform says `false` and updates incidents. A checker should read transform scripts for `update()`, `insert()` and `deleteRecord()`.
12. **A `DELETE` row for a record that never existed here is harmless.** Two files carry one each. The preview marks them `commit` / `delete` with no problem.
13. **Two fields got values that the payload lacks**: `sys_security_acl.decision_type` = `allow` and `sys_app.license_model` = `none`. Test UIBT-F2 found the cause for `decision_type`. [TEST] The commit stores the field empty. The script action "Update ACL default decision_type" sets `allow` about 10 seconds later (section 16.4.11). So the result of test UIBT-104 holds: a commit applies no dictionary default. `sys_app.license_model` was not looked into. [UNSURE]
14. **Three ACLs and five `sys_security_acl_role` rows committed with no elevated role**, as in test UIBT-23-XML. Two of the ACLs are execute ACLs of the type `ux_data_broker`.
15. **`readEvaluationMode` `EAGER` with state-bound inputs gives an editor warning.** The text is: "This data broker is not eligible for early evaluation with its current configuration."

Two facts about the retrieved set form are new. The retrieved set keeps the `sys_id` of the file, and its "Loaded" date is the date in the file, not the day of the upload. The button "Commit Update Set" has no fixed element id on this release. Test PV110-T11 saw the date again: "Loaded" and `sys_created_on` of the retrieved set show the time when the file was made, not the time of the upload. [TEST]

**What stays on the instance.** The four sets were not backed out. To back out, use "Back Out" on each local update set, in the reverse order of the commits (4, 2, 3, 1). Until the Kanban set is backed out, the page `/now/kanban-board-project/home` is open to the roles `canvas_user` and `itil`. **A card drag on that page changes `incident.state`.** No card was moved in the test. Chapter 0 lists the records.

Not tested, so not known: a card move on the Kanban page; a Save in UI Builder on the Kanban page; the theme linked to the shell; any second release. [UNSURE]

## 16.5 What a complete export must include

This list comes from nine shared apps with pages, and from our test. [SHARE] [TEST]

### 16.5.1 Always present for a new experience

| # | Record | Count | Key fields | Evidence |
|---|---|---|---|---|
| 1 | `sys_ux_page_registry` | 1 | `path`, `title`, `root_macroponent`, `admin_panel`, `admin_panel_table`, `parent_app`, `active` | [SHARE] [TEST] |
| 2 | `sys_ux_app_config` | 1 | `name`, `landing_path`, `active`, `encode_query_string` | [SHARE] [TEST] |
| 3 | `sys_ux_app_route` | 1 per page | `app_config`, `route_type`, `screen_type`, `parent_macroponent` | [SHARE] [TEST] |
| 4 | `sys_ux_screen_type` | 1 per page | `name` | [SHARE] [TEST] |
| 5 | `sys_ux_screen` | 1 per variant | `app_config`, `screen_type`, `macroponent`, `parent_macroponent`, `order` | [SHARE] [TEST] |
| 6 | `sys_ux_macroponent` | 1 per variant | See chapter 4 | [SHARE] [TEST] |
| 7 | `sys_uib_screen_test_values` | 0 to 2 per screen | `screen` | [SHARE] [TEST] |
| 8 | `sys_security_acl` of type `ux_route` | 1 per experience | `name`, `operation=read`, `type` | [SHARE] [TEST] |
| 9 | `sys_security_acl_role` | 1 or more per ACL | `sys_security_acl`, `sys_user_role` | [SHARE] [TEST] |
| 10 | `sys_ux_page_property` `chrome_header`, `chrome_footer` | 1 each | `page`, `name`, `type=json`, `value` | [TEST] |

The smallest shared app has 8 UX rows. It is the REST API Integration app. [SHARE]
Two shared apps ship no route ACL. [SHARE]
8 route ACLs exist in 6 shared apps. [SHARE]

The route ACL name follows the scope. [SHARE] [TEST]

| Scope | `sys_ux_page_registry.path` | `sys_security_acl.name` | Evidence |
|---|---|---|---|
| Global | `uibm-uib-global` | `now.uibm-uib-global.*` | [TEST] |
| Global | `rest-api` | `now.rest-api.*` | [SHARE] |
| `x_906694_tt10` | `uibm-uib-scoped` | `x.906694.uibm-uib-scoped.*` | [TEST] |
| `x_1738992_forge` | `forge` | `x.1738992.forge.*` | [SHARE] |
| `x_snc_agentpad` | `agent-scratchpad` | `x.snc.agent-scratchpad.*` | [SHARE] |
| `x_1183263_servic_0` | `cafteria-management-workspace` | `x.1183263.cafteria-management-workspace.*` | [GH] |

The last row is from the Cafeteria Management app on GitHub. The spelling "cafteria" is the author's. [GH]
The user `system` created that ACL, with `decision_type=allow` and `admin_overrides=true`. Its role is `canvas_user`. [GH]
The row `x_snc_agentpad` does not fit a simple rule of scope prefix and vendor code. Chapter 18 gives the full naming rule. [UNSURE]

`sys_security_acl.type` is `b9eb8a1b873303002941b53046cb1234`, with the display value `ux_route`. [SHARE] [TEST]
Chapter 15 describes these ACLs.

### 16.5.2 Present when a feature is used

| Feature | Records to include | Evidence |
|---|---|---|
| Client script on a page | `sys_ux_client_script`, one per script and one per scripted property value | [SHARE] |
| Shared client code | `sys_ux_client_script_include` | [SHARE] |
| Link to a page, or a modal opened from a page | 2 `sys_ux_event` relay rows per page, plus `sys_ux_screen.event_mappings` | [SHARE] |
| Custom page event | `sys_ux_event`, plus its id in `sys_ux_macroponent.handled_events` or `sys_ux_macroponent.dispatched_events` | [SHARE] |
| Server-side data resource | `sys_ux_data_broker_transform`, plus 1 `sys_security_acl` (type `ux_data_broker`, operation `execute`), plus `sys_security_acl_role` rows | [SHARE] |
| REST data resource | `sys_ux_data_broker_rest`, plus the same ACL pair | [SHARE] |
| Header, footer, toolbar settings | `sys_ux_page_property` rows `chrome_header`, `chrome_footer`, `chrome_toolbar` | [SHARE] |
| Workspace lists | `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability`, `sys_ux_applicability_m2m_list` | [SHARE] |
| Audience on a variant | `sys_ux_applicability`, `sys_ux_applicability_m2m_screen` | [SHARE] |
| Category in the app list | `sys_ux_registry_m2m_category` | [SHARE] |
| Theme | `sys_ux_theme`, `sys_ux_style`, `m2m_theme_style`, `m2m_style_asset`, `m2m_app_config_theme`, `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset` | [SHARE] |
| Card lists and their actions | The 7 `sys_ux_composite_*` tables, `sys_ux_predicate_m2m_action_assignment`, `sys_declarative_action_payload_*`, `sys_ux_addon_event_mapping` | [SHARE] |
| Dashboard component default | `par_dashboard`, `par_dashboard_tab`, `par_dashboard_canvas`, `par_dashboard_widget`, `par_dashboard_visibility` | [SHARE] |
| Scoped app | `sys_app`, `sys_scope_privilege`, `sys_user_role`, `sys_app_application`, `sys_app_module` | [SHARE] |
| A classic dashboard next to the app | `pa_dashboards`, `pa_tabs`, `pa_m2m_dashboard_tabs` | [GH] |
| Data rows that must ship with the app | `sys_metadata_link`, one row per data row | [GH] |
| A dashboard that a user made and shared | `sys_ux_app_route` with an empty `app_config`, plus `sys_ux_route_permission` rows | [GH] |
| A dismissed Builder Assistant warning | `sys_ux_diagnostic_rule_dismiss`. A page works without it. | [GH] |

All 20 real transform and REST brokers in the shared files have their `ux_data_broker` ACL in the same file. [SHARE]

**Classic dashboards.** The 911 Dispatcher Workspace repository ships one `pa_dashboards` row, one `pa_tabs` row and one `pa_m2m_dashboard_tabs` row. [GH]
It ships them next to its `par_dashboard*` rows. [GH]
One shared app holds `sys_scope_privilege` rows for `pa_dashboards`, `pa_dashboards_permissions`, `pa_m2m_dashboard_tabs` and `pa_tabs`. [SHARE]
No source in the notes shows a UI Builder page that points to a `pa_dashboards` row. [UNSURE]

**`sys_metadata_link`.** This table has the label "Metadata Snapshot". It extends `sys_metadata`. [PDI]
One row wraps one row of a table that is not an application file. So the data row ships with the app. [GH]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_metadata_link.tablename` | string | The table of the wrapped row. | `x_snc_911_operat_0_emergency_service_type` [GH] |
| `sys_metadata_link.documentkey` | char | The sys_id of the wrapped row. | `d8d1d91f47b9351008d27748c26d43ef` [GH] |
| `sys_metadata_link.directory` | string | The folder name in source control. | `update` [GH] |
| `sys_metadata_link.payload` | string | The wrapped row as a full `record_update` document, inside CDATA. | See below. [GH] |

```xml
<record_update table="sys_metadata_link">
    <sys_metadata_link action="INSERT_OR_UPDATE">
        <directory>update</directory>
        <documentkey>d8d1d91f47b9351008d27748c26d43ef</documentkey>
        <payload><![CDATA[<?xml version="1.0" encoding="UTF-8"?><record_update table="x_snc_911_operat_0_emergency_service_type">
    <x_snc_911_operat_0_emergency_service_type action="INSERT_OR_UPDATE">
        <emergency_service_required>fire</emergency_service_required>
        ...
    </x_snc_911_operat_0_emergency_service_type>
</record_update>
]]></payload>
        <sys_class_name>sys_metadata_link</sys_class_name>
        ...
        <sys_update_name>sys_metadata_link_ebdf5193477d351008d27748c26d43ef</sys_update_name>
    </sys_metadata_link>
</record_update>
```

- The 911 Dispatcher Workspace repository holds 28 such files. The Conference Notes repository holds 4. [GH]
- The PDI holds 31 rows. All have `directory=update`. [PDI]
- Their `tablename` values include `par_dashboard_user_metadata`, `sys_decision_question` and `sn_devstudio_user_preferences`. [PDI]
- The collection attributes of the table hold `update_synch=true`. [PDI]

So this table could ship rows of the 12 data tables in 16.2.2 with an app.
Test UIBT-131 tested it with a UX data table. [TEST]

- A `sys_metadata_link` row whose `payload` holds the full `record_update` document of a `sys_ux_metrics_app` row was committed by update set. The preview showed 0 problems.
- The commit created the link row in the scope `x_906694_tt10`. It also created the wrapped data row, with the `sys_created_on` of the payload.
- The link row is an application file of the scope. The update set of the app captures it, with the type "Metadata Snapshot".
- A Table API insert of a link row leaves `payload` EMPTY. The platform does not build the snapshot on a plain insert. Such a row would carry no data to another instance. So a generator must write the payload itself.
- An app publish and a source control export with the link row were not run. [UNSURE]
- A Fluent install does the same as a commit (test UIBT-226). [TEST] A `Record()` on `sys_metadata_link` with a payload installed. The install created the wrapped `sys_ux_metrics_app` row "UIBM T226 linked by Fluent", with the `sys_created_on` of the payload. So a `sys_metadata_link` row ships a data row with a Fluent app too.

**`sys_ux_lib_asset` outside components.** One GitLab repository holds six `sys_ux_lib_asset` rows with no component record. [GH]
They are the build output of a UI page made with React. Their names follow `<scope>/<page>/main.js` and `<scope>/<page>/main.js.map`. [GH]
A `sn_glider_source_artifact_m2m` sibling links each row to a `sn_glider_source_artifact` row. [GH]
So an export tool must not treat every `sys_ux_lib_asset` row as part of a UI Builder component. [GH]

### 16.5.3 Never present in the shared files

None of the 27 files holds these tables. [SHARE]

- `sys_ux_data_broker_graphql`
- `sys_ux_data_broker_composite`
- `sys_ux_controller*`
- `sys_ux_macroponent_preset`
- `sys_uib_template*`
- `sys_ux_screen_condition`
- `sys_ux_extension_point`
- `sys_aw_*`

The pages use platform GraphQL brokers, composite brokers and controllers by sys_id only. [SHARE]
Community Git repositories do hold hand-made `sys_ux_data_broker_graphql` rows. [GH]

### 16.5.4 Scope privileges come from server code

The shared apps ship 64 `sys_scope_privilege` rows. All have `status=allowed`. [SHARE]
A `sys_scope_privilege` row records that one scope may use a table or API of another scope.
All of these rows come from server scripts in transform brokers and script includes. [SHARE]
No row comes from the UX records themselves. [SHARE]
A page that uses only platform data resources ships no `sys_scope_privilege` row. [SHARE]
Our Fluent install made 0 `sys_scope_privilege` rows. [TEST]
The install itself makes none, but the first cross-scope write at run time can make them. [TEST] In prompt v1.2 test T4 (2026-11-29, `tests/prompt-v1.2/T4/C2/result.md`), a mutating broker in `x_906694_uibm_t4` inserted an `incident`. That first insert made 3 `sys_scope_privilege` rows, all with status "allowed". The table `incident` had an empty `sys_db_object.access`, and the write still worked.
Prompt v1.3 test T4 (2026-11-30, `tests/prompt-v1.3/T4/C/result.md`) names the 3 rows. [TEST] The first insert from the broker in `x_906694_uibm_w4` into the Global table `incident`, as admin, made these rows, all with status "allowed":

| `target_name` | `operation` |
|---|---|
| `GlideRecord.setValue` | `execute` |
| `GlideRecord.insert` | `execute` |
| `incident` | `create` |

**A game made nine rows (test OPS-1).** [TEST] At its first server calls the platform wrote eight `sys_scope_privilege` rows for the app by itself. They were for `RESTAPIRequest`, `RESTAPIRequestBody`, the string utilities of the Glide API, `GlideRecord.setValue` and others. A ninth row came later, from a part that the first run did not reach. The value of `sys_app.runtime_access_tracking` was `permissive`. The first use of such a call shows a blue message line to the user who starts it.

So run every server feature once on the development instance. Then read `sys_scope_privilege` with `source_scope` = the app, and put each row in the package, with its own sys_id. With another sys_id the row of the platform blocks the row of the package at the next install (chapter 13, section 13.10.5). [TEST AD2027] In Fluent:

```js
CrossScopePrivilege({ $id: Now.ID['priv_gr_insert'], operation: 'execute', status: 'allowed',
  targetName: 'GlideRecord.insert', targetScope: 'global', targetType: 'scriptable' });
```

In place of `priv_gr_insert`, write the sys_id of the row that the platform made.

We did not test an app without the rows on an instance that enforces them. A refusal there is likely. [UNSURE]

## 16.6 Typical import failures

No source in the notes shows a failed commit with its error text.
Our own 30 imports did not fail either, not even with broken page JSON (section 16.4.9). [TEST]
This section lists what the shared files show would break, and what speakers report.

### 16.6.1 References to platform records

A UX app always points to records that are not in its own file. [SHARE]
These exist on every instance that has UI Builder. They cause no failure.

| Field | Outside id | Record |
|---|---|---|
| `sys_ux_macroponent.extends` | `19be392623033300f4b4c50947bf65ba` | Page Template [SHARE] [TEST] |
| `sys_ux_page_registry.root_macroponent`, `sys_ux_app_route.parent_macroponent`, `sys_ux_screen.parent_macroponent` | `c276387cc331101080d6d3658940ddd2` | Workspace App Shell [SHARE] [TEST] |
| The same three fields | `b66bf1075b31101016fd7c1bf481c7a7` | Portal App Shell [SHARE] |
| The same three fields | `76a83a645b122010b913030a1d81c780` | UXR Base Experience Shell [SHARE] |
| `sys_ux_page_registry.parent_app` | `c86a62e2c7022010099a308dc7c26022` | Unified Navigation app shell, a `sys_ux_app` row [SHARE] [TEST] |
| `sys_ux_registry_m2m_category.experience_category` | `afb4e3e173322010f0ca1e666bf6a726` | Workspace [SHARE] |
| `sys_security_acl.type` | `b9eb8a1b873303002941b53046cb1234` | `ux_route` [SHARE] [TEST] |
| `sys_security_acl.type` | `6d9c40e9531210101cb3ddeeff7b12f6` | `ux_data_broker` [SHARE] |
| `sys_security_acl_role.sys_user_role` | `8536f54bc713330072b211d4d8c26080` | `canvas_user` [SHARE] [TEST] |
| `sys_security_acl_role.sys_user_role` | `282bf1fac6112285017366cb5f867469`, `2831a114c611228501d4ea6c309d626d` | `itil`, `admin` [SHARE] |

The page JSON also points out of the file: component ids, data resource ids, event ids and layout template ids. [SHARE]
One shared app uses 104 distinct component ids. [SHARE]
The record with sys_id `c276387cc331101080d6d3658940ddd2` had the name "Agent Workspace App Shell" in 2022 files. [SHARE]
It has the name "Workspace App Shell" in later files. The sys_id did not change. [SHARE]
The PDI shows a second rename. The record `b66bf1075b31101016fd7c1bf481c7a7` has the name "Portal App Shell (Deprecated)" there. [PDI]
So a `display_value` attribute in a payload can differ from the name on the target. The sys_id is the key.

Platform sys_ids in community files come from many releases. [GH]
A writer should check each one on the target instance before use.

### 16.6.2 References that need a store app or plugin

These references break when the target instance lacks the product. [SHARE]

| Shared app | Field | Needs |
|---|---|---|
| Domain List Viewer | `sys_ux_app_route.app_config` and `sys_ux_screen.app_config` = `4d69d0ed73c4301045216238edf6a7ea` | Service Operations Workspace |
| Domain List Viewer, Dev Base | `sys_ux_macroponent.bundles[].definitionId` = `69785d8f4725211030576848946d43e3`, a controller id and two preset ids | The list bundle |
| Agent Scratchpad, Mindful Workspace | `sys_ux_app_route.app_config` = `f224e5a3530210102c30ddeeff7b128d` and two `parent_macroponent` ids | CSM/FSM Configurable Workspace |
| Esign Approvals | `sys_ux_m2m_action_layout_item.ux_form_action_layout`, `sys_ux_m2m_action_assignment_action_config.action_configuration`, `sys_declarative_action_assignment.view` | Service Operations Workspace |
| Dashboards and Reports Manager | 10 `sys_ux_screen.macroponent` values, one `sys_ux_client_script.includes` value, `par_dashboard_widget.component` | Platform workspace pages and components |
| Forge IDE | `sn_codesearch_table` rows, a REST path, privileges on `sn_aia_agent` | Code Search and other apps |

The notes do not show the preview error for these cases. [UNSURE]

### 16.6.3 Defects found in real shared files

| # | Defect | Effect | Evidence |
|---|---|---|---|
| 1 | Page JSON names 7 client script sys_ids that the file does not ship. | The page keeps a dangling `clientScript.sysId`. The export shows no error. | [SHARE] |
| 2 | Two `chrome_footer` page properties belong to other experiences. | The import adds or replaces footer settings of unrelated experiences. | [SHARE] |
| 3 | A child set ships the whole `chrome_toolbar` property of a store workspace. | The import replaces the store toolbar. The value also holds an instance-only `configId`. | [SHARE] |
| 4 | 4 of 10 `sys_ux_predicate_m2m_action_assignment` rows have an empty `declarative_action_assignment`. | The link rows do nothing. | [SHARE] |
| 5 | 17 `DELETE` rows remain from the author's edits. | The import deletes by sys_id on the target. | [SHARE] |
| 6 | `sys_uib_screen_test_values.macroponent_config` holds a sample record id from the source instance. | No effect at run time. | [SHARE] |
| 7 | A test value holds a third-party URL. | No effect at run time. | [SHARE] |

Defect 3 shows a general rule.
A `sys_ux_page_property` value is one JSON document.
To add one toolbar button, the author must write the whole property again. [SHARE]

### 16.6.4 Failures that speakers report

- An app moved to another instance or release lost a click that opened a modal. [VID cdXXnohwDyY 6:08]
- In the same app, the developer could not select or delete an imported repeater. [VID cdXXnohwDyY 6:08]
- A stale UI Builder store app gave "invalid table name" when a developer created a dashboard-template page. [VID BbkUbv8BfAI 28:29]
- A clone overwrites plugin versions on the target. [VID DRFW2SRc2c8 29:51]
- Clones need data preservers for themes. [VID enjB3abGMjs 45:15]
- Third-party components arrive by update set with the usual steps: Preview, resolve, Commit. [VID ARmEdC5sf7U 0:49]
- One presenter thinks normal scoped-app migration moves custom components. He did not test it. [UNSURE] [VID CdFnaYehZPQ 42:46]
- Compiled components can move by update set. [VID aq5Ww9NPXEc 32:34]

### 16.6.5 A copy script that leaves broken links

One shared file holds a UI action that copies a page. [SHARE]
Its name is "Duplicate Page & Variants". It runs on `sys_ux_app_route`. [SHARE]
It copies records in this order. [SHARE]

1. `sys_ux_macroponent`
2. `sys_ux_client_script` rows of that macroponent
3. `sys_ux_screen`
4. `sys_ux_screen_type`
5. `sys_ux_app_route`, with `_copy` added to `route_type`

The order shows the reference chain.
`sys_ux_app_route.screen_type` and `sys_ux_screen.screen_type` point to `sys_ux_screen_type`. [SHARE]
`sys_ux_screen.macroponent` and `sys_ux_client_script.macroponent` point to `sys_ux_macroponent`. [SHARE]

Reading the code shows what the copy misses. We did not run the script. [SHARE]

- The copied scripts get new sys_ids. The copied `composition`, `data` and `internal_event_mappings` still hold the old `clientScript.sysId` and `scriptSysId`.
- The script does not copy `sys_ux_event` relay rows, `sys_uib_screen_test_values`, `sys_ux_addon_event_mapping`, nested routes or ACLs.
- `sys_ux_screen.event_mappings` still names the relay events of the source page.

Any tool that copies or writes pages must rewrite the sys_ids inside the JSON fields.

### 16.6.6 A template copy brings rows of another app

The Cafeteria Management app on GitHub shows what "Copy contents" of a page template writes. [GH]
The app has two pages that its author copied from templates: a list page and a record page. [GH]
UI Builder made a deep copy and pointed the inner references to the new rows. [GH]

| What the copy does | Effect on an export | Evidence |
|---|---|---|
| The macroponent and each client script get new sys_ids. The JSON in the copy points to the new ids. | The export is complete for scripts. | [GH] |
| UI Builder copies the `sys_ux_addon_event_mapping` rows into the app. `source_da` still points to declarative actions of the platform. | The app owns mappings for Change, Knowledge and Problem task actions. | [GH] |
| UI Builder copies the routes inside the page viewport. `screen_type` still points to screen collections of the platform. | The export depends on platform rows. | [GH] |
| One copied route keeps `app_config` = `4d69d0ed73c4301045216238edf6a7ea`, which is Service Operations Workspace. Another has an empty `app_config`. | The export needs Service Operations Workspace on the target. | [GH] |
| Event names keep the sys_id of the template macroponent. The copy makes no `sys_ux_event` row. | `handled_events` and `dispatched_events` point to platform events. | [GH] |
| The viewport names the default route `list_modal_page`. The app has no route with that `route_type`. | It is not known whether the route resolves at run time. [UNSURE] Test UIBT-117 did not settle it: a hand-made Viewport Modal did not open in two tries. The component "Viewport Modal" declares no property `defaultRoute` on dev435256. [PDI] | [GH] |

So `sys_ux_app_route.app_config` can be empty or can name another app on a nested route. [GH]
The same repository holds stale references that export with no error. [GH]

- One `sys_uib_screen_test_values` row and one `sys_ux_screen` row point to a screen collection that has no route. [GH]
- A source control export has no integrity check. A test that only imports the files does not find a missing route. [GH]

### 16.6.7 Records by builder step, from a repository

The same repository confirms the record sets of 16.3.1 with time stamps. [GH]
Records of one step have the same second, or the next second, in `sys_created_on`. [GH]

| Step in UI Builder | Records | Evidence |
|---|---|---|
| New experience | `sys_ux_page_registry` and `sys_ux_app_config`, then the `ux_route` ACL and its role row by user `system`, then `chrome_header` and `chrome_footer` | [GH] [TEST] |
| New page from scratch | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` | [GH] [TEST] |
| New variant | `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` | [GH] |
| Delete a variant | Deleted record files for the same three records. The route and the screen collection stay. | [GH] |
| Audience on a variant | One `sys_ux_applicability_m2m_screen` row | [GH] |
| Save experience settings with side navigation | `chrome_toolbar`, `globalSearchDataConfigId` and `m2m_app_config_theme` appear. `chrome_header` and `chrome_footer` change. | [GH] |

The last row is an inference from one shared second in the time stamps. [UNSURE]
The `m2m_app_config_theme` row has an empty `theme`. It holds only `ux_app_configuration` and `order=0`. [GH]
Section 16.7.2 describes the deleted record files.

## 16.7 Source control and the application repository

### 16.7.1 The source control layout

Source control stores one custom app in a Git repository.
Three exported apps on GitHub show the layout. [GH]

```
<repo>/sn_source_control.properties      -> "path=<sys_app sys_id>"
<repo>/<sys_app sys_id>/sys_app_<sys_id>.xml
<repo>/<sys_app sys_id>/update/<table>_<sys_id>.xml
<repo>/<sys_app sys_id>/author_elective_update/<table>_<sys_id>.xml
<repo>/<sys_app sys_id>/dictionary/<table_name>.xml
<repo>/<sys_app sys_id>/checksum.txt
<repo>/<sys_app sys_id>/README.md
```

- `update/` holds one record per file. [GH]
- The `dictionary/` folder is absent in one of the three repositories. [GH]
- Each record file has the same `record_update` wrapper as an update set payload. [GH]
- A reference field carries the sys_id as text and a `display_value` attribute. [GH]
- Dictionary records use other file names: `sys_dictionary_<table>_<element>.xml`, `sys_documentation_<table>_<element>_en.xml`, `sys_ui_list_<table>_<view>.xml`, `sys_choice_<table>_<element>.xml`. [GH]

A real record file starts like this. [GH]

```xml
<?xml version="1.0" encoding="UTF-8"?><record_update table="sys_ux_app_route">
    <sys_ux_app_route action="INSERT_OR_UPDATE">
        <app_config display_value="U&amp;I Conference notes App Config">074dfba3440f42107ea67b33b7086b10</app_config>
        <fields>table,sysId</fields>
        <name>Contact entry</name>
        ...
        <sys_package display_value="BAM - You &amp; I Builder Live! Conference Notes" source="x_snc_bam_you_i_0">69fa6ee3838742107d786970ceaad318</sys_package>
        <sys_scope display_value="...">69fa6ee3838742107d786970ceaad318</sys_scope>
        <sys_update_name>sys_ux_app_route_05eee970c35d5210bbce341d05013110</sys_update_name>
```

The file has line breaks and indents. The update set payload has none. [GH] [TEST]

The branch name can hide an app.
One repository on GitHub has a default branch with the name `undefined`, and that branch holds no files. [GH]
Its app is on the branch `sn_instances/dev260974`, which holds 302 files. [GH]
The second part of that branch name is the name of the source instance. [GH]
So a reader of a source control repository should list all branches before a search for app files.
We did not test which setting gives a branch this name. [UNSURE]

### 16.7.2 Deleted records in source control

The folder `author_elective_update/` holds deleted records in the community repositories. [GH]
Almost every file there is a tombstone. A tombstone is a file that marks a deleted record.
It holds the last version of the record, then a `sys_update_version` with `action=DELETE`, then a `sys_metadata_delete` row. [GH]

| Repository | Files in `author_elective_update/` | With `sys_metadata_delete` |
|---|---|---|
| UKHomeOffice__CDIO_Dashboard | 1074 | 1074 [GH] |
| JoaPul__freelance-platform | 189 | 187 [GH] |
| MarcMouries__UIB-Examples | 145 | 144 [GH] |
| kunalkhatri__loop91-ui-components | 80 | 80 [GH] |
| ServiceNowNextExperience__photobooth-uic-camera | 40 | 40 [GH] |
| dylanlindgren__nextform | 18 | 18 [GH] |
| dylanlindgren__declarative-actions-demo | 17 | 17 [GH] |

The end of one such file reads like this. [GH]

```
<sys_update_version> action = DELETE ; state = previous ; type = UX Form Actions Layout ; source_table = sys_update_set
<sys_metadata_delete> sys_db_object = sys_ux_form_action_layout ; sys_metadata = 902a570547e731109387b979316d4388
```

So source control ships a delete as a `sys_metadata_delete` record. [GH]
A reader must not count files in `author_elective_update/` as live records. [GH]

**The parts of a tombstone.** The Cafeteria Management app on GitHub holds the tombstone of a deleted page variant. [GH]
The file is `author_elective_update/sys_ux_screen_ec6568e1536552109dac70c0a0490efb.xml`. [GH]
It has three children inside one `record_update` element. [GH]

| # | Child element | `action` attribute | What it holds |
|---|---|---|---|
| 1 | `<sys_ux_screen>` | `DELETE` | The last field values of the deleted record. [GH] |
| 2 | `<sys_update_version>` | `INSERT_OR_UPDATE` | The version row of the delete. Its field `action` is `DELETE`. [GH] |
| 3 | `<sys_metadata_delete>` | `INSERT_OR_UPDATE` | The row that marks the record as deleted. [GH] |

The second and third children read like this. The payload text is cut. [GH]

```xml
<sys_update_version action="INSERT_OR_UPDATE">
    <action>DELETE</action>
    <application display_value="Cafeteria Management">6b1ca64953e156109dac70c0a0490e71</application>
    <file_path/>
    <instance_id>c2753d6f1be54e9839a54089bd4bcb8e</instance_id>
    <instance_name>dev260974</instance_name>
    <name>sys_ux_screen_ec6568e1536552109dac70c0a0490efb</name>
    <payload>...</payload>
    <payload_hash>287810002</payload_hash>
    <record_name>Default</record_name>
    <reverted_from/>
    <source>c7822b09532596109dac70c0a0490e2c</source>
    <source_table>sys_update_set</source_table>
    <state>previous</state>
    ...
    <type>UX Screen</type>
    <update_guid>6236c1312ba51210ee2b4f70a084cffd</update_guid>
    <update_guid_history>6236c1312ba51210ee2b4f70a084cffd:287810002,6c6568e1a2655210f20e8402a79e0bfe:-1744682669</update_guid_history>
</sys_update_version>
<sys_metadata_delete action="INSERT_OR_UPDATE">
    <sys_audit_delete/>
    <sys_class_name>sys_metadata_delete</sys_class_name>
    <sys_created_by>admin</sys_created_by>
    <sys_created_on>2024-10-30 05:51:43</sys_created_on>
    <sys_db_object display_value="" name="sys_ux_screen">sys_ux_screen</sys_db_object>
    <sys_id>8cd0d1ce8eb542749c2fb96b9c39ec90</sys_id>
    <sys_metadata>ec6568e1536552109dac70c0a0490efb</sys_metadata>
    <sys_mod_count>0</sys_mod_count>
    <sys_name>Default</sys_name>
    <sys_package display_value="Cafeteria Management" source="x_1183263_servic_0">6b1ca64953e156109dac70c0a0490e71</sys_package>
    <sys_parent/>
    <sys_policy/>
    <sys_scope display_value="Cafeteria Management">6b1ca64953e156109dac70c0a0490e71</sys_scope>
    <sys_scope_delete display_value="">91531141ed7047a286471d8a9d308001</sys_scope_delete>
    <sys_update_name>sys_ux_screen_ec6568e1536552109dac70c0a0490efb</sys_update_name>
    <sys_update_version display_value="sys_ux_screen_ec6568e1536552109dac70c0a0490efb">2e36c13153a512109dac70c0a0490efd</sys_update_version>
    <sys_updated_by>admin</sys_updated_by>
    <sys_updated_on>2024-10-30 05:51:43</sys_updated_on>
</sys_metadata_delete>
```

Points to read from this file:

- The tombstone keeps the file name of the live record. Only the folder changes. [GH]
- `sys_metadata_delete.sys_update_name` equals the `sys_update_name` of the deleted record. [GH]
- `sys_metadata_delete.sys_metadata` holds the sys_id of the deleted record as text. [GH]
- `sys_metadata_delete.sys_db_object` holds the table name, not a sys_id. [GH]
- `sys_update_version.update_guid_history` lists pairs of `update_guid` and `payload_hash`. [GH]
- `sys_update_version.instance_name` names the instance where the delete happened. [GH]

**The table `sys_metadata_delete`.** Its label is "Deleted Application File". It extends `sys_metadata`. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_metadata_delete.sys_metadata` | string | The sys_id of the deleted application file. [PDI] [GH] |
| `sys_metadata_delete.sys_db_object` | reference to `sys_db_object` | The table of the deleted file. [PDI] |
| `sys_metadata_delete.sys_update_version` | reference to `sys_update_version` | The version row of the delete. [PDI] |
| `sys_metadata_delete.sys_parent` | reference to `sys_metadata` | Empty in the sample. [PDI] [GH] |
| `sys_metadata_delete.sys_scope_delete` | reference to `sys_metadata_delete` | Filled in the sample. Its meaning is not confirmed. [PDI] [UNSURE] |
| `sys_metadata_delete.sys_audit_delete` | reference to `sys_audit_delete` | Empty in the sample. [PDI] [GH] |

The PDI holds 11 `sys_metadata_delete` rows for UX tables. [PDI]
7 are for `sys_ux_client_script`, 2 for `sys_ux_screen_type` and 2 for `sys_ux_app_route`. [PDI]
The user `maint` created the newest ones, in store app scopes such as `sn_upgrade_mgmt` and `sn_vsc`. [PDI]
So store apps ship deletes of UX records in this form too. [PDI]
Our own UI Builder tests deleted no record, so they made no row. [TEST]

**Deletes by builder step.** The Cafeteria Management app shows what one UI Builder step deletes. [GH]

- A delete of a page variant makes three tombstones: `sys_ux_screen`, `sys_uib_screen_test_values` and `sys_ux_macroponent`. [GH]
- The first two have the delete time `05:51:43`. The macroponent has `05:51:46`. [GH]
- The `sys_ux_app_route` row and the `sys_ux_screen_type` row of the page stay. [GH]
- A deleted audience leaves one `sys_ux_applicability` tombstone. [GH]

**Not every file is a tombstone.** The same app has 56 files in `author_elective_update/`. [GH]
53 are tombstones. 3 are live `sys_choice` files with `INSERT_OR_UPDATE`. [GH]
In another repository 6 of 44 files there have no delete row. [GH]
So the safe test for a tombstone is the `sys_metadata_delete` child, not the folder name. [GH]
The rule that puts a live file in this folder is not known. [UNSURE]

A count of records in a repository must leave the tombstones out.
An early count of this app gave 6 macroponents, 6 screens and 6 routes. The live counts are 5, 5 and 5. [GH]

So one delete has a different form on each path.

| Path | Form of a delete | Evidence |
|---|---|---|
| Update set XML | A `sys_update_xml` row with the field `action` = `DELETE`. The payload holds the record with `action="DELETE"`. | [SHARE] |
| Source control | A file in `author_elective_update/` with a `sys_update_version` child and a `sys_metadata_delete` child. | [GH] |
| On the instance | A `sys_metadata_delete` row. | [PDI] |

Test UIBT-131 tested both forms in one update set. [TEST]

| Row in the file | Preview | After the commit |
|---|---|---|
| A `sys_update_xml` row with `action` = `DELETE` for record A | 1 error "Found a local update that is newer than this one"; solved with "Accept remote update" | **Record A is gone.** The local update set holds the `DELETE` row. |
| A `sys_metadata_delete` row that names record B, carried as an ordinary `INSERT_OR_UPDATE` update | proposed action "insert" | The `sys_metadata_delete` row exists. **Record B still exists.** |
| (control record C, not in the file) | | exists |

- So a `DELETE` row deletes. An imported `sys_metadata_delete` row is only a row. It deletes nothing.
- The preview error came from the history rule. The target was changed locally after the time stamp of the file. A generator that deletes rows meets the same history rule as for updates (test UIBT-113, section 16.4.10).
- `sys_scope_delete` was left empty in the file and stayed empty. Its meaning is still open. [UNSURE]

**`sys_claim`.** Records in two newer repositories carry extra parts. [GH]
They have a `sys_claim` sibling with `claim_owner_scope`, `previous_claim_app_version` and `metadata_update_name`.
In the first repository they also have the columns `sys_customer_update` and `sys_replace_on_upgrade`. [GH]
The second repository is on GitLab. Its records were created in December 2025. [GH]
All 31 of its records have the `sys_claim` sibling. [GH]
There the sibling also holds `claim_timestamp`, `previous_claim_name` and `previous_claim_scope`. [GH]
One `claim_timestamp` value is the hexadecimal text `19aeeff90a30000001`. [GH]
The release that adds these parts is not known. [UNSURE]

The sibling of one `sys_ux_screen` file in the GitLab repository reads like this. [GH]

```xml
<sys_claim action="INSERT_OR_UPDATE">
    <claim_owner_scope display_value="ui-builder-custome-app">37c78883c3e97610ac23973ed4013139</claim_owner_scope>
    <claim_timestamp>19aeeff8e1a0000001</claim_timestamp>
    <metadata_update_name>sys_ux_screen_d277a842c3e5f210ac23973ed4013149</metadata_update_name>
    <previous_claim_app_version>1.0.0</previous_claim_app_version>
    <previous_claim_name>ui-builder-custome-app</previous_claim_name>
    <previous_claim_scope>37c78883c3e97610ac23973ed4013139</previous_claim_scope>
    <sys_created_by>admin</sys_created_by>
    <sys_created_on>2025-12-05 14:51:56</sys_created_on>
    ...
</sys_claim>
```

The PDI has the table `sys_claim` with the label "Application File Claims". [PDI]
It has no parent table, so a `sys_claim` row is not an application file. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_claim.metadata_update_name` | string | The `sys_update_name` of the claimed application file. [PDI] [GH] |
| `sys_claim.claim_owner_scope` | reference to `sys_scope` | The app that owns the file now. [PDI] [GH] |
| `sys_claim.claim_timestamp` | counter | A hexadecimal text in the sample. [PDI] [GH] |
| `sys_claim.previous_claim_scope` | string | The sys_id of the earlier owner app. [PDI] [GH] |
| `sys_claim.previous_claim_name` | string | The name of the earlier owner app. [PDI] [GH] |
| `sys_claim.previous_claim_app_version` | string | The version of the earlier owner app. [PDI] [GH] |

The table has 0 rows on the PDI. [PDI]
So the notes do not show which action writes a `sys_claim` row on an instance. [UNSURE]
In the sample, the owner and the earlier owner are the same app. [GH]
The same records have `sys_package` = `global` and `sys_scope` = the app. Section 16.4.5 shows that form. [GH]
The link between the two facts is not confirmed. [UNSURE]
A transpiler does not write `sys_claim`. A reader of a repository should skip the sibling.

### 16.7.3 Working with source control

- Import an app with App Engine Studio or Studio and a GitHub credential. [VID 5FiBPnuB-Vc 8:26]
- Fork the repository first. Use one branch per feature. [VID 5FiBPnuB-Vc 11:43]
- "Commit changes" in App Engine Studio lists the changed files. [VID 5FiBPnuB-Vc 42:12]
- The files are XML records, so a diff is hard to read. [VID 5FiBPnuB-Vc 44:49]
- One app with a UI Builder page was imported with Studio > Import from source control. [VID aq5Ww9NPXEc 8:43]

A page is one `sys_ux_macroponent` file with JSON inside XML fields.
A small change to a page can change many lines of that file.

### 16.7.4 ServiceNow Studio

ServiceNow Studio lists application files by type. [VID JRdZj6OLnWA 17:18]
It has an "Other" group for metadata that a developer normally should not edit directly. [VID JRdZj6OLnWA 17:18]
Only some UI Builder experiences open as integrated tabs. [VID JRdZj6OLnWA 17:18]
It splits portals into "Portals" (UI Builder) and "Service Portal". [VID JRdZj6OLnWA 23:48]

### 16.7.5 The Fluent SDK path

Chapter 13 covers the SDK. These points matter for the lifecycle. [TEST]

- `now-sdk install` wrote 35 application files and no update set rows. [TEST]
- `sys_metadata` where `sys_scope` is the app returned the same 35 rows as where `sys_package` is the app. [TEST]
- The instance held no extra row for the app after install. [TEST]
- The SDK refused nothing in our test. It gave no build warning. [TEST] Test OPS-1 met two exceptions later. [TEST]
    - `Record()` rows for `sys_attachment` were dropped with no message.
    - Two or more `sys_ux_form_action` rows with an empty UI action stopped the build.
    - The way around both: write such rows as record XML files in `<metadataDir>/update/`. The key `metadataDir` in `now.config.json` names the folder. The files go into the package unchanged, and the rows were on the instance after the install.
- A Role object in `roles` of a `Record()` on `sys_app_module` is stored as `[object Object]`, with no build error (test OPS-1, chapter 11, section 11.9.4). [TEST]
- `now-sdk query` always needs `-q`. Without it the SDK refuses the command (test PV110-T13, chapter 13, section 13.3). [TEST]
- `Record()` accepted raw `sys_ux_data_broker_transform`, `sys_ux_client_script_include` and `sys_ux_page_property` rows. [TEST]
- That test did not run `now-sdk transform`. Test UIBT-83 later ran it on another Fluent app. A row that was added on the instance became a new `Record()` file (Chapter 13, section 13.18.10). [TEST] UIBT-83
- We did not test a download of the app. [UNSURE]

## 16.8 Store apps and protection policy

### 16.8.1 Who delivers UX records

Almost all shipped UX content is in store apps. [PDI]
The instance has 766 `sys_store_app` scopes. [PDI]
For every scoped UX row, `sys_scope.scope` equals `sys_package.source`. [PDI]
So scope and package are the same record for a scoped row. [PDI]

| Case | `sys_scope` | `sys_package` | Count or example |
|---|---|---|---|
| Plugin content in Global | `global` | A `sys_plugins` row, such as "UX Framework" (`com.glide.uxbuilder`) | The normal shipped Global case [PDI] |
| Store app content | The store app | The same store app | Most rows [PDI] |
| Unpackaged Global content | `global` | The Global `sys_scope` row itself | 20 `sys_ux_lib_asset` rows [PDI]; all Global rows from our UI Builder test [TEST] |
| Store package, Global scope | `global` | Store app `sn-component-filter` | 1 row: client script include `mergePARFilters` [PDI] |
| Custom scoped app | The `sys_app` row | The same `sys_app` row | [TEST] |
| Named app in global scope | The `sys_app` row, whose scope string is `global` | The same `sys_app` row | [TEST] |

No UX row has an empty `sys_package`. [PDI]
`sys_ux_page_registry.sys_created_by` shows vendor users on shipped rows: `admin` 132, `maint` 14 and three others. [PDI]

### 16.8.2 Protection policy values

`sys_metadata.sys_policy` holds the protection policy. [PDI]
Most rows have an empty value. An empty value means the source can be read and edited. [PDI]
`read` has the label "Read-only". [PDI]
`protected` is rare. [PDI]

| Table | Rows | `sys_policy` empty | `read` | `protected` | Other |
|---|---|---|---|---|---|
| `sys_ux_page_registry` | 150 | 116 | 34 | 0 | 0 |
| `sys_ux_app_config` | 140 | 108 | 32 | 0 | 0 |
| `sys_ux_app_route` | 1985 | 1781 | 202 | 2 | 0 |
| `sys_ux_screen_type` | 1724 | 1560 | 162 | 2 | 0 |
| `sys_ux_screen` | 1926 | 1692 | 232 | 2 | 0 |
| `sys_ux_macroponent` | 3732 | 3169 | 561 | 2 | 0 |
| `sys_ux_macroponent_variant` | 1 | 1 | 0 | 0 | 0 |
| `sys_ux_page_property` | 426 | 382 | 44 | 0 | 0 |
| `sys_ux_app_property` | 1 | 1 | 0 | 0 | 0 |
| `sys_ux_client_script` | 12258 | 10417 | 1803 | 33 | 5 |
| `sys_ux_client_script_include` | 216 | 173 | 43 | 0 | 0 |
| `sys_ux_event` | 4507 | 4115 | 390 | 2 | 0 |
| `sys_ux_controller` | 76 | 62 | 14 | 0 | 0 |
| `sys_ux_data_broker` | 1765 | 1494 | 264 | 7 | 0 |
| `sys_ux_list_menu_config` | 9 | 8 | 1 | 0 | 0 |
| `sys_ux_list_category` | 26 | 25 | 1 | 0 | 0 |
| `sys_ux_list` | 104 | 100 | 4 | 0 | 0 |
| `sys_ux_applicability` | 66 | 58 | 8 | 0 | 0 |
| `sys_declarative_action_assignment` | 701 | 617 | 82 | 2 | 0 |
| `sys_ux_theme` | 31 | 28 | 3 | 0 | 0 |
| `sys_ux_style` | 46 | 42 | 4 | 0 | 0 |
| `sys_ux_lib_component` | 1879 | 1879 | 0 | 0 | 0 |
| `sys_ux_lib_source_script` | 27 | 27 | 0 | 0 | 0 |
| `sys_ux_lib_asset` | 19971 | 3 | 19968 | 0 | 0 |
| `sys_uib_toolbox_component` | 471 | 460 | 11 | 0 | 0 |

All counts are from the instance at the time of the pull. [PDI]

What the counts show:

- Compiled bundle assets ship read-only. 19968 of 19971 `sys_ux_lib_asset` rows are `read`. [PDI]
- No `sys_ux_lib_component` row has a policy. [PDI]
- A few store apps hold most `read` rows. For `sys_ux_client_script` the top scopes are `sn_vsc` 437, `sn_ia_config` 196, `sn_access_analyzer` 121 and `sn_sow_itsm_common` 105. [PDI]
- For `sys_ux_macroponent` the top scopes are `sn_cmdb_ws` 124 and `sn_vsc` 95. [PDI]
- For `sys_ux_data_broker` the top scopes are `sn_vsc` 57, `global` 39 and `sn_uib_pwd_reset` 24. [PDI]
- `protected` rows on `sys_ux_client_script`: `sn_catalog_builder` 17, `global` 9, `sn_vsc` 6, `sn_record_lookup` 1. [PDI]
- `protected` rows on `sys_ux_data_broker`: `global` 4, `sn_record_lookup` 2, `sn_catalog_builder` 1. [PDI]
- Two `protected` rows each exist in `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_event` and `sys_declarative_action_assignment`. They belong to `sn_catalog_builder`. [PDI]

The field is a plain string. The platform does not check it against a choice list. [PDI]
`sys_ux_client_script.sys_policy` holds `true` on 4 rows and `read ` with a trailing space on 1 row. [PDI]

Rows that customers make have an empty `sys_policy`. [TEST]
That is true for UI Builder rows and for Fluent rows in our tests. [TEST]
`sys_package` and `sys_store_app` returned HTTP 403 through the Table API on the PDI. [PDI]
The 403 belongs to the user of the `now-sdk` tool. [PDI] A read on 2026-11-28 gave 403 again for `sys_store_app` and for `sys_upgrade_history_log`, with the text "Failed API level ACL Validation". [PDI]
A browser session of `admin` can read both tables through the Table API. [PDI]
To read the installed version of a store app with `now-sdk query`, read its `sys_scope` row: `sys_store_app` extends `sys_scope`, and the field `version` is readable there. Every run of the prompt v1.0 tests of 2026-11-29 read UI Builder 30.1.12 from `sys_scope` with `scope=sn_ui_builder` (`tests/prompt-v1/results-T10-T12.md`). [TEST]

### 16.8.3 Read-only pages in UI Builder

UI Builder shows shipped pages as read-only. [VID QZaDPqlX6mw 36:41] [VID NjvDtO5U8X0 2:52]
One video says shipped pages are "policy protected and read-only". [VID 5p6KRg4zMdg 2:22]
Another names the protection policy as the reason for one read-only page. [VID ZWvozg3cmHw 9:11]
Default portal pages are read-only too. [VID cO9wiUCRY7k 2:57]

The instance data does not fully match the word "protection policy".
3169 of 3732 `sys_ux_macroponent` rows have an empty `sys_policy`. [PDI]
Two tests of 2026-11-28 point to one field: `sys_ux_macroponent.sys_policy` = `read`. [TEST]
The first upgrade test adds one read. [PDI] In the app `sn_sow_itsm_admin`, the 4 read-only pages have `sys_policy` = `read`, and the 6 editable pages have an empty `sys_policy`. All pages of `sn_sow`, `sn_sow_itsm_common` and `sn_cmdb_ws` have `sys_policy` = `read`. In the variant settings, an editable page shows Protection policy "None" (section 16.9.14). [TEST] So `sys_policy` = `read` fits a read-only page in these apps. Test UIBW-03 has now proven that this field alone is the cause (see "The cause is proven" below). [TEST]
The second upgrade test adds a write test (test UPGRADE-TEST2, section 16.9.15). [TEST]

- All 124 `sys_ux_macroponent` rows of `sn_cmdb_ws` have `sys_policy` = `read`. [TEST]
- The Table API refuses a write to such a row, also for `admin` and with `sysparm_transaction_scope`. The answer is "ACL Exception Update Failed due to security constraints". [TEST]
- UI Builder shows this banner on such a page: "Read-only. The page definition has a protection policy." [TEST]
- The box "Protection policy" in the variant settings reads the `sys_ux_screen` row, not the page. For a read-only page of `sn_cmdb_ws` it shows "None", because the screen row has an empty `sys_policy`. [TEST]
- The other rows of the same app have an empty `sys_policy`: screens, page properties, client scripts, presets, `sys_ux_list` rows and declarative actions. A customer can change them, and an update then skips them. [TEST]
- The Table API cannot set `sys_policy` on a custom page (test UIBT-143). [TEST] A PATCH of `sys_ux_macroponent.sys_policy` to `read` returned HTTP 200. The field stayed empty and `sys_mod_count` stayed 0. A POST of a new page row with `sys_policy` = `read` in the body returned 201, but the stored row was EMPTY: no name, no `composition`, no `layout`. The one key made the instance drop every sent field. So the read-only check on a custom page could not be made this way. An update set XML with `<sys_policy>read</sys_policy>` was the next try. Test UIBW-03 ran it.

**The cause is proven (test UIBW-03).** [TEST] `sys_ux_macroponent.sys_policy` = `read` alone makes a macroponent read-only. The test used two control rows in Global.

| Control row | How `sys_policy` was sent | Stored `sys_policy` | Later Table API `PATCH` of `description` |
|---|---|---|---|
| "UIBM W03 policy read probe" | Table API insert with `sys_policy` = `read` | empty (the API ignored the field) | accepted |
| "UIBM W03 policy read xml" | update set commit with `<sys_policy>read</sys_policy>` | `read` | HTTP 403 |

The second row is in Global. The user `admin` made it on this instance one minute before the write. It has nothing else in common with a shipped row. The refusal has the same text as for the shipped row "SGW Governance Default" of `sn_cmdb_ws`:

```json
{"error":{"message":"Operation Failed","detail":"ACL Exception Update Failed due to security constraints"},"status":"failure"}
```

More facts from the test: [TEST]

- A Table API `PATCH` that sets `sys_policy` to empty on the shipped row gets the same HTTP 403. So the Table API cannot clear the field.
- A Table API `PATCH` of `sys_policy` on the probe row returns HTTP 200 and changes nothing. So the Table API cannot set the field.
- An update set commit can set the field.
- The classic form of the shipped row has no **Update** and no **Delete** button, also when the record scope is selected. Its message is: "This item is read-only based on its protection policy."
- The field `sys_policy` is not on the classic form.

Limits: the test used the Table API and the classic form. It did not open the row "UIBM W03 policy read xml" in UI Builder.

Test UIBT-201 closes two of these gaps. [TEST]

- A custom Global page whose `sys_ux_macroponent.sys_policy` = `read` opens in UI Builder like a normal page. UI Builder shows NO banner "Read-only. The page definition has a protection policy.". So the banner does not follow `sys_policy` alone. The shipped row with the banner is also in another scope. The page renders at run time. Together with test UIBW-03 this means: the protection follows `sys_ux_macroponent.sys_policy` alone, but the banner does not. A page can be read-only for every write path and still show no banner in UI Builder. [TEST]
- A second commit of the same row with an empty `<sys_policy/>` runs as an update. It changes `description`, and `sys_update_version` gets a second row. But `sys_policy` stays `read`. The Table API `PATCH` still gets HTTP 403. So a second commit does not remove the value.

No way to remove the value is known. What a UI Builder Save does on such a custom row is not tested. [UNSURE]

**Rule for a generator.** Never write `sys_policy` = `read` or `protected` into generated XML. The customer then cannot change the page, and the Table API cannot remove the value. Leave the element out.
A ServiceNow employee writes that most shipped pages are read-only and a few are editable. [COMM] (section 16.9.11, point 1)
One report from Zurich shows a third case. A shipped Playbook Experience variant took a save of a new data resource, and the data resource was gone after a refresh. A duplicate of the variant kept it. The thread gives no cause. [COMM] ([thread](https://www.servicenow.com/community/developer-forum/ui-builder-data-resource-not-persisting-after-save-and-refresh/m-p/3544001)) Test UIBW-03 proved the cause of a read-only page (below). It did not repeat this case in UI Builder. [UNSURE]

The way to change a shipped page is to duplicate the variant. Section 16.9.3 describes it.

## 16.9 Upgrades

This section is the home of every fact about upgrades and Store updates. An upgrade here means a family upgrade, a patch, or an update of a Store app. Each of them loads vendor records onto the instance.

The section has six parts. Read them in this order.

| Part | Sections | What it holds | Kind of evidence |
|---|---|---|---|
| 1. The mechanism | 16.9.1 to 16.9.6 | How new versions arrive. What an upgrade does with a changed record. Variants, templates, the layout system, other notes. | Videos, instance reads, official documents, reports |
| 2. What our own tests showed | 16.9.7 to 16.9.9, 16.9.14, 16.9.15, 16.9.16 and 16.9.17 | The Store update of UI Builder from 30.0.31 to 30.1.12 on dev435256, the log rows it left, and the upgrade tables. Section 16.9.14 holds the first upgrade test with stock records that we changed first. Section 16.9.15 holds the second test, where the vendor changed two of these records too. Section 16.9.16 shows what old customer pages and components look like on today's release. | Our own steps and reads [PDI], our own tests [TEST] |
| 3. What the official sources say | 16.9.10 | The documents, the Store listing and Horizon. A table by release. | [DOC] |
| 4. What the community reports | 16.9.11 | Posts of ServiceNow employees and of customers. Breakages by release. | [COMM] |
| 5. A check list for after an upgrade | 16.9.12 | 26 steps with their evidence. | All of the above |
| 6. Open tests | 16.9.13 | What no test of ours has proven yet. | Planned tests |

**The mechanism in six sentences.**

1. The vendor ships a record. When the customer changed that record, the next upgrade or Store update skips it. The skip is a row in `sys_upgrade_history_log` with `disposition` 4 (Skipped). [DOC] [COMM] [PDI for the table and the value] Two tests of ours confirm this for a Store update. All 25 customized stock records got `disposition` 4 (sections 16.9.14 and 16.9.15). [TEST]
2. Most shipped pages are read-only in UI Builder. So a skip can come only from the few editable shipped pages, and from shipped rows that an admin edits outside the page editor. [COMM] Our second test proves the second kind. The rows around a read-only page can be changed, and the update skipped them (section 16.9.15). [TEST]
3. A duplicated variant is a new customer record. No upgrade updates it, and no upgrade flags it. The shipped original moves on next to it. [DOC] [COMM] Our second test saw both sides. The original changed, and the duplicate had no changed field and no log row (section 16.9.15). [TEST]
4. No shipped skipped-record rule covers a `sys_ux_*` table. A skipped UI Builder record waits for a person. [DOC]
5. A product can ship a new variant in place of a change to the old one. Then `sys_ux_screen.order` decides which page users see, with no skip and no conflict. [DOC] [COMM]
6. The release notes of UI Builder say "No updates" under removals and deprecations. The changes that customers meet are in other places. [DOC]

The limits of the evidence are these. We read one Store update of UI Builder on one instance. [PDI] dev435256 has no family upgrade and no patch in its history. It has one `zboot` row from 2026-10-05 and no `sys_upgrade_history` row of the type `upgrade`. [PDI] So no statement about a family upgrade in this section comes from our own data. One test of ours updated a product app after we changed three of its stock records (section 16.9.14). [TEST] The update skipped all three. But the new version changed no file of that app. A second test updated two more apps after we changed 22 of their stock records (test UPGRADE-TEST2, section 16.9.15). [TEST] The vendor had changed two of these records too. So the case "skipped and different" is now exercised, for two `sys_ux_client_script` rows. It is not exercised for a page. [UNSURE] Section 16.9.13 lists the open tests.

**One more lesson from our own updates: an update is not a repair.** [TEST] A store update skips a package file that did not change. It does so even when the record is missing on the instance. The log then says "Unchanged", and the record still does not exist. A "Repair Application" did not load the missing records either. Our third update, of four store apps for the UI interaction builder, showed this for 36 records (section 16.9.17). So after an upgrade, check that key records exist, not only the log.

**The picture after both tests.** [TEST] Every statement below is from the Store updates of 2026-11-28 on dev435256.

| The customer changed a stock record, and the new version ... | `disposition` | `changed` | `change_type` | `resolution_status` | Related list on the history form | Counter on `sys_upgrade_history` |
|---|---|---|---|---|---|---|
| did not change the file ("not different") | 4 Skipped | false | `not_evaluated` | empty | "Customizations Unchanged" | `skipped_and_not_different` |
| changed the file, or deleted it ("different") | 4 Skipped | true | `no_code` on our two rows | `not_reviewed` | "Skipped Changes to Review" | `skipped_and_different`, and "Changes skipped" |

`disposition` 10 (Skipped Manual Merge) appeared only on `sys_choice` rows that we did not change. [TEST] Section 16.9.15 has the detail.

### 16.9.1 Two delivery channels

UI Builder has been a Store app since the Washington release. [VID A1Cun1VSUAY 8:55] [VID ZH2_iP08dk0 4:16] [VID WdDIT1QM7JM 1:37]
The Store gives four UI Builder releases a year. [VID ZH2_iP08dk0 4:16] [VID NxDBVxHlNJU 3:20]
Two articles of a ServiceNow employee give the rule by family. Each family has three UI Builder versions: the base version that ships with the family, and two Store releases. [COMM] ([What's New in Xanadu for UI Builder and Workspaces](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-and-workspaces/ta-p/3017665), [What's New in Xanadu for UI Builder Store Release 2](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-store-release-2/ta-p/3123454))
Two families a year give four Store releases and two base versions. So the two statements agree.
The articles name the versions: 25.2.6 (last Washington DC), 26.0.35 (first Xanadu), 26.1.66 (Xanadu Store Release 1) and 26.2.70 (Xanadu Store Release 2). [COMM]
One speaker names the months: February, May, August and November. [VID OwlxigbrcMU 1:48]
A family release comes twice a year. [VID ZH2_iP08dk0 4:16]

| Fact | Evidence |
|---|---|
| A family upgrade brings the store version that was current at that time. One speaker calls this a "true up". We cannot test this on dev435256, which has no family upgrade in its history. | [VID 0BHBzarHrT8 4:26] [VID sOQzachwvCc 16:15] |
| After a family upgrade, update the UI Builder store app. New features do not show until then. | [VID ZH2_iP08dk0 4:16] [VID A1Cun1VSUAY 8:55] |
| Update at Application Manager > Updates > "UI Builder". | [VID 5c1Jn3ZhxgI 2:34] [VID OwlxigbrcMU 1:48] |
| A banner in UI Builder shows when a newer version exists. | [VID 5c1Jn3ZhxgI 23:18] [VID m0IgJA-F8ew 11:51] |
| Xanadu shows an update message for the store app. | [VID A1Cun1VSUAY 23:15] |
| A Yokohama upgrade brings "the Q4 release from 2024 automatically". | [VID sOQzachwvCc 16:15] |
| Use "Sync now" or refresh the store connection when the version is missing. Employee posts add: do not trust the shown date of the last sync. | [VID WdDIT1QM7JM 10:29] [VID OwlxigbrcMU 1:48] [COMM] |
| The store app needs no licence and works on a PDI. The Store listing gives the price "Free". | [VID OwlxigbrcMU 1:48] [DOC] |
| The editor looks different by store version. | [VID X4SZxJBa-0w 27:51] |
| Features change "almost every month". | [VID t24x-oH_-j0 4:09] |
| The UI Builder landing page loads slowly after an upgrade. Our update loaded 90 changed bundle assets and 116 changed components (section 16.9.8). That fits a cold cache. We did not measure the load time. [UNSURE] | [VID ZH2_iP08dk0 30:24] [PDI] |

The Store listing confirms the app. Its scope is `sn_ui_builder`, and a sister listing calls it "UI Builder (sn-ui-builder)". [DOC] Section 16.9.10, point 5, has the listing facts. The employee articles confirm the four version numbers above. [COMM] Other version numbers that only a video names stay not confirmed. [UNSURE]

Workspaces come through the Store too. [VID ZH2_iP08dk0 13:05] [VID 0BHBzarHrT8 4:26]
One speaker counts "like 50 or 60" workspaces. [VID ZH2_iP08dk0 13:05]
Service Operations Workspace ships four times a year. Two of these come with family releases. [VID rK7JuNJrLEw 12:18]
Some workspaces need a minimum patch. One speaker names Xanadu Patch 3. [VID s9lgAOYkCvg 6:10]
Theme Builder and the Service Operations Workspace Admin Center also update outside family releases. [VID W93-ZsbNcPk 7:45] [VID VEwmfs3HHwI 47:26]
The Store delivers some components. [VID 0BHBzarHrT8 4:26]

We updated the UI Builder store app on dev435256 on 2026-11-27. [PDI] Section 16.9.7 holds the steps and the results.

Components upgrade by themselves. [VID QjHOqdHRybk 55:28]
Our read confirms this for a Store update. 116 `sys_ux_lib_component` rows and 90 `sys_ux_lib_asset` rows changed, with no family upgrade (section 16.9.8). [PDI]
Standard components ship with the family release. Plugin and store components can update more often. [VID QjHOqdHRybk 55:28]
A ServiceNow employee writes that product workspaces take up new UI Builder features one or two releases late. [COMM] Section 16.9.11, point 7, has the source. So update the Store app of the workspace too, not only UI Builder.

Presets need a more careful statement. One video says that controllers and presets follow the same model as components. [VID QjHOqdHRybk 55:28]
The Horizon Design System site says something else about preset values. Its component pages say: "Preset values won't upgrade with updates". [DOC] ([Horizon, Record list](https://horizon.servicenow.com/workspace/components/record-list?release=brazil))
Horizon adds that an upgrade does not update a preset property that the customer overrode. [DOC]
For the record list header, Horizon names one upgrade-safe setting only: the show or hide switch. [DOC]
So the two sources do not agree in their wording.
Our own test settles the point for UI Builder 30.1.12. Presets DO follow a Store update, for every value that the customer did not override (test UPGRADE-TEST2, section 16.9.15). [TEST]

- The first test read what the page stores (test UPGRADE-TEST, part 3). The page stores a reference to the preset, `preset.id`, and only the overridden values (sections 16.9.4 and 16.9.14). [TEST]
- The second test updated the app that owns the presets. The update changed `sys_ux_component_preset.properties` on 6 shipped rows and deleted 1 row. [TEST]
- UI Builder then showed the new preset value on a page whose own row did not change. [TEST]
- Overridden values stayed in the page. [TEST]

The test has two limits. We read the records and UI Builder, and we did not open the page at run time. No page overrode a value that the vendor changed, so we did not see that direct clash. [UNSURE]
The Horizon sentence "Preset values won't upgrade with updates" stays a [DOC] statement. It may mean the values that the customer overrode. That reading is ours. Horizon's second sentence, about an overridden preset property, fits our result. [UNSURE]
By the owner's rule of this monograph, our test is the fact where it and a document differ.
Tests UIBW-05 and UIBW-06 are done within these limits (chapter 18, section 18.13.12).

### 16.9.2 The ownership rule

"If you configure it, you own it from that point." [VID NVLiXXY1BDc 25:00]
An upgrade skips a shipped page or component that the customer changed. [VID NVLiXXY1BDc 25:00]
The upgrade flags the record. A developer must merge it by hand. [VID NVLiXXY1BDc 25:00]

Two tests confirm the skip for a Store update (test UPGRADE-TEST, section 16.9.14, and test UPGRADE-TEST2, section 16.9.15). [TEST]

- The first update logged all 3 customized UX records as `disposition` 4 (Skipped). It left them as we saved them. [TEST]
- The second update logged all 22 customized records as `disposition` 4. They were screens, page properties, client scripts, presets, `sys_ux_list` rows, declarative actions and 5 editable pages. [TEST]
- A change by the Table API counts the same as a change in UI Builder. [TEST]
- One UI Builder Save customizes two stock records, not one: the page and its `sys_ux_screen` row. The update skipped both. [TEST]

The second sentence of the video is true for one of two cases. [TEST]

- **Not different.** The vendor file did not change. The row is "Skipped", but nothing must be merged. `changed` is false, `change_type` is `not_evaluated`, and `resolution_status` is empty. The history form lists the row under "Customizations Unchanged". It counts in `skipped_and_not_different`, and not in "Changes skipped". [TEST] 23 of our 25 skipped records were of this kind.
- **Different.** The vendor changed the file, or deleted it. `changed` is true and `resolution_status` is `not_reviewed`. The history form lists the row under "Skipped Changes to Review". It counts in `skipped_and_different` and in "Changes skipped". A developer must merge it by hand. [TEST] 2 of our 25 records were of this kind, both `sys_ux_client_script` rows (section 16.9.15).

"Different" has two forms. [TEST] In one, the vendor changed a field, here `script`. In the other, the vendor DELETED the file. Then the customer copy stays on the instance as a row that no page uses.

The official documents say the same in writing: the upgrade process "automatically skips changes to objects that have been customized". [DOC] (section 16.9.10, point 1)

The rule has one limit that the videos do not state. Most shipped pages are read-only in UI Builder. A customer cannot change them at all. [COMM] So the skip rule applies to two kinds of records only:

- the few shipped pages that are editable, when the customer edits one; [COMM] [TEST]
- shipped rows that an admin changes outside the page editor. Reports name UX page properties and `sys_ux_form_action_layout` rows. (section 16.9.11, points 3 and 6) Our second test proves this point. [TEST] All 124 `sys_ux_macroponent` rows of `sn_cmdb_ws` are read-only, and the Table API refused a write as `admin`. But the screens, page properties, client scripts, presets, `sys_ux_list` rows and declarative actions of the same app have an empty `sys_policy`. We changed 13 of them, and the update skipped all 13 (section 16.9.15). [TEST]

So a read-only page does not protect an app from skips. The rows around the page can still be customized. [TEST]

A duplicated variant is not skipped. It is a customer record, so the upgrade does not touch it (section 16.9.3).

The flag is a row in `sys_upgrade_history_log` (label "Upgrade Details"). [PDI]
For a customized record, the row has `disposition` 4 (Skipped). All 25 customized records of our two tests got this value. [TEST] Value 10 (Skipped Manual Merge) is another kind of row. In our second test it was on 5 `sys_choice` rows of Admin Center that we did not change. These rows have `changed` true and `resolution_status` = `not_reviewed`, and they also stand under "Skipped Changes to Review". [TEST] Section 16.9.9 lists all values. [PDI]
An older note of ours added `resolution_status` = `not_reviewed` to this rule. Our tests proved that wrong for one case. [TEST] A "skipped and not different" row has an empty `resolution_status`. A "skipped and different" row has `not_reviewed`. So filter on `disposition`, not on `resolution_status` alone.
The Store update of 2026-11-27 did not test the skip rule. It had 0 such rows, because no customized stock record was in the 63 updated apps (section 16.9.8). [PDI] The Store update of 2026-11-28 did test it (section 16.9.14). [TEST]
A clean update still leaves flagged rows. That update left 8 rows with `disposition` 9 (Skipped Error) and `resolution_status` = `not_reviewed`. [PDI]
Their cause is that two ServiceNow apps ship the same file. So not every `not_reviewed` row is a sign of a customer change. [PDI] The 5 "Skipped Manual Merge" rows of the second test show the same. [TEST]

The fields to filter on are these.

| Field | Use | Evidence |
|---|---|---|
| `sys_upgrade_history_log.disposition` | 4 = Skipped. The documents define it as: not changed, to keep a customization. All 25 customized records of our two tests got this value. | [PDI] [DOC] [TEST] |
| `sys_upgrade_history_log.changed` | true on a "skipped and different" row, false on a "skipped and not different" row. | [TEST] |
| `sys_upgrade_history_log.plugin` | The scope of the Store app, for example `sn_cmdb_ws`. A ServiceNow employee gives the filter `plugin=sn_cmdb_ws^disposition=4`. Our filter `plugin=sn_sow_itsm_admin^disposition=4` gave exactly the 3 customized records. | [COMM] [TEST] |
| `sys_upgrade_history_log.resolution_status` | `not_reviewed` on the 8 flagged rows of section 16.9.8 and on a "skipped and different" row. Empty on a "skipped and not different" row. "Save Merge" sets `reviewed_merged`. "Revert to Base System" sets `reviewed_reverted`. | [PDI] [TEST] |
| `sys_upgrade_history_log.type` and `file_name` | The file type label and the file, for example `sys_ux_macroponent_<sys_id>` | [PDI] |

No shipped skipped-record rule answers a row for a `sys_ux_*` table. [DOC] (section 16.9.10, point 4) So each such row waits for a person.

Two reports from the Community add detail (section 16.9.11).

- The read-only limit above comes from a ServiceNow employee, in a [Community reply](https://www.servicenow.com/community/next-experience-forum/workspace-change-during-upgrade/m-p/2950520). [COMM] The same reply says that each page is its own record. So the skip is for the whole page.
- A skipped `sys_ux_macroponent` row can lack the "Resolve conflicts" option. A forum user reported this in 2022. [COMM] ([thread](https://www.servicenow.com/community/upgrades-and-patching-forum/missing-resolve-conflict-for-a-sys-ux-macroponent-skipped-record/m-p/313937)) A merge then means reading JSON fields side by side. In our test the form of a skipped `sys_ux_macroponent` row had the button "Resolve Conflicts" (section 16.9.14). [TEST] So the report may be out of date. Our test covers one row on the Brazil release. The second test saw the button on a skipped `sys_ux_client_script` row. It did not reach a page that is "skipped and different" (section 16.9.15). [TEST]

Another speaker says: "once you personalize a page you pretty much own that page". [VID PkMGTBdAsSo 38:46]
ServiceNow publishes no official line between customization and configuration. [VID sOQzachwvCc 39:42]

Two changes that look small also make a record customer-owned. These come from digest notes, not from spoken words. [UNSURE]

- Deactivating a shipped child screen.
- Editing `chrome_tab` in a vendor scope.

Pasting shipped code into an override of the Service Operations Workspace "Utils" client script include hides later store updates. This is an inference by a note writer. [UNSURE] [VID eF0aM1i9uEY 9:58]
Customised workspaces carry upgrade risk and need regression tests. [VID gC0_JMwzJZ0 8:52]
One speaker advises making an update set before any edit of Service Operations Workspace records. [VID eF0aM1i9uEY 8:22]

### 16.9.3 Variants: the supported way to change a shipped page

![An update never touches and never flags a duplicate variant or its copied macroponent. It skips a stock record that the customer changed.](../diagrams/ch16-upgrade-variants.svg)

![Variant settings in UI Builder](../images/08-variant-settings.jpg)

The steps are: open the page, open Settings, choose "Duplicate page variant", and give the copy a lower order. [VID QZaDPqlX6mw 36:41]
A lower `sys_ux_screen.order` wins. Chapter 3 describes the selection.

UI Builder 30.1.12 has other labels for these steps (test UPGRADE-TEST, part 2). [TEST]

1. Open the page. Choose "Settings" in the top bar.
2. Choose the variant in the left list. A box shows "Application scope", "Protection policy", "Last modified" and "Actions".
3. Under "Actions", choose "Duplicate". The other actions are "Open records" and "Delete". "Delete" is greyed for a shipped variant.
4. A dialog "Tell us about your variant" asks for Name, Audiences and Conditions. Its button is "Create".

"Duplicate" works while the page is read-only for the session scope. [TEST]
It also works on a page with `sys_policy` = `read`. The copy then has an empty `sys_policy` (test UPGRADE-TEST2). [TEST]
The copy keeps the `order` of the source. In both tests the two variants had `order` 0, so they tied. Set the `order` of the copy by hand after the step. [TEST]
The data resources are not copied. The copy points to the same controller and the same data broker rows of the vendor. [TEST] Sections 16.9.14 and 16.9.15 list every row that the step made.
"Duplicate" copies more than the page and its client scripts. In the second test it also made one `sys_ux_event` row and one `sys_ux_applicability_m2m_screen` row, the audience link of the source. [TEST]
"Duplicate" also copies the `sys_ux_addon_event_mapping` rows of the variant (test UIBT-202). [TEST] The source page "Branding Settings default" had 3 mapping rows. The step made 26 rows in Global, among them 3 mapping copies. Each copy has `sys_ux_addon_event_mapping.parent_macroponent` = the new macroponent. Each copy keeps `source_element_id`, `source_da`, `target_event` and the payload mapping of its source. The payload mapping is the same JSON with another key order. The copies get `sys_ux_addon_event_mapping.sys_package` = `global`. The source rows had the package of a plugin. The source rows do not change and do not point to the copy. The source was in Global too, so the test does not show which scope a copy of a scoped mapping gets. [UNSURE for that scope]

| Fact | Evidence |
|---|---|
| The duplicate belongs to the customer. In our test the copy went to the session scope (Global), with new sys_ids for the screen, the macroponent and 5 client scripts. The update log had no row for it. | [VID sOQzachwvCc 42:07] [TEST] |
| When ServiceNow updates the original, the original gets the update. The duplicate does not. Our second test saw this (section 16.9.15). The update changed the shipped page "Search and explore": `composition` went from 478,715 to 406,793 characters, and one client script was deleted. The duplicate, made 76 seconds before the update, changed in no field and has no log row. The product says the same in one notice. dev435256 holds one `sys_uib_hook` row with `hook_type` = `NOW_MODAL#DUPLICATE_POPUP`. Its message starts: "Duplicated variants will not automatically receive upgrades." (section 16.9.9). The notice is not general. The row is bound to one document of Service Operations Workspace. No such message showed when we duplicated a variant of another experience, in both tests (sections 16.9.14 and 16.9.15). | [VID sOQzachwvCc 42:07] [VID rYC-uvFaa_8 6:38] [PDI] [TEST] |
| A duplicate can keep code that the vendor removed. After the update of the second test the duplicate still held the old page content, 72,000 characters more than the new original. It still points to data resources of the vendor that the new page no longer uses. | [TEST] |
| To follow the update, maintain the copy by hand. Or duplicate the updated original again and apply the changes again. Two posts of ServiceNow employees say the same. UI Builder has no merge tool. "Compare versions" in the page menu shows the history of the customer's own variant only (section 16.9.11, point 2). | [VID sOQzachwvCc 42:07] [COMM] |
| Keep the original variant, serve the duplicate, and compare after each upgrade. | [VID PkMGTBdAsSo 38:46] |
| Deactivate shipped side-panel items. Do not delete them. | [VID VEwmfs3HHwI 20:44] |
| New pages inside a shipped workspace add little technical debt. Our Store update did not test this. Service Operations Workspace was not one of the 63 updated apps. | [VID sOQzachwvCc 34:49] |
| In a customer's own app nothing was shipped, so no upgrade changes it. Our read agrees. The instance held 101 "UIBM" rows on `sys_ux_*` and `sys_uib_*` tables before the update. The update touched none of them (section 16.9.8). | [VID jFENqplU9bE 17:57] [PDI] |
| Viewports keep customer content apart from ServiceNow updates. | [VID BWpcFjm1ABE 0:00] |
| A page collection is another way to add content to a shipped page. | [VID UIpIx6n_uyg 26:00] |

Risks with variants:

- A developer reorders variants to test, and then promotes that order to production. [VID eB1Kr7kp1_4 37:25]
- Two variants can have the same order. [VID Y8gfGxmj-zM 266:29] This is the default result of "Duplicate" in UI Builder 30.1.12: the copy keeps the `order` of the source. [TEST]
- On Tokyo a duplicate lost the event mappings on the visualizations of a sub page. [VID NjvDtO5U8X0 5:48] One written report gives a cause for a loss of this kind. Before Vancouver, the duplicate step wrote the copied `sys_ux_addon_event_mapping` rows with the scope of the source. The rows were then lost at promotion. [COMM] (section 16.9.11, point 5)
- On Tokyo the page client scripts appeared twice in the duplicate. [VID NjvDtO5U8X0 5:48]
- The duplicate step took a long time. [VID NjvDtO5U8X0 60:29] [VID RAT6Awh6QDY 36:42]
- On Washington a plain duplicate of the page "Record SNC" lost the Email tab of the compose component. The thread gives no cause. [COMM] ([thread](https://www.servicenow.com/community/service-operations-workspace/duplicate-variant-record-snc/td-p/3036579)) So a duplicate is not always equal to its source.

Reports from the Community and the official documents add five limits to the variant advice. Sections 16.9.10 and 16.9.11 give the sources.

- New static tabs of a later release do not reach a customized variant. [DOC]
- The vendor can ship a new variant next to the old one. The new variant can have a lower `sys_ux_screen.order` than the customer's copy. Then the customer's copy stops showing. [DOC] [COMM]
- For Service Operations Workspace, a ServiceNow employee called a variant of the record page "outside ServiceNow support scope". [COMM] ([thread](https://www.servicenow.com/community/service-operations-workspace/duplicate-variant-record-snc/td-p/3036579)) This does not fit the general advice to use variants. We know no official text that settles it. [UNSURE]
- A duplicated variant never shows as a skipped record, because it is a new customer record. So the upgrade tools give no sign that the copy is now old. [COMM]
- Two sources do not agree on what the duplicate step makes. A ServiceNow employee says that it makes client script records only, outside the macroponent. A practitioner shows that it copied `sys_ux_addon_event_mapping` rows too. [COMM] Our tests list the rows for two pages on UI Builder 30.1.12. [TEST] The first page gave one `sys_ux_screen`, one `sys_ux_macroponent`, 5 `sys_ux_client_script` and one `sys_uib_screen_test_values` row (test UIBW-04, section 16.9.14). The second page gave 15 rows: one `sys_ux_macroponent`, one `sys_ux_screen`, 10 `sys_ux_client_script`, one `sys_ux_event`, one `sys_ux_applicability_m2m_screen` and one `sys_uib_screen_test_values` row (test UPGRADE-TEST2, section 16.9.15). All rows went to the session scope, Global. So both sources are too narrow: the step copies the rows that the source page has. A third page with 3 add-on event mappings settles the main point (test UIBT-202). On UI Builder 30.1.12 the step copies the `sys_ux_addon_event_mapping` rows, so the practitioner is right for this version. [TEST] The copies went to Global with `sys_package` = `global`. The source was in Global too. So the scope of a copy of a scoped mapping stays open. [UNSURE]

### 16.9.4 Templates: reference or copy

A page made from a template can reference the template or copy it. Chapter 8 gives the records.

| Choice | Upgrade behaviour | Editing | Evidence |
|---|---|---|---|
| "Use the original page" (reference) | The page follows new template versions. | Read-only, limited customization. | [VID tsH0-pR1elo 0:48] [VID Eg39zYa-w9I 3:22] [VID cO9wiUCRY7k 3:35] |
| "Copy contents" (copy) | The page gets no template updates. | Fully editable. | [VID tsH0-pR1elo 0:48] [VID Eg39zYa-w9I 3:22] [VID 9cmCOxE2gaY 16:13] |

Themes follow a similar rule. Extending a theme keeps the customer safe at upgrade. [VID 3KDrbJK25FA 17:27]
CSS that depends on the internal DOM would break when the DOM changes. [VID 3KDrbJK25FA 53:00]
ServiceNow made controllers and presets for upgrade safety. [VID DRFW2SRc2c8 17:15]
Horizon limits this for presets: a preset value that the customer overrode is not updated at upgrade. [DOC] ([Horizon, Record list](https://horizon.servicenow.com/workspace/components/record-list?release=brazil)) Our test agrees with this sentence (section 16.9.15). [TEST] Section 16.9.1 has the detail.

Our test read how a page stores a preset (test UPGRADE-TEST, part 3). [TEST]

- The `composition` node holds a reference: `preset.id` is the `sys_ux_component_preset.sys_id`. `preset.controllerElementId` is the element id of the controller in `data`.
- An overridden value is a normal entry in `propertyValues`.
- A value that is not overridden is not in the page. It exists only in `sys_ux_component_preset.properties`.
- A node with no preset has `"preset": null`.

So the storage supports both statements. A changed preset value can reach the page, and an overridden value cannot. [TEST for the storage] Section 16.9.14 has the stored node.

A Store update has now proven it (test UPGRADE-TEST2, section 16.9.15). [TEST]

- The update of `sn_cmdb_ws` changed `properties` on 6 shipped `sys_ux_component_preset` rows. It deleted 1 preset row.
- The pages that use these presets store only `preset.id` for the changed values. They store no copy.
- UI Builder showed the new preset value on a page whose own row did not change.
- Two overridden values on another page stayed as they were.
- A preset that the customer changed is skipped like any other record.

So preset values follow an update when the customer did not override them. [TEST] The limits: we read the records and UI Builder, not the page at run time. No page overrode a value that the vendor changed. [UNSURE]

### 16.9.5 The layout system upgrade

Pages from older releases use an old layout system.
The docs give the rule by release. [DOC]

- Pages from Quebec and Rome can use **Update layout**. The choices are **Keep new** or **Use old**. [DOC]
- Pages from before Quebec use rows and columns. They "are not upgradable and must be rebuilt". [DOC]

Two articles of a ServiceNow employee give the dates. [COMM]

| Release | What came | Source |
|---|---|---|
| San Diego (2022) | The new layout system. It uses CSS Flexbox and CSS Grid, and no slots. All new page variants use it. A built-in wizard moves an old page. The move is optional. The old 12-column layout stays available. | [What's new for Next Experience in San Diego](https://www.servicenow.com/community/next-experience-articles/what-s-new-for-next-experience-in-san-diego/ta-p/2331933) |
| Tokyo (2022) | The colour marks in the page list. A pre-release "CSS Grid Area Editor" that a developer turns on in the Developer menu. | [What's new in Tokyo for UI Builder](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-tokyo-for-ui-builder/ta-p/2331953) |

So an upgrade does not move a page to the new layout system by itself. A developer decides for each page.

UI Builder marks variants with a dot. [VID 42ZmioVMfzA 26:50] The Tokyo article describes the same three states as colours. [COMM]

| Mark | Meaning |
|---|---|
| Red dot | Old layout system. An "Update layout" pill shows. |
| Orange dot | The wizard ran and the developer has not decided. The variant is read-only until the developer keeps the new layout or reverts. |
| No dot | New layout system. |

The wizard makes a variant in the background. [VID 42ZmioVMfzA 48:40]
The speaker compares it to reviewing skipped records after an upgrade. [VID 42ZmioVMfzA 48:40]
Reverting brings the red dot back. [VID 42ZmioVMfzA 48:40]

### 16.9.6 Other upgrade notes

| Note | Evidence |
|---|---|
| From Paris to Quebec, custom playbook declarative actions must be bound to the global playbook experience. | [VID PMGKlU5Komc 20:20] |
| A portal shell experience with an empty `sys_ux_page_registry.parent_app` loads every time. Our test loaded such a page 51 times with a hard reload. All 51 loads rendered, and 0 were blank. A copy of the experience with `parent_app` = UXR Base Unified App also rendered 51 of 51 times (test UPGRADE-TEST, part 4, section 16.9.14). The empty value has one more effect: the page shows its theme and its logo. With the parent app it showed neither (test UIBT-63). The test has limits. It ran as `admin` only, in one browser, with a warm server cache. The page held one text component and no data resource. The release was Brazil patch 1. The problem record PRB1625935 reports otherwise. A forum post relays it: the parent app is needed, the platform does not enforce it, and about 2 loads in 10 are blank on Vancouver ([thread](https://www.servicenow.com/community/developer-forum/getting-blank-page-or-page-defination-fails-to-load-in-ui/td-p/2831470)). One video says that portal-shell experiences made before Vancouver need a Parent app. The problem record and the video may be out of date. A heavier page, another release or a cold node may still show the fault. | [TEST] [COMM] [VID 2EV9klT590g 9:36] |
| An empty `sys_ux_screen.macroponent` gives "Page not found" at run time (browser title "Not found"). The Table API accepts the empty value. The builder still lists the page. The editor stays on "Loading...", shows an empty content tree and says "Can't edit. There is an unknown issue." It writes nothing. Repair: set the reference again with a `PATCH`. The next load renders at once, with no cache flush (test UIBW-15). We did not look up the vendor's documented repair steps; this is the direct repair. | [TEST] |
| An empty `sys_ux_screen.screen_type` gives the same "Page not found" at run time. The experience page of UI Builder opens normally and lists the page with zero variants, for example "UIBM TW15 Home (0)". The experience is not blank. Repair: set the field again (test UIBW-16). A forum report says the experience is blank in this state. We did not see that on UI Builder 30.1.12; the report may be out of date. The editor was not opened in this state. | [TEST] [COMM] |
| A developer cannot add responsive authoring to pages made before Xanadu. An article of a ServiceNow employee says less: the feature turns on with Xanadu and applies to all new pages ([article](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-and-workspaces/ta-p/3017665)). | [VID Ps2r2KlCA-U 6:06] [VID WdDIT1QM7JM 11:18] [COMM] |
| In Service Operations Workspace, "SRP Record" is the current record page and "Record SNC" is the old one. The documents give no support for customizations of the Incident record page. A customer quotes support: the old variant is no longer supported (section 16.9.10, points 8 and 11). | [DOC] [COMM] |
| Hand-edited `composition` JSON is not supported and is hard to maintain. | [VID T4s4rCz5iVw 56:53] |
| After a record-level edit of a macroponent, save the page again in UI Builder to fix styling. | [VID sU6qnKndb0o 8:22] |
| The Service Operations Workspace migration utility makes update sets with all migrated customizations. | [VID 3YT1cdGrmP0 3:15] |
| "My lists" do not migrate. Reports migrate through the migration center. | [VID QZaDPqlX6mw 49:13] |
| Update sets record guided tours. To keep a tour only in sub-production, use clone exclusions, import the update set again, or keep the tour disabled in production. | [VID K9jJ3SybEoA 26:40] |
| Check the current update set before a Form Builder change. | [VID BbkUbv8BfAI 43:21] |
| Before Next Experience is turned on, run Instance Scan. UI scripts, DOM manipulation and hard-coded CSS break. | [VID 5fvAfQ3E8dg 25:49] |
| Jelly, DOM manipulation in client scripts and classic modal calls do not carry into workspaces. | [VID sOQzachwvCc 13:02] |

Our Fluent install wrote `sys_update_version` rows with `source_table=sys_upgrade_history`. [TEST]
So the platform treats an app install as an upgrade step of that app. [TEST]
A Store update makes `sys_upgrade_history` rows too, with `history_type` = `application`. But the Store update of 2026-11-27 wrote 0 `sys_update_version` rows. [PDI]
So `sys_update_version` rows are not a general mark of an install. [PDI]
The Store update of 2026-11-28 did write `sys_update_version` rows, for the 3 records that it skipped. [TEST] Each row has `state` = `history`, `source_table` = `sys_store_app` and `sys_created_by` = `system`. The customer version stayed `current` (section 16.9.14). [TEST]
So a Store update writes a `sys_update_version` row for a record that it skips. We did not check the unchanged files of that update. [UNSURE]
The second test saw the same rows again, two per skipped record. The installer loaded the app twice, and each load wrote one row (section 16.9.15). [TEST]

Reports give a recovery order for a page that broke after an upgrade. [COMM] [DOC] First open the Versions related list on the `sys_ux_macroponent` row and go back one version. Then check the `sys_ux_client_script` rows of the page. Then set `sys_ux_screen.macroponent` again when it is empty. The sources are a [Community thread](https://www.servicenow.com/community/developer-forum/ui-builder-page-corrupted-please-help-me-recover-it/m-p/1863875) with replies of a ServiceNow employee, and the official page [Resolve a missing page definition in UI Builder](https://www.servicenow.com/docs/r/zUlSbxoxKPAWFDGUdAoSCw/coV8qyhYGkYXhY_mdWHRdw).

### 16.9.7 A Store update of UI Builder by one REST call

We updated UI Builder and its toolkit apps on dev435256 on 2026-11-27. [PDI] One call did the work: `POST /api/sn_cicd/app/batch/install`. The call named 63 packages.
The Store listing of UI Builder 30.1.12 counts 73 dependencies. [DOC] Our 63 packages are UI Builder itself and 62 of these dependencies. So 11 dependencies were not in our call. Section 16.9.10, point 5, names them. We did not read their versions on the instance. [UNSURE]

| Package | Version before | Version after |
|---|---|---|
| UI Builder (`sn_ui_builder`) | 30.0.31 | 30.1.12 |
| 61 toolkit apps (`sn_uibtk*`) | 30.0.20 | 30.1.3 |
| `sn_uibtk_site_map` | 30.0.4 | 30.1.1 |

[PDI]

The result text was "Successfully installed batch". [PDI]

One flag is stale after the update. [PDI] `sys_store_app.update_available` still shows `true` for these apps. So do not use this flag alone to check an update. Compare the version fields. [PDI]

The version fields are `sys_store_app.version`, `sys_store_app.latest_version` and `sys_store_app.assigned_version`. `sys_store_app.update_date` holds the time of the update. [PDI] On 2026-11-28 all three version fields of `sn_ui_builder` held 30.1.12, and `update_available` was still `true`. [PDI] `sys_upgrade_history.from_version` holds "n/a" on every row of the batch. So that table does not give the old version number. [PDI]

The upgrade history confirms the one call. It holds 1 row of the type `batch_install` and 78 rows of the type `application` for the 63 apps. [PDI] Section 16.9.8 reads these rows in full.

We saw these facts after the update. [PDI]

- A hand-made page from before the update still runs. Its name is "UIBM Gen C". The upgrade log names no "UIBM" row, and no such row has a time stamp from the batch. [PDI]
- The UI interaction builder canvas is still empty. So the old UI Builder version was not the cause. The cause is a missing Diagram Builder record, which is not part of the UI Builder app (chapter 10, section 10.5.6). [PDI] A later update of four more store apps and a "Repair Application" did not bring the record (section 16.9.17). [PDI]

UI Builder 30.1.12 differs from 30.0.31 in some editor details. [TEST] Section 16.10.1 covers the Save button. Section 16.14.1 covers the issues badge and the editor URL. Section 16.17.1 covers the breakpoint menu.

### 16.9.8 What the update of UI Builder 30.0.31 to 30.1.12 did (read from the upgrade history)

This section is first-hand data. We read the upgrade tables of dev435256 on 2026-11-28, after the Store update of section 16.9.7. [PDI] The read wrote nothing. The notes are in `notes/instance/upgrade-read-2026-11-28.md`. The raw reads are in `tests/uibt/UPGRADE-READ/reads/`.

The batch ran from 20:02 to 20:07 Denver time on 2026-11-27. [PDI] The instance was a personal developer instance on the Brazil release, patch 1.

**The six main results.** [PDI]

1. The batch made 79 `sys_upgrade_history` rows and 6,241 `sys_upgrade_history_log` rows.
2. Only 8 log rows are flagged. All 8 come from a clash between ServiceNow apps. None comes from a customer change.
3. No log row names one of our own rows.
4. Most rows with the label "Updated" did not change.
5. The update changed code and bundles. It changed no page record and no property.
6. The update deleted nothing.

**The 79 `sys_upgrade_history` rows.** [PDI]

| Fact | Value |
|---|---|
| Rows with `history_type` = `batch_install` | 1. Its `to_version` holds the name that we gave the batch. |
| Rows with `history_type` = `application` | 78. `to_version` holds the app scope, for example `sn_ui_builder`. |
| Apps with two `application` rows | 15 of the 63 apps, all `sn_uibtk*` apps. 63 + 15 = 78. |
| `sys_upgrade_history.from_version` | "n/a" on all 79 rows |
| `sys_upgrade_history.optimization_mode` | `none` on all 79 rows |
| `sys_upgrade_history.update_set` | empty on all 79 rows |

The second row of an app holds almost only "Unchanged" log rows. We do not know why the installer loads 15 apps twice. [UNSURE]

The row of `sn_ui_builder` has these counters: `changes_processed` 31, `changes_applied` 23, `changes_skipped` 8 and `skipped_error` 8. [PDI] So `changes_processed` counts only the rows that differ: 31 = 23 + 8. The same row has `added` 46, `updated` 1083, `updated_and_different` 21, `updated_and_not_different` 1062 and `unchanged` 1. [PDI]

**The 6,241 log rows by `disposition`.** [PDI]

| `disposition` | Label | Rows |
|---|---|---|
| 1 | Inserted | 107 |
| 2 | Updated | 3,644 (59 on the batch row, 3,585 on the app rows) |
| 7 | Unchanged | 2,482 |
| 9 | Skipped Error | 8 |
| 3, 4, 5, 6, 10, 11, 12 | Deleted, Skipped, Reverted, Not Found, Skipped Manual Merge, Skipped Apply Once, Not Latest | 0 |
| Total | | 6,241 |

The 59 log rows on the batch row all belong to `sn_uibtk_api`: 9 `sys_db_object` rows and 50 `sys_dictionary` rows. [PDI]

**The 8 "Skipped Error" rows.** All 8 belong to the `sn_ui_builder` history row. Each has `changed` = false, `change_type` = `undetermined` and `resolution_status` = `not_reviewed`. [PDI]

| `type` | `target_name` | `file_name` | Scope of the row on the instance |
|---|---|---|---|
| UX Macroponent Definition | UI interactions | `sys_ux_macroponent_3c256816b7002210d89318075e11a949` | `sn_interaction_bui` |
| UX Macroponent Definition | Components | `sys_ux_macroponent_7275614878d02210f877078ac30bba45` | `sn_cmpnt_builder` |
| UX Macroponent Definition | Preset | `sys_ux_macroponent_2501706843324210eeba83020cb8f2e7` | `sn_preset_builder` |
| UX Macroponent Definition | Controllers | `sys_ux_macroponent_c534059743e20210eeba83020cb8f21b` | `sn_cntrl_builder` |
| UX Screen | UI interactions | `sys_ux_screen_38256816b7002210d89318075e11a94f` | `sn_interaction_bui` |
| UX Screen | Controllers | `sys_ux_screen_8134059743e20210eeba83020cb8f21e` | `sn_cntrl_builder` |
| UX Screen | Preset | `sys_ux_screen_3d01f06843324210eeba83020cb8f23a` | `sn_preset_builder` |
| UX Screen | Components | `sys_ux_screen_a7c4290878d02210f877078ac30bba55` | `sn_cmpnt_builder` |

`sys_upgrade_history_log.reason` on each row is "Skipping because file already exists with a different scope: update/<file_name>.xml". [PDI]

The cause is a clash between ServiceNow apps. The UI Builder package ships 4 pages, each as a macroponent and a screen. The same 8 files also belong to 4 other Store apps: the UI interaction builder, the component builder, the preset builder and the controller builder. On the instance each row is in the scope of the other app. So the installer does not load the copy of UI Builder. [PDI]

The vendor last changed these 8 rows between September 2025 and April 2026. We did not edit them. [PDI] So this is not a customer change. The 8 rows keep `resolution_status` = `not_reviewed`. An administrator who opens the list of skipped records sees them. They need no work. [PDI]

**What changed: 427 rows by table.** 3,585 log rows on the app rows are "Updated". Only 427 of them have `changed` = true. [PDI]

| Table | Rows with `changed` = true | What they are |
|---|---|---|
| `sys_ux_lib_component` | 116 | The components of the editor itself, for example `sn-uibtk-props-pane*`, `sn-uibtk-site-map*`, `sn-uibtk-events-pane*`, `sn-uibtk-toolbox*` and `sn-ui-builder*`. No `now-*` page component is in the list. |
| `sys_ux_lib_asset` | 90 | Bundles and source maps, for example `sn-ui-builder`, `@devsnc/uibtk-api`, `@devsnc/sn-uibtk-props-pane` and `@devsnc/ux-rules-engine/29.4.0`, and shared libraries. |
| `sys_security_acl` | 78 | 17 distinct names, all in `sn_uibtk_api`. They cover `sys_uib_hook`, `sys_uib_search_facet*`, `sys_ux_macroponent_rule`, `sys_ux_diagnostic_rule*` and others. |
| `sys_script_include` | 63 | The server classes of the builder API in `sn_uibtk_api`, for example `Macroponent`, `Screen`, `AppRoute`, `PageProperty`, `ClientScript`, `UXEvent`, `Controller` and `VersionsHandler`. |
| Field Label (`sys_documentation`) | 50 | Labels of 9 tables of `sn_uibtk_api` and their fields |
| `sys_module` | 25 | Server modules of `@devsnc/uibtk-api/30.1.3` and `@devsnc/ux-rules-engine/29.4.0` |
| `sys_security_acl_role` | 3 | Role rows of two ACLs |
| `sys_script` | 1 | The business rule "Extract translations from UIB Hook" |
| `sys_script_client` | 1 | The client script "Setup based off Target Type" |
| Total | 427 | |

[PDI]

The update inserted 107 rows: 102 `db_image` rows, 2 `sys_ux_lib_asset` rows, 2 `sys_uib_screen_test_values` rows and 1 `sys_ui_action_view` row. [PDI] The two new assets are `uuid/10.0.0/index` and its map.

**What did not change.** [PDI]

- No page record. The log has no row with `changed` = true on `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_event` or `sys_ux_client_script`. The update loaded 205 `sys_ux_macroponent` rows again with no change.
- No property. The batch log has no `sys_properties` row.
- No delete. `disposition` 3 has 0 rows. `sys_metadata_delete` has 0 rows from the time of the batch.
- No new toolbox entry. The update loaded 44 `sys_uib_toolbox_component` rows again with no change.
- No dictionary row of `sys_ux_macroponent`. That table belongs to the platform, not to these Store apps.
- No business rule on a `sys_ux_*` table.

So a minor update of UI Builder is a code update. It changes the editor, its bundles, its server code, its ACLs and its labels. [PDI] This holds for one update from 30.0.31 to 30.1.12. Another update can ship other things. [UNSURE]

**"Updated" does not mean changed.** 3,158 of the 3,585 "Updated" rows have `changed` = false. [PDI] The installer loads the file again, and the content is the same. So count rows with `changed` = true, not rows with the label "Updated". We could not prove what `sys_upgrade_history_log.changed` compares. [UNSURE]

**The update keeps the vendor's time stamps.** [PDI]

- Only 6 `sys_metadata` rows have `sys_updated_on` inside the time of the batch. Two are the new `sys_ux_lib_asset` rows, with `sys_updated_by` = `tectonic`.
- No `sys_ux_macroponent` row has `sys_updated_on` inside the time of the batch.
- The script include `VersionsHandler` has `changed` = true in the log. Its `sys_updated_on` is still 2024-11-21.

So a query by `sys_updated_on` does not find the rows that an update loaded. Use `sys_upgrade_history_log`. [PDI]

**No `sys_update_version` rows.** The batch wrote 0 `sys_update_version` rows. Two reads gave 0 rows: one by time, and one by `source_table` = `sys_upgrade_history` with the history ids of the batch. [PDI] A Fluent install does write such rows (section 16.3.5). [TEST] A later Store update wrote such rows for the records that it skipped (section 16.9.14). [TEST] This batch skipped no customized record.

**Our own rows.** [PDI]

| Check | Result |
|---|---|
| Batch log rows with "UIBM" or "uibm" in `target_name` or `file_name` | 0 |
| `sys_metadata` rows on `sys_ux_*` and `sys_uib_*` tables with a name that starts with "UIBM", made before the batch | 101: 79 in `global`, the others in `x_906694_*` scopes |
| Of these 101, rows with `sys_updated_on` inside the time of the batch | 0 |
| Batch log rows for Service Operations Workspace | 0 |

So the update left all 101 rows as they were. [PDI]

**The limit of this read.** The rule "an upgrade skips a record that the customer changed" was NOT exercised. [PDI]

- `sys_update_xml` holds 29 customer update rows for `sys_ux_*` records of Store apps. All 29 are from 2026-10-05, the day the instance was built. None is ours.
- They belong to 9 apps: `sn_aisearch_global` 16, `sn_sow` 5, `sn_hr_sp` 2, and 1 each for six other apps.
- None of these 9 apps was in the batch. Our tests made no customer update on a row of the 63 updated apps.
- So the batch met no customized stock record. It had 0 rows with `disposition` 4 or 10.

A test of the skip rule needs a change to a shipped editable record first, and then an update of its Store app. Chapter 18 proposes this as test UIBW-02. We ran it on 2026-11-28 (section 16.9.14). [TEST] Sections 16.9.10 and 16.9.11 give what other sources say about that case. Section 16.9.13 lists the open tests.

One more fact helps to read older notes. The five Global rows of test UIBT-14 were not on the instance during the update. They were made about 6 minutes after the batch ended. [PDI]

### 16.9.9 The upgrade tables

These are dictionary facts from dev435256 on the Brazil release. [PDI] Appendix A does not list these tables, because they are not UX tables.

**`sys_upgrade_history`** has the label "System Upgrades" and 38 fields. One row is one load: an upgrade, an app install, a plugin activation or an update set commit. The instance holds 254 rows. [PDI]

| `sys_upgrade_history.history_type` | Label | Rows on dev435256 |
|---|---|---|
| `application` | Application | 111 |
| `update_set` | Update Set | 91 |
| `plugin` | Plugin | 46 |
| `batch_install` | Batch Install | 5 |
| `zboot` | Zboot | 1 |
| `upgrade` | Upgrade | 0 |
| `source_control` | Source Control | 0 |

[PDI]

- The counter fields are `changes_processed`, `changes_applied`, `changes_skipped`, `added`, `updated`, `deleted`, `unchanged`, `skipped`, `skipped_error`, `skipped_manual_merge`, `skipped_apply_once`, `skipped_and_different`, `skipped_and_not_different`, `updated_and_different`, `updated_and_not_different`, `copies_to_review`, `auto_resolved` and `summary`. [PDI]
- The reference fields are `update_set`, `tracker`, `task_board`, `upgrade_plan_history` and `document_id`. [PDI]
- `optimization_mode` has the values `none`, `hash_lookup` and `change_list`. `summary_complete_status` has the values `waiting`, `calculating` and `complete`. [PDI]

**`sys_upgrade_history_log`** has the label "Upgrade Details" and 33 fields. One row is one file of one load. The instance holds 42,642 rows. [PDI]

Its fields include `upgrade_history`, `disposition`, `type`, `target_name`, `file_name`, `file_path`, `reason`, `changed`, `change_type`, `resolution_status`, `target_state`, `type_priority`, `replace_on_upgrade`, `plugin`, `payload`, `payload_diff`, `comments` and `sys_source_table`. [PDI]
`type` has no choice list. It holds the label of the file type, such as "UX Macroponent Definition", "UX Screen" or "Access Control". [PDI]

The choices of `sys_upgrade_history_log.disposition`: [PDI]

| Value | Label | Value | Label |
|---|---|---|---|
| 1 | Inserted | 101 | Inserted (second pass) |
| 2 | Updated | 102 | Updated (second pass) |
| 3 | Deleted | 103 | Deleted (second pass) |
| 4 | Skipped | 104 | Skipped (second pass) |
| 5 | Reverted | 105 | Reverted (second pass) |
| 6 | Not Found | 106 | Not Found (second pass) |
| 7 | Unchanged | 107 | Unchanged (second pass) |
| 9 | Skipped Error | 201 | Base Inserted |
| 10 | Skipped Manual Merge | 202 | Base Updated |
| 11 | Skipped Apply Once | 203 | Base Deleted |
| 12 | Not Latest | 301 | Fatal Error |
| | | 302 | Not Loaded |
| | | 303 | Sanitized |

The other choice fields: [PDI]

| Field | Values |
|---|---|
| `resolution_status` | `not_reviewed` (Not Reviewed), `reviewed` (Reviewed), `reviewed_retained` (Reviewed and Retained), `reviewed_merged` (Reviewed and Merged), `reviewed_reverted` (Reviewed and Reverted), `always_retain` (Always Retain) |
| `change_type` | `not_evaluated`, `code` (Code changed), `no_code` (Code unchanged), `undetermined` (Unable to determine) |
| `target_state` | `active`, `inactive`, `undetermined` |
| `type_priority` | 1 to 5 |
| `changed` | A boolean with no choices |

How the instance uses the values, over all 42,642 rows: [PDI]

| `disposition` | Rows | Where |
|---|---|---|
| 1, 2, 7 | 41,655 | Everywhere |
| 6 Not Found | 865 | Four apps, most in `sn_build_agent` |
| 10 Skipped Manual Merge | 83 | `sn_build_agent` 61, `sn_aiux_builder` 22 |
| 12 Not Latest | 10 | Three apps |
| 3 Deleted | 9 | Four sources; one is our own application `x_906694_uibm_a` |
| 9 Skipped Error | 9 | `sn_ui_builder` 8 (section 16.9.8), `sn_workspace_sta_0` 1 |
| 11 Skipped Apply Once | 8 | Two apps |
| 4 Skipped | 3 | `sn_build_agent` 2, `sn_aixf` 1 |

`resolution_status` = `not_reviewed` is on 83 rows. They are 72 of the 83 rows with `disposition` 10, all 9 rows with `disposition` 9, and 2 of the 3 rows with `disposition` 4. Rows with `disposition` 3, 6, 11 and 12 have an empty `resolution_status`. [PDI]
These counts are from the read before our upgrade test. The test added 3 rows with `disposition` 4 and an empty `resolution_status`. One of them is now `disposition` 5 (Reverted) (section 16.9.14). [TEST] So `disposition` 4 does not always come with `not_reviewed`.

One example of a row that waits for a review: `disposition` = 10, `type` "System Property", `target_name` `sn_build_agent.tier_override`, `reason` "Property sn_build_agent.tier_override already exists and is private". [PDI]

In the whole history of the instance, the only flagged rows on UX tables are the 8 rows of section 16.9.8. Before the batch, 9,720 log rows named `sys_ux_*` and `sys_uib_*` files. All were Inserted, Updated or Unchanged. [PDI]

**`sys_store_app`** holds the version of each Store app. [PDI]

| `sys_store_app` field | Value for `sn_ui_builder` on 2026-11-28 |
|---|---|
| `version` | 30.1.12 |
| `latest_version` | 30.1.12 |
| `assigned_version` | 30.1.12 |
| `update_available` | true (stale, section 16.9.7) |
| `install_date` | 2026-10-05 |
| `update_date` | 2026-11-27, 20:07 Denver time |
| `last_installed_from` | `out_of_band` |

[PDI] The table has more version fields: `build_version`, `assigned_build_version` and `auto_update`. `sn_uibtk_api` holds 30.1.3 in all three version fields. `sn_uibtk_site_map` holds 30.1.1. [PDI]

**`sys_uib_hook`** has the label "UI Builder Hook". Its scope is `sn_uibtk_api`. It is the notice table of UI Builder. [PDI]
dev435256 has 1 row. Its `hook_type` is `NOW_MODAL#DUPLICATE_POPUP`, and its `context_table_name` is `sys_ux_screen`. The row is in a Service Operations Workspace scope. [PDI]
The `hook_payload` of the row holds a notice for the author who duplicates a variant. It starts: "Duplicated variants will not automatically receive upgrades." It then points the author to the admin center of the workspace, with a button "Go to SOW Admin Center". [PDI]
So the product tells the author in one place that a duplicated variant gets no upgrades. [PDI]
The notice is not general. [TEST] The row is in the scope `sn_sow_record`, and `context_table_document_id` binds it to one document. We duplicated a variant of the experience "Service Operations Workspace Admin Center" in UI Builder 30.1.12. No such message showed (section 16.9.14). [TEST]

**Other tables.** [PDI]

| Table | Fact |
|---|---|
| `sys_upgrade_state` (label "Upgrade State") | More than 141,000 rows. Fields: `name`, `key`, `order`, `sys_package`. The SDK user can read only `sys_id`. |
| `sys_app_version` | The versions that the Store offers. 44 fields, such as `scope`, `version`, `publish_date`, `block_install` and `dependencies`. It has no row for `sn_ui_builder` now, because no newer version is on offer. |
| `sys_metadata_delete` | Fields: `sys_metadata`, `sys_db_object`, `sys_parent`, `sys_update_version`, `sys_audit_delete`, `sys_scope_delete`. 0 rows from the batch. 12 rows on `sys_ux_*` and `sys_uib_*` tables since 2026-11-27, all from our tests. |
| `sys_upgrade_metric` | The timing of one install. Example: `upgrade_type` "Plugin", `upgrade_file` `x_906694_uibm_tg`, `duration` 4478. |
| `sys_upgrade_skipped_record_rule` (label "Upgrade Skipped Record Rules") | Rules that set the review answer for a skipped record. Each has a `condition` on `file_name`. No rule in the sample is about a `sys_ux_*` file. |
| `sys_upgrade_blame`, `sys_upgrade_manifest`, `sys_upgrade_app_version_history`, `sys_copied_base_upgrade_log_mapping`, `upgrade_history_task` | 0 rows |
| `sys_ux_macroponent_rule` (extends `sys_ux_diagnostic_rule`) | The rules behind the issues badge of section 16.14.1. Example: "Too many data brokers on the page", `severity` warning, `builder_context` `page_builder`. The ACLs of this table changed in the update. |
| `sys_ux_diagnostic_rule_dismiss`, `sys_uib_bundle_extension`, `sys_uib_search_facet*` | Other tables of `sn_uibtk_api`. `sys_uib_bundle_extension` has 0 rows. |

**No migration table exists.** `sys_db_object` has no table with `ux_migrat` or `uib_migrat` in its name. The only migration table near UX is `sn_cmdb_ws_config_migration_mapping`, of CMDB Workspace. [PDI] So UI Builder keeps no record of a page migration in a table of its own.

### 16.9.10 What the official sources say

The facts of this section come from the official documentation, the ServiceNow Store and the Horizon Design System site. [DOC] They are not our tests. We read each page in a browser on 2026-11-28. The notes are in `notes/web/unsearched-official-2026-11-28.md`, `notes/web/recheck-official-2026-11-28.md` and `notes/web/unsearched-community-2026-11-28.md`.

**1. The skip rule.** [DOC]

- The page on Service Operations Workspace says that the upgrade process "automatically skips changes to objects that have been customized". ([Customizing Service Operations Workspace for ITSM](https://www.servicenow.com/docs/r/MlbQAgTiiiMOLOw9T36wJg/6jqrPteg6Tmu5i5fMbYtaw), Zurich)
- The page on Workforce Optimization for ITSM says that all its UI Builder pages and page variants are read-only. A customer copies a variant and changes the copy. Later automatic updates of the original do not reach the copy. ([Customize a Workforce Optimization for ITSM page](https://www.servicenow.com/docs/r/zurich/it-service-management/workforce-optimization-for-it-service-management/customize-wfo-itsm-page.html), Zurich)
- So the documents state both halves of the mechanism of section 16.9.2. A changed shipped record is skipped. A copy is not updated.

**2. The values and lists of Upgrade Center.** [DOC] The source is [Review skipped records using related lists](https://www.servicenow.com/docs/r/yokohama/platform-administration/upgrade-center/uc-access-rl.html) (Yokohama).

| Disposition label | Meaning on the page | Value on dev435256 (section 16.9.9) |
|---|---|---|
| Inserted, Updated, Deleted | The system inserted, updated or deleted the record. | 1, 2, 3 |
| Skipped | The system did not change the record, to keep a customization. | 4 |
| Skipped Error | The system skipped the file for a reason such as: "the record already exist in the system in a different scope". Only a maint user can edit this value. | 9 |
| Reverted | The record went back to the base version. | 5 |
| Table not found | The system did not find the table of the record. | 6 (label "Not Found") |
| Unchanged | The base file has not changed since the last release. | 7 |
| Skipped Manual Merge | The update needs work by a person. | 10 |
| Skipped Apply Once | An "apply once" file was already applied. | 11 |
| Not Latest | A later change in the same upgrade overwrote this one. | 12 |

- The meaning of "Skipped Error" fits our 8 rows of section 16.9.8. Their reason was a file with a different scope. [PDI]
- A Fluent install gives the same disposition for a row of an own data table that exists already. The row has no scope, and the new values are not written (chapter 13, section 13.10.5). [TEST AD2027]
- The related lists of an upgrade record are: Skipped Changes to Review, Skipped Changes Reviewed, Copies to Review, Copies Reviewed, Customization Unchanged, Changes Applied, Claim Outcomes to Review and Upgrade Details. [DOC]
- "Customization Unchanged" holds records that were skipped for a customization, where the base file did not change since the last upgrade. [DOC] On dev435256 the label is "Customizations Unchanged". All 3 skipped records of our first test were in this list, and "Skipped Changes to Review" was empty (section 16.9.14). [TEST] In the second test, 2 records that the vendor also changed stood under "Skipped Changes to Review" (section 16.9.15). [TEST]
- The priority runs from 1 to 5. Priority 1 is for UI pages, UI macros "and more". Priority 2 is for business rules and ACLs. Priority 5 is "other". The page does not place the `sys_ux_*` tables in a priority. [DOC] In our test the skipped `sys_ux_macroponent` and `sys_ux_screen` rows got `type_priority` 5 (section 16.9.14). [TEST]
- A field "Claim Status" shows if two applications load the same file. [DOC]

**3. The answers to a skipped record.** [DOC] The source is [Process the skipped records list](https://www.servicenow.com/docs/r/platform-administration/upgrade-center/uc-process-skipped-records.html) (Brazil).

| Action | Resolution that the record gets |
|---|---|
| Keep the customer version | Reviewed and Retained |
| Merge on the "Resolve Conflicts" form | Reviewed and Merged |
| "Revert to Base System" | Reviewed and Reverted. The page says that "Reapply Changes" brings the customer version back. Our test shows that it does not (see below). |
| Look, and do nothing | Reviewed |
| No review | Not Reviewed |

The upgrade detail records do not move to another instance. Export the comments and resolutions to keep them. [DOC]

Our tests used three of these actions (sections 16.9.14 and 16.9.15). [TEST]

- "Revert to Base System" gave the resolution "Reviewed and Reverted", and the button "Reapply Changes" took its place. It applies the NEW vendor state. For a file that the vendor deleted, it deleted the record. [TEST]
- "Save Merge" on the "Resolve Conflicts" form gave "Reviewed and Merged". On a client script row it wrote only the log row when no field was changed on the form. [TEST] On a page row it also wrote the record again (test UIBT-202, section 16.9.18). [TEST]
- "Reviewed and Retained", set in the field Resolution, changed only the log row. [TEST]
- "Reapply Changes" does NOT bring the customer version back on dev435256 (UI Builder 30.1.12, test UIBT-202). [TEST] It applies the vendor file again. A script that the vendor deleted stayed deleted. A reverted screen stayed on the vendor version and did not get our value back. Each press writes one more `sys_update_xml` row with the vendor payload, in the current update set of the session. It writes no `sys_update_version` row. The log row goes from `disposition` 5 "Reverted" back to 4 "Skipped". `resolution_status` stays `reviewed_reverted`. Section 16.9.18 has the detail. The documentation page above may describe an older release, or another meaning of "changes".

The plain value "Reviewed" is not tested. [UNSURE]

**4. No shipped skipped-record rule covers a `sys_ux_*` table.** [DOC]

- Skipped record rules can answer a skipped record with no person. From Xanadu, ServiceNow ships active rules that keep the customer version. ([Default skipped rules](https://www.servicenow.com/docs/r/VbEA8DxUy61CFZ25mbYrcQ/sskyMsOh0mYORoR5l2T37A), Yokohama)
- The page lists these tables: `sys_ui_section`, `sys_ui_form`, `sys_ui_form_section`, `sysevent_email_action`, `sys_ui_related_list`, `sys_ui_list`, `sys_choice`, `sys_choice_set`, `sys_report`, `pa_dashboards` and `wf_workflow`. It adds `wf_workflow_version`.
- No `sys_ux_*` table and no `sys_uib_*` table is on the list. So a skipped UI Builder record always waits for a person.
- Our read of `sys_upgrade_skipped_record_rule` on dev435256 agrees (section 16.9.9). [PDI]

**5. The Store listing of UI Builder 30.1.12.** [DOC] The source is the [Store listing "UI Builder"](https://store.servicenow.com/store/app/a7f8ef2e1be06a50a85b16db234bcba3).

| Fact | Value |
|---|---|
| App scope | `sn_ui_builder` |
| Price | Free |
| Application type | Standalone Application |
| Compatibility | Brazil, Australia, Zurich, Yokohama |
| Versions offered for Brazil | 30.1.12 and 30.0.37 |
| Release date of 30.1.12 | 2026-11-05 |
| Dependencies | 73, all applications |

- The release notes of 30.1.12 call it a patch release with three items. One changes the prompt text in the list visualization. One fixes route loading that read the full page records for every screen and caused out-of-memory errors. One is a security and access control update.
- This fits our read. Our update changed code, ACLs and bundles, and no page record (section 16.9.8). [PDI]
- The 73 dependencies have these versions: 61 at 30.1.3, 1 at 30.1.1, 4 at 30.1.12, 2 at 30.0.7, 1 at 30.0.6, 2 at 29.0.9, 1 at 29.1.0 and 1 at 26.1.3.
- Our batch call named 63 packages: UI Builder itself and 62 dependencies (section 16.9.7). [PDI] The 62 match the 61 at 30.1.3 and the one at 30.1.1 by version number.
- So 11 dependencies were not in our call: `sn_builder_core`, `sn_cmpnt_builder`, `sn_cntrl_builder`, `sn_preset_builder`, `sn_ui_interaction`, `sn_ui_int_modals`, `sn_interaction_bui`, `sn_form_int_behav`, `sn_list_int_behav`, `sn_list-selector` and `sn_ux_formula_test`.
- We did not read the versions of these 11 apps on dev435256 before or after the update. [UNSURE] Four of them are the apps of the 8 "Skipped Error" rows (section 16.9.8). They are the component builder, the controller builder, the preset builder and the UI interaction builder. [PDI]
- A sister listing names the main app. The listing [sn-uxf-formula-parser](https://store.servicenow.com/store/app/5409236e1be06a50a85b16db234bcbd7) has the scope `sn_ux_formula_test`. Its text calls UI Builder the "UI Builder (sn-ui-builder)" store app. So the spoken app id of the videos is the package name, and the scope is `sn_ui_builder`.

**6. The release notes are silent on removals and deprecations.** [DOC]

- The combined UI Builder release notes have the sections "Removed" and "Deprecations". Each family has the text "No updates for this release" there. We saw this for two families in the [notes from Washington DC to Zurich](https://www.servicenow.com/docs/r/zurich/delta-washingtondc-zurich/zurich-washingtondc-uibuilder-release-notes.html), and for two more in the [notes from Australia to Brazil](https://www.servicenow.com/docs/r/delta-australia-brazil/brazil-australia-uibuilder-release-notes.html). The four families are Washington DC, Xanadu, Australia and Brazil. The tool cut the text for Yokohama and Zurich.
- The section "Important information for upgrades" says "No updates" for Australia and Brazil too.
- The [Next Experience Components release notes](https://www.servicenow.com/docs/r/release-notes/component-rn.html) for Brazil have no part on removals or deprecations. The [combined component notes from Washington DC to Zurich](https://www.servicenow.com/docs/r/zurich/delta-washingtondc-zurich/zurich-washingtondc-nextexperiencecomponents-release-notes.html) say "No updates" under both headings.
- So the release notes do not warn of the changes that customers report in section 16.9.11. Do not read "No updates" as "nothing changes for a customized page".
- The deprecations that touch this subject stand on other pages:

| Family | What | Source |
|---|---|---|
| Zurich | The role `ui_builder_admin` left the plugin "AES Portal UI Template" (`sn_portal_starte_0`). Admins and delegated developers keep access. | [DOC] ([Zurich deprecations](https://www.servicenow.com/docs/r/zurich/release-notes/rn-summary-deprecated-info.html)) |
| Zurich | The page has no entry for UI Builder, Agent Workspace, Core UI or an app shell. | [DOC] (same page) |
| Australia | The legacy interfaces UI11 and UI15 are deprecated (chapter 1, section 1.5.2). | [DOC] ([Australia deprecations](https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-deprecated-info.html)) |
| Australia | The "Dashboard overview" page template moved to the legacy templates. Its new name starts with "Deprecated". It still works. The page advises the "Dashboard library" template. | [DOC] (same page) |
| Brazil | Workforce Optimization for ITSM is prepared for a later deprecation. New instances do not get it. | [DOC] (the Workforce Optimization page of point 1) |

**7. The release notes do list behaviour changes.** [DOC]

- The combined component notes list changes of shipped components under "Changed". Named for Xanadu: Highlighted value, Date-time, Email composer, Checklist and Form. Named for Yokohama: Pill, Modeless dialog, Stepper, Form, Form controller and Attachments. We confirmed the names on the page. We did not read the wording of each change again. So the detail of each change is reported by a search summary. [UNSURE]
- For Zurich, the UI Builder notes list three changes from version 28.2. The Now Assist panel floats. The Create a page wizard has a page "Type" field. The Experience view changed.
- For Australia, the notes say that from version 29.2 the UI interaction diagram can be edited in place. Events can start a UI interaction. The notes say that the older way, UXF client actions, needed manual wiring on each page.
- For Brazil, the component notes say that a data visualization chart moved from the Xenolith library to Highcharts. The move comes "with no change" to existing charts, configurations and data sources.
- One more change is reported by a search summary. In Australia the display setting "Height" left one component and is now on the Styles tab. [UNSURE]

**8. A product can ship a new variant next to the old one. `sys_ux_screen.order` decides.** [DOC]

- The documents describe this for the Governance, Risk and Compliance apps of version 17. ([Revert record page templates to the pre-17.x version](https://www.servicenow.com/docs/r/DDKNGuzcS_gt6P_P4KM3Dg/YkvMuX1we1SR0xmEeI2ttA)) After the upgrade, the screen collection of the record page holds two `sys_ux_screen` rows: "Record default" and "Risk record page".
- A high `order` on the new variant keeps the old page. A low `order` moves to the new page. The path in UI Builder is Menu > Developer > Open variant collection, then the UX Screens tab. The role is `workspace_admin`.
- Service Operations Workspace did the same with "SRP Record" next to "Record SNC". The page [Configure Standard Record Page in Service Operations Workspace](https://www.servicenow.com/docs/r/Recj91eIo1YnsOabQjgskg/EFpmj67gLlgq6Hs6ajEY4Q) (Xanadu) says three things. Before version 4.0, a customer changed the Incident record page through "Record SNC". A copy of the record page keeps a reference to the original controller. And ServiceNow does not recommend customizing the Incident record page, and gives no support for such record page customizations.
- So this kind of upgrade makes no skipped record and no conflict. It changes which page users see.

**9. New static tabs do not reach customized variants.** [DOC]

- Static tabs of a newer release are not added to a customized variant at upgrade. ([Restore Recommended Actions on record page variants after upgrade](https://www.servicenow.com/docs/r/5M2H7PAkXUuakbtz~5Kfeg/WLur6tGpdJWZo7MTgg5BuQ))
- The example is the tab Recommended Actions on the default record page of Customer Service Management.
- The fix is to activate the sub-page variant in the page collection, or to add the tab by hand.

**10. Preset values do not follow upgrades.** [DOC] Horizon says this on about 30 component pages. Our own test shows more (section 16.9.15). [TEST] On UI Builder 30.1.12, a preset value that the customer did not override followed a Store update, at the storage level and in UI Builder. An overridden value stayed. So read the Horizon sentence as a statement about overridden values. That reading is ours. [UNSURE] Section 16.9.1 has both statements and the limits of the test.

**11. Deprecated or replaced components and pages.**

| What | State | Replacement | Evidence |
|---|---|---|---|
| `now-record-list-connected`, `now-record-list-connected-related`, `now-record-list-connected-snapshot` | Maintenance only since Zurich. Existing pages keep working. | The record list bundle ("Record List" in the toolbox) | [DOC] ([Horizon](https://horizon.servicenow.com/workspace/components/now-record-list-connected)) |
| `now-chart-donut-pie` | Marked for deprecation since San Diego. Still listed for Brazil. | `now-vis-pie-wrapper` | [DOC] ([Horizon](https://horizon.servicenow.com/workspace/components)) |
| Record Tabs component | Replaced in the record page template in Tokyo | Tabs | [DOC] ([Horizon, Record page template](https://horizon.servicenow.com/workspace/page-templates/record?release=brazil)) |
| The "Dashboard overview" page template | Moved to the legacy templates in Australia | "Dashboard library" template | [DOC] (point 6) |
| The `sys_cb_metadata` wrapper row of a component made in the component builder | Gone by February 2026. Tools that looked for it broke. | The editor URL now holds the `sys_ux_macroponent` sys_id. | [COMM] ([blog of a practitioner](https://myuibcorner.com/2026/02/12/ui-builder-dock-for-servicenow-v1-0-17/)) |
| The page "Record SNC" of Service Operations Workspace | Replaced in version 4.0. A customer quotes a support case: the variant "is no longer supported", and newer versions of the workspace remove it. | "SRP Record" | [DOC] (point 8) [COMM] ([thread](https://www.servicenow.com/community/developer-forum/sow-change-record-overview-tab-loads-blank/m-p/3554740)) |

Two of these are now checked on dev435256. [TEST] Test UIBW-17: the table `sys_cb_metadata` still exists with 25 old shipped rows, and a component made today in the builder gets no row there (chapter 8, section 8.7.3). Test UIBW-18: the three old list components are internal, so the toolbox does not offer them; a hand-made node still renders, and the editor shows no warning at page level (chapter 7, section 7.4.9). The other rows were not checked. [UNSURE]

**12. Release by release.** Each row gives what an upgrade to that release changes or flags. "Notes" means the three release note sections of point 6. A date is the date of the release or of the source.

| Release; UI Builder version | Date | What changes or is flagged | Evidence |
|---|---|---|---|
| Quebec, Rome | 2021 | Pages from these families use the old layout system. They can run the layout wizard later (section 16.9.5). | [DOC] |
| San Diego | 2022-02 | The new layout system arrives. New variants use it. Old pages keep the old system until a developer runs the wizard. | [COMM] (section 16.9.5) |
| Tokyo | 2022-08 | Red and orange marks on variants. An orange variant is read-only until the developer decides. Presets and controllers arrive with a new record page template. | [COMM] (section 16.9.5) |
| Tokyo Patch 10, Utah Patch 7a | 2023 | A defect: "Duplicate page" writes `sys_ux_addon_event_mapping` rows with the scope of the source (section 16.9.11, point 5). | [COMM] |
| Vancouver | 2023-09 | The scope defect is gone on a new Vancouver Patch 2 instance. Skipped record rules arrive in Upgrade Center as inactive samples. The toolbox and the column layouts change. | [COMM] |
| Washington DC; 25.x, last 25.2.6 | 2024-03 | UI Builder becomes a Store app. From now on a family upgrade and a Store update are two events. Form Builder opens inside UI Builder. | [DOC] [COMM] |
| Xanadu base; 26.0.35 | 2024-08 | Notes: no updates. Responsive authoring turns on, for new pages. Five shipped components change behaviour (point 7). Ten new skipped record rules, nine active, none for a UX table. | [DOC] [COMM] |
| Xanadu Store Release 1; 26.1.66 | listed 2024-08-15 | The first Store release of the family. | [COMM] |
| Xanadu Patch 1 | 2024-10 | A report: UI Builder opens no workspace until the package `@devsnc/uibtk-api` is repaired. | [COMM] |
| Xanadu Store Release 2; 26.2.70 | 2024-12 | Builder Assistant with a count of errors and warnings, guided event creation. One user reports emptied dynamic bindings after the update. | [COMM] |
| Xanadu, workspaces on a child of the Case table | 2025-03 | A report: custom form actions vanish. A `sys_ux_form_action_layout` row decides the buttons (section 16.9.11, point 6). | [COMM] |
| Yokohama; 27.x | 2025 | Six shipped components change behaviour (point 7). A report: the shipped layout row "Front-line Case Actions" hides custom actions. | [DOC] [COMM] |
| Zurich; 28.x, 28.2.73 named | 2025-09 to 2026-01 | Notes: no updates. From 28.2: floating Now Assist panel, page type field, new Experience view. The role `ui_builder_admin` leaves one plugin. Reports: the `sys_ux_event` error for a row that exists; a data resource lost on a shipped variant. | [DOC] [COMM] |
| Zurich, product workspaces | 2026-01 | Older workspace list pages lack the gallery view. The way to get it is a new variant from the List page template. | [COMM] |
| Australia; 29.x | 2026 | Notes: no updates. From 29.2: in-place editing of UI interactions; events start UI interactions. UI11 and UI15 deprecated. "Dashboard overview" template moved to legacy. A report: a workspace home page fails to render after the upgrade. | [DOC] [COMM] |
| Brazil; 30.0.37, 30.1.12 | 2026-09, 2026-11-05 | Notes: no updates. One chart moves to Highcharts with no change for existing charts. 30.1.12 fixes route loading. Workforce Optimization for ITSM is prepared for deprecation. | [DOC] |
| Service Operations Workspace 4.0 and later | not dated | "SRP Record" is the current record page. "Record SNC" is the old one. | [DOC] [COMM] |
| Governance, Risk and Compliance 17.x | Zurich time | The update adds a second record page variant. `order` decides old or new. | [DOC] |

The pattern of the version numbers is in chapter 1, section 1.7.3: `<family>.0.x` is the base version, `<family>.1.x` and `<family>.2.x` are the Store releases. Australia went on to 29.6.13, so a family can have more than two Store lines. [DOC]

**13. Notices that the builder shows after an upgrade.**

| Notice or tool | Since | Evidence |
|---|---|---|
| A banner in UI Builder when a newer Store version exists | Washington DC (section 16.9.1) | [VID 5c1Jn3ZhxgI 23:18] |
| Red and orange marks, "Update layout" wizard | San Diego (wizard), Tokyo (marks) | [COMM] (section 16.9.5) |
| A notice that a duplicated variant gets no upgrades. It is one `sys_uib_hook` row, bound to one Service Operations Workspace document. It did not show when we duplicated a variant of another experience. | Row seen on 30.1.12 | [PDI] [TEST] (sections 16.9.9 and 16.9.14) |
| No notice at all about a skipped record. After our Store update, UI Builder showed only the usual scope banner on the customized page. | Seen on 30.1.12 | [TEST] (section 16.9.14) |
| The issues badge with a count of errors and warnings | 26.2.70 | [COMM]; seen on 30.1.12 [TEST] (section 16.14.1) |
| A "Find and fix issue" alert for too many controllers or data brokers on a page, from version 29.4.29. This is reported by a search summary. dev435256 does hold a rule "Too many data brokers on the page" (section 16.9.9). | not confirmed | [UNSURE] [PDI] |
| The error "referencing a sys_ux_event record ... that no longer exists" | Seen by users on Zurich | [COMM] |
| The same error for a `NAV_ITEM_SELECTED` target, only while the editor loads. The `sys_ux_event` row ("Open page or URL") exists. The error went away after the full load. Seen in prompt v1.3 test T3 (2026-11-30) on both paths, on a busy instance, about 20 to 30 seconds after the open. So read the issues badge only after the full load. | Seen on 30.1.12 | [TEST] (`tests/prompt-v1.3/results-T3.md`) |
| "Compare versions" in the page menu. It shows the history of the customer's own variant only. | stated in April 2026 | [COMM] |
| No tool compares a duplicate with the updated original. | stated in April 2026 | [COMM] |

### 16.9.11 What the community reports

The facts of this section are reports. They are not our tests. [COMM] marks a post in the ServiceNow Community, a forum or a blog. The text says "ServiceNow employee" only where the page shows that badge. The searches ran on 2026-11-28. We read the pages of the first search again in a browser (`notes/web/recheck-official-2026-11-28.md`). Chapter 18, section 18.13.12, proposes a test for most claims.

**1. Most shipped pages are read-only. Only the editable ones get skipped.** [COMM]

- A ServiceNow employee writes that most shipped pages are read-only. A customer must duplicate such a page into a new variant. ([Community reply](https://www.servicenow.com/community/next-experience-forum/workspace-change-during-upgrade/m-p/2950520), 2024-06-03)
- Our second test narrows the heading of this point. [TEST] In CMDB Workspace all 124 `sys_ux_macroponent` rows are read-only. But 13 other rows of the app that we changed were skipped: screens, page properties, client scripts, presets, `sys_ux_list` rows and declarative actions (section 16.9.15). So read-only pages do not stop skips in the rows around them.
- The shipped page then keeps getting updates. The customer compares it with the copy and decides.
- A few shipped pages are editable. When a customer edits one, the upgrade skips its updates.
- A page is one record. So the skip is for the whole page, not for one part of it.
- A user in the same thread says that a variant becomes a skipped change. The employee answer does not say this. Read the user statement as not proven.

**2. A duplicated variant is a customer record.** [COMM]

- The upgrade never flags it. No shipped record has its sys_id, so it cannot show as skipped.
- The upgrade never updates it. An employee post of April 2026 says that an update goes to the shipped variant only. ([Platform Academy: UI Builder Ask the Experts](https://www.servicenow.com/community/servicenow-ai-platform-blog/platform-academy-ui-builder-ask-the-experts-your-top-questions/ba-p/3518577))
- The same post says that UI Builder has no merge tool. "Compare versions" shows the change history of the customer's own variant. To take an update, compare by hand and apply the changes again. Or duplicate the updated original again when the changes are large.
- A ServiceNow employee calls the duplicate the recommended practice, and gives a reason. The page configuration is JSON in the macroponent record. The only records that the duplicate step makes outside it are client script records. ([Community reply](https://www.servicenow.com/community/next-experience-forum/best-approach-to-implement-an-oob-workspace/m-p/3256257), 2025-05-09) Point 5 shows a case that does not fit this statement.
- Forum users describe the cost: they build the copy again on the new shipped page after each update. An update set does not help, because it points at the old copy. ([thread](https://www.servicenow.com/community/service-operations-workspace/how-are-we-supposed-to-work-with-configuration-in-service/m-p/3281182))
- This agrees with the videos of section 16.9.3 and with the `sys_uib_hook` notice of section 16.9.9.

**3. Where the skipped records are.** [COMM]

- A ServiceNow employee gives a list filter for the records that a Store update of CMDB Workspace skipped: `sys_upgrade_history_log_list.do?sysparm_query=plugin=sn_cmdb_ws^disposition=4`. ([Common Issues seen in CMDB Workspace](https://www.servicenow.com/community/cmdb-articles/common-issues-found-in-cmdb-workspace/ta-p/3361481), 2025-08-28)
- So `sys_upgrade_history_log.disposition` = 4 marks the files skipped for a customization. `sys_upgrade_history_log.plugin` takes the scope of the Store app. The second point is our reading of the filter. Our own read has the same field and value (section 16.9.9). [PDI]
- A second article by the same employee is about a missing menu bar or missing icons after that update. It names two causes: missing UX page properties, or customizations that were not merged. Its last step is to install the Workspace App Shell app (`sn_app_shell_aw`) again. ([article](https://www.servicenow.com/community/cmdb-articles/cmdb-workspace-faq-how-to-restore-missing-menu-bar-or-icons/ta-p/3361492))
- After an Australia upgrade, one user tells another to filter the skipped changes on `sys_ux_macroponent`, `sys_ux_page_registry` and `sys_ux_screen`. ([thread](https://www.servicenow.com/community/csm-forum/unable-to-display-content-csm-workspace/m-p/3608714), 2026-10-08)
- Skipped record rules: the table is `sys_upgrade_skipped_record_rule`. The history is in `sys_skipped_record_rule_history`. The four actions are Keep My Modifications, Revert and Keep Inactive, Assign to User and Apply Tags. The rules came in Vancouver as inactive samples. One source counts four samples, another counts five. Xanadu added ten rules, nine of them active. ([article of a practitioner](https://www.servicenow.com/community/upgrades-and-patching-articles/exploring-upgrade-center-skipped-record-rules/ta-p/2864060), [blog of a ServiceNow employee](https://www.servicenow.com/community/servicenow-ai-platform-blog/stop-reviewing-every-skipped-record-manually-how-automated-skip/ba-p/3525135))
- The employee blog names two limits. A "Revert" by a rule is not captured in an update set, so repeat it on each instance. And no automated merge exists.

**4. A skipped `sys_ux_macroponent` row can lack "Resolve conflicts".** [COMM]

- A forum user reported in 2022 that a skipped `sys_ux_macroponent` record had no "Resolve conflicts" option. ([thread](https://www.servicenow.com/community/upgrades-and-patching-forum/missing-resolve-conflict-for-a-sys-ux-macroponent-skipped-record/m-p/313937))
- The only advice in the thread was a support case, and to mark the row as reviewed.
- A second user notes that a skipped page is a large change to review: many JSON fields, not one script.
- Our test does not repeat the report. On Brazil patch 1 the form of a skipped `sys_ux_macroponent` row had the button "Resolve Conflicts". It opened `merge_form_upgrade.do` with one row per field and a code editor for JSON fields (section 16.9.14). [TEST] So the report may be out of date. Our test covers one row whose vendor file did not change. The second test opened the form for a `sys_ux_client_script` row that the vendor also changed (section 16.9.15). [TEST] No test of ours opened it for a page that the vendor also changed. [UNSURE]
- The same thread notes that a clone can exclude `sys_upgrade_history_log`. Then a sub-production instance does not hold the history.

**5. The "Duplicate page" scope defect before Vancouver.** [COMM] The source is one [Community post](https://www.servicenow.com/community/next-experience-forum/ux-add-on-mappings-duplicating-into-incorrect-scope-broken-new/m-p/2721695) of a practitioner (2023-11-02).

- Before Vancouver, "Duplicate page" copied the `sys_ux_addon_event_mapping` rows of the page. It gave each copy the scope of the source mapping, not the scope of the new page. One example scope is Common Page Templates.
- The `sys_update_xml` row went to the active update set, with the wrong `sys_update_xml.sys_scope`.
- The export of that update set did not show in Retrieved Update Sets on the target, and the log held nothing. A published application update set left the rows out, with no preview error.
- The result: the "New" button of a duplicated list page worked on the development instance and broke after promotion.
- The writer saw the defect on Utah Patch 7a and Tokyo Patch 10. A new Vancouver Patch 2 instance wrote the right scope.
- The fix by hand: filter `sys_ux_addon_event_mapping` by `sys_ux_addon_event_mapping.parent_macroponent` = the page definition. Add the application column. Make the rows in the wrong application again in the right scope.
- This explains one risk of section 16.9.3: on Tokyo a duplicate lost event mappings.
- It also shows that the duplicate step copies `sys_ux_addon_event_mapping` rows. The employee statement of point 2 names client script records only. The two sources do not agree. Test UIBW-04 lists the records that one duplicate made on UI Builder 30.1.12 (section 16.9.14). [TEST] Test UIBT-202 duplicated a page with 3 mapping rows. The step made 3 `sys_ux_addon_event_mapping` copies that point to the new page (section 16.9.3). [TEST] So the practitioner is right for UI Builder 30.1.12. The copies got `sys_package` = `global`, in Global. The source rows were in Global too. So the old scope defect is not tested for a scoped source mapping. [UNSURE]

**6. Custom form actions are lost after an upgrade to Xanadu or Yokohama.** [COMM]

- Washington DC to Xanadu: one custom workspace lost every UI action, also Save. "Compose Email" and "Request Info" showed in their place. The table extended the Case table. The fix came from a support case: make a `sys_ux_form_action_layout` row for the table. The layout items then fill by themselves. ([thread](https://www.servicenow.com/community/developer-forum/ui-actions-for-one-custom-workspace-have-disappeared-after/m-p/3201718), 2025-03 to 2026-01)
- Washington DC to Yokohama: two custom workspaces under Customer Service Management showed a new set of buttons. An own `sys_ux_form_action_layout` row brought buttons back, but they did not work as before. A second user fixed the fault by deactivating the shipped row "Front-line Case Actions" in `sys_ux_form_action_layout`. A third user confirmed this in June 2026. ([thread](https://www.servicenow.com/community/csm-forum/ui-actions-in-workspace-disappeared-after-upgrade-from/m-p/3256363))
- No post states the cause in one sentence. Our reading: a shipped layout row for Case now also applies to tables that extend Case. [UNSURE]
- Chapter 10, sections 10.9.5 and 10.16, have the table.
- Test UIBW-13 did not see the fault on UI Builder 30.1.12. [TEST] It used an existing custom table whose parent is not Task (`u_cmdb_qb_result_b00b…`, parent `cmdb_qb_result_base`), with no `sys_ux_form_action_layout` row. The new-record form in the workspace "UIBM T50 Workspace" showed **Save**. After the insert of a layout row, the platform linked 5 actions by itself: Save, Update, Compose Email, Copy URL and Delete. It stored `use_layout_items_only` = `true` and `specificity` = `30`. The visible bar did not change. So for 30.1.12 the fact is: a custom non-Task table with no layout row keeps Save on a new record. Limits: the table has no row, so Update and Delete could not show; no upgrade ran between; only `admin` looked. The reports are about tables that extend Case, after an upgrade. They may be out of date, or they may need that case. [COMM] [UNSURE]

**7. Workspaces take up builder features one or two releases late.** [COMM]

- A ServiceNow employee writes that product workspaces adopt new UI Builder features "a release or two" late. ([Community blog](https://www.servicenow.com/community/next-experience-blog/migrating-to-new-list-templates-in-ui-builder-access-the-latest/ba-p/3472306), 2026-01-23)
- To get the new list early, the blog advises a new variant from the List page template with a lower `order`. The `order` may be negative.
- The blog names two things to update first. One is the UI Builder app, 28.2.73 on Zurich at that time. The other is the Store app of the workspace.
- An older list page shows in this way: the Layouts option of its list component has no gallery view.

**8. The vendor ships new variants, and `order` decides.** [COMM] Point 8 of section 16.9.10 has the official text.

- Service Operations Workspace 4.0: the page "SRP Record" replaced "Record SNC". A ServiceNow employee describes the new record page in a [Community blog](https://www.servicenow.com/community/next-experience-blog/service-operations-workspace-showing-related-lists-as-separate/ba-p/2879382).
- Both variants can exist together. When "SRP Record" has the lower `order`, custom tabs on a copy of "Record SNC" stop showing. Users fixed this by a lower `order` on their copy. Support advises to move the change to a variant of "SRP Record".
- A ServiceNow employee explains that "SRP Record" uses the newer design with presets and controllers. ([thread](https://www.servicenow.com/community/service-operations-workspace/duplicate-variant-record-snc/td-p/3036579))
- One report shows the trap. A customer set a condition on "SRP Record" so that it served incidents only. Change records then fell back to "Record SNC", and the Overview tab was blank. Support removed the condition. ([thread](https://www.servicenow.com/community/developer-forum/sow-change-record-overview-tab-loads-blank/m-p/3554740), 2026-05)
- One Xanadu instance had four shipped landing page variants of Service Operations Workspace, with the orders 50, 100, 150 and 200. The two newer ones (50 and 150) had "PAR" in the name and a change date of November 2024. A Yokohama personal developer instance had only the two older ones. ([thread](https://www.servicenow.com/community/next-experience-forum/i-have-four-out-of-the-box-landing-pages-for-sow-why/m-p/3265011), 2025-04)

**9. Store updates of UI Builder: timing and risk.** [COMM]

- A ServiceNow employee advises to update UI Builder "whenever the quarterly store updates are available". He sees a small risk for development in progress. ([thread](https://www.servicenow.com/community/next-experience-forum/any-impacts-in-upgrading-ui-builder-while-in-development/m-p/3120918), 2024-12)
- A user answers with what he saw after an update. Dynamic bindings on some components were empty. A click on a component turned the Save button on. The thread has no answer to this report.
- Employee articles say: do not trust the date of the last Store sync. Sync again before a check for a new version. ([What's New in Xanadu for UI Builder Store Release 2](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-store-release-2/ta-p/3123454))

**10. Breakages by release.** Each row is a report from one or more customers. [COMM] "Search" means that the row is reported by a search summary: we did not read the thread. [UNSURE]

| Release step | What broke | Cause or fix in the report | Source |
|---|---|---|---|
| To Vancouver | UI Builder showed "Internal Server Error (500)" on a page or variant. | The system property `com.glide.script.interpret.short.expressions.threshold` had a non-default value. The article says to delete it. Two users say the error stayed. | [Community article](https://www.servicenow.com/community/developer-articles/ui-builder-defect-notification/ta-p/2742155), by a practitioner; it names KB1541877 |
| To Vancouver | Pages of a portal shell experience were blank on some loads. | No parent app; PRB1625935 (section 16.9.6) | [thread](https://www.servicenow.com/community/developer-forum/getting-blank-page-or-page-defination-fails-to-load-in-ui/td-p/2831470) |
| Washington DC to Xanadu | Every UI action was gone in one custom workspace, also Save. | Point 6 | Point 6 |
| Washington DC to Yokohama | Custom form actions were replaced by a new set of buttons. | Point 6 | Point 6 |
| To Washington DC | The configuration panel was hidden in the editor of an HR workspace page. | No answer. Another thread points to the plugin `sn_uibtk_uxv_resol`. | [thread](https://www.servicenow.com/community/developer-forum/getting-blank-page-or-page-defination-fails-to-load-in-ui/td-p/2831470), [thread](https://www.servicenow.com/community/app-engine-forum/ui-builder-not-opening-any-workspaces-after-upgrade-to-xenandu/m-p/3070413) |
| To Xanadu Patch 1 | UI Builder opened, but no workspace opened in it. | Repair or revert of the `@devsnc/uibtk-api` package, with support | [thread](https://www.servicenow.com/community/app-engine-forum/ui-builder-not-opening-any-workspaces-after-upgrade-to-xenandu/m-p/3070413) |
| To Xanadu | One dashboard page loaded with no end in the editor. | The report points to KB1588230, which we did not read. | Search |
| To Yokohama | The page "Welcome Settings" of a workspace was no longer listed in UI Builder. The instance was a personal developer instance. | No answer | [thread](https://www.servicenow.com/community/service-operations-workspace/issue-after-upgrading-to-yokohama-quot-welcome-settings-quot/m-p/3405793) |
| To Zurich | A page "could not be found". The editor showed the `sys_ux_event` error for a row that exists. | No fix. | [thread](https://www.servicenow.com/community/app-engine-forum/after-zurich-upgrade-my-ui-builder-page-is-not-working-error-is/m-p/3455264) |
| Zurich | A new data resource on a shipped Playbook Experience variant saved, and was gone after a refresh. A duplicate kept it. | No cause. | [thread](https://www.servicenow.com/community/developer-forum/ui-builder-data-resource-not-persisting-after-save-and-refresh/m-p/3544001) |
| Zurich | The UI Builder home page was blank. | An error on the plugin `sn_uibtk_api`; update it. KB2723036. | Search |
| To Australia | The home page of a Customer Service Management workspace did not render. | Advice of a user: check the skipped UX records, test with the custom variant off, then make a new duplicate of the shipped variant. | [thread](https://www.servicenow.com/community/csm-forum/unable-to-display-content-csm-workspace/m-p/3608714) |
| UI Builder Store update, March 2025 | Every experience showed "No URL and/or Screen". | The only advice: repair the plugin and the plugins that depend on it. | [thread](https://www.servicenow.com/community/next-experience-forum/ui-experience-blank-pages-after-ui-builder-update/m-p/3220698) |
| UI Builder Store update, December 2024 | Emptied dynamic bindings; Save turns on at a click. | No answer (point 9) | Point 9 |
| Store update of CMDB Workspace | Missing menu bar or icons | Point 3 | Point 3 |
| Any | A copied page of Dispatcher Workspace | KB2095471: make a new update set, duplicate the variant, and do it again after each upgrade. | Search |

Our own Store update of 2026-11-27 showed none of these faults (section 16.9.7). [PDI] One clean update does not disprove a report of a fault on another release.

**11. "Repair the plugin" is the common first advice.** [COMM] In these threads it worked one time, with support. It failed three times. So do not rely on it.

**12. How people handle upgrades.** [COMM]

- Duplicate the variant and give the copy a lower `order`. Keep the shipped variant active as the reference. Compare after each upgrade. This is the advice of ServiceNow employees.
- Prefer a declarative action, a sub-page in a page collection, or an extension point to a copy of the page.
- Keep a written list of each change on a copy. The copy must be built again on the new shipped page.
- Start a new update set before a duplicate, so that one set holds all new records.
- Before an edit of a sub-page, check which parent record page serves the route. Service Operations Workspace has sub-pages of the same name under "Record SNC" and under "SRP Record". A ServiceNow employee reports an edit of the wrong one. ([thread](https://www.servicenow.com/community/developer-forum/created-a-variant-of-a-sub-page-in-ui-builder-workspace-still/m-p/3148357))

### 16.9.12 A check list for after an upgrade

The list follows from sections 16.9.2 to 16.9.11 and from our own updates (sections 16.9.14 to 16.9.17). Each step names its evidence. Use it after a family upgrade, a patch, and a Store update of UI Builder or of a workspace app.

| Step | What to do | Why | Evidence |
|---|---|---|---|
| 1 | Read `sys_upgrade_history_log` for the new `sys_upgrade_history` rows. Filter on `disposition` = 4, 9 or 10. For one Store app, add `plugin` = the app scope. Do not filter on `resolution_status` = `not_reviewed` alone. | These rows are the flags. A skipped row can have an empty `resolution_status`. All 25 customized records of our tests got `disposition` 4. | [PDI] (16.9.9) [TEST] (16.9.14, 16.9.15) [COMM] [DOC] |
| 2 | In that list, look at the files of `sys_ux_*` and `sys_uib_*` tables first. Start with `sys_ux_macroponent`, `sys_ux_screen` and `sys_ux_page_registry`. | No shipped rule answers these rows. They wait for a person. | [DOC] (16.9.10, point 4) [COMM] |
| 3 | For each row with `disposition` 9, read `reason`. A reason about "a different scope" is a clash between vendor apps, not a customer change. | Our update left 8 such rows. They need no work. | [PDI] (16.9.8) [DOC] |
| 4 | Count the rows with `changed` = true. Do not count the label "Updated". | Most "Updated" rows did not change. | [PDI] (16.9.8) |
| 5 | Compare `sys_store_app.version` and `sys_store_app.latest_version` for `sn_ui_builder` and the `sn_uibtk*` apps. Do not trust `update_available`. Sync the Store first. | The flag was stale after our update. | [PDI] (16.9.7) [COMM] |
| 6 | Check the 11 dependencies of UI Builder that a batch for `sn_ui_builder` and `sn_uibtk*` does not name. | The Store listing has 73 dependencies. | [DOC] (16.9.10, point 5) |
| 7 | In each screen collection that holds a customer variant, read `sys_ux_screen.order` and `sys_ux_screen.active` of all variants. Look for a new shipped variant. | A new shipped variant with a lower `order` hides the customer copy. No log row shows this. | [DOC] [COMM] (16.9.10, point 8) |
| 8 | Check for inactive sub-page variants in page collections, and for new static tabs on the shipped page. | New static tabs do not reach a customized variant. | [DOC] (16.9.10, point 9) |
| 9 | For each customer variant, open the shipped original and compare by hand. Read the release notes of the workspace app. Compare the length of `sys_ux_macroponent.composition` and the list of client scripts. | No tool compares a copy with the updated original. In our test the original lost 72,000 characters and one client script. The duplicate kept the old content and has no log row. | [COMM] (16.9.11, point 2) [TEST] (16.9.15) |
| 10 | Open each form of a custom table in its workspace. Check the form actions. If custom actions are gone, read `sys_ux_form_action_layout`. | Reports after Xanadu and Yokohama. | [COMM] (16.9.11, point 6) |
| 11 | Open each customer variant in UI Builder and at run time. Read the issues badge. | Reports of pages that no longer open, and of `sys_ux_event` errors. | [COMM] (16.9.11, point 10) |
| 12 | For a page with the old layout system, look for the red or orange mark. | An orange variant is read-only. | [DOC] [COMM] (16.9.5) |
| 13 | For a portal shell experience, check `sys_ux_page_registry.parent_app`. Load the page many times. | PRB1625935 reports blank loads with an empty value. Our 102 loads showed no blank page, with and without a parent app. The problem record may be out of date. A parent app removed the theme and the logo in our tests (section 16.9.6). | [TEST] [COMM] |
| 14 | Write the review answers down before a clone. Upgrade detail records do not move between instances. | The documents say so. | [DOC] (16.9.10, point 3) |
| 15 | On the `sys_upgrade_history` form, read two related lists: "Skipped Changes to Review" and "Customizations Unchanged". Read the counters `skipped_and_different` and `skipped_and_not_different`. Work on "Skipped Changes to Review" first. | A skipped record whose vendor file did not change needs no merge. It is under "Customizations Unchanged", with `changed` false. A record that the vendor also changed is under "Skipped Changes to Review", with `changed` true and `resolution_status` = `not_reviewed`. | [TEST] (16.9.14, 16.9.15) [DOC] |
| 16 | Do not wait for a notice in UI Builder. Read the log. | After our Store update, UI Builder showed no notice about the skipped page. | [TEST] (16.9.14) |
| 17 | After "Revert to Base System", read the "Default" update set of Global. To edit on the "Resolve Conflicts" form, switch to the application of the record first. | The revert wrote a `sys_update_xml` row in Global. From Global, the form said "Not authorized to update this record" and had no buttons. | [TEST] (16.9.14, 16.9.15) |
| 18 | On the "Resolve Conflicts" form, read the row "Action" before you choose. "DELETE" on the left side means that the vendor removed the file. | "Revert to Base System" applies the new vendor state. For a deleted file it deletes the record, with no confirm dialog. If you keep the record, it stays as a row that no page uses. | [TEST] (16.9.15) |
| 19 | After "Save Merge", open the record and check that it holds the merged content. Merge a long text field, such as `sys_ux_client_script.script`, on the record itself. Take the vendor text from `sys_upgrade_history_log.payload`. | On a client script, "Save Merge" wrote only the log row. On a page, it wrote the record again with no field change. The two long text fields of a client script were read-only on the form, also with the session in the app scope. | [TEST] (16.9.15, 16.9.18) |
| 27 | Never press "Reapply Changes" to get a customization back. Keep your own copy of the customer version. Take it from the old `sys_update_xml` row or from `sys_update_version`. | "Reapply Changes" applies the vendor file again. A deleted record stayed deleted. A reverted screen stayed on the vendor version. | [TEST] (16.9.18) |
| 20 | Expect rows under "Skipped Changes to Review" that you did not change. Read `disposition`: 10 is "Skipped Manual Merge". | 5 `sys_choice` rows of Admin Center stood there after our update. We had not changed them. | [TEST] (16.9.15) |
| 21 | Read every `application` row of the app in `sys_upgrade_history`, not only the newest. Read `plugin` on the log rows. | One update wrote two `application` rows for one app. The second row showed every skipped record as "not different". The first row also held log rows of the other app of the batch. | [TEST] (16.9.15) [UNSURE cause] |
| 22 | After an update of an app that ships presets, open the pages that use them. Check the values that you did not override. | Preset values that are not overridden follow the update. The update changed 6 presets and deleted 1. | [TEST] (16.9.15) |
| 23 | For each old custom page, compare the `propertyValues` keys of every node with `sys_ux_macroponent.props` of its component. | A page of 2023 set 2 properties that the component no longer has, and lacked 9 new ones. Nothing reported it. | [TEST] (16.9.16) |
| 24 | For each old custom page, compare every event mapping with `dispatched_events` of the component. Open the Events tab. | A mapping to an event row that is now "[Deprecated]" was hidden in the Events tab. No issue was raised. | [TEST] (16.9.16) |
| 25 | Read the issues badge of old pages for the warning "not eligible for early evaluation". Check that the breakpoint picker shows. | A page of 2023 got the warning for an `EAGER` resource with state-bound inputs. Its layout `3.0.0` hid the picker. | [TEST] (16.9.16) |
| 26 | After an upgrade, check that key records exist, not only the log. For each tool that you need, query one record that the tool reads at start, by its `sys_id`. Also open the tool. | "Unchanged" in `sys_upgrade_history_log` does not prove that the record exists. Our update logged 36 files as "Unchanged", and none of the 36 records was on the instance. | [TEST] (16.9.17) |

Do not look for a duplicated variant in the skipped list. It is never there (section 16.9.3). Both tests confirm it: the log had no row for the duplicate. [TEST]
A read-only page gives no safety here. One UI Builder Save of an editable page customizes the page and its `sys_ux_screen` row. And the rows around a read-only page can be customized too (section 16.9.15). [TEST]

### 16.9.13 Open tests

Tests UPGRADE-TEST and UPGRADE-TEST2 ran on 2026-11-28 and settled some of these points (sections 16.9.14 and 16.9.15). [TEST] The other points are not proven by a test of ours. Each has a planned test in chapter 18, section 18.13.12.

| Open point | Test | State on 2026-11-28 |
|---|---|---|
| Does an update skip a shipped editable page that the customer changed? Which `disposition` does the row get? Does the form offer "Resolve conflicts"? | UIBW-02 | DONE [TEST]: yes. `disposition` 4 (Skipped). The form has "Resolve Conflicts" and "Revert to Base System" (16.9.14). |
| What does the log show when the vendor ALSO changed the customized record ("skipped and different")? Which `resolution_status` does the row get? Does it show under "Skipped Changes to Review"? | UPGRADE-TEST2 (U2) | DONE [TEST] for two `sys_ux_client_script` rows: `disposition` 4, `changed` true, `change_type` `no_code`, `resolution_status` `not_reviewed`, list "Skipped Changes to Review", counter `skipped_and_different` 2 (16.9.15). |
| The same for a PAGE (`sys_ux_macroponent`) that the customer and the vendor both changed. What does the "Resolve Conflicts" form show for `composition`? | None yet | NOT REACHED [UNSURE]. The pages that the vendor changed (32 macroponents of `sn_cmdb_ws`) are read-only. The 5 editable pages that we changed (`sn_admin_center`) were not changed by the vendor (16.9.15). |
| What does each resolution write? | UPGRADE-TEST2, UIBT-202 | DONE [TEST] for "Save Merge", "Reviewed and Retained" and "Revert to Base System" (16.9.15). DONE [TEST] for "Reapply Changes" (test UIBT-202, 16.9.18): it applies the vendor file again and does not bring the customer version back. "Reviewed and Retained" set on the form, and the plain value "Reviewed", are not tested. [UNSURE] |
| Can a long text field be merged on the "Resolve Conflicts" form? | UPGRADE-TEST2, UIBT-202 | ANSWERED [TEST] for `sys_ux_client_script`: no. `script` and `required_translations` are read-only on both sides, also with the session in the app scope (test UIBT-202). The middle cell has no move control. For a JSON field of a `sys_ux_macroponent` row, the first test saw a code editor, but no merged value was saved. [UNSURE for a macroponent] |
| Which field makes UI Builder show a shipped page as read-only? | UIBW-03 | ANSWERED [TEST]: `sys_ux_macroponent.sys_policy` = `read`, and this field alone. A Global test row that got the value by an update set commit is refused by the Table API with the same text as a shipped row (16.8.3). UI Builder shows "Read-only. The page definition has a protection policy." on a shipped row (16.9.15). The custom Global test row with `sys_policy` = `read` shows NO banner in UI Builder (test UIBT-201, 16.8.3). [TEST] So the banner does not follow `sys_policy` alone. What a Save does on that row is not tested. [UNSURE] |
| Which records does "Duplicate" make on UI Builder 30.1.12? Are `sys_ux_addon_event_mapping` rows among them, and in which scope? | UIBW-04 | DONE [TEST] for two pages. Page 1: a screen, a macroponent, 5 client scripts and a test values row (16.9.14). Page 2: 15 rows, with one `sys_ux_event` row and one `sys_ux_applicability_m2m_screen` row (16.9.15). All in the session scope. DONE [TEST] for a page with add-on event mappings (test UIBT-202, 16.9.3): 26 rows, among them 3 `sys_ux_addon_event_mapping` copies with `sys_package` = `global`. The scope of a copy of a scoped mapping is not tested. [UNSURE] |
| Does a page store all preset values or only the overrides? | UIBW-05 | DONE [TEST]: only the reference and the overrides (16.9.4). The second test read 6 more presets and their pages (16.9.15). |
| Do preset values that the customer did not override follow a Store update? | UIBW-06 | DONE [TEST] at the storage level and in UI Builder: yes (16.9.15). Not opened at run time. No page overrode a value that the vendor changed. [UNSURE] |
| Why did one update write two `application` history rows for one app, and log rows with the `plugin` of another app? How does the platform set `change_type`? | None yet | Open [UNSURE] (16.9.15) |
| Does a second variant with a lower `order` and no audience win? What happens at an equal `order`? | UIBW-07 | ANSWERED [TEST] for generated pages by test UIBT-109: the lower `order` wins. At an equal `order` the variant with the lower `sys_ux_screen.sys_id` wins (chapter 15, section 15.6.8). Not run against a shipped variant. "Duplicate" does make an equal `order` by default (16.9.3). [TEST] |
| Do form actions vanish on a custom table whose parent is not Task, with no `sys_ux_form_action_layout` row? | UIBW-13 | PARTLY [TEST]: no, on a new-record form. Save shows without a layout row. A layout row makes the platform link 5 actions by itself and changes nothing visible (16.9.11). Not tested: an existing record, a table that extends Case, an upgrade in between. [UNSURE] |
| Does a portal shell page with no parent app fail on some of 50 loads? | UIBW-01 | DONE [TEST]: no. 0 blank loads in 51, and 0 in 51 with a parent app (16.9.6). Limits: `admin` only, warm cache, one text component. |
| Does the next update see a reverted record as customized again? The revert left a second `sys_update_xml` row. | None yet | Open [UNSURE] |
| What does a family upgrade do? dev435256 has none in its history. | None. A personal developer instance cannot run a family upgrade on request. | Open [UNSURE] |
| Were the 11 other dependencies of UI Builder current on dev435256 after our batch? | A read of `sys_store_app` | PARTLY [PDI]: three of the 11 were behind. `sn_interaction_bui` was on 30.0.3 (latest 30.0.6), `sn_ui_interaction` and `sn_ui_int_modals` were on 30.0.5 (latest 30.0.7) (chapter 10, section 10.5.6). A batch of 2026-11-28 updated these three and `sn_diagram_builder` (section 16.9.17). [TEST] The other 8 were not read. |
| Does an old event mapping to a "[Deprecated]" event row still fire at run time? What does a UI Builder Save do to the hidden mapping? | None yet | Open [UNSURE]. Seen on the Kanban page of 2023; no card was moved, because a move writes to `incident` (16.9.16). |
| Does a full path in `sys_ux_app_config.landing_path` land on an older release? | None. It needs an old release. | Open [UNSURE]. It fails on UI Builder 30.1.12 (test UIBT-138). |

### 16.9.14 What a real upgrade test showed (app `sn_sow_itsm_admin` 9.3.1 to 9.4.2)

This section is our own test. [TEST] We changed stock UX records of one product app. Then we updated that app from the Store and read what the update did. The test id is UPGRADE-TEST.

- Instance: dev435256, a personal developer instance on Brazil patch 1, with UI Builder 30.1.12.
- Time: 2026-11-28, about 15:35 to 16:10 Denver time.
- User: `admin`, with no impersonation. The session application stayed `global` for the whole test.
- Files: `tests/uibt/UPGRADE-TEST/` (`result.md` and four detail files) and `notes/instance/upgrade-test-2026-11-28.md`.

| Part | Status | Result in one line |
|---|---|---|
| 1. An update skips a stock record that the customer changed | PASS, with one limit | The update logged exactly the 3 customized records as `disposition` 4 (Skipped). It logged the 964 other files as 7 (Unchanged). |
| 2. Duplicate a shipped variant and compare | PASS | "Duplicate" made a new `sys_ux_screen`, a new `sys_ux_macroponent` and 5 new `sys_ux_client_script` rows in Global. The copy kept `order` 0. |
| 3. Presets and updates | PARTIAL | The page stores a reference to the preset and only the overridden value. The update part did not run. |
| 4. Blank page with an empty parent app | PASS, fault not reproduced | 0 blank loads in 51 with an empty `sys_ux_page_registry.parent_app`, and 0 in 51 with a parent app. |

**The limit of this test.** Version 9.4.2 changed no file of the app. So all 3 skipped rows are "skipped and not different". The case "the vendor changed the same record" was NOT exercised in this test. That case has the counter `skipped_and_different` and the related list "Skipped Changes to Review". The second test exercised it (test UPGRADE-TEST2, section 16.9.15). [TEST]

**How the app was chosen.** [PDI]

- `sys_store_app` has 271 active rows with `update_available` = `true`.
- 208 of them have a `version` that differs from `latest_version`. For the other 63 the flag is stale (section 16.9.7).
- 64 of the 208 ship `sys_ux_screen` rows or page `sys_ux_macroponent` rows.
- Many shipped pages have `sys_policy` = `read`. UI Builder shows them as read-only. All 13 pages of `sn_sow` and all 8 pages of `sn_sow_itsm_common` have this value. All 73 pages of `sn_cmdb_ws` have it too.
- Other apps ship editable pages. In the ten largest candidate apps, 217 of 428 pages have an empty `sys_policy`.
- We chose `sn_sow_itsm_admin` ("Service Operations Workspace ITSM Admin Center"). It has 14 screens, 10 pages and 111 client scripts. 6 of the 10 pages are editable.
- Its `sys_app_version` row for 9.4.2 names no `dependencies`. An update of `sn_sow_inc` would have pulled in about 15 apps.
- All Service Operations Workspace rows in the Store list show the mark "Incompatible" and `compatibilities` = "Australia;". The installer did not refuse the update.

In the variant settings of UI Builder, a read-only page shows a value in "Protection policy". An editable page shows "None". [TEST] The second test corrects this reading. The box reads the `sys_ux_screen` row. A read-only page of `sn_cmdb_ws` showed "None", because its screen row has an empty `sys_policy` (section 16.9.15). [TEST]

**What one UI Builder Save customizes.** We opened the shipped page "Assign SDM role" with the scope picker on Global. [TEST]

1. A blue banner says: "Different application scope. The page is in Service Operations Workspace ITSM Admin Center." Its button is "Edit in original scope". "Add content" is greyed, and Save is off.
2. After "Edit in original scope" a yellow banner says: "You are editing in the Service Operations Workspace ITSM Admin Center application scope." Its button is "Cancel". The session application does not change.
3. We added one Heading and pressed Save.

That one Save wrote these rows. [TEST]

| Row | What changed |
|---|---|
| The page, `sys_ux_macroponent` "Assign SDM role" | `composition`, `layout` and `required_translations`. Also two fields that we did not touch: `bundles` went from "" to "[]", and `root_component_config` from "{ }" to "{}". |
| Its `sys_ux_screen` row, "Assign SDM role default" | `event_mappings` went from "" to "[]". We did not edit the screen. |
| A new `sys_uib_screen_test_values` row | Made by the Save, in the app scope |
| A new update set "Default" in the scope `sn_sow_itsm_admin` | It holds 3 `sys_update_xml` rows of the category `customer`: the page, the screen and the test values row. |
| `sys_update_version` | The vendor version of each record became `previous` (`source_table` = `sys_store_app`). A new row is `current`, with `source_table` = `sys_update_set`. |

So one Save of a shipped page makes two stock records customer-owned: the page and its screen. [TEST]
We changed a third record by another way. A Table API `PATCH` with `sysparm_transaction_scope` set `description` on the page "Learning Page default". It made the same kind of rows. [TEST]

**The update.** One call did it: `POST /api/sn_cicd/app/batch/install`, with one package and `requested_version` 9.4.2. [TEST]

- The update took about 48 seconds. The result text was "Successfully installed batch".
- It pulled in no dependency. UI Builder and the `sn_uibtk*` apps were not updated.
- After it, `sys_store_app.version`, `latest_version` and `assigned_version` held 9.4.2. `update_available` was still `true`.
- The update made two `sys_upgrade_history` rows: one of the type `batch_install` and one of the type `application`. `from_version` is "n/a" on both.

**The result.** The `application` row has 967 `sys_upgrade_history_log` rows. [TEST]

| `disposition` | Label | Rows | `changed` | `change_type` | `resolution_status` |
|---|---|---|---|---|---|
| 4 | Skipped | 3 | false | `not_evaluated` | empty |
| 7 | Unchanged | 964 | false | `not_evaluated` | empty |
| all other values | | 0 | | | |

The 3 skipped rows are exactly the 3 records with a customer version. [TEST]

| `file_name` | `type` | `target_name` | How we changed it |
|---|---|---|---|
| `sys_ux_macroponent_65336609ff713a10c3bbffffffffff4f` | UX Macroponent Definition | Assign SDM role | Heading added in UI Builder, Save |
| `sys_ux_screen_b9336609ff713a10c3bbffffffffff8c` | UX Screen | Assign SDM role default | Written by the same Save |
| `sys_ux_macroponent_586fbcad9310121004e40b2764891863` | UX Macroponent Definition | Learning Page default | `description` changed by the Table API |

- All three have `plugin` = `sn_sow_itsm_admin`, `type_priority` 5, `replace_on_upgrade` false and an empty `reason`.
- `payload` holds the vendor XML that the update did not apply. `payload_diff` is empty.
- The update wrote the 3 rows first. For about 90 seconds they had no `type` and no `target_name`. Then a summary job filled these fields and wrote the 964 "Unchanged" rows.
- `sys_upgrade_history.summary_complete_status` went from `waiting` to `calculating` to `complete` in that time.

The history counters after the summary job: [TEST]

| Counter on the `application` row | Value |
|---|---|
| `summary` | 967 |
| `unchanged` | 964 |
| `skipped` | 3 |
| `skipped_and_not_different` | 3 |
| `skipped_and_different` | 0 |
| `changes_skipped`, `changes_applied`, `changes_processed` | 0 |
| `updated`, `added`, `deleted`, `copies_to_review` | 0 |

So "Changes skipped" counts only skipped records that differ from the new vendor file. Our 3 rows do not count there. [TEST]
The records stayed as we saved them. We compared every row of the scope before and after: 10 macroponents, 14 screens, 14 routes, 14 screen collections and 111 client scripts. Not one row changed, also not `sys_updated_on`. [TEST]

**The classic forms.** [TEST]

The form of the `sys_upgrade_history` row has the title "System Upgrades".

- Its tabs are "Upgrade History Details" and "Review Skipped Records". Its only button is Delete.
- A help text explains the counter: "Changes skipped - The total number of records that were different from the previous upgrade and the upgrade component was not applied."
- Its related lists are: "Skipped Changes to Review" (empty), "Skipped Changes Reviewed", "Copies to Review", "Copies Reviewed", "Customizations Unchanged (3)", "Changes Applied", "Upgrade Details (967)" and "Claim Outcomes to Review".
- So the 3 rows are under "Customizations Unchanged". They are not under "Skipped Changes to Review".

![The classic form "Upgrade Details" of a skipped record (`sys_upgrade_history_log`), after the Store update of `sn_sow_itsm_admin` from 9.3.1 to 9.4.2 (2026-11-28). Disposition is "Skipped", Type is "UX Macroponent Definition", Target name is "Assign SDM role", Priority is 5 and Resolution is "-- None --". The buttons are Update, Resolve Conflicts, Revert to Base System and Delete. The link "[SN Utils] Versions (0)" comes from a browser extension, not from the product.](../images/req-ch16-20.jpg)

The form of a skipped log row has the title "Upgrade Details".

- Buttons: Update, Resolve Conflicts, Revert to Base System and Delete.
- Fields: File name, Priority, Comment, Resolution, Disposition, Type, Target name, Update set, Plugin and Table.
- The choices of Resolution are: None, Not Reviewed, Reviewed, Reviewed and Merged, Reviewed and Retained, Reviewed and Reverted, and Always Retain.
- Two blue help texts explain the tracking fields and the "Resolve Conflicts" page.
- The related link is "Show Related Record". The related lists are "Upgrade History Tasks" and "Previous Resolutions".

"Resolve Conflicts" opens `merge_form_upgrade.do?sysparm_upgrade_history_log_id=<log sys_id>`.

- The title was "Resolve Conflicts[sys_ux_macroponent]Assign SDM role".
- The page has the columns "Base System" and "Customized", with one row per field. A JSON field gets a code editor.
- With the session in Global the page said: "Not authorized to update this record". It added that the record is in the application "Service Operations Workspace ITSM Admin Center", but Global is the current application. A link there switches the application.
- We saved nothing on this page in this test. Test UIBT-202 later pressed "Save Merge" here, with the session in the app scope and no field changed. [TEST] The macroponent was written again with no field change: `sys_mod_count` went from 80 to 81. The customer `sys_update_xml` row was updated in place. No `sys_update_version` row and no `sys_update_xml` row for the log row were made. The log row got `reviewed_merged` and kept `disposition` 4 (section 16.9.18). A merge with a changed value in the code editor is still not tested. [UNSURE]

![The classic list "Upgrade Details" with the filter `plugin=sn_sow_itsm_admin^disposition=4` (2026-11-28). It has 3 rows: `sys_ux_macroponent_586fbcad...` "Learning Page default", `sys_ux_macroponent_65336609...` "Assign SDM role" and `sys_ux_screen_b9336609...` "Assign SDM role default". All have Priority 5 and an empty Resolution. The image is from before "Revert to Base System" was used on the first row.](../images/req-ch16-21.jpg)

**"Revert to Base System".** We pressed it on one row, "Learning Page default". [TEST]

- No confirm dialog came.
- The message was: "Your update version entry has been successfully reverted to the selected version."
- The log row became `disposition` 5 (Reverted), with `resolution_status` = `reviewed_reverted` (Reviewed and Reverted).
- The button "Reapply Changes" took the place of "Revert to Base System". "Resolve Conflicts" was gone.
- The record is equal to the row from before our change in every field, also `sys_mod_count` and `sys_updated_on`. This is so because the vendor file did not change. The button does not restore the row from before. It applies the vendor state of the NEW version. For a file that the vendor deleted, it deletes the record (section 16.9.15). [TEST]
- A new `sys_update_version` row is `current`. Its `source_table` is `sys_store_app`, and `reverted_from` names the `history` row.
- The revert worked with the session in Global.
- Side effect: the revert wrote a second `sys_update_xml` row for the record. The row is in the "Default" update set of Global, with `application` = `sn_sow_itsm_admin`. The first customer row is still in the "Default" update set of the app.
- `sys_upgrade_history.skipped` still shows 3 after the revert.

We did not test if the next update sees this record as customized again. [UNSURE]

**No notice in UI Builder.** After the update we opened the customized page in UI Builder. [TEST] Our heading was on the stage. The only banner was the usual scope banner with "Edit in original scope". UI Builder showed no notice about the update and no notice about a skipped record. Page settings showed Protection policy "None".

**`sys_update_version` rows.** For each of the 3 skipped records the update wrote one `sys_update_version` row. [TEST] Each has `state` = `history`, `source_table` = `sys_store_app` and `sys_created_by` = `system`. The customer version stayed `current`. We did not check if unchanged files got such rows. [UNSURE] This corrects an older reading of ours: a Store update can write `sys_update_version` rows (section 16.9.6).

**Part 2: the duplicate.** The source was the shipped variant "Landing Page Donut Config default" of the same app. Section 16.9.3 has the path in UI Builder 30.1.12. [TEST]

| What | Result |
|---|---|
| New rows | 1 `sys_ux_screen`, 1 `sys_ux_macroponent`, 5 `sys_ux_client_script` (the source has 5) and 1 `sys_uib_screen_test_values`. All are in the session scope, Global. Their `sys_update_xml` rows are in the "Default" update set of Global. |
| `sys_ux_screen.order` | 0, the same as the source. So the two variants tie. We set the copy to 100 by hand. |
| `sys_ux_screen` fields that differ | `sys_id`, `name`, `macroponent`, scope, time stamps. `event_mappings` is "[]" in the copy. |
| `sys_ux_screen` fields that are equal | `screen_type`, `app_config`, `parent_macroponent`, `screen_condition`, `macroponent_config`, `active`, `sys_policy` (empty) and the others |
| `composition` of the copy | The same length. After parsing, only 3 values differ: two `scriptSysId` values and one client script `sysId`. They point to the new client script rows. |
| `data` and `internal_event_mappings` | One client script `sysId` differs in each. |
| Empty fields | `form_factors`, `keyboard_shortcuts` and `style_config` are empty in the source and "{}" in the copy. |
| Data resources | Not copied. The copy points to the same controller and the same REST data broker of the vendor. |
| Hook message | None. No dialog said "Duplicated variants will not automatically receive upgrades". |
| The name typed in the dialog | It did not take. The copy got the name "<source name> copy". We set the name in the variant settings. |

For about 3 seconds after "Create" the page showed "Can't edit. There is an unknown issue." Then a green message said that the variant was duplicated, with the link "Open in editor". [TEST]
After the Store update the log held 4 "Unchanged" rows for the source: the macroponent, the screen, the route and the screen collection. It held no row for the duplicate. [TEST]
This test did not show that the original gets an update and the copy does not. Version 9.4.2 changed no page. The second test showed it (section 16.9.15). [TEST]

**Part 3: the preset.** On the duplicate page we added a Heading and chose "Use preset". [TEST]

- The dialog "Select a preset" has the filters "Application scope" and "Controller".
- We chose "Add to exclusion list heading", a preset of CMDB Workspace (`sn_cmdb_ws`). Its card said "Controller will be added" and "5 property values".
- "Apply" added the controller to the page data. A red message "Something went wrong. Please try again later." showed one time. The preset was applied all the same.
- The 5 preset properties are greyed in the panel, each with a wand icon. A click on the wand makes the field editable. We set Level to 3.

The stored node after Save: [TEST]

```json
{
 "definition": {"id": "1f6e0643eca7a637e36bd7833549ec9e", "type": "MACROPONENT"},
 "elementId": "heading_1",
 "elementLabel": "Heading 1",
 "eventMappings": [],
 "isHidden": {"type": "JSON_LITERAL", "value": null},
 "preset": {
  "controllerElementId": "data_manager_exclusion_form_1",
  "disabledEventTargetIds": [],
  "id": "d7949c3dcbdd311078520592a2e8663a"
 },
 "propertyValues": {
  "align": {"type": "JSON_LITERAL", "value": "start"},
  "level": {"type": "JSON_LITERAL", "value": "3"}
 },
 "slot": null,
 "styles": null
}
```

- `level` is the override. `align` is not a preset property, so it is a normal entry.
- The 4 values that we did not override are not in the page: `variant`, `label`, `wontWrap` and `hasNoMargin`. They exist only in `sys_ux_component_preset.properties`.
- A Heading with no preset has `"preset": null` and all 6 properties in `propertyValues`.

The update part did not run in this test. The updated app ships no `sys_ux_component_preset` row and no `sys_ux_controller` row. The preset belongs to `sn_cmdb_ws`, which this test did not update. The preset row is equal before and after. The second test updated `sn_cmdb_ws` (section 16.9.15). [TEST] This one preset did not change in 9.7.1, but 6 others did.

**Part 4: the blank page.** Section 16.9.6 has the result: 102 hard reloads, 0 blank. [TEST]

- Each load was a hard reload in one browser tab. A script then looked for the page text every 200 ms, for at most 10 seconds. "Blank" means: text not found in 10 seconds.
- With an empty `parent_app` the text came after 1.35 to 2.27 seconds. With the parent app it came after 1.32 to 1.76 seconds.
- Both experiences use the Portal App Shell (Deprecated) and the same page macroponent.
- Limits: one user (`admin`), one browser with a warm server cache, one page with one text component and no data resource, Brazil patch 1.

**Rows that the test left.** Two stock records stay customized on purpose: the page "Assign SDM role" and its screen. They are live examples of a "Skipped" row. The app stays on 9.4.2. Chapter 0 lists these rows and the steps to restore them.

### 16.9.15 The second upgrade test: skipped and different

This section is our own test. [TEST] Its id is UPGRADE-TEST2. The first test left one case open: the vendor changes a record that the customer also changed. This test reached that case for two client scripts. It did not reach it for a page.

- Instance: dev435256, a personal developer instance, with UI Builder 30.1.12.
- Time: 2026-11-28, about 16:08 to 16:35 Denver time.
- User: `admin`, with no impersonation.
- Files: `tests/uibt/UPGRADE-TEST2/result.md` and `notes/instance/upgrade-test2-2026-11-28.md`. Raw rows are in the folders `before/`, `pre/`, `post/`, `final/` and `reads/`.
- The `now-sdk` user gets 0 rows from `sys_upgrade_history`, `sys_upgrade_history_log` and `sys_store_app`. We read these three tables in the browser as `admin`.

| Point | Status | Result in one line |
|---|---|---|
| 1. "Skipped and different" | PASS for `sys_ux_client_script`, not for a page | 2 of 22 customized records were changed by the new version. Both got `disposition` 4, `changed` true and `resolution_status` `not_reviewed`. |
| 2. The "Resolve Conflicts" form with real differences | PASS, with one limit | Two columns, a darker row for each difference. The two long text fields were read-only on the form. |
| 3. The three resolutions | PASS | "Save Merge" and "Reviewed and Retained" write only the log row. "Revert to Base System" applies the NEW vendor state. |
| 4. The original gets the update, the duplicate does not | PASS | The shipped page changed. The duplicate changed in no field. |
| 5. Presets and updates | PASS at the storage level and in UI Builder | The update changed 6 shipped presets. UI Builder shows the new value on a page whose own row did not change. |
| 6. A shipped page with `sys_policy` = `read` | New fact | The Table API refuses a write, also for `admin`. |
| 7. UI Builder after the update | PASS | No notice, banner or badge about a skipped record. |

**The apps.** We updated two apps in one batch call. [TEST]

| App | Versions | What it ships | Why we chose it |
|---|---|---|---|
| CMDB Workspace, `sn_cmdb_ws` | 9.3.2 to 9.7.1 | 124 macroponents (73 pages), 102 screens, 20 page properties, 1,178 client scripts, 463 presets, 31 controllers, 19 `sys_ux_list` rows, 43 declarative actions | The largest version jump. It ships presets, lists and actions. |
| Admin Center, `sn_admin_center` | 6.2.1 to 6.4.5 | 48 pages, 73 screens, 241 client scripts, 1 page property | All 48 pages are editable. |

You cannot see the files of a new version before the install. So we changed the records that the vendor had changed last and most often. This worked for 2 of 13 records in `sn_cmdb_ws` and for 0 of 9 in `sn_admin_center`. [TEST]

**Read-only pages.** [TEST]

- All 124 `sys_ux_macroponent` rows of `sn_cmdb_ws` have `sys_policy` = `read`. Every other table of the app has an empty `sys_policy`.
- We tried a write on one page, "SGW Governance Default": `PATCH /api/now/table/sys_ux_macroponent/<sys_id>` with `sysparm_transaction_scope`, as `admin`.
- The answer was: status "failure", "Operation Failed", "ACL Exception Update Failed due to security constraints". Nothing was written.
- UI Builder shows this banner on such a page: "Read-only. The page definition has a protection policy."
- The variant settings of the same page show "Protection policy: None". That box reads the `sys_ux_screen` row, not the macroponent.

So a page of CMDB Workspace cannot become "skipped" at all. But the rows around it can. [TEST]

**What we customized.** We changed 22 stock records with the Table API, with `sysparm_transaction_scope` = the app. Each change is small and has the mark "UIBM". [TEST]

| App | Table | Records | Change |
|---|---|---|---|
| `sn_cmdb_ws` | `sys_ux_screen` | 2 | `order` 0 to 1 |
| `sn_cmdb_ws` | `sys_ux_page_property` | 2 | `description` |
| `sn_cmdb_ws` | `sys_ux_client_script` | 3 | one comment line added to `script` |
| `sn_cmdb_ws` | `sys_declarative_action_assignment` | 2 | `order` + 1 |
| `sn_cmdb_ws` | `sys_ux_list` | 2 | `order` + 1 |
| `sn_cmdb_ws` | `sys_ux_component_preset` | 2 | `description` |
| `sn_admin_center` | `sys_ux_macroponent` (page) | 5 | `composition` on one page, `description` on four |
| `sn_admin_center` | `sys_ux_screen` | 1 | `order` 0 to 1 |
| `sn_admin_center` | `sys_ux_client_script` | 2 | one comment line added to `script` |
| `sn_admin_center` | `sys_ux_page_property` | 1 | `description` |

- The Table API made one new update set "Default" in each app scope. The session application stayed `global`.
- A change of `description` on a `sys_ux_macroponent` row also rewrote `required_translations`.
- A change of `description` on the `sys_ux_page_property` row of `sn_admin_center` also filled `unique_name`.

**The update.** One call did it: `POST /api/sn_cicd/app/batch/install`. [TEST]

- It took about 105 seconds. The result text was "Successfully installed batch".
- The installer pulled in 0 more apps. `sys_app_version.dependencies` of CMDB Workspace 9.7.1 names `sn_cmdb_pg_templts` 3.2.7. That app stayed on 3.2.6.
- `sys_store_app.update_available` is still `true` on the updated apps.
- UI Builder and the `sn_uibtk*` apps were not updated.

The update wrote four `sys_upgrade_history` rows. `from_version` is "n/a" on all. [TEST]

| Short name here | `history_type` | `to_version` | `skipped` | `skipped_and_different` | `skipped_and_not_different` | `changes_skipped` | `changes_applied` |
|---|---|---|---|---|---|---|---|
| batch | `batch_install` | the name of the batch | | | | | |
| AC | `application` | `sn_admin_center` | 21 | 12 | 9 | 17 | 92 |
| C1 | `application` | `sn_cmdb_ws` | 22 | 2 | 20 | 2 | 462 |
| C2 | `application` | `sn_cmdb_ws` | 13 | 0 | 13 | 0 | 8 |

**The log rows.** All 22 customized records got `disposition` 4 (Skipped). No other record of ours has a row, and no record of the duplicate has one. [TEST]

| History | `plugin` | `disposition` | Rows | `changed` | `change_type` | `resolution_status` |
|---|---|---|---|---|---|---|
| C1 | `sn_cmdb_ws` | 4 Skipped | 2 | true | `no_code` | `not_reviewed` |
| C1 | `sn_cmdb_ws` | 4 Skipped | 11 | false | `not_evaluated` | empty |
| C1 | `sn_cmdb_ws` | 1 Inserted, 2 Updated, 3 Deleted | 183, 271, 8 | true | `not_evaluated` | empty |
| C1 | `sn_admin_center` | 4 Skipped | 9 | false | `not_evaluated` | empty |
| C2 | `sn_cmdb_ws` | 4 Skipped | 13 | false | `not_evaluated` or empty | empty |
| AC | `sn_admin_center` | 4 Skipped | 9 | false | `not_evaluated` | empty |
| AC | `sn_admin_center` | 10 Skipped Manual Merge | 5 | true | `no_code` | `not_reviewed` |

The mechanism is this. [TEST]

- A "not different" row has `changed` false, `change_type` `not_evaluated` and an empty `resolution_status`. It stands under "Customizations Unchanged".
- A "different" row has `changed` true and `resolution_status` `not_reviewed`. It stands under "Skipped Changes to Review".
- The counters on `sys_upgrade_history` are `skipped_and_different` and `skipped_and_not_different`. "Changes skipped" counts only the different rows.
- `disposition` 10 (Skipped Manual Merge) appeared only on `sys_choice` rows. They are the choice sets of 5 Admin Center tables, for example `sys_choice_sn_admin_center_application_action`. We did not change them. So a second kind of row can stand under "Skipped Changes to Review".
- The labels of `change_type` on this instance are: `not_evaluated` "Not evaluated", `no_code` "Code unchanged", `code` "Code changed", `undetermined` "Unable to determine".
- Both different rows have `change_type` = `no_code`, although the `script` field differs. We do not know how the platform sets this field. [UNSURE]
- On both rows, `payload` holds the vendor XML that was not applied. `payload_diff` is empty.

History C1 showed these related lists before any resolution: "Skipped Changes to Review (2)", "Customizations Unchanged (20)", "Changes Applied (462)" and "Upgrade Details (1402)". [TEST]

**The two "different" cases.** [TEST]

| Record (`sys_ux_client_script`, `sn_cmdb_ws`) | What the vendor did in 9.7.1 | What it means |
|---|---|---|
| "Get policy details success" | Changed `script` (17,063 to 18,126 characters) and `required_translations` | The page ran with our older script after the update. The updated controller page "Data Manager Policy Form" used it. |
| "SGW Process Dynamic IRE Property" | DELETED the file. The new version of the page "SGW Governance Default" does not use this script. | Our copy stayed on the instance as a row that no page uses. |

We did not open these pages at run time. [UNSURE]

**The "Resolve Conflicts" form.** Its URL is `merge_form_upgrade.do?sysparm_upgrade_history_log_id=<log sys_id>`. [TEST]

![The classic page "Resolve Conflicts" (`merge_form_upgrade.do`) for a skipped record that the vendor also changed (test UPGRADE-TEST2, 2026-11-28). The record is the `sys_ux_client_script` row "Get policy details success" of CMDB Workspace, after the Store update of `sn_cmdb_ws` from 9.3.2 to 9.7.1. The session application is CMDB Workspace. The title is "Resolve Conflicts[sys_ux_client_script]Get policy details success". The buttons are "Revert to Base System", a help icon "?" and "Save Merge". A red message warns about a High Risk file and has the link "See comparison". The columns are "Base System" and "Customized". The two rows with a difference, "Required translations" and "Script", have a darker background. The customized Script starts with "// UIBM upgrade test 2". The small labels "[SN Utils Compare]" and the sign in front of them come from a browser extension, not from the product.](../images/req-ch16-22.jpg)

- **From Global the form refuses.** It showed "Not authorized to update this record". It added: "This record is in the CMDB Workspace application, but Global is the current application. To edit this record click here." It had no buttons. We set the session application to CMDB Workspace for 56 seconds, and then back to `global`.
- **Buttons.** At the top right: "Revert to Base System", a help icon "?" and "Save Merge". A back arrow is at the top left.
- **The warning.** A red message says: "Warning: This is a High Risk file that might get updated again in later releases. Revert this record to Base System to reduce conflicts: See comparison".
- **Two columns.** "Base System" is on the left. It holds the vendor file of the new version, and all its fields are grey and read-only. "Customized" is on the right. It holds the record on the instance, with normal form fields.
- **One row per field.** For this table: Action, Controller Preset, Client Script Include Dependencies, Macroponent, Name, Preset, Required translations, Script, API version, Protection policy, Target and Type.
- **The row "Action"** shows the vendor action. For the first record it is "INSERT_OR_UPDATE" on both sides. For the record that the vendor deleted, the left side shows "DELETE". All left fields are then empty, and every row is marked as different.
- **How a difference is marked.** The whole row has a darker grey-blue background. Its CSS class is `yes_highlight`, and an equal row has `no_highlight`. A screen reader gets the text "Values are different" for such a row, and "Nothing to move" for an equal row. Here two rows were marked: "Required translations" and "Script".
- **Long text fields are read-only there.** The two marked fields are long text fields. Both sides were read-only text boxes. We found no arrow and no diff editor for them. The script file of the form, `mergeTool.jsx`, holds a side-by-side diff editor. It did not open for these two fields. The first test saw a code editor on the form of a `sys_ux_macroponent` row (section 16.9.14).

So the form gave no merge help for a client script. We merged on the record itself. [TEST]

**What each resolution writes.** [TEST]

| Resolution | What we did | What it wrote |
|---|---|---|
| "Save Merge" (Reviewed and Merged) | Pressed the button on the form, with no field changed | Only the log row: `resolution_status` = `reviewed_merged`. `disposition` stays 4. The record did not change. One new `sys_update_xml` row for the LOG row, in the "Default" update set of the app scope. So the resolution can travel in an update set. This is not general: on a page row "Save Merge" also rewrote the record and made no row for the log row (test UIBT-202, section 16.9.18). |
| The merge itself, by hand | Wrote the record with the Table API: our comment line + the vendor script from `sys_upgrade_history_log.payload`, and the vendor value of `required_translations` | The record. The same customer `sys_update_xml` row in the app's "Default" update set. A new `current` row in `sys_update_version` with `source_table` = `sys_update_set`. The log row did not change. |
| "Reviewed and Retained" | Set `resolution_status` = `reviewed_retained` on the log row with the Table API | Only the log row. `disposition` stays 4. The record and the version tables did not change. The form of the log row still has "Resolve Conflicts" and "Revert to Base System". |
| "Revert to Base System" on the row that the vendor deleted | Pressed the button on the log row form, session in Global. No confirm dialog came. | The record was DELETED. That is the vendor state of 9.7.1, not the old shipped version. Log row: `disposition` 5 (Reverted), `resolution_status` = `reviewed_reverted`. One new `sys_update_xml` row with `action` DELETE in the "Default" update set of Global. One new `sys_update_version` row: `current`, `action` DELETE, `source_table` = `sys_store_app`. |
| "Revert to Base System" on 20 "not different" rows | Pressed the button on one row per record | Each record is equal to its row from before the test in every field, also `sys_mod_count` and `sys_updated_on`. Per record: one more `sys_update_xml` row in the Global "Default" update set, and one `current` row in `sys_update_version` from `sys_store_app`. |

- So "Revert to Base System" applies the NEW vendor state. It does not restore the row from before the customer change. The two are equal only when the vendor did not change the file. This corrects the reading of the first test (section 16.9.14).
- After a revert the buttons are Update, "Reapply Changes" and Delete. Test UIBT-202 pressed "Reapply Changes" on this log row later. The deleted record did not come back (section 16.9.18). [TEST]
- A reverted "not different" row leaves the list "Customizations Unchanged". It then stands under "Skipped Changes Reviewed".
- A revert in one history row does not change the row of the same record in the other history row.
- The Table API write of "Reviewed and Retained" made no `sys_update_xml` row. The form may make one, as "Save Merge" did. We did not test it. [UNSURE]
- We did not use "Revert to Base System" on the merged record. It is left as a live example.

**Duplicate against source.** Before the update we duplicated one shipped variant in UI Builder. [TEST]

- The path: experience "Service Graph Workspace" > page "Explore and Search" > row menu "View settings" > variant "Search and explore" > Actions > "Duplicate" > dialog "Tell us about your variant" > "Create".
- The source is a read-only page. "Duplicate" works on it. The copy has an empty `sys_policy`.
- A green message said: "A variant named Search and explore copy has been duplicated for the Explore and Search page." No hook notice about upgrades showed.
- The step made 15 records, all in Global: 1 `sys_ux_macroponent`, 1 `sys_ux_screen`, 10 `sys_ux_client_script`, 1 `sys_ux_event`, 1 `sys_ux_applicability_m2m_screen` and 1 `sys_uib_screen_test_values`.
- The `sys_ux_event` row and the audience link row are new compared with the first test. The link row points to the audience "CMDB User" of the source.
- `sys_ux_screen.order` of the copy is 0, like the source.

| Record | Before the update | After the update |
|---|---|---|
| Source page "Search and explore" (`sn_cmdb_ws`) | `composition` 478,715 characters, `data` 30,526, 10 client scripts | Log row "Updated". `composition` 406,793 characters, `data` 12,290, 9 client scripts. One client script was deleted. |
| Source `sys_ux_screen` | | Not changed |
| Duplicate page (Global) | `composition` 478,711 characters: the old content with new client script ids | No field changed. No log row. |
| Duplicate `sys_ux_screen` and its 10 client scripts | | No field changed. No log row. |

So the statement of section 16.9.3 holds. The original got the update, and the duplicate stayed on the old content. After one update the duplicate was 72,000 characters of page content behind. It still points to data resources of the vendor that the new page no longer uses. [TEST]
We renamed the copy to "UIBM dup2 of Search and explore" and set its screen to `active` = false. So the platform cannot serve it.

**Presets.** The update of `sn_cmdb_ws` changed 6 shipped `sys_ux_component_preset` rows, in the field `properties` only. It deleted one preset, "Search result count badge". No `sys_ux_controller` row changed. [TEST]

| Preset | Changed property | Page row changed by the update? | What the page stores for this element |
|---|---|---|---|
| "Work notes activity stream" | `table`: the literal "cmdb_data_management_policy" became a binding to `policyData.table` | No | `preset.id` only, and no property value |
| "Work notes compose" | `table`: the same change | No | `preset.id` only |
| "(CMDB owned) Unified Map" | `reduceMotion`: another binding address | No | 2 overridden values (`controlsPosition`, `disableEdgesContextMenu`). Both stayed. |
| three more presets | `emptyStateContent`, `allRecordsSelected` and others | Yes, in other parts. The element node is equal before and after. | No changed key is stored in the page. |

- The pages store only `preset.id` for these values. They store no copy.
- In UI Builder after the update, the page "Data Manager Policy Details" shows the property "Table" of the element "Work notes activity stream" as a data pill with the wand icon. That is the new preset value. The page row itself did not change.
- So a value that is not overridden follows the preset. Presets DO follow an update for values that the customer did not override.
- A value that is overridden stayed in the page. These are the two values of "CMDB Unified Map".
- The two presets that we customized were skipped like any other record. They are "skipped and not different".

The limits are these. [UNSURE] We checked the storage and UI Builder. We did not open the pages at run time. No page overrides a property that the vendor changed. So we did not see the clash "override against new preset value".
This is the fact for UI Builder 30.1.12 in this monograph. The Horizon sentence "Preset values won't upgrade with updates" is a [DOC] statement that may mean overridden values (section 16.9.1).

**UI Builder after the update.** [TEST] We opened the skipped page "Adoption Blueprint Details" of Admin Center. The tree showed our label "Info Modal UIBM". The only banner was "Different application scope. The page is in Admin Center." with "Edit in original scope". The page list showed "Modified Nov 28, 2026". We saw no notice, banner or issue badge about the update or about a skipped record.
After the update and before any resolution, all 22 customized records were still our versions. [TEST]

**What the test did not reach.** A `sys_ux_macroponent` PAGE that is "skipped and different". [UNSURE]

- The pages that the vendor changed are read-only. Version 9.7.1 changed 32 macroponents of `sn_cmdb_ws`, and we could not change any of them first.
- The editable pages that we changed were not changed by the vendor. Version 6.4.5 of `sn_admin_center` changed no `sys_ux_*` file at all.
- We ran one update round only, because it already gave `skipped_and_different` = 2.

So the "Resolve Conflicts" form of a page with a real difference in `composition` is not seen. Section 16.9.13 lists this open test.

**Two odd things.** We only report them. [TEST] Their cause is not known. [UNSURE cause]

- The update wrote TWO `application` history rows for `sn_cmdb_ws`. C1 holds the real changes. C2 is a second load 43 seconds later. In C2 all 13 customized records are "skipped and not different", also the two that were different in C1. This fits the help text of the form: a record counts as "different" when the vendor file differs from the file of the previous load.
- C1 also holds log rows with `plugin` = `sn_admin_center`: 9 "Skipped", 915 "Unchanged" and 3 "Not Latest". So the 9 skipped Admin Center records have one row in AC and a second row in C1. The counter `skipped_and_not_different` 20 of C1 is 11 + 9.

**Rows that the test left.** Both apps stay on the new versions. One client script, "Get policy details success", stays customized on purpose, as a live example of "Reviewed and Merged". The inactive duplicate "UIBM dup2 of Search and explore" stays in Global. The other 20 customized records are restored. Chapter 0 lists these rows and the steps to restore them.

### 16.9.16 What an old page looks like after years of component updates

The two upgrade tests changed stock records and then updated the app. This section looks from the other side. It takes customer records that are 1 to 4 years old and loads them on today's release. The records are four Share update sets from 2022 to 2025, committed on dev435256 on 2026-11-28 (section 16.4.12). [TEST] Every statement here is what UI Builder 30.1.12 on the Brazil family shows for these files. No second release was used.

**What gets flagged, and what does not.** [TEST]

| File | What the release flags | What changes with no flag |
|---|---|---|
| Drawer component, CLI build of 2025 (newer than the instance) | 3 preview errors for a table that the instance lacks. "Skip remote update" is the only answer. | `order` = `NaN` on 7 attribute rows is stored empty. After the skip nothing visible is lost. |
| Kanban page of 2023 | 1 editor warning: the data resource "Lanes 1" is "not eligible for early evaluation". It has `readEvaluationMode` `EAGER` and two inputs with `STATE_BINDING`. | No breakpoint picker in the editor. The Events tab of the board is empty. 2 properties are gone from the component, and 9 are new. The run-time page still renders. |
| Clickable Wrapper component of 2023 (old script model, `engine` 18) | nothing | The toolbox icon named in the file is not shown. A generic icon shows. The component loads and runs. |
| Theme set of 2022 | nothing | The set has no effect. The shell theme now comes from `m2m_app_theme`, and the old property is not read. |

**Component drift that nothing reports (the Kanban page).** [TEST] The page was saved in 2023 against the Kanban Board component. The component macroponent on this instance was last updated on 2026-10-05. The page did not change in that time.

1. **Properties removed.** The page sets `useArrowNavigation` and `arrowNavigableElements`. The component no longer has these two properties.
2. **Properties added.** The component has 9 properties that the page does not set: `cellHeaderTag`, `showSwimlaneAsRow`, `rowLaneHeaderTag`, `rowLaneConfig`, `cellHeaders`, `cardDragOverlayTag`, `enableDependencyLines`, `dependencyLines` and `selectedCards`.
3. **An event row marked "[Deprecated]".** The page maps the event `now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED` by API name, with a `null` sys_id. The event row of 2023 now has the label "[Deprecated] - Now Visual Board - Card Moved". It is no longer in `dispatched_events` of the component. A new `sys_ux_event` row with the same event name is in the list.
4. **The mapping is hidden in the Events tab.** The Events tab of the board is empty ("Make this component interactive"), although the node has one event mapping to a client script. No issue is raised.

- No tool reports points 1 to 4. The preview shows no problem. The editor shows no issue for them. The console shows no error.
- A person who opens the Events tab sees an empty tab and may add a second handler. A Save may write the node again.
- Not tested: whether the old mapping still fires at run time, and what a Save does to it. A card move writes to `incident`, so no card was moved. [UNSURE]

**The old layout version.** [TEST] The page has layout `version` `3.0.0`. It renders. The editor toolbar has no breakpoint picker. It shows the width "1366px" only. A test page with `3.1.0` shows the picker. No "Update layout" button showed.

**Old shapes that still run.** [TEST] The page opened in UI Builder with no repair prompt. Section 16.4.12, lesson 4, lists the shapes. Chapter 4, section 4.17, and chapter 18, section 18.14, state them as a compatibility rule.

**The component build that is newer than the instance.** [TEST] The Drawer file shows the opposite direction of drift. A newer build tool writes a table (`sys_ux_lib_component_slot`) that the older instance does not have. The preview stops each such row with a hard error.

**What this means for upgrades.**

- A customer page is never skipped and never flagged by an upgrade (section 16.9.3). So nothing tells the owner that the component under the page changed.
- A check must compare the page with the component on the target. Compare the `propertyValues` keys of each node with `sys_ux_macroponent.props` of the component. Compare each `eventMappings` entry with `dispatched_events` of the component.
- After an upgrade, open the Events tab of old pages. An empty tab on a component that had a handler is a sign of point 4.
- Look for the editor warning about early evaluation on old pages.

### 16.9.17 An update is not a repair: the four apps of the UI interaction builder

This section is about our own third store update, of 2026-11-28 on dev435256. The notes are in `notes/instance/interaction-builder-fix-2026-11-28.md`. The evidence is in `tests/uibt/INTERACTION-FIX/result.md`.

**Why we ran it.** The UI interaction builder showed an empty canvas. It asks at start for the `sn_diagram_builder_instance` row `9e5cf921436352109d3da2e285b8f22c`, and the row was not on the instance (chapter 10, section 10.5.6). Four store apps of the chain were behind. [PDI]

**The update.** One call, `POST /api/sn_cicd/app/batch/install`, named the four apps and their `latest_version`. [TEST]

| `sys_store_app.scope` | Before | After | Log rows | Inserted | Updated | Unchanged |
|---|---|---|---|---|---|---|
| `sn_ui_interaction` | 30.0.5 | 30.0.7 | 35 | 5 | 30 | 0 |
| `sn_ui_int_modals` | 30.0.5 | 30.0.7 | 208 | 4 | 43 | 161 |
| `sn_interaction_bui` | 30.0.3 | 30.0.6 | 91 | 0 | 7 | 84 |
| `sn_diagram_builder`, first history row | 30.1.0 | 31.0.1 | 333 | 0 | 333 | 0 |
| `sn_diagram_builder`, second history row | | | 587 | 0 | 0 | 587 |

- The batch took about one minute. The status was "Successfully installed batch". [TEST]
- The installer pulled in no other app. The batch had four items. [TEST]
- No log row had the disposition "Skipped", "Skipped Error", "Reverted" or "Skipped Manual Merge". [TEST]
- Diagram Builder got two `sys_upgrade_history` rows for one update. Why is not known. [UNSURE]
- The batch has a rollback id in `sys_batch_install_plan`. We did not use it.

**The result.** The row was still missing, and the canvas was still empty. [TEST]

- The log of `sn_ui_int_modals` lists 36 Diagram Builder files. So this app ships the missing records.
- The 36 files are: the instance row, one configuration, one diagram template, 11 diagram actions, 11 node types and 11 shape templates.
- All 36 files have the disposition "Unchanged". None of the 36 records exists in `sys_metadata`. [TEST]

**The repair.** The form of `sys_store_app` has the related link "Repair Application". Its condition needs the role `admin` or `sn_appclient.app_client_user`, and an active app. [PDI] The owner ran it on `sn_ui_int_modals`. [PDI]

- The repair wrote a new `sys_upgrade_history` row of the type `application`.
- Its log has 48 rows: 4 "Inserted", 43 "Updated" and 1 "Unchanged".
- None of the 36 Diagram Builder files is in this log. The update 12 minutes before had logged 208 rows.
- Nine minutes after the repair the row was still missing.

**The general lesson.** [TEST] [PDI]

1. An update is not a repair. A store update skips a package file that did not change, even when the record is missing on the instance.
2. The installer compares the new package file with the old package file. It does not check the database.
3. "Unchanged" in `sys_upgrade_history_log` does not prove that the record exists.
4. A repair did not load the records either. On this instance the repair log did not hold the 36 files at all.
5. So after an upgrade, check that key records exist, not only the log (section 16.9.12, step 26).

A likely reason for the gap is the install order. `sn_ui_int_modals` was installed about 90 seconds before `sn_diagram_builder`. The Diagram Builder tables did not exist yet. `sys_store_app.dependencies` of `sn_ui_int_modals` is empty. The order is a fact, and the reason is a deduction. [UNSURE]

Not tried: an uninstall and a new install of the app, and a ServiceNow support case. So the UI interaction builder cannot draw its canvas on dev435256. [PDI]

"Reapply Changes" is no repair either. It applies the vendor file again and does not bring a customization back (section 16.9.18). [TEST]

### 16.9.18 What the review buttons really do (test UIBT-202)

Test UIBT-202 ran on 2026-11-28 on dev435256, UI Builder 30.1.12, as `admin`. [TEST] It used the log rows of the two upgrade tests (sections 16.9.14 and 16.9.15). The detail is in `tests/uibt/UIBT-202/result.md`.

| Button | What it writes | What happens to the record |
|---|---|---|
| "Revert to Base System" | One `sys_update_xml` row with the vendor payload, in the current update set of the session. One `current` row in `sys_update_version`, from `sys_store_app`. Log row: `disposition` 5, `resolution_status` `reviewed_reverted`. | It gets the NEW vendor state. A screen got the vendor values back, also `sys_mod_count` and `sys_updated_on`. A file that the vendor deleted is deleted. |
| "Reapply Changes" (after a revert) | One more `sys_update_xml` row with the VENDOR payload, in the current update set (here "Default [Global]"). For a deleted file it is a second DELETE row. No `sys_update_version` row. Log row: `disposition` 5 back to 4 "Skipped"; `resolution_status` stays `reviewed_reverted`. | No change. A deleted script stayed deleted. A reverted screen stayed on the vendor version; our value "[]" in `event_mappings` did not come back. |
| "Save Merge" on a client script row, no field changed (upgrade test 2) | One new `sys_update_xml` row for the LOG row. Log row: `reviewed_merged`, `disposition` 4. | No change. |
| "Save Merge" on a page row, no field changed, session in the app scope | No new `sys_update_xml` row. The customer `sys_update_xml` row of the record is updated in place. No `sys_update_version` row. No row for the log row. Log row: `reviewed_merged`, `disposition` 4. | Written again with no field change. `sys_mod_count` 80 to 81, new `sys_updated_on`. It stays customized. |

So the two "Save Merge" runs did not write the same rows. We do not know why. [UNSURE] The name "Reapply Changes" means "apply the upgrade changes again", not "apply the customer changes again". After a revert the customer version lives only in its old `sys_update_xml` row and in `sys_update_version` with state `previous`. [TEST]

**Long text fields.** With the session in the CMDB Workspace scope, the "Resolve Conflicts" form of a `sys_ux_client_script` row still showed `script` and `required_translations` read-only on both sides. [TEST] The middle cell had only the hidden text "Nothing to move". So the form cannot merge these fields, also in the app scope. For a JSON field of a macroponent, no merged value was saved. [UNSURE]

**"Duplicate" with add-on event mappings.** The same test duplicated a variant with 3 `sys_ux_addon_event_mapping` rows. The copies point to the new page (section 16.9.3). [TEST]

**Rule.** Never rely on "Reapply Changes" to restore a customization. Before you revert, export the customer version, or note the `sys_update_version` row that holds it. [TEST]

Not tested: "Reviewed and Retained" set on the form, the plain value "Reviewed", and whether the next update sees a reverted record as customized again. [UNSURE]

## 16.10 Saving, concurrent editing and versions

### 16.10.1 The save model

UI Builder has no autosave. [VID WdDIT1QM7JM 23:33] [VID gdUJabkvhUA 14:52]
The whole builder has one Save button. It commits the full set of pending changes. [VID mxQ0GZDhIWA 28:38]
The code editor saves "to a local state in real time". [VID mxQ0GZDhIWA 41:44]
A browser refresh before Save loses the changes. [VID 9Kldo72QG4I 17:15]
UI Builder does not save the changes of the UI Builder AI agent by itself. [VID gdUJabkvhUA 14:52]

The sources disagree on the keyboard shortcut.

- On Quebec, Ctrl+S opened the browser save dialog. Only the Save button worked. [VID Akpc0xarW6s 65:57]
- A later 2021 video says Cmd+S saves. [VID x08tAVE3SbQ 8:03]
- Another speaker says Ctrl+S saves from Rome when a change is pending. [VID mxQ0GZDhIWA 41:44]

Section 16.3.3 showed that create steps write records before any Save. [TEST]

In UI Builder 30.1.12, Save is disabled on a page that was only opened. [TEST] Save stays disabled until the page has a change. These steps turned Save on in the write tests of 2026-11-27.

- Selecting a component. The undo list stayed empty. The select is not empty for the record: the next Save writes all default properties and `"preset": null` on the selected node, and on no other node (test UIBS-09). [TEST]
- Deleting a component and then pressing Undo.
- Ticking and unticking a page property on an empty page.
- Dismissing an issue card (16.14.1).

After such a step the page counts as unsaved. The browser then asks "Leave site?" on navigation. [TEST] The guard can stay after the Save. In test T9 of prompt v1.0 (2026-11-29) the tester selected a Button and saved. Save was then disabled again, but the tab still asked "Leave site?". The browser tools could not navigate or close the tab for about 10 minutes; a later close worked, and no change was lost (`tests/prompt-v1/T9/A/result.md`). [TEST]

So a test step "Save with no change" is not possible as written. The tester must first select a component, or delete one and press Undo. Chapter 18, section 18.13.2, uses this step as check S. The prompt v1.0 tests of 2026-11-29 met the same limit again (`tests/prompt-v1/results-T1-T3.md`). [TEST] On a page of another scope there is a second limit: the page is read-only, and a Save first needs "Edit in original scope", which can change the current application of the session (chapter 14, section 14.8.2).

Undo and redo arrived in Vancouver. [VID PdfKkQXckoU 16:30] [VID DRFW2SRc2c8 25:06]
The notes also hold a release list compiled from seven videos. This chapter calls it the compiled release list.
The notes do not say which video gives which item. [VID IWpuwOT2IMk 0:03] [VID k8ORDYeI7fQ 3:16] [VID cHo_uWPeoec 13:00] [VID 1Hcr4odti6A 4:14] [VID iJwIVgBoi8I 2:57] [VID p7qeG-_gBz8 1:12] [VID CwGXfXsxQdU 0:32]
The compiled release list places undo in Washington.
Undo covers about 20 steps and works across saves on the same page. [VID PdfKkQXckoU 16:30]
The steps are lost on page change or when UI Builder closes. [VID PdfKkQXckoU 16:30]
The docs say undo covers the previous 20 actions and does not cover the data shelf. [DOC]
Test UIBS-23 confirmed that undo crosses a Save on UI Builder 30.1.12. [TEST] After 4 Saves the undo list still held all 7 steps. Undo after a Save worked and turned Save on again. The undo list is in the editor memory; no server record holds it.
**Defect: an undone performance setting is not written back.** [TEST] The tester undid a change of the loading settings and saved again. The row `sys_ux_screen_attrs` kept the undone values (`sys_mod_count` 0, same `sys_updated_on`). So after such an undo the editor and the record differ. Read the row after an undo of a performance setting.

### 16.10.2 Concurrent editing

One page is one record. [VID eUfMmTq0StU 15:11]
So when two people saved the same page, the second save replaced the first with no warning. [VID eUfMmTq0StU 15:11] [VID mxQ0GZDhIWA 40:55]
The docs give the rule: one developer per variant at a time. [DOC]
The unit of conflict is the page variant. [VID 5c1Jn3ZhxgI 15:44]
Variants are the way to keep parallel work apart. [VID aq5Ww9NPXEc 11:00]

Later releases added two aids.

| Aid | What it does | Evidence |
|---|---|---|
| Presence | UI Builder shows an avatar of the other editor. In our test the avatar "US" showed in the toolbar, left of Undo, after the other user saved. | [TEST] [VID 5c1Jn3ZhxgI 4:12] [VID nJF6zyjL0M0 39:25] |
| Save conflict warning | A red banner tells the editor that another user has updated the page variant. A Save from the outdated editor then opens the dialog "Overwrite with your changes?". Only a save by another user inside UI Builder triggers it. A change by the same user does not trigger it: not in a second tab, and not through the Table API. A Table API write by another user does not trigger it either. | [TEST] [VID 0BHBzarHrT8 18:22] [VID 5c1Jn3ZhxgI 15:44] |

On UI Builder 30.1.12 the banner text is: "<user> has updated this page variant. You are working on an outdated page variant. Reload before editing." [TEST] One video shows the same text with "You're" in place of "You are". [VID 5c1Jn3ZhxgI 15:44]

We first tried to get this dialog on dev435256 with one user. [TEST]
The same user in two tabs does not trigger the message. [TEST]
We opened one page in two UI Builder tabs, with the same user and session. We changed and saved the page in tab B. Then we saved the stale tab A. UI Builder showed no message. The save from tab A overwrote the change from tab B. [TEST]
A Table API change by the same user does not trigger the message either. [TEST]
We sent a PATCH for `sys_ux_macroponent.composition` as the same user. Then we saved the stale tab. UI Builder showed no message. [TEST]
So the later save overwrites the earlier one silently when the user is the same. [TEST]
A change by a second user through the Table API does not trigger the message either. [TEST] The user `uibm.roletest` changed `sys_ux_macroponent.composition` three times. Each time, the stale UI Builder tab of `admin` saved with no message. The save replaced the change of the other user. One try waited more than 60 seconds before the save. One try also changed `sys_ux_screen.name`.

So UI Builder does not compare `sys_mod_count` or `sys_updated_by` at save time. [TEST] These tries ran on UI Builder 30.0.31. A write from outside UI Builder can be lost with no warning. This matters for a transpiler: do not write to a page while a person edits it in UI Builder.

**The test with a second browser session.** On 2026-11-28 we ran the test with two real sessions, on UI Builder 30.1.12. [TEST]

- Session 1 was `admin` in Chrome. The UI Builder editor was open on the page "Home default" of "UIBM IT 1". Nobody reloaded it.
- Session 2 was the test user `uibm.t.session` in a second browser, with a real login. The user has the roles `ui_builder_admin`, `snc_basic_auth_api_access` and `sn_g_app_creator.app_creator`.
- Session 2 opened the same page, ticked "Disable text wrap" on Heading 1 and pressed Save.

Session 1 then changed with no action by `admin`. [TEST]

1. A red banner showed: "UIBM T Session has updated this page variant. You are working on an outdated page variant. Reload before editing." The banner has a button "Reload".
2. A presence avatar "US" showed in the toolbar, left of Undo.
3. The outdated editor still showed the old state. The tick of the other user was not there.

![The UI Builder editor of `admin` after the other user saved (2026-11-28). A red banner names "UIBM T Session" and offers "Reload". The presence avatar "US" sits left of Undo.](../images/req-ch16-06.jpg)

`admin` then ticked "Hide bottom margin" in the outdated editor and pressed Save. A dialog opened. [TEST]

| Part of the dialog | Text |
|---|---|
| Title | "Overwrite with your changes?" |
| Body | "You've made changes to an outdated page variant. Saving these changes will replace any changes made by other contributors." |
| List | "Recent contributors", with the entry "UIBM T Session" |
| Buttons | "Cancel" and "Overwrite and save" |

![The dialog "Overwrite with your changes?" in the outdated editor (2026-11-28). It lists "UIBM T Session" under "Recent contributors" and has the buttons "Cancel" and "Overwrite and save".](../images/req-ch16-06b.jpg)

`admin` pressed Cancel. Nothing was overwritten. The test did not press "Overwrite and save".

So the conflict check works, but only for saves inside UI Builder. [TEST] The editor's own collaboration channel drives it. The check does not read `sys_mod_count`. A Table API write by another user gives no banner and no dialog, and the next Save in the editor overwrites it. For a transpiler the rule stays the same: do not write to a page while a person edits it.
UI Builder offers no diff and no merge at save. [VID 0BHBzarHrT8 18:22]
One speaker says the avatar of the other editor shows after a save. [VID _-SpcwCjVpU 48:26] Our test saw the same: the avatar showed after the save of the other user. [TEST] The test did not check whether the avatar shows before a save.
One speaker still gives the rule: "Only one person should be in a UIB page at any given moment." [VID EkVXnbJxhko 19:53]
In one stream, two people edited one page and the editor lost its context. A refresh of UI Builder fixed it. [VID XnWAgdbmD6U 44:25]

The sources disagree on the release of these aids.
One names Xanadu. [VID m8g-rq7ycQs 17:43] One names the fourth store release of 2024. [VID 0BHBzarHrT8 18:22] One names Yokohama. [VID nJF6zyjL0M0 39:25] A second list in the notes places presence under Tokyo, with no video named. [UNSURE]
The store release model explains part of this, because one store release can reach several family releases.

### 16.10.3 Versions and recovery

A video shows a Versions related list on a `sys_ux_macroponent` record. [VID nJF6zyjL0M0 40:00]
On dev435256 the `sys_ux_macroponent` form has no Versions related list. [PDI]
A developer can compare versions there and revert. [VID nJF6zyjL0M0 40:00]
This is the recovery path after an overwrite. [VID mxQ0GZDhIWA 55:30] [VID EkVXnbJxhko 19:53]
The versions are in `sys_update_version`. [PDI]
Our install test wrote 35 rows per app in that table. [TEST]

![The `sys_update_version` list, filtered to the macroponent "Home default". It has one row, with the state Current.](../images/req-ch16-07.jpg)

UI Builder itself has a **Compare versions** button at the bottom of the editor. [VID _-SpcwCjVpU 41:06]
It lists modifications, deletions, additions and moves by category. [VID _-SpcwCjVpU 46:49]
Revert and merge were not yet available there. [VID _-SpcwCjVpU 46:49]
A Yokohama store release added a code diff that compares text only. [VID m8g-rq7ycQs 20:07]

![The screen "Version comparison" in UI Builder. It reads "Save your changes as you work to compare versions."](../images/req-ch16-07b.jpg)

## 16.11 Caches

The UX framework caches heavily. Many "it does not work" reports are cache effects. [VID rK7JuNJrLEw 25:43] [VID UbaWWaRoFz8 46:43]

![The order of cache and debug steps](../diagrams/ch16-debug-ladder.svg)

### 16.11.1 The steps

| Step | When speakers use it | Evidence |
|---|---|---|
| Save, then reload the run-time page | Always first. | [VID TjUgm8Pu7F4 1:40] [VID QZaDPqlX6mw 42:35] |
| Hard refresh (Cmd+Shift+R) | After page changes. One speaker uses only this refresh with UI Builder. | [VID BGqsCO4YC9M 39:51] [VID RAT6Awh6QDY 16:33] |
| UI Builder menu > **Clear UI Builder cache** | After a component deploy, or when the editor shows old content. Videos show the item under **Developer**. On dev435256 the editor has no **Developer** menu. [PDI] | [VID lkPvRoFqmXs 0:50] [VID FBCBxWtZKjI 3:27] |
| `cache.do` | After a new UX add-on event mapping, a declarative action change, or when configuration looks right but behaviour is wrong. Test B1-18 did not need it: a new action and a new mapping were live at the next page load. | [TEST] B1-18 [VID OzUPW2h_PSo 20:28] [VID ktoBZ_GBg3I 53:03] [VID NjvDtO5U8X0 47:15] |
| Log out and log in | With `cache.do` for add-on event mappings. Also after a client script include edit and a category change. | [VID lTDa8nFRvmU 13:55] [VID aq5Ww9NPXEc 40:46] [VID rYC-uvFaa_8 32:43] |
| Private window or another browser | To test new components and page-level events. | [VID kiT_9OGvX5A 12:26] [VID gIePb4VuGaY 28:21] |

One speaker refreshes the cache before a test of a new variant. [VID RAT6Awh6QDY 42:13]
Speakers warn against `cache.do` on production. [VID UdicyG8LdyY 35:30] [VID aq5Ww9NPXEc 40:46]
Its "clear browser cache" option affects all users. [VID UdicyG8LdyY 35:30]
A browser hard reload is not enough after a declarative action or event mapping change. [VID ktoBZ_GBg3I 53:03]

### 16.11.2 Delays that are normal

| Effect | Evidence |
|---|---|
| A new experience shows in the Workspaces menu after a new login. In a running session, a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known [UNSURE]. In test UIBT-11 a running session did not show the entry after 6 hours. In test UIBT-143 a new entry showed after one page reload. One video says that the entry takes 1 to 3 minutes. | [TEST] [VID 3XFU6AkiAMU 5:36] |
| A change of `active` on a declarative action assignment or a form action took three to five minutes to show on the form. Link row and layout changes showed at the next load (test UIBT-126). | [TEST] |
| A new `ux_route` ACL shows after a few seconds. | [VID NXf4ynzcjXU 9:03] |
| The first load of a workspace is slower. | [VID fWcUhdM3sTk 7:00] |
| The first load of a page just after an install stayed white for more than 10 seconds. Later loads were normal (a record page in test OPS-1, a plain page and its editor in test PV110-T1). | [TEST] |
| A preference that the server writes does not reach a session that is signed in (test OPS-1, chapter 11, section 11.11). | [TEST] |
| A second refresh is sometimes needed. | [VID E9FhNpk0Mwk 16:20] |
| Screen condition results are cached for a short time. | [VID eF0aM1i9uEY 19:14] |
| Hand-made UX metadata needs a full browser refresh. Routes, menus and page-level handlers may need a cache clear or a new session. | [VID 5QjZ4e9JHDY 5:47] [VID lM-swfp8pN8 20:02] |
| Search source changes sometimes need `cache.do`. | [VID OzUPW2h_PSo 20:28] |

The dictionary supports the screen condition point.
`sys_ux_screen_condition.is_result_memoizable` has the label "Cache Result" and the default `true`. [PDI]

### 16.11.3 Cache records

| Table | Fields | Rows on the PDI | Evidence |
|---|---|---|---|
| `sys_ux_asset_cache_buster` | `cache_buster` (long), `system_id` (the node name) | 1 row. `cache_buster` is `1795458187223`. | [PDI] |
| `sys_ux_unified_cache_version` | `table`, `version` | 3 rows. `table` is `*` on all three. One `version` is `c3038ec3-fc69-42d3-a347-9029640d482d_019edbbba4fc`. | [PDI] |

`sys_ux_asset_cache_buster` is a data table, not an application file. Update sets do not record it. [PDI]
`sys_ux_unified_cache_version` extends `sys_metadata`, so it is an application file. [PDI]
The notes do not show what changes these values. [UNSURE]
A transpiler does not write these tables.
For a transpiler, the lesson is that a commit of UX records may not show at once.
A test must clear the cache and start a new session before it reads the result.

Three system properties name client caches or late loading of scripts. [PDI]

| Property | Value on the PDI | Description on the record |
|---|---|---|
| `glide.uxf.minimum_content_client_cache.enabled` | `true` | "Enable Minimum content client cache". The scope is `sn_canvas_core`. [PDI] |
| `glide.uxf.js_server.onDemand.use_proxy` | `false` | "True to use use proxies for lazy loading." [PDI] |
| `glide.uxf.js_server.onDemand.exclusion_list` | A list of asset names that starts with `sn-tinymce-20.0.4` | "Comma separated asset names to exclude from UXF onDemand (scripts in this list will be evaluated as they come in)." [PDI] |

The notes do not show what the "minimum content client cache" holds. [UNSURE]
`glide.uxf.js_server.onDemand` itself is `false` on the PDI. Section 16.15.5 lists it. [PDI]

### 16.11.4 Managed service workers

A service worker is a script that the browser runs in the background for one web site.
It can answer network requests from a cache.
The instance keeps a list of service workers for the UX framework in records. [PDI]
The table is `sys_ux_managed_service_worker`, with the label "UX Managed Service Worker". [PDI]
It extends `sys_metadata`, so each row is an application file. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_managed_service_worker.name` | string(255), mandatory | The name of the worker. It equals the asset name on all 8 rows. | `managed-service-workers/polaris-sw-cache-uxf-rest` [PDI] |
| `sys_ux_managed_service_worker.asset` | reference to `sys_ux_lib_asset` | The script of the worker. | `6b6d1b9fc82e597d9300f530d01da414` [PDI] |
| `sys_ux_managed_service_worker.order` | integer, mandatory, default `100` | A number that sorts the workers. | `200` [PDI] |
| `sys_ux_managed_service_worker.registered_scopes` | string(4000) | A URL path. This "scope" is the browser term, not a ServiceNow application scope. | `/` [PDI] |
| `sys_ux_managed_service_worker.universal` | boolean, default `false` | `false` on all 8 rows. Its meaning is not confirmed. [UNSURE] | `false` [PDI] |
| `sys_ux_managed_service_worker.content_meta` | string(8000) | Empty on all 8 rows. | empty [PDI] |
| `sys_ux_managed_service_worker.active` | boolean, default `true` | Turns the worker on. `true` on all 8 rows. | `true` [PDI] |

The PDI has 8 rows. Two store apps deliver them. [PDI]

| `order` | `name` | `registered_scopes` | Scope of the row |
|---|---|---|---|
| 100 | `service-worker/core` | `/` | `sn_serviceworker_m` (ServiceWorker Manager) |
| 200 | `managed-service-workers/polaris-sw-cache-uxf-rest` | `/` | `sn_serviceworker_m` |
| 300 | `managed-service-workers/polaris-sw-prefetch-iframe` | `/` | `sn_serviceworker_m` |
| 400 | `managed-service-workers/polaris-sw-prefetch-form-gql` | `/` | `sn_serviceworker_m` |
| 901 | `managed-service-workers/unified-developer-core-msw` | `/` | `sn_glider` (ServiceNow IDE) |
| 903 | `managed-service-workers/glider-scripts-security-sw` | `/scripts/raw/sn_glider_app/` | `sn_glider` |
| 904 | `managed-service-workers/vscode-workbench-webview-sw` | `/scripts/raw/sn_glider_app/out/vs/workbench/contrib/webview/browser/pre/` | `sn_glider` |
| 1000 | `managed-service-workers/fetch-fallback` | `/` | `sn_serviceworker_m` |

All rows in this table are from the PDI. [PDI]

Lifecycle facts:

- All 8 rows have `sys_policy=read`. [PDI]
- `sys_update_name` is `sys_ux_managed_service_worker_<sys_id>`. [PDI]
- Each row points to one `sys_ux_lib_asset` row with `category=managed_service_worker`. The PDI has 8 such assets. [PDI]
- Each of these assets has `mime_type=application/javascript`, `es_module=true` and `sys_policy=read`. [PDI]
- The table has `update_synch=true`, so an update set records a change to a row. [PDI]
- No shared file and no community repository holds a row of this table. [SHARE] [GH]

The names suggest what three workers do. [UNSURE]

- `polaris-sw-cache-uxf-rest` caches REST answers of the UX framework.
- `polaris-sw-prefetch-iframe` and `polaris-sw-prefetch-form-gql` fetch content early.

Read-only case UIBT-136 read the scripts. They are in `sys_ux_lib_asset.content`. All three points are confirmed. [PDI]

| Worker | What the script does |
|---|---|
| `polaris-sw-cache-uxf-rest` | Answers POST requests to `/api/now/uxframework/macroponent_drivers` and `/api/now/uxframework/component_drivers`. Not inside UI Builder. Default `ttl` is 300000. It stores answers in IndexedDB `POLARIS_CACHE` and in the cache `polaris-cache`. On a hit it returns the stored answer and fetches again in the background. |
| `polaris-sw-prefetch-iframe` | On a navigation to `/now/nav/ui/classic/params/target/<page>` it fetches the classic page at once. It keeps at most 6 such fetches for the iframe request that follows. |
| `polaris-sw-prefetch-form-gql` | Only for POST `/api/now/graphql`. A request with the header `X-NOW-REQUESTED-PREFETCH` is fetched and kept, at most 20 entries. A later request with `X-NOW-REQUESTED-AS-PREFETCH-CACHED` gets that answer once. |
| `service-worker/core` (order 100) | Holds workbox 6.1.5. Caches the JavaScript assets under `/uxasset/externals/` and `/uxab/`, page fragments, UX globals and system properties. |
| `fetch-fallback` (order 1000) | Defines `self.handleFallbackResponse`. It fetches a navigation that no other worker wants. |
| `unified-developer-core-msw`, `glider-scripts-security-sw`, `vscode-workbench-webview-sw` | ServiceNow IDE workers. |

All rows are [PDI]. The help text of `order` is "import order of the service worker script". The help text of `universal` is "Whether this MSW is meant to support infrastructure." `universal` is `false` on all 8 rows. [PDI]
The direction of `order` is still not proven. One fact speaks against "low first": the workers of order 100 to 400 call `self.handleFallbackResponse` at load, and the row with order 1000 defines it. [PDI] [UNSURE]
The Next Experience Developer Tools have a tab for service workers. Section 16.14.4 names it. [VID s9lgAOYkCvg 24:40]

For a transpiler, these rows may be a second reason for old content after a commit. [UNSURE]
A service worker in the browser can answer a request from its own cache.
So a test should use a new private window, or clear the site data, before it reads a page.
A transpiler does not write this table.

### 16.11.5 The browser databases of UI Builder and of the shell (test UIBW-22)

Test UIBW-22 read the IndexedDB databases of the browser in a UI Builder editor tab. [TEST] It was a read-only case. Nothing was cleared and no component was deployed.

| Database | Object stores | What it holds |
|---|---|---|
| `UIB` (version 1) | 35 stores, each named `<NAME>_CACHED` | The editor's own cache. Each store has the keys `allDataCached`, `data` and `lastRefreshed`. |
| `POLARIS_CACHE` (version 2) | `macroponents`, `subroutes`, `POLARIS_SW_CONFIG_DATA_OBJECT_STORE`, `POLARIS_API_POST_CACHE_OBJECT_STORE` | The runtime cache of the shell. The key of `macroponents` is `<macroponent sys_id>-<language>`. The key of `subroutes` is `<macroponent sys_id>~<registry sys_id>-<language>`. Both values are `{data, timestamp, cacheBuster}`. |
| `POLARIS_SERVICE_WORKER` (version 2) | `CACHE_STATUS` | One key and value |
| `SN_PAR_COMPONENT_STORE` (version 2) | one store for the configuration panel | Panel data of the Platform Analytics components |
| `__nxui__unified_cache__*` (4 databases) | one store each | Shortcuts, layout bounds, `ux-runtime` |

Three more small databases exist: `SN_WFS_DB`, `Seismic` and `dashboardLogsDB`.

The 35 stores of `UIB` are: APPLICATION_SCOPES, AUTO_REFLOW_RULES, COMPONENT_GROUP_LIST, COMPONENT_LIST_ALL, COMPONENT_PRESET_LIST_ALL, CONTROLLER_DEFINITION, CONTROLLER_PRESET_LIST_ALL, CURRENT_USER, CUSTOM_IMAGES_ALL, DATA_BROKER_DEFINITION, DOMAINS, EVENT_DEFINITIONS, EVENT_PROPS_CONFIG, EXPERIENCE_ASSISTANT_ALL_RULES, EXTENSION_POINTS, HOOK_DATA, ICONS_ALL, INTERACTION_LIST_ALL, INTERFACE_COMPONENTS, LAST_UPGRADE_DATE, LEARNING_CENTER, LEGACY_PAGE_TEMPLATES, MACROPONENT, PAGE_TEMPLATES, PLATFORM_EXPERIENCE_SCREENS, PLATFORM_SUPPLEMENTAL_APPLICATION_MENU_DATA, SCRIPT_INCLUDES, SEARCH_FACETS, SKILL_DEFINITION, TABLES_DICTIONARY_DATA, TABLE_LIST, TELEMETRY_APPS_INFO, UI_VIEWS, UNIFIED_NAV_MENU and USER_ROLES. Each name gets the ending `_CACHED`.

`COMPONENT_LIST_ALL_CACHED` holds the list that the toolbox is drawn from. Its `data` was an array of 486 component entries. Each entry has the keys `label`, `description`, `group`, `groupCategory`, `groupIcon`, `id` (the macroponent sys_id), `icon`, `order`, `imageIcon`, `category`, `associatedTypes`, `sysId` (the toolbox row sys_id), `rootComponentTag` and `internalComponent`. `lastRefreshed` was the time of the editor load. The property list of one component is not in that entry.

So the forum note is true: UI Builder caches component definitions in the browser. [COMM] [TEST] Not run: a new deploy of a component, a clear of the database, and the check that the editor then shows the new properties. That step needs the `snc` tool. [UNSURE]

The editor menu has **Clear UI Builder cache** (test UIBS-23). [TEST] It shows the message "UI Builder cache has been cleared. Refresh your web browser for these changes to take effect." The request list showed no REST call, and no row was written. If a server cache is flushed was not proven. [UNSURE]

### 16.11.6 A full local storage empties the charts (tests OPS-1 and PV110-T13)

The browser gives each site 5 MB of `localStorage`. The shell keeps copies of its menus there, under the key `headerMenuItems`. In two tests the storage was full. In OPS-1 that one key held 4.1 MB in 35 copies. In PV110-T13 the old copies held 4.5 MB. PV110-T13 is a small game with a chart, which a model built with prompt v1.10 (2026-12-24, `tests/prompt-v1.10/results-T13-T14.md`). [TEST]

- **The sign:** a chart shows its title and nothing else. The console has "Chart component threw exception" as a warning, not as an error. The fault behind it is `QuotaExceededError`.
- **The cause:** the chart component writes to `localStorage` when it starts. The write fails, and the component stops. With that error caught in the page, all charts drew. With no rows in the table, the chart showed "No data available." also with a full storage. With rows it showed only its title (the second run of PV110-T13). [TEST]
- **Other signs:** the console has "Error saving toolbar buttons to storage" with a `QuotaExceededError`, from `shell-bundle.jsdbx`. The pages went on working (PV110-T3 and PV110-T8, round 2). [TEST] A new workspace can be missing in the Workspaces menu (chapter 9, section 9.11). In that browser the storage held 5,242,740 characters, about 4.05 million of them in 41 `headerMenuItems` keys. [TEST]
- A chart that failed once stays empty until the page is loaded again.
- So an empty chart is not proof of a wrong page. Check in a new private window first, or clear the site data of the test browser. (We caught the error in the page. We did not run these two ways. [UNSURE])

## 16.12 Domain separation

Domain separation splits data and configuration by tenant on one instance.

### 16.12.1 What the docs say

- The support level is Standard. [DOC]
- The framework tables are process separated and have a `sys_override` column. [DOC]
- A variant or dashboard in another domain is read-only. [DOC]
- To change it, switch domain, or edit it. Editing "temporarily forces the user session into that record's domain". [DOC]
- **Create Override** makes a deep copy of the page definition. The copy has no screen conditions and no audiences. [DOC]
- Viewports, declarative actions and screen applicabilities are "domain supported as process". [DOC]
- Some nested viewports may not copy in an override. [DOC]
- No override can be made in Global for an item that lives in a sub domain. [DOC]
- No override can be made where one already exists in that sub domain. [DOC]

### 16.12.2 What the instance shows

The docs name the column `sys_override`. The dictionary names it `sys_overrides`. [DOC] [PDI]

These UX tables have `sys_domain` and `sys_domain_path`. [PDI]

| Table | `sys_domain` | `sys_overrides` |
|---|---|---|
| `sys_ux_screen` | Yes | Yes, reference to `sys_ux_screen` |
| `sys_ux_page_property` | Yes | No |
| `sys_ux_applicability` | Yes | Yes, reference to `sys_ux_applicability` |
| `sys_ux_addon_event_mapping` | Yes | Yes, reference to `sys_ux_addon_event_mapping` |
| `sys_ux_list` | Yes | Yes |
| `sys_ux_list_category` | Yes | Yes |
| `sys_declarative_action_assignment` | Yes | Yes |
| `sys_ux_custom_content_root_elem` | Yes | Yes |
| `sys_ux_theme` | Yes | Yes |
| `sys_ux_style` | Yes | Yes |
| `sys_ux_theme_asset` | Yes | Yes |
| `sys_ux_theme_m2m_asset` | Yes | Yes |
| `sys_ux_theme_customization` | Yes | Yes |
| `sys_ux_dynamic_route_config` | Yes | No |
| `sys_ux_dynamic_route_mapping` | Yes | No |
| `sys_ux_banner_announcement` | Yes | No |
| `sys_ux_banner_announcement_config` | Yes | No |
| `sys_ux_m2m_banner_announcement` | Yes | No |
| `sys_ux_my_list` | Yes | No |
| The legacy `sys_aw_*` tables (9 with `sys_domain`, 8 with `sys_overrides`) | Yes | Mostly |

All rows are from the dictionary dump of the instance. [PDI]

`sys_ux_macroponent`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_app_config`, `sys_ux_page_registry`, `sys_ux_client_script` and `sys_ux_event` have no `sys_domain` field. [PDI]
So the page content itself is not domain separated. The variant row `sys_ux_screen` is. [PDI]
This fits the docs: an override is a deep copy of the page definition under a new variant. [DOC]

The update set payload shows the domain in two places. [TEST]

- The `record_update` element has `sys_domain="global"`.
- The `sys_ux_screen` record has `<sys_domain>global</sys_domain>`, `<sys_domain_path>/</sys_domain_path>` and `<sys_overrides/>`.
- A table without `sys_overrides`, such as `sys_ux_page_property`, has no `<sys_overrides/>` element.

`sys_domain_path` has two forms in real payloads.
All four `sys_ux_page_property` test payloads hold `<sys_domain_path>global</sys_domain_path>`. [TEST]
Both `sys_ux_screen` test payloads hold `<sys_domain_path>/</sys_domain_path>`. [TEST]
The shared `sys_ux_page_property` rows hold `global` on 8 rows and `/` on 6. [SHARE]
The two forms are the dictionary defaults: `global` on `sys_ux_page_property.sys_domain_path` and `/` on `sys_ux_screen.sys_domain_path`. [PDI]
On the instance, 419 `sys_ux_page_property` rows hold `global` and 28 hold `/`. [PDI]
Why those 28 rows and the 6 shared rows hold `/` is not known. [UNSURE]

Two collection attributes hold a `domain_master` value. [PDI]
`sys_ux_ribbon_config_setting` has `domain_master=ribbon`. `sys_ux_screen_attrs` has `domain_master=screen`. [PDI]
`sys_ux_data_broker_graphql.use_record_domain` has the help text "Mark to dynamically add record's domain to GraphQL call." Its default is `false`. [PDI]
`sys_update_xml.update_domain` is `global` on every full shared row. [SHARE]

### 16.12.3 What the videos add

- Themes are domain separated. A theme-to-domain relation exists. [VID 3KDrbJK25FA 28:39] [VID enjB3abGMjs 42:00]
- The theme and style forms show a Domain field with the value `global`. [VID AFYdrWNdE30 18:57]
- Another speaker believes theming by domain is not officially supported. [UNSURE] [VID GfCCcR7gVoI 30:12]
- Unified Navigation menus that an admin configures support domain separation. [VID svsT5rco43Q 20:17]
- The instance tools menu shows the domain picker. [VID GfCCcR7gVoI 11:25]

The two theme statements disagree. The dictionary shows `sys_domain` and `sys_overrides` on `sys_ux_theme` and `sys_ux_style`. [PDI]
We did not test domain separation on the PDI. [UNSURE]

## 16.13 Automated Test Framework

### 16.13.1 The history, as the sources give it

ATF support for UI Builder pages came late. The sources agree on the direction and differ on details.

| Time or release | Statement | Evidence |
|---|---|---|
| Quebec | "As of the Quebec release we don't support Now Experience pages for ATF." | [VID ZaQmay-smOI 5:22] |
| Quebec | Quebec added the `sn-atf-id` attribute for UI pages and Service Portal widgets. | [VID ZaQmay-smOI 14:00] |
| 2021 | "Some compatibility." | [VID 9cmCOxE2gaY 47:55] |
| San Diego | ATF works for the core UI with Next Experience on. UI Builder pages cannot be tested. | [VID 5fvAfQ3E8dg 12:16] |
| 2022 | "No ATF support for UI Builder." ATF works in Core UI inside the shell, not in configurable workspaces. | [VID svsT5rco43Q 12:59] [VID E-CFQsJgLKg 5:30] |
| Tokyo | Not supported in UI Builder. | [VID 42ZmioVMfzA 10:35] [VID UdicyG8LdyY 17:50] |
| 2023 | "ATF not supported yet." | [VID nJF6zyjL0M0 12:10] |
| Utah | ATF cannot run on configurable workspaces or other UI Builder pages. It works on unified navigation menus. | [VID jK1PO0mlar4 45:35] |
| Vancouver | ATF cannot run on configurable workspaces or any page made or changed in UI Builder. | [VID GfCCcR7gVoI 45:10] |
| Washington | ATF supports the form and list components in workspaces. UI Builder has limited ATF support. The compiled release list also names ATF workspace form support here. | [VID LoPLYSLVquM 11:04] |
| Zurich | A "Configurable Workspace" step category and component support. | [VID p7qeG-_gBz8 1:12] |

A post of a ServiceNow employee from April 2026 says that ATF support for Next Experience is added component by component. It tells the reader to check the documentation of each component. [COMM] ([Platform Academy: UI Builder Ask the Experts](https://www.servicenow.com/community/servicenow-ai-platform-blog/platform-academy-ui-builder-ask-the-experts-your-top-questions/ba-p/3518577))

The Employee Slate canvas cannot be tested with ATF. [VID D72nYBN0bFI 30:07]
One speaker says people asked for workspace ATF 20 times at one event. [VID ldZicE9rfmg 5:16]

### 16.13.2 Step types on the instance

The PDI has these `sys_atf_step_config` rows for UX pages. [PDI]
A `sys_atf_step_config` row defines one kind of test step.
All are in scope `global`, are active, and have the step environment "UI". [PDI]

| `sys_atf_step_config.name` | Category | Description on the record | `batch_order_constraint` |
|---|---|---|---|
| Open Workspace Page | Configurable Workspace | "Step to navigate to a workspace page using a URL. This can be with or without the domain name." | `middle` |
| Test Page | Configurable Workspace | "Interacts with a seismic component on a workspace page" | `middle` |
| Click Component (Custom UI) | Custom UI | "Clicks a component on a custom UI Page" | `middle` |
| Set Component Values (Custom UI) | Custom UI | "Sets component values on a custom UI page" | `middle` |
| Component Value Validation (Custom UI) | Custom UI | "Validates a component value on a custom UI page" | `middle` |
| Component State Validation (Custom UI) | Custom UI | "Validates states of the desired components". The states are read only or not read only. | `middle` |
| Assert Text on Page (Custom UI) | Custom UI | "Assert that the specified text is or is not on a custom UI page." | `middle` |
| Open Service Portal Page | Custom UI | "Opens a Service Portal page" | `stop` |

Seismic is the internal name of the component framework. Chapter 1 explains the name.

The two workspace steps have these inputs. The table is `atf_input_variable`. [PDI]

| Step | Input `element` | Label | Type | Mandatory |
|---|---|---|---|---|
| Open Workspace Page (`b74ae80243700210285ffa73cbb8f2d2`) | `workspace_page_url` | Workspace URL | string | Yes |
| Test Page (`33bb3cb343810210285ffa73cbb8f245`) | `component` | Component | string | Yes |
| Test Page | `function_to_call` | Action to perform | string | No |
| Test Page | `action_parameters` | Action inputs | string | No |
| Test Page | `returns` | Action returns | string | No |
| Test Page | `hidden_function_description` | Function description | string | No |
| Test Page | `hidden_parent_macroponent` | Hidden parent macroponent | string | No |

The "Open Workspace Page" step stores the path relative to the instance. [VID p7qeG-_gBz8 1:12]
The Custom UI steps check a condition every second until a timeout, when the tester sets one. [PDI]
The "Assert Text on Page (Custom UI)" step needs an open custom UI page first. [PDI]

### 16.13.3 `sys_ux_atf_action`: what a component lets a test do

`sys_ux_atf_action` is the list of test functions that components offer to ATF. [PDI]
It extends `sys_metadata`. Its package is "UX ATF Action". It has 571 rows in 65 scopes. [PDI]
The largest scopes are `now_playbook_exp` 135, `sn_glide_form_cont` 42, `sn_activity_stream` 36 and `sn_date_time` 27. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_atf_action.action_name` | string(4000), mandatory | The name of the function to call. | `getPickerItemCount` [PDI] |
| `sys_ux_atf_action.action_type` | choice, mandatory, default `driver` | `driver` (Driver) or `controller` (Controller). All 571 rows are `driver`. | `driver` [PDI] |
| `sys_ux_atf_action.component` | reference to `sys_ux_macroponent`, mandatory | The component that owns the function. | `2cea0dce405a07691fbb75eacfbbb5b8` (sn-playbook-item-picker) [PDI] |
| `sys_ux_atf_action.label` | translated_field, mandatory | A name for testers who do not write code. | `Gets number of picker items` [PDI] |
| `sys_ux_atf_action.description` | translated_text, mandatory | A description for the same testers. | `Returns the number of picker items displayed.` [PDI] |
| `sys_ux_atf_action.params` | json | An array of JSON schema objects, one per parameter. | `[]` [PDI] |
| `sys_ux_atf_action.returns` | json | A JSON schema object for the return type. | `{"type":"number"}` [PDI] |

More examples: [PDI]

```json
{"component": "Activity Stream Compose",
 "action_name": "getPostButtonDriver",
 "params": [{"type":"string","title":"journalFieldName"}],
 "returns": {"type":"elementstrategy"}}
```

```json
{"component": "Playbook",
 "action_name": "focusedIsActivityCompleteByContextIdxs",
 "params": "playbookIdx, stageIdx, activityIdx (integers)",
 "returns": "boolean"}
```

The two blocks above are summaries of rows, not stored JSON documents. [PDI]
The driver code itself is in `sys_ux_lib_asset` rows of the category `test_driver`. There are 327 such rows. [PDI]

The "Test Page" inputs match these fields: `component`, `function_to_call`, `action_parameters` and `returns`. [PDI]
So a "Test Page" step picks one component and one `sys_ux_atf_action` function. This link is an inference from the names. [UNSURE]

Test UIBS-27 read the step forms on the classic UI. [TEST] No step was run: test running is off on the instance (`sn_atf.runner.enabled` = false), and the property was not changed.

- The category for UI Builder pages has two step configs: **Open Workspace Page** and **Test Page**. The category "Custom UI" has Assert Text on Page, Click Component, Component State Validation, Component Value Validation and Set Component Values.
- **Open Workspace Page** has one input variable, `workspace_page_url` (string, mandatory). A step with the typed URL `https://dev435256.service-now.com/now/uibm-t50/home` wrote one `sys_atf_step` row and one `sys_variable_value` row with the value `/now/uibm-t50/home`. The form removed the host name. The step description became "Navigate to Workspace URL: /now/uibm-t50/home".
- **Test Page** has these input variables (`atf_input_variable`): `component` (mandatory, a choice), `function_to_call` (label "Function to call"), `action_parameters`, `returns`, `hidden_function_description` and `hidden_parent_macroponent`. All are strings. None is a reference to `sys_ux_atf_action`.
- So by the variable definitions a "Test Page" step stores strings in `sys_variable_value`, not a reference field. On the direct form both choice lists held only "-- None --". The step could not be saved, so a stored value was not read. Which rows fill the choices was not seen. [UNSURE]

### 16.13.4 `sys_uxf_snapshot`

`sys_uxf_snapshot` holds a snapshot of a page for one test step. [PDI]
It has no parent table, so it is not an application file. It has 0 rows on the PDI. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_uxf_snapshot.test_step` | reference to `sys_atf_step`, mandatory | "Test step to which this function belongs to." [PDI] |
| `sys_uxf_snapshot.url` | url, mandatory | The page URL. [PDI] |
| `sys_uxf_snapshot.client_json` | json | "Copy of the unmodified client JSON". [PDI] |
| `sys_uxf_snapshot.hash` | string(40) | "MD5 hash of the components in this snapshot". [PDI] |
| `sys_uxf_snapshot.version` | string(40) | No help text. [PDI] |

### 16.13.5 The page inspector and what it covers

The ATF page inspector lists the components of a page that a test can use. [VID p7qeG-_gBz8 1:12]
The tester picks a component with a crosshair or from a list. [VID p7qeG-_gBz8 1:12]
Example actions are get text, validate text, click by position, switch tab and list New. [VID p7qeG-_gBz8 1:12]
A user preference turns the inspector on: User Menu > Preferences > Debugging > **Automated Test Framework Page Inspector**. It needs the `admin` role. [DOC]

We built the ATF test "UIBM page test" on dev435256. It has the steps "Open Workspace Page" and "Test Page". [PDI]
The "Test Page" step form tells the user to click "Edit Page Interaction". [PDI]
The classic step form has no such button, and its Component list holds only "None". [PDI]
So we inserted the step with no component. [PDI]
We built this test before we turned on the page inspector preference. [PDI]
Test running is disabled on the instance. The test form shows "Running tests and test suites is disabled". [PDI]

![The `sys_atf_test` form of "UIBM page test" with the steps "Open Workspace Page" and "Test Page". An info message says that test running is disabled. This form does not show the page inspector. The third figure below shows it.](../images/req-ch16-04.jpg)

![The `sys_atf_step` form of the "Test Page" step. A note names the button "Edit Page Interaction". The Component list holds only None.](../images/req-ch16-04b.jpg)

Later we turned the preference on as `admin` on dev435256. [TEST]
The toggle creates two `sys_user_preference` rows. [TEST]

| `sys_user_preference.name` | Value with the toggle on | Value with the toggle off |
|---|---|---|
| `glide.atf_inspector.enabled` | `true` | `false` |
| `glide.atf_inspector.switch.on` | `true` | `false` |

The toggle does not delete the rows when the user turns it off. Both rows stay with the value `false`. [TEST]

The inspector is a wrapper page with the name `$atf_page_inspector.do`. [TEST]
After the toggle, the current classic page reloads inside this URL: `$atf_page_inspector.do?sysparm_stack=no&sysparm_url=<page>`. [TEST]
A UI Builder page does not get the wrapper by itself. [TEST]
The plain URL `/now/uibm-it-1/home` shows no inspector. [TEST]
The URL `/$atf_page_inspector.do?sysparm_stack=no&sysparm_url=/now/uibm-it-1/home` shows the page with the inspector. [TEST]

The panel has the title "Inspector". [TEST]
Its help text is: "Drag the target (below) to the component on the page to inspect it, or select it from the list below". [TEST]
A list with the title "PAGE COMPONENTS" follows. [TEST]

We picked the button "Click me" on the test page. [TEST]
The part ACTIONS has one field, Action. It offers four choices. [TEST]

- "- None -"
- "Click on Component"
- "Get Component Value"
- "Is Component Disabled"

The part INFORMATION shows eight fields for the button. [TEST]
The fields are Label, Id, Type, Page Area, Value, Label Path, Enabled and Long Description. [TEST]
Type holds "Button <button>". Page Area holds "default". Label Path holds "Main content > Screen content". [TEST]

![The ATF page inspector on the right of the test page `/now/uibm-it-1/home`. The button "Click me" is the picked component. The panel shows the parts ACTIONS and INFORMATION.](../images/req-ch16-04c.jpg)

| Supported (Zurich talk) | Not supported (Zurich talk) |
|---|---|
| Tab switching | Contextual sidebars |
| Component rendering | Dashboards and analytics |
| Conditional visibility | Advanced UI elements |
| Landing, tab and home page navigation | Nested components |
| Standard UI actions | |
| Activity stream | |
| List select, filter and search | |
| Reference fields | |
| Modal dialogs | |
| Alert messages | |

Both columns come from one talk by ATF product managers. [VID p7qeG-_gBz8 1:12]

Notes for other test tools:

- The shadow DOM makes older UI test scripts hard to reuse. [VID gC0_JMwzJZ0 8:52]
- Workspace lists load slowly, so a test should poll and wait. [VID gC0_JMwzJZ0 8:52]

## 16.14 Debugging tools

### 16.14.1 Tools inside UI Builder

![The UI Builder editor](../images/04-editor-overview.jpg)

| Tool | What it does | Evidence |
|---|---|---|
| Preview | It shows the variant in the editor without a save. It ignores audience, conditions and order. It has width options. | [VID PdfKkQXckoU 15:35] [VID h24e-6Db9Y8 13:46] [VID tIzhbxppOFU 27:28] |
| Open URL path | It opens the saved version. It shows the variant that the user really gets. | [VID PdfKkQXckoU 46:00] [VID 5FiBPnuB-Vc 30:41] |
| Test values | They give values to the page parameters in the editor. A record page stays blank until they are set. A page with a required URL parameter and no test value shows "Missing test values for URL parameters" (test B1-14). | [TEST] B1-14 [VID -OicoBuL4pY 9:39] [VID d12QpbiARCs 7:16] |
| Builder Assistant | It lists issues per variant: missing configuration and accessibility. | [VID 5c1Jn3ZhxgI 3:24] |
| Issues badge | UI Builder 30.1.12 shows a badge next to Preview. It opens a list of errors and warnings for the page. | [TEST] UIBT-26, UIBT-33 to UIBT-44 |
| Data resource preview | A pill view and a JSON view of the output. | [VID Y8gfGxmj-zM 83:32] |
| Compare versions | See 16.10.3. | [VID _-SpcwCjVpU 41:06] |
| Clear UI Builder cache | See 16.11. Videos show the item under **Developer**. On dev435256 it is in the editor menu itself. [PDI] | [VID lkPvRoFqmXs 0:50] |

The issues badge is new in our tests on UI Builder 30.1.12. [TEST] We saw two issues.

- An error with the tag "Functionality": "Buttons need at least one event to work." A button with no event mapping gives it.
- A warning with the tag "Performance". It says that a data broker is not eligible for early evaluation. The Create Record page of test UIBT-26 gave it.

An issue does not stop a Save. [TEST] The X on an issue card dismisses the issue. This counts as an edit, so it turns Save on. The dismissal is stored at Save in `sys_ux_diagnostic_rule_dismiss.dismiss_targets`, keyed by the rule sys_id and then by the `elementId` (test UIBS-20, "Dismissed warnings" below). [TEST]

The editor URL of a page variant has this form in UI Builder 30.1.12. [TEST]

```
/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>
```

The experience overview is at `/now/builder/ui/experience/<sys_ux_page_registry sys_id>`. The experience settings are at `/now/builder/ui/experience-settings/<sys_ux_page_registry sys_id>`. [TEST]

Preview arrived in Vancouver. [VID PdfKkQXckoU 15:35] [VID DRFW2SRc2c8 25:06]
Before that, a tester needed a matching user or a new variant order. [VID tIzhbxppOFU 27:28]
To test a variant with its audience, impersonate a user and use "Open URL path". [VID yWdgAjxnxSc 2:26]
For a script change, save and then refresh the preview tab. [VID pY4Cbk0N2Yk 5:40]

Test values are records. The table is `sys_uib_screen_test_values`. [TEST]
UI Builder made one row for our new page. [TEST]
The shared files hold 18 such rows for 14 screens. [SHARE]

Test B1-14 followed the test values in UI Builder 30.1.12. [TEST]

- A URL parameter test value goes into the row with `screen` set. `macroponent_config` holds a flat map, such as `{"word":"alpha"}`.
- **Apply** writes nothing. It only makes the page dirty. The builder writes the row on Save.
- A page with a required URL parameter and no test value does not show on the stage. The editor shows "Missing test values for URL parameters" and the button **Edit test values**. Save and Preview are disabled.
- The editor shows the same message when the row is missing. The test deleted the row and opened the page again. The editor opened with no error and created no row. The next Save with a value inserted a new row.
- The test value for Hide component (True, False or None) is not stored on the server. A reload loses it.
- The first Save of every page also makes a second row with `macroponent` set and an empty `screen`. It stayed `{}` in every test of the sweep.
- When the author adds a Form bundle, the builder itself writes `{"table":"task","sysId":"<a record>"}` into the screen row.

Chapter 3, section 3.16, has the field detail.

A Builder Assistant example message is: "Buttons need at least one event to function when clicked. You can add an event on the Events pane for this button." [VID 5c1Jn3ZhxgI 17:32]
A later store release added styling and layout issues to it. [VID m8g-rq7ycQs 23:09]

**The records behind Builder Assistant.** Four tables in the scope `sn_uibtk_api` hold the checks. [PDI]
A diagnostic rule is one check that UI Builder runs on a page.

| Table | Label | Parent table | Rows on the PDI |
|---|---|---|---|
| `sys_ux_diagnostic_rule` | UX Diagnostic Rules | `sys_metadata` | 61, all of the child class [PDI] |
| `sys_ux_macroponent_rule` | UX Macroponent Rules | `sys_ux_diagnostic_rule` | 61 [PDI] |
| `sys_ux_diagnostic_rule_dismiss` | UX Diagnostic Rule Dismiss | `sys_metadata` | 21 [PDI] |
| `sys_ux_diagnostic_rule_m2m_document` | UX Diagnostic Rule Subscription | `sys_metadata` | 0 [PDI] |

The fields of a rule: [PDI]

| Field | Type | Values on the PDI |
|---|---|---|
| `sys_ux_diagnostic_rule.name` | string(255), mandatory | `button event empty` |
| `sys_ux_diagnostic_rule.category` | choice, mandatory | See the next table. |
| `sys_ux_diagnostic_rule.severity` | choice, mandatory, default `warning` | `warning` on 52 rows, `error` on 9 |
| `sys_ux_diagnostic_rule.test_script` | script(8000) | Filled on 14 of 61 rules. The form is `function test(api) { … }`. See below. [PDI] |
| `sys_ux_diagnostic_rule.builder_context` | glide_list, mandatory | `page_builder`, `component_builder`, `controller_builder`. Two more choices exist: `sn_studio` and `pad`. |
| `sys_ux_diagnostic_rule.notification_text` | translated_text(1000) | "Buttons need at least one event to work." |
| `sys_ux_diagnostic_rule.description` | translated_text(1000) | "Buttons should have at least one event, or else they do not service any purpose." |
| `sys_ux_diagnostic_rule.order` | integer, mandatory, default `1000` | Empty on the sample row |
| `sys_ux_diagnostic_rule.active` | boolean, default `true` | `true` on 59 rows, `false` on 2 |
| `sys_ux_macroponent_rule.target_table` | table_name | `sys_ux_macroponent` 50, `sys_ux_data_broker` 7, `sys_ux_controller` 2, empty 2. Not reliable on 6 rules: the 3 layout rules and 3 data rules say `sys_ux_data_broker`. |
| `sys_ux_macroponent_rule.target_id` | document_id | Empty on 21 rules. A `sys_ux_macroponent` sys_id on 38, for example `d37ce8abca89d02905fed903c8e34d8e` (Button). A `sys_ux_controller` sys_id on 1. The text `earlyEvalId` on 1. |
| `sys_ux_macroponent_rule.target_type` | choice | `composition` 50, `data` 5, `layout` 3, empty 3 |
| `sys_ux_macroponent_rule.tests` | json(8000) | See below. |
| `sys_ux_macroponent_rule.run_once` | boolean, default `false` | `false` on 56 rules, `true` on 5. All 5 are scripted rules. |

| `category` value | Label | Rules |
|---|---|---|
| `accessibility_compliance` | Meet your accessibility goals | 33 |
| `broken_item` | Something is broken | 12 |
| `optimizing_style_and_layout` | Optimizing style and layout | 6 |
| `builder_best_practices` | Builder best practices | 5 |
| `improving_performance` | Improving performance | 5 |

All counts in the two tables are from the PDI. [PDI]

The rule "button event empty" has this `tests` value. [PDI]

```json
{
    "query": {
        "type": "Self"
    },
    "expectation": {
        "type": "EventCount",
        "operator": ">=",
        "count": 1
    }
}
```

- The rule has `target_type=composition` and `builder_context=page_builder,component_builder,controller_builder`. [PDI]
- So the rule tests each node of the kind in `target_id`. Read-only case UIBT-136 read `target_id` on all 61 rules. [PDI] The reading holds for 38 rules: `target_id` is the sys_id of the component's `sys_ux_macroponent` row, and the rule name names that component. `target_id` is not always a component. On 1 rule it is the `sys_ux_controller` row "Form". On 1 rule it is the text `earlyEvalId`. 21 rules have no `target_id`; they are general rules. [PDI]
- The loop over the nodes is client code. It was not read. [UNSURE]
- The grammar of `tests` is now read from all 46 values (see the table below). [PDI] The engine is client code, so types that no rule uses are not known. [UNSURE]
- The rule "Enable Early Evaluation for Data Brokers" has an empty `tests` value. [PDI]
- Its `notification_text` says that the rule is a placeholder and that the real check runs outside the rules engine. [PDI]
- All 61 rules have an empty `sys_policy`. [PDI]

The grammar of `sys_ux_macroponent_rule.tests`, from the 46 rules that fill it (read-only case UIBT-136): [PDI]

| Part | Values in use |
|---|---|
| Top level | One test `{"query":…,"expectation":…}` (36 rules) or a group `{"or":[…]}` (10 rules). Groups nest: `or` inside `or`, and `and` inside `or`. 58 single tests in all. |
| `query.type` | `Self` 50, `Children` 4, `Data` 4 |
| `query.where`, on `Children` and `Data` | `{"type":"PropertyIsSet","propertyName"}`, `{"type":"PropertyIsSetToValue","propertyName","value"}`, `{"type":"DefinitionIsSetToId","id"}` |
| `expectation.type` | `PropertyIsSet` (`propertyName`, optional `path`) 30; `ElementCount` (`operator`, `count`) 8; `EventCount` 4; `StyleIsNotUsingHardCodedValues` (`cssPropertyName`) 4; `Not` (`expectation`) 3; `StyleIsNotUsingNonResponsiveCssUnits` 2; `PropertyIsSetToValue` 2; `IsPartOfBundle` 2; `EventTargetCount` 2; one each of `PresetIsSetToId`, `IsHiddenIsNotSetToTrue`, `LayoutVersionIsSetTo`, `StyleCSSPropertyIsSet` |
| `operator` | `>=` 11, `<=` 2, `=` 1, `>` 1 |

A scripted rule has the form `function test(api) { … }`. 14 rules have one. [PDI] The script reads these objects:

- `api.ruleElement`: the node under test, with `elementId`, `propertyValues`, `eventMappings`, `definition.id`, `conditionals` and `extensionPoints`.
- `api.input.macroponent`: `sysId`, `composition` and `data` of the page.
- `api.rule.notification_text`, `api.fetcher.GetAllClientScripts(mcpSysId)`, `api.fetcher.GetEventDefinitionById(sysId)` and `api.log.error`.

The script reports a finding with `api.fail()`. Examples of scripted rules: "Too many data brokers on the page" (more than 10), "Too many controllers on the page" (more than 3) and "Remove orphaned page event handlers". [PDI] Two scripted rules fail on a node that lacks a key. "Remove orphaned page event handlers" reads `eventMappings` with no guard (test UIBT-102). "All element must have a valid id" reads `el.elementId.length`. [PDI] So a generator writes `elementId` and `eventMappings` on every node.

A rule name gives a transpiler a free test. Three examples: [PDI]

- "All element must have a valid id"
- "composition elements should have targets for events"
- "controller not mapped to app shell"

**Dismissed warnings.** A developer can dismiss a warning in Builder Assistant.
UI Builder stores this in `sys_ux_diagnostic_rule_dismiss`. [GH] [TEST]
Test UIBS-20 made such a row on UI Builder 30.1.12. [TEST] The X on the card "Add alt text to briefly describe the purpose of the content." removed the card. The panel showed "Show dismissed issues (1)", and Save turned on. The Save wrote one row with `table_name` = `sys_ux_macroponent`, `target_id` = the page macroponent and this `dismiss_targets`:

```json
{"039259554373311026f1f7bb68b8f2c7":[{"image_1":{"queryId":"","dismissTimestamp":"2026-11-29T00:35:13.692Z","dismissedBy":"<sys_user sys_id>"}}]}
```

The key is the sys_id of the `sys_ux_diagnostic_rule` row "image alt text empty". The row went into the update set. The same Save also saved the page macroponent and the screen (`sys_mod_count` + 1), with no content change. The check itself writes nothing; only a dismissal writes a row.

**Scan all issues (test UIBS-20).** [TEST] On the experience overview, **Scan all issues** sends one `POST /api/now/v1/batch`. The block "Find and fix issues" then reads "Errors: 1 / Warnings: 1" with a link **See more**. The button does not open another page. **See more** opens the builder route `/now/builder/ui/experience-assistant/<sys_ux_page_registry sys_id>`. That page is named "Find and fix issues". It has filters, a tick box "Show dismissed issues", a search box and a table with the columns Issue, Page/variant, Type, How to fix, Reference item, Category and Breakpoint. The name "Builder Assistant" is not on the screens of 30.1.12.

The scan and the editor panel did not agree in this test. The scan left out the Performance warning of a data resource. It listed the alt text warning that the editor had dismissed one minute before, and its own counter of dismissed issues was 0. Which rule rows the scan runs was not read. [UNSURE]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_diagnostic_rule_dismiss.table_name` | table_name, mandatory | `sys_ux_macroponent` on all 21 rows of the PDI. [PDI] |
| `sys_ux_diagnostic_rule_dismiss.target_id` | document_id, mandatory | The sys_id of the page. [GH] |
| `sys_ux_diagnostic_rule_dismiss.dismiss_targets` | json(8000) | One key per rule sys_id. See below. [GH] |

One exported app on GitLab holds this row. [GH]

```json
{
  "cfe61cc9a313121096a7a462a51e6120": [ { "presentational_list_1": {
        "queryId": "", "dismissTimestamp": "2025-12-03T16:02:44.913Z", "dismissedBy": "6816f79cc0a8016401c5a33be04be441" } } ],
  "945ff4359f3b1210763d485bf90a1ccb": [ { "record_list_footer_container_1": {
        "queryId": "now_default", "dismissTimestamp": "2025-12-03T16:02:45.743Z", "dismissedBy": "6816f79cc0a8016401c5a33be04be441" } } ]
}
```

- Each outer key is the sys_id of a rule. The repository does not hold the rule rows. [GH]
- Each inner key is the `elementId` of a node on the page. [GH]
- `queryId` names a breakpoint. `now_default` is the default. Section 16.17.1 explains breakpoints. [GH]
- `dismissedBy` is a user sys_id. So the row carries a user id of the source instance. [GH]
- The row is an application file, so it travels with the app in an update set and in source control. [PDI] [GH]
- On the PDI, 20 of the 21 rows have `sys_created_by=admin`. They are in store app scopes such as `sn_cmdb_ws` (12 rows) and `sn_po` (6 rows). [PDI]
- So store apps ship their own dismissed warnings. [PDI]

A transpiler does not need to write this table. A page works without the row. [GH]
A comparison test should ignore it, because it records an author's click and not page content.
`sys_ux_diagnostic_rule_m2m_document` has the fields `diagnostic_rule`, `subscribed_table` and `subscribed_id`. It is empty on the PDI, so its use is not known. [PDI] [UNSURE]

### 16.14.2 Script techniques

Client script errors do not show in the live page. [VID OJ2_ee-Tk-w 5:45]
So developers add their own output.

| Technique | Code or step | Evidence |
|---|---|---|
| Log an event | A client script with `console.log(event)` or `console.log(JSON.stringify(event.payload))`, added as an extra handler. | [VID Pp3uUdTHtQ0 12:12] [VID 1XjtMwKFx6U 0:48] |
| Log the API | `console.log(api)` | [VID WZOMQ0tZxJ0 10:44] |
| Log state | `console.log(api.state)`. It prints a Proxy. Expand `[[Target]]`. The runtime code agrees: `api.state` is a `new Proxy(...)` around a plain copy of the state (read-only case UIBT-145, section 6.5.8). [PDI] A write to it only logs "Use setState for state updates. Operation was ignored." The console output was not looked at in this read. [UNSURE] | [VID 1XjtMwKFx6U 3:16] [PDI] |
| Show state on the page | A text component bound to `return JSON.stringify(api.state);` | [VID NjvDtO5U8X0 24:38] |
| Show data on the page | A text component bound to `JSON.stringify(api.data.<id>.output)` | [VID NjvDtO5U8X0 31:58] |
| Log data resource events | One named logging script per event: initiated, succeeded, failed. | [VID 1GkjLg4exsU 43:20] |
| Test the wiring | Map the event to an obvious handler for a moment. | [VID NjvDtO5U8X0 24:38] |
| Stop in the browser debugger | A `debugger;` statement in the script. | [VID Y8gfGxmj-zM 72:12] [VID q08xLu2z-Qc 17:22] |
| Catch errors | Wrap the script body in try and catch, and log the error. | [VID OJ2_ee-Tk-w 5:45] |
| Server side | `gs.info()` in a transform broker. The system log gives the line number. | [VID eOVuWMJaDrQ 29:30] |
| Declarative action | Tick "Confirmation required" to see that the action fires. | [VID ktoBZ_GBg3I 53:03] |
| CSS | In the browser tools, filter the Computed pane to find the winning CSS variable. | [VID V-wu7gaAzuc 49:38] |
| White page | When the console is empty, read `syslog` for the minute of the page load (see below). | [TEST] OPS-1 |
| Page that stays at "Loading..." | When the console is empty, turn on the hidden messages of the page runtime (see below). | [TEST AD2027] |

When the log script prints nothing, the wiring is wrong. [VID Pp3uUdTHtQ0 12:12]
A data resource set to "Only when invoked" has no entry in `api.data` before its first run. [VID hzLjmo577Ro 33:11]

Three more facts come from our own work on dev435256.

**Read the client code.** The client code of the page runtime, the app shell and UI Builder is stored on the instance. It is in `sys_ux_lib_asset.content`. [PDI] A read of this field shows what the browser code asks for and when it draws.

- Examples of asset names: `@devsnc/library-uxf/index`, `@servicenow/sn-builder-core/index`, `polaris-app-shell/index` and `@devsnc/sn-interaction-builder/index`. [PDI]
- The code is minified, but fixed ids, GraphQL queries and action names are readable. [PDI]
- A `contentLIKE` query over the whole table times out. Add a filter on the name first. [PDI]
- This method found why the UI interaction builder shows an empty canvas. The asset code asks for one fixed record, and the record is not on the instance (chapter 10, section 10.5.6). [PDI]
- Two script includes do not show their script, because `sys_script_include.sys_policy` is `protected`: `global.BuilderToolkitAPIGlobal` and `global.UXStarterExperiencePostOperation`. [PDI]

**Prove a refresh with a changing output.** Do not use the resource timing list of the browser to prove that a data resource ran. `performance.getEntriesByType('resource')` missed several data calls in test UIBT-111. [TEST] Use a data broker that returns a new value on each run, or wrap `window.fetch`. Several data calls of one click go out as one `POST /api/now/v1/batch`, not as `/api/now/uxf/databroker/exec`. [TEST]

**A client script has no `window`.** Tests UIBT-129 and UIBT-134 show it. Also, `api.data.<id>` cannot be listed: `Object.keys()` and `JSON.stringify()` return nothing for it. Read each value by its name, for example `api.data.<id>.output`. The values below the first level are plain objects. [TEST]

**A white page with an empty console can be a server error.** [TEST] Test OPS-1 had one property value with a wrong shape (section 16.17.1). The whole page stayed white, and the browser console was empty. The only trace was a `NullPointerException` with the name `UxValueTransformers` in `syslog`. This query finds it:

```text
messageLIKENullPointerException^sys_created_onRELATIVEGT@minute@ago@15
```

**A page that stays at "Loading..." with an empty console can have a browser error that is hidden.** [TEST AD2027] The header and the theme showed, and all requests gave 200. The library `library-uxf` writes its errors only when `window.nowUiFramework.loggingEnabled` is `true` at the moment when `uxf-bundle` starts. A later change does nothing. [PDI] This script opens the page in a frame with the messages on. Run it in the browser console of another page of the same instance. Use it for a search only, never in a page:

```js
const f = document.createElement('iframe'); document.body.append(f); f.src = '/x/<company>/<path>/<route>';
const t = setInterval(() => { const w = f.contentWindow; if (w.__seen || !w.location.href.includes('/x/')) return; w.__seen = 1;
    let v = w.nowUiFramework || {}; v.loggingEnabled = true;
    w.Object.defineProperty(w, 'nowUiFramework', { configurable: true, get: () => v, set: (x) => { v = x; v.loggingEnabled = true; } }); }, 1);
```

It showed `Fragment generator failed for <page>: RangeError: Maximum call stack size exceeded`. The cause was a component with the `elementId` `root` (chapter 4, section 4.4.3).

**Load a page again before you call it broken.** [TEST] On 2026-12-24 several testers used one browser session and one instance. Pages and the editor then failed at the first load and were right at the next one or two, with no change in between:

- A page stayed white for 10 seconds, and its editor for 16 (test PV110-T1).
- The editor showed the right content tree while the canvas went on loading for more than 30 seconds. Calls to `buildertoolkit` `component/presets` and `controller/presets` answered HTTP 202, and `uxf-bundle` wrote `TypeError: Cannot read properties of undefined (reading 'some')` (test PV110-T6). Seen once.
- The editor stayed at "Loading...", with console errors such as `Failed to load: sn-ui-generation/index` (test PV110-T10).
- One load wrote an uncaught exception from `ui-core-bundle` (`connect`, `handshake`), and the page was right (test PV110-T1).

A busy instance can answer HTTP 202 with an empty body, because the request waits in a queue. The page then stays white or at "Loading...". The `responseStatus` of the navigation entry in the browser shows the 202 (test PV110-T8). The cause of the other cases is not proved. [UNSURE]

Name your own app or table in each `syslog` check. In test PV110-T13 a check for "Duplicate entry" found a row of another app that ran at the same time. [TEST]

**An old value in a log is not always a fault.** `api.state` in a timer callback showed the value from before the write in 720 of 720 cases (test OPS-1). [TEST] Log from inside a callback of `api.setState` to see the current value (chapter 6, section 6.5.2).

**Set the console to show warnings.** A failed chart logs a warning and no error (section 16.11.6). [TEST]

### 16.14.3 Debugging preferences

The docs list four preferences at User Menu > Preferences > Debugging. The page needs the `admin` role. [DOC]

| Preference | Note |
|---|---|
| **Script Debugger** | [DOC] |
| **UX Source Maps** | Turn it off when not debugging. It "can cause performance degradation". [DOC] |
| **Automated Test Framework Page Inspector** | See 16.13.5. [DOC] |
| **Seismic Developer Tool** | A link to the Chrome extension. [DOC] On dev435256 the label reads "Next Experience Developer Tools". [PDI] |

Two system properties belong to the last preference. [PDI]

| Property | Value on the PDI | Note |
|---|---|---|
| `glide.ui.next_experience.seismic_developer_tool_user_pref_enabled` | `true` | Set it to `false` to hide the preference. [DOC] [PDI] |
| `glide.ui.next_experience.seismic_developer_tool_chrome_webstore_url` | A Chrome Web Store URL for "next-experience-developer" | [PDI] |

### 16.14.4 Next Experience Developer Tools

Next Experience Developer Tools is a Chrome extension from ServiceNow. [VID Mqgvbx2D9c4 0:51]
The docs call it "Seismic Dev Tools (SDT)". [DOC]
ServiceNow launched it in August 2023. [VID eB1Kr7kp1_4 23:56]
Speakers say it works on Utah and later. [VID LQ55UUudd24 6:35] [VID PdfKkQXckoU 26:29]
It works in Chrome only. [VID rYC-uvFaa_8 50:41]
It is active only on Next Experience pages. [VID eB1Kr7kp1_4 23:56]
It exists because the framework uses the shadow DOM, which hides components from normal browser tools. [VID eB1Kr7kp1_4 23:56]
A user should check that the publisher is ServiceNow. [VID Mqgvbx2D9c4 0:51]
It has no family-release dependency. [VID 06CGO3sGKBI 5:10]

It adds two tabs to the browser developer tools: **Next UI Inspector** and **Next UI Profiler**. [VID LQ55UUudd24 6:35]
Reopen the developer tools when the tabs are missing. [VID LQ55UUudd24 6:35]

**Inspector tabs.** The tab names changed between versions. The table merges the reports.

| Inspector tab | What it shows | Evidence |
|---|---|---|
| Home | Total components, total events, and health indicator cards. | [VID n42MzQjMXF4 0:50] |
| Components | The component tree, an inspect arrow, search by name or id. | [VID n42MzQjMXF4 2:26] |
| Events (earlier "Actions") | Every event with its payload. Filters, search, Dispatch, replay. | [VID n42MzQjMXF4 4:52] [VID LQ55UUudd24 18:12] |
| Transactions | A client-side trace. | [VID LQ55UUudd24 22:14] |
| Logs | Framework logs with levels error, warn, info, debug and trace. Server logs for `admin`. | [VID LQ55UUudd24 24:44] [VID n42MzQjMXF4 6:28] |
| Traces | Front-end and back-end spans in a waterfall view. | [VID n42MzQjMXF4 8:54] |
| Service workers | Turn it on in the settings. | [VID s9lgAOYkCvg 24:40] |

**Health indicators on Home.** [VID n42MzQjMXF4 0:50] [VID 06CGO3sGKBI 5:10]

- Broken selectable properties
- Components with the same ID
- Component state getting too big
- Excessive DOM depth
- Undelivered events
- Events that took too long to process

**Components tab details.** A selected component has four detail tabs: **Properties**, **State**, **Action handlers** and **Actions**. [VID n42MzQjMXF4 2:26]
Properties show the resolved run-time values. [VID eB1Kr7kp1_4 23:56]
A developer can edit "selectable or computed" properties with a double click. [VID n42MzQjMXF4 2:26]
The tool checks the new value against the component schema and applies it to the running page. [VID 06CGO3sGKBI 5:10]
A developer can dispatch a new action. Component ID and action name are required. Payload, meta and "is action type" are optional. [VID n42MzQjMXF4 4:52]

**Events tab details.** Each row shows the action type, the component name and the dispatch time. [VID n42MzQjMXF4 4:52]
It also shows the duration of the action and of the action chain. The durations need Xanadu or later. [VID n42MzQjMXF4 4:52]
The sources disagree on payload editing.
A 2023 stream showed **Re-dispatch** with an edited payload. [VID LQ55UUudd24 26:23]
A 2024 stream says properties can be edited and payloads cannot. [VID BGqsCO4YC9M 35:42]

**Logs and Traces.** Server logs are the same as in the glide session debugger. They show timestamp, message and transaction ID. [VID n42MzQjMXF4 6:28]
Some client logs need Xanadu. [VID n42MzQjMXF4 6:28]
Back-end tracing is off by default. No tracing exists before Xanadu. [VID n42MzQjMXF4 8:54]
This Traces tab is the only script tracing tool that the notes show for UX pages.

**Other controls.** Pause communication with the page. Import and export data. Settings for service workers, compact UI, usage tracking and the default tab. [VID Mqgvbx2D9c4 2:29]

**Common uses.**

- Find an element ID. [VID gIePb4VuGaY 21:39]
- Read the real value of a property, for example an encoded query. [VID gIePb4VuGaY 21:39]
- Read `payload.value` of an event: open Inspector > Actions, go to the last page, set 100 per page, and interact. [VID BGqsCO4YC9M 30:49]

The tool does not flag a wrong JSON shape by itself. [VID 06CGO3sGKBI 33:25]

**Run-time deep link.** A right-click in a workspace gives **ServiceNow tools** > **Edit page** > **Open in UI Builder** or **Copy link to UI Builder**. [VID _-SpcwCjVpU 42:46]
It needs the extension and its setting "ServiceNow tools right-click menu". [VID _-SpcwCjVpU 49:14]
The setting is at DevTools > Next Experience Developer Tools > Settings > Inspector. [VID _-SpcwCjVpU 49:14]
It works for pages and page collections. [VID _-SpcwCjVpU 50:50]
The speakers place it in a Yokohama store release. [VID m8g-rq7ycQs 20:07]

**Compatibility by family.** The developer site has a compatibility matrix for the tool. [DOC] ([Next Experience Dev Tools Compatibility Matrix](https://developer.servicenow.com/dev.do#!/reference/next-experience/brazil/developer-tools/compatibility-matrix), read on 2026-11-28) It gives the oldest family for each feature.

| Feature | Oldest family | Note on the page |
|---|---|---|
| Inspector, Home page | Quebec | Some health indicators need Xanadu or later. |
| Inspector, Components | Quebec | |
| Inspector, Events | Quebec | The full event path needs Xanadu or later. |
| Inspector, Logs | Rome | Front-end logs work from Xanadu. |

The rest of the matrix (traces and the Profiler) is reported by a search summary: Traceability from Xanadu, Profiler from Rome. [UNSURE]

### 16.14.5 Community tools

- UI Builder Dock is a browser extension. It searches experiences, page collections and components, and shows the parts of a macroponent. [VID ML8okQ1a6EE 0:00]
- SN Utils is a browser extension. It can list metadata that was just created. [VID PSeTXiMq84c 2:26]
- "Show XML" on a page record shows the raw fields. [VID klm-HJr7KVE 21:10]

### 16.14.6 What the sources do not show

The official docs that we read do not mention a "UIB debugger", `sn_debug`, or a UX debug URL parameter. [DOC]
The video notes for this chapter do not mention them either.
The PDI has no `sys_properties` row whose name holds `uxf.debug` or `ux.debug`. [PDI]
So this monograph cannot confirm any `sn_debug` tool for UX pages. [UNSURE]

### 16.14.7 The runtime DOM chain and the controller elements (test UIBW-21)

Test UIBW-21 read the runtime DOM of two pages through all shadow roots. [TEST] It wrote nothing. A forum report describes a hidden element for each controller; the test confirms it with two additions. [COMM]

The chain from the body to a page, read on `/now/uibm-tw10/home`:

```text
macroponent-f519… (Unified Navigation shell) > sn-canvas-appshell-root > sn-canvas-appshell-layout
> sn-canvas-appshell-main > sn-canvas-experience-shell > macroponent-c276… (Workspace App Shell)
> sn-canvas-chrome-state > sn-canvas-root > sn-canvas-layout > sn-canvas-tabsdata > sn-canvas-main
> sn-canvas-screen > screen-action-transformer-<screen sys_id> > macroponent-<page sys_id>
```

On a page with two `CONTROLLER` entries in `data`, each controller is a child element of the page.

| Element | `component-id` | Size and display |
|---|---|---|
| `macroponent-67ee2538…` (record controller) | `<page id>-record` | 0 x 0, `display` inline, no inline style |
| `macroponent-1c65a308…` (list controller) | `<page id>-list_controller` | 0 x 0, `style="display: none"` |

So the `component-id` of a controller element ends with the `elementId` of its `data` entry. The sys_id in the tag is the macroponent of the controller. It is not the id in `data[].definition.id`. The list controller is `display: none`; the record controller is not, but it has no size. A `CLIENT_STATE` data entry of a shipped list page showed as the element `sn-list-navigation-client` with the same suffix rule. So the suffix rule holds for other data element kinds, but the tag is not always `macroponent-<n>`.

For debugging: search the DOM for `[component-id$='<elementId>']` to find the element of a data entry or of a node.

## 16.15 Performance

### 16.15.1 EAGER and EXPLICIT

Each data resource on a page has an evaluation mode.
The stored key is `readEvaluationMode` inside `sys_ux_macroponent.data`. [PDI]

| UI Builder label | Stored value | When it runs | Evidence |
|---|---|---|---|
| Immediately | `EAGER` | On page load, on refresh, and when a bound input changes. | [DOC] [VID 6hPuZMy-xJE 8:14] [VID EkVXnbJxhko 28:04] |
| Only when invoked | `EXPLICIT` | Only from a script or an event handler. | [DOC] [VID 7pirVxwtmEY 3:01] |

Counts: `EAGER` 125 and `EXPLICIT` 89 over 216 data elements sampled on the PDI. [PDI]
In the GitHub apps the counts are `EAGER` 77 and `EXPLICIT` 45. [GH]

Rules and advice:

- A data resource that changes server data cannot run immediately. "Only when invoked" is its only choice. [VID 7pirVxwtmEY 10:36] [VID _-g5xakHve4 7:21]
- The reason: a property change calls an eager resource again, and nobody wants that for a write. [VID h24e-6Db9Y8 22:04]
- An eager transform resource calls the server on every page load. [VID jsnnARE95Io 18:26]
- Too many eager resources hurt. [VID EkVXnbJxhko 28:04]
- One change to a client state parameter can run through six or seven data resources. [VID NjvDtO5U8X0 38:43]
- Do not update state on every keystroke. [VID 06CGO3sGKBI 9:10]
- A look-up whose input is empty at load should be "Only when invoked". [VID tbjxRXdhYmI 12:57]
- The docs list "Only when invoked" as a performance setting. [DOC]

A script runs an explicit resource with `api.data.<id>.execute({...})`. It reloads an eager resource with `api.data.<id>.refresh()`. [PDI]
Chapter 5 gives the full grammar.

### 16.15.2 Performance settings in UI Builder

The docs describe a modal at the menu icon > **Manage performance settings** > **Advanced performance settings**. [DOC]

![The modal "Advanced performance settings". Its tabs are Loading, Priority, and Cache and headers. The Priority tab is open.](../images/req-ch16-01.jpg)

| Setting | Where | What it does |
|---|---|---|
| **Progressive loading** or **Full page loading** | Main choice | Full page loading uses a **Page loader threshold duration**. [DOC] |
| **Make high priority** | **Priority** tab, per component | It raises the load priority of a component. [DOC] |
| **Activate data policy** | **Cache and headers** tab, per data resource | It turns on a cache rule for the data resource. [DOC] |

Test UIBS-19 found where UI Builder 30.1.12 stores each setting. [TEST] **Apply** keeps the dialog open ("Changes applied") and turns Save on. The table says what the builder writes. No runtime effect was measured.

| Setting | Stored in | Value written in the test |
|---|---|---|
| Full page loading, **Page loader threshold duration** (default 5 seconds), **Enable lazy loading** (default on) | one `sys_ux_screen_attrs` row for the variant, field `advanced_performance_settings` | `{"lazyLoading":{"enabled":false},"fullPageLoader":{"enabled":true,"timeout":7}}` |
| Progressive loading | the state with no `sys_ux_screen_attrs` row; a row with `fullPageLoader.enabled` false was not written in this test | |
| **Make high priority** on a component | node key `renderStrategy` in `sys_ux_macroponent.composition` | `"priority"` |
| **Activate data policy**, Policy (Cache or Network), TTL | `sys_ux_macroponent.data[].cachePolicy` | `{"active":true,"policy":"CACHE_ONLY","ttl":60}` |
| **+ Add header** (Name, Value) | `sys_ux_macroponent.data[].headers` | `{"X-UIBM-T2":{"type":"JSON_LITERAL","value":"one"}}` |

Two defects showed. [TEST] The same Save put the text `org.mozilla.javascript.NativeArray@5edfb346` into `sys_ux_screen_attrs.required_translations`. And an undo of the loading change, with a new Save, did not change the row (section 16.10.1). The row was the first row of `sys_ux_screen_attrs` on the instance. It is in the update set.

Other stored items may play a part at run time. These links are not confirmed. [UNSURE]

- `sys_ux_macroponent.data[].cachePolicy` holds a cache rule. One real value is `{"active": true, "policy": "CACHE_ONLY", "ttl": 300000}`. [PDI]
- The property `glide.uxf.lib.priority_rendering_enabled` is `true`. [PDI]
- Its description says that the system renders critical UI elements first and defers less important ones. [PDI]
- `sys_ux_macroponent_data_element_attribute.priority` is an integer with the default `100`. [PDI]

`sys_ux_macroponent_data_element_attribute` has the label "Macroponent Data Element Attribute". It extends `sys_metadata`. [PDI]

| Field | Type | Default |
|---|---|---|
| `sys_ux_macroponent_data_element_attribute.macroponent` | reference to `sys_ux_macroponent`, mandatory | |
| `sys_ux_macroponent_data_element_attribute.apply_to_macroponent` | boolean | `false` |
| `sys_ux_macroponent_data_element_attribute.data_element_id` | string | |
| `sys_ux_macroponent_data_element_attribute.priority` | integer | `100` |
| `sys_ux_macroponent_data_element_attribute.exclude_from_early_evaluation` | boolean | `false` |
| `sys_ux_macroponent_data_element_attribute.active` | boolean | `true` |

All rows of this table are from the dictionary of the instance. [PDI]

The table has one row on the PDI. [PDI]
Its `macroponent` is the Workspace App Shell, and its `data_element_id` is `uxr_app_shell_data_source_1`. [PDI]
Its `priority` is `100`, and its `exclude_from_early_evaluation` is `true`. [PDI]

`cachePolicy` is `null` on all 34 shared data entries that have the key. [SHARE]

### 16.15.3 Loading less content

The brief for this chapter names viewport lazy loading.
The notes show no stored field with that name. They show these related controls.

| Control | Effect | Evidence |
|---|---|---|
| **Defer modal content loading** on a modal | When enabled, the modal content does not load with the page. It loads when the modal opens. | [DOC] [VID ak2cGXClaJ0 36:57] |
| Conditional renderer | It loads only the active branch. **Hide component** loads everything. | [VID F_QjTIF3m-E 30:59] |
| A form on the page, not in a modal | "Probably makes it a little more performant." | [VID 0e8Xkr5okbM 22:49] |
| Lazy loading of filter elements | A "number of elements to load" setting, with 500 in the demo. | [VID 5KX_W8jMy2E 17:44] |
| `sys_ux_macroponent_data_element_attribute.exclude_from_early_evaluation` | One row on the PDI sets it to `true` for a data element of the Workspace App Shell. What "early evaluation" does is not confirmed. [UNSURE] | [PDI] |
| `sys_ux_app_config.prefetch_limits` | A JSON field. It is empty on Service Operations Workspace and in all shared files. Its schema is not known. [UNSURE] | [PDI] [SHARE] |
| `glide.uxr.prefetch.limit.default` and `glide.uxr.prefetch.limit.max` | System properties with the values `0` and `10`. See 16.15.5. | [PDI] |
| Service workers `polaris-sw-prefetch-iframe` and `polaris-sw-prefetch-form-gql` | Rows of `sys_ux_managed_service_worker`. See 16.11.4. | [PDI] |
| `sys_ux_lib_presource` | 33 rows. Each holds a GraphQL query that a component wants fetched early. | [PDI] |

A node in a shell can carry `isNonDestructive: true`. [PDI]
The key is `true` on eight nodes of the Workspace App Shell: four viewport nodes and four `MACROPONENT` nodes. [PDI]
The meaning of that key is not confirmed. [UNSURE]
A ServiceNow speaker lists "defer components outside the viewport" as a roadmap item, not as a shipped feature. [VID 06CGO3sGKBI 20:21]
In that sentence "viewport" means the visible part of the browser window.
The same roadmap list names three more items. [VID 06CGO3sGKBI 20:21]

- Page loads of three seconds or less.
- Cancel blocking transactions on navigation.
- Execution traces.

### 16.15.4 Lists, repeaters and live data

| Advice | Evidence |
|---|---|
| Set list rows per page low. | [VID rK7JuNJrLEw 25:27] |
| The List Controller has a **Record count limit**. | [DOC] |
| "Enable live list ... can slow list performance". | [DOC] |
| Live lists on big lists with many users can hurt. | [VID _-SpcwCjVpU 29:47] |
| Limit record watchers. A record watcher on a busy page is a risk. | [VID rK7JuNJrLEw 28:30] [VID XnWAgdbmD6U 32:52] |
| A repeater with about 680 items made the editor very slow. Limit rows on the server. | [VID 1GkjLg4exsU 34:15] |
| Transform scripts with nested GlideRecord loops are a risk. | [VID KhySvnQ0j28 3:25] |
| GraphQL reduces payload size and round trips. | [VID h81gYV03wCE 32:03] |
| A Transform scriptlet runs on the client and is fast. | [VID D_1qP3bbP34 55:41] |
| Fonts are parsed before the first render. | [VID 3KDrbJK25FA 39:31] |
| Prefer flat layouts over deep nesting. | [VID D_zDqGQEJLY 2:45] |
| State writes are fast. 600 of 600 writes from a script were on the screen within 50 ms. The median was 10 to 11 ms, the slowest 21 to 22 ms (test OPS-1). | [TEST] |
| A page can move all the time. 26 Stylized text layers with one state write every 50 ms ran at 120 frames a second. In a game of 9,681 frames, one took more than 50 ms (chapter 6, section 6.5.2). | [TEST PONDLIGHT] |
| A repeater of 99 cards from one state list: 18 ms from the press to the picture in the middle, 34 ms at most, when 2 entries change (chapter 7, section 7.11). | [TEST AD2027] |
| The whole view of a page can be one state value. 237 presses by a script: 17 ms in the middle, 29 ms or less for 95 of 100, 66 ms at most. Entries that did not change stayed the same objects. | [TEST AD2027] |
| User criteria audiences have a performance cost. | [VID sOQzachwvCc 16:15] |
| Home pages and reports are among the biggest causes of instance performance problems. | [VID UIpIx6n_uyg 31:39] |

The editor is "a lot heavier than the actual runtime". [VID cGrj_NuyAX0 11:54]
The Utah editor rendered only the first repeater item for speed. [VID cHo_uWPeoec 25:24]
Another speaker says this held until May 2024. [VID rK7JuNJrLEw 25:27]
Too many UI Builder tabs made a laptop slow. [VID ak2cGXClaJ0 33:34]
One speaker says Rome improved page rendering "especially for very complex pages". [VID mxQ0GZDhIWA 36:04]

### 16.15.5 Batching properties

These properties shape how the client calls the server. [PDI]

| Property | Value | Description on the record |
|---|---|---|
| `glide.uxf.lib.batchingOptions.useStreaming` | `true` | Turn on Batch REST Streaming |
| `glide.uxf.lib.batchingOptions.useDataBrokerSingleRequestStrategy` | `true` | Only use batch streaming when one or less data broker requests are in the batch |
| `glide.uxf.lib.priority_rendering_enabled` | `true` | priority-based rendering in the UX framework |
| `glide.uxf.nxui_engine_version` | `18` | Now Experience User Interface (NXUI) engine version |
| `glide.uxf.js_server.onDemand` | `false` | True to enable UXF onDemand Javascript evaluation, false to disable. |
| `glide.uxf.lib.ux.metrics.enabled` | `true` | Enable/Disable the usage and performance metrics processing. |
| `glide.uxf.lib.ux.metrics.level` | `4` | global metric level for uxf instrumentation for seismic metrics library (choices of 0,1,2,3,4,5) |
| `glide.uxf.lib.performance.monitoring.enabled` | `true` | Enable the Performance Monitoring sending from the client |
| `glide.uxf.lib.performance.monitoring.interval` | `15000` | The interval at which you would like to persist UXF interactions into the Client interactions table |
| `glide.ux.performance.monitoring.enabled` | `true` | Enable or disable performance monitoring |
| `glide.graphql.gliderecord.maxResults.limit` | No `sys_properties` row on the PDI. Broker text names it. | The upper limit for the `limit` input of "Look up multiple records". The default is 1000. |

The descriptions in the first ten rows are the text on the `sys_properties` records. [PDI]
The description of `glide.uxf.lib.performance.monitoring.interval` links that property to the table in 16.15.6. [PDI]
The notes do not give the unit of `15000`. [UNSURE]

`sys_ux_data_broker.batch_exclude` is `true` on 7 brokers. [PDI]
The name suggests that the client sends those brokers outside the batched request. This is not confirmed. [UNSURE]

More `glide.uxf.*`, `glide.uxr.*` and `glide.par.*` properties exist on the PDI. [PDI]
The descriptions are the text on the `sys_properties` records.

| Property | Value | Description on the record |
|---|---|---|
| `glide.uxf.lib.performance.monitoring.metric.level` | `4` | "global metric level for uxf performance instrumentation for seismic metrics library (choices of 1,2,3,4,5)" |
| `glide.uxf.lib.performance.monitoring.network.latency.cache.ttl` | `300000` | The time that a stored network latency value stays valid. The value `0` turns the ping requests off. |
| `glide.uxf.lib.ux.metrics.clear_interval` | `15000` | "ux-metrics property to configure the interval(milli seconds) in which generated marks should be cleared from browser memory." |
| `glide.uxr.prefetch.limit.default` | `0` | No description. |
| `glide.uxr.prefetch.limit.max` | `10` | No description. |
| `glide.uxf.lib.upgrade.australia_ready` | `true` | The text calls it a feature flag. It turns on form and list translators and a modeless dialog change "only after full DB upgrade". |
| `glide.uxf.lib._restricted_.ux_scripts.allow_compat_mode` | `false` | No description. |
| `glide.uxf.doc.ext.scripted.supported_scopes.sn_sow_itsm_common` | `sn_sow_itsm_common` | No description. The scope of the row is `sn_sow_itsm_common`. |
| `glide.par.export.use_uxf_renderer` | `true` | No description. |

All rows are from the PDI. [PDI]

- The two `glide.uxr.prefetch.limit.*` properties probably pair with `sys_ux_app_config.prefetch_limits`. The names are the only evidence. [UNSURE]
- `glide.uxf.lib.upgrade.australia_ready` shows that an upgrade can hold framework features back until the upgrade ends. This monograph states no release for it.
- The name `glide.uxf.doc.ext.scripted.supported_scopes.<scope>` suggests one property per scope. The PDI has one such row. Its use is not known. [UNSURE]
- The use of `allow_compat_mode` and of `glide.par.export.use_uxf_renderer` is not known. [UNSURE]

### 16.15.6 Client Interactions

The Client Interactions log records page loads in the UX framework. [DOC]
The menu path is **All > System Logs > Client Interactions**. The platform keeps the data up to seven days. [DOC]
The docs do not give the table name. A video names it `sys_client_interaction`. [DOC] [VID gvdBt-_rSbU 7:14]
The PDI has the table `sys_client_interaction` with the label "Client Interaction". It has no parent table. [PDI]
The log joins to `syslog_transaction` on `interaction_id`. [VID gvdBt-_rSbU 7:14]
A speaker dates the log to Xanadu. [VID sOQzachwvCc 22:42]
A Xanadu talk says the log records every page load in Unified Navigation and in workspaces. [VID s9lgAOYkCvg 18:10]
It lists UI time, URL, session ID, server calls and input events. [VID s9lgAOYkCvg 18:10]
A knowledge article, KB1640661, describes it. [VID gvdBt-_rSbU 7:14]

![The `sys_client_interaction` list with 27 rows. The columns include Application, UXF Screen Route, Type and Total UI Time.](../images/req-ch16-08.jpg)

The main fields: [PDI]

| Field | Label | Type | Note |
|---|---|---|---|
| `sys_client_interaction.type` | Type | string | `PAGE_LOAD`, `NAVIGATION` or `IN-PAGE`. [DOC] |
| `sys_client_interaction.name` | Name | string | |
| `sys_client_interaction.application` | Application | string | |
| `sys_client_interaction.application_id` | Application ID | string | |
| `sys_client_interaction.uxf_screen_route` | UXF Screen Route | string | |
| `sys_client_interaction.uxf_screen_fields` | UXF Screen Fields | json | |
| `sys_client_interaction.uxf_screen_params` | UXF Screen Params | json | |
| `sys_client_interaction.page_variant_sys_id` | Variant Id | string | The variant that the user got. |
| `sys_client_interaction.referrer` | Referrer | string | |
| `sys_client_interaction.session` | Session | string | |
| `sys_client_interaction.interaction_id` | Interaction ID | string | The join key to `syslog_transaction`. [VID gvdBt-_rSbU 7:14] |
| `sys_client_interaction.start_timestamp` | Client Timestamp | longint | The real start, as an epoch value. `sys_created_on` is written late. [VID gvdBt-_rSbU 7:14] |
| `sys_client_interaction.interruption` | Interruption | string | Visibility change, click, mouse over, key press or timeout. [VID gvdBt-_rSbU 7:14] |
| `sys_client_interaction.total_ui_time` | Total UI Time | decimal | See below. |
| `sys_client_interaction.fci_time` | First Component Interactable time | decimal | |
| `sys_client_interaction.time_to_interaction` | Time to Interaction | decimal | |
| `sys_client_interaction.page_load_time` | Page Load Time | decimal | |
| `sys_client_interaction.ui_time_before_load` | UI Time Before Load | decimal | |
| `sys_client_interaction.ui_time_after_load` | UI Time After Load | decimal | |
| `sys_client_interaction.network_latency` | Network Latency | decimal | |
| `sys_client_interaction.network_time` | Network Time | decimal | |
| `sys_client_interaction.total_network_time` | Total Network Time | decimal | |
| `sys_client_interaction.content_download_time` | Content Download Time | decimal | |
| `sys_client_interaction.content_download_size` | Content Download Size | decimal | |
| `sys_client_interaction.client_cache_hit_rate` | Client Cache Hit Rate | decimal | |
| `sys_client_interaction.total_response_time` | Total Response Time | decimal | |
| `sys_client_interaction.total_txp_time` | Total Transaction Processing Time | decimal | |
| `sys_client_interaction.total_sql_time` | Total SQL Time | decimal | |
| `sys_client_interaction.total_sql_count` | Total SQL Count | decimal | |
| `sys_client_interaction.total_business_rule_time` | Total Business Rule Time | decimal | |
| `sys_client_interaction.total_business_rule_count` | Total Business Rule Count | decimal | |
| `sys_client_interaction.total_session_wait_time` | Total Session Wait Time | decimal | |
| `sys_client_interaction.total_semaphore_wait_time` | Total Semaphore Wait Time | decimal | |
| `sys_client_interaction.client_scripts_time` | Client Scripts Time | decimal | |
| `sys_client_interaction.ui_policy_time` | UI Policy Time | decimal | |
| `sys_client_interaction.linked_txc_metrics` | Linked Transactions Client Metrics | json | Keyed by the first 12 characters of the transaction sys_id. [VID gvdBt-_rSbU 7:14] |
| `sys_client_interaction.data` | Data | json | |
| `sys_client_interaction.user_agent` | User Agent | string | |
| `sys_client_interaction.timezone` | Timezone | string | |
| `sys_client_interaction.screen_width`, `screen_height` | Screen Width, Screen Height | integer | |
| `sys_client_interaction.core_count` | Client CPU Core Count | integer | |
| `sys_client_interaction.cpu_benchmark` | CPU Benchmark | integer | |

The table also has fields that count UX framework work. [PDI]

| Field | Label | Type |
|---|---|---|
| `sys_client_interaction.uxf_page_processor_time` | UXF Page Processor Time | decimal |
| `sys_client_interaction.uxf_data_broker_total_time` | UXF Data Broker Total Time | decimal |
| `sys_client_interaction.uxf_data_broker_request_count` | UXF Data Broker Request Count | integer |
| `sys_client_interaction.uxf_data_broker_execution_count` | UXF Data Broker Execution Count | integer |
| `sys_client_interaction.uxf_pre_processed_data_broker_time` | UXF Pre Processed Data Broker Time | decimal |
| `sys_client_interaction.uxf_pre_processed_data_broker_count` | UXF Pre Processed Data Broker Count | integer |
| `sys_client_interaction.uxf_client_script_time` | UXF Client Script Time | decimal |
| `sys_client_interaction.uxf_client_script_count` | UXF Client Script Count | integer |
| `sys_client_interaction.uxf_viewport_script_condition_total_time` | UXF Viewport Script Condition Total Time | decimal |
| `sys_client_interaction.uxf_viewport_script_condition_count` | UXF Viewport Script Condition Count | integer |
| `sys_client_interaction.uxf_viewport_route_script_condition_total_time` | UXF Viewport Route Script Condition Total Time | decimal |
| `sys_client_interaction.uxf_viewport_route_script_condition_count` | UXF Viewport Route Script Condition Count | integer |
| `sys_client_interaction.uc_cache_hit`, `uc_cache_miss`, `uc_cache_stale`, `uc_cache_error` | UC Cache Hit, Miss, Stale, Error | integer |
| `sys_client_interaction.uc_cache_hit_rate` | UC Cache Hit Rate | decimal |
| `sys_client_interaction.uc_cache_build_time` | UC Cache Build Time | decimal |

These fields give a test a direct count of data broker calls and client scripts per page load. [PDI]
The notes do not explain "UC". It may relate to `sys_ux_unified_cache_version`. [UNSURE]

How to read the times. All times are in milliseconds. [VID gvdBt-_rSbU 7:14]

- **Total UI time** ends when the event queue and the network queue are quiet. It has a 30-second timeout. A chatty component makes it longer. [VID gvdBt-_rSbU 4:03]
- **FCI** means first component interactable. [VID gvdBt-_rSbU 4:03]
- **Client network time** is the request duration minus the server response time. The duration runs from `fetchStart` to `responseStart`. [VID gvdBt-_rSbU 4:03]
- Response time is wait time plus processing time. [VID gvdBt-_rSbU 4:03]
- A sum of `total_txp_time` misleads, because transactions run in parallel. [VID gvdBt-_rSbU 4:03]
- Filter on interruption = none for clean numbers. [VID gvdBt-_rSbU 4:03]

How to find the slow part. [VID gvdBt-_rSbU 16:14]

1. Sort the linked transactions by response time.
2. A high response time with a low processing time means waiting.
3. A small server time against a large FCI points to the client.
4. Then read the node logs.

The log leaves out "Idle transactions for interaction". These are the presence long-poll calls. [VID gvdBt-_rSbU 16:14]

### 16.15.7 The Profiler

The **Next UI Profiler** is the second tab of Next Experience Developer Tools. [VID LQ55UUudd24 22:14]

| Feature | Evidence |
|---|---|
| Record in place, or Reload to capture a page load. Recording can stop by itself. | [VID lEFDtAxnUQY 0:00] [VID eB1Kr7kp1_4 28:51] |
| A timeline with zoom and presets. | [VID lEFDtAxnUQY 0:00] |
| A flame graph. | [VID lEFDtAxnUQY 0:00] |
| A Summary chart of event types. | [VID lEFDtAxnUQY 0:00] [VID LQ55UUudd24 33:05] |
| An Events table, as **All** or **Component aggregate**. | [VID lEFDtAxnUQY 0:00] |
| Profile metadata and performance counters. "Capture all performance counters" adds an API timing histogram and DOM element counters. | [VID lEFDtAxnUQY 0:00] |
| Download a profile as a baseline. Import profiles from files. | [VID eB1Kr7kp1_4 28:51] [VID lEFDtAxnUQY 7:17] |
| Compare a baseline with a target, also across instances or releases. | [VID LQ55UUudd24 37:11] [VID 06CGO3sGKBI 16:18] |

In the compare view "a positive number indicates degraded performance". [VID lEFDtAxnUQY 7:17]
The direction of the subtraction is not confirmed. [UNSURE]
The browser reduces the precision of timestamps. A system property raises it, but the speaker does not name it. [UNSURE] [VID lEFDtAxnUQY 0:00]
In 2023 the trace was client side only. Data resources and server work were not in it yet. [VID LQ55UUudd24 39:36]
Speakers advise keeping a baseline after go-live. [VID sOQzachwvCc 22:42]

### 16.15.8 A client-side loop

A loop on the client has these signs. [VID g5T_0XJZo2U 2:48]

- No network requests.
- Constant high CPU for the tab in the Chrome Task Manager.
- Rising memory.
- Repeating spikes in a DevTools Performance profile.

The advice is to send the profile and the call stack to support, and to refresh the tab. [VID g5T_0XJZo2U 2:48]

### 16.15.9 User Experience Analytics

User Experience Analytics records usage of Next Experience apps. [VID LZAadFOPJyI 5:40]

| Fact | Evidence |
|---|---|
| It is on by default for Next Experience. The switch is at User Experience Analytics > Settings > Next Experience record > enabled. | [VID LZAadFOPJyI 5:40] |
| The product stores the data outside the instance. | [VID LZAadFOPJyI 14:25] |
| It tracks every Next Experience app and route. | [VID LZAadFOPJyI 14:25] |
| The performance traces are page load time, client time, network time and server time. | [VID LZAadFOPJyI 27:10] |
| It has no threshold alerts. Sessions end after 30 minutes idle. | [VID LZAadFOPJyI 45:15] |
| A UI Builder handler "Add event tracking" sends custom events with an event name and value. It works only in custom UI Builder apps. | [VID LZAadFOPJyI 45:55] |
| A developer can add User Experience Analytics hooks to a workspace in UI Builder. | [VID A1Cun1VSUAY 19:30] |
| The data arrives in batches, "maybe once or twice a day". | [UNSURE] [VID nJF6zyjL0M0 23:45] |
| Yokohama keeps 2 years of session data. | [VID _-SpcwCjVpU 38:04] |

The related tables are data tables. None extends `sys_metadata`. [PDI]
Only two hold rows on the PDI. [PDI]

| Table | Rows | Fields | Example |
|---|---|---|---|
| `sys_ux_metrics_app` | 7 | `app_name` (string 40, mandatory), `app_type` (string 40, mandatory), `channel` (choice: `web`, `NextExperience`, `CoreUI`; mandatory) | Next Experience Analytics / `now_experience_analytics` / `NextExperience` [PDI] |
| `sys_uxa_component_configs` | 29 | `component_id`, `source_type`, `channel`, `default_filters` (json), `additional_filters` (json) | `uxa-cross-app-funnels`, `appsee`, `All`, `["date_range","channel","application","user_type","country"]` [PDI] |
| `sys_uxa_event` | 0 | `application_id`, `event_id`, `display_name`, `description`, `page_id`, `fingerprint` (json), `fingerprint_id`, `properties`, `tagged_event_properties`, `type` (choice: `default`, `visually_tagged`, `oob_tagged`; default `tagged`) | [PDI] |
| `sys_uxa_funnel` | 0 | `name`, `description`, `app_sys_id`, `legacy_id`, `pinned`, `read_only`, `status`, `steps` (json) | [PDI] |
| `sys_uxa_cohort` | 0 | `name`, `description`, `app_sys_id`, `legacy_id`, `pinned`, `status`, `steps` (json), `type` (integer) | [PDI] |
| `sys_uxa_filters` | 0 | `filter_id`, `filter_type`, `label`, `params` (json), `source_type`, `static_items` (json), `custom_property` | [PDI] |
| `sys_uxa_screen_display_name` | 0 | `app_sys_id`, `name`, `display_name` | [PDI] |
| `sys_uxa_stats` | 0 | `key`, `node_id`, `value` | [PDI] |

The 7 `sys_ux_metrics_app` rows are: Flow Designer UI, Studio, ServiceNow Studio VSCode, ServiceNow IDE, Web Client, Next Experience Analytics and CoreUI Analytics. [PDI]
The property `sn_now_analytics.restricted.uxfweb` is empty. Its description is "Comma separated list of UX Application Id that are restricted for usage tracking". [PDI]
The property `glide.uxbuilder.tracking.enabled` is `true`. Its description calls it a safeguard for the loading of the web analytics library. [PDI]
Three `sys_ux_libuxf_endpoint` rows of the plugin "Usage Insights" name the analytics addresses. Section 16.2.6 lists two of them. [PDI]
None of these tables holds page content. The "Add event tracking" handler stores its event name in the page JSON. Chapter 6 covers handlers.
The handler is now in a stored page on the PDI (tests B1-07 and UIBT-144). [TEST] After a tracked event of test UIBT-144, `sys_uxa_event` still had 0 rows. [TEST]

## 16.16 Accessibility

### 16.16.1 Reflow

Reflow means that the page stacks its content at high zoom. [DOC]
The docs give the target: a stacked layout at 400% zoom, at 320 CSS pixels wide. [DOC]
Reflow needs the latest layout system. [DOC]

Three switches turn it off. [DOC]

| Level | Switch | Evidence |
|---|---|---|
| Instance | Property `glide.ux.autoreflow.disable` = `true`. It is `false` on the PDI. | [DOC] [PDI] |
| Experience | **Disable Auto Reflow** on `sys_ux_app_config`. The field is `sys_ux_app_config.disable_auto_reflow`. | [DOC] [PDI] |
| Page | **Disable Auto Reflow** on `sys_ux_screen`. The field is `sys_ux_screen.disable_auto_reflow`. | [DOC] [PDI] |

The dictionary also has `sys_ux_macroponent.disable_auto_reflow`. The docs do not name it. [PDI] It decides for the rows inside a modal: with `true` on the screen only, they became columns at 390 px, and with `true` here too they stayed rows (chapter 7, section 7.6.8). [TEST AD2027]
Values seen:

- `sys_ux_app_config.disable_auto_reflow` is `false` on Service Operations Workspace and on our test experience. [PDI] [TEST]
- The field exists in 3 of 9 shared app configs, the newer files, with the value `false`. [SHARE]
- `sys_ux_screen.disable_auto_reflow` is `true` on the page we made with "Build responsive". [TEST]

The release notes list the components that support reflow. We did not read that list. [DOC]

Two tables hold the reflow rules as records. [PDI]

| Table | Label | Rows on the PDI | Fields |
|---|---|---|---|
| `sys_ux_auto_reflow_engine` | UX Auto Reflow Engine | 1 | `name`, `active`, `default`, `description` [PDI] |
| `sys_ux_auto_reflow_rule` | UX Auto Reflow Rule | 18 | `name`, `type`, `component`, `max_width`, `css`, `property_values`, `reflow_engine`, `active`, `description` [PDI] |

Both tables extend `sys_metadata` and are in scope `global`. [PDI]
One rule gives one component new property values or CSS below the width in `max_width`. [PDI]
Chapter 7 gives the field tables and the 18 rules.
ServiceNow ships these rows. A transpiler does not write them.
The three switches above turn the rules off for an instance, an experience or a page. [DOC]

### 16.16.2 Other accessibility features

- Two event handlers manage focus: **Set focus on** and **Focus parent page**. [DOC]
- When a press hides its own button, the focus is lost. A script must set it again with `helpers.focus`. A mouse click on a clickable card does not give the card the focus (test OPS-1, chapter 6, section 6.11.8). [TEST] for the card and for `helpers.focus`
- A text that changes can carry `aria-live`: `configAria` = `{"aria-live":"polite"}` on a Stylized text puts it on the tag. [TEST PONDLIGHT] Nobody listened with a screen reader. [UNSURE]
- A media query for `prefers-reduced-motion` can stand in the `css` of a Stylized text (chapter 7, section 7.4.2). It was not tried with the setting on. [UNSURE]
- When a modal opens by a press, its close button can show its hint. The first Escape then closes only the hint. [TEST AD2027]
- Theme Builder has an Accessibility inspector. Its color picker has **Hide inaccessible choices**. [DOC]
- Builder Assistant lists accessibility issues per variant. [VID 5c1Jn3ZhxgI 3:24]
- The shell page settings in `sys_ux_screen.macroponent_config` include `headerLevel` and `headingOnlyVisibleToScreenReaders`. [TEST]
- The property `glide.ui.focus_first_element` is `true` on the PDI. Its description is "On form load, focus on first writable element." [DOC] [PDI]

User preferences at User Menu > Preferences > Accessibility: [DOC]

- Date and time format hints
- Patterns in charts
- Keyboard shortcuts
- Show all buttons without hover
- Data table for charts
- Reduce motion
- Accessibility in classic
- Voice input
- Do not auto-dismiss page alerts
- Auto focus on page alerts

Chapter 11, section 11.16, covers the keyboard shortcut tables. A page can have shortcuts of its own (test OPS-1, section 11.16.7). [TEST]

## 16.17 Responsive design and mobile

### 16.17.1 Form factors and breakpoints

| Form factor | Width | Evidence |
|---|---|---|
| Desktop | 1281 px and up | [DOC] |
| Tablet | 1280 px and smaller | [DOC] |
| Mobile | 500 px and smaller | [DOC] |

The breakpoint menu of the editor in UI Builder 30.1.12 shows the same widths. [TEST] Test UIBT-42 read these entries on a page with one custom form factor.

| Menu entry | Meaning |
|---|---|
| Default (Primary) 1281px and up | Desktop |
| Medium (1280px) | Tablet |
| Custom (640px) | The custom form factor `custom_ff_1` of the test page |
| Small (500px) | Mobile |

The test page switched its layout and one property value at 640 px. [TEST]

- A developer can "add up to three additional breakpoints". [DOC]
- A custom breakpoint applies at its width and below. [DOC]
- The default form factors cannot be edited. [DOC]
- Changes go down to smaller form factors. They never go up. [DOC]
- The layout system uses Flexbox and CSS Grid. [DOC]

One exported app on GitLab shows where UI Builder stores custom breakpoints. [GH]
The field is `sys_ux_macroponent.form_factors`. It is a JSON field with the default `{}`. [PDI]
The exported page holds this value. [GH]

```json
{
    "custom_ff_1": { "max-width": 640, "reference": "macroponent" },
    "custom_ff_2": { "max-width": 320, "reference": "macroponent" }
}
```

- Each key is a `queryId`. The same id appears in `layout.queries[]` of the same record. [GH]
- A component property can hold one value per breakpoint. The value type is `CLIENT_RESPONSIVE_QUERY`. [GH] The keys `default` and `queries` must be inside `value`:

```json
{"type": "CLIENT_RESPONSIVE_QUERY",
 "value": {"default": {"type": "JSON_LITERAL", "value": "md"},
           "queries": [{"queryId": "custom_ff_1", "value": {"type": "JSON_LITERAL", "value": "sm"}}]}}
```

- Without the key `value` the whole page is white, and the console is empty (test OPS-1, section 16.14.2). [TEST] After the change to this shape a value for 390 px worked. [TEST] On the instance 273 of 274 such values have `type` and `value`. [PDI]
- A client script for a property has a name of the form `<elementId>/<queryId>/<property>`. The default `queryId` is `now_default`. [GH]
- `"reference": "macroponent"` measures the width of the page element. `"reference": "page"` measures the browser window. Test UIBT-118 proved both: with a window of 1198 px and a page element of 600 px, the `macroponent` entry switched and the `page` entry did not. [TEST]
- An entry with no `reference` never matches. [TEST]
- `max-width` is the only condition that worked. An entry with `min-width` 1000 never matched. Other keys were not tried. [UNSURE]

Test UIBT-118 also measured the two standard queries, with `form_factors` = `{}`. [TEST]

| Query id | Matches at | Switch seen between |
|---|---|---|
| `now_medium` | 1280 px and below | 1280 and 1281 px |
| `now_small` | 500 px and below | 500 and 501 px |

- When both match, `now_small` wins. [TEST]
- With the auto reflow flags `false` and no `queries` in the layout, flex rows become columns at 640 px and below. With the flags `true` the rows stay rows. The test did not split the three flags: the page field, the screen field and the node layout key. [TEST] Test AD2027 split the first two (section 16.16.1). [TEST AD2027] The node layout key alone is not tested. [UNSURE]
- A binding inside a `CLIENT_RESPONSIVE_QUERY` works. A `CLIENT_TRANSFORM` with a `STATE_BINDING` worked as the default value and as a query value. [TEST]

Chapters 4 and 7 describe the layout JSON.
The same exported pages have `sys_ux_macroponent.disable_auto_reflow` = `false`. [GH]

The compiled release list in 16.10.1 places responsive authoring in Xanadu.
It places the responsive question in the page wizard in Yokohama.
It works only for new pages made from scratch. [VID 1Hcr4odti6A 6:42]
Speakers say UI Builder experiences are not responsive by default. [VID svsT5rco43Q 12:59]
Component styles cannot hold media queries. [VID V-wu7gaAzuc 57:00]
A breakpoint override mark vanished when the same value was set on desktop. It is not known whether that is intended. [UNSURE] [VID X4SZxJBa-0w 13:28]
Multi-monitor layouts are not well supported. [VID DRFW2SRc2c8 34:20]

### 16.17.2 Browser and mobile support

| Item | Support | Evidence |
|---|---|---|
| Chrome, Firefox, Firefox ESR, Edge Chromium | Latest release and two before it | [DOC] |
| Safari | 18.2 and up | [DOC] |
| Internet Explorer | Not supported | [DOC] |
| Next Experience and Workspace on a tablet browser | "Tablet Mobile: Not supported" | [DOC] |
| Next Experience and Workspace on a phone browser | "Phone Mobile: Not supported" | [DOC] |
| Service Portal | Latest iOS Safari and Android Chrome | [DOC] |
| Theme Builder themes | They also cover native mobile through Mobile App Builder. Mobile takes one published theme. | [DOC] |

A browser zoom above 125% makes UI Builder itself hard to use. [VID NxDBVxHlNJU 27:35]

## 16.18 Limits and hard rules

### 16.18.1 From the official docs

| Limit or rule | Source page |
|---|---|
| Up to 7 pages in workspace side navigation | workspace-side-navigation-settings [DOC] |
| Undo covers the previous 20 actions. It does not cover the data shelf. | work-pages [DOC] |
| Up to 3 custom breakpoints. Default form factors cannot be edited. | responsive-authoring-create-breakpoint [DOC] |
| One modal at a time per page with `helpers.modal.open` | helpersAPI [DOC] |
| One sub route per viewport modal | add-viewport-modal [DOC] |
| The same controller cannot be used twice on a page. | controllers [DOC] |
| Exactly one form controller is mapped to the app shell. | add-forms-to-ui-builder-pages [DOC] |
| "Only one GlideForm is supported per page" | data-resources [DOC] |
| Sub-pages do not inherit controllers and cannot use presets. | presets [DOC] |
| Page collection pages cannot see parent URL parameters or data resources. No templates inside. | create-page-collection [DOC] |
| `api.emit` of an event that the page definition does not declare is ignored. | apiAPI [DOC] |
| Scripted property values: not async, no calls with side effects. | apiAPI [DOC] |
| `helpers` is available only in page scripts. | helpersAPI [DOC] |
| Page scope cannot change after creation. | security-roles [DOC] |
| One developer per variant at a time. | work-pages [DOC] |
| At most 3 field decorators on one field. Single-line string fields only. | create-a-new-field-decorator-action [DOC] |
| Up to 10 custom font families in a theme. | working-with-global-styles [DOC] |
| Mobile takes one published theme. | tb-apply-theme [DOC] |
| The platform keeps Client Interactions data up to 7 days. | measuring-performance-next-experience [DOC] |
| `asyncThreshold` default is 100 records. | set-up-asychronous-record-addition-declarative-actions [DOC] |
| Session timeout values over 1440 minutes count as one day. | apiAPI [DOC] |
| UI Builder cannot build base system service portals. | ui-builder-overview [DOC] |
| Pre-Quebec row and column pages cannot be upgraded. They must be rebuilt. | responsive design pages [DOC] |
| No domain override in Global for an item in a sub domain. | uib-domain-sep [DOC] |

### 16.18.2 From the instance and the tests

| Limit or rule | Evidence |
|---|---|
| A scope string has at most 18 characters. | [PDI] [VID aq5Ww9NPXEc 34:32] |
| `sys_update_name` is `<table>_<sys_id>` with no scope prefix. | [PDI] [TEST] |
| An `x_` scoped experience is served at `/x/<vendor code>/<path>`. `/now/<path>` gives "The page you are looking for could not be found." | [TEST] |
| A Global experience, and a named app in global scope, is served at `/now/<path>`. | [TEST] |
| Two apps of one vendor share one URL name space, because only the vendor code is in the URL. | [TEST] |
| A route ACL is named `now.<path>.*` in Global and `x.<vendor code>.<path>.*` in a scoped app. One shared file with the scope `x_snc_agentpad` does not fit. Chapter 18, section 18.7.8, gives the full rule. | [TEST] [SHARE] [GH] |
| `now-cli deploy --force` deletes `sys_ux_macroponent` rows of the scope that are not in the build. A test with version 30.2.0 proved it. | [NPM] [TEST] |
| A scope name for a component project has at most 18 characters. The CLI cuts a longer name to 18. | [NPM] |
| Update sets do not record 12 UX data tables. | [PDI] |
| A Fluent install fills neither `sys_ux_page_property.unique_name` nor `sys_ux_data_broker_transform.api_name`. It runs no business rule that we tested, and it applies dictionary defaults (test UIBT-226). | [TEST] |
| An update set commit fills neither of these two fields. | [TEST] |
| A Table API insert fills `sys_ux_page_property.unique_name` (test UIBT-50). | [TEST] |
| A Table API `POST` with a `sys_id` that exists gives HTTP 403 "Operation Failed". A `PATCH` on the row works (test UIBT-00e). | [TEST] |
| A Table API insert or update stores the JSON fields of `sys_ux_macroponent` again with sorted keys and an indent of four. The content stays the same. | [TEST] |
| The Table API refuses an insert of `sys_security_acl` for `admin` with no elevated role. An update set commit writes the row (test UIBT-23-XML). | [TEST] |
| A second import of a changed row needs the earlier `update_guid` in `update_guid_history` (16.4.10). | [TEST] |
| `sys_store_app.update_available` can stay `true` after a Store update (16.9.7). | [PDI] |
| An update set preview and commit do not check `payload_hash`, row order or the JSON in `sys_ux_macroponent.composition`. | [TEST] |
| A page whose `layout` has no `version` key is blank at runtime. | [TEST] |
| A page with a `CLIENT_RESPONSIVE_QUERY` that has no `value` key is blank at runtime, with an empty console (test OPS-1, 16.17.1). | [TEST] |
| `sys_ux_client_script_include.script` has a maximum length of 8,000 in the dictionary, but a script of 151,663 characters was stored whole and runs. | [TEST AD2027] |
| A browser gives one site 5 MB of `localStorage`. The menu copies of the shell can fill it (16.11.6). | [TEST] |
| Opening an experience in UI Builder can create `chrome_header` and `chrome_footer` rows in the selected application. Opening a generated experience that holds both rows wrote nothing. | [TEST] |
| `sys_policy` is a free string. Dirty values exist. | [PDI] |
| "Look up multiple records" has a default `limit` of 1000, capped by `glide.graphql.gliderecord.maxResults.limit`. | [PDI] |
| `sys_package` and `sys_store_app` cannot be read through the Table API on the PDI (HTTP 403). `now-sdk query` gets 403 for `sys_store_app` and `sys_plugins` too (test PV110-T10). | [PDI] [TEST] |

### 16.18.3 Limits stated by speakers

| Limit | Evidence |
|---|---|
| No pixel-perfect design. | [VID m8g-rq7ycQs 14:31] [VID svsT5rco43Q 12:59] |
| No CSS libraries. Bootstrap is not supported. | [VID 3KDrbJK25FA 53:00] [VID -jd7_dDKKxU 7:44] |
| The portal shell header cannot be removed. | [VID V-wu7gaAzuc 129:44] |
| One theme per experience per user. | [VID 42ZmioVMfzA 10:35] |
| Service Catalog support is very limited. Portal experiences do not support catalog items. | [VID svsT5rco43Q 12:59] [VID UIpIx6n_uyg 12:11] |
| Public pages are hard. | [VID svsT5rco43Q 41:27] |
| Web sockets were not on the roadmap in 2022. | [VID svsT5rco43Q 41:27] |
| Old reports cannot be placed on pages. | [VID -jd7_dDKKxU 7:44] |
| No drag and drop inside modals. | [VID 1Hcr4odti6A 35:08] |
| No copy and paste, and no copy between pages. No handler reorder. | [VID cGrj_NuyAX0 17:39] |
| No remove for viewport tabs. | Chapter 7 |
| No deep link from a page to a related-list tab of another record. | [VID NVLiXXY1BDc 38:00] |
| No XML export or reuse of filter and visualization objects (2021). | [VID 5KX_W8jMy2E 54:14] |
| Kanban exposes four or five events against 31 action assignments. | [VID klm-HJr7KVE 32:06] |
| The content tree panel cannot be widened (Tokyo). | [VID NjvDtO5U8X0 9:34] |
| Generative AI features do not run on a PDI. | [VID ATFPf9Kpej4 10:34] |

Speakers advise Service Portal for pixel-perfect or truly responsive design, Service Catalog, public pages and enterprise portals. [VID 42ZmioVMfzA 7:42] [VID eOVuWMJaDrQ 20:53]
They advise UI Builder for fulfiller work and small information portals. [VID 42ZmioVMfzA 12:05]

## 16.19 Known bugs and unstable behaviour

Each item is a report from one source at one time. A later release may have fixed it.
The list is useful for tests: each item is a place where a round trip can fail.

### 16.19.1 Values lost on save

| Report | Evidence |
|---|---|
| The payload field value on a child's dispatched-event handler vanished after save, twice. | [VID PwZLd2phUZQ 46:37] |
| After a handler condition was added, two handlers lost their field and value parameters. | [VID WsJ4SX35LPA 20:18] |
| Link to destination saved with an empty destination. | [VID ktoBZ_GBg3I 50:33] |
| A client state parameter was lost without a save. | [VID ktoBZ_GBg3I 60:48] |
| A modal rename was not saved. | [VID 3LUiJsKmdd0 7:04] |
| Declarative action Group and Active values were lost on save. | [VID Y8gfGxmj-zM 180:03] |
| After "Insert and Stay" the new name was sometimes not saved. | [VID T4s4rCz5iVw 12:15] |
| Retargeting a UX Add-on Event Mapping deleted it. | [VID ktoBZ_GBg3I 28:57] |
| The Parent macroponent reference needed setting twice. | [VID M7AHY6ZNamk 3:14] |
| Kanban declarative action event mapping fields show blank after save. | [VID lM-swfp8pN8 19:13] |
| `chrome_toolbar` was written with Type `string`. UI Builder 30.1.12 writes `json` (test B1-16). | [TEST] B1-16 [VID z27BOcWKqQM 6:31] |
| Quebec: the list columns override could not be undone. Unsaved list column configuration was lost. | [VID Akpc0xarW6s 64:18] |
| Unsaved handlers were lost. | [VID ldZicE9rfmg 58:21] |

### 16.19.2 Editor problems

| Report | Evidence |
|---|---|
| The editor went blank. A GraphQL data resource "broke" on each editor reload while run time was fine. The fix was to delete and add the data resource again. | [VID 1GkjLg4exsU 38:25] [VID eOVuWMJaDrQ 23:47] |
| Bound values in the visualization configuration panel often fail to show. Refresh. | [VID NjvDtO5U8X0 2:52] |
| The binding picker needs a first save. | [VID U0ypBJ72syQ 32:22] |
| The preview is sometimes blank until refresh. | [VID U0ypBJ72syQ 34:49] |
| Component search misses items. Toolbox search failed. | [VID U0ypBJ72syQ 35:36] [VID tIzhbxppOFU 24:12] |
| After Apply, a background image vanished until Save. | [VID 8N9ciNzzrwc 8:57] |
| After page creation UI Builder does not place the developer in the page. | [VID PdfKkQXckoU 48:30] |
| Column drag handles did not respond. | [VID 6MbgVMrB8vo 47:47] |
| UI Builder showed a load error for a custom component that rendered at run time. | [VID 6MbgVMrB8vo 47:47] |
| Vancouver: after typing a binding in one property, the next property could not be clicked. | [VID kiT_9OGvX5A 13:15] |
| The script editor cursor jumps. Autocomplete is weak in scripted properties. | [VID cGrj_NuyAX0 17:39] |
| A handler script cannot be edited in place. | [VID Y8gfGxmj-zM 257:26] |
| The client script name field lags. | [VID OJ2_ee-Tk-w 5:45] |
| "Edit content" warns about unsaved changes every time. | [VID lOoVB0NFNCc 3:36] |
| The Select "List items" row editor could not be used. JSON mode works. | [VID xKH5Yn9BLio 14:03] |
| The binding "copy" pill button failed in a demo. | [VID rK7JuNJrLEw 44:12] |
| A route with a parent composition element ID vanishes from the page list (Utah). | [VID E9FhNpk0Mwk 9:51] |
| Template-based variant creation gave an error once. | [VID VEwmfs3HHwI 44:57] |
| UI Builder crashed while a developer added an Input. It hung while a data source was added in the Arc browser. | [VID BbkUbv8BfAI 19:26] |
| Creating a client state parameter failed once and lost unsaved work. | [VID 2EV9klT590g 19:26] |
| Duplicating a variant and saving take several seconds. Clicks in that time raise errors. | [VID cHo_uWPeoec 34:37] |
| The table picker may spin until save and reload. | [VID TjUgm8Pu7F4 1:40] |
| A button label kept reverting, because of the cache. | [VID NxDBVxHlNJU 27:35] |
| The editor is slow on template pages and in Experience settings. | [VID HR32lso2q1Y 2:58] |
| In the data resource event panel, scroll down to reach the apply button. | [VID PwZLd2phUZQ 57:00] |
| Tokyo early build: controller results did not render until change, save and refresh. Tabs rendered only at the top of the page. | [VID 42ZmioVMfzA 35:50] |
| Quebec: some configuration controls were slow. | [VID Akpc0xarW6s 55:07] |
| Theme Builder "Style subcomponents" showed a loading problem. | [VID mufYgqCsikg 4:56] |
| A bug hid the Active checkbox on the Unified Navigation menu form. | [VID UdicyG8LdyY 33:20] |
| After an upgrade to Xanadu Patch 1, UI Builder opened but no workspace opened in it. The fix with support was a repair of the package `@devsnc/uibtk-api`. | [COMM] (section 16.9.11, point 10) |
| After an upgrade to Zurich, the editor showed the error about a `sys_ux_event` record that "no longer exists", for a row that exists. No fix is known. | [COMM] (section 16.9.11, point 10; chapter 4, section 4.17, rule 43) |
| After a Store update of UI Builder in March 2025, every experience showed "No URL and/or Screen". No fix is known. | [COMM] (section 16.9.11, point 10) |
| A new data resource on a shipped variant was gone after a refresh (Zurich). | [COMM] (section 16.8.3) |
| An emoji in a Stylized text value made the page load blank in the editor. The run-time page was fine. Test UIBW-09 did not reproduce it on UI Builder 30.1.12 for a Table API write: editor and runtime showed the emoji. No Save in UI Builder was made. The report may be out of date. | [COMM] [TEST] UIBW-09 (chapter 7, section 7.4.2) |
| A route edit to `modalContainerViewport` hid the page in the UI Builder page list (Vancouver, Washington DC). | [COMM] (chapter 3, section 3.8) |

### 16.19.3 Run-time problems

| Report | Evidence |
|---|---|
| A simple list refreshed only on the second refresh request. | [VID bv0gbgIizDc 31:42] |
| Stale client state after a save carried over into the next record. | [VID bv0gbgIizDc 33:20] |
| A chart shows only its title, because the `localStorage` of the browser is full (tests OPS-1 and PV110-T13, section 16.11.6). | [TEST] |
| A modal opens twice, one window over the other, when a script opens a window that is open already (test OPS-1; chapter 6, section 6.6.2). | [TEST] |
| A viewport says "No content available." when its sub-page has a second `sys_ux_screen` row with another parent, or when a modal opens it with a direct `MODAL_SELECTED` target (test OPS-1; chapter 6, sections 6.11.4 and 6.11.7). | [TEST] |
| The unsaved mark of a tab stays after a save, when another component than the first one clears it (test OPS-1; chapter 6, section 6.11.9). | [TEST] |
| A page showed the wrong part for a moment, before its first data arrived. The game now starts with the state value "unknown", shows a loader and has a time limit (test OPS-1). | [TEST] |
| The side menu of the shell draws a moment after the page and moves the page by 46 px (test OPS-1). | [TEST] |
| A page stays at "Loading..." with an empty console, because a component has the `elementId` `root` (chapter 4, section 4.4.3). | [TEST AD2027] |
| An icon name that does not exist draws nothing. The console has `TypeError: Cannot read properties of undefined (reading 'default')` from `nds-bundle` (chapter 7, section 7.4.6). | [TEST AD2027] |
| The first change of page after a fresh load writes `Request failed with status code 500` in the console, from a POST to `/api/now/uxf/page/hydrate`. The new page loads its data all the same. Stock experiences give the same 500 (chapter 2, section 2.19). | [TEST AD2027] |
| A portal page of a browser whose sign-in has ended shows one red line, "403: You do not have permissions to access this page.", and no sign-in page (chapter 15, section 15.10.2). Seen in one browser. | [TEST AD2027] |
| A new picture under an old theme asset does not show (chapter 11, section 11.13.7). | [TEST AD2027] |
| A text in a Custom modal keeps an old value when one script closes the modal and changes the state. `preserveState` `true` in the request that opens it stops this (chapter 7, section 7.14.5). | [TEST] PV110-T13, second run; PV110-PROBE |
| Handlers on the data resource completed event did not fire reliably. `setState` from fetched data logged empty. | [VID PwZLd2phUZQ 51:00] |
| A loading indicator never cleared when "Operation succeeded" did not fire. | [VID _-g5xakHve4 21:03] |
| Link to destination in form mode dropped parameters. | [VID Y8gfGxmj-zM 42:00] |
| `g_form.setValue` from a declarative action gave no unsaved mark. | [VID ktoBZ_GBg3I 53:03] |
| Two Filter components with simple wiring apply only one filter. | [VID VEwmfs3HHwI 44:57] |
| A Filter Default value binding did not work. | [VID FQXrSCSOnLg 12:50] |
| A filter moved between tabs kept an old value. | [VID UbaWWaRoFz8 42:46] |
| The first open of a Form in a modal failed. | [VID tIzhbxppOFU 24:12] |
| Date time components did not render. | [VID cGrj_NuyAX0 17:39] |
| Calendar "Event moved" times land hours off, a time zone effect. | [VID X4SZxJBa-0w 13:28] |
| Calendar "Popover content state" is hidden when "Popover enabled" is data-bound. | [VID p6mWrFEmpC0 15:03] |
| Dropdown label auto-translation lower-cases "Updated". | [VID NxDBVxHlNJU 49:12] |
| A theme logo shows only when `sys_ux_page_registry.parent_app` is empty and the page is served alone. Tests UIBT-62 and UIBT-63 proved this rule on UI Builder 30.1.12 on dev435256. A cache flush does not change it. One video shows a logo that did not appear after a hard refresh, a private window and `cache.do`. That is an older observation, and the video names no cause. | [TEST] [VID 3KDrbJK25FA 22:44] |
| A side navigation icon was not rendered until typed by hand. | [VID 94NunUG9KyE 4:48] |
| A blank page on refresh in a portal shell. Our test did not reproduce it: 51 of 51 hard reloads of a Portal App Shell (Deprecated) page with an empty `parent_app` rendered, on UI Builder 30.1.12 on dev435256 (test UPGRADE-TEST, part 4). The test ran as `admin` only, with a warm cache, on a page with one text component. A forum post relays the fault as PRB1625935, on about 2 loads in 10 (section 16.9.6). The video and the problem record may be out of date. | [VID RcQJLoa5jLA 48:16] [TEST] [COMM] |
| An old instance rendered a repeater grid as a stack. A PDI did not. | [VID cXkMWtMmHL8 10:44] |
| Some menus did not fill when clicked. Clearing the browser cache helps. | [VID LoPLYSLVquM 38:50] |
| The Color Picker field type "didn't quite work with UIB". | [VID BGqsCO4YC9M 49:43] |
| A custom background CSS animation did not work. | [VID gdUJabkvhUA 31:12] |
| The Now Assist skill page showed "skill is not active" on one instance after activation. | [VID F_QjTIF3m-E 29:18] |
| The UI Builder AI agent failed on an element ID and made white-on-white buttons. | [VID gdUJabkvhUA 11:36] |
| The Quebec CLI did not create event records from `now-ui.json`. | [VID fyBVjuAY1wo 2:28] |

One unverified report says the "List" component was not found on Zurich. [UNSURE] [VID gKSzs4LLdpA 6:14]

### 16.19.4 Risks from tools outside UI Builder

These items come from source code and from repositories, not from bug reports.

| Risk | Evidence |
|---|---|
| `now-cli deploy --force` deletes every `sys_ux_macroponent` row in the target scope that is not part of the component build. A page is such a row. See 16.3.5. | [NPM] [TEST] |
| A deploy has no rollback. "Finished deploying!" can follow failed records. | [NPM] |
| Two scopes that deploy the same component tag write the same sys_ids. | [NPM] |
| A template copy brings add-on event mappings and nested routes of other apps into the app. See 16.6.6. | [GH] |
| A source control export has no integrity check. Stale references export with no error. | [GH] |
| A count of files in a repository counts deleted records, unless the reader skips the tombstones. See 16.7.2. | [GH] |
| A dismissed warning carries a user sys_id of the source instance. See 16.14.1. | [GH] |
| **Delete page** in UI Builder 30.1.12 deletes only the `sys_ux_app_route` row. The dialog says the variants are deleted too. The screen collection, the screen and the macroponent stay as orphans (test UIBS-15; chapter 3, section 3.12). | [TEST] |
| A page rename in page settings changes only the route. `sys_ux_app_config.landing_path` is not followed, so a renamed landing page leaves the experience with no valid landing page (test UIBS-15). | [TEST] |
| A change of the experience URL path in the builder left the ACL `now.<old path>.*` with its old name (test UIBS-12; chapter 15, section 15.4.2). Cause not proven. | [TEST] [UNSURE] |
| A Save of the loading settings writes the text `org.mozilla.javascript.NativeArray@…` into `sys_ux_screen_attrs.required_translations` (test UIBS-19). | [TEST] |
| An undone performance setting is not written back at the next Save (test UIBS-23). | [TEST] |
| "Scan all issues" lists an issue that the editor dismissed, and leaves out a Performance warning that the editor shows (test UIBS-20). | [TEST] |
| A route with `parent_macroponent_composition_element_id` = `modalContainerViewport` as the only route hides its page in the page list of UI Builder (test UIBW-10; chapter 3, section 3.8). | [TEST] |

Nobody in this project saw the first three items on an instance. [UNSURE]

## 16.20 Rules for a transpiler

These rules follow from the evidence in this chapter.

1. Write only tables that extend `sys_metadata`. The 12 data tables in 16.2.2 do not travel in update sets. [PDI]
2. Name each `sys_update_xml` row `<table>_<sys_id>`. Use the class table for child classes. [PDI] [SHARE]
3. Set `sys_update_xml.type` to the table label. Read the label on the target release when in doubt. [SHARE] [TEST]
4. Use the `record_update` wrapper with a `table` attribute. Add `sys_domain="global"` for tables with a `sys_domain` field. [SHARE] [TEST]
5. Write `sys_domain` and `sys_domain_path` on those tables. Write `sys_overrides` only when the table has that field. [TEST] [PDI]
6. Put the same `sys_app.sys_id` in `sys_scope` and `sys_package` for an app. Put `global` in both for unpackaged Global. [SHARE] [TEST]
7. Use a batch with one child set per scope when the output covers two scopes. [SHARE]
8. Fill `sys_ux_page_property.unique_name` and the data broker `api_name` in the payload. Do not rely on business rules. A commit does not run the two rules that fill them. [TEST] `sys_ux_data_broker.api_name` has a unique index: give each broker its own name (test UIBT-108). [TEST]
9. Ship the `ux_route` ACL and its role rows with a new experience. Name it by the rule in 16.5.1. [SHARE] [TEST]
10. Ship one `ux_data_broker` execute ACL with each transform or REST broker. [SHARE]
11. Check every sys_id inside `composition`, `data`, `internal_event_mappings` and `sys_ux_screen.event_mappings`. Each must be in the set or be a known platform id. [SHARE]
12. Never write a page property of a store workspace unless the task asks for it. The import replaces the whole JSON value. [SHARE]
13. Leave `sys_policy` empty. [TEST]
14. Sort the rows of each set by `sys_update_xml.sys_id`, ascending, as the platform does. [SHARE] Row order does not matter at commit: a shuffled file committed. [TEST]
15. For a change to a shipped page, write a new `sys_ux_screen` with a lower `order` and a new `sys_ux_macroponent`. Do not edit the shipped rows. [VID sOQzachwvCc 42:07]
16. After a commit, clear the cache and start a new session before a test reads the page. [VID ktoBZ_GBg3I 53:03]
17. Test with the right URL prefix: `/x/<vendor code>/<path>` for an `x_` scope, `/now/<path>` for Global. [TEST]
18. Write the fields of each record in alphabetical order by element name. All 23 test payloads have this order. [TEST]
19. Copy the form of `sys_domain_path` from a real payload of the same table: `/` on `sys_ux_screen`, `global` on a `sys_ux_page_property` row that UI Builder made. [TEST]
20. Expect extra rows after a UI Builder session: chrome page properties and one `ecc_queue_authorization_policy` row. A comparison test must ignore them. [TEST]
21. Ship a delete in an update set as a `sys_update_xml` row with `action` = `DELETE`. Do not write a `sys_metadata_delete` row by hand. [SHARE] [UNSURE]
22. When the input is a source control repository, skip every file that has a `sys_metadata_delete` child. Skip every `sys_claim` sibling. [GH]
23. To delete a page variant, delete three records: `sys_ux_screen`, `sys_uib_screen_test_values` and `sys_ux_macroponent`. Keep the route and the screen collection. [GH] Test UIBS-15 saw the builder delete `sys_ux_screen` and then `sys_ux_macroponent`. [TEST] To delete a whole page, delete four records yourself: `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and `sys_ux_macroponent`, plus the test values row. **Delete page** in UI Builder 30.1.12 deletes only the route (test UIBS-15). [TEST]
24. Never write `sys_ux_libuxf_endpoint`, `sys_ux_managed_service_worker`, `sys_ux_auto_reflow_engine`, `sys_ux_auto_reflow_rule` or the diagnostic rule tables. ServiceNow ships them. [PDI]
25. Ignore `sys_ux_diagnostic_rule_dismiss` rows in a comparison test. [GH]
26. Keep custom components and pages in different scopes. A `deploy --force` can delete pages. [NPM] [TEST]
27. Wrap a data row in a `sys_metadata_link` row when it must travel with the app. Test UIBT-131 proved it for `sys_ux_metrics_app`: a commit of the link row creates the wrapped data row. Write the `payload` yourself. A Table API insert leaves it empty. [GH] [TEST]
28. Use the names of the active diagnostic rules as a check list for a generated page. Section 16.14.1 gives the categories. [PDI]
29. After a copy of a template page, check every `sys_ux_app_route.app_config` and every `source_da` for rows of other apps. [GH]
30. Parse every JSON field before you write the file. Preview and commit accept broken JSON with no message. [TEST]
31. `payload_hash`, `update_guid`, `update_guid_history`, the trailing `sys_translated_text` element and empty field elements are optional. The `table` attribute of rule 4 is optional too. [TEST] For `update_guid` and `update_guid_history` this holds for a first import only (rule 33).
32. Do not write a `sys_uib_screen_test_values` row for a new page with no required URL parameter. UI Builder makes it on the first Save. [TEST] For a page with a required URL parameter, write the row with `screen` set and a value for each parameter. Without it the editor shows "Missing test values for URL parameters" and not the page (test B1-14). [TEST]
33. Keep the `update_guid` of each row that the generator wrote. For a second file with a changed row, write `update_guid_history` as `<new guid>:<new hash>,<old guid>:<old hash>`. Without the old value the preview reports "Found a local update that is newer than this one" (16.4.10). [TEST] The old pair must be the `update_guid` of the CURRENT local version. A UI Builder Save makes a new one, even with no edit. So read `sys_update_xml.update_guid` on the target before a second import (test UIBT-113). [TEST]
34. Put the route ACL pair in the update set XML file. The commit writes it with no elevated role. The Table API refuses the insert (16.4.10). [TEST]
35. Compare parsed JSON, not text, when a test reads a row back. A Table API write sorts the keys and sets an indent of four. [TEST]
36. Write every field in a payload. A commit applies no dictionary default to the fields of test UIBT-104. Two fields of other tables did get a value that the payload lacks, and the cause is open (section 16.4.11). A boolean with no element reads `false`, so an experience without the `active` elements shows "Page not found" (test UIBT-104, section 16.4.11). [TEST]
37. Write `sys_update_xml.name` as `<table>_<sys_id>`. With another text the preview cannot find referenced rows of the same set (test UIBT-105). [TEST] If the payload has a `sys_update_name`, write the same text there.
38. Do the work of the business rules yourself. A commit does not check the URL path, does not rename a route ACL and does not fill `required_translations` (test UIBT-104). [TEST]
39. Do not spend work on `display_value`, the `sys_update_xml.type` label or the order of payload fields. Wrong values there did no harm (test UIBT-105). [TEST] Still write the right label, because a person reads it.
40. A generated page is a customer record. No upgrade updates it, and no upgrade flags it (sections 16.9.3 and 16.9.11). [VID sOQzachwvCc 42:07] [COMM] The Store update of 2026-11-27 touched none of our 101 rows (section 16.9.8). [PDI]
41. Do not edit a shipped page. Write a new variant with a lower `sys_ux_screen.order`. Most shipped pages are read-only in any case. [COMM]
42. After an upgrade, check the `order` of the generated variant against newly shipped variants. The vendor can ship a new variant with a lower `order` (section 16.9.10, point 8). [DOC] [COMM]
43. Find what an update loaded in `sys_upgrade_history_log`, with `changed` = true. Do not use `sys_updated_on` or the label "Updated" (section 16.9.8). [PDI]
44. A second `now-sdk install` overwrites a field that someone changed on the instance. It gives no warning and does not raise `sys_mod_count` (test UIBT-132, section 16.3.5). [TEST]
45. Never write a row with the sys_id of a shipped record. A changed shipped record is skipped at the next upgrade, and no shipped rule answers a skipped `sys_ux_*` row (section 16.9.10, points 1 and 4). [DOC]
46. Write every add-on event mapping of a generated page in the scope of the page. Before Vancouver, UI Builder itself wrote such rows in the scope of the source, and they were lost at promotion (section 16.9.11, point 5). [COMM]
47. For a form on a custom table, write a `sys_ux_form_action_layout` row of your own. Reports show that custom form actions vanish after an upgrade when the table has no own layout row (section 16.9.11, point 6). [COMM] Test UIBW-13 did not see the fault on UI Builder 30.1.12: a custom non-Task table with no layout row kept Save on a new-record form. [TEST] The test covered a new record only, with no upgrade in between. So keep the rule as a safety step; the reports may be out of date. [UNSURE]
48. Do not read the release notes of UI Builder as a list of risks. They say "No updates" under removals and deprecations for five families (section 16.9.10, point 6). [DOC] Give the user the check list of section 16.9.12.
49. Tell the user that one UI Builder Save of a shipped page customizes two stock records: the page and its `sys_ux_screen` row. The next update of the app skips both (test UPGRADE-TEST, section 16.9.14). [TEST]
50. To find skipped records, filter `sys_upgrade_history_log` on `disposition` = 4. Do not require `resolution_status` = `not_reviewed`. A skipped row whose vendor file did not change has an empty `resolution_status` (section 16.9.14). [TEST]
51. A variant made by "Duplicate" keeps the `order` of its source. A generator that writes a variant must set its own, lower `sys_ux_screen.order` (section 16.9.3). [TEST]
52. To read how the builder or the runtime works, read the client code in `sys_ux_lib_asset.content` (section 16.14.2). [PDI]
53. Sort skipped rows by `sys_upgrade_history_log.changed`. `changed` = true with `resolution_status` = `not_reviewed` needs a merge. `changed` = false needs none (section 16.9.15). [TEST]
54. Tell the user that "Revert to Base System" applies the new vendor state. For a file that the vendor deleted, it deletes the record (section 16.9.15). [TEST]
55. Do not treat a read-only page as safe from skips. A change to its `sys_ux_screen` row, a page property, a client script, a preset, a `sys_ux_list` row or a declarative action is skipped at the next update (section 16.9.15). [TEST]
56. Tell the user that a duplicated variant can keep code that the vendor removed. After each update of the app, compare the copy with the new original (section 16.9.15). [TEST]
57. Do not copy preset values into a generated page to "fix" them. A page that stores only `preset.id` follows a later change of the preset. A stored override does not (section 16.9.15). [TEST]
58. Before you write a broker or a client script include, check that no row on the target has its `api_name`. The database has a unique index. A commit drops the second row and still says "committed" (test UIBT-116, section 16.4.11). [TEST] A Fluent install drops it and still says "Installation completed"; the error is only in `syslog` (test UIBT-226). [TEST]
59. After each commit, read `sys_update_set_log` of the local update set for rows with the status Error. Do not trust the state "committed" alone (test UIBT-116). [TEST]
60. To delete a record by update set, write a `sys_update_xml` row with `action` = `DELETE`. A `sys_metadata_delete` row deletes nothing (test UIBT-131, section 16.7.2). [TEST]
61. Know the tables of the target release. A row of a table that the target lacks gives a `table_not_found` preview error, and the only answer is "Skip remote update". Do not write `sys_ux_lib_component_slot` for UI Builder 30.1.12 (section 16.4.12). [TEST]
62. A reader must accept the old page shapes of section 16.4.12, lesson 4. A writer must write today's shapes, because the editor differs: layout `3.0.0` hides the breakpoint picker. [TEST]
63. A round-trip tool must report component drift itself. Compare `propertyValues` keys with `sys_ux_macroponent.props`, and event mappings with `dispatched_events`. No platform tool reports either (section 16.9.16). [TEST]
64. Write a theme with its `m2m_app_theme` row when the theme is meant to be used. A theme set alone has no effect (section 16.4.12). [TEST]
65. Never send `sys_policy` in a Table API body. A POST with it stores an empty row. A PATCH is ignored with HTTP 200 (test UIBT-143). [TEST] Never write `sys_policy` in update set XML either. A commit stores `read`, the row is then read-only for `admin` too, and the Table API cannot clear the value (test UIBW-03). [TEST]
66. Write `decision_type`, `active` and `admin_overrides` on every ACL row. A commit applies no default. A script action sets `decision_type` = `allow` about 10 seconds after the load, also on an ACL that should be `deny` (test UIBT-F2, section 16.4.11). [TEST]
67. Keep a plain route for a page that also has a route with `modalContainerViewport`. Without the plain route UI Builder cannot list the page (test UIBW-10). [TEST]
68. Never leave `sys_ux_screen.macroponent` or `sys_ux_screen.screen_type` empty. The Table API accepts it, and the page then shows "Page not found" (tests UIBW-15 and UIBW-16). [TEST]
69. When you write a `sys_ux_screen_attrs` row, write `required_translations` as `[]`. Do not copy the text `org.mozilla.javascript.NativeArray@…` that the builder writes (test UIBS-19). [TEST]
70. Ignore `sys_user_preference` rows such as `uib.recents` in a comparison test. Every page open rewrites them (test UIBS-23). [TEST]
71. Keep `sys_ux_page_registry.path` at 2 parts or fewer, and write one registry per app config. A commit does not run "Check base url path depth" or "Disallow >1 page registries per UX App" (test UIBT-201, section 16.4.11). A 3-part path gives "Page not found". [TEST]
72. Never rely on "Reapply Changes" to restore a customization. It applies the vendor file again (test UIBT-202, section 16.9.18). [TEST]
73. Expect a variant copy made by "Duplicate" to own copies of the `sys_ux_addon_event_mapping` rows of its source, with `sys_package` = `global` (test UIBT-202, section 16.9.3). [TEST]
74. Put `default` and `queries` of a `CLIENT_RESPONSIVE_QUERY` inside `value` (test OPS-1, section 16.17.1). [TEST]
75. After a blank page with an empty console, read `syslog` before you change the page (test OPS-1, section 16.14.2). [TEST]
76. Ship the `sys_scope_privilege` rows that a full run made on the development instance (test OPS-1, section 16.5.4). [TEST] Keep their sys_ids, or delete them before the install. [TEST AD2027]
77. Search the build for `action="DELETE"` before each Fluent install (test OPS-1, section 16.3.5). [TEST]
78. Before you call an empty chart a fault of the page, check the `localStorage` of the browser (tests OPS-1 and PV110-T13, section 16.11.6). [TEST]
79. Never write the `elementId` `root` (section 16.14.2). [TEST AD2027]
80. Do not expect a second install to change the rows of an own data table. Write them with a script, and look for `disposition` = 9 (chapter 13, section 13.10.5). [TEST AD2027]

## 16.21 Open questions

| # | Question | State |
|---|---|---|
| 1 | Does the row order in an update set XML file matter at commit? | ANSWERED [TEST]: no. A shuffled file previewed clean and committed (16.4.9). |
| 2 | Does the 13-field tool-written envelope load and commit? | ANSWERED [TEST]: yes, for our own file in that form (16.4.7). The Share file itself was not loaded. |
| 3 | What decides the trailing `sys_translated_text` element on a macroponent payload? | PARTLY ANSWERED [PDI] (read-only case UIBT-130, 16.4.5): the field type. A table with a `translated_text` or `translated_html` field gets it, so 154 of 154 payloads on this release have it. Why 42 of 52 shared payloads lack it is not proven. [UNSURE] |
| 4 | Do the "UxPage Property Unique Name" and "Calculate Data Broker API Name" business rules run on an update set commit? | ANSWERED [TEST]: no. Both fields stayed empty (16.3.6). |
| 5 | Do empty `unique_name` and `api_name` values break anything at run time? | ANSWERED [TEST]: an empty `unique_name` did no harm that we saw. A broker with an empty `api_name` runs on a page that binds it by sys_id (test UIBT-108). A call by API name from a script is not tested. [UNSURE] |
| 6 | Does a hand edit of an SDK-installed row create a `sys_update_xml` row? | PARTLY ANSWERED [TEST]: yes for a Table API write and for a Save in UI Builder (tests UIBT-83 and UIBT-132, 16.3.5). A later install overwrites the changed field and keeps the row. A change on a classic form is not tested. [UNSURE] |
| 7 | Does a `now-cli` deploy write an update set? | ANSWERED [TEST]: the tool makes no update set call [NPM], but the instance records the writes in a `Default` update set of the new application (16.3.5). |
| 8 | Which field makes UI Builder show a page as read-only? | SUPPORTED [TEST]: `sys_ux_macroponent.sys_policy` = `read`. The Table API refuses a write to such a row as `admin`, and UI Builder shows "Read-only. The page definition has a protection policy." (16.8.3, 16.9.15). The read-only pages of `sn_sow` have the value, and the editable pages of `sn_sow_itsm_admin` do not (16.9.14). [PDI] ANSWERED [TEST] by test UIBW-03: the field alone is the cause. A Global test row with `sys_policy` = `read` and no other special value is refused in the same way (16.8.3). |
| 9 | What preview errors does a missing store app cause? | No source. [UNSURE] |
| 10 | Which fields store **Progressive loading**, the page loader threshold and **Make high priority**? | ANSWERED [TEST] (test UIBS-19, 16.15.2): `sys_ux_screen_attrs.advanced_performance_settings` for the loading mode, the threshold and lazy loading; node key `renderStrategy` = `priority` for high priority. |
| 11 | What do `exclude_from_early_evaluation`, `prefetch_limits`, `batch_exclude` and `isNonDestructive` do? | Not confirmed. [UNSURE] |
| 12 | Does "Build responsive" set `sys_ux_screen.disable_auto_reflow` to `true`? | Two pages seen, both with "Build responsive". No page with the other answer. [UNSURE] |
| 13 | Does a "Test Page" step store a `sys_ux_atf_action` reference, and where? | PARTLY [TEST] (test UIBS-27, 16.13.3): by its variable definitions the step stores strings in `sys_variable_value` (`component`, `function_to_call`, `hidden_parent_macroponent`), not a reference. No "Test Page" step could be saved, so no stored value was read. [UNSURE] |
| 14 | How does a domain override look as records (`sys_overrides` on `sys_ux_screen`)? | Not tested. [UNSURE] |
| 15 | How does an update set name a change to `sys_declarative_action_group`, which has no `sys_update_name`? | PARTLY ANSWERED [TEST]: an update set file can carry a `sys_declarative_action_group` row, and the local update set records it (test UIBT-114). The recorded name is `sys_declarative_action_group_<sys_id>` and the type is "Declarative Action Group"; the table has `update_synch=true` (read-only case UIBT-130). [PDI] A capture from a form is not tested. [UNSURE] |
| 16 | Does any `sn_debug` tool exist for UX pages? | No source. [UNSURE] |
| 17 | Which release adds `sys_claim`, `sys_customer_update` and `sys_replace_on_upgrade` to app files? | Not known. [UNSURE] |
| 18 | Why does `sys_domain_path` hold `/` on 28 `sys_ux_page_property` rows of the instance and on 6 shared rows? | The dictionary default of this field is `global`. The default on `sys_ux_screen` is `/`. [PDI] PARTLY ANSWERED [TEST]: a commit of a payload with no `sys_domain_path` element stores `/` (test UIBT-104). That is one way such rows arise. Other ways are not known. [UNSURE] |
| 19 | Why did the scoped Create > Experience step write an `ecc_queue_authorization_policy` row to the Global update set, and the Global run did not? | Not known. [UNSURE] |
| 20 | Does a commit fail when `sys_update_xml.type` holds an old table label? | ANSWERED [TEST]: no. A wrong label previews clean and commits (test UIBT-105). |
| 21 | Does the instance record `now-cli` deploy writes in `sys_update_xml`? | ANSWERED [TEST]: yes. The first deploy left 12 `sys_update_xml` rows, and the second deploy updated the same rows (16.3.5). |
| 22 | Does a preview or commit accept payload fields that are not in alphabetical order? | ANSWERED [TEST]: yes. Reverse order previews clean and commits (test UIBT-105). |
| 23 | Does `deploy --force` really delete pages in the target scope? Does the 30.2.0 bundle behave like 24.0.1? | ANSWERED [TEST]: yes. A forced deploy with 30.2.0 deleted a decoy `sys_ux_macroponent` row of category `page`, and later a live page variant. The `sys_ux_screen` row stayed with an empty `macroponent`. The 8 `DELETE` rows of the first forced deploy went to the Global `Default` update set (16.3.5). |
| 24 | Does the Table API keep `sys_created_by=tectonic` from a deploy? | ANSWERED [TEST]: no. After a deploy with version 30.2.0, `sys_created_by` was `admin`, the login user. |
| 25 | Which action writes a `sys_claim` row, and why do some exported records have `sys_package` = `global` with `sys_scope` = the app? | Not known. The PDI has 0 `sys_claim` rows. [UNSURE] |
| 26 | Which rule puts a live file, such as a `sys_choice` file, in `author_elective_update/`? | Not known. [UNSURE] |
| 27 | Does an update set import of a `sys_metadata_delete` row delete the target record? What does `sys_scope_delete` hold? | PARTLY ANSWERED [TEST]: no. An imported `sys_metadata_delete` row deletes nothing. Only a `sys_update_xml` row with `action` = `DELETE` deletes (test UIBT-131, section 16.7.2). `sys_scope_delete` is still open. [UNSURE] |
| 28 | Does the framework use `sys_ux_libuxf_endpoint` for every page, or only for embedded pages? | Not tested. [UNSURE] |
| 29 | What do `sys_ux_managed_service_worker.universal` and `order` do? What does each worker cache? | PARTLY ANSWERED [PDI] (UIBT-136, 16.11.4): what each worker caches is read. The direction of `order` and the effect of `universal` = `true` are not proven. [UNSURE] |
| 30 | What is the full grammar of `sys_ux_macroponent_rule.tests`, and what does `target_id` point to? | PARTLY ANSWERED [PDI] (UIBT-136, 16.14.1): `target_id` is read on all 61 rules, and the grammar of all 46 `tests` values is listed. Types that no rule uses are not known. [UNSURE] |
| 31 | Can `sys_metadata_link` ship rows of the 12 UX data tables in 16.2.2? | ANSWERED [TEST] for `sys_ux_metrics_app` by update set commit: yes. The commit creates the wrapped data row (test UIBT-131, section 16.5.2). A Fluent install creates it too (test UIBT-226). [TEST] An app publish or export is not run. [UNSURE] |
| 32 | Does a UI Builder page ever point to a `pa_dashboards` row? | No source. [UNSURE] |
| 33 | Does an update skip a shipped editable page that the customer changed? Which `disposition` does the log row get, and which actions does the form offer? | ANSWERED [TEST]: yes. A Store update gave all 3 customized records `disposition` 4 (Skipped). The form offers Update, Resolve Conflicts, Revert to Base System and Delete (test UPGRADE-TEST, 16.9.14). The case where the vendor also changed the record is ANSWERED [TEST] for two `sys_ux_client_script` rows: `disposition` 4, `changed` true, `resolution_status` `not_reviewed`, list "Skipped Changes to Review" (test UPGRADE-TEST2, 16.9.15). Open: the same case for a page. The pages that the vendor changed were read-only. [UNSURE] |
| 34 | Does a page store a copy of all preset values or only the overrides? Do values that the customer did not override follow a Store update? | PARTLY ANSWERED [TEST]: the page stores a reference to the preset and only the overrides (16.9.4, 16.9.14). The second part is ANSWERED [TEST] at the storage level and in UI Builder: yes. An update changed 6 presets, and UI Builder showed the new value on a page that did not change (16.9.15). Not opened at run time. No page overrode a value that the vendor changed. [UNSURE] |
| 35 | Is a portal shell page with an empty `parent_app` blank on some loads? | ANSWERED [TEST]: no, in our test. 51 of 51 hard reloads rendered, and 51 of 51 with a parent app (16.9.6). Limits: `admin` only, a warm cache, one text component. The problem record PRB1625935 reports otherwise and may be out of date. [COMM] |
| 36 | Why does the installer load 15 of the 63 apps twice in one batch? What does `sys_upgrade_history_log.changed` compare? | Not known (16.9.8). [UNSURE] |
| 37 | What does a family upgrade write to `sys_upgrade_history_log` for UX tables? | No data. dev435256 has no family upgrade in its history (16.9). [UNSURE] |
| 38 | What does the "Resolve Conflicts" form show for a page (`sys_ux_macroponent`) that the customer and the vendor both changed? | Not reached (16.9.15). [UNSURE] |
| 39 | Why did one Store update write two `application` history rows for one app, and log rows with the `plugin` of the other app? How does the platform set `change_type`? | Seen, not explained (16.9.15). [UNSURE] |
| 40 | Does "Reapply Changes" bring back a record that "Revert to Base System" deleted? Does the next update see a reverted record as customized again? | ANSWERED [TEST] for the first part (test UIBT-202, 16.9.18): no. The record stays deleted, and the press writes a second DELETE row to `sys_update_xml`. "Reapply Changes" applies the vendor file again; it never brings the customer version back. The second part is not tested. [UNSURE] |
| 41 | Why did a commit store `sys_security_acl.decision_type` = `allow` and `sys_app.license_model` = `none`, which the payloads lack, when test UIBT-104 found that a commit applies no dictionary default? | ANSWERED [TEST] for `sys_security_acl.decision_type` (test UIBT-F2): the commit stores it empty. The script action "Update ACL default decision_type" (event `loader.tables.processed`) sets `allow` about 10 seconds later with `GlideMultipleUpdate`. Open for `sys_app.license_model`: not looked into. [UNSURE] |
| 42 | Does an old event mapping to a "[Deprecated]" event row still fire? What does a UI Builder Save do to it? | Not tested (16.9.16). [UNSURE] |
| 43 | Can an update set XML with `<sys_policy>read</sys_policy>` make a custom page read-only in UI Builder? | ANSWERED [TEST] for the Table API and the classic form (test UIBW-03): the commit stores `read`, and a later Table API write gets HTTP 403. Test UIBT-201 opened such a row in UI Builder: no read-only banner shows (16.8.3). [TEST] A second commit with an empty `sys_policy` does not remove the value. [TEST] Open: any way to remove the value, and what a UI Builder Save does on the row. [UNSURE] |
| 44 | Why did the Workspaces menu of a running session stay stale for hours in test UIBT-11 and refresh after one reload in test UIBT-143? | Cause not known. In round 2 of test PV110-T7 a full browser storage was the likely cause (chapter 9, section 9.11). [UNSURE] |
| 33 | What do `glide.uxf.minimum_content_client_cache.enabled`, `glide.uxf.lib._restricted_.ux_scripts.allow_compat_mode` and `glide.uxr.prefetch.limit.max` control? | Names and values only. [UNSURE] |

The import tests of this project ran on 2026-11-27. Their files are in `tests/import/`. [TEST]
They answered questions 1, 2 and 4, and a part of question 5. Section 16.4.9 holds the results.

Tests UIBT-23-XML and UIBT-00e ran later on the same day. Their files are in `tests/uibt/`. [TEST] They add the rules of section 16.4.10. Test UIBT-113 ran on 2026-11-28. It tested a second import after a UI Builder Save, the button "Accept remote update" and the order of the history pairs (section 16.4.10). [TEST]
