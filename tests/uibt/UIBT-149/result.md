# UIBT-149: Read-only sweep 4, catalogue rows

- Date: 2026-11-28
- Instance: dev435256 (personal developer instance). Read-only. Nothing was written to the instance and nothing was saved in UI Builder.
- Tools: `now-sdk query <table> -a pdi` only. No browser. Raw answers are in `tests/uibt/UIBT-149/reads/` (`<name>.json`; `cnt_<name>.json` are the row counts; a `.err` file is kept only where the read failed).
- Earlier results: `notes/instance/uibt-results-*.md` and `sweep-results-*.md` were searched for the key words of all 17 items. None of the 17 points was settled before. (UIBT-40 and UIBT-104 cover `required_translations` on write, not where translated strings live.)
- Tables that answered 403: `sys_package`, `sys_plugins`. Package names were read by dot-walk (`sys_properties.sys_package.name`) and plugin state from `v_plugin`.
- Status: 7 yes, 6 partly, 4 no.

## Summary

| U-id | Feature id | Answer in one line | settled |
|---|---|---|---|
| U-0988 | F-EDT-404 | No `sys_ux_*` or `sys_uib*` translation table exists. `required_translations` is type `json_translations` on 22 tables; its keys match the columns of `sys_ui_message` (`key`/`message`, `code`, `commented_message`). The instance has only English, so no translated UX string row could be read. | partly |
| U-0994 | F-EDT-432 | Page JSON sampled: macroponent "SOW Overview" `30f5e07453033010b288ddeeff7b1275`. The state parameter is `currentVizSelection` (json). The list binds `table`, `query`, `title`, `listView` and `listRefreshRequested`. No `evamId` address exists on that page. | yes |
| U-1009 | F-WSP-044 | The property is a choice list: `on`, `off`, `llm-off`, `llm-only`. No other shortcut property exists. That `off` hides the popup is not proven by a read. | partly |
| U-1021 | F-WSP-084 | `sys_ux_list.list_attributes` is a string of 40 characters. 0 of 111 rows hold a value, so the format cannot be read here. | no |
| U-1030 | F-WSP-134 | Other records found: tables `sys_email_draft` (+ `_recipient`, `_attachment`), `sys_email_client_configuration`, `sys_email_client_template`, `sys_email_canned_message`; two `sys_ux_screen` rows and the scope `now_email_client` macroponents. | yes |
| U-1031 | F-WSP-142 | Full shape read: `{"<sys_ux_controller sys_id>": {"controllerMacroponent": "<sys_ux_macroponent sys_id>", "controller": "<sys_ux_controller sys_id>", "defaultAliases": "gform"}}`. All three sys_ids resolved. | yes |
| U-1032 | F-WSP-144 | No tab row with a state condition exists. The record tabs are 7 `sys_ux_app_route` rows and 8 `sys_ux_screen` rows under "Record Page Tabs"; their conditions test only `parent.table` and `parent.sysId`. No major incident page is on the instance. | no |
| U-1035 | F-WSP-429 | `sys_aw_form_header` (label "Form Header", 163 rows) and `sys_aw_ribbon_setting` (label "Ribbon Setting", 5 rows) exist, with modules "Form Headers" and "Ribbon Settings" under Agent Workspace. That the Configure page menu opens them is not readable. | partly |
| U-1036 | F-WSP-148 | Names confirmed: `sys_search_context_config` (28 rows, field `search_engine`), `m2m_search_context_config_search_source` (55 rows, `order`), `sys_search_source` (48 rows, `source_table`, `condition`, `roles`). | yes |
| U-1038 | F-WSP-153 | One row: on Service Operations Workspace, type `string`, value = sys_id of the `ui_notification_route` row "Agent Workspace". What the shell does with it is not proven. | partly |
| U-1039 | F-WSP-154 | The trigger table is `sys_notification` (label "Notification", extends `sysrule`). The module "Notification Triggers" lists it. 14 content rows all point to it. | yes |
| U-1041 | F-WSP-160 | Not installed: plugin `com.glide.awa` is inactive and 0 tables start with `awa_`. | no |
| U-1042 | F-WSP-170 | Counts confirmed (94 = 16 + 35 + 31 + 11 + 1). `form_position` is a string with a choice list and no default. The cause of the value on non-Form rows cannot be read. | partly |
| U-1047 | F-WSP-282 | Resolved: three `sys_app_application` rows (Connect, Live Feed, Live Feed) and one `sys_app_module` row (Connect Chat). | yes |
| U-1049 | F-WSP-291 | No such property on the instance, and no property, preference or script include with `instance_tools` in it. Name still not confirmed. | no |
| U-1070 | F-WSP-409 | Row read: page "ATF Unified Nav" (`atf/unified`), type `boolean`, value `true`. No stored script reads `isATF`. | partly |
| U-1071 | F-WSP-416 | The table is `sys_client_interaction` (child table `sys_client_interaction_details`). The four named fields exist. 193 rows: 186 `PAGE_LOAD`, 7 `NAVIGATION`, 0 `IN-PAGE`. | yes |

## Per item

### U-0988 (F-EDT-404)
- Statement in the monograph: `ch17b-features-editor.md`, section 17b.20 Translations, F-EDT-404: "No `sys_ux_i18n` table exists on the instance. The table that holds the translated strings was not traced".
- What the read showed [PDI]:
  - `sys_db_object` with `nameLIKEtranslat^ORnameLIKEi18n` gives 9 tables; none is a `sys_ux_*` or `sys_uib*` table. The platform ones are `sys_ui_message` (label "Message"), `sys_translated_text`, `sys_translated`. A second search for `sys_ux*`/`sys_uib*` tables with "transl", "message" or "lang" gives 0 rows. So "no `sys_ux_i18n` table" is confirmed.
  - `sys_dictionary` `element=required_translations`: 22 tables have the field, all with `internal_type` = `json_translations` (for example `sys_ux_macroponent`, `sys_ux_client_script`, `sys_ux_screen`, `sys_ux_page_property`, `sys_ux_event`, `sys_ux_data_broker`, `sys_uib_toolbox_component`, `sys_declarative_action_assignment`, `par_dashboard_widget`).
  - `sys_ui_message` columns: `key`, `message`, `language`, `code`, `commented_message`, `application`. The entry keys of `required_translations` are `message`, `code`, `comment`. The shapes match.
  - `sys_language`: 1 row (`en`). `sys_ui_message` `language!=en`: 4 rows (for example sys_id `94a73484ff4231104850cb97c23bf13b`, `key` "New Tab {0}", `language` `fr`, `message` "Nouvel Onglet {0}"). No `sys_ui_message` row has `code` LIKE `.uxf.`, although macroponents store codes such as `global.uxf.8a71…3d28.167c45da83741710d6401665eeaad340.heading_1.label`. The messages of "SOW landing page header" `8df2262cb7200110b288bc16de11a90a` ("View shift schedule" and four others) have no `sys_ui_message` row.
  - Record fields are a second place: 60+ `sys_ux_*` fields have type `translated_field` or `translated_text` (for example `sys_ux_screen.name`, `sys_ux_app_route.name`, `sys_ux_macroponent.description`). `sys_translated_text` holds rows for `tablename` = `sys_uib_toolbox_component` (languages `es`, `ar`, `cs`, `de`). `sys_translated` holds 0 rows for `sys_ux*`/`sys_uib*`.
- settled: partly. The shape points to `sys_ui_message` (key = the English message, one row for each language), but with only English installed no translated row for a page string could be read.

### U-0994 (F-EDT-432)
- Statement in the monograph: `ch17b-features-editor.md`, section 17b.21.1, F-EDT-432: "The speaker shows the Service Operations Workspace landing page. The stored JSON of that page was not sampled".
- What the read showed [PDI]:
  - `sys_ux_screen` `34f5647453033010b288ddeeff7b122b` "Service desk landing page overview SNC" → `sys_ux_macroponent` `30f5e07453033010b288ddeeff7b1275` "SOW Overview" (parent "Service desk landing page" `b034cf7877410110c05d885d9f5a990f`).
  - `sys_ux_macroponent.state_properties` has 15 entries. Among them `currentVizSelection`, `previousVizSelection`, `listRefreshRequested`, all with `valueType` and `fieldType` = `json`. The name is `currentVizSelection`; 0 macroponents and 0 client scripts on the instance contain `currentVisSelection`.
  - `composition`: element `donut` maps `now_vis_extensions.NOW_VIS_WRAPPER#CLICKED` to one `CLIENT_SCRIPT` target, `sys_ux_client_script` `65f5647453033010b288ddeeff7b127e` "UpdateEvamCardStateVariables". The script builds an object (`table`, `query`, `elementId`, `recordCount`, `listView`, `groupByField`, `title`), calls `api.setState('currentVizSelection', …)` and then `api.setState('listRefreshRequested', {timestamp: …})`.
  - Element `dropdown` maps `sn_dropdown.NOW_DROPDOWN#SELECTED_ITEMS_SET` to two `CLIENT_SCRIPT` targets; script `4a6e998753300110b288ddeeff7b12be` "UpdateCurrentVizSelection" reads `previousVizSelection.elementId`.
  - Element `list_1` has `STATE_BINDING` addresses `["currentVizSelection","table"]`, `["currentVizSelection","query"]`, `["currentVizSelection","title"]`, `["currentVizSelection","listView"]` and `["listRefreshRequested"]`.
  - The text `evamId` occurs 0 times in `composition` and `data` of this macroponent. No "View all" button with a second source event is on this page.
- settled: yes. The pattern (click → one script → JSON state → list bindings → timestamp refresh) is in the stored JSON. Three details differ from the row: the name `currentVizSelection`, no `evamId` binding, and the script reads `event.context.item.value` and `event.payload`, not `event.elementId`.

### U-1009 (F-WSP-044)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.2, F-WSP-044: "`glide.uxf.lib.sn_workspace_kbs_suggestions` (`on`) controls error messages when a remap fails. One source says a property can turn the popup off; it did not name the property".
- What the read showed [PDI]: `sys_properties` `4ebf296cff3003105738ffffffffffde`: `type` = `choicelist`, `choices` = `ON=on,OFF=off,LLM-OFF=llm-off,LLM-ONLY=llm-only`, `value` = `on`, `description` = "Provide keyboard shortcut error message and suggestions when remapping fails. Empty value means ON.", package "UX Keyboard Shortcut" (`com.glide.ux.keyboard_shortcut`). A search `nameLIKEshortcut^ORnameLIKEkeyboard^ORdescriptionLIKEkeyboard shortcut` finds no other workspace shortcut property (only `glide.ui.email.send.shortcut`, an email client one).
- settled: partly. The only candidate is this same property with the value `off`. Whether `off` also hides the shortcut list popup (Cmd and /) is behaviour and was not tested.

### U-1021 (F-WSP-084)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.4, F-WSP-084: "`sys_ux_list.list_attributes`. Its format is not yet observed".
- What the read showed [PDI]: `sys_dictionary` for `sys_ux_list.list_attributes`: label "List Attributes", `internal_type` = `string`, `max_length` = 40, no default. `sys_ux_list`: 111 rows; `list_attributesISNOTEMPTY`: 0 rows. The legacy table `sys_aw_list_attribute` (fields `attribute`, `list` → `sys_aw_list`) also has 0 rows.
- settled: no. No row holds a value. Only the type (plain string, 40 characters) is new.

### U-1030 (F-WSP-134)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.5, F-WSP-134: "`sn_agent_workspace.email_client.version` (2 on dev435256). Other records: not yet observed".
- What the read showed [PDI]:
  - Property `cb071d833b320010c869c2c703efc4d9`: `value` = `2`, `type` = `string`, description "Determines which version of the Email Client is used in Workspace", package "Email Client" (`com.glide.email_client`).
  - Tables (`sys_db_object`): `sys_email_draft` ("Email Draft"; rows exist with `state` = `in_progress`, `target_table` = `incident`), `sys_email_draft_recipient`, `sys_email_draft_attachment`, `sys_email_client_configuration` (1 row, "Default", `71357392575023007f004758ef94f92b`), `sys_email_client_template`, `sys_email_client_from_address`, `sys_email_canned_message` ("Quick Message").
  - Pages: `sys_ux_screen` `ce658c55531230108e4dddeeff7b125f` "Draft Email Page SNC" (`screen_condition` = `table=sys_email_draft`, macroponent "Compose Email" `b07e59fe7743501033809b306910610c`) and `27a43204eb3202103890ddde2352281a` "Preview Email Page SNC" (`table=sys_email`, macroponent "Preview Email" `2c7542b27703101033809b30691061fc`), both screen type Record of Service Operations Workspace.
  - Components in scope `now_email_client`: "Email composer" `1b22584e9eef62e459e90fa9ec495a4f`, "Email composer (mini)" `25b8c27c088c35b9dcfe6524477d0342`, "Email viewer", "Email quick messages".
  - Related property: `glide.email_client.configurable_send_enabled` (empty; "tables where send button will be configured via UIB").
- settled: yes. The records are named. Drafts are `sys_email_draft` rows. The modeless dialog and the auto-save are behaviour and were not tested.

### U-1031 (F-WSP-142)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.5, F-WSP-142: "`glide.uxf.ux_controller.override.mapping` (JSON; scope `sn_record_page`). It maps the record controller to a controller macroponent. The full shape is not yet observed".
- What the read showed [PDI]: `sys_properties` `f9ac6df2773211105d7bcaed3c5a99b9`, `type` = `string`, scope `sn_record_page` ("Record Page Resources"), description "UI Controller override mapping details of Record controller and its Macroponent details". Whole value:
  `{"0c3568c75bee0110d78e9e7fb681c784" : {"controllerMacroponent": "67ee2538534501108135ddeeff7b121b", "controller":"029f04e053610110ac9bddeeff7b1294", "defaultAliases":"gform"}}`
  - Key `0c3568c7…` = `sys_ux_controller` "UI Controller Record Page" (scope `sn_record_page`; its own `controller_macroponent` = "Record Page" `b3e357f15b210110d78e9e7fb681c7d4`).
  - `controller` `029f04e0…` = `sys_ux_controller` "Form" (scope `sn_now_record_form`).
  - `controllerMacroponent` `67ee2538…` = `sys_ux_macroponent` "Form Controller", which is also `sys_ux_controller.controller_macroponent` of "Form".
  - `defaultAliases` = `gform`.
- settled: yes. One key for each overridden controller; the value names the replacing controller, its macroponent and a default alias.

### U-1032 (F-WSP-144)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.5, F-WSP-144: "The record shows four to six tabs, by state. Records: not yet observed".
- What the read showed [PDI]:
  - Service Operations Workspace record page: `sys_ux_screen` `ddd9404843fa2110f20fff53e9b8f2bf` "SRP Record" → macroponent `c5d9c00443fa2110f20fff53e9b8f2d0`, with a tab set element `record_page_tabs`.
  - 7 `sys_ux_app_route` rows have `parent_macroponent` "Record Page Tabs": `details` (order 100), `related_list_collection` (110), `related_list` (200), `related_items` (300), `incident-overview` (0), `business-process-overview` (0), `sow-playbook` (1000).
  - 8 `sys_ux_screen` rows under them. Their `screen_condition` values: `parent.table=incident^parent.sysId!=-1` (Incident Overview SNC `b54d88d57341301045216238edf6a71c`), `parent.table=cmdb_ci_business_process^parent.sysId!=-1`, `parent.sysId!=-1`, `parent.table!=sn_cmdb_ws_group_query_metadata`, or empty.
  - `sys_ux_screen` with `screen_conditionLIKEmajor^ORnameLIKEmajor incident^ORscreen_conditionLIKEstate`: only 2 rows, both of a CMDB de-duplication page. `sys_ux_macroponent` with a name like "major incident": 0 rows.
- settled: no. The instance has no major incident page and no tab condition on `state`. The read shows only the mechanism that could do it (`sys_ux_screen.screen_condition` on tab screens, with `parent.*` fields). The count "four to six" stays a video claim.

### U-1035 (F-WSP-429)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.5, F-WSP-429: "The sources do not name the tables behind Form header and Ribbon. They are likely `sys_aw_form_header` and `sys_aw_ribbon_setting`".
- What the read showed [PDI]:
  - `sys_db_object`: `sys_aw_form_header` label "Form Header", 163 rows; fields `table`, `workspace` (→ `sys_aw_master_config`), `primary_field`, `subheading`, `secondary_fields`, `header_image`, `show_live_presence`, `hide_tags`, `show_view_switcher`, `order`, `specificity`, `active`. Child table `sys_aw_form_header_secondary_values`.
  - `sys_aw_ribbon_setting` label "Ribbon Setting", 5 rows (all `table` = `cmdb_ci`); fields `name`, `table`, `workspace`, `component` (→ `sys_aw_ribbon_component`), `attrs`, `width`, `order`, `is_inheritable`, `experience_restricted`, `active`.
  - `sys_app_module`: "Form Headers" and "Ribbon Settings" under the application "Agent Workspace"; "Workspace Form Headers" and "Workspace Ribbon Settings" under "Workspace Experience"; "UX Form Header" and "UX Ribbon Setting" under "Now Experience Framework".
- settled: partly. Both tables exist with the matching labels and Agent Workspace modules. That the items of the legacy Configure page menu open these tables cannot be proven by a row read.

### U-1036 (F-WSP-148)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.6, F-WSP-148: "A search application record with a search engine, and many-to-many rows to search sources. The table names are not confirmed".
- What the read showed [PDI]:
  - `sys_search_context_config` (label "Search Application Configuration"), 28 rows. Field `search_engine` (choice; values seen `zing`, `ai_search`, empty), `search_profile` (→ `ais_search_profile`), `name`. The module "Search Applications" (`sys_app_module` `b1f698495b0210100977ca225681c770`) lists this table.
  - `m2m_search_context_config_search_source` (label "Application Search Sources"), 55 rows. Fields `search_context_config`, `source` (→ `sys_search_source`), `order` (decimal).
  - `sys_search_source` (label "Search Source"), 48 rows. Fields `name`, `source_table`, `condition`, `roles` ("Can Read Roles"), `group`, `active`.
  - Example: "Service Operations Workspace Search Config" `f1633693c3733010965e070e9140dd13` (`zing`) has sources Incidents 100, Change Requests 200, Change Tasks 300, Problems 400, Problem Tasks 500, Requests 600, Catalog Tasks 700, Users 800, Knowledge 900. A second row "[AIS] Service Operations Workspace Search Config" `52d4697943a151103084a921eab8f2d9` uses `ai_search`.
- settled: yes.

### U-1038 (F-WSP-153)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.6, F-WSP-153: "The page property `chrome_notification_uiRoute` also exists; the documents leave its description unfinished".
- What the read showed [PDI]: `sys_ux_page_property` `nameLIKEnotification`: 2 rows on the whole instance. (1) `b705ef1c531230108b91ddeeff7b12ad`, `name` = `chrome_notification_uiRoute`, page "Service Operations Workspace" (`sow`), `type` = `string`, `value` = `cb1af195872023002941b53046cb0b4e`. `sys_metadata` resolves that sys_id to a `ui_notification_route` row named "Agent Workspace". The table has 2 rows; the other is "Next Experience Route" `bccd1214533201107cd3ddeeff7b1289`, which all 14 `sys_notification_next_experience_content.route` values use. (2) `ws_active_notification` = `true` (boolean) on "Agent Workspace". The same page's `chrome_header` (`eeadd1bd7380301045216238edf6a70b`) has `privatePage.notificationsEnabled` = `true`.
- settled: partly. The value is the sys_id of a notification route row. So the property most likely tells the shell which route's notifications the workspace shows. That effect was not tested.

### U-1039 (F-WSP-154)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.6, F-WSP-154: "A notification with a `sys_notification_next_experience_content` row (`notification`, `message_heading`, `message`, `route`, `is_default`, `use_action`, `active`) … The trigger table name is not confirmed".
- What the read showed [PDI]:
  - `sys_notification_next_experience_content` extends `sys_notification_content`. `sys_notification_content.notification` is a reference to `sys_notification`. `sys_notification` has the label "Notification" and extends `sysrule`; 28 rows. Its fields include `table`, `condition`, `action_insert`, `action_update`, `event`, `recipient_users`, `recipient_fields`, `triggered_by`.
  - `sys_app_module` "Notification Triggers" exists twice (applications "Workspace Experience" `08709793534233004cb4ddeeff7b12c7` and "Agent Workspace"); both have `name` = `sys_notification`.
  - 14 content rows; every `notification.sys_class_name` = `sys_notification`. Example `6b6d1ed0533201107cd3ddeeff7b120e`: notification "Demo next experience" (`table` = `incident`), `message_heading` = `${number} changed`, `message` = `Short description: ${short_description}`.
  - Field homes: `notification`, `name`, `is_default`, `active` are on the parent `sys_notification_content`. `message_heading`, `message` (both type `email_script`), `route`, `use_action`, `action_name`, `action_payload` are on the child table. The row list in the monograph lacks `action_name` and `action_payload`.
- settled: yes. The trigger table is `sys_notification`. The bell badge and the toast are behaviour and were not tested.

### U-1041 (F-WSP-160)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.6, F-WSP-160: "Advanced Work Assignment records. Table names: not yet observed".
- What the read showed [PDI]: `sys_db_object` `nameSTARTSWITHawa_`: 0 rows. `nameLIKEawa^ORlabelLIKEWork Assignment^ORlabelLIKEService Channel^ORlabelLIKEPresence`: only `sys_user_presence` and `sys_amb_channel_presence`. `v_plugin`: "Advanced Work Assignment" (`com.glide.awa`) `active` = `inactive`, and so are the 10 related plugins (`com.glide.interaction.awa` Agent Chat, `com.snc.incident.awa` and others). `sys_plugins` answered 403.
- settled: no. Advanced Work Assignment is not installed, so the table names cannot be observed on this instance. To observe them the plugin must be activated, which the brief forbids.

### U-1042 (F-WSP-170)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.7 "One row for each action model", F-WSP-170: "`form_position=contexual_sidebar` (94 rows). Only 16 rows use the Form model. The other 78 rows use the models List (35), Related List (31), Field (11) and Evam (1). Why those rows hold the value is not yet observed".
- What the read showed [PDI]:
  - All 707 rows of `sys_declarative_action_assignment` grouped by `model` and `form_position`: Form: `action_bar` 70, `contexual_sidebar` 16, `related_item` 6. List: empty 237, `contexual_sidebar` 35. Related List: empty 141, `contexual_sidebar` 31. Field: empty 21, `contexual_sidebar` 11. Evam: empty 36, `contexual_sidebar` 1. All other models: empty.
  - `sys_dictionary` for `form_position`: `internal_type` = `string`, `choice` = 3 (drop-down with no "None" entry), no default value. `sys_choice`: `related_item` (sequence 1), `contexual_sidebar` (2, label "Contextual Side Bar"), `action_bar` (3).
  - The 78 non-Form rows: 52 were created in 2019, 73 by `admin`; 34 are in one scope (`230016d573131300ee4dd3c72bf6a7cd`) and 25 in global.
  - `form_position` holds `contexual_sidebar`, `action_bar` or `related_item` only on Form rows; a non-Form row holds either nothing or `contexual_sidebar`, never the other two values.
- settled: partly. The counts are confirmed. A read cannot show how a row was made, so the cause stays open. The pattern (only this one value on non-Form rows, most rows from 2019) fits a leftover value from an old form default and not a meaning, but that is a guess.

### U-1047 (F-WSP-282)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.11, F-WSP-282: "`glide.polaris.disabled.menus` (four sys_ids; package Connect). What the sys_ids name: not confirmed".
- What the read showed [PDI]: `sys_properties` `fe8f074ce58a1110f877f82ff66c51f9`, `type` = `string`, no description, package "Connect" (`com.glide.connect`). `sys_metadata` resolves the four values:
  - `3bb69c02d73321002ae9602b6e6103b2` = `sys_app_application` "Connect" (roles `snc_internal`, active)
  - `5cb5869d876013002ae97e2526cb0b7f` = `sys_app_application` "Live Feed" (roles `snc_internal`, active)
  - `614fb7a20a0006b962ac04ee694addcb` = `sys_app_application` "Live Feed" (no role; hint "Chatter, Yammer, Facebook follow / wall")
  - `e6c0a6619f311200d5f9b3e2957fcfcb` = `sys_app_module` "Connect Chat" (application "Self-Service", `link_type` = `DIRECT`)
- settled: yes. Three application menus and one module. So the list takes module sys_ids too, not only menus.

### U-1049 (F-WSP-291)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.11, F-WSP-291: "One source dictated the name `glide.ui.next_experience.instance_tools_disabled` with the value `false`. The name is not confirmed".
- What the read showed [PDI]: `sys_properties` with that exact name: 0 rows. `nameLIKEinstance_tools`: 0 rows. `nameLIKEnext_experience`: 6 rows, none about the bar (`glide.ui.next_experience.navigate_without_reload_supported`, `…seismic_developer_tool_user_pref_enabled`, `…seismic_developer_tool_chrome_webstore_url`, `…disable_batch_api_list`, `glide.next_experience.user_selected_landing_page_enabled`, `next_experience.dashboard.tab.timeout`). `descriptionLIKEinstance tools`: 0 rows. `sys_user_preference` and `sys_script_include.script` with `instance_tools`: 0 rows. The 17 `glide.ui.polaris*` / `glide.polaris*` properties hold no such switch.
- settled: no. The property does not exist by default, which agrees with "create the property", but nothing on the instance names it. Only a write test (create it and reload) can confirm the name.

### U-1070 (F-WSP-409)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.15, F-WSP-409: "One `sys_ux_page_property` named `isATF` exists on dev435256. Its use is not yet observed".
- What the read showed [PDI]:
  - Row `2779b20307a320105fca5d1aead300ea`: `name` = `isATF`, `type` = `boolean`, `value` = `true`, `unique_name` = `global.b409e647076320105fca5d1aead30099.root.isATF`, scope `polaris_app_shell`, created 2021-04-21 by `admin`.
  - Its page: `sys_ux_page_registry` `b409e647076320105fca5d1aead30099` "ATF Unified Nav", `path` = `atf/unified`, active, root macroponent "UXR Base Experience Shell" `76a83a645b122010b913030a1d81c780`, `admin_panel` = `sys_ux_app_config` `0d996e47076320105fca5d1aead30067` "ATF Unified Navigation Config" (`landing_path` = `nav`, one route `nav`). `isATF` is the only page property of this experience.
  - Readers: `sys_ux_client_script.script LIKE isATF` gives 5 rows, but all hold other names (`isATFavailable`, `isATFInstalled`; Upgrade Management pages). `sys_ux_macroponent` (5 JSON fields) gives 2 rows, both `isATFInstalled`. `sys_ux_client_script_include`, `sys_script_include`, `sys_ui_script`, `sys_ux_data_broker_transform`: 0 rows. No property, script include, UI page or ATF step configuration contains `atf/unified`.
- settled: partly. The row marks a separate copy of the Unified Navigation shell at `/now/atf/unified` for the Automated Test Framework. No stored script reads the property, so the reader must be in the compiled shell code, which a table read cannot show.

### U-1071 (F-WSP-416)
- Statement in the monograph: `ch17c-features-workspace.md`, section 17c.15, F-WSP-416: "Rows with Total UI Time, UXF Screen Route, Type (`PAGE_LOAD`, `NAVIGATION`, `IN-PAGE`) and `page_variant_sys_id`. The documents keep the data for up to seven days. They do not give the table name".
- What the read showed [PDI]:
  - `sys_app_module` `f2bc2292c71210106921e46788c2601d` "Client Interactions" (application "System Logs") has `name` = `sys_client_interaction` and a filter "created today". `sys_db_object`: `sys_client_interaction` (label "Client Interaction", `0f139fb4553303102ca070799200e81b`) with rotation tables `sys_client_interaction0000` to `0007`; child `sys_client_interaction_details` (label "Client Interaction Details", reference `interaction_id`), also with 8 rotation tables.
  - Fields (64 on the main table): `total_ui_time` ("Total UI Time", decimal), `uxf_screen_route` ("UXF Screen Route", string), `type` ("Type", string), `page_variant_sys_id` (label "Variant Id", string), and also `application`, `application_id`, `uxf_screen_params` (json), `uxf_screen_fields` (json), `time_to_interaction`, `fci_time`, `uxf_data_broker_total_time`, `uxf_client_script_time`, `page_load_time`, `session`, `user_agent`.
  - Rows: 193 in total. `type=PAGE_LOAD` 186, `type=NAVIGATION` 7, any other value or empty 0. So `IN-PAGE` has no row here. Newest row `9856559a83381710d6401665eeaad3f9`: `type` = `PAGE_LOAD`, `application` = "UIBM T105D", `uxf_screen_route` = `home`, `page_variant_sys_id` = `d2630e6c04e8dd481f6d6cd97d97d1b7`, `total_ui_time` = 583.4. `sys_client_interaction_details`: 17 rows (`name` = "Component Interactable", `component_name`, `time`).
  - Retention: `sys_table_rotation` for both tables: `type` = `rotate`, `duration` = 7 days, `rotations` = 8. The oldest row is from 2026-11-12, 16 days before the read.
- settled: yes for the table name and the fields. Two notes: the type `IN-PAGE` was not seen, and the rotation (8 tables of 7 days) keeps rows longer than seven days on this instance, as the 16-day-old row shows.

## Monograph statements proven wrong

1. `ch17b-features-editor.md`, section 17b.21.1, F-EDT-432. The row gives the pattern from a video and names the Service Operations Workspace landing page as its example. On the shipped page ("SOW Overview") the state parameter is `currentVizSelection`, not `currentVisSelection`; there is no `["…","evamId"]` binding; the click script reads `event.context.item.value` and `event.payload`, not `event.elementId`; the list also binds `title` and `listView`. The pattern itself is right.
2. `ch17c-features-workspace.md`, section 17c.15, F-WSP-416. "The documents keep the data for up to seven days" does not match this instance: rotation is 8 tables of 7 days and a row 16 days old exists. (The sentence reports the documents; it needs a [PDI] note.)
3. `ch17c-features-workspace.md`, section 17c.6, F-WSP-154. The field list is incomplete and mixes two tables: `notification`, `is_default`, `active` live on the parent `sys_notification_content`; the child table also has `action_name` and `action_payload`.
4. `ch17c-features-workspace.md`, section 17c.11, F-WSP-282. "Hide application menus": one of the four sys_ids is a module (`sys_app_module` "Connect Chat"), not an application menu.

## Monograph statements confirmed

1. `ch17b-features-editor.md` 17b.20, F-EDT-404: no `sys_ux_i18n` table exists (and no other `sys_ux_*`/`sys_uib*` translation table).
2. `ch17c-features-workspace.md` 17c.2, F-WSP-044: `glide.uxf.lib.sn_workspace_kbs_suggestions` = `on`; it controls the error message and suggestions when a remap fails.
3. 17c.5, F-WSP-134: `sn_agent_workspace.email_client.version` = `2`.
4. 17c.5, F-WSP-142: the property is JSON, in scope `sn_record_page`, and maps the record controller to a controller macroponent.
5. 17c.5, F-WSP-429: `sys_aw_form_header` and `sys_aw_ribbon_setting` exist (labels "Form Header" and "Ribbon Setting").
6. 17c.6, F-WSP-148: a search application row with a search engine field and many-to-many rows to search sources (table names now known).
7. 17c.6, F-WSP-153: `chrome_header.privatePage.notificationsEnabled` exists (`true` on Service Operations Workspace) and `chrome_notification_uiRoute` exists (one row).
8. 17c.6, F-WSP-154: the fields `message_heading`, `message`, `route`, `use_action` of `sys_notification_next_experience_content`; the menu name "Notification Triggers" under Workspace Experience.
9. 17c.7, F-WSP-170: 94 rows; 16 Form, 35 List, 31 Related List, 11 Field, 1 Evam; Form model sys_id `360935e9534723003eddddeeff7b127d`.
10. 17c.11, F-WSP-282: four sys_ids, package Connect.
11. 17c.15, F-WSP-409: exactly one `sys_ux_page_property` named `isATF`.
12. 17c.15, F-WSP-416: the fields Total UI Time, UXF Screen Route, Type and `page_variant_sys_id`; the types `PAGE_LOAD` and `NAVIGATION`; the menu path System Logs, Client Interactions.

## Not read

- `sys_package`: 403 (package names read by dot-walk instead).
- `sys_plugins`: 403 (plugin state read from `v_plugin`).
