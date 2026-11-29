# UIBT-130: What an export writes (read-only)

- Date: 2026-11-28. Instance: dev435256. Batch: M-readonly.
- Status: **PARTIAL**. No export was made through the UI, because an export of an update set creates and deletes a helper row, and this batch writes nothing. The evidence is the payloads that the platform itself recorded in `sys_update_xml`.
- Letters: Q only (reads). I, R, B, S, F, N not run.
- Tool: `now-sdk query ... -a pdi`. One shared file in `sources/` was read as evidence; it was not loaded anywhere.
- Tag: [PDI] for instance rows, [SHARE] for the shared file.

## Rows read

| File in `reads/` | What |
|---|---|
| `sys_update_xml-index.json` | All 3,351 `sys_update_xml` rows (no payload). 2,552 have `update_set` filled and `remote_update_set` empty (local rows). 799 have `remote_update_set` filled and `update_set` empty (rows of loaded files) |
| `sys_update_xml-payloads.json.gz` | 3,001 rows with `payload` (all but the `sys_hub_*` rows). No payload is cut off |
| `dict-translated-fields.json` | 1,177 `sys_dictionary` rows with `internal_type` in `translated_text`, `translated_field`, `translated_html`, `translated` |
| `dbobject-parents.json` | parent tables of the tables that looked like exceptions |
| `es_latest_rows.json` | `sys_es_latest_script` rows for 9 script records |
| `dag-collection.json`, `dag-rows.json` | `sys_declarative_action_group`: collection entry and all 8 rows |

Rule used to keep the evidence clean: a row that came in through one of our own generated files carries what our generator wrote, also after the commit copied it into a local set. So the counts below use only local rows whose `name` never occurs in a loaded file. Those payloads were written by the platform (Table API writes, UI Builder, upgrades).

## The trailing `sys_translated_text` element

Platform-written payloads, by table (with child / without child) and the translated fields in `sys_dictionary`:

| Table | With | Without | Translated fields (own table or parent) |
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
| `sys_search_context_config` | 11 | 0 | `name` translated_text |
| `sys_app` | 11 | 0 | parent `sys_scope`: `short_description` translated_text |
| `sys_ux_form_action` | 6 | 0 | `name` translated_text |
| `sys_declarative_action_assignment` | 5 | 0 | `label`, `tooltip`, `confirmation_message` translated_text |
| `sys_uib_toolbox_component` | 4 | 0 | `description`, `group_category` translated_text |
| `sys_ux_data_broker_transform` | 4 | 0 | ancestor `sys_ux_data_broker`: `description` translated_text |
| `sys_ux_extension_point`, `sys_ux_component_preset`, `sys_ui_interaction` | 2 each | 0 | `description` translated_text |
| `sys_ux_page_registry` | 0 | 48 | only `title` translated_field |
| `sys_ux_client_script` | 0 | 45 | none |
| `sys_uib_screen_test_values` | 0 | 143 | none |
| `sys_security_acl` | 0 | 82 | none |
| `sys_ux_form_action_layout_item` | 0 | 6 | only `label` translated_field |
| `sys_ux_style` | 0 | 4 | only `name` translated_field |
| `par_dashboard_widget`, `par_dashboard_tab`, `sys_ux_list`, `sys_app_module` | 0 | 5, 2, 2, 2 | only translated_field |
| `sys_ux_theme`, `sys_ux_applicability`, `sys_ux_addon_event_mapping`, the `sys_declarative_action_payload_*` tables, all many-to-many tables | 0 | all | none |
| `sn_sow_cfg_stg` | 0 | 2 | `translated_text` translated_text. The one exception; both rows were written by `system` in the upgrade of 2026-10-05 |

**Rule that fits all rows but two:** the platform adds `<sys_translated_text action="delete_multiple" query="documentkey=<sys_id>"/>` when the table, or a table it extends, has a field of the type `translated_text` or `translated_html`. A field of the type `translated_field` alone does not add it. The content of the record does not matter: the child is there when `description` is empty, on `INSERT_OR_UPDATE` and on `DELETE` rows.

The shared files agree with a rule per source instance, not per record. In the 12 shared files with macroponent payloads, every payload of one file has the child or every payload lacks it (for example 37 of 37 without in "Dashboards Reports Manager", unload year 2023; 4 of 4 with in "CodeNow", 2024). [SHARE]

## The `sys_es_latest_script` element

- The child is a copy of one row of the table `sys_es_latest_script`. That table has the fields `id` (document_id), `table` (table_name) and `use_es_latest` (boolean). Sample child: `<id>811d4f48…</id>…<table>sysevent_script_action</table><use_es_latest>true</use_es_latest>`.
- Check on 9 script records: the 3 whose payload has the child have a `sys_es_latest_script` row with `id` = the record (`sys_script` `2cf9f8d9…`, `sys_ux_data_broker_transform` `690a5596…`, `sysevent_script_action` `811d4f48…`). The 6 without the child have no such row.
- `sys_ux_data_broker_transform` `690a559683781710d6401665eeaad3a7` is "UIBM T108 Form Empty Props", the one test broker that was saved from a form. Its `sys_es_latest_script` row was created in the same second (2026-11-28 22:30:14). The transform brokers written by Table API or by update set have no row and no child.
- On the instance 461 `sys_es_latest_script` rows have `table` = `sys_ux_data_broker_transform` (412 `true`, 49 `false`), for 1,321 transform brokers.
- Platform-written payloads with the child: `sys_script` 5 of 14, `sysevent_script_action` 4 of 9, `sys_ux_data_broker_transform` 1 of 4.

**Rule:** the payload carries the child when a `sys_es_latest_script` row exists for the record. A form save of a script record makes that row (it stores the ECMAScript mode switch of the script field). A Table API insert does not.

## Open points

### U-0123
- Statement in the monograph: `ch03-experience-tables.md`, section "Which payloads carry the `sys_translated_text` child": "The tables with the child are the ones with a translated field, except `sys_ux_page_registry`, which has a translated `title` and no child. The rule behind the child is not confirmed."
- What the read showed: See the table above. `sys_ux_page_registry.title` is `translated_field`; the tables with the child all have a `translated_text` or `translated_html` field. 48 of 48 platform-written registry payloads have no child.
- settled: **yes**. The rule is the field type, own or inherited. One table (`sn_sow_cfg_stg`, 2 upgrade-written rows) does not fit.
- Also: the cell "`sys_ux_applicability` … not recorded" can be filled: no child (2 of 2 platform-written payloads), root attribute `sys_domain` present.

### U-0134
- Statement in the monograph: `ch04-macroponent.md`, section 4.2.1 "Column order in the update XML": "We do not know what decides whether this element is present."
- What the read showed: 154 of 154 platform-written `sys_ux_macroponent` payloads on the instance have it, with any content, also the 5 `DELETE` rows. `sys_ux_macroponent.description` is `translated_text`.
- settled: **partly**. On this release it is always present, because of the field type. Why 42 of 52 shared payloads lack it is not proven; in the shared files it goes by file, so the source instance decides, not the record.

### U-0202
- Statement in the monograph: `ch04-macroponent.md`, section 4.18 "Open questions", and `ch18-transpiler.md`, section 18.9.4 "The payload": "What decides the trailing `sys_translated_text` element in the update XML."
- What the read showed: Same as U-0123 and U-0134.
- settled: **yes** for this instance (field type `translated_text` or `translated_html` on the table or an ancestor). A generator can follow the table above.

### U-0244
- Statement in the monograph: `ch05-data.md`, section 5.15.5 "The update set XML": "Four of the 19 transform payloads carry a second child element, `<sys_es_latest_script action="INSERT_OR_UPDATE">`. We do not know what decides that."
- What the read showed: See "The `sys_es_latest_script` element" above.
- settled: **yes**. A `sys_es_latest_script` row for the record decides it; a form save makes that row.

### U-0680
- Statement in the monograph: `ch16-lifecycle.md`, section 16.2.2 "The 13 tables that are not application files": "So a row of this table has no `sys_scope`, no `sys_package` and no `sys_update_name`. We did not test how an update set names a change to this table."
- What the read showed: The collection entry of `sys_declarative_action_group` in `sys_dictionary` has `attributes` = `update_synch=true`. So the table is tracked by update sets although it does not extend `sys_metadata` (`sys_db_object.super_class` is empty). The one recorded change is `sys_update_xml` `207e559a83b81710d6401665eeaad37d`: `name` = `sys_declarative_action_group_f723938f7a1dcf64880f51f2c00087b4`, `type` = "Declarative Action Group", `target_name` = "UIBM T114 Group", `application` = Global, set "UIBM T114W action chain with platform rows". Payload: `<record_update table="sys_declarative_action_group"><sys_declarative_action_group action="INSERT_OR_UPDATE"><active>true</active><group>UIBM T114 Group</group><order>100</order>…six system fields and `sys_tags`…</sys_declarative_action_group></record_update>`, with no `sys_scope`, no `sys_update_name` and no trailing child. That row is the commit copy of the file of test UIBT-114 (`tests/uibt/UIBT-114/result.md`).
- settled: **partly**. The name form is `<table>_<sys_id>`, and the dictionary says the platform tracks the table. A change made on the instance by form or Table API was not recorded in this batch (no writes), so the platform-written payload is not seen yet. Of the 8 group rows, 7 are shipped and have no `sys_update_xml` row.

### U-0693
- Statement in the monograph: `ch16-lifecycle.md`, section 16.4.3 "Batch files: one file for two scopes": "The parent element appears more than once in all three files. The reason is not known."
- What the read showed: The instance has no batch: `sys_update_set` with `parent` or `base_update_set` filled gives 0 rows, and `sys_remote_update_set` with `parent` filled gives 0 rows. The shared Forge IDE file has 4 `sys_remote_update_set` elements: the parent twice, then "Scoped", then "Global", then 168 and 3 rows. [SHARE]
- settled: **no**. It needs an export of a batch made on the instance, which is a write test.

### U-0694
- Statement in the monograph: `ch16-lifecycle.md`, section 16.4.4 "`sys_update_xml` fields": "`sys_update_xml.update_set`: Present. Empty in a retrieved file is not confirmed."
- What the read showed: In the shared export file `Forge_IDE_v1.0.0.xml` all 171 rows have `<update_set display_value=""/>` and a filled `remote_update_set`. [SHARE] On the instance all 799 rows of loaded files have `update_set` empty and `remote_update_set` filled, and all 2,552 local rows have the reverse. [PDI] Those 799 rows come from our own generated files, which also write the empty element.
- settled: **yes**. An exported file has the element, empty.

### U-0695
- Statement in the monograph: `ch16-lifecycle.md`, section 16.4.5 "The payload": "It is not known what decides this element on a macroponent payload."
- What the read showed: Same as U-0134. The cells "Not tested" of that table can be filled from platform-written payloads: `sys_ux_data_broker_transform` yes (4 of 4), `sys_ux_event` yes (32 of 32), `sys_ux_client_script` no (0 of 45). `sys_ux_data_broker_rest` has no platform-written row here; by the rule it is yes (same ancestor `sys_ux_data_broker`).
- settled: **partly**, as U-0134.

### U-0760
- Statement in the monograph: `ch16-lifecycle.md`, section 16.21 "Open questions", question 3: "What decides the trailing `sys_translated_text` element on a macroponent payload? Not known."
- What the read showed: Same as U-0134.
- settled: **partly**: the field type on this release; the shared files without it are not explained by a record read.

### U-0768
- Statement in the monograph: `ch16-lifecycle.md`, section 16.21 "Open questions", question 15: "How does an update set name a change to `sys_declarative_action_group`, which has no `sys_update_name`? Not tested."
- What the read showed: Same as U-0680: `sys_update_xml.name` = `sys_declarative_action_group_<sys_id>`, `type` = "Declarative Action Group"; the table has `update_synch=true`.
- settled: **partly**, as U-0680.

## Monograph statements proven wrong or incomplete

1. ch03 "Which payloads carry the `sys_translated_text` child": "the ones with a translated field" is too wide. `translated_field` does not count; `translated_text` and `translated_html` do, also when inherited.
2. ch16 section 16.4.5: "Not tested" cells for `sys_ux_data_broker_transform`, `sys_ux_event` and `sys_ux_client_script` can be filled (yes, yes, no).
3. ch05 section 5.15.5: the `sys_es_latest_script` child is not random; it is the record's row of the table `sys_es_latest_script`.

## Confirmed

- ch03, the table of that section: registry no, app config yes, page property yes, screen type yes, app route yes, screen yes, test values no, macroponent yes, ACL no, ACL role no. Root attribute `sys_domain` on `sys_ux_page_property`, `sys_ux_screen`, `sys_ux_applicability`.
- ch16 section 16.2.2: `sys_declarative_action_group` has `update_synch=true`, and the platform records it in update sets.
- ch04 section 4.2.1: the element and its query `documentkey=<sys_id>`.
- ch16 section 16.4.4: `name` = `<table>_<sys_id>`, `type` = the table label.
- ch16 section 16.4.5: every payload has exactly one main record element.

## Not done

A UI export of one row per UX table and of a set with a group change (they need writes or a download); a batch export for U-0693.
