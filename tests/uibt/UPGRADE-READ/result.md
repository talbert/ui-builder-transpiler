# UPGRADE-READ: what the UI Builder store update of 2026-11-27 flagged

Instance: dev435256 (personal developer instance, Brazil patch 1). Read on 2026-11-28. Nothing was written to the instance.
Every fact below is tagged [PDI] because it was read from the instance. Raw reads are in `tests/uibt/UPGRADE-READ/reads/`.

Times: the instance stores UTC. The batch ran from 03:02:37 to 03:07:12 UTC on 2026-11-28. That is 20:02 to 20:07 Denver time on 2026-11-27.

## How the reads were made

- `now-sdk query ... -a pdi` for tables that the SDK user can read. Files: one JSON per read.
- `sys_upgrade_history_log` and `sys_store_app` answer HTTP 403 to now-sdk ("Failed API level ACL Validation"). They were read with `fetch` from a new Chrome tab as `admin`. [PDI]
- The browser tool gives back about 1000 characters per call. So the 6241 log rows were counted inside the page, and only counts and name lists were copied out. File: `reads/browser_log_aggregates.json`. The full log rows are not on disk.
- `sys_upgrade_state` gives only `sys_id` to the SDK user, and a filter on its fields answers 403. It has more than 141,000 rows. [PDI]

## Short answers

1. The batch made 1 `sys_upgrade_history` row of type `batch_install` and 78 rows of type `application` for the 63 apps. They hold 6241 `sys_upgrade_history_log` rows. [PDI]
2. Only 8 log rows are flagged. All 8 are `disposition` 9 "Skipped Error" in the `sn_ui_builder` row. The cause is a clash between ServiceNow store apps. It is not a customer change. [PDI]
3. No log row names any of our rows. No row with a name that starts with "UIBM" changed. [PDI]
4. Most "Updated" rows did not change. 3585 rows are "Updated", but only 427 of them have `changed=true`. [PDI]
5. The update changed code and bundles, not pages. No `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_event` or `sys_ux_client_script` row has `changed=true`. [PDI]
6. The update deleted nothing and inserted 107 rows. 102 of the 107 are images. [PDI]

## 1. The upgrade records of the batch

### 1.1 `sys_upgrade_history`

| Fact | Value |
|---|---|
| Rows made between 03:00 and 03:10 UTC | 79 [PDI] |
| `history_type=batch_install` | 1 row, `to_version` = "UIBM UI Builder update 30.1" (the name we gave the batch), sys_id a6ce898a83749310d6401665eeaad381 [PDI] |
| `history_type=application` | 78 rows, `to_version` = the app scope, for example `sn_ui_builder` [PDI] |
| Apps with two `application` rows | 15: `sn_uibtk_api`, `sn_uibtk_events_pa`, `sn_uibtk_props_pan`, `sn_uibtk_param_row`, `sn_uibtk_elem_nav`, `sn_uibtk_mcp_edcp`, `sn_uibtk_stage_sca`, `sn_uibtk_data_navi`, `sn_uibtk_cl_st_cfg`, `sn_uibtk_caching`, `sn_uibtk_uxv_resol`, `sn_uibtk_instance_`, `sn_uibtk_stage_pre`, `sn_uibtk_min_dlg`, `sn_uibtk_domain_pi`. 63 + 15 = 78. [PDI] |
| `sys_upgrade_history.from_version` | "n/a" on all 79 rows. The old version number is not stored here. [PDI] |
| `sys_upgrade_history.optimization_mode` | `none` on all 79 rows [PDI] |
| `sys_upgrade_history.update_set` | empty on all 79 rows [PDI] |

The second row of an app holds almost only "Unchanged" log rows. Example: the second `sn_uibtk_stage_pre` row has 572 rows, all "Unchanged". Two second rows (`sn_uibtk_min_dlg`, `sn_uibtk_domain_pi`) have no log rows. [PDI]
We do not know why the installer loads 15 apps twice. [UNSURE]

The counter fields on the `sn_ui_builder` history row (sys_id a9bf058283b49310d6401665eeaad3e9): [PDI]

| `sys_upgrade_history` field | Value |
|---|---|
| `changes_processed` | 31 |
| `changes_applied` | 23 |
| `changes_skipped` | 8 |
| `skipped_error` | 8 |
| `skipped`, `skipped_manual_merge`, `skipped_apply_once`, `copies_to_review`, `deleted` | 0 |
| `added` | 46 |
| `updated` | 1083 |
| `updated_and_different` | 21 |
| `updated_and_not_different` | 1062 |
| `unchanged` | 1 |
| `summary` | 1140 |

`changes_processed` counts only rows that differ. 31 = 23 applied + 8 skipped. [PDI]
The batch row has `changes_processed` 59 and `changes_applied` 59. [PDI]

### 1.2 `sys_upgrade_history_log` counts

| `disposition` | Label | Rows in the batch |
|---|---|---|
| 1 | Inserted | 107 |
| 2 | Updated | 3644 (59 on the batch row, 3585 on app rows) |
| 7 | Unchanged | 2482 |
| 9 | Skipped Error | 8 |
| 3, 4, 5, 6, 10, 11, 12 and all others | Deleted, Skipped, Reverted, Not Found, Skipped Manual Merge, Skipped Apply Once, Not Latest | 0 |
| Total | | 6241 |

[PDI]

By `changed` and `resolution_status` (app rows only, 6182 rows): [PDI]

| `disposition` | `changed` | `change_type` | `resolution_status` | Rows |
|---|---|---|---|---|
| 2 Updated | false | `not_evaluated` | empty | 3158 |
| 2 Updated | true | `not_evaluated` | empty | 427 |
| 1 Inserted | false | `not_evaluated` | empty | 105 |
| 1 Inserted | true | `not_evaluated` | empty | 2 |
| 7 Unchanged | false | `not_evaluated` | empty | 2482 |
| 9 Skipped Error | false | `undetermined` | `not_reviewed` | 8 |

`replace_on_upgrade` is false on every row. `type_priority` is 5 on most rows and 2 on 493 rows. [PDI]

The 59 log rows on the batch row are all for plugin `sn_uibtk_api`: 9 `sys_db_object` rows (tables) and 50 `sys_dictionary` rows, all "Updated" with `changed=true`. [PDI]

### 1.3 Every flagged row

All 8 rows belong to the `sn_ui_builder` history row. All have `disposition=9` (Skipped Error), `changed=false`, `change_type=undetermined`, `resolution_status=not_reviewed`. [PDI]

| `type` | `target_name` | `file_name` | `target_state` | Scope of the row on the instance |
|---|---|---|---|---|
| UX Macroponent Definition | UI interactions | `sys_ux_macroponent_3c256816b7002210d89318075e11a949` | undetermined | `sn_interaction_bui` |
| UX Macroponent Definition | Components | `sys_ux_macroponent_7275614878d02210f877078ac30bba45` | undetermined | `sn_cmpnt_builder` |
| UX Macroponent Definition | Preset | `sys_ux_macroponent_2501706843324210eeba83020cb8f2e7` | undetermined | `sn_preset_builder` |
| UX Macroponent Definition | Controllers | `sys_ux_macroponent_c534059743e20210eeba83020cb8f21b` | undetermined | `sn_cntrl_builder` |
| UX Screen | UI interactions | `sys_ux_screen_38256816b7002210d89318075e11a94f` | active | `sn_interaction_bui` |
| UX Screen | Controllers | `sys_ux_screen_8134059743e20210eeba83020cb8f21e` | active | `sn_cntrl_builder` |
| UX Screen | Preset | `sys_ux_screen_3d01f06843324210eeba83020cb8f23a` | active | `sn_preset_builder` |
| UX Screen | Components | `sys_ux_screen_a7c4290878d02210f877078ac30bba55` | active | `sn_cmpnt_builder` |

`sys_upgrade_history_log.reason` on each row: "Skipping because file already exists with a different scope: update/<file_name>.xml". [PDI]

What this means: the UI Builder package ships 4 pages (macroponent and screen) that also belong to 4 other store apps on the instance: UI interaction builder, component builder, preset builder and controller builder. The row on the instance is in the other app's scope, so the installer does not load the UI Builder copy. [PDI]
The 8 rows on the instance were last changed by the vendor between 2025-09 and 2026-04. We did not edit them. [PDI]
So a clean update of UI Builder leaves 8 rows with `resolution_status=not_reviewed`. An admin who looks at the skipped list will see them, and they need no work. [PDI]

## 2. What a UI Builder minor update ships and changes

Counts are log rows on the 78 app rows. One record can have two log rows when its app was loaded twice. [PDI]
Columns: Inserted / Updated with `changed=true` / Updated with `changed=false` / Unchanged / Skipped Error.

### 2.1 UX and UI Builder tables

| Table | Ins | Upd changed | Upd same | Unchanged | Skipped |
|---|---|---|---|---|---|
| `sys_ux_lib_component_attr` | 0 | 0 | 653 | 436 | 0 |
| `sys_ux_lib_asset` | 2 | 90 | 278 | 432 | 0 |
| `sys_ux_lib_component_m2m_asset` | 0 | 0 | 218 | 254 | 0 |
| `sys_ux_event` | 0 | 0 | 297 | 99 | 0 |
| `sys_ux_macroponent` | 0 | 0 | 205 | 182 | 4 |
| `sys_ux_lib_component` | 0 | 116 | 57 | 179 | 0 |
| `sys_ux_macroponent_rule` | 0 | 0 | 65 | 65 | 0 |
| `sys_ux_client_script` | 0 | 0 | 105 | 2 | 0 |
| `sys_uib_toolbox_component` | 0 | 0 | 44 | 24 | 0 |
| `sn_ui_builder_props_config` | 0 | 0 | 51 | 0 | 0 |
| `sys_uib_screen_test_values` | 2 | 0 | 30 | 1 | 0 |
| `sys_uib_search_facet_item` | 0 | 0 | 14 | 14 | 0 |
| `sys_ux_screen` | 0 | 0 | 22 | 0 | 4 |
| `sys_ux_page_property` | 0 | 0 | 21 | 0 | 0 |
| `sys_ux_app_route` | 0 | 0 | 20 | 0 | 0 |
| `sys_ux_screen_type` | 0 | 0 | 20 | 0 | 0 |
| `sys_ux_lib_component_slot` | 0 | 0 | 8 | 7 | 0 |
| `sys_ux_data_broker_transform` | 0 | 0 | 5 | 5 | 0 |
| `sys_ux_interface` | 0 | 0 | 5 | 5 | 0 |
| `sys_uib_config_component` | 0 | 0 | 5 | 5 | 0 |
| `sys_ux_data_broker_rest` | 0 | 0 | 5 | 3 | 0 |
| `sys_ux_macroponent_type` | 0 | 0 | 8 | 0 | 0 |
| `m2m_theme_style` | 0 | 0 | 7 | 0 | 0 |
| `sys_ux_page_registry` | 0 | 0 | 6 | 0 | 0 |
| `sys_ux_keyboard_shortcut` | 0 | 0 | 3 | 3 | 0 |
| `sys_ux_keyboard_shortcut_definition` | 0 | 0 | 3 | 3 | 0 |
| `sys_ux_page` | 0 | 0 | 4 | 0 | 0 |
| `sys_ux_page_element` | 0 | 0 | 4 | 0 | 0 |
| `sys_ux_applicability_m2m_screen` | 0 | 0 | 4 | 0 | 0 |
| `sys_ux_app_config` | 0 | 0 | 3 | 0 | 0 |
| `sys_ux_component_preset` | 0 | 0 | 3 | 0 | 0 |
| `sys_ux_controller` | 0 | 0 | 2 | 1 | 0 |
| `sys_ux_data_broker_proxy` | 0 | 0 | 1 | 1 | 0 |
| `sys_uib_search_facet` | 0 | 0 | 1 | 1 | 0 |
| `sys_ux_style` | 0 | 0 | 2 | 0 | 0 |
| `m2m_app_config_theme` | 0 | 0 | 2 | 0 | 0 |
| `sys_ux_theme`, `sys_ux_extension_point`, `sys_ux_highlighted_value_config`, `sys_ux_m2m_highlighted_value_config` | 0 | 0 | 1 each | 0 | 0 |

### 2.2 Platform tables

| Table | Ins | Upd changed | Upd same | Unchanged |
|---|---|---|---|---|
| `sys_embedded_tour_step` | 0 | 0 | 188 | 0 |
| `sys_embedded_tour_element` | 0 | 0 | 167 | 0 |
| `sys_embedded_tour_guide` | 0 | 0 | 11 | 0 |
| `db_image` | 102 | 0 | 11 | 62 |
| `sys_ws_operation` (Scripted REST resource) | 0 | 0 | 98 | 95 |
| `sys_ws_query_parameter_map` | 0 | 0 | 39 | 40 |
| `sys_ws_query_parameter` | 0 | 0 | 23 | 19 |
| `sys_ws_definition` | 0 | 0 | 2 | 1 |
| `sys_security_acl` | 0 | 78 | 28 | 82 |
| `sys_security_acl_role` | 0 | 3 | 19 | 3 |
| `sys_security_attribute` | 0 | 0 | 2 | 2 |
| `sys_script_include` | 0 | 63 | 7 | 63 |
| `sys_module` (EcmaScript module) | 0 | 25 | 0 | 25 |
| `sys_script` (business rule) | 0 | 1 | 1 | 1 |
| `sys_script_client` | 0 | 1 | 0 | 1 |
| `sysevent_register` | 0 | 0 | 51 | 54 |
| `sysevent_script_action` | 0 | 0 | 51 | 53 |
| `sys_scope_privilege` | 0 | 0 | 48 | 51 |
| `sys_development_permission` | 0 | 0 | 91 | 0 |
| `sys_app` | 0 | 0 | 0 | 75 |
| Field Label (`sys_documentation`) | 0 | 50 | 0 | 50 |
| Dictionary (`sys_dictionary`), on app rows | 0 | 0 | 0 | 49 |
| `sys_db_object`, on app rows | 0 | 0 | 0 | 11 |
| `sys_ui_policy_action`, `sys_ui_section`, `sys_ui_policy`, `sys_ui_action`, `sys_ui_action_role`, List Layout | 1 (`sys_ui_action_view`) | 0 | 35 | 19 |
| `sys_graphql_resolver`, `sys_graphql_resolver_mapping`, `sys_graphql_schema` | 0 | 0 | 25 | 0 |
| `sys_suggestion_reader_group` and its m2m | 0 | 0 | 19 | 0 |
| Conversation and AI Search tables (`sys_cs_*`, `sys_cb_*`, `ais_*`, `sys_search_*`) | 0 | 0 | 33 | 0 |
| `sys_amb_processor`, `sys_relationship`, `sys_ui_message`, `sys_app_module`, `sys_user_role_contains`, `sys_highlighted_value*`, `usageanalytics_count_cfg`, `sn_udc_file_taxonomy_builder*`, glidefix | 0 | 0 | 26 | 4 |

There is no `sys_properties` row in the batch log. [PDI]

### 2.3 What really changed (`changed=true`, 429 rows on app rows)

| What | Rows | Notes |
|---|---|---|
| `sys_ux_lib_component` | 116 | The editor's own components: about 35 `sn-uibtk-props-pane*`, about 27 `sn-uibtk-site-map*`, about 14 `sn-uibtk-events-pane*`, 12 `sn-uibtk-toolbox*`, 9 `sn-ui-builder*` (for example `sn-ui-builder-layout-update-wizard`, `sn-ui-builder-create-override-dialog`), and others. No `now-*` page component is in the list. |
| `sys_ux_lib_asset` | 90 changed, 2 inserted | Bundles and source maps: `sn-ui-builder`, `@devsnc/uibtk-api`, `@devsnc/sn-uibtk-props-pane`, `@devsnc/sn-uibtk-site-map`, `@devsnc/sn-uibtk-create-page`, `@devsnc/ux-rules-engine/29.4.0`, and shared libraries (lodash, moment, buffer and others). New: `uuid/10.0.0/index` and its map. |
| `sys_security_acl` | 78 | 17 distinct names, all in `sn_uibtk_api`. ACLs on `sys_uib_builder_context`, `sys_uib_bundle_extension`, `sys_uib_hook`, `sys_uib_search_facet`, `sys_uib_search_facet_item`, `sys_uib_search_facet_item_m2m_element`, `sys_ux_macroponent_rule`, `sys_ux_diagnostic_rule`, `sys_ux_diagnostic_rule_dismiss`, `sys_ux_diagnostic_rule_m2m_document`, "UI Builder Any Logged in User", `now.dummy.*`, and 5 ACLs named by a sys_id. |
| `sys_security_acl_role` | 3 | `now.dummy.*.canvas_user`, and `ui_builder_admin` and `delegated_developer` on one ACL named by a sys_id. |
| `sys_script_include` | 63 | All in `sn_uibtk_api`. The server classes of the builder API: `Macroponent`, `Screen`, `ScreenCollection`, `AppRoute`, `AppConfig`, `Experience`, `Page`, `PageProperty`, `ClientScript`, `UXEvent`, `Controller`, `ControllerPreset`, `ComponentPreset`, `ExtensionPoint`, `UIBTemplate`, `UIBHook`, `BundleExtensions`, `ACL`, `ACLRole`, `VersionsHandler`, `Text2ExperienceGeneration`, `AutoReflowRule`, `AdaptiveMacroponentVariant` and 40 more. Full list in `reads/browser_log_aggregates.json`. |
| `sys_module` | 25 | Server modules of `@devsnc/uibtk-api/30.1.3` (folders `rules`, `data-brokers`, `presets`, `events`, `clientScripts`) and `@devsnc/ux-rules-engine/29.4.0`. |
| Field Label | 50 | Labels of 9 tables and their fields: UX Diagnostic Rules, UX Diagnostic Rule Dismiss, UX Diagnostic Rule Subscription, UX Macroponent Rules, UI Builder Search Facet, UI Builder Search Facet Item, UI Builder Search Facet Item Elements, UI Builder Hook, Bundle Extension. |
| `sys_script` (business rule) | 1 | "Extract translations from UIB Hook" in `sn_uibtk_api`. |
| `sys_script_client` | 1 | "Setup based off Target Type" in `sn_uibtk_api`. |
| `sys_db_object` and `sys_dictionary` (batch row) | 9 + 50 | All for `sn_uibtk_api`. The first row is the table "UI Builder Search Facet Item Elements". The 9 tables match the 9 tables of the Field Label rows. |

Notable points: [PDI]

- No dictionary row of `sys_ux_macroponent` is in the log. That table belongs to the platform, not to these store apps.
- No new `sys_uib_toolbox_component` row. 44 were loaded again without a change.
- No new and no changed business rule on a `sys_ux_*` table. The one changed business rule is on the UI Builder hook.
- No deleted record. `disposition` 3 has 0 rows, and `sys_metadata_delete` has 0 rows made in the batch window.
- Inserted rows: 102 `db_image` (for example `device-composition.svg`, `conditional-renderer.svg`, `wn-homepage-favorites.svg`, `uib_ui_interactions.svg`), 2 `sys_ux_lib_asset`, 2 `sys_uib_screen_test_values`, 1 `sys_ui_action_view`.

### 2.4 The update keeps the vendor's time stamps

Only 6 `sys_metadata` rows have `sys_updated_on` inside the batch window: 2 new `sys_ux_lib_asset` rows in `sn_ui_builder` (updated by `tectonic`), 3 `sys_properties` rows of `sn_appclient`, and 1 `sys_ui_list` row. [PDI]
No `sys_ux_macroponent` row has `sys_updated_on` in the window. [PDI]
The script include `VersionsHandler` in `sn_uibtk_api` has `changed=true` in the log, but its `sys_updated_on` is 2024-11-21. [PDI]
So `sys_updated_on` does not show which rows an update loaded. Use `sys_upgrade_history_log`. [PDI]
We could not prove what `sys_upgrade_history_log.changed` compares. A row with `changed=true` and a 2024 time stamp does not fit a simple "the content is new" reading. [UNSURE]

The batch wrote no `sys_update_version` row. A read of `sys_update_version` for the window, and a read by `source_table=sys_upgrade_history` with the batch history ids, both gave 0 rows. [PDI]

## 3. Our own rows

| Check | Result |
|---|---|
| Batch log rows whose `target_name` or `file_name` holds "UIBM" or "uibm" | 0 [PDI] |
| Batch log rows that hold "Service Operations", "sn_sow" or "300ee079" | 0 [PDI] |
| `sys_metadata` rows on `sys_ux_*` and `sys_uib_*` tables with a name that starts with "UIBM", made before the batch | 101 (79 in `global`, the rest in `x_906694_*` scopes) [PDI] |
| Of these, rows with `sys_updated_on` inside the batch window | 0 [PDI] |
| `sys_ux_page_property` `chrome_footer` on Service Operations Workspace (sys_id 300ee07983b01310d6401665eeaad3ff) | Scope `x_906694_tt10`, `sys_mod_count` 0, `sys_updated_on` 2026-11-27 06:00:56. Not touched. [PDI] |
| Service Operations Workspace `sys_ux_page_registry` aa881cad... and `sys_ux_app_config` 4d69d0ed... | `sys_mod_count` 1, last updated in 2021. Not touched. [PDI] |
| The five UIBT-14 rows in Global | They now show `sys_mod_count` 0 and `sys_updated_on` 2026-11-28 03:13:19 to 03:13:22. So they were made about 6 minutes after the batch ended. They were not on the instance during the update. [PDI] |

Customer updates on stock UX records: [PDI]

- `sys_update_xml` holds 29 rows for `sys_ux_*` records whose `sys_update_xml.application` is a store app.
- All 29 are in the update set "Default" and were made on 2026-10-05, between 22:54 and 23:50 UTC. That is the day the instance was built (the `zboot` history row is from 22:24 that day). None is ours.
- By app: `sn_aisearch_global` 16, `sn_sow` 5, `sn_hr_sp` 2, and 1 each for `sn_agent_workspace`, `sn_sow_itsm_common`, `sn_sow_inc`, `sn_interaction_bui`, `sn_cmdb_ws`, `sn_itam_workspace`.
- None of these 9 apps was in the batch. So the batch did not meet a customized stock record, and the "skip the customized record" rule was not tested by this update.
- One of them is close: `sys_ux_page_property_ea86ebb8553f83102ca070799200e833` (`featureRoutes`, app `sn_interaction_bui`). The UI interaction builder app was not updated in the batch.

Our tests made no customer update on a row of the 63 updated apps. [PDI]

## 4. The mechanics tables on this release

### 4.1 `sys_upgrade_history` (label "System Upgrades", 38 fields)

254 rows. The oldest is from 2026-10-05. [PDI]

| `history_type` | Label | Rows |
|---|---|---|
| `application` | Application | 111 |
| `update_set` | Update Set | 91 |
| `plugin` | Plugin | 46 |
| `batch_install` | Batch Install | 5 |
| `zboot` | Zboot | 1 |
| `upgrade` | Upgrade | 0 |
| `source_control` | Source Control | 0 |

Other choice fields: `optimization_mode` (`none`, `hash_lookup`, `change_list`), `summary_complete_status` (`waiting`, `calculating`, `complete`). [PDI]
Counter fields: `changes_processed`, `changes_applied`, `changes_skipped`, `added`, `updated`, `deleted`, `unchanged`, `skipped`, `skipped_error`, `skipped_manual_merge`, `skipped_apply_once`, `skipped_and_different`, `skipped_and_not_different`, `updated_and_different`, `updated_and_not_different`, `copies_to_review`, `auto_resolved`, `summary`. [PDI]
Reference fields: `update_set`, `tracker` (`sys_execution_tracker`), `task_board` (`vtb_board`), `upgrade_plan_history`, `document_id`. [PDI]
Example row: section 1.1.

### 4.2 `sys_upgrade_history_log` (label "Upgrade Details", 33 fields)

42,642 rows on the instance. [PDI]

Fields: `upgrade_history`, `disposition` (integer), `type` (string, the label of the file type), `target_name`, `file_name`, `file_path`, `reason`, `changed` (boolean), `change_type`, `resolution_status`, `target_state`, `type_priority`, `replace_on_upgrade`, `plugin`, `payload`, `payload_diff`, `comments`, `order`, `load_duration`, `application_category`, `claim_status`, `auto_resolved_from_id`, `resolved_from_table`, `sys_source_table` (reference to `sys_app_file_type`), `update_set`, `sys_recorded_at`. [PDI]
`type` has no choice list. It holds text such as "UX Macroponent Definition", "UX Screen", "Access Control". [PDI]

`sys_upgrade_history_log.disposition` choices: [PDI]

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

Other choices: [PDI]

| Field | Values |
|---|---|
| `resolution_status` | `not_reviewed` (Not Reviewed), `reviewed` (Reviewed), `reviewed_retained` (Reviewed and Retained), `reviewed_merged` (Reviewed and Merged), `reviewed_reverted` (Reviewed and Reverted), `always_retain` (Always Retain) |
| `change_type` | `not_evaluated`, `code` (Code changed), `no_code` (Code unchanged), `undetermined` (Unable to determine) |
| `target_state` | `active`, `inactive`, `undetermined` |
| `type_priority` | 1 to 5 |
| `changed` | boolean, no choices |

Use of the values on this instance, all 42,642 rows: [PDI]

| `disposition` | Rows | Where |
|---|---|---|
| 1, 2, 7 | 41,655 | everywhere |
| 6 Not Found | 865 | `sn_build_agent` 586, `sn_aixf` 155, `sn_aiux_builder` 61 + 61, `sn_collab_request` 2 |
| 10 Skipped Manual Merge | 83 | `sn_build_agent` 61, `sn_aiux_builder` 11 + 11 |
| 12 Not Latest | 10 | `sn_build_agent` 2, `com.glide.creator_studio.global` 4, `sn_aes_mobile` 4 |
| 3 Deleted | 9 | `com.glide.ai_experience` 5, a batch install of 2026-11-07 2, `sn_creatorstudio` 1, our `x_906694_uibm_a` 1 |
| 9 Skipped Error | 9 | `sn_ui_builder` 8 (section 1.3), `sn_workspace_sta_0` 1 |
| 11 Skipped Apply Once | 8 | `com.glide.creator_studio.global` 4, `sn_aes_mobile` 4 |
| 4 Skipped | 3 | `sn_build_agent` 2, `sn_aixf` 1 |

Example of a row that waits for a review: `disposition=10`, `type` "System Property", `target_name` `sn_build_agent.tier_override`, `file_name` `sys_properties_b826aa598b78410496af923119c9c3ad`, `reason` "Property sn_build_agent.tier_override already exists and is private", `resolution_status=not_reviewed`. [PDI]
`resolution_status=not_reviewed` is on 83 rows: 72 of the 83 rows with `disposition` 10, all 9 rows with `disposition` 9, and 2 of the 3 rows with `disposition` 4. Rows with `disposition` 3, 6, 11 and 12 have an empty `resolution_status`. [PDI]

### 4.3 Other tables

| Table | Rows and example |
|---|---|
| `sys_upgrade_state` (label "Upgrade State") | More than 141,000 rows. Fields: `name`, `key`, `order`, `sys_package`. The SDK user can read only `sys_id`. [PDI] |
| `sys_store_app` | Version fields: `version`, `latest_version`, `assigned_version`, `build_version`, `assigned_build_version`, `update_available`, `install_date`, `update_date`, `last_installed_from`, `auto_update`. Example: `sn_ui_builder` has `version` 30.1.12, `latest_version` 30.1.12, `assigned_version` 30.1.12, `update_available` true, `install_date` 2026-10-05 23:17:12, `update_date` 2026-11-28 03:07:07, `last_installed_from` `out_of_band`. `sn_uibtk_api`: 30.1.3 in all three fields, `update_available` true. `sn_uibtk_site_map`: 30.1.1, `update_available` true. [PDI] |
| `sys_app_version` | The list of versions that the store offers. 44 fields, such as `scope`, `version`, `publish_date`, `block_install`, `indicators`, `dependencies`. The rows were made again at 2026-11-28 03:00:58, about 100 seconds before the batch. There is no row for `sn_ui_builder` or `sn_uibtk*` now, because no newer version is on offer. Example row: `x_lsmcb_sca` "Service Connector" 2.5.2. [PDI] |
| `sys_metadata_delete` | Fields: `sys_metadata`, `sys_db_object`, `sys_parent`, `sys_update_version`, `sys_audit_delete`, `sys_scope_delete`. 0 rows from the batch window. 12 rows on `sys_ux_*` and `sys_uib_*` tables since 2026-11-27, all from our tests. Example: `sys_ux_client_script_aeae419683b41710d6401665eeaad351` "button_1/now_default/label", scope `global`, 2026-11-28 21:42:59. [PDI] |
| `sys_upgrade_metric` | Timing of one install. Example: `upgrade_type` "Plugin", `upgrade_file` `x_906694_uibm_tg`, `duration` 4478. [PDI] |
| `sys_upgrade_skipped_record_rule` (label "Upgrade Skipped Record Rules") | Rules that set the review answer for a skipped record. Example: "Retain incident_take_me_to_the_incident email script record", `table` `sys_upgrade_history_log`, `action` 1, with a `condition` on `file_name`. None is about a `sys_ux_*` file in the sample. [PDI] |
| `sys_upgrade_blame`, `sys_upgrade_manifest`, `sys_upgrade_app_version_history`, `sys_copied_base_upgrade_log_mapping`, `upgrade_history_task` | 0 rows. [PDI] |
| Migration tables in UX scopes | `sys_db_object` has no table with `ux_migrat` or `uib_migrat` in its name. The only migration table near UX is `sn_cmdb_ws_config_migration_mapping` (CMDB Workspace). [PDI] |
| `sys_uib_hook` (label "UI Builder Hook", scope `sn_uibtk_api`) | This is the UI Builder notice table. 1 row. `hook_type` `NOW_MODAL#DUPLICATE_POPUP`, `context_table_name` `sys_ux_screen`. The `hook_payload` message is: "Duplicated variants will not automatically receive upgrades. Instead, you can configure the variants in the admin center for the latest, upgrade safe options." with a button "Go to SOW Admin Center". The row is in a Service Operations Workspace scope. [PDI] |
| `sys_ux_macroponent_rule` (extends `sys_ux_diagnostic_rule`) | The rules behind the issues badge. Example: "Too many data brokers on the page", `severity` warning, `builder_context` `page_builder`. [PDI] |
| `sys_ux_diagnostic_rule_dismiss`, `sys_uib_bundle_extension`, `sys_uib_search_facet*` | Other tables of `sn_uibtk_api`. `sys_uib_bundle_extension` has 0 rows. [PDI] |

## 5. Earlier upgrades on this instance

The instance has no family upgrade and no patch in its history. There is one `zboot` row from 2026-10-05 (`to_version` `glide-brazil-08-25-2026__patch1-09-21-2026_10-05-2026_1244`) with all counters at 0 and no `upgrade` row. [PDI]
So the history holds only app installs, plugin activations and update sets. [PDI]

`sys_upgrade_history_log` rows on `sys_ux_*` and `sys_uib_*` files before the batch: [PDI]

| `disposition` | Rows |
|---|---|
| 1 Inserted | 723 |
| 2 Updated | 556 |
| 7 Unchanged | 8441 |
| All skipped, deleted, reverted or not-found kinds | 0 |
| Total | 9720 |

The largest groups: plugin `com.glide.creator_studio*` on 2026-11-07 (3253 Unchanged), `sn_creatorstudio` (255 Unchanged), `sn_collab_request` (238 Unchanged, 2 Updated, 2 Inserted), `sn_sns` (115 Updated, 33 Inserted), `sn_build_agent` (117 Unchanged), and our own update sets and Fluent installs of 2026-11-27 and 11-28. [PDI]

In the whole history, the only flagged rows on UX tables are the 8 rows of section 1.3. [PDI]

## 6. What the reads say about `monograph/ch16-lifecycle.md`

### Confirmed

| Section | Statement | Evidence |
|---|---|---|
| 16.9.7 | One batch call updated 63 packages, with the versions in the table. | 1 `batch_install` row and 78 `application` rows; `sys_store_app.version` is 30.1.12, 30.1.3 and 30.1.1. [PDI] |
| 16.9.7 | `sys_store_app.update_available` still shows `true` after the update. | Still `true` on 2026-11-28 for all three apps we read, with `version` = `latest_version` = `assigned_version`. [PDI] |
| 16.9.7 | A hand-made page from before the update still runs. | No UIBM row is in the log, and none has a time stamp from the batch. [PDI] |
| 16.9.1 | Components upgrade by themselves; the Store delivers some components. | 116 `sys_ux_lib_component` rows and 90 `sys_ux_lib_asset` rows changed in a store update with no family upgrade. [PDI] |
| 16.9.3 | "In a customer's own app nothing was shipped, so no upgrade changes it." | 101 UIBM rows in Global and in our scopes; 0 touched. [PDI] |
| 16.8.2 | `sys_store_app` returned HTTP 403 through the Table API. | Still 403 for now-sdk. [PDI] |

### Refined

| Section | Statement | What the reads add |
|---|---|---|
| 16.9.2 | "An upgrade skips a shipped page or component that the customer changed. The upgrade flags the record." | The flag is a `sys_upgrade_history_log` row with `disposition` 4 (Skipped) or 10 (Skipped Manual Merge) and `resolution_status=not_reviewed`. This batch had 0 such rows, because no customized stock record was in the 63 apps. The rule itself was not tested. [PDI] |
| 16.9.2 | (same) | A clean update still leaves flagged rows. 8 rows have `disposition` 9 (Skipped Error) and `resolution_status=not_reviewed`. The cause is that two ServiceNow apps ship the same file. A reader should not take every `not_reviewed` row as a sign of a customer change. [PDI] |
| 16.9.6 | "Our Fluent install wrote `sys_update_version` rows with `source_table=sys_upgrade_history`. So the platform treats an app install as an upgrade step." | A store update also makes `sys_upgrade_history` rows (`history_type=application`). But it wrote 0 `sys_update_version` rows. So the version rows are not a general mark of an install. [PDI] |
| 16.9.7 | "Compare the version fields." | The fields are `sys_store_app.version`, `sys_store_app.latest_version` and `sys_store_app.assigned_version`, and `sys_store_app.update_date` holds the time of the update. `sys_upgrade_history.from_version` is "n/a" and does not help. [PDI] |
| 16.9.1 | "The UI Builder landing page loads slowly after an upgrade." | The update loaded 90 changed bundle assets and 116 changed components. This fits a cold cache, but we did not measure the load time. [PDI] [UNSURE] |
| 16.9.3 | "When ServiceNow updates the original, the original gets the update. The duplicate does not." | The instance holds a UI Builder notice that says the same in the product: `sys_uib_hook` with `hook_type` `NOW_MODAL#DUPLICATE_POPUP`. [PDI] |
| 16.9.3 | "New pages inside a shipped workspace add little technical debt." | Not tested by this batch. Service Operations Workspace was not one of the 63 apps, and the UIBT-14 rows on the instance were made after the batch. [PDI] |
| 16.8.2 | `sys_store_app` and `sys_package` return 403. | An `admin` browser session can read `sys_store_app` and `sys_upgrade_history_log` through the Table API. The 403 belongs to the SDK user. [PDI] |
| 16.9.1 | "A family upgrade brings the store version that was current at that time." | Not testable here. The instance has only a `zboot` row and no `upgrade` row. [PDI] |

### Contradicted

Nothing in sections 16.8 and 16.9 is contradicted by the reads. [PDI]

One statement in the task brief does not match the instance: the five UIBT-14 rows were not on the instance before the update. They carry a time stamp of 03:13 UTC, after the batch ended at 03:07 UTC. [PDI]

### New facts that the chapter does not have

- A minor UI Builder update is a code update. It changes editor components, bundles, script includes, server modules, ACLs and labels. It changes no page record. [PDI]
- "Updated" in the log does not mean "changed". 3158 of 3585 "Updated" rows have `changed=false`. [PDI]
- An update keeps the vendor's `sys_updated_on`. A query by time stamp does not find the loaded rows. [PDI]
- 15 of 63 apps were loaded twice in the batch. [PDI]
- The update deleted nothing. [PDI]
- The diagnostic rules of the issues badge (section 16.14.1) are records in `sys_ux_macroponent_rule`, and their ACLs changed in this update. [PDI]

## Files

| File | Content |
|---|---|
| `reads/upgrade_history_all.json` | All 254 `sys_upgrade_history` rows |
| `reads/upgrade_history_since_1125.json` | 153 rows since 2026-11-25, all fields |
| `reads/browser_log_aggregates.json` | Counts and name lists from `sys_upgrade_history_log` and `sys_store_app` |
| `reads/dict_upgrade_tables.json`, `reads/choices_upgrade_tables.json` | Dictionary and choices of the mechanics tables |
| `reads/dbobj_search.json` | `sys_db_object` search for upgrade, migration and `sys_uib` tables |
| `reads/skipped8_macroponents.json`, `reads/skipped8_screens.json` | The 8 skipped records as they are on the instance |
| `reads/custxml_store_ux.json`, `reads/custxml_sow.json` | `sys_update_xml` customer updates on store UX records |
| `reads/uibt14_rows_now.json`, `reads/uibm_named_count.json`, `reads/metadata_touched_in_window.json` | Checks on our rows |
| `reads/update_version_*.json`, `reads/uv_any_recent.json`, `reads/si_versionshandler.json`, `reads/mcp_touched.json` | Time stamp and version checks |
| `reads/metadata_delete_*.json`, `reads/table_samples.txt` | Deletes and one sample row per mechanics table |
| `reads/log_batch_all.json`, `reads/store_app_try.json`, `reads/app_version_uib.json`, `reads/upgrade_state.json` | Reads that gave 403 or 0 rows |
