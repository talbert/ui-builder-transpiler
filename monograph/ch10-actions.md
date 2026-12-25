# Chapter 10. Declarative actions and UX actions

This chapter covers the buttons, menu items and icons that a workspace shows on forms, lists and fields. Three record families make them.

- **Declarative actions.** A declarative action is a button, menu item or icon that a record defines. No page holds it. The record is a row in `sys_declarative_action_assignment`.
- **UX actions.** This is the name of the platform package that holds the action configuration tables. These tables decide which actions one experience shows. They also lay out the action bar of a form. An experience is one `sys_ux_page_registry` row (chapter 3).
- **UI actions.** A UI action is the classic button record, a row in `sys_ui_action`. A workspace can show a UI action when the right fields are set.

The action bar is the row of buttons at the top of a workspace form. The page element that renders it has the element id `ui_action_bar`. [PDI]

Counts marked [PDI] come from the instance dev435256. This chapter marks runtime behaviour [UNSURE] when only the data supports it. A browser test did not confirm these points. Four write tests ran on 2026-11-27 on UI Builder 30.1.12. They are tests UIBT-56 to UIBT-59. Section 10.12.9 holds their results. A fifth test, UIBT-58b, ran on 2026-11-28. Section 10.12.10 holds its result. Test B1-18 made the same chain on the product forms on 2026-11-28. Section 10.12.11 holds its result. A statement that one of these tests proved carries the tag [TEST].

## 10.1 The idea

A classic UI action holds its place, its look and its script in one record. A declarative action splits these parts into small records. The cost is that an author makes many records by hand. [VID tlvaIk43JN4 1:22]

A declarative action lets an author add a button to a form or list without owning the page in UI Builder. [VID gIePb4VuGaY 3:32] One speaker says "the purpose of declarative actions is that you don't need to touch anything in UI Builder". Only references and events come from UI Builder. [VID ktoBZ_GBg3I 15:16]

Declarative actions work only in UI Builder experiences. They do not work in the core UI or in Service Portal. [VID Nk7iHn38AD0 2:27] One video disagrees. Its speaker says these actions also work in Core UI unless **Experience Restricted** is ticked. [VID OzUPW2h_PSo 10:44] Our test supports the first statement for form actions. [TEST] Test UIBT-127 opened the classic form `incident.do` of a record with many Form-model declarative actions. Some had `experience_restricted` = `false`. The classic form showed none of them. It showed only the two UI actions of the record. So a Form-model declarative action does not show on the Core UI form. List actions were not run in Core UI. [UNSURE]

A declarative action can fire an event of a UI Builder page. A UI action can only run its own script. [VID FSf0qUo4qPQ 38:32]

A declarative action is not a component. It is a configuration record. The platform renders it as a button in an action bar, as a list action or as a field decorator. [VID tlvaIk43JN4 0:05]

A plain Button component on a page can fire the same handled event. But an author must build that button again on each page. An author reuses a declarative action by configuration. [VID LxXg-txitj4 1:49] A page button also does not know the selected rows of a list. It cannot sit in the list header or in the groups of the list header. [VID WISQjVQS7i4 2:25]

The **Save** button of the action bar is a declarative action too. [VID cGrj_NuyAX0 52:46] A workspace gives every related list a **New** button by default. [VID OzUPW2h_PSo 1:02]

Declarative actions from the legacy Agent Workspace still work in Service Operations Workspace (SOW). Server side actions work as they are. One speaker advises authors to build client side actions again as UXF client actions, in a copy of the action for SOW. [VID VEwmfs3HHwI 21:48]

No low-code way exists to start a flow from an action button. One speaker uses a UI action that calls the Flow API. [VID A1Cun1VSUAY 20:50]

## 10.2 The record family

| Table | Label | Rows | What it holds |
|---|---|---|---|
| `sys_declarative_action_model_definition` | Action Model Definition | 15 | One row per place where actions show: List, Form, Field and others |
| `sys_declarative_action_model_field` | Action Model Field | 153 | The values that a place gives to its actions |
| `sys_declarative_action_assignment` | Action Assignment | 701 | The action itself |
| `sys_declarative_action_payload_definition` | Action Payload Definition | 247 | A client action: an event key and a payload template |
| `sys_declarative_action_payload_field` | Action Payload Field | 607 | One row per leaf key of a payload template |
| `sys_declarative_action_payload_mapping` | Action Payload Mapping | 283 | Values for the payload fields, for one action model |
| `sys_declarative_action_definition` | Action Definition | 16 | The older form of a client action |
| `sys_declarative_action_group` | Declarative Action Group | 7 | A named group of actions |
| `sys_declarative_action_render_mode` | Declarative Action Render Mode | 6 | How a playbook or guidance action renders |
| `sys_workspace_declarative_action_exclusion` | Action Exclusion | 243 | Removes one action from one table |
| `sys_ux_addon_event_mapping` | UX Add-on Event Mapping | 429 | Sends a declarative action to a page event |
| `sys_ux_action_config` | UX Actions Configuration | 41 | A named anchor, one per experience |
| `sys_ux_m2m_action_assignment_action_config` | M2m Action Assig Ux Action Config | 161 | Links an action to an action configuration |
| `sys_ux_form_action` | UX Form Actions | 179 | A wrapper around one UI action or one declarative action |
| `sys_ux_form_action_layout` | UX Form Actions Layout | 27 | The action bar for one table in one action configuration |
| `sys_ux_form_action_layout_item` | UX Form Actions Layout Item | 119 | One button or one group |
| `sys_ux_m2m_action_layout_item` | Sys Ux M2m Action Layout Item | 131 | Puts a layout item into a layout |
| `sys_ux_form_action_layout_group` | UX Form Actions Layout Group | 5 | A menu or a split button |
| `sys_ux_m2m_action_layout_group_action` | Sys Ux M2m Action Layout Group Actions | 0 | Links a group to an action |
| `sys_ux_applicability_m2m_layout` | Layout Applicability | 0 | Links a layout to an audience |
| `sys_ui_action` | UI Action | 2,564 | The classic action, with workspace fields |

[PDI]

Five more tables touch this family. `sys_ui_interaction` (11 rows), `sys_ui_interaction_type` (3 rows) and `sys_ui_interaction_step_definition` (40 rows) hold UI interactions (10.5.6). `sys_ux_predicate_m2m_action_assignment` (109 rows) and `sys_playbook_experience_action_assignment_map` (143 rows) link actions to other frameworks (10.11.4). [PDI]

The Playbook component has its own tables. Section 10.11.5 lists them. Two tables hold other kinds of action and are not declarative actions: `quickactions_workspace_action` and `sys_ux_widget_action` (10.11.6). [PDI]

All tables in the list above extend `sys_metadata` except three. `sys_declarative_action_model_field` and `sys_declarative_action_payload_field` extend `var_dictionary`. `sys_declarative_action_group` has no parent table. [PDI] `sys_metadata` is the base table of application files. An application file is a record that an update set captures.

![Tables of the declarative action family and their references](../diagrams/ch10-da-records.svg)

The first nine tables are in the package "Declarative Actions". Most of their rows are in the package "Agent Workspace - Declarative Actions". The table `sys_workspace_declarative_action_exclusion` is in that second package too. The `sys_ux_*` action tables are in the package "UX Actions". `sys_ux_addon_event_mapping` is in the package "UX Framework". `sys_ui_action` is in the package "System (apps/system_ui)". [PDI]

## 10.3 Action models

An action model names one place where actions can show. The component at that place gives values to the action. These values are the model fields. An action uses a model field as a token in double braces, for example `{{table}}`. [PDI] [DOC]

### 10.3.1 `sys_declarative_action_model_definition`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `name` | string, mandatory | The model name | `List` |
| `model_field_table` | string | Name of the variable table that stores the model fields | `var__m_sys_declarative_action_model_field_<model sys_id>` |

[PDI]

### 10.3.2 `sys_declarative_action_model_field`

This table extends `var_dictionary`. So each row also has dictionary columns such as `element`, `column_label`, `internal_type`, `default_value`, `reference`, `max_length`, `mandatory` and `order`. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `model` | reference to `sys_declarative_action_model_definition`, mandatory | The model that owns the field | Form |
| `field_label` | string | A label | `Playbook Context ID` |
| `element` (inherited) | string | The token name | `sysId` |
| `internal_type` (inherited) | string | The type of the value | `table_name` |

[PDI]

### 10.3.3 The 15 models on the instance

| Model `name` | sys_id | Scope / package | Assignments | Model fields (`element`, with type where it is not string) |
|---|---|---|---|---|
| List | `c3547169534723003eddddeeff7b126c` | global / Agent Workspace - Declarative Actions | 269 | `count` (integer), `groupBy`, `limit` (integer), `page` (integer), `query` (conditions), `sysIds`, `table` (table_name), `view` (reference) |
| Related List | `d91731a9534723003eddddeeff7b121c` | global / Agent Workspace - Declarative Actions | 172 | `count`, `displayName`, `field`, `filter` (conditions), `isM2M` (boolean), `isParentNewRecord` (boolean), `isParentReadOnly` (boolean), `label`, `parentRecordSysId`, `parentTable` (table_name), `query` (conditions), `relatedField`, `sourceField`, `sysIds`, `table` (table_name), `targetField`, `targetTable` (table_name), `value`, `visible` (boolean) |
| Form | `360935e9534723003eddddeeff7b127d` | global / Agent Workspace - Declarative Actions | 89 | `currentUser` (data_object), `fields` (data_object), `formModal` (data_object), `gForm` (data_object), `isNewRecord` (boolean), `isReadOnly` (boolean), `query`, `sysId` (document_id), `table` (table_name), `view` (reference) |
| Field | `15920e6d534723003eddddeeff7b1244` | global / Agent Workspace - Declarative Actions | 32 | `canWrite` (boolean), `dependentField` (field_name), `dependentTable` (table_name), `dependentValue`, `dictionary` (reference), `displayValue`, `displayvaluelist` (data_array), `encodedRecord`, `fieldName`, `fieldType` (internal_type), `fields` (data_object), `hidden` (boolean), `label`, `name`, `readonly` (boolean), `recordSysId`, `required` (boolean), `serializedChanges`, `tableName`, `value`, `visible` (boolean) |
| Attachment | `6435586043602110ca7757d2cbb8f286` | global / Agent Workspace - Declarative Actions | 0 | `attachmentName`, `attachmentSysId` (GUID), `canCreate`, `canDelete`, `canEditName`, `date`, `dateLabel`, `parentRecordSysId` (GUID), `parentTable`, `size`, `state`, `type`, `userName`, `userSysId` (GUID) |
| Row Action | `79c2136bff1f72102072ffffffffff10` | global / UX List Configurations | 3 | none defined |
| Evam | `035d270073151010c342d5fdbdf6a715` | global / Entity View Action Mapper (EVAM) | 37 | none defined |
| Playbook | `16f2aef6c32110109b1204186e40dd7f` | global / Playbook Experience Core | 2 | `can_cancel`, `can_restart`, `is_in_mobile`, `is_restart`, `playbook_context_id` (GUID), `playbook_status` (choice), `sys_id` (GUID), `table` (table_name) |
| Playbook Stage | `61cd5e20c30210109b1204186e40ddb0` | global / Playbook Experience Core | 2 | `can_restart`, `has_optional_activities`, `is_in_mobile`, `is_restart`, `playbook_context_id`, `playbook_status`, `restart_rule`, `stage_name`, `stage_status`, `stage_title`, `sys_id`, `table` |
| Playbook Card | `ca57d12e730333004a905ee515f6a7b2` | global / Playbook Experience Core | 52 | 33 fields. They include `allow_skip`, `associated_record`, `associated_table`, `can_complete`, `can_restart`, `can_skip`, `context_id`, `form_fields`, `form_view`, `is_automated`, `parent_sys_id`, `parent_table`, `playbook_context_id`, `playbook_status`, `stage_name`, `state` (choice), `table`, `title`, `type` (reference) |
| Catalog variable | `80dd9c0577113110121e8f1a5b5a99f0` | global / Service Catalog core applications | 0 | `additional_properties` (json), `displayValue`, `name`, `value`, `variables` (json) |
| Catalog wizard | `e48b12c02d559110f8778479e97d46f0` | global / Service Catalog Wizard | 9 | `current_step_id`, `current_step_order`, `enable_save`, `form_dirty`, `has_review_step`, `is_last_step`, `is_new_record`, `mode`, `record_id`, `record_producer`, `submitting`, `target_record_data` (json), `target_table`, `template_id`, `variables` (json), `wizard_id` |
| Board | `45757de50fa52010ad4437a98b767e33` | sn_visual_board / Kanban board component | 31 | none defined |
| UXF | `607c997b73210010fd843c78caf6a752` | sn_canvas_core / sn-canvas-core | 1 | `payload` (json) |
| Guidance | `a7dcab2977730010d7159b71a9106135` | sn_gd_guidance / Guidance | 2 | `associated_record` (document_id), `associated_table`, `form_fields`, `guidance` (reference), `parent_record` (document_id), `parent_table` |

[PDI]

EVAM is short for Entity View Action Mapper. It is the framework that renders records as cards (chapter 5).

The official documents list five action types in the **Create New Action** dialog: Form, List, Related List, Field decorator and Attachment. [DOC] A field decorator is a small icon beside a field. Row actions have a separate setup page. [DOC]

An older menu, **Workspace Experience > Actions & Components**, has one module for each of five places. They are List actions, Related items, Related list actions, Contextual side panel and Field decorators. A related item is a tab on the record page that renders a UI component. [VID 5IBrV0N6Ir8 0:14] In the data, Related items and the Contextual side panel are Form model rows with a `form_position` value (10.4.1). [PDI]

Videos read out the List model fields as count, group by, table, query, limit, page, view and sys_ids. [VID Y8gfGxmj-zM 174:26] The instance has the exact names in the table above. The token for the selected rows is `{{sysIds}}`. [PDI] Test UIBT-58b used the tokens `{{table}}` and `{{sysIds}}` in a List payload. Both gave values at run time. [TEST]

One speaker says that attachment actions came with the Vancouver release. [VID PdfKkQXckoU 33:55] The Attachment model has no assignment row on the instance. [PDI]

The Evam model defines no model fields. But real Evam payloads use the tokens `{{table}}`, `{{sys_id}}` and `{{sysId}}`. [GH] [SHARE] So a token may work without a model field row on the Evam model. Evam itself was not run. Its card data source may fill tokens by another path. [UNSURE] For the Form model, the tokens `{{table}}` and `{{sysId}}` work. Test UIBT-57 proved this. [TEST]

**On the Form model a token needs a model field row (test UIBT-127).** [TEST] The test sent a payload template with nine keys. The page handler got this payload:

```json
{"bogus":"{{bogusToken}}","isNew":false,"lit":"literal","number":"{{number}}",
 "query":"","sysId":"0c67...e855","sys_id":"{{sys_id}}","table":"incident",
 "view":"uibm_t54","__uxfCompositionElId":"e54f8cfc..."}
```

- The tokens `{{table}}`, `{{sysId}}`, `{{isNewRecord}}`, `{{query}}` and `{{view}}` are model fields of the Form model. The platform fills them, with their type. `isNew` arrived as a boolean.
- The tokens `{{sys_id}}`, `{{number}}` and an invented `{{bogusToken}}` have no model field row. Each arrived as its own text, for example `"{{number}}"`.
- The platform still made a payload field row for every token, also for the unknown ones. It made one payload mapping row.
- So a writer must use only the model field names of the model. A record field name such as `number` is not a token.

A token can read into an object. A community app uses `{{fields.x_snc_da_demo_podcast_episode.value}}` on the Form model. It uses `{{variables.audio_file_url}}` on the Catalog wizard model. [GH]

## 10.4 `sys_declarative_action_assignment` field by field

The table has 701 rows on the instance. 192 are in the Global scope. The rest are in store application scopes. No row is in an `x_` scope. [PDI] A scope is the application that owns a record. An `x_` scope is a custom application scope.

The form has an **Advanced view** related link. It shows the condition fields and other extra settings. [VID ktoBZ_GBg3I 15:16] The **UX Add-on Event Mappings** related list shows only on the Default view of the form. [VID C8KDDHUvNO8 7:28]

![The Action Assignment form of `sow_incident_resolve` in the Advanced view. "Implemented as" is UXF Client Action.](../images/req-ch10-01.jpg)

### 10.4.1 Identity and place

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `label` | Action label | translated_text, mandatory | | The text on the button. Tokens work. | `Delete ({{count}})` |
| `action_name` | Action name | string | | A unique id for the action | `sow_incident_resolve` |
| `description` | Description | string | | Free text | `Opens the list export modal` |
| `tooltip` | Tooltip | translated_text | | Hover text | `New` |
| `model` | Action Model | reference to `sys_declarative_action_model_definition`, mandatory | | The place where the action shows | Form |
| `table` | Table | table_name, mandatory | `global` | The table of the records. `global` means all tables. | `incident` |
| `view` | View | reference to `sys_ui_view` | | Limits the action to one view. Empty means all views. | Service Operations Workspace |
| `workspace` | Workspace | reference to `sys_aw_master_config` | | Hint: "Restrict action to a legacy Agent Workspace experience." | Agent Workspace |
| `form_position` | Form position | string choice | | Form model only. The slot on the record page. | `action_bar` |
| `action_type` | Decorator applies to | choice | `type` | Field model only. `type`=Field type, `field`=Specific field. | `type` |
| `field_type` | Field type | choice | `glide_date` | Field model with `action_type=type`. The internal type of the fields. | `reference` |
| `field_name` | Field Name | field_name | | Field model with `action_type=field`. One field. | `business_service` |
| `order` | Order | order_index | `0` | Sort order | `300` |
| `specificity` | Specificity | integer | | A number that the platform sets. See 10.4.6. | `22` |
| `active` | Active | boolean | `true` | Hint: "Disabling this will make the system fallback to the parent table's assignment if applicable" | `true` |
| `enabled` | Enabled | boolean | `true` | Hint: "Disabling this will prevent this action from rendering. The system will not fallback to the parent" | `true` |
| `sys_overrides` | Overrides | reference to `sys_declarative_action_assignment` | | Hint: "Script being overridden by the current record". Empty on all 701 rows. | |
| `sys_domain` | Domain | domain_id | `global` | Hint: "Domain to which the action belongs" | `global` |
| `sys_domain_path` | Domain Path | domain_path | `/` | Domain path | `/` |
| `dependency` | Dependency | string | | Filled on 2 rows only | `CTI` |

[PDI]

`form_position` has three choices. The value `contexual_sidebar` is misspelled in the platform. A writer must keep the misspelled value. [PDI]

| `form_position` value | Label | Rows |
|---|---|---|
| `action_bar` | Action Bar | 67 |
| `contexual_sidebar` | Contextual Side Bar | 94 |
| `related_item` | Related Item | 6 |

[PDI]

`field_type` has 15 choices: `decimal`, `document_id`, `domain_id`, `email`, `float`, `glide_date`, `glide_date_time`, `glide_list`, `integer`, `password`, `ph_number`, `phone_number_e164`, `price`, `reference`, `string`. [PDI] The default is `glide_date`. 592 rows hold that default, but only 32 rows use the Field model. So the value has no meaning outside the Field model. [PDI]

`active` and `enabled` are two different switches. `active=false` lets the action of the parent table show. `enabled=false` hides the action and stops the fallback. So a copy on a child table with `enabled=false` hides an inherited action. [PDI]

The form fills **Action name** from the label in most videos. One video shows a form that did not fill it. [VID Nk7iHn38AD0 3:16] [VID ILtO9x0Q_Oc 0:56] The official documents say the name is lowercase with underscores. [DOC] Real rows use both styles: `create-new-uxf` and `sow_incident_resolve`. Some rows keep the label text, for example `Refresh training status`. [PDI]

The action name must be unique for each form. Two side panel actions with the same name overwrite each other. [VID 5UDDrgZcWqs 1:09]

### 10.4.2 Implementation

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `declarative_action_type` | Implemented as | choice | `server_script` | How the action runs. See 10.5. | `uxf_client_action` |
| `client_action` | Specify client action | reference to `sys_declarative_action_payload_definition` | | The client action for the type `uxf_client_action` | Create New Record |
| `payload_map` | Payload Map | template_value | | Values that replace the mapping of the client action. Hint: "Set values to the listed properties". | `params@query={{query}}^EQ` |
| `action` | Action | reference to `sys_declarative_action_definition` | | The older client action record | Create New |
| `action_payload` | Action Payload | string | | The older inline payload JSON | `{"table":"{{table}}","row":{"sys_id":{"value":"-1"}}, ...}` |
| `server_script` | Server Script | script | | Server code for the type `server_script` | `current.deleteRecord();` |
| `client_script` | Client Script | script_plain | `function onClick() { }` | Client code for the type `client_script` | see 10.5.3 |
| `ui_component` | Specify UI component | reference to `sys_ux_lib_component` | | The component for the type `action_component`. Hint: "Select seismic component to render". | `now-playbook-experience` |
| `action_attributes` | Component Attributes | simple_name_values | | JSON of properties for the component. Tokens work. | `{"cxsTableConfig":"<sys_id>"}` |
| `model_field_required` | Model Fields required | glide_list of `sys_declarative_action_model_field` | | Hint: "Selected fields will be resolved to current payload value and pass to action component as props" | isNewRecord, sysId, table, fields |
| `interaction` | UI interaction | reference to `sys_ui_interaction` | | The record for the type `interaction` | DEMO Reassign |
| `interaction_input_map` | Input Map | json | | Hint: "Set values to the listed inputs" | `{"sysIDs": "{{sysIds}}", "table": "{{table}}"}` |
| `confirmation_required` | Confirmation Required | boolean | `false` | Hint: "Ask for confirmation before running the server scripts" | `true` |
| `confirmation_message` | Confirmation Message | translated_text | | The question in the confirmation dialog | `Delete the selected record(s)?` |
| `required_translations` | Required translations | json_translations | | Hint: "JSON Array, holding the translations required by this declarative action assignment". Empty on all rows. | |

[PDI]

`client_action` and `interaction` both show as mandatory in the dictionary. But many rows leave `client_action` empty: 228 at the first count, and 230 of 706 on 2026-11-28 (read-only case UIBT-148). [PDI] The form makes each field mandatory only for the matching type. Two UI policies do it. [PDI]

| `sys_ui_policy` | Condition | Action |
|---|---|---|
| "Show/Hide OOB action reference" (`d7b80e1c73933300cf4794ebc4f6a764`) | `declarative_action_type=dispatch_action^ORdeclarative_action_type=uxf_client_action` | `client_action`: mandatory and visible |
| "Show/Hide UI interaction" (`2b02270493071210f2ad6626e1891839`) | `declarative_action_type=interaction` | `interaction`: mandatory and visible |

Both run on load and have `reverse_if_false` = `true`. [PDI] The table has 67 UI policies and 1 data policy. The data policy makes `model` read-only when it is filled. `interaction` is filled on 12 rows, all of the type `interaction`. The dictionary also marks `label`, `model` and `table` as mandatory. [PDI]

427 rows fill `client_script`. 401 of them hold only the default stub. [PDI]

### 10.4.3 Presentation

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `button_type` | Button type | choice | `primary` | Hint: "Use Button Type to apply visual weights to the action button" | `secondary` |
| `button_position` | Button Position | choice | `right` | `right` or `left`. Hint: "Use Button Position to place the action button on the left or right side of the activity". | `right` |
| `icon` | Icon | string | | An icon name as text | `paperclip-outline` |
| `design_icon` | Icon | reference to `st_sys_design_system_icon` | | An icon record | `circle_info_outline` |
| `animate_icon` | Animate icon | boolean | `false` | Hint: "If true, the icon will be animated. Not all components and icons support animation." | `false` |
| `group_by` | Group By | boolean | `false` | Hint: "Whether or not the action is grouped in any group" | `true` |
| `group` | Group | reference to `sys_declarative_action_group` | | The group of the action | Global Now Actions |
| `declarative_action_render_mode` | Render Mode | reference to `sys_declarative_action_render_mode` | | How a playbook or guidance action renders | Button |

[PDI]

`button_type` has ten choices: `primary`, `secondary`, `tertiary`, `primary-positive`, `primary-negative`, `secondary-positive`, `secondary-negative`, `primary-ai`, `secondary-ai`, `tertiary-ai`. The last three have the labels AI Primary, AI Secondary and AI Tertiary. [PDI] [DOC]

The hint of `button_position` names "the activity". An activity is a playbook card. So this field belongs to the Playbook Card model. [PDI] [UNSURE]

### 10.4.4 Conditions

Some conditions run on the server. Others run in the browser.

| Field | Label | Type | Side | What it holds | Example |
|---|---|---|---|---|---|
| `script_condition` | Script Condition | condition_string | server | A script that returns true or false | `new global.IncidentUtils().canResolveIncident(current)` |
| `record_conditions` | Record Conditions | conditions | server | An encoded query on the record | `active=true^EQ` |
| `create_access` | Requires create access | boolean | server | Hint: "Action is only applicable when the user has a create access" | `true` |
| `read_access` | Requires read access | boolean | server | The same for read access | `true` |
| `write_access` | Requires write access | boolean | server | The same for write access | `true` |
| `delete_access` | Requires delete access | boolean | server | The same for delete access | `true` |
| `required_user_role_names` | Required user role names | user_roles | server | Role names, separated by commas | `itil,sn_incident_write` |
| `required_roles` | Required Roles | glide_list of `sys_user_role` | server | Role sys_ids. The hint says not to use it. | nobody |
| `model_conditions` | Client Conditions | conditions | client | An encoded query on the model fields. Hint: "Apply conditions to dynamically display the action". | `readonly=false^EQ` |
| `scripted_client_condition` | Scripted Client Condition | condition_string | client | Hint: "Define scripted condition to dynamically display the action" | `"{{view}}" == "sow" \|\| "{{view}}" == "aitsm"` |
| `client_conditions` | Client Conditions | simple_name_values | client | Hint: "Conditions required to render action. The model must meet all the values set." Only `{}` on the instance. | `{}` |
| `client_conditions_on_fields` | Client Conditions on Fields | glide_list of `sys_declarative_action_model_field` | client | Model fields. Filled on 3 rows. | readonly |
| `requires_value` | Requires Value | boolean | client | Field model. Hint: "Action is only applicable when field has value". | `true` |
| `form_fields_required` | Form Fields Required | boolean | client | Hint: "Use form fields required to disable the action when required fields are empty." | `true` |
| `record_selection_required` | Record Selection Required | boolean | client | Hint: "By enabling this at least one list item must be selected in order perform the action" | `true` |
| `enable_dynamic_evaluation` | Enable Dynamic Evaluation | boolean | both | Turns on the two fields below | `true` |
| `dynamic_record_condition` | Dynamic Record Conditions | conditions | server | Hint: "Evaluated when the selected list items change" | `state=draft^EQ` |
| `dynamic_script_condition` | Dynamic Script Condition | condition_string | server | Hint: "Evaluated when the selected list items change" | `gs.hasRole('agent_admin') && ...` |

[PDI]

The full hint of `required_roles` reads: "Recommend do not use. This field uses role sys IDs to determine access. If "Required user role names" field is populated, this field does not take effect." [PDI] So `required_user_role_names` wins when a row fills both fields. The row count shows that authors still use the older field: 94 rows fill `required_roles` and 62 fill `required_user_role_names`. [PDI]

34 rows set the role `nobody` in `required_roles`. This switches the action off for all users. [PDI]

A script condition on a related list action can read `parent`. `parent` is the record of the form. Example: `parent.canDelete()`. [PDI] A script condition can also hold tokens: `!(new global.ManyToManyChecker().isManyToMany("{{table}}"))`. [PDI] One row wraps the whole script in double braces: `{{gs.getProperty('glide.i18n.single_currency') == 'false' && !current.isNewRecord()}}`. [PDI]

The platform checks record conditions against saved data. The user must save the form before the button shows or hides. [VID ktoBZ_GBg3I 20:27] Client conditions use model fields and react at once when the user leaves a field. [VID ktoBZ_GBg3I 22:06] The same speaker says that model fields do not work inside the server script or the client script. [VID ktoBZ_GBg3I 22:06]

Model fields differ by model. A related list action has `count`, the number of selected rows. A client condition can test `count > 0`. A field decorator has `value`, the value of its field. A client condition can test `value.startsWith('show')`. [VID ktoBZ_GBg3I 35:10]

The hint of `enable_dynamic_evaluation` reads: "To enable this feature set Experience Restricted and Record Selection Required as true. When enabled, users are unable to perform an action until all of the selected list items meet the defined conditions". [PDI] The official documents warn that dynamic evaluation is slow with **Select All**. [DOC] 14 rows turn it on. [PDI]

With no condition, the action shows on every record of the table. [VID zdAmnmArt_g 5:19]

### 10.4.5 Experience scoping

| Field | Label | Type | Default | What it holds |
|---|---|---|---|---|
| `experience_restricted` | Experience Restricted | boolean | `false` | Hint: "Make this action restricted to experiences as specified in action configuration". True on 103 rows. |
| `enable_for_all_experiences` | Enable for all Configurable Experiences | boolean | `false` | Hint: "Make this action visible in all Configurable Experiences". True on 15 rows. |

[PDI]

The official documents tie each flag to action types. **Enable for all Configurable Experiences** is for Form actions. **Experience Restricted** is for List, Related list and Field decorator actions. [DOC]

List actions are global by default. With **Experience Restricted** set to true, the action shows nowhere at first. It shows only on a page that uses an action configuration that contains the action. [DOC] Section 10.9 describes the action configuration.

### 10.4.6 Specificity

The platform sets `specificity`. The data shows this pattern, and test UIBT-126 proved that it is the rule the platform computes on insert. [PDI] [TEST] The platform sets the value on a Table API insert too. Three new actions on `incident` with a domain got the value 21. These were tests UIBT-56, UIBT-57 and UIBT-58. [TEST]

**An update set commit does not compute `specificity`.** Test UIBT-114 proved it. [TEST]

- The value in the file is stored as written. An empty value stays empty.
- One `sys_declarative_action_assignment` row with an empty `specificity` empties the action bar for the whole table. In the test, two such rows for `incident` removed every button of the incident record page, also Save.
- The page shows no error. `syslog` holds: "formDeclarativeActions - For input string: \"\"". The form action query of the server fails as a whole.
- A Table API update of the row repairs it. The platform then computes the value. In the test it set 21.
- So a writer of update set XML must always write `specificity`. Use the pattern below.

- The tens digit is the depth of `table` in the table hierarchy. It is 0 for `table=global`. It is 1 for a base table such as `task`. It is 2 for `incident`.
- The units digit starts at 1. It rises by 1 when `view` or `workspace` is set. It rises by 1 again when both are set.

| `specificity` | Rows | Meaning in the pattern |
|---|---|---|
| 1 | 168 | `table=global`, no view |
| 2 | 17 | `table=global` with a view or a workspace |
| 11 | 247 | base table, no view |
| 12 | 76 | base table with a view or a workspace |
| 21 | 96 | first child table, no view |
| 22 | 63 | first child table with a view or a workspace |
| 23 | 1 | first child table with both |
| 31 | 21 | second child table |
| 41 | 10 | third child table |
| 51 | 2 | fourth child table, for example `cmdb_ci_server` |

[PDI]

688 of the 701 rows fit the units digit rule. 6 rows have a view or a workspace and still end in 1. 7 rows have neither and end in 2. [PDI]

**The formula is exact on insert (test UIBT-126).** [TEST] The test inserted ten assignments by Table API and read the stored values.

| `table` | `view` | `workspace` | `specificity` stored |
|---|---|---|---|
| `global` | empty | empty | 1 |
| `task` | empty | empty | 11 |
| `incident` | empty | empty | 21 |
| `incident` | `uibm_t54` | empty | 22 |
| `incident` | empty | "Agent Workspace" | 22 |
| `incident` | `uibm_t54` | "Agent Workspace" | 23 |
| `cmdb_ci_server` | empty | empty | 51 |

- Assignment: tens digit = depth of the table (0 for `global`). Units digit = 1, plus 1 for a view, plus 1 for a workspace.
- `sys_ux_form_action`: ten times the table depth, with no view digit. The values were 0, 10, 20 and 50.
- `sys_ux_form_action_layout`: ten times (depth + 1). A `task` layout got 20. An `incident` layout got 30. A layout has no `view` field.
- A later PATCH of `order` or `use_layout_items_only` on a layout does not change the stored `specificity`.
- The 13 odd rows of the instance can come from a later change of `view` or `workspace`, or from a commit. A commit stores the file value (test UIBT-114). The test did not check them row by row. [UNSURE]

`sys_declarative_action_assignment.workspace` is a reference to `sys_aw_master_config`, the old Agent Workspace record. It does not point to `sys_ux_app_config`. An assignment with `workspace` = "Agent Workspace" did not show in a UI Builder workspace. [TEST]

**Which assignment shows (test UIBT-126).** [TEST]

- An action of a parent table (`task`) shows on the child record (`incident`).
- A row with a `view` shows when the view of the page is that view.
- Of several rows with one `action_name`, only the row with the highest `specificity` shows. The others are dropped. The test had three rows named `uibm_t126_same` with 11, 21 and 22. Only the row with 22 showed. After that row was switched off, the row with 21 took its place. The row with 11 never showed.
- An assignment inserted with `active` = `false` does not show. The platform still makes an active `sys_ux_form_action` and layout item for it.
- Two add-on event mappings for one action were not tested. [UNSURE]

**A change of `active` can take minutes to show (test UIBT-126).** [TEST] A Table API PATCH of `sys_declarative_action_assignment.active` to false had no effect on the page for about three to five minutes. The button stayed. The same holds for a PATCH of `sys_ux_form_action.active`. Other writes acted at the next page load: an insert, a PATCH of `sys_ux_m2m_action_layout_item.active` and a PATCH of `sys_ux_form_action_layout.active`. A PATCH of `order` or `use_layout_items_only` on a layout acted within about two minutes. So a test must wait, or switch the link row off, before it reads the bar.

## 10.5 "Implemented as"

The field `sys_declarative_action_assignment.declarative_action_type` has six choices. The dictionary default is `server_script`. [PDI]

| Value | Label | Rows | Fields it uses |
|---|---|---|---|
| `uxf_client_action` | UXF Client Action | 399 | `client_action`, `payload_map` |
| `server_script` | Server Script | 120 | `server_script`, `confirmation_required`, `confirmation_message` |
| `dispatch_action` | Client Action | 65 | `action`, `client_action`, `action_payload` |
| `action_component` | UI Component | 46 | `ui_component`, `action_attributes`, `model_field_required` |
| `client_script` | Client Script | 26 | `client_script` |
| `interaction` | UI interaction | 12 | `interaction`, `interaction_input_map` |
| (empty) | | 33 | All are List or Related List rows |

[PDI]

The official form shows four choices: Server Script, UXF Client Action, Client Script and UI interaction. [DOC] The other two choices belong to the older Agent Workspace generation. [PDI]

Counts by model:

| Model | `uxf_client_action` | `server_script` | `dispatch_action` | `action_component` | `client_script` | `interaction` | (empty) |
|---|---|---|---|---|---|---|---|
| List | 193 | 31 | 14 | 3 | 9 | 3 | 16 |
| Related List | 79 | 35 | 22 | 15 | 4 | 0 | 17 |
| Form | 33 | 19 | 0 | 22 | 7 | 8 | 0 |
| Field | 19 | 0 | 6 | 6 | 1 | 0 | 0 |
| Row Action | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
| Evam | 35 | 2 | 0 | 0 | 0 | 0 | 0 |
| Board | 31 | 0 | 0 | 0 | 0 | 0 | 0 |
| Playbook Card | 2 | 32 | 18 | 0 | 0 | 0 | 0 |
| Playbook | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| Playbook Stage | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| Catalog wizard | 4 | 0 | 0 | 0 | 5 | 0 | 0 |
| Guidance | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| UXF | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

[PDI]

### 10.5.1 UXF Client Action

UXF is short for UX Framework. A UXF client action "applies the action as a UI Builder page event". [DOC] The action points to an Action Payload Definition through `client_action`. The definition holds an event key and a payload template (10.6). [PDI]

The click alone does nothing on the page. A `sys_ux_addon_event_mapping` row must send the action to a handled event of the page (10.8). Without the mapping the button renders but does nothing. [VID C8KDDHUvNO8 7:28] [VID 9Kldo72QG4I 5:22]

Use this type to start something in UI Builder, such as a modal. [VID NA7ombR7EKI 3:44]

### 10.5.2 Server Script

The script runs on the server. `current` is the record. [PDI] For a list action with selected rows, the script runs once for each selected record. [VID NA7ombR7EKI 5:03] For a related list action, `parent` is the record of the form. [VID ktoBZ_GBg3I 33:27]

```js
current.assigned_to = gs.getUserID();
current.update();
```
[PDI] (`server_script` of the Global list action `assign_to_me`, sys_id `7047f78453103300099addeeff7b1248`)

`gs.addInfoMessage` and `gs.addErrorMessage` work in these scripts. [PDI] [VID NA7ombR7EKI 5:03]

One speaker ticks the write access condition when the script updates the record. [VID NA7ombR7EKI 5:03] The field is `write_access`. [PDI]

Playbook actions are declarative actions too. They exist for an activity, a stage and a playbook, for example Mark complete, Skip and Restart. [VID 1vGhqvw0MqE 7:40] Most Playbook Card rows on the instance are server scripts (table above). [PDI]

Set `confirmation_required=true` to ask the user first. 23 rows do this. [PDI]

### 10.5.3 Client Script

The field holds a function named `onClick`. The data shows these client objects in use: `g_form`, `g_modal`, `g_list`, `GlideAjax` and `getMessages`. [PDI]

```js
function onClick() {
	var sys_id = g_list.getChecked();
	open("/sc_cat_item.do?sys_id=" + sys_id);
}
```
[PDI] (list action `edit_in_advanced_view`, scope `sn_catalog_builder`)

`g_list.getChecked()` returns the sys_ids of the selected rows. In a related list action, `g_form` is the form of the parent record. [VID ktoBZ_GBg3I 40:14]

`g_modal` is the modal object of a workspace. A real row uses `g_modal.showFrame`:

```js
function onClick() {
    var sysId = g_form.getUniqueValue();
    g_modal.showFrame({ title: "Approval Authentication", url: '/form_login_validate_dialog_workspace.do?sysId=' + sysId + '&action=reject', size: 'lg' });
}
```
[SHARE]

The SOW action "Reopen" uses `g_modal.showFields`. The script calls `getMessages([...], openModal)`. Then it calls `g_modal.showFields({size:"md", fields:[{type:'textarea', name:'comments', mandatory:true, ...}], title, cancelTitle, confirmTitle})`. The `.then` function calls `new GlideAjax('sn_sow_inc.SOWIncidentUtilsAjax')` with `sysparm_name=reopenIncident`. Last it calls `g_form.reload()` or `g_form.addInfoMessage(...)`. [PDI]

`alert()` works in a client script action. `g_form.setValue(...)` and `g_form.save()` work too. [VID ktoBZ_GBg3I 27:16] Shipped workspace scripts use all three calls (read-only case UIBT-146). [PDI] The UI actions "Close" (`4d5a4a29873013002ae97e2526cb0b18`) and "End Chat" (`9dd8a44867103300a0bd35e643415a8b`) call `g_form.setValue('state', 'closed_complete'); g_form.save();`. Two shipped scripts call `alert(`. [PDI] No declarative client script on the instance calls `g_form.setValue` or `g_form.save` (0 of 438). All such calls are in `sys_ui_action.client_script_v2`. [PDI] One speaker saw no mark for unsaved changes after `g_form.setValue`. [VID ktoBZ_GBg3I 27:16] Only a run can show that. [UNSURE]

Two videos show how the script reads the answer of `g_modal.showFields`. The `.then` function gets an object. The value of the first field is in `updatedFields[0].value`. [VID ktoBZ_GBg3I 74:15] [VID saUyNAe2eYs 3:23] Both code samples come from speech. Shipped records now show the same answer object (read-only case UIBT-146). [PDI]

- Declarative action "Link Documents" (`1820e736a34201104daa21be36fcda74`, table `ds_document`) reads `fieldValues.updatedFields[0].value`.
- Declarative action "Reopen" (`05194d0f533152102e4bddeeff7b1298`, scope `sn_sow_inc`) loops over `fieldValues.updatedFields` and reads `field.name` and `field.value`.

So the object has an array `updatedFields`. Each entry has `name` and `value`. [PDI]

```js
g_modal.showFields({title, fields, size: 'lg'}).then(function(fieldValues) {
    var selectedDocumentSysId = fieldValues.updatedFields[0].value;
    // ...
});
```
[PDI] (from "Link Documents", shortened)

The shipped scripts also show the keys that `g_modal.showFields` takes. [PDI]

| Object | Keys seen in shipped scripts |
|---|---|
| Options | `title`, `size`, `fields`, `cancelTitle`, `confirmTitle`, `cancelType`, `confirmType`, `instruction`, `resizableConfig` (`enableResizable`, `resizableMinWidth`, `resizableMinHeight`) |
| One field | `type`, `name`, `label`, `mandatory`, `value`, `reference`, `referringTable`, `referringRecordId`, `query`, `choices` (`displayValue`, `value`) |
| Field `type` values | `textarea`, `reference`, `boolean`, `choice` |

The sample below has the same form as the shipped scripts. Its field type `string` is in no record. [UNSURE]

```js
g_modal.showFields({
  title: 'Tell me something',
  fields: [{ type: 'string', name: 'message', label: 'Message', mandatory: true }]
}).then(function(response) {
  g_form.setValue('description', response.updatedFields[0].value);
});
```
[VID ktoBZ_GBg3I 74:15] [UNSURE]

In a scoped application, modern JavaScript syntax works in these scripts. [VID ktoBZ_GBg3I 77:41] ServiceNow ships two such scripts, both in scoped applications (read-only case UIBT-146). [PDI] "Launch Process Mining" (`ccbdfef80b7302107594f61cf777b2d3`, scope `sn_po`) uses an arrow function, `const`, `??` and a template literal. "Unmark as Duplicate" (`794333c23b51e61077a2dfd0c5e45a86`, scope `sn_km_center`) uses an arrow function and `const`. [PDI] No global declarative client script uses this syntax. No `sys_ui_action.client_script_v2` does (0 of 967). [PDI] The rows cannot show that the syntax fails in the Global scope. [UNSURE]

Counts of shipped workspace client scripts (UIBT-146): [PDI]

| Call | `sys_ui_action.client_script_v2` (43 rows with code) | `sys_declarative_action_assignment.client_script` (438 rows) |
|---|---|---|
| `g_modal.showFields` | 2 | 3 |
| reads `updatedFields` | 2 | 3 |
| `g_modal.confirm` | 3 | 0 |
| `g_form.addInfoMessage` | 6 | 7 |
| `g_form.addErrorMessage` | 7 | 4 |
| `g_form.setValue` | 7 | 0 |
| `g_form.save()` | 6 | 0 |
| plain `alert(` | 1 | 1 |
| arrow function, `const` or `let` | 0 | 2 |

967 `sys_ui_action` rows fill `client_script_v2`. 924 of them hold only the empty template `function onClick(g_form) {}`. [PDI]

### 10.5.4 UI Component

The action renders a component in place. The component is a `sys_ux_lib_component` row. 12 different components are in use. [PDI]

`action_attributes` holds the properties of the component as JSON. Tokens work in the values. [PDI]

```json
{"activityView":"stacked","playbookExperienceId":"98e09a560f2200102920c912d4767e1a","parentSysId":"{{sysId}}","parentTable":"{{table}}","compactMode":"false","recordGeneratorQuery":"{{query}}","isNewParentRecord":"{{isNewRecord}}"}
```
[PDI] (action `playbook` on `incident_task`, `form_position=related_item`)

The stored value of this row has zero-width characters inside some braces. An exported copy in a GitHub repository shows the same. [PDI] [GH] A writer should not copy these characters.

The tabs of the contextual side panel are Form actions of this type. They have `form_position=contexual_sidebar`. [PDI]

| `action_name` | `ui_component` | `table` | `icon` | `order` | `model_field_required` |
|---|---|---|---|---|---|
| `attachments` | `now-record-common-attachments-connected` | `global` | `paperclip-outline` | 200 | formModal, table, sysId, gForm, isReadOnly |
| `templates` | `now-record-common-templates-connected` | `global` | `document-outline` | 300 | gForm, sysId, table, currentUser |
| Agent Assist | `now-agent-assist` | one row per table | `graduation-cap-outline` | 100 | isNewRecord, sysId, table, fields |

[PDI]

The Agent Assist row needs `action_attributes={"cxsTableConfig":"<sys_id>"}`. The sys_id is a Contextual Search table configuration. Without it the tab shows "invalid configuration". [PDI] [VID 5UDDrgZcWqs 1:09]

### 10.5.5 Client Action (older)

`dispatch_action` is the Agent Workspace generation. The row uses `action`, a reference to `sys_declarative_action_definition` (10.7). It can also hold `client_action` and the inline `action_payload`. [PDI]

The platform keeps both generations side by side. `create-new` and `create-new-uxf` both exist on `table=global`. The same is true for `edit_({{count}})` and `Export`. [PDI]

### 10.5.6 UI interaction

The row points to a `sys_ui_interaction` record and fills `interaction_input_map`. Dynamic values use tokens such as `{{table}}`. The action needs no add-on event mapping. [DOC]

The official documents offer this type for form, list and related list actions only. [DOC]

12 rows use this type. 11 come from the scope `sn_interaction_bui`. One is the Row Action `assign_to_me` on `task`. [PDI] Sibling rows say in their description: "This Declarative Action is provided as a reference example ...". [PDI]

One video presents UI interactions as a new construct beside declarative actions and UI actions. [VID t24x-oH_-j0 38:34] Another says that authors build them in the "UI interaction builder within UI Builder". [VID OJsgx_6z1oU 26:20]

On dev435256 the UI interaction builder opens, but its canvas stays empty. [PDI] No interaction showed a step list. [PDI] So this chapter reads the steps from the `sys_ui_interaction` row, not from the builder.

We tested three interactions as `admin`. [PDI] "Assign to me" has the type List. "DEMO Create new record" has the type Generic and is in a read-only scope. "UIBM test interaction" is a new empty row of the type Generic. We opened each one by the URL `/now/builder/ui/interaction/<sys_id>`. We also opened them from the UI Builder home page: More > UI interactions. We waited more than 60 seconds each time. [PDI]

The builder never creates its canvas. [PDI] The page mounts the diagram host element `sn-db-go-diagram`. Its component id is `INTERACTION_DIAGRAM_BUILDER_COMPONENT`. The page also loads the GoJS library, version 3.0.20. But the page has 0 canvas elements. The code renders the diagram container only when two values are true: the state `customShapesLoaded` and the property `canvasReady`. [PDI]

The console error is not the cause. [PDI] The error is `TypeError: Cannot read properties of undefined (reading 'allRecordsSelected')`. It shows only for interactions of the type List. The "Test values" code reads `actionBarProps.daModel` there, and that value is undefined. Generic interactions log no error, and their canvas is empty too. [PDI]

Only one network call fails. It is `/api/sn_uibtk_api/buildertoolkit/ai/nap_enabled`, with HTTP 400. [PDI]

Every UI Builder page on dev435256 shows this banner: "Update to the latest version of UI Builder in the ServiceNow Store to see new features." [PDI] So we first named an outdated UI Builder store app as a likely cause. At that time UI Builder (`sn_ui_builder`) was at version 30.0.31. The toolkit apps (`sn_uibtk*`) were at 30.0.20. [PDI]

The old version is not the cause. [PDI] On 2026-11-27 we updated UI Builder to 30.1.12 and the toolkit apps to 30.1.3. Then we opened "Assign to me" again. The canvas is still empty, and the page still has 0 canvas elements. Four things are ruled out: the UI Builder version (30.0.31 or 30.1.12), the browser extension, the user and the entry point. [TEST]

**The cause is a missing Diagram Builder record.** A read-only diagnosis of 2026-11-28 found it. [PDI] The notes are in `notes/instance/interaction-builder-diagnosis-2026-11-28.md`. The evidence is in `tests/uibt/INTERACTION-DIAG/result.md`.

1. At start, the builder asks the server for one fixed record: the `sn_diagram_builder_instance` row with the `sys_id` `9e5cf921436352109d3da2e285b8f22c`. The id is fixed in the client code. That code is the asset `@devsnc/sn-interaction-builder/index` in `sys_ux_lib_asset.content`. [PDI]
2. The row is not on the instance. It is also not in `sys_metadata`, `sys_update_xml`, `sys_update_version` or `sys_metadata_delete`. So it was never installed. Nobody deleted it. [PDI]
3. The GraphQL query `snDiagramBuilder.BuilderQueries.getInstanceById` returns `null` for this id, with the error "Error occurred while executing the resolver". For a sample instance row that exists, the same query works. [PDI]
4. Without the answer, the diagram never gets `builderConfig` and `diagramJSON`. The action `GO_DIAGRAM__CANVAS_READY` is sent only when `diagramJSON` changes. So the property `canvasReady` stays false. [PDI]
5. The view of `sn-db-go-diagram` returns nothing while `canvasReady` is false. So the page makes no container and no canvas. [PDI]
6. The builder shows no error. The page loads, the toolbox loads, and the canvas stays empty. [PDI]

In the browser, the provider element `sn-interaction-builder` shows the same state: 8 custom shapes, `builderConfig` = `{}`, `instanceId` = `""` and `canvasReady` = `false`. [PDI]
The missing row is not alone. 11 more fixed ids of the builder code are missing too. The code uses them as node ids and shape template ids. The app in the scope `sn_interaction_bui` holds 269 files, and none is a `sn_diagram_builder_*` row. So the whole Diagram Builder data set of the UI interaction builder is missing. [PDI]
So the UI interaction builder depends on Diagram Builder data: one `sn_diagram_builder_instance` row, its `sn_diagram_builder_configuration` row, node types and shape templates. [PDI]

These things are not the cause. [PDI]

- The HTTP 400 on `/api/sn_uibtk_api/buildertoolkit/ai/nap_enabled`. No code in the chain reads it.
- The custom shapes. `getCustomShapes` returns 8 shapes, and `sn_diagram_builder_shape` has 34 rows.
- A property, a plugin check or a licence check. The chain has none. The plugin `com.servicenow_now_diagram` is active.
- The 8 "Skipped Error" rows of the UI Builder update (chapter 16, section 16.9.8). They are 4 pages and 4 screens. `sys_upgrade_history_log` has no row for the plugins `sn_interaction_bui` or `sn_diagram_builder`, and no row for the missing file.
- An old UI Builder store app. The missing data is not part of the UI Builder app. That is why the update to 30.1.12 did not help.

Four store apps of the chain are behind their latest version. [PDI]

| `sys_store_app.scope` | `version` | `latest_version` |
|---|---|---|
| `sn_interaction_bui` (@devsnc/sn-interaction-builder) | 30.0.3 | 30.0.6 |
| `sn_diagram_builder` (Diagram Builder) | 30.1.0 | 31.0.1 |
| `sn_ui_interaction` (@devsnc/behavior-ui-interaction) | 30.0.5 | 30.0.7 |
| `sn_ui_int_modals` (@devsnc/sn-ui-interaction-modals) | 30.0.5 | 30.0.7 |
| `sn_ui_builder` (UI Builder) | 30.1.12 | 30.1.12 |

**The proposed fix.** We asked the owner first. [PDI] The plan had three steps.

1. Update the four store apps that are behind. Then check that the `sn_diagram_builder_instance` row exists.
2. If the row is still missing, repair the app that ships it. The first plan named `sn_interaction_bui` and `sn_diagram_builder`. That was wrong: the files are in `sn_ui_int_modals` (below).
3. If the row is still missing, the builder cannot draw its canvas on this instance.

We cannot make the rows by hand. They are vendor records with scripts, and we do not have their content. [PDI]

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

The JSON that the builder writes on a save is still not known. [UNSURE] The two figures of the builder were not replaced.

We found these facts about the entry points. [PDI]

- The Create menu of UI Builder offers Experience, Component, Page collection, Controller, Preset and UI interaction. [PDI] An earlier check missed the last entry. Create > UI interaction opens a form with Name, Type and Description. We created "UIBM created in builder" this way on 30.1.12. The builder opened it, and its canvas stayed empty too. [TEST]
- A clean browser gives the same result. On 2026-11-28 the test user `uibm.t.session` opened "Assign to me" in a browser with no extensions, at 1600 x 900. The diagram host was mounted, and the page had 0 canvas elements. [TEST] So the Chrome extension "SN Utils" is not the cause. The user `admin` is not the cause either.
- The UI interactions list in UI Builder has no New button.
- The classic form `sys_ui_interaction.do?sys_id=-1` works for a new row.
- An interaction in a read-only scope shows this banner: "Private application scope. The UI interaction is in the <app> application scope and can't be edited."

![The UI interaction builder with "Assign to me" open. Only the "Test values" panel shows. The canvas stays empty on dev435256, so no step list shows.](../images/req-ch10-07.jpg)

**The table `sys_ui_interaction`.** Its label is "UI interactions". It extends `sys_metadata`. It is in the package "UI interactions". It has 11 rows. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `label` | Label | translated_text, mandatory | The name | `Assign to me` |
| `description` | Description | translated_text | Free text | |
| `type` | Type | reference to `sys_ui_interaction_type`, mandatory | Generic, Form or List | List |
| `inputs` | Inputs | json | An array of input definitions | see below |
| `steps` | Steps | json | An object with one key for each step | see below |
| `on_start` | On start | string | The id of the first step. Two ids with a comma appear on one row. | `server_script_1` |
| `step_definitions` | Step definitions | glide_list of `sys_ui_interaction_step_definition` | The step definitions in use | |
| `required_translations` | Required translations | json_translations | Messages for run time | |
| `required_builder_translations` | Required builder translations | json_translations | Messages for the builder | |
| `active` | Active | boolean, default `true` | On or off | `true` |

[PDI]

`sys_ui_interaction_type` has 3 rows: Generic, Form and List. [PDI]

The 11 interactions: [PDI]

- "Assign to me" (List), Global scope.
- "Execute UI action and redirect" (Form), scope `sn_now_record_form`.
- "New form action" (Form) and "New list action" (List), scope `sn_ne_menu_editor`.
- Seven "DEMO ..." rows, scope `sn_interaction_bui`. Examples are "DEMO Reassign" (List) and "DEMO Close incident" (Form).

4 of the 12 action rows point to interaction sys_ids that have no row on the instance. Their action names are `create_incident_task`, `create_problem`, `save_record` and `validate_form`. [PDI]

One element of `inputs`, from "Assign to me": [PDI]

```json
{
    "defaultValue": "",
    "description": "Table name",
    "label": "Table",
    "name": "table",
    "required": true,
    "type": "string",
    "typeMetadata": { "translatable": false }
}
```

One step of `steps`, from the same row, shortened: [PDI]

```json
{
  "refresh_list_1": {
    "id": "refresh_list_1",
    "inputs": { "hideLoader": { "type": "JSON_LITERAL", "value": false } },
    "label": "Refresh list 1",
    "nextSteps": { "success": [] },
    "nextStepsOrder": "[\"success\"]",
    "stepDefinition": "5988393aff232210d893fffffffffffe"
  }
}
```

| Key of a step | What it holds |
|---|---|
| `id` | The step id. It is the same as the key of the step. |
| `label` | The name of the step in the builder |
| `stepDefinition` | The sys_id of a `sys_ui_interaction_step_definition` row |
| `inputs` | The input values. They use the types `JSON_LITERAL`, `TRANSLATION_LITERAL`, `EVENT_PAYLOAD_BINDING`, `DATA_OUTPUT_BINDING` and `MAP_CONTAINER`. |
| `nextSteps` | An object. Each key is an outcome such as `success`, `if` or `else`. Each value is an array of step ids. |
| `nextStepsOrder` | The outcome names as a JSON array inside a string |

[PDI]

A binding address that starts with `inputs` reads an input of the interaction, for example `["inputs", "sysId"]`. An address that starts with a step outcome reads the result of that step, for example `["server_script_1-success", "result", "message"]`. [PDI]

The action row gives the inputs their values. The Row Action `assign_to_me` holds this `interaction_input_map`: [PDI]

```json
{
    "sysId": "{{sysId}}",
    "table": "{{table}}"
}
```

**Step definitions.** `sys_ui_interaction_step_definition` has 40 rows. Its fields are `label`, `description`, `step_type`, `toolbox_category`, `associated_types`, `input_definitions`, `step_options`, `events`, `required_builder_translations` and `active`. [PDI]

| `toolbox_category` | `step_type` | Step labels |
|---|---|---|
| `alert` | `page` | Add alert notification |
| `field_action` | `form` | Add field message, Clear field message(s), Clear field messages by type, Clear field value, Set field invalid, Set field label, Set field placeholder value, Set field read-only, Set field required, Set field value, Set field visibility |
| `form_action` | `form` | Add form alert, Clear all form alerts, Clear form alerts by type, Execute UI action, Execute client script, Refresh form, Save, Show/hide annotations, Submit form using UI action, Validate |
| `list_action` | `list` | Execute client script, Group by column, Refresh list, Set query, Sort |
| `logic` | `internal` | If/else |
| `modal` | `display_content` | Alert, Confirm, Confirm and destroy, Create modal, User input |
| `modeless_dialog` | `display_content` | Create modeless dialog, Form |
| `navigation` | `page` | Close workspace tab, Navigate to URL, Navigate to record, Navigate to route |
| `script` | `script` | Server script |

[PDI]

The `form` steps list the Form type in `associated_types`. The `list` steps list the List type. The other steps leave the field empty. [PDI] The choice lists also hold `toolbox_category=flow_action` and `step_type=flow`. No step definition row uses them. [PDI]

How the platform runs the steps was not tested. [UNSURE]

## 10.6 Payload tables

A client action is three kinds of record: one definition, its fields and its mappings.

### 10.6.1 `sys_declarative_action_payload_definition`

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `action_key` | Key | string, mandatory | The key of the client action | `CREATE_NEW_RECORD` |
| `label` | Label | string | A name | `Create New Record` |
| `description` | Description | string | Free text | `Edit Selected Records` |
| `applicable_to` | Applicable To | glide_list of `sys_declarative_action_model_definition`, mandatory | The models that can use it | List, Related List |
| `payload_template` | Payload | json | The payload as JSON, with tokens | see below |
| `payload_field_table` | Payload field table | string | Name of the variable table of the payload fields | `var__m_sys_declarative_action_payload_field_<definition sys_id>` |

[PDI]

The instance has 247 rows with 224 different keys. `CREATE_NEW_RECORD` appears 7 times and `NAVIGATION` 4 times. So the key is not unique in the table. [PDI] One video calls the key unique. [VID OzUPW2h_PSo 4:33] 58 rows have an empty `payload_template`. [PDI] The payload may be empty. [VID TyFm1DI_8qE 10:41]

Keys use upper case with underscores. Some have a prefix and a `#`, such as `DA#COPY_SYS_ID`. [PDI]

The data shows the key and the payload only. In the worked chains of 10.12, the add-on event mapping names the target event. The key does not match the name of the target event there. [PDI] Test UIBT-57 gives the answer: `action_key` ties nothing. [TEST] The key `UIBM_T57_ACTION` matched no other value in the chain, and the chain worked. The add-on event mapping alone links the action to the page event.

The payload of the platform "New" action:

```json
{ "route": "record",
  "fields": { "table": "{{table}}", "sysId": "-1" },
  "params": { "query": "{{query}}", "parentTable": "{{parentTable}}", "parentRecordSysId": "{{parentRecordSysId}}" },
  "parent_table": "{{parentTable}}",
  "additional_data": { "query": "{{query}}" } }
```
[PDI] (definition `08913e7273131010a0a79329faf6a78b` "Create New Record", `action_key=CREATE_NEW_RECORD`)

Many payloads have the keys `route`, `fields` and `params`. This is the shape of a UI Builder route: a route name, its required fields and its optional parameters (chapter 3). [PDI]

A payload value can be a function call in text. The value `"translate('Add')"` appears in a label. The matching mapping row lists the message in `required_translations`. [PDI]

### 10.6.2 `sys_declarative_action_payload_field`

The table extends `var_dictionary`. Each row is one leaf key of the payload template. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `model` | reference to `sys_declarative_action_payload_definition` | The definition that owns the field | Create New Record |
| `configurable` | boolean, default `true` | Hint: "Assign value per instance" | `true` |
| `element` (inherited) | string | The key. `@` separates the levels of a path. | `fields@sysId` |
| `column_label` (inherited) | string | A label | `sysId` |
| `internal_type` (inherited) | string | The type | `string` |
| `default_value` (inherited) | string | The token or the fixed value | `{{table}}` |
| `max_length` (inherited) | integer | Length | `100` |
| `order` (inherited) | integer | Order | `100` |
| `name` (inherited) | string | The variable table name | `var__m_sys_declarative_action_payload_field_<definition sys_id>` |
| `model_id` (inherited) | string | The definition sys_id again | |

[PDI] [GH] [SHARE]

The "New" payload above gives eight payload fields: `route` (default `record`), `fields@table` (`{{table}}`), `fields@sysId` (`-1`), `params@query`, `params@parentTable`, `params@parentRecordSysId`, `parent_table` and `additional_data@query`. [PDI]

A path can have three levels: `params@setFieldOnSave@state`. [PDI]

### 10.6.3 `sys_declarative_action_payload_mapping`

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `label` | Label | string | A name. The rule depends on the write path. A form save writes the definition label, a space and the model name: "UIBM S18 Payload Form" (test B1-18). A Table API insert writes the definition label, a space and the model sys_id (test UIBT-57). [TEST] | `Create New Record List` |
| `action_payload_definition` | Action Payload Definition | reference, mandatory | The definition | Create New Record |
| `model` | Model | reference to `sys_declarative_action_model_definition`, mandatory | The action model | List |
| `payload_map` | Map | template_value | The values of the payload fields | see below |
| `required_translations` | Required translations | json_translations | Hint: "JSON Array, holding the translations required by this payload mapping" | `[{"message":"Add","code":"sn_sow_inc","comment":""}]` |

[PDI]

A definition has one mapping row for each model in `applicable_to`. "Create New Record" has two: "Create New Record List" and "Create New Record  Related List". [PDI]

`payload_map` has the form of an encoded query. Each part is `key=value`. The parts are joined with `^`. The string ends with `^EQ`. [PDI] [GH]

```
additional_data@query={{query}}^params@parentRecordSysId={{parentRecordSysId}}^params@parentTable={{parentTable}}^params@query={{query}}^route=record^fields@table={{table}}^parent_table={{parentTable}}^fields@sysId=-1^EQ
```
[PDI]

59 mapping rows hold only `EQ`. [PDI]

When an author saves the payload JSON, the platform makes the mapping and the payload field rows. Saving the JSON again makes them again. [VID OzUPW2h_PSo 9:58] [VID TyFm1DI_8qE 10:41] A Table API insert of the definition does the same. [TEST] In test UIBT-57 the platform made two payload field rows and one mapping row. The `payload_map` was `table={{table}}^sysId={{sysId}}^EQ`. The label was `UIBM T57 Payload 360935e9534723003eddddeeff7b127d`. So a writer that uses the Table API must not write these rows again. A second copy doubles them.

Test B1-18 saved a definition on its platform form. [TEST] The template was `{ "table": "{{table}}", "sysId": "{{sysId}}", "note": "UIBM S18" }`, with **Applicable To** = Form. The platform added these rows:

- three `sys_declarative_action_payload_field` rows: `table`, `sysId` and `note`. Each has `internal_type` string, `max_length` 100, `configurable` true and `order` 100;
- three `sys_documentation` rows, one label per field;
- one `sys_declarative_action_payload_mapping` row with `label` = "UIBM S18 Payload Form" and `model` = Form.

The definition also showed a value in `payload_field_table`. The platform did not fill it at the save. It is a calculated field, and the platform computes it on every read (chapter 18, section 18.6.6). [PDI] A key with a literal value becomes a field row too. Its `default_value` is the literal, here `UIBM S18`. The literal reached the handler at run time. The `payload_map` was `sysId={{sysId}}^note=UIBM S18^table={{table}}^EQ`. The order of the parts is not the order of the template. Do not rely on the order.

### 10.6.4 The override on the assignment

`sys_declarative_action_assignment.payload_map` replaces values of the mapping for one action. 24 rows use it. [PDI]

A related list action of the package "Content Taxonomy" shows the use. Its client action has the template `{"route": "taxonomy-topic-selection", "fields": {"sysId": "{{sysId}}", "table": "{{table}}"}}`. The assignment sets `payload_map=fields@sysId={{parentRecordSysId}}^fields@table={{parentTable}}^EQ`. So the payload carries the parent record, not the row of the related list. [PDI]

More real values from a community app, one per model:

```
Form:           episodeId={{fields.x_snc_da_demo_podcast_episode.value}}^EQ
Evam:           audioFileUrl={{sysId}}^episodeId={{sysId}}^startAtTime=00:01:00^EQ
Catalog wizard: audioFileUrl={{variables.audio_file_url}}^EQ
Playbook Card:  fields@episodeId={{associated_record}}^EQ
Playbook:       routeName=tokyo-image^EQ
```
[GH]

The "New" action can fill a new record through this field. Set `query` to an encoded query such as `short_description=test1`. Two `query` keys exist in the payload map. The speaker set the first one. [VID LXzvbmHRTkY 2:40]

In the form, the payload map is in the Advanced view, on the tab "Action Attributes". [VID Y8gfGxmj-zM 201:20]

## 10.7 `sys_declarative_action_definition`

This is the older client action record. It has 16 rows. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `name` | Action Name | string | A name | `Create New` |
| `action_type` | Action Type | choice, default `action_component` | `action_component`=UI Component, `dispatch_action`=Client Action, `server_script`=Server Script | `dispatch_action` |
| `dispatch_action` | Action Dispatch | string | The name of the dispatched action | `ITEM_SELECTED` |
| `action_component` | Action Component | reference to `sys_ux_lib_component`, mandatory in the dictionary | The component | `now-agent-assist` |
| `action_component_tag` | Action Component Tag | string, mandatory in the dictionary | The tag of the component | `now-record-common-templates-connected` |
| `applicable_to` | Applicable To | glide_list of models, mandatory | The models | List |
| `confirmation_required` | Confirmation Required | boolean, default `false` | Ask first | `true` |
| `confirmation_message` | Confirmation Message | translated_text | The question | `Remove the selected record(s)?` |
| `description` | Description | string | Free text | `Navigate to a route in the application` |
| `workspace` | Workspace | reference to `sys_aw_master_config` | A legacy workspace | Agent Workspace |

[PDI]

The 16 rows:

| `name` | Kind | Value | Models |
|---|---|---|---|
| Create New | dispatch | `ITEM_SELECTED` | List |
| Create New | dispatch | `PREVIEW_RECORD` | Related List |
| Edit | dispatch | `DA#EDIT_SELECTED` | List, Related List |
| Open Record | dispatch | `REFERENCE_INFO_CLICK` | Field |
| Open URL | dispatch | `DECLARATIVE_ACTION#OPEN_LINK` | Field |
| Call Number | dispatch | `PHONE_ADDON_ACTION_CLICK` | Field |
| Navigate | dispatch | `NAV_ITEM_SELECTED` | UXF (scope `sn_canvas_core`) |
| Delete | server script | | List, Related List |
| Remove | server script | | Related List |
| Assign to me | server script | | List, Related List |
| Templates | component | `now-record-common-templates-connected` | Form |
| Attachments | component | `now-record-common-attachments-connected` | Form |
| Agent Assist | component | `now-agent-assist` | Form |
| Reference Search | component | `sn-declarative-reference-search` | Field |
| Open Template Selector | component | `sn-article-template-selector` | List (scope `sn_ui_knowledge`) |
| Interceptor | component | `sn-itsm-new-record-interceptor` | List, Related List, Form (scope `sn-itsm-new-record`) |

[PDI]

The dictionary marks `action_component` and `action_component_tag` as mandatory. The dispatch rows and the server script rows leave the tag empty. So the form can enforce the rule only for the component type. [PDI] Read-only case UIBT-148 read the UI policy. It is "Show / Hide action comonent on action type selection" (`6d6f347553332300099addeeff7b12a9`). It makes `action_component` mandatory and visible for the type `action_component`. [PDI] So the form rule is shown for `action_component`. It is not shown for `action_component_tag`: the policy action on the tag has `mandatory=ignore` and only shows or hides the field. How the form treats the hidden tag was not seen. [UNSURE] The table has 16 rows. The 6 rows of the type `action_component` fill both fields. The 7 `dispatch_action` rows and the 3 `server_script` rows leave both empty. [PDI]

102 assignment rows still fill `action`. The new "New" action (`create-new-uxf`) also keeps the old pair `action` and `action_payload`. [PDI]

## 10.8 Add-on event mappings

A `sys_ux_addon_event_mapping` row connects a declarative action to a handled event. A handled event is an event that a page or a controller accepts from outside (chapter 6). A controller is a shared data resource that holds logic for components (chapter 8). The author does not edit the page. [PDI]

The table has no menu module. Open it by name: `sys_ux_addon_event_mapping_list.do`. [DOC] [VID E9FhNpk0Mwk 10:40] It also shows as a related list on the action assignment. [DOC]

![The UX Add-on Event Mapping form of "[SOW] Incident Resolve UXF". Source element ID is `ui_action_bar`. Parent Macroponent is "SRP Record".](../images/req-ch10-02.jpg)

### 10.8.1 Fields

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `name` | Event Mapping Name | string(255), mandatory | Hint: "Name of Event Mapping" | `[SOW] Incident Resolve UXF` |
| `description` | Description | string(4000) | Free text | `Open Manage (Slush Bucket) In MAW` |
| `active` | Active | boolean, default `true` | On or off | `true` |
| `source_da` | Source Declarative Action | reference to `sys_declarative_action_assignment` | Hint: "Declarative Action used as Source Event" | `sow_incident_resolve` |
| `source_element_id` | Source element ID | string(255) | Hint: "ID of element emitting the source event" | `ui_action_bar` |
| `parent_macroponent` | Parent Macroponent | reference to `sys_ux_macroponent` | Hint: "Macroponent that contains this Event Mapping" | SRP Record |
| `source_component` | Source Component | reference to `sys_ux_macroponent` | Hint: "The component emitting the source event" | Record List Header |
| `controller` | Controller | reference to `sys_ux_controller` | Hint: "Controller that handles the target event" | List Controller |
| `target_event` | Target Event | reference to `sys_ux_event` | Hint: "Handled Event on the Macroponent that this mapping targets" | `RECORD#OPEN_MODAL` |
| `target_payload_mapping` | Target Payload Mapping | json | Builds the payload of the target event | see 10.8.4 |
| `sys_domain` | Domain | domain_id, default `global` | Domain | `global` |
| `sys_domain_path` | Domain Path | domain_path, default `/` | Domain path | `/` |
| `sys_overrides` | Override | reference to `sys_ux_addon_event_mapping` | A domain override | |

[PDI]

A macroponent is the record of a page or a component, a row in `sys_ux_macroponent` (chapter 4).

### 10.8.2 Two forms of a mapping

All 429 rows fill `source_da`. The other source and target fields come in two sets. [PDI]

| Form | Fields filled | Rows | Meaning |
|---|---|---|---|
| Page form | `parent_macroponent` and `source_element_id` | 356 have `parent_macroponent`. 331 have both fields. | The action shows in one element of one page. The target is a handled event of that page. |
| Controller form | `controller` and `source_component` | 93 | The action shows in one kind of component. The target is an event of a controller. |

[PDI]

The two forms can mix. 20 rows fill `controller` and `parent_macroponent` together. [PDI]

In the page form, `source_element_id` is the `elementId` of a node in the composition of the page. The composition is the component tree in `sys_ux_macroponent.composition` (chapter 4). [GH] [SHARE]

In the controller form, the row is not tied to one page. An example in the scope `sn_now_list_common`: name "List Action Bar - New", `source_da`=`create-new-uxf`, `source_component`="Action bar", `controller`="List Controller", `target_event`=`LIST_CTRL#NAV_ITEM_SELECTED`. [PDI]

**A duplicated variant copies its page-form mappings (test UIBT-202).** [TEST] "Duplicate" in UI Builder 30.1.12 copied the 3 mapping rows of the variant "Branding Settings default". Each copy has `parent_macroponent` = the new page. Each keeps `source_element_id`, `source_da`, `target_event` and the payload mapping of its source. The copies got `sys_package` = `global`. The source rows did not change. So a copied variant keeps its action buttons working, and the copies belong to the customer. Chapter 16, section 16.9.3, has the detail. A copy of a scoped mapping was not tested. [UNSURE]

The form of the record makes this hard for authors. **Target event** stays empty until **Parent macroponent** or **Controller** is set. [VID gKSzs4LLdpA 13:14] Choosing a parent macroponent hides other fields. [VID gIePb4VuGaY 19:15] In one video the pair Source component and Controller did not show the page event. The pair Source element ID and Parent macroponent did. [VID gKSzs4LLdpA 13:14]

### 10.8.3 Source element ids

The most used values of `source_element_id`:

| Value | Rows | Where the action shows |
|---|---|---|
| (empty) | 98 | Controller form rows and others |
| `record_page_tabs_1` | 84 | The tabs of a record page, for related list actions |
| `list_1` | 55 | A list on a page |
| `ui_action_bar` | 46 | The action bar of a record page |
| `nowVisualBoardMacroponent` | 23 | A Kanban board |
| `record_list_header_1` | 14 | The header of a record list |
| `record_list_header` | 10 | The header of a record list |
| `list` | 10 | The list of the platform list page |
| `task_list` | 8 | A list with that id |
| `data_row_1` | 7 | A card row of EVAM |
| `announcements_data_set` | 7 | A data set component |
| `catalog_wizard_connected_1` | 6 | A catalog wizard |

[PDI]

The value is the id of the element on that page. An author reads it in UI Builder. The value `ui_action_bar` is right for the record page that Fluent `Workspace()` makes. Test UIBT-57 proved this. [TEST] For a List component on a custom page, the value is the `elementId` of that list. Test UIBT-58b used `list_1`, and the click reached the page event. [TEST] With a wrong value the button shows, but a click does nothing. The console shows no message. [TEST] One speaker says that the root id of a Record list fails silently. The id of the list header works. [VID TyFm1DI_8qE 18:05] A community demo uses `form`, `incident_form`, `data_row`, `catalog_wizard` and `playbook`. [GH]

A portal app on GitLab has 40 mapping rows. All of them are for EVAM cards. Their values are `data_row_1`, `data_row_2` and `data_row_3`. Each value is one data set on the page. [GH] A workspace app on GitHub has 5 mapping rows with the value `list`. Its list page is a copy of the platform list page. [GH]

### 10.8.4 `target_payload_mapping`

The value is a JSON object. 34 of the 429 rows leave the field empty. In every other row the top level is a container. [PDI]

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "route":  { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["route"] } },
    "fields": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["fields"] } },
    "params": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["params"] } }
  }
}
```
[PDI] (mapping "[SOW] Incident Resolve UXF", sys_id `81507e9643332110361dff53e9b8f2bc`; key order changed for reading)

| Key or type | What it means |
|---|---|
| `type: "MAP_CONTAINER"` | An object. Its keys are in `container`. |
| A key in `container` | The name of one payload field of the target event |
| `type: "EVENT_PAYLOAD_BINDING"` | Takes a value from the payload of the declarative action |
| `binding.address` | An array that holds the path of the value in the action payload |
| `type: "JSON_LITERAL"` with `value` | A fixed value |
| A nested `MAP_CONTAINER` | Builds an object from many action payload keys |
| `type: "DATA_OUTPUT_BINDING"` | Takes a value from the output of a data resource. The address starts with the id of the data resource. Seen in 1 row. |
| A plain string value | `"multiInstField": "sysId"`. 109 rows hold this key. |

[PDI]

Across all rows the types appear this often: `EVENT_PAYLOAD_BINDING` 1,716 times, `MAP_CONTAINER` 550, `JSON_LITERAL` 257 and `DATA_OUTPUT_BINDING` 2. [PDI]

The row with `DATA_OUTPUT_BINDING` is "Start Playbook Event Mapping" in the scope `sn_playbook_exp`. One of its keys: [PDI]

```json
"input": {
    "type": "DATA_OUTPUT_BINDING",
    "binding": { "address": ["playbook_activity_ui_controller_1", "playbookCardProperties", "launcherInputs"] }
}
```

The same row holds a literal with a null value: `"parentRecord": { "type": "JSON_LITERAL", "value": null }`. [PDI]

The key on the left is the payload field of the handled event. The address on the right is the key of the payload definition of the action. [VID ktoBZ_GBg3I 63:17]

The address can differ from the key. The mapping "Announcement EVAM Action" maps `sys_id` from the address `["sysId"]`. [PDI]

A mapping can send fixed values only:

```json
{"container":{"eventName":{"type":"JSON_LITERAL","value":"SOW_ADMIN_CENTER_LIST#DEACTIVATE_BUTTON_CLICKED"},"eventPayload":{"type":"JSON_LITERAL","value":""}},"type":"MAP_CONTAINER"}
```
[PDI] (scope `sn_sow_itsm_admin`, `source_element_id=record_list_header_1`)

A mapping can nest containers. Section 10.12.4 shows a real one with `fields` and `params` as nested containers.

One exported mapping shows three value types together. Its name is "List New Problem task". Its target event is `LIST#OPEN_MODAL`. [GH]

```json
{ "type": "MAP_CONTAINER",
  "container": {
    "fields": { "type": "MAP_CONTAINER", "container": {
        "pageSubTitle": {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["pageSubTitle"]}},
        "pageTitle":    {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["pageTitle"]}},
        "sysId":        {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["sysId"]}},
        "table":        {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["table"]}},
        "useDomain":    {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["useDomain"]}} } },
    "params": {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["params"]}},
    "route":  {"type": "JSON_LITERAL", "value": "interceptor"},
    "size":   {"type": "JSON_LITERAL", "value": "lg"} } }
```
[GH] (app `ServiceNowTechnologyNikhil/Cafeteria-Management-Servicenow`, mapping sys_id `04576c6d536552109dac70c0a0490e62`)

One video shows a reference shape with no `MAP_CONTAINER` wrapper. [VID WISQjVQS7i4 11:55] Every sample row on the instance, in the GitHub exports and in the Share update sets has the wrapper. [PDI] [GH] [SHARE] Another speaker says the mapping must carry `"type": "MAP_CONTAINER"` or nothing passes. [VID Y8gfGxmj-zM 201:20]

Authors copy this JSON from a base system row and edit it. [VID 9Kldo72QG4I 23:50] [VID E9FhNpk0Mwk 10:40]

### 10.8.5 Target events

The most used target events by `sys_ux_event.event_name`: `RECORD#OPEN_MODAL` 102, `RECORD#NAV_ITEM_SELECTED` 68, `SIMPLE_LIST#OPEN_MODAL` 19, `RECORD#OPEN_CALL` 18, `RECORD#INFO_ICON_CLICKED` 12, `LIST#HANDLE_DECLARATIVE_ACTION` 12, `SOW_RECORD#NAV_ITEM_SELECTED` 10. 11 rows show no event name for their target event. [PDI]

The target event must be in `sys_ux_macroponent.handled_events` of the parent page. The page then handles it in `sys_ux_macroponent.internal_event_mappings`. [GH] [SHARE] The page event must exist before the mapping can target it. [VID WISQjVQS7i4 4:41]

The event `RECORD#OPEN_MODAL` has the label "[Record Page] Open modal". It is in the scope `sn_record_page`. Its `props` define five payload fields. [PDI]

| Payload field | `fieldType` | Label | Notes |
|---|---|---|---|
| `route` | string | Viewport modal - route | The `route_type` of a `sys_ux_app_route` |
| `fields` | json | Viewport modal - fields | The required fields of the route |
| `params` | json | Viewport modal - params (Optional) | The optional parameters of the route |
| `size` | choice | Modal size | `sm`, `md`, `lg`, `fullscreen` |
| `ariaLabel` | string | Arial label | The label is spelled "Arial" in the record |

[PDI]

### 10.8.6 The entry point in UI Builder

A video shows a section for this on the Events tab of the List component, named "declarative action event mappings". [VID Akpc0xarW6s 67:38] On dev435256 that Events tab has no separate section for declarative actions. [PDI] They show as preset-added handlers, such as "[Declarative actions] Execute client script - Data resource". [PDI] The official documents name the entry **Configure declarative action event mapping**. The author picks the action, adds an event handler, picks the handled event and adds payload values. [DOC]

Test B1-18 looked for this entry on a record page in UI Builder 30.1.12. [TEST] The editor has no place to map a declarative action to a page event. On the Action bar component (`ui_action_bar`), **Add event mapping** lists five events only: Add Notifications, DA client script execution requested, Redirect requested, Refresh requested and UI action selected. No declarative action is in the list, with or without test values. On the page Body, the Events tab lists the handled event and its handlers. So the editor edits `internal_event_mappings`, the handler side. It does not show, create or edit a `sys_ux_addon_event_mapping` row. The two mappings of the test page did not show anywhere in the editor. The way to make the link is the platform form of `sys_ux_addon_event_mapping`. That form has two more reference fields that are not on the default view: `controller` and `source_component`. The test did not check a List component.

![The Events tab of the component "list Related". A preset added the handler "[Declarative actions] Execute client script - Data resource".](../images/req-ch10-06.jpg)

For a Kanban board the author also fills a "Declarative action map" JSON on the component. After a save the mapping fields show blank but still work. [VID klm-HJr7KVE 21:10]

### 10.8.7 A relay field on the macroponent

`sys_ux_macroponent.da_relay_models` has the label "Action relay models". It is a glide_list of `sys_declarative_action_model_definition`. A macroponent with this field relays client actions of the listed models as its own dispatched events (chapter 6). [PDI] The field is empty in all pages of the sample sets. [GH] How the relay names the event is not known. [UNSURE] Test UIBT-127 read the data and did not settle it. Two macroponents use the field: "Related Records" (scope `sn_sow_record`, model Related List) and "Record Page Tabs". The 52 payload definitions of the Related List model have action keys such as `CREATE_NEW_RECORD`, `PREVIEW_RECORD` and `DA#IMPORT_MODAL`. Most keys have no dispatched event of that name on the component. So the relay does not need one `dispatched_events` row for each action key. [PDI] No runtime run was made.

### 10.8.8 Out-of-box actions with no mapping

One speaker looked at the out-of-box related list action "Add" in SOW. He found no event mapping row in its related list. [VID OzUPW2h_PSo 20:28] Read-only case UIBT-148 shows one cause. [PDI] The instance has 30 related list actions with the label "Add". 12 of them have `declarative_action_type` = `action_component`. Such an action renders a component and needs no mapping. All 12 have 0 `sys_ux_addon_event_mapping` rows. [PDI] The other 18 are `uxf_client_action` rows. 15 have 1 to 5 mappings. 3 have none, one of them in the scope `sn_sow_inc` on the table `task_location` (`0a31e90077e63010012f06e57b5a99ba`). [PDI] Which row the speaker opened is not known. [UNSURE] The instance shows that a similar SOW action does have a mapping. That mapping uses the controller form and has no `parent_macroponent` (10.12.4). [PDI]

## 10.9 UX actions: the action configuration

A UX Actions Configuration is a named anchor. It holds no logic. [PDI] [VID tlvaIk43JN4 5:17] Two kinds of content hang on it: links to declarative actions, and form action layouts.

![From the experience to the action records](../diagrams/ch10-ux-actions-chain.svg)

### 10.9.1 `sys_ux_action_config`

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `name` | Name | string(255), mandatory | The name | `SOW Actions` |
| `description` | Description | string(4000) | Free text | `Actions for List of UI Policy in Catalog Builder` |
| `active` | Active | boolean, default `true` | On or off | `true` |

[PDI]

The instance has 41 rows. None is in an `x_` scope. One is in the Global scope: "Inbound Integrations list actions". [PDI]

### 10.9.2 How an experience points to its action configuration

The experience has a `sys_ux_page_property` row with the name `actionConfigId`. The value is the sys_id of a `sys_ux_action_config` row. [PDI] [DOC]

| Field | Value on Service Operations Workspace |
|---|---|
| `sys_ux_page_property.sys_id` | `eb1e921b534130108b91ddeeff7b120e` |
| `sys_ux_page_property.page` | `aa881cad73c4301045216238edf6a716` (the `sys_ux_page_registry` row, path `sow`) |
| `sys_ux_page_property.name` | `actionConfigId` |
| `sys_ux_page_property.type` | `string` |
| `sys_ux_page_property.value` | `f03cde97534130108b91ddeeff7b12f5` ("SOW Actions") |
| `sys_ux_page_property.route` | empty |
| Scope | `sn_sow` |

[PDI]

12 experiences on the instance have this property. They include Asset Workspace, CMDB Workspace, Knowledge Center, Workflow Studio and Platform Analytics. [PDI]

"Now all forms and lists of this workspace are controlled through this action configuration." [VID Y8gfGxmj-zM 131:15] The property is "the base configuration for our actions on form and list, and field decorators". [VID ktoBZ_GBg3I 3:20]

A workspace made from scratch has no action configuration. Base workspaces ship with one. [VID Y8gfGxmj-zM 131:15] Tests UIBT-56 and UIBT-58 added one to a new workspace by Table API. [TEST] The rows are a `sys_ux_action_config` row and a page property `actionConfigId`. One speaker says a workspace made by App Engine Studio has the property already. [VID ktoBZ_GBg3I 4:13]

The sys_id can go to two more places. [DOC]

- The Record List Header property "Action configurations for declarative actions".
- The property `actionConfigId` of the List Controller.

The List Controller reads the page property with the binding `@context.app.actionConfigId`. [PDI] An exported list page stores the same binding on its List component: [GH]

```json
"actionConfigId": {
  "type": "CONTEXT_BINDING",
  "binding": { "address": ["actionConfigId"], "category": "app" }
}
```

That app has no `actionConfigId` page property. So the binding gives no value there. [GH]

A List component on a custom page can take the sys_id as a literal. Test UIBT-58b wrote `actionConfigId` this way. The list then showed the experience-restricted actions of that action configuration. [TEST] The result of the test states the rule: such a list shows an experience-restricted action only when its `actionConfigId` names the action configuration.

```json
"actionConfigId": { "type": "JSON_LITERAL", "value": "<sys_ux_action_config sys_id>" },
"hideDeclarativeActions": { "type": "JSON_LITERAL", "value": false }
```

Many action configurations have no page property that points to them. Component properties bind most of them (read-only case UIBT-148). [PDI] The instance has 42 `sys_ux_action_config` rows. 13 page property rows named `actionConfigId` point to 13 of them. Of the other 29, 22 are a literal `actionConfigId` in at least one macroponent. Example: the macroponent "Catalog items" (`ccccb74573021010e12d1e3014f6a7ca`). [PDI] 7 rows were found in no page property and in no macroponent field that the read searched. What points to those 7 is not known. [UNSURE]

### 10.9.3 `sys_ux_m2m_action_assignment_action_config`

This table links an action to an action configuration. It makes an experience restricted action show in that experience. [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `action_assignment` | Declarative Action Assignment | reference to `sys_declarative_action_assignment` | The action |
| `action_configuration` | Action Configuration | reference to `sys_ux_action_config` | The action configuration |

[PDI]

The table has 161 rows. [PDI] In the action configuration form these rows show under related lists such as "List actions", "Related List Actions" and "Decorators". A related list named "All declarative actions" shows every action that the platform resolves for the configuration. [VID Y8gfGxmj-zM 132:05] [VID ktoBZ_GBg3I 30:53]

The 13 links of "SOW Actions":

| Scope of the link row | `action_name` | Model | `table` | Implemented as | `experience_restricted` |
|---|---|---|---|---|---|
| sn_sow_inc | `create-new-uxf` | List | incident | uxf_client_action | true |
| sn_sow_inc | `add_child_incident` | Related List | incident | uxf_client_action | true |
| sn_sow_inc | `remove_child_incident` | Related List | incident | server_script | true |
| sn_sow_itsm_common | `assign_to_me` | List | task | server_script | true |
| global | `assign_to_me` | Row Action | task | interaction | true |
| global | `copy_url` | Row Action | global | uxf_client_action | true |
| global | `copy_sys_id` | Row Action | global | uxf_client_action | true |
| sn_sow | `copy_url` | Form | global | client_script | false |
| sn_sow | `open_article_template_selector` | List | kb_knowledge | uxf_client_action | true |
| sn_sow | `add_current_user`, `remove_current_user`, `add_multiple_users`, `add_multiple_records` | Field | global | uxf_client_action | true |

[PDI]

![The UX Actions Configuration "SOW Actions". The related list "All Declarative Action Assignments (13)" is open.](../images/req-ch10-03.jpg)

The field decorators "Add multiple users" and "Add me" ship only with "SOW Actions". To get them in another workspace, add the action configuration of that workspace to each action. [VID OtPgmxH1Pzs 0:48]

### 10.9.4 `sys_ux_form_action`

A UX form action is a wrapper. It points to one UI action or to one declarative action. A layout item can only pick a wrapper. [PDI] [VID iWkXekiKSto 7:55]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | translated_text, mandatory | | A name | `Resolve` |
| `description` | Description | string(4000) | | Free text | |
| `action_type` | Action Type | choice | `ui_action` | `ui_action`=UI Action, `declarative_action`=Declarative Action | `declarative_action` |
| `ui_action` | UI Action | reference to `sys_ui_action` | | The UI action | Close |
| `declarative_action` | Declarative Action | reference to `sys_declarative_action_assignment` | | The declarative action | `sow_incident_resolve` |
| `table` | Table | table_name, mandatory | `global` | The table | `incident` |
| `specificity` | Specificity | integer | | A number that the platform sets | `20` |
| `active` | Active | boolean | `true` | On or off | `true` |

[PDI]

The table has 179 rows: 109 with `action_type=ui_action` and 70 with `declarative_action`. [PDI]

Specificity here uses steps of ten. It is 0 for `table=global`, 10 for a base table and 20 for a first child table such as `incident`. Deeper tables have 30 and 40. Test UIBT-126 confirms the rule on insert: the platform stored 0 (`global`), 10 (`task`), 20 (`incident`) and 50 (`cmdb_ci_server`). A row written by hand for a UI action on `incident` got 20 too. [TEST] Some incident rows carry values from 700 to 1100. [PDI] [UNSURE]

The platform makes this record in two cases. It makes one when an author creates a declarative form action. It makes one when an author ticks **Workspace Form Button** on a UI action. In the second case an info message names "UX Form Action" and "UX Form Action Layout Item". In other cases the author makes it by hand. [VID Y8gfGxmj-zM 128:00] [VID vAF0j2it14U 0:41] A Table API insert has the same result in both cases. [TEST] In tests UIBT-56, UIBT-57 and UIBT-59 the platform made the `sys_ux_form_action` row and the layout item. The new rows had `table` = `incident` and `specificity` = `20`. A List action gets no such rows (test UIBT-58). [TEST]

### 10.9.5 `sys_ux_form_action_layout`

A layout is the action bar for one table in one action configuration. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | string(255), mandatory | | A name | `Incident` |
| `description` | Description | string(4000) | | Free text | |
| `action_config` | Action Config | reference to `sys_ux_action_config` | | The action configuration | SOW Actions |
| `table` | Table | table_name, mandatory | `global` | The table | `incident` |
| `specificity` | Specificity | integer | | A number that the platform sets | `20` |
| `order` | Order | integer | `0` | Breaks a tie between layouts | `0` |
| `use_layout_items_only` | Use layout items only | boolean | `false` | True on 5 of 27 rows | `false` |
| `active` | Active | boolean | `true` | On or off | `true` |

[PDI]

The hint of `order` reads: "Determines precedence when there are multiple records with the same level of specificity for a given table. A lower order number will be given priority over those with a higher order number." [PDI]

`use_layout_items_only` has no hint. Test UIBT-126 showed what each value does. [TEST]

| Value | Effect on the action bar |
|---|---|
| `true` | Only items with a link row in the layout show. |
| `false` | UI actions with `form_button_v2` join the bar with no link row. Declarative form actions still need a link row. |

- With `false`, two UI actions that had no link row in the layout joined the bar as buttons. No declarative action joined.
- The platform stores `true` on every insert of a layout, whatever the insert sends. [TEST] Tests UIBT-56 and UIBT-126 both sent `false` and read `true`. Only a later PATCH can set `false`.
- The change to `false` showed after about two minutes.

**Only one layout is used for a form (test UIBT-126).** [TEST] Layouts are not merged.

1. The layout with the highest `specificity` wins. An `incident` layout (30) won over a `task` layout (20) in the same action configuration.
2. Of two layouts with the same `specificity`, the one with the lowest `order` wins. Two `incident` layouts had 30 and 30. The layout with `order` 0 won over the layout with `order` 100. After a PATCH to `order` -100, the second layout took the bar. Every button of the first layout was gone.

So a second layout for a table can remove every custom button of the first one. Check the stock buttons and the custom buttons after each layout write.

6 of 27 layouts have no `action_config`. [PDI] A layout can also reach a page directly. The Form Controller of a record page has a property **Action layout** under Configure > Advanced. [DOC] [VID 9Kldo72QG4I 13:10] Switching the layout there drops every action that was only in the old layout. [VID 9Kldo72QG4I 13:10]

Two layouts exist for `table=incident`. [PDI]

| Layout `name` | sys_id | `action_config` | `specificity` | `use_layout_items_only` | Scope |
|---|---|---|---|---|---|
| Incident | `e28e161b534130108b91ddeeff7b1229` | SOW Actions | 20 | false | sn_sow_inc |
| UI interaction demo - form actions | `9743801743c02210b8b257d2cbb8f2b4` | UI interactions demo workspace | 30 | true | sn_interaction_bui |

[PDI]

The 10 layouts of "SOW Actions": Incident, Incident Task, Request, Request Item, Catalog task, Interaction, Outage, Group, Approval, and "Knowledge Feeback Task Record Page Config SOW". [PDI]

When an author saves a new layout, the platform adds layout items for the default buttons. Two videos count 11 items, such as Save, Delete and Compose email. [VID vAF0j2it14U 7:55] [VID Y8gfGxmj-zM 135:21] Test UIBT-126 found a part of the rule. [TEST] The platform adds LINK rows (`sys_ux_m2m_action_layout_item`) to layout items that already exist. A new `task` layout got 5 link rows: Save, Update, Compose Email, Copy URL and Delete. All five items have `table` = `global`. A new `incident` layout got 8: the same 5 plus "Create incident task", "Create outage" and "Close Incident". The instance has 13 active layout items on `global` and 21 on `incident`. So the platform does not take all of them. Why it takes these and not the others was not found. [UNSURE] Test UIBT-56 saw the same on a Table API insert of a layout for `incident`. [TEST] The platform added 9 link rows (`sys_ux_m2m_action_layout_item`) by itself. They point at stock layout items and at one test item. The items are Save, Update, Compose Email, Create incident task, Create outage, Close Incident, Copy URL and Delete. The ninth is the UI action item of test UIBT-59. All are wrappers of UI actions, plus Copy URL. The platform did not link our two declarative form actions. The platform rows have an empty `table`. One speaker says that a new layout takes over all global declarative actions, such as Save, Copy URL and Delete. The conditions of each action then decide if it shows. [VID 9Kldo72QG4I 9:49]

The `specificity` of a layout does not follow the table depth alone. Two layouts on `sysapproval_approver` have 10 and 20. Two layouts on `kb_feedback_task` have 20 and 30. Two layouts on `incident` have 20 and 30. In each pair the layout with the higher value has `use_layout_items_only=true`. But one layout on `kb_knowledge` has that flag and the value 10. [PDI] Test UIBT-126 found the rule for an insert: ten times (table depth + 1), with `use_layout_items_only` stored as `true`. A `task` layout got 20 and an `incident` layout got 30. A later PATCH of `use_layout_items_only` does not change the value. [TEST] The stock rows with other values, such as the `kb_knowledge` row with 10, are not explained. [UNSURE] Test UIBT-56 gave the first data point. [TEST] The new layout on `incident` got `specificity` = `30`. That is the table depth value 20 plus 10. The platform set it, whatever the insert sent.

**Form actions after an upgrade.** Two Community threads report that custom form actions vanished from a workspace form after an upgrade. They are reports, not our tests. [COMM] Chapter 16, section 16.9.11, point 6, has the full account.

| Upgrade | What users saw | What fixed it | Source |
|---|---|---|---|
| Washington DC to Xanadu | Every UI action of one custom workspace was gone, also Save. "Compose Email" and "Request Info" showed. The table extended the Case table. | Support said to make a `sys_ux_form_action_layout` row for the table. The layout items then filled by themselves. | [thread](https://www.servicenow.com/community/developer-forum/ui-actions-for-one-custom-workspace-have-disappeared-after/m-p/3201718) |
| Washington DC to Yokohama | Two custom workspaces showed a new set of buttons that did not work as before. | An own `sys_ux_form_action_layout` row helped in part. A second user deactivated the shipped row "Front-line Case Actions". | [thread](https://www.servicenow.com/community/csm-forum/ui-actions-in-workspace-disappeared-after-upgrade-from/m-p/3256363) |

- The "fill by themselves" part agrees with our test. In test UIBT-56 the platform added layout items to a new layout. [TEST]
- No post states the cause. Our reading: a shipped layout row for the Case table now also applies to tables that extend Case. It wins when the table has no layout row of its own. [UNSURE]
- So give each custom table its own `sys_ux_form_action_layout` row in the action configuration of its experience. Check the form actions after each upgrade.
- Deactivating a shipped row changes a vendor record. The next update of its app then skips that row (Chapter 16, section 16.9.2). Prefer an own row.
- Test UIBW-13 did not see the fault on UI Builder 30.1.12. [TEST] A custom table whose parent is not Task, with no `sys_ux_form_action_layout` row, showed **Save** on a new-record form in a workspace. After the insert of a layout row the platform linked 5 actions by itself (Save, Update, Compose Email, Copy URL, Delete), and the visible bar stayed the same. Limits: a new-record form only, no existing record, no upgrade in between, `admin` only. The reports are about tables that extend Case after an upgrade; they may be out of date or may need that case. [COMM] [UNSURE] Chapter 16, section 16.9.11.

### 10.9.6 `sys_ux_form_action_layout_item`

A layout item is one button or one group. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | string(255), mandatory | | A name | `Close Incident` |
| `label` | Label | translated_field, mandatory | | The text on the button | `Close` |
| `description` | Description | string(4000) | | Free text | |
| `item_type` | Item Type | choice | `action` | `action`=Action, `group`=Group | `action` |
| `action` | Action | reference to `sys_ux_form_action` | | The wrapper, for an action item | Resolve |
| `layout_group` | Group | reference to `sys_ux_form_action_layout_group` | | The group, for a group item | Create |
| `table` | Table | table_name, mandatory | `global` | The table | `incident` |
| `order` | Order | integer | `0` | Position in the bar | `400` |
| `overflow` | Overflow | boolean | `false` | Puts the item in the overflow menu | `false` |
| `color` | Color | string(40) choice | | The button colour | `primary` |
| `icon` | Icon | reference to `st_sys_design_system_icon` | | An icon. Filled on 1 row. | `spokes_outline` |
| `animate_icon` | Animate icon | boolean | `false` | Animates the icon | `false` |
| `active` | Active | boolean | `true` | On or off | `true` |

[PDI]

`color` has 13 choices: `primary`, `primary-positive`, `primary-selection`, `primary-negative`, `secondary`, `secondary-selection`, `secondary-positive`, `secondary-negative`, `tertiary`, `tertiary-selection`, `primary-ai`, `secondary-ai`, `tertiary-ai`. [PDI]

The label is the text that the user sees. Select the table before picking the action. A layout item under the wrong table hides the button. [VID ktoBZ_GBg3I 19:38]

In one video the Save item had the order 100. A new item got the order 0 and showed first. The order 300 moved it to the right. [VID vAF0j2it14U 13:51] To remove a button, delete its layout item. [VID vAF0j2it14U 9:17]

To hide a global form action on one page, set the layout item to `active=false`. [DOC]

### 10.9.7 `sys_ux_m2m_action_layout_item`

This row puts a layout item into a layout. One layout item can sit in many layouts. The item "Copy URL" sits in 19 layouts. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `ux_form_action_layout` | UX Form Action Layout | reference, mandatory | | The layout | Incident |
| `ux_form_action_layout_item` | UX Form Action Layout Item | reference, mandatory | | The layout item | Close Incident |
| `table` | Table | table_name | `global` | The table | `incident` |
| `order` | Order | integer | `0` | Position in the bar | `300` |
| `display_type` | Display type | string(40) choice | | `0`=Button, `1`=Overflow menu | `0` |
| `variant` | Variant | string(40) choice | | The button colour. The same 13 values as `color`. | `secondary` |
| `icon` | Icon | reference to `st_sys_design_system_icon` | | An icon | |
| `animate_icon` | Animate icon | boolean | `false` | Animates the icon | `false` |
| `active` | Active | boolean | `true` | On or off. False on 5 rows. | `true` |

[PDI]

The hint of `display_type` reads: "Buttons display on their own outside the overflow menu, when space allows. Selecting overflow will always place the action in that menu." [PDI]

Two generations of placement fields exist. The layout item has `overflow`, `color` and `order`. The link row has `display_type`, `variant` and `order`. Many of the 131 link rows leave these fields empty: 51 have no `display_type`, 55 have no `variant` and 50 have no `order`. 47 rows leave all three empty. Then only the values of the item exist. [PDI]

Test B1-18 answered which value wins. [TEST] The link row `sys_ux_m2m_action_layout_item` wins for `order` and for `variant`.

| State | Layout item | Link row | Button on the incident form |
|---|---|---|---|
| after the insert of the link row | 450, secondary | 450, secondary | right of Save, secondary |
| after an update of the link row | 450, secondary | -200, primary | left of Save, primary |
| after an update of the layout item | 900, primary-negative | -200, primary | no change: left of Save, primary |

The platform copies the values once, at the insert of the link row. It set `order`, `variant` and `display_type` from the layout item and `table` from the layout. It did so even over the values 0 and None that the form sent. Nothing syncs after the insert. A later change of the layout item did not reach the link row or the button. A change of the link row did not reach the layout item. A Table API insert of a link row behaves the same way (test UIBT-126). [TEST] The test sent `order` 5, `variant` `primary` and `table` `task`. The stored row had `order` 710 (the value of the layout item), `variant` `secondary` and `table` `incident` (the table of the layout). So a link row cannot carry its own `order`, `variant` or `table` on insert. Write them with a PATCH after the insert. So the layout item holds only the defaults for a new link row. `sys_declarative_action_assignment.order` and `button_type` are defaults too: they feed the layout item when the platform makes it. The test did not cover a link row with empty `order` and `variant`.

The official documents say: "Any UX Form Actions Layout records created in Washington DC or later are unified automatically." [DOC] One video explains "unified actions" as one ordered list that holds both declarative actions and UI actions. [VID A1Cun1VSUAY 16:00]

The platform makes a link row when it makes a layout item. One author had to correct the table on that row. [VID C8KDDHUvNO8 0:48] Test UIBT-56 did not see this for a declarative form action. [TEST] The platform made the layout item but no link row. No layout existed at that time. Test B1-18 saved the same kind of action on the platform form while layouts for `incident` existed. The platform made no link row there either. [TEST] We then wrote the link rows ourselves. Each row had `table` = `incident`. We copied `order`, `display_type` (`0`) and `variant` from the layout item. The buttons showed.

A layout takes one link row for each layout item. [TEST] The platform refused a second link row for the same item with HTTP 403. The rule has the name "Abort duplicate actions on layout" (test UIBT-56).

### 10.9.8 `sys_ux_form_action_layout_group`

A group shows several actions under one button. [PDI]

| Field | Label | Type | Default | What it holds | Example |
|---|---|---|---|---|---|
| `name` | Name | string(255), mandatory | | A name | `Create` |
| `description` | Description | string(4000) | | Free text | `Layout group to demo UI interaction` |
| `table` | Table | table_name, mandatory | `global` | The table | `incident` |
| `type` | Type | integer choice | `0` | `0`=Menu, `1`=Split Button | `1` |
| `actions` | Actions | glide_list of `sys_ux_form_action` | | Hint: "Group of actions" | Create outage, Create problem, ... |
| `use_m2m` | Use M2M | boolean | `false` | False on all 5 rows | `false` |
| `active` | Active | boolean | `true` | On or off | `true` |

[PDI]

A Menu shows a button with the group name. A Split Button shows the first action as the button and the rest under an arrow. A group with one action shows the label of that action. [VID iWkXekiKSto 3:49] [VID mBWDv-5bA14 4:54]

Set the table on each record first. Without it the reference pickers are empty. [VID Y8gfGxmj-zM 146:46]

The group form has a button **Upgrade Group**. It swaps the glide list for a many-to-many related list named **Form actions in group**. "This upgrade can't be undone". [DOC] The field `use_m2m` and the table below fit this upgrade. [UNSURE]

### 10.9.9 `sys_ux_m2m_action_layout_group_action`

| Field | Label | Type | What it holds |
|---|---|---|---|
| `group` | Group | reference to `sys_ux_form_action_layout_group`, mandatory | Hint: "Reference to UX Form Action Layout Group" |
| `action` | Action | reference to `sys_ux_form_action`, mandatory | Hint: "Reference to UX Form Action" |
| `label` | Label | translated_text, mandatory | A label |
| `order` | Order | integer | Position |
| `icon` | Icon | reference to `st_sys_design_system_icon` | An icon |
| `active` | Active | boolean, default `true` | On or off |

[PDI] The table has 0 rows.

### 10.9.10 `sys_ux_applicability_m2m_layout`

| Field | Label | Type | What it holds |
|---|---|---|---|
| `action_layout` | Layout | reference to `sys_ux_form_action_layout` | The layout |
| `applicability` | Applicability | reference to `sys_ux_applicability` | The audience (chapter 15) |
| `order` | Order | integer, default `0` | Position |
| `active` | Active | boolean, default `true` | On or off |

[PDI] The table has 0 rows.

### 10.9.11 The SOW incident action bar

The layout "Incident" of "SOW Actions" holds these items. [PDI]

| Scope of the link row | Link row: order / display type / variant | Item label (type; overflow; color) | Target |
|---|---|---|---|
| sn_sow_inc | empty | Resolve (action; false; primary) | declarative action `sow_incident_resolve` |
| sn_sow_inc | empty | Reopen (action; false; primary) | declarative action `sow_incident_reopen` |
| sn_sow_inc | empty | Assign to me (action; false) | UI action "Assign to me" |
| sn_sow_inc | empty | Create (group; false) | group "Create", `type=1`, nine actions |
| sn_sow_inc | 300 / Button / secondary | Close (action; false; secondary) | UI action "Close" |
| sn_sow_inc | empty | Report Knowledge Gap (action; overflow) | UI action "Report Knowledge Gap" |
| sn_sow_inc | empty | Compose Email (action; overflow) | UI action "Compose Email" (`sys_ux_form_action.table=global`) |
| sn_sow_inc | empty | Copy Incident (action; overflow) | declarative action `copy_incident` |
| sn_sow_itsm_common | 0 / Overflow menu / secondary | Reassign (action; overflow; secondary) | declarative action `reassign` (`sys_ux_form_action.table=task`) |
| sn_sow_pwd_reset | 100 / Overflow menu / secondary | Reset password | declarative action `reset_password` |
| sn_sow | 1000 / Overflow menu / secondary | Copy URL | declarative action `copy_url` (`table=global`) |

[PDI]

The bar mixes UI actions and declarative actions. Four store applications add items to one layout. [PDI]

![The action bar of an incident in Service Operations Workspace. The split button "Create incident task" is open with three more Create actions.](../images/req-ch10-04.jpg)

## 10.10 `sys_ui_action` workspace fields

A classic UI action can show on a workspace form. `sys_ui_action` has 2,564 rows on the instance. 131 rows set a workspace flag. [PDI]

![The UI Action "Close" on incident. Workspace Form Button and Format for Configurable Workspace are ticked. Workspace Client Script is an empty onClick.](../images/req-ch10-05.jpg)

| Field | Label | Type | Default | What it holds |
|---|---|---|---|---|
| `form_button_v2` | Workspace Form Button | boolean | `false` | Shows the action as a button on workspace forms. True on 92 rows. |
| `form_menu_button_v2` | Workspace Form Menu | boolean | `false` | Shows the action in the menu of the form. True on 41 rows. |
| `client_script_v2` | Workspace Client Script | script | | Client code for the workspace |
| `format_for_configurable_workspace` | Format for Configurable Workspace | boolean | `false` | Hint: "Select if this ui action will be used in a configurable workspace." True on 61 rows. |
| `client` | Client | boolean | `false` | Marks a client side action |
| `onclick` | Onclick | string | | Classic UI only, for example `resolveIncident();` |
| `script` | Script | script | | The server script |
| `condition` | Condition | condition_string | | A server condition |
| `action_name` | Action name | string | | The name |
| `form_style` | Form style | string | | The style of the classic form button. The SDK maps it to a layout item colour (10.17). |
| `order` | Order | integer | `100` | Sort order |

[PDI]

The file `sources/instance/dictionary_raw.json` of this project does not hold `sys_ui_action`. These rows come from a query of `sys_dictionary` on the instance. [PDI]

No column of `sys_ui_action` has "workspace" in its name. The word is only in the labels. [PDI]

`sys_ui_action` has no flag for workspace lists. The classic list fields (`list_button`, `list_choice`, `list_context_menu` and others) do not reach a workspace list. Workspace list buttons are declarative actions. [PDI]

1,444 rows fill `client_script_v2`. 1,346 of them hold only this empty stub. 14 more hold the same stub with no empty line. So 84 rows hold real code. [PDI]

```js
function onClick(g_form) {

}
```

With `client=true` the workspace runs `client_script_v2` where the classic UI runs `onclick`. This comes from the samples and from videos. [PDI] [VID Y8gfGxmj-zM 157:21] Test UIBT-126 saw it. One UI action had both scripts. A click in the workspace showed "client_script_v2 ran". A click on the classic form showed "classic onclick ran". [TEST]

The global UI action "Resolve" on `incident` shows a real workspace script. [PDI]

```js
function onClick() {
	g_form.setValue('incident_state', 6);
	g_form.setValue('state', 6);
	g_form.setValue('resolved_by', g_user.userID, g_user.getFullName());
	// Call the UI Action and skip the 'onclick' function
	g_form.submit(g_form.getActionName());
}
```
[PDI]

SOW does not use this UI action. Its action bar uses the declarative action `sow_incident_resolve`. [PDI]

Flag combinations on the 131 rows: [PDI]

| `form_button_v2` | `form_menu_button_v2` | `format_for_configurable_workspace` | `client` | Rows |
|---|---|---|---|---|
| true | false | false | false | 34 |
| true | false | true | true | 23 |
| true | false | true | false | 18 |
| true | false | false | true | 15 |
| false | true | false | false | 13 |
| false | true | false | true | 13 |
| false | true | true | false | 7 |
| false | true | true | true | 6 |
| true | true | false | false | 1 |
| true | true | true | false | 1 |

[PDI]

Do not tick both button flags. "The menu overrides the button". [VID 74_UkoNGIfE 22:30]

### 10.10.1 How a UI action reaches a workspace form

1. Set `form_button_v2` or `form_menu_button_v2` on the UI action. [PDI]
2. Set `format_for_configurable_workspace` for a configurable workspace. One video fixed a missing button with this flag. [VID TU81XYF3TEs 0:01] Test UIBT-126 showed what the flag does. [TEST] The flag only decides whether the platform makes the helper rows on insert. The helper rows are the `sys_ux_form_action` row and the layout item. The flag is not a run-time need.
3. A `sys_ux_form_action` row with `action_type=ui_action` wraps the UI action. The platform makes it when the author ticks the button flag. [VID Y8gfGxmj-zM 128:00] A Table API insert of the UI action makes the wrapper and a layout item too (test UIBT-59). [TEST]
4. A layout item and a link row place the wrapper in the layout of the experience (10.9). [PDI] When a new layout for the table is inserted, the platform links the item by itself (test UIBT-56). [TEST]

A ticked UI action renders in a custom workspace with no action configuration. Test UIBT-59 proved it on UI Builder 30.1.12 on dev435256. [TEST] One video says that it does not render there. The video may describe an older version or a slip. [VID Y8gfGxmj-zM 130:25] Test UIBT-59 made a UI action with `form_button_v2` = `true` and `format_for_configurable_workspace` = `true`. The button showed on the form before any `sys_ux_form_action_layout` existed. It also showed in a workspace with no `actionConfigId` property. It showed in Service Operations Workspace too.

So an action configuration cannot limit a UI action to one experience. [TEST] Only the `condition` of the UI action limits where the button shows. In the test the button showed on one incident only. A declarative form action is different. It needs a layout and a link row (10.12.9).

To add a UI action to an existing layout, use **Edit...** on the layout items related list. **New** made the button show twice. [VID M4mFgnW8Uhw 1:09]

Test UIBT-126 compared two UI actions on `incident` that differ only in the flag. [TEST]

| UI action | Rows the platform made on insert | When it shows in a layout | Workspace click | Classic form click |
|---|---|---|---|---|
| `format_for_configurable_workspace` = `true`, `form_button_v2` = `true`, `client` = `true` | `sys_ux_form_action` (20) and a layout item; no link row | after a link row is written | runs `client_script_v2` | runs `onclick` |
| `format_for_configurable_workspace` = `false`, else the same | none | after a hand-written `sys_ux_form_action`, layout item and link row | runs `client_script_v2` | runs `onclick` |

- A UI action without the flag shows and runs when the three rows are written by hand.
- In a layout with `use_layout_items_only` = `false` it shows even with no link row (10.9.5).
- The classic form shows both UI actions as buttons and no declarative action.
- The condition of a UI action is the only limit. The two test UI actions show on one incident in every workspace and on the classic form.

### 10.10.2 Workspace client code

Classic modal code does nothing in a workspace. `GlideModal` and `GlideDialogWindow` do not run. Use `g_modal`. [VID saUyNAe2eYs 2:28] Code that changes the page DOM does not run. Use `g_form` methods. [VID sOQzachwvCc 13:51]

Two videos narrate `g_modal.confirm(title, message, callback, {cancelTitle, confirmTitle})`. The callback gets true or false. [VID LdqBgEBhq_o 1:03] [VID Y8gfGxmj-zM 158:12] A shipped UI action uses exactly this form (read-only case UIBT-146). [PDI] It is "Merge with similar licenses" (`9c7f57ffdf021100a9e78b6c3df26348`, table `alm_license`). So the option names `cancelTitle` and `confirmTitle` are in a record:

```js
g_modal.confirm(title, msg, function (response) {
    if (response) { merge(); }
}, { cancelTitle: cancelLabel, confirmTitle: okLabel, });
```
[PDI]

The UI action "Close" (`4d5a4a29873013002ae97e2526cb0b18`) uses three arguments, with no options object. [PDI] The scripts treat the callback value as true or false. Nobody logged the value. [UNSURE]

The script below comes from the videos. It is not a record on the instance. It has the same form as the shipped script: `onClick(g_form)`, four arguments, then `GlideAjax` and `g_form.reload()`. [PDI]

```js
function onClick(g_form) {
  g_modal.confirm("Confirm", "Do you want to cancel this incident?", doCancel,
      { cancelTitle: "Cancel", confirmTitle: "Confirm" });
  function doCancel(prm) {          // true for confirm, false for cancel
    if (prm) {
      var ga = new GlideAjax("UIBuilderAction");
      ga.addParam("sysparm_name", "cancelIncident");
      ga.addParam("sysparm_id", g_form.getUniqueValue());
      ga.getXML(parseResponse);
    }
  }
  function parseResponse(response) { g_form.reload(); }
}
```
[VID Y8gfGxmj-zM 158:12]

The script include in that video is client callable and extends `AbstractAjaxProcessor`. [VID Y8gfGxmj-zM 158:12]

The form style of a classic button did not carry over to the workspace in one video. [VID saUyNAe2eYs 2:28] On one stream `g_form.addInfoMessage` did not work in a workspace client script. [VID FSf0qUo4qPQ 36:50] That failure is not the general rule. 13 shipped workspace scripts call `g_form.addInfoMessage`: 6 UI actions and 7 declarative actions (read-only case UIBT-146). [PDI] Examples: "Reopen" calls `g_form.reload(); g_form.addInfoMessage(responseObj.message);`. "Merge with similar licenses" calls `g_form.addInfoMessage('License merging in progress.');`. [PDI] Why the call failed on the stream is not known. The form style point cannot be read from a row. [UNSURE]

One speaker lists the **Form style** choices of a UI action as primary, destructive and unstyled. The same speaker says that the Australia release adds "AI primary" and "AI secondary". [VID CwGXfXsxQdU 2:32] The instance has five choices for `sys_ui_action.form_style`: `primary`, `destructive`, `unstyled`, `primary-ai` and `secondary-ai`. [PDI]

A real UI action in the scope `sn_sow_inc` ("Report Knowledge Gap") uses `getMessages`, `g_modal.showFields({...})` and `new GlideAjax("sn_sow_inc.SOWIncidentUtilsAjax")`. Its global twin uses `g_aw.openRecord("kb_feedback_task", "-1", {"views": "create", "query": query})`. `g_aw` is the object of the legacy Agent Workspace. [PDI]

Server side UI actions run in a workspace as they are. Some client side UI actions run. For very custom work use a declarative action. [VID sOQzachwvCc 35:38]

### 10.10.3 Legacy layout tables

The legacy Agent Workspace has its own layout tables: `sys_aw_form_uiaction_layout` and `sys_aw_form_uiaction_group`. Both have 0 rows on the instance. [PDI]

| Table.field | Type | What it holds |
|---|---|---|
| `sys_aw_form_uiaction_layout.layout_name` | translated_field, mandatory | The name |
| `sys_aw_form_uiaction_layout.table` | table_name, mandatory | The table |
| `sys_aw_form_uiaction_layout.view` | reference to `sys_ui_view` | The view |
| `sys_aw_form_uiaction_layout.workspace` | reference to `sys_aw_master_config` | The legacy workspace |
| `sys_aw_form_uiaction_layout.fixed_button_number` | integer, choices 0, 1, 2 | Hint: "Number of always displayed UI Actions (Groups)" |
| `sys_aw_form_uiaction_layout.specificity` | integer | Specificity |
| `sys_aw_form_uiaction_layout.active` | boolean, default `true` | On or off |
| `sys_aw_form_uiaction_group.ui_action_layout` | reference, mandatory | The layout |
| `sys_aw_form_uiaction_group.name` | translated_field, mandatory | The name |
| `sys_aw_form_uiaction_group.ui_actions` | glide_list of `sys_ui_action`, mandatory | The UI actions |
| `sys_aw_form_uiaction_group.type` | integer, default `0` | `0`=Menu, `1`=Split Button |
| `sys_aw_form_uiaction_group.color` | string | Choice `primary` |
| `sys_aw_form_uiaction_group.overflow` | boolean, default `false` | Overflow |
| `sys_aw_form_uiaction_group.order` | integer, default `100` | Position |

[PDI]

`sys_ux_page_action` (27 rows) and `sys_ux_page_action_binding` (15 rows) are the action registry of the legacy Agent Workspace. They are not declarative actions. [PDI]

## 10.11 Other declarative action tables

### 10.11.1 `sys_declarative_action_group`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `group` | string | The group name | `Global Now Actions` |
| `order` | integer, default `100` | Position | `100` |
| `active` | boolean, default `true` | Hint: "Whether or not the group is active" | `true` |

[PDI]

The table has no parent table. So a group row is data, not an application file. It has no `sys_scope`. An update set does not capture it as an application file. [PDI]

The 7 groups: [PDI]

| `group` | `order` | sys_id |
|---|---|---|
| Global Now Actions | 100 | `24c4ec9453103300099addeeff7b12f6` |
| Side Panel Change State | 100 | `0790a7e3c396021067575685e00131b7` |
| Catalog Builder Item Actions | 100 | `09dfeab5eb2221106fb3951ff15228b6` |
| MAW - MID Server List Actions | 0 | `6d991de0ff10321039c2ffffffffff70` |
| CMDB Configuration Insert Table Data | 300 | `91ac57c52b684310155ef082f291bf04` |
| Platform Configuration Insert Table Data | 300 | `9b840130c3fc3210227bbaddd401310e` |
| CMDB DM Task Actions | 100 | `d1efd0c153d13110fdadddeeff7b12a5` |

[PDI]

An action joins a group with `group_by=true` and `group`. 51 rows do this. [PDI] In a list, a group places the action under one button, for example under the Edit group. It shows after the user selects rows. [VID WISQjVQS7i4 16:40]

### 10.11.2 `sys_declarative_action_render_mode`

| Field | Type | What it holds | Example |
|---|---|---|---|
| `label` | translated_text, mandatory | The name | `Button` |
| `description` | translated_text | Free text | `Render DA as a button` |
| `applicable_to` | glide_list of models | The models | Playbook Card |

[PDI]

The 6 rows: for Playbook Card "Button" (`928532675b4000101a6d7c1bf481c7db`), "Header Icon" (`a045b7445b41001031a67d6f7281c71b`) and "Overflow Menu" (`cdf5b2675b4000101a6d7c1bf481c72e`); for Guidance "Button", "Header Icon" and "Header Dropdown". [PDI]

### 10.11.3 `sys_workspace_declarative_action_exclusion`

An exclusion removes one action from one table. Its label is "Action Exclusion". It extends `sys_metadata`. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `action_assignment` | Action assignment | reference to `sys_declarative_action_assignment`, mandatory | The action to remove | `create-new-uxf` |
| `table` | Table | table_name | The table | `task_ci` |
| `exclude_self` | Exclude this table | boolean | Removes the action on this table | `true` |
| `exclude_all_child_tables` | Exclude all child tables | boolean | Removes it on all child tables too | `false` |
| `view` | View | reference to `sys_ui_view` | Limits the exclusion to one view | SOW admin center view |

[PDI] [DOC]

The table has 243 rows. Authors use it most to drop the global list actions. The global List action `edit_({{count}})` has 61 exclusions. The global List action `create-new-uxf` has 43. `Export` has 36. [PDI]

Several action rows share one action name. Counted by name, `create-new-uxf` has 89 exclusions, `edit_({{count}})` has 70 and `Export` has 46. [PDI] One video counts three "New" rows: one for related lists, one with a view and the global one with no view. [VID 3-pot4CTH1Q 1:35]

The dictionary gives the five fields no default value. Only `action_assignment` is mandatory. [PDI]

Videos guess the table name `sys_declarative_action_exclusion`. The real name on the instance is `sys_workspace_declarative_action_exclusion`. [VID 3-pot4CTH1Q 0:48] [PDI]

Examples in the scope `sn_sow_inc`: exclusions remove `create-new-uxf` rows on `task_ci`, on `task_cmdb_ci_service`, and on `kb_submission` with its child tables. These exclusions point to the related list rows of that action name, not to the global List row. [PDI]

To hide the list "New" button for one table in all configurable workspaces, open the global action with label `New`, `table=global` and an empty view. Add an exclusion with the table and **Exclude this table**. [VID 3-pot4CTH1Q 0:48] The speaker names the action `create_new_uxf`. The instance has `create-new-uxf`, sys_id `17c13e7273131010a0a79329faf6a794`. [PDI]

### 10.11.4 Links from other frameworks

| Table | Rows | What it links |
|---|---|---|
| `sys_ux_predicate_m2m_action_assignment` | 109 | An EVAM view configuration (`predicate`, a `sys_ux_composite_data_template_predicate`) to a declarative action (`declarative_action_assignment`) |
| `sys_playbook_experience_action_assignment_map` | 143 | A playbook experience (`playbook_experience`) to a declarative action (`declarative_action_assignment`) |

[PDI]

`sys_playbook_experience_action_assignment_map` has four fields. [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `playbook_experience` | Playbook Experience | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `declarative_action_assignment` | Action Assignment | reference to `sys_declarative_action_assignment`, mandatory | The action |
| `activity_definition` | Activity Definition | reference to `sys_pd_activity_definition` | Limits the link to one kind of activity. Filled on 118 rows. |
| `display_order` | Display Order | number | Position |

[PDI]

97 of the 143 rows belong to the "Global Playbook Experience". [PDI] One speaker says that a playbook action must be bound to a playbook experience. The global one makes it show everywhere. A binding to an activity definition is optional. [VID PMGKlU5Komc 18:29]

For an EVAM card, the author adds the action on the view configuration. Then the author maps the action to a handled event of the page. The data set component has a section for these action event mappings in UI Builder. [VID dWV5Exji6QU 3:53]

The Evam action `navigation` (`d46f400473211010c342d5fdbdf6a7cf`) is linked 57 times. [PDI] One Share app ships 4 link rows with an empty `declarative_action_assignment`. That is a broken link in the source app. [SHARE]

A portal app on GitLab shows the whole EVAM action set in a custom scope. The scope is `x_555051_incatec_0`. It holds 12 Evam action rows: six with `action_name=approve` and six with `action_name=reject`. All have `table=global`, `specificity=1` and the type `uxf_client_action`. Their client actions have the keys `MY_TASKS_APPROVE_ACTION` and `MY_TASK_REJECT_ACTION`. A payload mapping reads `table={{table}}^sysId={{sys_id}}^EQ`. The app also holds 50 `sys_ux_predicate_m2m_action_assignment` rows and 40 add-on event mappings. [GH] So one EVAM card action needs four kinds of record: the action, the client action records, the link to the view configuration and the add-on event mapping. [GH]

31 rows exist for the Kanban board. One speaker says that Board actions carry no payload definition. [VID klm-HJr7KVE 21:10] The instance disagrees: all 31 Board rows have the type `uxf_client_action` and fill `client_action`. [PDI] The speakers type the payload of the mapping as `@payload.modalId`, `@payload.modalData` or `@payload.card`. [VID klm-HJr7KVE 21:10] [VID lM-swfp8pN8 17:33]

### 10.11.5 Playbook tables behind the Playbook component

A playbook is a process with stages and activities. An activity is one step of a playbook. The workspace shows each activity as a card. The Playbook component has the tag `now-playbook-experience`. A Form action with `form_position=related_item` places it on a record page (10.5.4). Its `action_attributes` key `playbookExperienceId` holds the sys_id of a `sys_playbook_experience` row. [PDI]

A playbook experience is a named set of display rules and card actions for playbooks. It is a row in `sys_playbook_experience`. It is not an experience in the sense of `sys_ux_page_registry`. [PDI]

| Table | Label | Rows | What it holds |
|---|---|---|---|
| `sys_playbook_experience` | | 8 | The playbook experience. Examples: "Global Playbook Experience" (`98e09a560f2200102920c912d4767e1a`, Global scope), "SOW Playbook Experience" (scope `sn_sow`) |
| `sys_playbook_experience_configuration` | | 2 | Display options for one playbook experience |
| `sys_playbook_experience_activity_ui` | | 75 | The page that renders one kind of card |
| `sys_playbook_activity_renderer` | Playbook Activity Override | 37 | A rule that picks another renderer for an activity |
| `sys_playbook_experience_action_assignment_map` | | 143 | The card buttons (10.11.4) |
| `sys_playbook_experience_status_mapping` | Playbook Experience Status Mapping | 3 | The table and field that give the status of a card |
| `sys_playbook_experience_state_to_status` | Playbook Experience Activity State To Experience Status Map | 17 | One activity state and the record value that matches it |
| `sys_playbook_experience_status_to_state` | Playbook Experience Status To Activity State Map | 29 | One record value and the activity state that matches it |
| `sys_playbook_experience_record_generator` | Playbook Experience Record Generator | 0 | A rule that offers a "create record" activity |
| `sys_pd_activity_type` | Activity UI Layout | 62 | The layout of an activity: name, icon and colour |
| `sys_pd_panel_override` | Panel Override | 4 | A panel override in the playbook designer |

[PDI]

Most of these tables are in the package "Playbook Experience Core". `sys_pd_activity_type` is in the package "Process Automation Definition Shared". `sys_pd_panel_override` is in the package "Process Automation Designer Core - Model". Both extend `sys_metadata`. [PDI] The other `sys_pd_*` tables are the playbook engine. This book does not cover them.

**`sys_playbook_experience_configuration`.** One row belongs to the "Global Playbook Experience". The other belongs to the "Guided Setup Playbook Experience". [PDI]

| Field | Label | Type | Default | Example |
|---|---|---|---|---|
| `playbook_experience` | Playbook experience | reference to `sys_playbook_experience`, mandatory | | Global Playbook Experience |
| `active` | Active | boolean | `true` | `true` |
| `order` | Order | order_index | `0` | `100` |
| `filter_fields` | Filter fields | string | | `assigned_to,state` |
| `assigned_to_field` | Assigned to field | string | | `assigned_to` |
| `filter_on_playbook_card_status` | Filter on playbook card status | boolean | `true` | `true` |
| `max_form_fields_on_card` | Max form fields on card | integer | `15` | `50` |
| `expand_first_prioritized_card` | Expand first prioritized card | boolean | `true` | `true` |
| `show_activity_state` | Show Activity State | boolean | `true` | `true` |
| `show_automated_manual_indicator` | Show Automated Task Indicator | boolean | `true` | `true` |
| `pending_activity_display` | Pending Item Visibility | choice | `SHOW_ALL` | `SHOW_ALL` |
| `stage_visibility` | Stage Visibility | choice | `HIDE_STAGES_WITH_NO_ACTIVITIES` | `HIDE_STAGES_WITH_NO_ACTIVITIES` |
| `inaccessible_data_visibility` | Inaccessible Data Visibility | choice | `HIDE_INACCESSIBLE_DATA` | `HIDE_INACCESSIBLE_DATA` |
| `playbook_table` | Playbook table | table_name | `sys_pd_process_definition` | `sys_pd_process_definition` |
| `playbook_record` | Playbook record | document_id | | empty on both rows |
| `sla_configuration` | SLA configuration | reference to `sla_timer_config` | | empty on both rows |
| `sys_domain`, `sys_domain_path` | Domain, Domain Path | domain_id, domain_path | `global`, `/` | `global` |

[PDI]

**`sys_playbook_experience_activity_ui`.** Each row names one macroponent and one screen. So a card body is a UI Builder page. [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `name` | Name | string, mandatory | The name, for example `UM Preview app upgrade UI` |
| `playbook_experience` | Playbook Experience | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `experience_type` | Layout | reference to `sys_pd_activity_type`, mandatory | The layout of the activity |
| `macroponent` | Macroponent | reference to `sys_ux_macroponent` | The page of the card. Filled on all 75 rows. |
| `screen` | Screen | reference to `sys_ux_screen` | The screen of that page. Filled on all 75 rows. |
| `ui_template` | UI Template | reference to `sys_playbook_experience_activity_ui` | A parent row, for example "Default" or "Iframe" |
| `aix_widget` | AIX Widget | reference to `sys_aix_widget` | Filled on 19 rows |

[PDI]

**`sys_playbook_activity_renderer`.** The label is "Playbook Activity Override". A row picks the card renderer when its conditions match. [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `name` | Name | string, mandatory | The name |
| `description` | Description | string | Free text |
| `playbook_experience` | Playbook experience | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `type` | Layout | reference to `sys_pd_activity_type`, mandatory | The layout that the rule applies to |
| `activity_definition` | Activity Definition | reference to `sys_pd_activity_definition` | Limits the rule to one kind of activity. Filled on 32 rows. |
| `ui_selector` | UI | choice | `activity_ui`=Activity UI, `aix_widget`=AIX Widget |
| `activity_ui` | Activity UI | reference to `sys_playbook_experience_activity_ui` | The card page |
| `aix_widget` | AIX Widget | reference to `sys_aix_widget` | Filled on 10 rows |
| `renderer` | UI Component | reference to `sys_ux_lib_component` | A component that renders the card |
| `activity_state` | Activity State | choice | A state condition. Only `SKIPPED` is in use. |
| `activity_property_conditions` | Experience Property Conditions | conditions | Empty on all rows |
| `activity_property_conditions_table` | Experience Property Conditions Table | string | A variable table name that starts with `var__m_sys_pd_activity_type_prop_` |
| `associated_table`, `associated_table_conditions` | Associated Table, Associated Record Conditions | table_name, conditions | A condition on the record of the activity |
| `input_table`, `input_table_conditions` | Parent Table, Parent Table Conditions | table_name, conditions | A condition on the parent record |
| `expand_state` | Prioritized | string | `expanded`=Yes, `collapsed`=No |
| `roles`, `roles_required` | User has roles, Roles Required | glide_list of `sys_user_role` | Empty on all rows |
| `order` | Order | order_index, default `0` | Position |
| `active` | Active | boolean, mandatory, default `true` | On or off |

[PDI]

**The three status tables.** A status mapping row names a table and a field. The three rows are `task.state` and `sys_flow_data.state` for the "Global Playbook Experience", and `sys_flow_data.state` for the "Remedial Action Playbook Experience". [PDI]

| Table.field | Type | What it holds |
|---|---|---|
| `sys_playbook_experience_status_mapping.playbook_experience` | reference to `sys_playbook_experience` | The playbook experience |
| `sys_playbook_experience_status_mapping.experience_status_table` | table_name | The table, for example `task` |
| `sys_playbook_experience_status_mapping.experience_status_field` | field_name | The field, for example `state` |
| `sys_playbook_experience_status_mapping.order` | order_index | Position |
| `sys_playbook_experience_status_mapping.active` | boolean | On or off |
| `sys_playbook_experience_state_to_status.experience_status_mapping_record` | reference to `sys_playbook_experience_status_mapping` | The status mapping |
| `sys_playbook_experience_state_to_status.activity_card_value` | choice | The state of the card, for example `CANCELLED` |
| `sys_playbook_experience_state_to_status.experience_status_record_value` | string | The value in the record, for example `4` |
| `sys_playbook_experience_status_to_state.experience_status_mapping_record` | reference to `sys_playbook_experience_status_mapping` | The status mapping |
| `sys_playbook_experience_status_to_state.experience_status_record_value` | string | The value in the record |
| `sys_playbook_experience_status_to_state.activity_card_value` | choice | The state of the card |

[PDI]

How the platform uses the two directions at run time was not tested. [UNSURE]

**`sys_playbook_experience_record_generator`.** The table has no rows. Its fields are `process_definition` (reference to `sys_pd_process_definition`), `table`, `template_fields` (template_value), `show_create_record_form`, `create_record_form_view` (reference to `sys_ui_view`), `create_record_activity_name`, `description`, `order` and `active`. [PDI] The `action_attributes` key `recordGeneratorQuery` of the Playbook component fits this table by name (10.5.4). [UNSURE]

**`sys_pd_activity_type`.** Its fields are `name`, `icon` (reference to `st_sys_design_system_icon`), `color`, `color_category` (reference to `sys_ux_theme_property`) and `default_activity_ui` (reference to `sys_playbook_experience_activity_ui`). The default of `default_activity_ui` is `0f3d316cff313010667053ea793bf150`, the row "Default". [PDI]

**`sys_pd_panel_override`.** Its fields are `name`, `item_type` (mandatory; `process`=Process, `lane`=Stage, `activity`=Activity), `ui_component` (reference to `sys_ux_macroponent`, mandatory), `process_type` (reference to `sys_pd_process_type`), `activity_definition` and `additional_functionality` (`placeholder` or `questionnaire`). [PDI] The rows change a panel of the playbook designer. They do not change the workspace card. [UNSURE]

The card buttons are Playbook Card actions. The action "Mark Complete" has the sys_id `17218958ffb21010834953bd6338f138`. Its `action_name` is `complete_activity`. Its type is `dispatch_action`. [PDI] The most linked card actions are `restart_activity` (32 links) and `skip_activity` (16 links). [PDI]

### 10.11.6 Action tables that are not declarative actions

| Table | Label | Package | Rows | What it holds |
|---|---|---|---|---|
| `quickactions_workspace_action` | Configurable Toolbar Control | Quick Actions | 1 | A button on the toolbar of the agent chat. The one row is "Search KB Article" in the scope `sn_oe_sfs`. |
| `sys_ux_widget_action` | UX Widget actions | NG shared components | 9 in the table dump | An action of a `sys_ux_widget` row |

[PDI]

Neither table takes part in the action bar, in list actions or in field decorators. Chapter 9 covers the chat toolbar. [PDI]

`sys_ux_widget_action` has these fields: `name`, `description`, `type` (label "Action type", mandatory), `widget` (reference to `sys_ux_widget`, mandatory), `client_action` (boolean, default `false`), `payload_schema` (json), `action_handler` (script) and `overrides` (reference to the same table). The default of `action_handler` is `(function(data) { })(data);`. [PDI] A read of the rows through the Table API returned no row. So this chapter has no sample value. [UNSURE] Which builder uses these rows is not known. [UNSURE]

## 10.12 Worked chains with real records

All records in this section are on the instance dev435256. A writer can read them back to check its own output.

### 10.12.1 A form button that runs server code (declarative action)

The SOW button "Approve" on an approval record runs a server script. Five records make it. [PDI]

**Record 1: the action.** `sys_declarative_action_assignment` `6e1d226f93b9121004e40b27648918b0`, scope `sn_sow`.

| Field | Value |
|---|---|
| `label` | `Approve` |
| `action_name` | `approve` |
| `model` | `360935e9534723003eddddeeff7b127d` (Form) |
| `table` | `sysapproval_approver` |
| `view` | `f5c0a49877413010dc2c885d9f5a999e` (`sys_ui_view.name=sow`) |
| `form_position` | `action_bar` |
| `declarative_action_type` | `server_script` |
| `button_type` | `primary` |
| `order` | `0` |
| `specificity` | `12` |
| `experience_restricted`, `enable_for_all_experiences` | `false`, `false` |
| `confirmation_required` | `false` |
| `script_condition` | `current.state == 'requested' && (gs.hasRole('approval_admin')  \|\|  new global.ApprovalDelegationUtil().isMyApproval(current))` |

`server_script`:

```js
if (current.state == 'requested' && (gs.hasRole('approval_admin') || new global.ApprovalDelegationUtil().isMyApproval(current))) {
    current.state = 'approved';
    current.update();
    new global.ApprovalUserFeedback().approved(current);
}
```

**Record 2: the wrapper.** `sys_ux_form_action` `d66da66f93b9121004e40b27648918f0`: `name=Approve`, `action_type=declarative_action`, `declarative_action`=record 1, `table=sysapproval_approver`, `specificity=10`, `active=true`, `ui_action` empty.

**Record 3: the layout item.** `sys_ux_form_action_layout_item` `966da66f93b9121004e40b27648918f3`: `name=Approve`, `label=Approve`, `item_type=action`, `action`=record 2, `table=sysapproval_approver`, `order=0`, `overflow=false`, `color=secondary`, `active=true`.

**Record 4: the link to the layout.** `sys_ux_m2m_action_layout_item` `d0dd22af93b9121004e40b27648918f0`: `ux_form_action_layout=c0cdee6f93b9121004e40b2764891896`, `ux_form_action_layout_item`=record 3, `table=sysapproval_approver`, `order=110`, `display_type=0`, `variant=primary-positive`, `active=true`.

**Record 5: the layout.** `sys_ux_form_action_layout` `c0cdee6f93b9121004e40b2764891896`: `name=Approval`, `table=sysapproval_approver`, `action_config=f03cde97534130108b91ddeeff7b12f5` (SOW Actions), `specificity=20`, `order=0`, `use_layout_items_only=true`.

The experience reaches record 5 through its `actionConfigId` page property (10.9.2). [PDI]

Note the two colours. The layout item says `color=secondary`. The link row says `variant=primary-positive`. Which one the button shows is not tested. [UNSURE]

A server script action needs no add-on event mapping. [PDI]

A Share update set makes the same five kinds of record for its own two buttons. It also adds a `sys_ux_m2m_action_assignment_action_config` row to "SOW Actions". Its link rows point to SOW records that the update set does not ship. [SHARE]

### 10.12.2 A form button that runs server code (UI action)

The SOW button "Close" on an incident is a classic UI action. Four records make it. [PDI]

**Record 1: the UI action.** `sys_ui_action` `bbddb6bbc0a8016400c56236de22441a`, Global scope.

| Field | Value |
|---|---|
| `name` | `Close` |
| `action_name` | `close_incident` |
| `table` | `incident` |
| `client` | `false` |
| `onclick` | empty |
| `form_button` | `true` |
| `form_button_v2` | `true` |
| `form_menu_button_v2` | `false` |
| `format_for_configurable_workspace` | `true` |
| `client_script_v2` | the empty stub |
| `condition` | `new global.IncidentUtils().canCloseIncident(current)` |
| `order` | `100` |

`script`:

```js
current.incident_state = IncidentState.CLOSED;
current.state = IncidentState.CLOSED;
current.update();
```

**Record 2: the wrapper.** `sys_ux_form_action` `a8ed45ec40db5210f877eeb5bbb8d758`, scope `sn_sow_inc`: `name=Close Incident`, `action_type=ui_action`, `ui_action`=record 1, `table=incident`, `specificity=20`.

**Record 3: the layout item.** `sys_ux_form_action_layout_item` `92cd41ec40db5210f877eeb5bbb8d7d4`: `name=Close Incident`, `label=Close`, `item_type=action`, `action`=record 2, `table=incident`, `order=300`, `overflow=false`, `color=secondary`.

**Record 4: the link to the layout.** `sys_ux_m2m_action_layout_item` `ff9e8520401f5210f877eeb5bbb8d72e`: `ux_form_action_layout=e28e161b534130108b91ddeeff7b1229` (Incident), `ux_form_action_layout_item`=record 3, `table=incident`, `order=300`, `display_type=0`, `variant=secondary`, `active=true`.

The UI action is in the Global scope. The wrapper, the item and the link are in the scope `sn_sow_inc`. [PDI]

### 10.12.3 A button that opens a modal (UXF client action)

The SOW button "Resolve" on an incident opens a modal form. A modal is a dialog on top of the page. Eight records take part. [PDI]

![From the click to the modal page](../diagrams/ch10-uxf-click-flow.svg)

**Record 1: the action.** `sys_declarative_action_assignment` `127dba4b77733010e35c06e57b5a9949`, scope `sn_sow_inc`.

| Field | Value |
|---|---|
| `label` | `Resolve` |
| `action_name` | `sow_incident_resolve` |
| `model` | Form |
| `table` | `incident` |
| `form_position` | `action_bar` |
| `declarative_action_type` | `uxf_client_action` |
| `client_action` | `b913a04e43c13110eb5f5dd2f7b8f2fe` |
| `order` | `100` |
| `specificity` | `22` |
| `script_condition` | `new global.IncidentUtils().canResolveIncident(current)` |
| `scripted_client_condition` | `"{{view}}" == "sow" \|\| "{{view}}" == "aitsm"` |

**Record 2: the client action.** `sys_declarative_action_payload_definition` `b913a04e43c13110eb5f5dd2f7b8f2fe`: `label=SOW Incident Resolve V2`, `action_key=SOW_INCIDENT_RESOLVE_UXF`. `payload_template`:

```json
{ "route": "sowformmodalv2",
  "fields": { "table": "{{table}}", "sysId": "{{sysId}}", "title": "", "view": "sow_incident_resolve_modal" },
  "params": { "saveLabel": "Resolve", "isGFormSave": true,
              "setFieldOnLoad": { "state": 6 }, "setFieldOnSave": { "state": 6 },
              "onclickAppseeEvent": "Click Incident Resolve Modal Action", "modalTitle": "Resolve" } }
```

**Record 3: the payload mapping.** `sys_declarative_action_payload_mapping` `c613684e43c13110eb5f5dd2f7b8f213`: `label=SOW Incident Resolve V2 Form`, `model`=Form. The full `payload_map`:

```
params@isGFormSave=true^params@saveLabel=Resolve^params@onclickAppseeEvent=Click Incident Resolve Modal Action^fields@title=^route=sowformmodalv2^fields@sysId={{sysId}}^params@setFieldOnSave@state=6^fields@view=sow_incident_resolve_modal^fields@table={{table}}^params@modalTitle=Resolve^params@setFieldOnLoad@state=6^EQ
```
[PDI]

The map has eleven parts, one for each leaf key of the template. The empty string of `fields.title` gives the part `fields@title=`. [PDI]

**Records 4 to 6: the place in the action bar.** `sys_ux_form_action` `cedfb9fac7213010d7e818b1c7c26088` (`name=Resolve`, `action_type=declarative_action`, `table=incident`, `specificity=20`). `sys_ux_form_action_layout_item` `a1cf79fac7213010d7e818b1c7c26007` (`label=Resolve`, `item_type=action`, `order=400`, `overflow=false`, `color=primary`). `sys_ux_m2m_action_layout_item` `d9fff9fac7213010d7e818b1c7c260b1` into the layout "Incident" (`e28e161b534130108b91ddeeff7b1229`), with `order`, `display_type` and `variant` empty. [PDI]

**Record 7: the add-on event mapping.** `sys_ux_addon_event_mapping` `81507e9643332110361dff53e9b8f2bc`, scope `sn_sow_inc`.

| Field | Value |
|---|---|
| `name` | `[SOW] Incident Resolve UXF` |
| `source_da` | record 1 |
| `source_element_id` | `ui_action_bar` |
| `parent_macroponent` | `c5d9c00443fa2110f20fff53e9b8f2d0` ("SRP Record", `category=page`, scope `sn_sow_record`) |
| `target_event` | `bbceb81b43813110c0d35dd2f7b8f2c1` |
| `controller`, `source_component` | empty |
| `target_payload_mapping` | the JSON in 10.8.4: `route`, `fields` and `params`, each an `EVENT_PAYLOAD_BINDING` with the same name |

**Record 8: the target event.** `sys_ux_event` `bbceb81b43813110c0d35dd2f7b8f2c1`, scope `sn_sow_record`: `event_name=SOW_RECORD#OPEN_FORM_MODAL_V2`, `label=[SOW] Open record form modal v2`. Its `props` define four payload fields: `route` (string), `fields` (json), `params` (json), `size` (string). [PDI]

The route. The payload names the route `sowformmodalv2`. The instance has 12 `sys_ux_app_route` rows with `route_type=sowformmodalv2`. 11 of them belong to the Service Operations Workspace. The rows differ in `parent_macroponent`, in `parent_macroponent_composition_element_id` and in `fields`. Some parents have two rows: one row with `view` as a route field and one row without it. Three parents use the element id `modal_viewport`: "Record Information", "SOW Overview" and "Incident Overview". The parent "Workspace App Shell" has no element id. One row has `modalContainerViewport`. The route fields are `table,sysId,title,view` or `table,sysId,title`. The optional parameters include `saveLabel`, `cancelLabel`, `parentFormFields`, `setFieldOnSave`, `setFieldOnLoad`, `isGFormSave`, `onclickAppseeEvent` and `modalTitle`. [PDI] No route row names "SRP Record" itself as its parent. Read-only case UIBT-148 read all 12 rows again and confirms it: `parent_macroponent` = "SRP Record" (`c5d9c00443fa2110f20fff53e9b8f2d0`) gives 0 rows. [PDI] The one row with `modalContainerViewport` is `28eef3cbb7573110a7ba0f68ee11a937`. Its `parent_macroponent` is `fc319b36537030102d05ddeeff7b12bd`. That sys_id has no row in `sys_ux_macroponent` and none in `sys_metadata`. [PDI] The handler is read: the key `sn_sow_record.SOW_RECORD#OPEN_FORM_MODAL_V2` of "SRP Record" has one `DATABROKER_OP` target, the controller "Form" with the operation `RECORD#OPEN_MODAL`. [PDI] Which row the page uses for this click is not tested. It needs a click with the network panel. [UNSURE]

The view. `fields.view` names the `sys_ui_view` `sow_incident_resolve_modal`. The modal form uses the form layout of that view. [PDI]

**A custom page in a modal.** The official documents give the same chain for a custom page. [DOC]

1. Create the form action.
2. Build a page variant. Bind `@context.props.table` and `api.context.props.sysId` in it.
3. On the `sys_ux_app_route` of the variant, set **Parent Macroponent** to the record page. Set **Parent Macroponent Composition Element ID** to `modalContainerViewport`.
4. Create the add-on event mapping. Source element ID is `ui_action_bar`. Target Event is **[Record Page] Open modal**. The payload mapping binds `route`, `size`, `fields` and `params`.
5. Set the payload on the action:

```json
{
  "route": "action-name",
  "fields": { "table": "{{table}}", "sysId": "{{sysId}}" }
}
```
[DOC]

The optional key `size` takes `sm`, `md`, `lg` or `fullscreen`. [PDI] (choices of `RECORD#OPEN_MODAL`)

To make a second modal form action in SOW, copy the payload of "SOW Incident Resolve V2". Change the view name, the state values, the title and the save label. Create the form view and add its mandatory fields. [VID ILtO9x0Q_Oc 7:53]

### 10.12.4 A related list action

The SOW related list "Child Incidents" has an **Add** button. It opens a picker for many records. The component behind it is the multi-record associator (MRA). [PDI]

**Record 1: the action.** `sys_declarative_action_assignment` `3838c09753213010ae50ddeeff7b1253`, scope `sn_sow_inc`.

| Field | Value |
|---|---|
| `label` | `Add` |
| `action_name` | `add_child_incident` |
| `model` | `d91731a9534723003eddddeeff7b121c` (Related List) |
| `table` | `incident` |
| `view` | empty |
| `declarative_action_type` | `uxf_client_action` |
| `client_action` | `6309049753213010ae50ddeeff7b1269` |
| `button_type` | `secondary` |
| `order` | `300` |
| `specificity` | `21` |
| `experience_restricted` | `true` |
| `write_access` | `true` |
| `record_selection_required` | `false` |
| `script_condition` | `parent.sys_class_name + "" === "incident"` |
| `model_conditions` | `query=parent_incident={{parentRecordSysId}}^EQ` |
| `tooltip` | `Add` |

The table is the table of the related list, not the table of the form. [VID ktoBZ_GBg3I 30:53] The client condition limits the action to the related list whose query is `parent_incident=<the form record>`. [PDI]

**Record 2: the client action.** `sys_declarative_action_payload_definition` `6309049753213010ae50ddeeff7b1269`: `label=Incidents MRA`, `action_key=OPEN_INCIDENTS_MRA`, `applicable_to`=Related List, `description=Opens Incidents MRA.` `payload_template`:

```json
{
  "label": "translate('Add')",
  "userGivenTable": "incident",
  "table": "{{table}}",
  "parentRecordSysId": "{{parentRecordSysId}}",
  "parentFieldName": "parent_incident",
  "referencedFieldName": "sys_id",
  "extensionPoint": "CHILD_INCIDENT_QUERY_FILTER",
  "view": "Default",
  "columns": "number,short_description,category,business_service,cmdb_ci,state,assignment_group,opened_at",
  "type": "o2m",
  "hideSelectAll": false,
  "relatedListName": "{{relatedListName}}",
  "asyncProperties": {
    "enableAsync": true,
    "asyncThreshold": 50,
    "relatedListLabelName": "{{label}}"
  }
}
```

| Payload key | Meaning |
|---|---|
| `label` | The title of the modal [VID OzUPW2h_PSo 4:33] |
| `userGivenTable` | The table to pick records from [VID OzUPW2h_PSo 4:33] |
| `table`, `parentRecordSysId` | Filled from the related list at run time |
| `parentFieldName` | The field that points to the parent record |
| `referencedFieldName` | For `o2m` it is `sys_id`. For `m2m` it is the field that points to the picked record. [VID OzUPW2h_PSo 4:33] |
| `type` | `o2m` for one-to-many or `m2m` for many-to-many |
| `extensionPoint` | The handle of a filter script. The default is `DEFAULT`. [VID bQRrLFFzhDQ 7:26] |
| `view`, `columns` | The list view and the columns of the picker |
| `asyncProperties` | Background loading for large adds [DOC] |

A custom filter is a script include copied from `RelatedListItemCandidateFilter`. It has a function `getFilterQuery(tableName, parentFieldName, parentRecordSysId, referencedFieldName)` that returns an encoded query. Register it in `sys_extension_instance`. [VID bQRrLFFzhDQ 6:39]

Background loading also has two system properties: `glide.ui.mra.async` and `glide.ui.mra.threshold` (default 100). "Declarative actions take higher precedence than system properties." [DOC]

**Record 3: the payload mapping.** `sys_declarative_action_payload_mapping` `d75ac4d753213010ae50ddeeff7b12ea`: `label=Incidents MRA Related List`, `model`=Related List, `required_translations=[{"message":"Add","code":"sn_sow_inc","comment":""}]`. `payload_map`:

```
parentRecordSysId={{parentRecordSysId}}^parentFieldName=parent_incident^table={{table}}^view=Default^columns=number,short_description,category,business_service,cmdb_ci,state,assignment_group,opened_at^label=translate('Add')^type=o2m^hideSelectAll=false^extensionPoint=CHILD_INCIDENT_QUERY_FILTER^userGivenTable=incident^relatedListName={{relatedListName}}^referencedFieldName=sys_id^EQ
```

The mapping does not list the `asyncProperties` keys. [PDI]

**Record 4: the link to the experience.** `sys_ux_m2m_action_assignment_action_config` `22f11b3effbdb210453ffffffffffff3`: `action_assignment`=record 1, `action_configuration`=SOW Actions. The action is experience restricted. So this row is what makes it show in SOW. [PDI]

A related list action needs no layout and no layout item. [VID ktoBZ_GBg3I 30:53]

**Record 5: the add-on event mapping.** `sys_ux_addon_event_mapping` `e72dced1eb6031104c32ddde235228b3`, scope `sn_sow_inc`. It uses the controller form.

| Field | Value |
|---|---|
| `name` | `SOW Related list Add child incidents` |
| `source_da` | record 1 |
| `source_component` | `91df99d1437031107f08ff53e9b8f22c` ("Related Records", `category=component`, scope `sn_sow_record`) |
| `controller` | `029f04e053610110ac9bddeeff7b1294` ("Form", scope `sn_now_record_form`) |
| `target_event` | `509663140f0310107d20409dc4767e00` (`RECORD#OPEN_MODAL`) |
| `parent_macroponent`, `source_element_id` | empty |

`target_payload_mapping`, shortened. The real value lists eleven keys under `fields`:

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "route": { "type": "JSON_LITERAL", "value": "mra" },
    "size":  { "type": "JSON_LITERAL", "value": "lg" },
    "fields": {
      "type": "MAP_CONTAINER",
      "container": {
        "userGivenTable": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["userGivenTable"] } },
        "table":          { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["table"] } },
        "parentRecordSysId": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["parentRecordSysId"] } }
      }
    },
    "params": {
      "type": "MAP_CONTAINER",
      "container": {
        "asyncProperties": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["asyncProperties"] } },
        "type":            { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["type"] } }
      }
    }
  }
}
```
[PDI]

The eleven keys under `fields` are `columns`, `extensionPoint`, `hideSelectAll`, `label`, `parentFieldName`, `parentRecordSysId`, `referencedFieldName`, `relatedListName`, `table`, `userGivenTable` and `view`. [PDI]

So the flat action payload becomes a route call. The route is the fixed value `mra`. The modal size is the fixed value `lg`. [PDI]

**The route.** A `sys_ux_app_route` row with `route_type=mra` exists in the scope `sn_record_page`. Its `fields` are `userGivenTable,table,label,parentRecordSysId,parentFieldName,referencedFieldName,extensionPoint,view,columns,hideSelectAll,relatedListName`. Its `optional_parameters` include `type` and `asyncProperties`. These match the two nested containers of the mapping. [PDI] A second row, "DA Modal Multi-Record Associator" in the Global scope, has the parent macroponent "Record" and the element id `modalContainerViewport`. [PDI]

**The partner action.** "Remove ({{count}})" is `sys_declarative_action_assignment` `ca3010db53213010ae50ddeeff7b12ef`, scope `sn_sow_inc`: `action_name=remove_child_incident`, `model`=Related List, `table=incident`, `declarative_action_type=server_script`, `record_selection_required=true`, `experience_restricted=true`, `button_type=secondary`, `order=100`, `specificity=21`, `script_condition=parent.sys_class_name + "" === "incident"`. [PDI]

```js
current.parent_incident = '';
if (current.update()) {
    gs.addInfoMessage(gs.getMessage('Child Incident {0} is removed successfully', [current.getDisplayValue()]));
} else {
    gs.addInfoMessage(gs.getMessage('Unable to remove Child Incident {0}', [current.getDisplayValue()]));
}
```
[PDI]

The script runs once for each selected row. `current` is the row. [VID ktoBZ_GBg3I 33:27]

A second pair of rows with the same two action names exists in the Global scope. Those rows are not experience restricted. They have `specificity=22`. The global "Add" uses `declarative_action_type=action_component`. [PDI]

**The page form for a custom related list action.** Community videos use the page form of the mapping. Source element ID is `record_page_tabs_1`. Parent macroponent is the record page, "Record SOW" for SOW. [VID OzUPW2h_PSo 14:20] 84 rows on the instance use `record_page_tabs_1`. [PDI]

### 10.12.5 A list action that runs server code

The SOW list button "Assign to me" assigns the selected tasks to the user. Two records make it. [PDI]

**Record 1: the action.** `sys_declarative_action_assignment` `a9d63636ff30011027aaf9a7cddcbdc8`, scope `sn_sow_itsm_common`.

| Field | Value |
|---|---|
| `label` | `Assign to me` |
| `action_name` | `assign_to_me` |
| `model` | `c3547169534723003eddddeeff7b126c` (List) |
| `table` | `task` |
| `view` | empty |
| `declarative_action_type` | `server_script` |
| `record_selection_required` | `true` |
| `experience_restricted` | `true` |
| `write_access` | `true` |
| `group_by` | `true` |
| `group` | `24c4ec9453103300099addeeff7b12f6` (Global Now Actions) |
| `button_type` | `primary` |
| `order` | `0` |
| `specificity` | `11` |
| `script_condition` | `new sn_sow_itsm_common.SOWITSMCommonUtils().canAssignToMeOnList(current);` |

The `server_script` starts like this. The full script also picks an assignment group.

```js
assignToMe();

function assignToMe() {
    if (!current.active || !current.assigned_to.canWrite()) {
        gs.addErrorMessage(gs.getMessage('{0}, You do not have permission to update assigned to', [current.number]));
        return;
    }
    // ... group checks ...
    current.assigned_to = gs.getUserID();
    current.update();
}
```
[PDI]

**Record 2: the link to the experience.** A `sys_ux_m2m_action_assignment_action_config` row in the scope `sn_sow_itsm_common` links the action to "SOW Actions". [PDI]

A list action needs no change in UI Builder. The workspace list renders the list actions of its table. [VID NA7ombR7EKI 3:44] A list action that is not experience restricted shows at once. [VID Y8gfGxmj-zM 171:08]

Eight more List rows have `action_name=assign_to_me`. They differ in table, view and scope. The simplest is the Global row `7047f78453103300099addeeff7b1248` on `task`: no condition, `record_selection_required=true`, group "Global Now Actions", and the two-line script in 10.5.2. [PDI]

### 10.12.6 A list action that fires a page event

The platform "New" button of a list is a UXF client action. [PDI]

**Record 1: the action.** `sys_declarative_action_assignment` `17c13e7273131010a0a79329faf6a794`, Global scope, package "UX List Configurations": `action_name=create-new-uxf`, `label=New`, `model`=List, `table=global`, `specificity=1`, `declarative_action_type=uxf_client_action`, `create_access=true`, `order=300`, `button_type=primary`, `client_action=08913e7273131010a0a79329faf6a78b`.

**Records 2 to 4: the client action.** The definition "Create New Record" (`action_key=CREATE_NEW_RECORD`), its eight payload fields and its two mappings are in 10.6.

**Record 5: one add-on event mapping for each page.** 18 mapping rows have this action as `source_da`. Each page that hosts a list has its own row. [PDI]

| `name` | Scope | Parent page or controller | `source_element_id` | Target event |
|---|---|---|---|---|
| UXF List New | sn_uib_base_aw | page "List" | `list` | `LIST#NAV_ITEM_SELECTED` |
| UXF Simple List New | sn_uib_base_aw | page "Simple List" | `list_1` | `SIMPLE_LIST#NAV_ITEM_SELECTED` |
| SOW overview UXF List New map - polaris variant | sn_sow_inc | page "SOW Overview" | `list_1` | `NAV_ITEM_SELECTED` |
| Software entitlement list new | sn_itam_workspace | page "Software entitlements" | `software_list` | `LIST#NAV_ITEM_SELECTED` |
| Record List Header - New | sn_now_list_common | controller "List Controller", component "Record List Header" | empty | `LIST_CTRL#NEW_BUTTON_CLICKED` |
| List Action Bar - New | sn_now_list_common | controller "List Controller", component "Action bar" | empty | `LIST_CTRL#NAV_ITEM_SELECTED` |

[PDI]

The mapping "UXF List New" (`533cee390f2350107d20409dc4767ee3`) has this payload mapping. Seven keys are bindings with the same name: `route`, `fields`, `params`, `redirect`, `passiveNavigation`, `title` and `external`. One key is a plain string: `"multiInstField": "sysId"`. [PDI]

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "route":  { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["route"] } },
    "fields": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["fields"] } },
    "multiInstField": "sysId",
    "params": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["params"] } },
    "redirect": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["redirect"] } },
    "passiveNavigation": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["passiveNavigation"] } },
    "title":  { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["title"] } },
    "external": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["external"] } }
  }
}
```
[PDI]

The payload gives `route=record` with `fields.table` and `fields.sysId=-1`. The target event is a navigation event. So the click opens the record page for a new record. This reading comes from the data. Read-only case UIBT-148 read the whole chain. [PDI] The mapping "UXF List New" (`533cee390f2350107d20409dc4767ee3`) sends the action to the event `LIST#NAV_ITEM_SELECTED` of the "List" macroponent. That macroponent maps the event to one `EVENT` target with `apiName` = `sn_canvas_core.NAV_ITEM_SELECTED`. The target passes on nine payload keys, among them `route`, `fields`, `params` and `passiveNavigation`. [PDI] So the chain from the action to the shell navigation event is complete in the rows. Nobody clicked New in this case. [UNSURE]

A page copied from a platform page gets copies of these mapping rows. One GitHub app holds 15 of them. [GH]

A second GitHub app shows the copy in detail. Its author made a list page from the List template with the option "Copy contents of the page - fully customizable". The app then held 5 mapping rows. All were made within two seconds. [GH]

| `name` | `source_da` | Target event |
|---|---|---|
| UXF List New | `17c13e7273131010a0a79329faf6a794` (`create-new-uxf`) | `LIST#NAV_ITEM_SELECTED` |
| Open Change Page | `08ef66b377531110b4e6aeb4bb5a997b` (`create-new-uxf`) | `LIST#NAV_ITEM_SELECTED` |
| Open Change Page | `d3d7554723b17010785ddc1756bf6523` (`create-new-uxf`) | `LIST#NAV_ITEM_SELECTED` |
| Knowledge List Open Record | `ba4a8dfa535b10108ce6ddeeff7b1253` (`create_new`) | `LIST#NAV_ITEM_SELECTED` |
| List New Problem task | `08b9e0520b7230106237818393673a89` (`sow_list_new_problem_task`) | `LIST#OPEN_MODAL` |

[GH]

In each copied row, `parent_macroponent` is the new page and `source_element_id` is `list`. `controller` and `source_component` are empty. `source_da` still points to the platform action. The app ships no action row and no `sys_ux_event` row. Both target event sys_ids are in `sys_ux_macroponent.handled_events` of the new page. [GH] So the app owns mappings for change, knowledge and problem task actions that it does not use. [GH]

**A custom list action with a page event.** Community videos list these parts. [VID UFCEPJwwsLc 2:37] [VID lTDa8nFRvmU 5:42]

1. An action configuration and the `actionConfigId` page property.
2. A List action: Implemented as = UXF Client Action, Table = the table of the list, Record selection required = true.
3. A client action with **Applicable to** = List and a payload such as `{ "selected_records": "{{sysIds}}" }`. The token spelling comes from speech. The List model field is `sysIds`. [PDI] Test UIBT-58b confirms the token `{{sysIds}}`. [TEST]
4. A handled event on the page Body with a payload field of the same name.
5. An add-on event mapping. Source element ID is the id of the list on the page, such as `list_1`. Parent macroponent is the page. Target event is the handled event.
6. A link row from the action configuration to the action.

The handler then reads the payload. One stream printed `{"selected_records":["<sys_id>",...]}`. [VID TyFm1DI_8qE 25:28]

Test UIBT-58b built these six parts by Table API, and the chain worked at the first try (10.12.10). [TEST] With one selected row, the handler got `sysIds` as a string with one sys_id. It was not an array. Test UIBT-125 selected two and three rows. `sysIds` is then one string of sys_ids joined by commas with no space, in row order. [TEST]

### 10.12.7 Row actions

A row action shows in the menu of one list row. The model is "Row Action". It has 3 rows. [PDI]

`sys_declarative_action_assignment` `94cc6937b7500310a1e218075e11a983`: `action_name=copy_sys_id`, `label=Copy Sys ID`, `model`=Row Action, `table=global`, `experience_restricted=true`, `required_user_role_names=snc_internal`. The client action "Copy sys_id" has `action_key=DA#COPY_SYS_ID` and `payload_template={"sysId": "{{sysId}}"}`. Its mapping is `sysId={{sysId}}^EQ`. [PDI]

The action is experience restricted. It shows only where an action configuration lists it. "SOW Actions" does. [PDI]

`sys_ux_list.hide_context_actions` can switch row actions off for one list. Its hint: "prevent row-level declarative actions from appearing on this list". [PDI]

### 10.12.8 A field decorator

The "Open Record" icon beside a reference field is a Field action. [PDI]

`sys_declarative_action_assignment` `172e2043534310108135ddeeff7b12dd`, Global scope, package "UX Actions": `action_name=open_record`, `model`=Field, `action_type=type`, `field_type=reference`, `table=global`, `requires_value=true`, `model_conditions=valueISNOTEMPTY^EQ`, `design_icon=circle_info_outline` (the icon record has the name `circle-info-outline`), `declarative_action_type=uxf_client_action`, `script_condition=new global.ReferenceDecoratorUtils().showRefDecorator(current.getElement(fieldName))`. [PDI]

The client action "Open Record" (`d457aa65532333003eddddeeff7b127d`) has `action_key=REFERENCE_INFO_CLICK`. `payload_template`:

```json
{"referenceInfoClick": {"name": "{{name}}", "sys_id": "{{referenceSysId}}", "referencetable": "{{referenceTable}}", "table": "{{tableName}}", "field": "{{fieldName}}"}}
```
[PDI]

The tokens `{{referenceSysId}}` and `{{referenceTable}}` are not in the list of Field model fields. [PDI]

Limits: at most three decorators show on one field. The official documents say: "Only three decorators may appear on a single field". They also limit decorators to single-line string fields. [DOC] The reference icon counts as one of the three. [VID gIePb4VuGaY 17:36] The icon is on the action record. UI Builder cannot change it on a click. [VID gIePb4VuGaY 17:36]

The client script of a decorator runs when the user clicks the icon. `g_form` is available there. It sees values that the user has not saved yet. [VID ktoBZ_GBg3I 65:49]

Most default decorators exist twice. One row is the older version in the package "Agent Workspace - Declarative Actions". The other is the UXF version in the package "UX Actions". [PDI]

### 10.12.9 Four write tests on dev435256 (UIBT-56 to UIBT-59)

Four tests wrote action rows by Table API on 2026-11-27. [TEST] The instance had UI Builder 30.1.12. The user was `admin`. The test workspace was "UIBM T50 Workspace" with the path `uibm-t50`. Only `admin` opened the pages.

All buttons had a condition that matches one test incident, INC0010094. So no button showed on another record.

**Test UIBT-56: a form button of the type Client Script.** [TEST]

We wrote these rows.

1. A `sys_ux_action_config` row and the page property `actionConfigId` on the workspace.
2. A `sys_declarative_action_assignment` row. It had the model Form, `table` = `incident` and `form_position` = `action_bar`. It had `declarative_action_type` = `client_script`. Its `client_script` was an `onClick()` function that calls `g_form.addInfoMessage`.
3. A `sys_ux_form_action_layout` row with `table` = `incident` and `action_config` = our configuration.
4. A `sys_ux_m2m_action_layout_item` row that links the layout item to the layout.

The platform made the `sys_ux_form_action` row and the `sys_ux_form_action_layout_item` row. The layout item took `order` = `500` from the action. It took `color` = `secondary` from `button_type`.

The button did not show after step 2. It showed after steps 3 and 4. A click showed the info message. The button did not show in another workspace or in Service Operations Workspace.

**Test UIBT-57: a UXF client action that raises a page event.** [TEST]

We wrote these rows.

1. A `sys_ux_event` row `UIBM_T57_CLICKED` with the props `sysId` and `table`.
2. Three changes on the record page. `handled_events` got the event sys_id. `internal_event_mappings` got the key `global.UIBM_T57_CLICKED` with one `CLIENT_SCRIPT` target. A new `sys_ux_client_script` row holds the handler.
3. A `sys_declarative_action_payload_definition` row. It had `action_key` = `UIBM_T57_ACTION` and **Applicable to** = Form. Its `payload_template` was `{ "table": "{{table}}", "sysId": "{{sysId}}" }`.
4. A `sys_declarative_action_assignment` row with `declarative_action_type` = `uxf_client_action` and `client_action` = row 3.
5. A `sys_ux_addon_event_mapping` row. It had `parent_macroponent` = the page and `source_element_id` = `ui_action_bar`. It had `source_da` = row 4 and `target_event` = row 1.
6. A link row to the layout of test UIBT-56.

The `target_payload_mapping` of row 5 was this.

```json
{
    "container": {
        "sysId": {
            "binding": { "address": ["sysId"] },
            "type": "EVENT_PAYLOAD_BINDING"
        },
        "table": {
            "binding": { "address": ["table"] },
            "type": "EVENT_PAYLOAD_BINDING"
        }
    },
    "type": "MAP_CONTAINER"
}
```

The platform made two payload field rows and one payload mapping row (10.6.3). It also made the `sys_ux_form_action` row and the layout item.

A click raised the page event. The handler got `sysId` and `table` in `event.payload`. The payload also held extra keys that start with `__uxfComposition`.

Two negative cases ran. First we set the mapping to `active` = `false`. Then we set `source_element_id` to a wrong value. In both cases the button showed and a click did nothing. The console showed no message.

**Test UIBT-58: a list action with `experience_restricted` = `true`.** [TEST]

We wrote a `sys_declarative_action_assignment` row with the model List and `table` = `incident`. It had `experience_restricted` = `true` and `record_selection_required` = `true`. It had `declarative_action_type` = `server_script`. We also wrote a `sys_ux_m2m_action_assignment_action_config` row. That row links the action to the action configuration of test UIBT-56.

The button showed in the list header of the test workspace. It was disabled until a row was selected. A click ran the server script on the selected record. A second workspace with the same table and no action configuration showed no such button.

The action is a server script and not a UXF client action. The list page of the workspace is a platform page. We may not change it to handle our own event. Test UIBT-58b ran a UXF client action on a list of a custom page (10.12.10).

**Test UIBT-59: a UI action as a workspace form button.** [TEST]

We wrote one `sys_ui_action` row on `incident`. It had `form_button_v2` = `true`, `format_for_configurable_workspace` = `true` and `client` = `true`. Its `client_script_v2` was `function onClick(g_form) { g_form.addInfoMessage(...) }`. All classic flags were `false`.

The platform made a `sys_ux_form_action` row with `action_type` = `ui_action` and a layout item. The button showed with no layout and with no `actionConfigId` (10.10.1). A click showed the info message.

**What the four tests did not cover.** No user other than `admin` opened the pages. Test UIBT-200 opened the record page as a user with `canvas_user`. [TEST] That user got the page frame with the text "Record not found", because the user has no access to the `incident` table. So the buttons were not seen by a user without the role `admin`. [UNSURE] The four tests imported no rows as an update set. Test UIBT-114 did that later, with copies of the rows of UIBT-56 and UIBT-57 (10.13). [TEST]

### 10.12.10 Test UIBT-58b: a UXF client action on a list of a custom page

Test UIBT-58b ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST] It wrote 10 rows by Table API in the Global scope. It worked at the first try. In test UIBT-58 the list sat on a platform page, so that action ran a server script. Here the list sits on our own page.

We wrote these rows.

1. A `sys_ux_event` row `UIBM_T58B_LIST_CLICKED` with the props `sysIds` and `table`.
2. A page "UIBM T58b List Page" with a Heading and a List component. The List has the `elementId` `list_1`. Its literals are `table` = `incident`, `query`, `columns`, `listTitle`, `actionConfigId` and `hideDeclarativeActions` = `false`. `actionConfigId` holds the sys_id of the action configuration of test UIBT-58. `handled_events` holds row 1. `internal_event_mappings` has the key `global.UIBM_T58B_LIST_CLICKED` with one `CLIENT_SCRIPT` target.
3. A `sys_ux_client_script` row with the handler.
4. A `sys_declarative_action_payload_definition` row with **Applicable to** = List and `action_key` = `UIBM_T58B_ACTION`. Its `payload_template` is `{ "table": "{{table}}", "sysIds": "{{sysIds}}" }`.
5. A `sys_declarative_action_assignment` row "UIBM T58b List Event" with the model List and `table` = `incident`. It has `declarative_action_type` = `uxf_client_action` and `client_action` = row 4. It has `record_selection_required` = `true` and `experience_restricted` = `true`.
6. A `sys_ux_m2m_action_assignment_action_config` row that links row 5 to the action configuration.
7. A `sys_ux_addon_event_mapping` row with `parent_macroponent` = row 2 and `source_element_id` = `list_1`. It has `source_da` = row 5 and `target_event` = row 1.
8. A `sys_ux_screen_type`, a `sys_ux_app_route` (`route_type` = `uibm-t58b`) and a `sys_ux_screen` row in "UIBM T50 Workspace".

The `target_payload_mapping` of row 7 was this.

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "sysIds": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["sysIds"] } },
    "table": { "type": "EVENT_PAYLOAD_BINDING", "binding": { "address": ["table"] } }
  }
}
```

The platform wrote more on the insert. [TEST]

- Two `sys_declarative_action_payload_field` rows, `sysIds` and `table`. The `default_value` of each row is its token.
- One `sys_declarative_action_payload_mapping` row with `payload_map` = `sysIds={{sysIds}}^table={{table}}^EQ`.
- On the action: `specificity` = `21`, `required_user_role_names` = `snc_internal`, `client_script` = `function onClick() { }`, `button_position` = `right` and `read_access` = `true`.
- No `sys_ux_form_action` row, because the model is List.

The page `/now/uibm-t50/uibm-t58b` showed the list. With one row selected, the header menu "More Actions" listed "UIBM T58 List Action" and "UIBM T58b List Event". A click on the second one raised the page event. The handler got this payload. [TEST]

```json
{"sysIds":"0c67638008004b1ea9921d75c2d0e855","table":"incident","__uxfCompositionElId":"8b9908c764fc4d64bf358844fd8e5e3e"}
```

`__uxfCompositionElId` is the sys_id of the `sys_ux_screen` row. [TEST]

One negative case ran. The platform list page `/now/uibm-t50/list` uses the same action configuration, so the same button showed there. A click did nothing: no notification and no console message. The add-on event mapping names our page only. [TEST]

UI Builder opened the page with no repair prompt. The content tree showed Body, Heading 1 and List 1. Save was not pressed, and `sys_mod_count` stayed 0. [TEST]

The test gives four rules for a list. [TEST]

- The tokens of the List model are `{{table}}` and `{{sysIds}}`.
- `source_element_id` is the `elementId` of the List component on the page.
- The List component needs `actionConfigId` to show an experience-restricted action. Stock pages bind it to the page property (10.9.2).
- List actions past the stock buttons go into the "More Actions" menu of the list header.

The test also confirms one point of test UIBT-58. A second action in the same action configuration needs only the link row of step 6. [TEST]

Two of three open cases are now covered. [TEST] Test UIBT-107 imported a copy of this chain as update set XML, and it works. It works with no payload field rows and no payload mapping row. Test UIBT-125 selected two and three rows: `sysIds` is one string of sys_ids joined by commas. Not covered: a user other than `admin`. [UNSURE]

### 10.12.11 Test B1-18: the same chain by form save

Test B1-18 made the chain of test UIBT-57 again on 2026-11-28, on the product forms. [TEST] Each record was saved with the Submit or Update button of its platform form. No Table API write was used. The status of the test is PARTIAL, because one step was not possible in UI Builder (10.8.6).

| # | Form | Row that the author saved | Rows that the platform added |
|---|---|---|---|
| 1 | Action Payload Definition | `sys_declarative_action_payload_definition`, key `UIBM_S18_ACTION` | 3 `sys_declarative_action_payload_field` rows, 3 `sys_documentation` rows, 1 `sys_declarative_action_payload_mapping` with the label "UIBM S18 Payload Form" |
| 2 | Form Actions (module) | `sys_declarative_action_assignment`, UXF Client Action, table `incident`, order 450, button type secondary | 1 `sys_ux_form_action` (`action_type` = `declarative_action`, `specificity` 20) and 1 `sys_ux_form_action_layout_item` (`order` 450, `color` = `secondary`). No link row. |
| 3 | `sys_ux_m2m_action_layout_item` | the link row, with Order 0 and Variant None on the form | The platform set `order` = 450, `variant` = `secondary`, `display_type` = `0` and `table` = `incident`. |
| 4 | UX Add-on Event Mapping | `sys_ux_addon_event_mapping`: `source_element_id` = `ui_action_bar`, the action, the page, the target event, the payload JSON | Nothing. The page row did not change. |

The module query set `model` = Form and `form_position` = `action_bar` on the assignment. The platform set `specificity` = 21, as in test UIBT-57. The key `UIBM_S18_ACTION` matches no other value, so `action_key` again ties nothing.

The `target_payload_mapping` was a `MAP_CONTAINER` with three `EVENT_PAYLOAD_BINDING` entries: `sysId`, `table` and `note`. The target was the handled event of test UIBT-57. The test made no new `sys_ux_event` row.

After a page reload, a click on "UIBM S18 Action" ran the handler. The notification showed `{"note":"UIBM S18","sysId":"42afc55e83b41710d6401665eeaad384","table":"inciden...`. The action, the layout changes and the mapping were live at the next page load. The test ran no `cache.do` and no new login.

Three points differ by write path:

| Point | Table API insert (test UIBT-57) | Form save (test B1-18) |
|---|---|---|
| `sys_declarative_action_payload_mapping.label` | `<definition label> <model sys_id>` | `<definition label> <model name>` |
| Link row values | copied from the layout item | copied from the layout item, even over the form values 0 and None |
| `sys_documentation` rows for the field labels | not recorded | 3 rows |

One case is still open. A mapping with an empty `target_payload_mapping` was not validly tested. The clicks of that step missed the button.

## 10.13 What the platform writes for the author

| Author step | Records that the platform adds | Evidence |
|---|---|---|
| Save a payload definition | Payload field rows, one `sys_documentation` row per field and one payload mapping for each model | [VID OzUPW2h_PSo 9:58] [TEST] UIBT-57, UIBT-58b, B1-18 |
| Save a declarative form action | A `sys_ux_form_action` and a layout item | [VID Y8gfGxmj-zM 128:00] [VID ILtO9x0Q_Oc 4:56] [TEST] UIBT-56, UIBT-57, B1-18 |
| Tick Workspace Form Button on a UI action | A `sys_ux_form_action` and a layout item | [VID vAF0j2it14U 0:41] [TEST] UIBT-59 |
| Save a new layout | Link rows to the layout items of the default buttons | [VID ktoBZ_GBg3I 17:48] [TEST] UIBT-56 |
| Save a layout item | A `sys_ux_m2m_action_layout_item` row. Tests UIBT-56 and B1-18 did not see this for a declarative form action. | [VID C8KDDHUvNO8 0:48] [TEST] |
| Save a link row `sys_ux_m2m_action_layout_item` | No new row. The platform overwrites `order`, `variant`, `display_type` and `table` on the insert. | [TEST] B1-18 |

Tests UIBT-56, UIBT-57 and UIBT-59 tested the first four steps by Table API insert. [TEST] The platform added the records in each case. Test B1-18 tested the first two steps by form save and got the same records (10.12.11). [TEST] The fifth step was different. The platform made no link row for a declarative form action (10.9.7). So the rule has two halves. A writer of update set XML must write every record itself. [TEST] A writer that uses the Table API must not write the records of the first four steps. A second copy doubles them. [TEST]

**An update set commit makes none of the helper rows.** Test UIBT-114 committed three files with copies of the rows of tests UIBT-56 and UIBT-57. [TEST]

| File | What it held | Result after the commit |
|---|---|---|
| W | Every row, with `specificity` written | Both buttons work. |
| O | Only what a person writes: two assignments, the payload definition and the add-on event mapping. `specificity` left empty. | The platform made no `sys_ux_form_action`, no layout item, no payload field row and no payload mapping row. The action bar of incident forms was empty (10.4.6). |
| P | The event chain with `sys_ux_form_action`, layout item and link row, but with no payload field rows and no payload mapping row | The button works. |

So the file of a form action must hold three helper rows: the `sys_ux_form_action` row, the `sys_ux_form_action_layout_item` row and the `sys_ux_m2m_action_layout_item` link row. [TEST]
The payload field rows and the payload mapping row are not needed at runtime. This holds for the Form model (test UIBT-114) and for the List model (test UIBT-107). [TEST]
A later Table API update of an assignment makes the platform add the `sys_ux_form_action` row and the layout item. It still adds no link row, so the button still does not show. [TEST]
An update set file can also carry a `sys_declarative_action_group` row. The local update set records it as `sys_declarative_action_group_<sys_id>` with the type "Declarative Action Group". [TEST]

**A Fluent install makes none of the helper rows either.** Test UIBT-226 installed one declarative form action on `cmn_cost_center` as `Record()` rows, with now-sdk 4.14.3. [TEST] The test read the rows back. No browser ran.

| Point | Table API insert | Update set commit | Fluent install (test UIBT-226) |
|---|---|---|---|
| `specificity` of the assignment, the form action and the layout | Computed | Not computed (test UIBT-114) | Not computed. Empty on all three rows until the source writes it. |
| `sys_ux_form_action` row and layout item | Made by the platform | Not made | Not made, also not on a later update of the assignment by an install |
| Payload field rows and payload mapping row | Made by the platform | Not made | Not made. `payload_field_table` of the definition is filled. |
| `use_layout_items_only` of a new layout | Stored as `true`, whatever is sent | Stays as written: `false` stays `false`. Save and the other stock actions showed beside the custom button (test PV110-T8) | Stays as written: `false` stays `false` |
| Link rows for stock items on a new layout | Added: 5 for `task`, 8 for `incident` | Not tested | Not added. Only the link row of the source exists. |
| `order`, `variant` and `table` of a link row | Overwritten from the layout item and the layout | Stay as written | Stay as written: 777, `primary`, `cmn_building`. `display_type` stays empty. |
| A `sys_declarative_action_group` row | Not tested | Accepted | Stored. Each install logs "Unknown field sys_update_name in table sys_declarative_action_group" in `syslog`. |

So a Fluent source needs the same rows as an update set file, and `specificity` on the assignment, the form action and the layout. [TEST] In the test the values were 11, 10 and 20 for `cmn_cost_center`. Two points need a browser and are open. Does the action work with no payload field rows on this path? What does an empty `specificity` do to the form on this path? [UNSURE] On the commit path an empty value emptied the action bar (test UIBT-114).

One speaker counts "six or seven records" for one form action. [VID FSf0qUo4qPQ 25:05] A later release cut the steps from about seven to five. [VID ZH2_iP08dk0 11:10]

## 10.14 Menu paths

| Path | Opens |
|---|---|
| All > Now Experience Framework > Declarative Actions > Create New Action | A dialog that asks for the type, then an Action Assignment form. The official documents write the path as All > Declarative Actions > Create New Action. [DOC] [VID Y8gfGxmj-zM 170:21] |
| All > Now Experience Framework > Declarative Actions > Related List Actions / Field Decorators / UX Declarative Actions | More filtered lists of `sys_declarative_action_assignment`. The module "UX Declarative Actions" has a fixed filter. [VID ktoBZ_GBg3I 15:16] [VID 3-pot4CTH1Q 0:00] |
| All > Now Experience Framework > Actions & Events | Another name of the module group in one video. It lists Action Bar actions, List actions, Related list actions, Field Decorators and Action layouts. [VID cBhfn3bFPxo 1:55] |
| All > Now Experience Framework > Declarative Actions > Form Actions / List Actions | Filtered lists of `sys_declarative_action_assignment` [DOC] |
| All > Now Experience Framework > Declarative Actions > Action Configurations | `sys_ux_action_config` [VID Y8gfGxmj-zM 132:05] |
| All > Now Experience Framework > Declarative Actions > UX Form Action Layout Groups | `sys_ux_form_action_layout_group` [DOC] |
| Workspace Experience > Actions & Components > List actions and others | The older path [DOC] [VID 5IBrV0N6Ir8 0:14] |
| `sys_declarative_action_assignment_list.do` | The full list with no fixed filter [VID 3-pot4CTH1Q 0:00] |
| `sys_ux_addon_event_mapping_list.do` | The add-on event mappings [DOC] |
| UI Builder > Action bar component > Manage declarative action configuration | A classic list [VID FSf0qUo4qPQ 25:05] |

Videos from different releases show different module names. [VID cBhfn3bFPxo 1:55] [VID E9FhNpk0Mwk 13:58]

The related lists on an action assignment are: Action Configurations, Action Exclusions, Form Action Layouts, Layout Items and UX Add-on Event Mappings. [DOC] One video also lists Action Model Fields and Versions. [VID PotokdG0wG4 4:30]

A new form has a hidden required field. Open the filtered module list and select New. The filter then fills the field. [VID gIePb4VuGaY 15:05] The field is `model`, by the data (read-only case UIBT-148). [PDI] `sys_declarative_action_assignment.model` is mandatory in the dictionary. The UI policy "Show / Hide Position for form actions" (`52a59b2653032300099addeeff7b12e1`) has no condition and hides `model`. Every active list module carries the model in its filter, for example `sysparm_fixed_query=model%3D...`. The one module without a filter, "Action Assignments", is inactive. [PDI] The form was not opened in this case. [UNSURE]

## 10.15 Scope

The out-of-box rows show three cases. [PDI]

1. **Global scope with a plugin package.** The row has `sys_scope=global` and a named `sys_package`. Example: `create-new-uxf` has the package "UX List Configurations".
2. **A store application scope.** The row has an `sn_*` scope and the same package. Example: `sn_sow_inc`.
3. **A component package scope.** Example: `sn_canvas_core` owns the "UXF" action model.

No row of this family is in an `x_` scope on the instance. [PDI] Community exports do hold such rows. One has a Form action on the table `x_snc_911_operat_0_emergency`. [GH]

Records from many scopes build one result. The SOW incident layout is in `sn_sow_inc`. Its link rows come from `sn_sow_inc`, `sn_sow_itsm_common`, `sn_sow_pwd_reset` and `sn_sow`. [PDI] A custom application follows the same pattern. It adds its own link rows that point to the configuration of the store application. A Share update set does this in the Global scope. [SHARE]

Such an update set depends on records that it does not ship. The Share set points to the layout "Approval" and to "SOW Actions". Both must exist on the target instance. [SHARE]

`sys_declarative_action_group` rows have no scope. [PDI]

## 10.16 Known problems and their fixes

| Problem | Cause or fix | Evidence |
|---|---|---|
| A server script UI action sends the workspace to "This page could not be found". | The script calls `action.setRedirectURL(current);`. Remove the line for workspace use. | [VID iWkXekiKSto 0:56] [VID Y8gfGxmj-zM 144:18] |
| A custom list action shows on the platform list page, but a click does nothing. | The add-on event mapping names one page in `parent_macroponent`. The platform list page has no mapping for the action. Put the list on a custom page with its own mapping. | [TEST] UIBT-58b |
| A form action does not show in the workspace. | The action is not in a layout of the action configuration of the experience. A declarative form action needs a `sys_ux_form_action_layout` for the table and a link row. | [VID ktoBZ_GBg3I 16:54] [TEST] UIBT-56 |
| A layout item shows no button. | The layout item has the wrong table. | [VID ktoBZ_GBg3I 26:25] |
| Every form of one table has an empty action bar after an update set commit. No Save button shows. `syslog` says "formDeclarativeActions - For input string: \"\"". | One `sys_declarative_action_assignment` row of that table has an empty `specificity`. A commit does not compute the field. Update the row through the Table API or a form, or write the value in the file (10.4.6). | [TEST] UIBT-114 |
| A form action from an update set does not show. | A commit makes no `sys_ux_form_action`, no layout item and no link row. Write all three in the file (10.13). | [TEST] UIBT-114 |
| The UI interaction builder opens with an empty canvas and no error. | The `sn_diagram_builder_instance` row `9e5cf921436352109d3da2e285b8f22c` is not on the instance (10.5.6). The row and 35 more Diagram Builder records are files of the app `sn_ui_int_modals`. An update of four store apps and a "Repair Application" did not load them. The builder cannot draw its canvas on dev435256. | [PDI] [TEST] |
| The button shows but does nothing. | The add-on event mapping is missing or inactive, or its `source_element_id` is wrong. The console shows no message. | [VID C8KDDHUvNO8 7:28] [TEST] UIBT-57 |
| The mapping is right but nothing happens. | Reload the page first. In test B1-18 the action, the layout changes and the mapping were live at the next page load, with no cache flush. Two videos flush the instance cache with `cache.do`, then refresh or log out and in. | [TEST] B1-18 [VID lTDa8nFRvmU 13:55] [VID ktoBZ_GBg3I 60:48] |
| The mapping record is gone. | An author made it through a reference click-out, or changed its target event. Create it again. | [VID gIePb4VuGaY 24:05] [VID ktoBZ_GBg3I 53:03] |
| The UX Form Action lookup does not find the declarative action. | One author had to set Table = Global on the assignment. The cause is not known. | [VID cBhfn3bFPxo 4:03] |
| A list action does not show. | The List component has no table yet, or the action table differs from the list table. | [VID lTDa8nFRvmU 11:28] |
| A global action is hidden in a custom workspace. | Its **View** names another workspace view. "Copy URL" had the view "Service Operations". | [VID LxXg-txitj4 10:00] |
| The New button on a related list is missing. | The author is not in the scope of the layout, or the parent record is in another scope. | [VID cBhfn3bFPxo 8:11] |
| A ticked UI action does not show in a new workspace. | Check the `condition` of the UI action first. The button shows with no `actionConfigId` property and no layout (test UIBT-59 on UI Builder 30.1.12 on dev435256). One video names a missing `actionConfigId` property as the cause. It may describe an older version or a slip. | [TEST] UIBT-59 [VID Y8gfGxmj-zM 130:25] |
| After an upgrade to Xanadu or Yokohama, the custom form actions of a workspace are gone, or other buttons show. | Reports: make a `sys_ux_form_action_layout` row for the table, or deactivate the shipped row "Front-line Case Actions" (section 10.9.5). Not tested by us. | [COMM] |
| A workspace client script in a scoped app calls `GlideAjax` on a scoped script include and gets "Unhandled exception in GlideAjax". | One report: the call worked after the script include moved to Global. The thread gives no cause. A missing client-callable ACL can give the same result; that is our guess. Test UIBW-20 did not reproduce the fault for a client script in the same scope. [TEST] A client script (`sys_script_client`, `onLoad`) of scope `x_906694_tt10` called the scoped script include on a workspace form, with `new GlideAjax('UIBMW20Ajax')` and with `new GlideAjax('x_906694_tt10.UIBMW20Ajax')`. Both calls returned "pong from x_906694_tt10". So in the same scope the prefix is not needed and does not hurt. Limits: only `admin` ran it, so the ACL for client-callable script includes was not tested. A second client script in Global showed no message in the one page load after its insert; the cause was not found. So the cross-scope case is open. [UNSURE] The report may be out of date or may be the cross-scope case. | [TEST] UIBW-20 [COMM] ([Stack Overflow question 77053260](https://stackoverflow.com/questions/77053260)) [UNSURE] |
| A client UI action does nothing. | It uses `GlideModal` or DOM code. Write `client_script_v2` with `g_modal` and `g_form`. | [VID saUyNAe2eYs 2:28] |
| The same wiring works in one workspace and fails in another. | Not solved. It worked in one workspace after a switch to its application scope. | [VID 3LUiJsKmdd0 0:54] |
| A list action loses its Group or its Active flag after a save. | Seen once each on a stream. Check the record after each save. | [VID Y8gfGxmj-zM 197:19] |
| **Parent macroponent** on the mapping form is empty after a save. | One speaker had to set the reference twice. | [VID ktoBZ_GBg3I 50:33] |
| The list action form does not show all fields. | Switch the form to the Default view. | [VID TyFm1DI_8qE 9:33] |
| A list button on the root id of a Record list does nothing. | Use the id of the list header as **Source element ID**. | [VID TyFm1DI_8qE 18:05] |
| The handled event has an apostrophe in its name. | UI Builder did not clean the name. Create the event again with no apostrophe. | [VID gIePb4VuGaY 31:45] |

The redirect problem needs care. Some out-of-box declarative server scripts call `action.setRedirectURL`. The Form action `Approve` on `cmdb_ci_business_process` calls `action.setRedirectURL(current);`. The SOW Form action `edit_knowledge` calls `action.setReturnURL(current);` and `action.setRedirectURL(targetURL);` with a URL string. [PDI] So the object `action` exists in a declarative server script. A related list script on the instance uses `gs.setRedirect(current);`. [PDI]

Test UIBT-127 ran four server scripts from a form button. [TEST] The click sends `POST /api/now/ui/declarative_action/<assignment sys_id>?sysparm_table=<table>`. The answer has `result.record` with `sys_id` and `table`. After `action.setRedirectURL` it also has `result.redirect`.

| Script call | `result.redirect` in the answer | What the workspace did |
|---|---|---|
| `action.setRedirectURL(current);` | `type` `TABLE`, `url` `incident.do?sys_id=...`, `query_params`, `type_metadata` {`sys_id`, `table`} | The info message showed. The workspace opened the record as a sub-tab. |
| `action.setRedirectURL('/now/uibm-t50/home');` | `type` `NOT_FOUND`, `url` `now/uibm-t50/home` | Nothing visible. No navigation. The info message of the script did not show. |
| `gs.setRedirect('/now/uibm-t50/home');` | no `redirect` key | The info message showed. No navigation in the workspace. |
| a script that reads `typeof action` | error | Critical message "Invalid JavaScript value of type com.glide.script.Action". |

- `action` is the Java object `com.glide.script.Action`. `typeof` on it throws.
- A record argument works. A URL text does not work.
- **`gs.setRedirect` has a side effect.** The redirect stays in the session. The next classic page request of the same session follows it once. In the test, a request for `upload.do` landed on `/now/uibm-t50/home`. So do not call `gs.setRedirect` in a declarative server script.
- `gs.setRedirect(current)` was not run. [UNSURE]
- A Table API POST cannot store an empty `declarative_action_type`. The value becomes `server_script`. After a PATCH to empty, the form shows no button for the row. [TEST]

Steps to find a fault, in order. [VID gIePb4VuGaY 24:05]

1. Test the handled event with a temporary button on the page.
2. Tick **Confirmation required** on the action. The dialog proves that the click reaches the action.
3. Check that the mapping record was saved.
4. Run `cache.do`. Then do a hard refresh, or use another browser. Test B1-18 did not need this step: a page reload was enough. [TEST]
5. Check that the event name has no apostrophe.
6. Test the right page variant.

**Test of the prompt v1.1 rerun T8.** [TEST] On 2026-11-29 a form button of type `client_script` with `experience_restricted` = true worked on both paths (update set and Fluent). It showed only on incidents whose short description started with "UIBM Q8", and only in its own workspace; it did not show in Service Operations Workspace or in the workspace of test T7. Two workspaces held action configurations of the same name, each with an `incident` form action layout of the same name, and each workspace kept its own button. The detail is in `tests/prompt-v1.1/T8/A/result.md` and `tests/prompt-v1.1/T8/C/result.md`. The prompt v1.5 rerun showed that the Fluent form of this button (action configuration, link row, its own incident layout and the `actionConfigId` property, all as `Record()` rows) works with no payload rows (`tests/prompt-v1.5/results-T7-T8.md`). [TEST]

**Test of the prompt v1.2 rerun T8: two actions with one name.** [TEST] On 2026-11-29 two `sys_declarative_action_assignment` rows had the same `action_name`, `uibm_v8_ping`. One was in Global and one was in `x_906694_uibm_v8`. Each had `experience_restricted` = true and was tied to the action configuration of its own workspace. Both imported or installed with no error. Each workspace showed exactly one button, its own. Neither button showed in the T7 workspaces or in Service Operations Workspace. The detail is in `tests/prompt-v1.2/results-T7-T8.md`.

## 10.17 Fluent SDK support

The Fluent SDK 4.14.3 has no API for declarative actions. It has no API for list actions, related list actions or action assignments. [SDK] `Record()` writes these rows. The install runs none of the action business rules: it computes no `specificity` and makes no helper row (test UIBT-226, section 10.13). [TEST]

A `Record()` of `sys_declarative_action_assignment` must set `client_action`, even for an action that does not use it. [TEST] Test T8/C of prompt v1.0 (2026-11-29) wrote a form button of the type `client_script` with no `client_action`. The build failed with TS2741 "Missing mandatory sys_declarative_action_assignment field: client_action". With `client_action: ''` it built, the XML held `<client_action/>`, and the row read back with the field empty. This fits the dictionary, which marks the field mandatory although 230 of 706 rows leave it empty (section 10.4). The same test found that a `data` value must be a literal or a bare constant: a string joined with `+` fails with TS303. After both fixes the button showed only on the test incidents in the workspace and showed its message. The detail is in `tests/prompt-v1/T8/C/result.md`. Chapter 13, section 13.20, rows 29 and 30, has both traps.

`UiAction({ workspace: {...} })` writes the workspace fields of `sys_ui_action`. [SDK]

| Fluent key | `sys_ui_action` field | Default |
|---|---|---|
| `workspace.isConfigurableWorkspace` | `format_for_configurable_workspace` | `false` |
| `workspace.showFormButtonV2` | `form_button_v2` | `false` |
| `workspace.showFormMenuButtonV2` | `form_menu_button_v2` | `false` |
| `workspace.clientScriptV2` | `client_script_v2` | |

[SDK]

The build fails when `isConfigurableWorkspace` is `true` and both button keys are false or not set. The SDK documents give the reason: the action "has no button or menu entry rendered, so it becomes unreachable". The shape of the workspace script is `function onClick(g_form) { ... }`. [SDK]

`UiAction()` does not make the workspace wiring. The SDK guide says two more records "must be created explicitly" with `Record()`. Without them the button does not show in a workspace. [SDK]

| Record | Fields that the SDK guide sets |
|---|---|
| `sys_ux_form_action` | `table`, `ui_action`, `action_type` = `'ui_action'`, `active` = `true`, `name` (from the name of the UI action) |
| `sys_ux_form_action_layout_item` | `table`, `name`, `label`, `color`, `overflow` (from `form_menu_button_v2`), `order`, `active` = `true`, `item_type` = `'action'`, `action` (the `sys_ux_form_action`) |

[SDK]

The guide says to query the instance first. Create a `sys_ux_form_action` only if none exists for the same `ui_action` and `table`. [SDK]

**`Record()` takes only one wrapper with no UI action.** The SDK uses the field `ui_action` as the key of `sys_ux_form_action`. A wrapper around a declarative action leaves that field empty. So two or more such `Record()` rows count as duplicates and stop the build (test OPS-1). [TEST] Ship them as XML files in the metadata folder of the project, one file for each row (chapter 13, section 13.10.5). This is one file of the test:

```xml
<record_update table="sys_ux_form_action">
  <sys_ux_form_action action="INSERT_OR_UPDATE">
    <sys_id>1ade01ff2675ed0d889221c872dd0a86</sys_id>
    <sys_scope display_value="x_906694_opsfloor">7fc419f54fb84823b81a84288b24a315</sys_scope>
    <sys_update_name>sys_ux_form_action_1ade01ff2675ed0d889221c872dd0a86</sys_update_name>
    <name>Ops Floor Play this mode</name>
    <table>x_906694_opsfloor_score</table>
    <active>true</active>
    <specificity>10</specificity>
    <action_type>declarative_action</action_type>
    <declarative_action>a2604dca6414f9b5d8839729ae857760</declarative_action>
  </sys_ux_form_action>
</record_update>
```

After the install, the instance held four wrappers from such files and one wrapper with a UI action from `Record()`. [TEST] All other rows of the chain were `Record()` calls: the assignments, the payload definitions, fields and mappings, the add-on event mappings and the link rows. They built and installed. [TEST] No source records a click on these buttons, so this test does not prove that they work. [UNSURE]

The guide maps `sys_ui_action.form_style` to `sys_ux_form_action_layout_item.color`. [SDK]

| `form_style` | `color` |
|---|---|
| `primary` | `primary` |
| `primary-ai` | `primary-ai` |
| `secondary-ai` | `secondary-ai` |
| `destructive` | `primary-negative` |
| `unstyled` | `secondary` |

[SDK]

The guide does not name `sys_ux_m2m_action_layout_item` or a layout. [SDK] The instance places layout items in a layout through that link table (10.9.7). Test UIBT-56 answers one case. [TEST] A declarative form action with a layout item and no link row did not show. It showed after a layout and a link row existed (10.12.9). A UI action item showed with no link row (test UIBT-59). [TEST]

A playbook activity in Fluent can override the declarative actions on its Playbook Card. The key is `actionOverrides`, with `{ actionAssignment, label, displayOrder }`. `actionAssignment` is a sys_id or a `Record<'sys_declarative_action_assignment'>`. The SDK notes say these rows "are app/experience-specific platform configuration, not authored via Fluent". [SDK]

So Fluent points to a card action but does not make it. To find the card actions, filter `sys_declarative_action_assignment` with `model=ca57d12e730333004a905ee515f6a7b2`. That sys_id is the Playbook Card model. The SDK guide gives "Mark Complete" as its example, sys_id `17218958ffb21010834953bd6338f138`. [SDK] The instance has that row (10.11.5). [PDI]

Fluent writes playbooks with `wfa.playbook.*` and `ActivityDefinitions.Core.*`. The record is a `sys_pd_process_definition` row. The fourth argument of `wfa.playbook.activity` holds the experience properties. The SDK guide says it "controls UI presentation". Examples are the tagline, the title, the icon and the form view. Activity definitions carry `experienceDisplayPreferences` and `defaultExperienceProperties`. Activity types include `Core.List`, `Core.Decision` and `Core.Form`. [SDK]

Fluent has limits for playbooks. It does not support Questionnaire activities. It does not support activity definitions outside `Core`; the guide says to use `ActivityDefinitions.Core.Placeholder`. It does not support some triggers, custom process types, the legacy schema version or image attachments. [SDK]

The SDK text that this project read does not say how to place the Playbook component on a workspace page. [SDK] [UNSURE] On the instance, a Form action with `form_position=related_item` does this (10.5.4). A writer makes that action with `Record()` on `sys_declarative_action_assignment`. No test of this exists yet. [UNSURE]

Chapter 13 covers the SDK in full.

## 10.18 Notes for a transpiler

These points follow from the record model above.

- A form button needs up to nine kinds of record. The action side has the action, a payload definition, payload fields and a payload mapping. The layout side has a wrapper, a layout item, a link row and a layout. The ninth kind is the add-on event mapping. A new experience also needs an action configuration and its page property. [PDI]
- A list or related list action needs the action. It needs a link row to the action configuration when `experience_restricted=true`. A UXF list action also needs the client action records and an add-on event mapping. [PDI] Test UIBT-58b proved this set on a custom page. The List component also needs `actionConfigId`, and `source_element_id` is the `elementId` of the list (10.12.10). [TEST]
- Payload fields are `var_dictionary` rows. Their `name` holds the variable table name `var__m_sys_declarative_action_payload_field_<definition sys_id>`. The definition repeats that name in `payload_field_table`. [PDI] [GH]
- `payload_map` and `payload_template` must agree. Each leaf key of the template is one payload field and one part of the map. [PDI]
- The add-on event mapping needs the sys_id of the target `sys_ux_event` and of the page. For a platform page these are fixed sys_ids on the instance. For a custom page the writer makes the event, lists it in `handled_events` and handles it in `internal_event_mappings` (chapter 6). [GH] [SHARE]
- The platform sets `specificity` on a form save. Exports carry the value. A writer should compute it by the pattern in 10.4.6 and 10.9.4. Test UIBT-126 proved the pattern on insert: assignment = 10 x depth + 1, plus 1 for a view, plus 1 for a workspace; form action = 10 x depth; layout = 10 x (depth + 1). [TEST] The platform sets it on a Table API insert (tests UIBT-56 to UIBT-59). [TEST] It does NOT set it on an update set commit. An empty value then empties the action bar for the whole table. So always write `specificity` in an update set file (test UIBT-114, 10.4.6). [TEST] A Fluent install does not set it either. Write it in the Fluent source on the assignment, the form action and the layout (test UIBT-226). [TEST]
- The write path decides how many rows a writer sends. [TEST] On a Table API insert the platform makes the payload field rows, the payload mapping row, the `sys_ux_form_action` and the layout item. A writer must not send them again. An update set XML file must hold the `sys_ux_form_action`, the layout item and the link row. A commit makes none of them. The payload field rows and the payload mapping row are optional there (test UIBT-114, 10.13). [TEST] A Fluent install makes none of these rows either. A Fluent source must hold the same three helper rows (test UIBT-226). [TEST] A form save makes the same rows (test B1-18). The mapping label differs by path: model name on a form save, model sys_id on a Table API insert (10.6.3).
- A declarative form button in a new workspace needs four more rows. They are the action configuration, its page property, a `sys_ux_form_action_layout` for the table, and a link row (test UIBT-56). [TEST]
- The link row decides the place and the look of a button. Write `order` and `variant` on `sys_ux_m2m_action_layout_item`. The values on the layout item and on the assignment are only defaults for new rows (test B1-18, 10.9.7). [TEST]
- UI Builder 30.1.12 cannot map a declarative action to a page event. Write the `sys_ux_addon_event_mapping` row directly (test B1-18, 10.8.6). [TEST]
- No cache flush is needed after these writes. A page reload shows the action and the mapping (test B1-18). [TEST]
- A UI action with the workspace flags shows in every workspace. A writer limits it with `condition` only (test UIBT-59). [TEST]
- Keep the choice value `contexual_sidebar` as it is. [PDI]
- A UI interaction action needs the `sys_ui_interaction` row and an `interaction_input_map` on the action. It needs no add-on event mapping. [PDI] [DOC] The `steps` JSON of a UI interaction is a second grammar that a writer must learn (10.5.6). [PDI]
- `sys_declarative_action_group` has no parent table. [PDI] An update set file can carry a group row all the same: it previews clean and commits, and the local update set records it (test UIBT-114). [TEST] Whether an export from a form captures such a row is not tested. [UNSURE] Assigning an action to the new group is not tested either. [UNSURE]
- A list page that copies the platform list page should carry its own add-on event mapping rows. Each row has `parent_macroponent` = the new page, `source_element_id` = the id of the list, and `source_da` = a platform action. The target event must be in `handled_events` of the new page. UI Builder writes the rows this way on a template copy. [GH] A writer needs only the rows for actions that the page uses. Test UIBT-127 mapped an action to an event that is not in `handled_events` of the page. The button showed. A click did nothing: no handler, no message, no console line. The other buttons of the page kept working. So an unhandled event kills only its own button. [TEST]
- Action bar rules of test UIBT-126, in short. [TEST] (1) Assignments with one `action_name`: the highest `specificity` wins. (2) Layouts: the highest `specificity` wins, then the lowest `order`. Only one layout is used. (3) A new layout is stored with `use_layout_items_only` = `true`, and the platform adds link rows for stock items (5 for `task`, 8 for `incident`). (4) With `false`, workspace UI actions join the bar with no link row. Declarative actions never do. (5) The platform overwrites `order`, `variant` and `table` of a new link row with the values of the layout item and the layout. (6) `format_for_configurable_workspace` only decides whether the platform makes the helper rows. (7) A change of `active` on an assignment or a form action can take three to five minutes to show.
- Use only model field names as tokens. On the Form model an unknown token arrives as its own text (test UIBT-127, 10.3.3). [TEST]
- In a declarative server script, redirect with `action.setRedirectURL(<record>)`. A URL text gives `NOT_FOUND`. `gs.setRedirect` leaves a redirect in the session (test UIBT-127, 10.16). [TEST]
- A nested template key is written with `@` in `payload_map`. A stock row has `params@query={{query}}^EQ`. Another has `fields@sysId={{parentRecordSysId}}^fields@table={{parentTable}}^EQ` (test UIBT-127). [PDI]
- A Playbook tab needs one Form action with `ui_component` = `now-playbook-experience` and a `playbookExperienceId` in `action_attributes`. Card buttons need Playbook Card actions and `sys_playbook_experience_action_assignment_map` rows (10.11.5). [PDI]
- The Fluent SDK has no API for any record of this chapter except `sys_ui_action`. A Fluent target writes all other rows with `Record()` (10.17). [SDK] One case needs XML files in place of `Record()`: two or more `sys_ux_form_action` rows with an empty `ui_action` (test OPS-1). [TEST] `Record()` accepts the action helper tables and `sys_declarative_action_group` (test UIBT-226). [TEST]

## 10.19 Open points

- How the client uses `action_key`. ANSWERED by test UIBT-57: the key ties nothing. The add-on event mapping is the link (10.6.1). [TEST]
- What `{{sysIds}}` holds when a user selects more than one list row. ANSWERED by test UIBT-125: one string of sys_ids joined by commas with no space, in row order. [TEST]
- Which row wins when several assignments, layouts or mappings match. ANSWERED in part by test UIBT-126 [TEST]: assignments with one `action_name`, the highest `specificity` wins; layouts, the highest `specificity` and then the lowest `order`, and only one layout is used (10.4.6, 10.9.5). Two add-on event mappings for one action are not tested. [UNSURE]
- Which of `color` and `variant`, and of the two `order` fields, the action bar uses. ANSWERED by test B1-18: the link row `sys_ux_m2m_action_layout_item` wins for `order` and `variant`. Nothing syncs after the insert (10.9.7). [TEST] Still open: a link row with empty values.
- The effect of `use_layout_items_only`. ANSWERED by test UIBT-126 [TEST]: `true` shows only linked items; `false` lets workspace UI actions join with no link row (10.9.5). The platform stores `true` on a new layout, whatever the insert sends (tests UIBT-56 and UIBT-126). [TEST]
- Whether `format_for_configurable_workspace` is needed for a UI action in a layout. ANSWERED by test UIBT-126 [TEST]: no. The flag only makes the platform create the `sys_ux_form_action` row and the layout item. With these rows written by hand, a UI action without the flag shows and runs (10.10.1).
- The exact effect of `action.setRedirectURL` in a declarative server script. ANSWERED by test UIBT-127 [TEST]: a record argument gives `redirect.type` `TABLE` and opens the record; a URL text gives `NOT_FOUND` and does nothing (10.16).
- How the relay field `da_relay_models` names its event (10.8.7). Test UIBT-127 read the data only. [UNSURE]
- What the button "Upgrade Group" on a `sys_ux_form_action_layout_group` does (10.9.8). Not run. [UNSURE]
- Whether a list action with `experience_restricted` = `false` shows in Core UI. Form actions do not (test UIBT-127). [UNSURE]
- How the platform runs the `steps` of a `sys_ui_interaction` row, and what the UI interaction builder writes on a save. [UNSURE] The builder canvas is still empty on UI Builder 30.1.12, also in a browser with no extensions and as another user. The cause is known now: 36 Diagram Builder records of the app `sn_ui_int_modals` are not on the instance. An update and a repair did not load them (10.5.6). So the builder was not seen on dev435256. [PDI]
- The rule behind `sys_ux_form_action_layout.specificity`. ANSWERED for an insert by test UIBT-126 [TEST]: ten times (table depth + 1). A `task` layout got 20 and an `incident` layout got 30. The stock rows with other values are not explained. [UNSURE]
- Why 4 action rows point to `sys_ui_interaction` sys_ids that have no row on the instance. [UNSURE]
- Which `sowformmodalv2` route row the "SRP Record" page uses. [UNSURE] Read-only case UIBT-148 gives candidates only (10.12.3): the row `28eef3cbb7573110a7ba0f68ee11a937`, whose parent sys_id has no row, and the two rows under "Workspace App Shell" with no element id. [PDI] It needs a click.
- How the platform uses the three playbook status tables, and what `sys_pd_panel_override` changes. [UNSURE]
- What `sys_ux_widget_action` rows hold and which builder uses them. [UNSURE]
- How a Fluent project places the Playbook component on a record page. [UNSURE] Test OPS-1 installed a playbook from Fluent, but its row stayed in the status `draft`, so it showed nothing about this point. [PDI]

One planned write test on dev435256 covers the first three points. It makes one form action of the type UXF Client Action with a payload. It puts the action in a form action layout with a different `order` and `variant` on the layout item and on the link row. It maps the action to a page event with an add-on event mapping. The test then reads what ties `action_key` to the page event, which `order` and `variant` win, and whether the mapping is active after the save. Chapter 18 lists it. The test ran on 2026-11-27 as test UIBT-57. It answered the first point. It did not answer the second and the third point. Its link row copied `order` and `variant` from the layout item, so the two never differed. Test B1-18 of 2026-11-28 then set different values and answered the `order` and `variant` point (10.12.11). It also showed that the mapping is active after a form save and a page reload.
