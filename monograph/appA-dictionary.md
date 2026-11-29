# Appendix A. Every UX table and every field

This appendix lists the tables that the monograph covers. The data comes from the personal developer instance dev435256, read on 2026-11-26. Later tests named 27 more tables. Their fields were read on 2026-11-28 (list: `sources/instance/tables_extra_names.txt`).
Each table shows its own fields only. A table also has the fields of its parent table. Most tables here extend `sys_metadata`, which is the base table for application files.
The appendix groups the tables by the plugin or application that owns them.

There are 253 tables and 2372 fields.


## UX Framework (79 tables)


### `m2m_app_config_theme` (UX App Theme)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `m2m_app_config_theme` | 32 |  |  |  |
| `theme` | Theme | reference | `sys_ux_theme` | 32 |  |  |  |
| `ux_app_configuration` | UX App Configuration | reference | `sys_ux_app_config` | 32 |  |  |  |

### `m2m_app_theme` (UX Parent App Theme)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `m2m_app_theme` | 32 |  |  |  |
| `theme` | Theme | reference | `sys_ux_theme` | 32 | yes |  |  |
| `ux_app` | UX App | reference | `sys_ux_app` | 32 | yes |  |  |

### `m2m_theme_style` (UX Theme Style)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `style` | Style | reference | `sys_ux_style` | 32 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `m2m_theme_style` | 32 |  |  |  |
| `theme` | Theme | reference | `sys_ux_theme` | 32 |  |  |  |

### `sys_uib_config_component` (Custom Configuration Input)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicable_interface` | Applicable interface | reference | `sys_ux_interface` | 32 | yes |  |  |
| `config_macroponent` | Configuration input | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `description` | Description | string |  | 255 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 500 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_screen_test_values` (UIB Test Values)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `macroponent_config` | Test Value Configuration | json |  | 4000 |  |  |  |
| `screen` | Screen | reference | `sys_ux_screen` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_template` (Builder Template)

Parent table: `sys_metadata`. Scope: `global`. Fields: 12.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `associated_types` | Associated types | glide_list | `sys_uib_template_type` | 1024 |  |  |  |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `image` | Image | reference | `db_image` | 32 |  |  |  |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `macroponent_config` | Macroponent Configuration | json |  | 4000 |  |  |  |
| `optional_properties` | Optional Properties | json |  | 4000 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `required_properties` | Required Properties | json |  | 4000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `template_categories` | Template categories | glide_list | `sys_uib_template_category` | 1024 | yes |  | other |
| `type` | Type | string |  | 40 |  |  | layout |

### `sys_uib_template_category` (Builder Template Category)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `label` | Label | string |  | 255 | yes |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_template_type` (Builder Template Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `label` | Label | string |  | 255 | yes |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_toolbox_component` (Builder Component)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component_config` | Component Config | json |  | 4000 |  |  |  |
| `config_layout` | Config Layout | json |  | 8000 |  |  |  |
| `description` | Description | translated_text |  | 512 |  |  |  |
| `external_configuration_sources` | External configuration sources | string |  | 8000 |  |  |  |
| `group` | Group | reference | `sys_uib_toolbox_group` | 32 |  |  |  |
| `group_category` | Group category | translated_text |  | 255 |  |  |  |
| `group_icon` | Group icon | string |  | 255 |  |  |  |
| `icon` | Icon | string |  | 255 | yes |  |  |
| `image_icon` | Image Icon | reference | `db_image` | 32 |  |  |  |
| `internal_component` | Internal Component | boolean |  | 40 |  |  | false |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `scripted_config_policy` | Scripted Config Policy | script |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_toolbox_group` (Builder Component Group)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `base_macroponent` | Base Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 512 |  |  |  |
| `icon` | Icon | string |  | 255 | yes |  |  |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_addon_event_mapping` (UX Add-on Event Mapping)

Parent table: `sys_metadata`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `controller` | Controller | reference | `sys_ux_controller` | 32 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Event Mapping Name | string |  | 255 | yes |  |  |
| `parent_macroponent` | Parent Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `source_component` | Source Component | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `source_da` | Source Declarative Action | reference | `sys_declarative_action_assignment` | 32 |  |  |  |
| `source_element_id` | Source element ID | string |  | 255 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_addon_event_mapping` | 32 |  |  |  |
| `target_event` | Target Event | reference | `sys_ux_event` | 32 |  |  |  |
| `target_payload_mapping` | Target Payload Mapping | json |  | 8000 |  |  |  |

### `sys_ux_app` (UX Parent Application)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `multiple_experiences` | Multiple Experiences | boolean |  | 40 |  |  | false |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `primary_experience` | Primary Experience | reference | `sys_ux_page_registry` | 32 |  |  |  |
| `shell_root` | App Shell Root UI | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `shell_root_config` | App Shell Root Config | json |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `theme` | Base theme | reference | `sys_ux_theme` | 32 |  |  |  |
| `user_preference_namespace` | UX App namespace | string |  | 255 |  |  |  |

### `sys_ux_app_config` (UX App Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `custom_icon` | Custom Icon | user_image |  | 255 |  |  |  |
| `default_route_type` | Default Route Type | string |  | 255 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `disable_auto_reflow` | Disable Auto Reflow | boolean |  | 40 |  |  | false |
| `encode_query_string` | Encode Query String | boolean |  | 40 |  |  | false |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `landing_path` | Landing Path | string |  | 255 | yes |  | home |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `prefetch_limits` | Prefetch Limits | json |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_app_property` (UX App Property)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `parent_app` | Parent App | reference | `sys_ux_app` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `value` | Value | string |  | 8000 |  |  |  |

### `sys_ux_app_route` (UX App Route)

Parent table: `sys_metadata`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_config` | App Configuration | reference | `sys_ux_app_config` | 32 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `extension_point` | Extension Point | reference | `sys_ux_extension_point` | 32 |  |  |  |
| `fields` | Fields | string |  | 4000 |  |  |  |
| `icon` | Icon | string |  | 255 |  |  |  |
| `interoperable` | Use across experiences | boolean |  | 40 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `optional_parameters` | Optional Parameters | string |  | 4000 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `parent_macroponent` | Parent Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `parent_macroponent_composition_element_id` | Parent Macroponent Composition Element ID | string |  | 64 |  |  |  |
| `route_type` | Route | string |  | 255 | yes |  |  |
| `screen_type` | Screen Collection | reference | `sys_ux_screen_type` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_applicability` (Audience)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `api_name` | API Name | string |  | 300 |  | yes |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `role_names` | Role names | user_roles |  | 255 |  |  |  |
| `roles` | Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_applicability` | 32 |  |  |  |

### `sys_ux_applicability_m2m_screen` (Screen Applicability)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `screen` | Screen | reference | `sys_ux_screen` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_asset_cache_buster` (UX Asset Cache Buster)

Parent table: `none`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `cache_buster` | Cache buster | long |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `system_id` | System ID | string |  | 100 |  |  |  |

### `sys_ux_auto_reflow_engine` (UX Auto Reflow Engine)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `default` | Is Default | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_auto_reflow_rule` (UX Auto Reflow Rule)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `component` | Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `css` | CSS | json |  | 8000 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `max_width` | Maximum Width | integer |  | 40 | yes |  |  |
| `name` | Name | translated_field |  | 255 |  |  |  |
| `property_values` | Property Values | json |  | 8000 |  |  |  |
| `reflow_engine` | Auto Reflow Engine | reference | `sys_ux_auto_reflow_engine` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  | macroponent |

### `sys_ux_children` (UX Children Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | string |  | 40 |  |  |  |
| `name` | Name | string |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_children_layout` (UX Children Layout)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `host` | Host | reference | `sys_ux_children` | 32 |  |  |  |
| `model` | Model | string |  | 65536 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  | rowColumn |

### `sys_ux_children_slot` (Children Slot)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `host` | Host | reference | `sys_ux_children` | 32 | yes |  |  |
| `name` | Slot name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_client_script` (UX Client Script)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `controller_preset` | Controller Preset | reference | `sys_ux_controller_preset` | 32 |  |  |  |
| `includes` | Client Script Include Dependencies | glide_list | `sys_ux_client_script_include` | 1024 |  |  |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `preset` | Preset | reference | `sys_ux_component_preset` | 32 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `script` | Script | script_client |  | 8000 |  |  | function script({api, event}) {  } |
| `script_api_version` | API version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.script_api_version', '2.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `target` | Target | string |  | 40 |  |  | macroponent |
| `type` | Type | string |  | 40 |  |  | default |

### `sys_ux_client_script_include` (UX Client Script Include)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `access` | Accessible from | string |  | 40 | yes |  | package_private |
| `api_name` | API Name | string |  | 273 |  | yes |  |
| `includes` | Client Script Include Dependencies | glide_list | `sys_ux_client_script_include` | 1024 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `script` | Script | script_client |  | 8000 |  |  | function include({imports}) { } |
| `script_api_version` | API version | string |  | 40 | yes |  | javascript:gs.getProperty('com.glide.uxf.script_api_version', '2.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_component_preset` (UX Component Preset)

Parent table: `sys_metadata`. Scope: `global`. Fields: 15.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `allow_extended_component` | Allow extended component | boolean |  | 40 |  |  |  |
| `component` | Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `controller` | Controller | reference | `sys_ux_controller` | 32 |  |  |  |
| `controller_dependencies` | Controller Dependencies | json |  | 8000 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `event_handlers` | Event Handlers | json |  | 8000 |  |  |  |
| `hide_component` | Hide Component | json |  | 8000 |  |  |  |
| `is_repeated_element` | Is repeated element | boolean |  | 40 |  |  |  |
| `is_repeater` | Is repeater | boolean |  | 40 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `parent_repeater_preset` | Parent repeater preset | reference | `sys_ux_component_preset` | 32 |  |  |  |
| `properties` | Properties | json |  | 8000 |  |  |  |
| `repeat_with` | Repeat with | json |  | 8000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_content_picker` (UX Content Picker)

Parent table: `sys_ux_page_element`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `content_slot` | Content Slot | reference | `sys_ux_lib_content_picker_slot` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_content_placeholder_elem` (UX Content Placeholder)

Parent table: `sys_ux_page_element`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `limit` | Limit | integer |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_controller` (UX Controller)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `controller_config_guidance` | Controller config guidance | json |  | 4000 |  |  | { } |
| `controller_macroponent` | Definition | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_controller_preset` (UX Controller Preset)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `connected_controller` | Connected Controller | reference | `sys_ux_controller` | 32 |  |  |  |
| `connected_controller_event_handlers` | Connected Controller Event Handlers | json |  | 8000 |  |  |  |
| `controller` | Controller | reference | `sys_ux_controller` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `event_handlers` | Event Handlers | json |  | 8000 |  |  |  |
| `host_event_handlers` | Host Event Handlers | json |  | 8000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `properties` | Properties | json |  | 8000 |  |  |  |
| `require_explicit_event_mapping` | Require explicit event mapping | boolean |  | 40 |  |  | false |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_custom_content_root_elem` (UX Custom Content Extension)

Parent table: `sys_ux_page_element`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Applicability | string |  | 40 | yes |  | any |
| `applicable_page` | Applicable Page Registry | reference | `sys_ux_page_registry` | 32 |  |  |  |
| `placeholder` | Placeholder | reference | `sys_ux_content_placeholder_elem` | 32 | yes |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_ux_custom_content_root_elem` | 32 |  |  |  |

### `sys_ux_dependent_route` (UX App linked routes)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dependent_route` | Linked route | document_id |  | 32 | yes |  |  |
| `dependent_route_table` | Linked route table | table_list |  | 40 |  |  |  |
| `route` | Route | reference | `sys_ux_app_route` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_embeddable_log` (Embeddable Log)

Parent table: `none`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component_tag` | Component Tag | string |  | 240 | yes |  |  |
| `macroponent_sysid` | Macroponent SysId | string |  | 40 | yes |  |  |
| `session_id` | Session Id | string |  | 240 | yes |  | javascript:gs.getSessionID(); |
| `session_type` | Session Type | choice |  | 40 |  |  | embeddable |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `user` | User | reference | `sys_user` | 32 | yes |  | javascript:gs.getUserID() |

### `sys_ux_event` (UX Event)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `event_name` | Event Name | string |  | 255 | yes |  |  |
| `explicit_api_name` | Explicit API Name | string |  | 255 |  |  |  |
| `interfaces` | UX Interfaces | glide_list | `sys_ux_interface` | 1024 |  |  |  |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `props` | Properties | json |  | 8000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `schema_version` | Schema version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_experience_category` (Experience Category)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_extension_point` (UX Extension Point)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_shell` | App shell | reference | `sys_ux_macroponent` | 32 |  |  | 76a83a645b122010b913030a1d81c780 |
| `component` | Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `controller` | Controller | reference | `sys_ux_controller` | 32 |  |  |  |
| `controller_dependencies` | Controller Dependencies | json |  | 8000 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  |  |

### `sys_ux_interface` (UX Interface)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 273 |  | yes |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `from_type` | Schema Infered from Type | reference | `sys_ux_type` | 32 |  |  |  |
| `label` | Label | string |  | 255 | yes |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `schema` | JSON Schema | json |  | 8000 |  |  |  |
| `schema_version` | Schema version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_interoperable_route` (UX Cross-experience route)

Parent table: `sys_metadata`. Scope: `global`. Fields: 12.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `advanced` | Use scripted evaluation condition | boolean |  | 40 |  |  | false |
| `alias_route` | Alias route | string |  | 32 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `interoperable_condition` | Evaluation condition | string |  | 512 |  |  |  |
| `interoperable_name` | Name | string |  | 32 |  |  |  |
| `interoperable_order` | Evaluation order | integer |  | 40 |  |  | 0 |
| `interoperable_scripted_condition` | Script | script |  | 8000 |  |  |  |
| `screens` | Screens | glide_list | `sys_ux_screen` | 1024 |  |  |  |
| `source_route` | Source route | reference | `sys_ux_app_route` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `target_experience` | Target experience | reference | `sys_ux_app_config` | 32 | yes |  |  |

### `sys_ux_layout_bounds` (UX Layout Bounds)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `bounds` | Layout Bounds | json |  | 8000 |  |  |  |
| `macroponent` | Page Definition | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `macroponent_last_mod_count` | Macroponent Modification Count | integer |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_ux_lib_asset` (UX Asset)

Parent table: `sys_metadata`. Scope: `global`. Fields: 13.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `bundled_asset` | Is Bundled Asset | boolean |  | 40 |  |  |  |
| `category` | Category | string |  | 40 | yes |  | primary |
| `checksum` | Checksum | string |  | 256 |  |  |  |
| `config_option` | Config Option | string |  | 40 |  |  |  |
| `content` | Content | string |  | 8000 |  |  |  |
| `content_meta` | Content metadata | string |  | 8000 |  |  |  |
| `dependencies` | Dependencies | glide_list | `sys_ux_lib_asset` | 32000 |  |  |  |
| `device_type` | Device Type | choice |  | 40 |  |  |  |
| `es_module` | ES Module | boolean |  | 40 |  |  | false |
| `is_attachment` | Is Attachment | boolean |  | 40 |  |  |  |
| `mime_type` | MIME type | string |  | 127 |  |  | text/plain |
| `name` | Name | string |  | 400 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_component` (UX Component Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 13.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `default_children` | Default Available Child Slots | reference | `sys_ux_children` | 32 |  |  |  |
| `default_layout` | Default Layout | reference | `sys_ux_children_layout` | 32 |  |  |  |
| `deprecated` | Deprecated | boolean |  | 40 |  |  | false |
| `inner_components` | Inner Components | glide_list | `sys_ux_lib_component` | 8000 |  |  |  |
| `overrides` | Allow Overrides | choice |  | 40 |  |  |  |
| `required_sys_props` | Required system properties | string |  | 8000 |  |  |  |
| `required_translation_keys` | Required translated message keys | string |  | 8000 |  |  |  |
| `required_user_prefs` | Required user preferences | string |  | 8000 |  |  |  |
| `source_script` | Source script | reference | `sys_ux_lib_source_script` | 32 |  |  |  |
| `source_script_name` | Source script name | string |  | 255 |  |  |  |
| `suspend_on_view_change` | Suspend on view change | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `tag` | Tag | string |  | 255 | yes |  |  |

### `sys_ux_lib_component_action` (Component Action)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `name` | Action name | string |  | 255 | yes |  |  |
| `publisher` | Publisher | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_component_attr` (Component Attribute)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_component_endpoint` (UX Component Endpoint Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `endpoint_name` | Endpoint name | string |  | 80 | yes |  |  |
| `http_method` | Http Method | string |  | 40 |  |  | GET |
| `path` | Endpoint path | string |  | 2048 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Endpoint type | choice |  | 40 | yes |  |  |

### `sys_ux_lib_component_m2m_asset` (UX Component Assets)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `asset` | Asset | reference | `sys_ux_lib_asset` | 32 |  |  |  |
| `component` | Component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_component_prop` (Component Property)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `host` | Host | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `name` | Property name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_content_picker_slot` (UX Content Picker Slot)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `limit` | Limit | integer |  | 40 |  |  | 1 |
| `name` | Content Picker Slot | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_picker_slot_var` (Picker Slot Variable)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_ux_lib_content_picker_slot` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_presource` (UX Component Prefetched Resource)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `graphql_query` | GraphQL query | string |  | 8000 |  |  |  |
| `key` | Resource key | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_lib_source_script` (UX Source Code)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `config_option` | Config Option | string |  | 40 |  |  |  |
| `engine` | UXF engine version | integer |  | 40 | yes |  | 6 |
| `externals` | External libraries | string |  | 8000 |  |  |  |
| `inner_components` | Inner components | glide_list | `sys_ux_lib_component` | 8000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `script` | Script | script_plain |  | 8000 |  |  |  |
| `script_link` | Script link | url |  | 1024 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Source type | string |  | 40 | yes |  | script |

### `sys_ux_libuxf_endpoint` (Embeddables Endpoint)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `endpoint_name` | Endpoint name | string |  | 80 | yes |  |  |
| `http_method` | Http Method | string |  | 40 |  |  | GET |
| `path` | Endpoint path | string |  | 2048 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Endpoint type | choice |  | 40 | yes |  |  |

### `sys_ux_m2m_interoperable_route_applicability` (Cross-experience route applicability)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `audience` | Audience | reference | `sys_ux_applicability` | 32 |  |  |  |
| `interoperable_route` | Cross experience route | reference | `sys_ux_interoperable_route` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_macroponent` (UX Macroponent Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 34.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `associated_types` | Associated types | glide_list | `sys_ux_macroponent_type` | 1024 |  |  |  |
| `bundles` | Bundles | json |  | 8000 |  |  |  |
| `category` | Category | choice |  | 40 |  |  | component |
| `component_dependencies` | Component dependencies | glide_list | `sys_ux_lib_component` | 1024 |  |  |  |
| `composition` | Composition | json |  | 8000 |  |  |  |
| `da_relay_models` | Action relay models | glide_list | `sys_declarative_action_model_definition` | 1024 |  |  |  |
| `data` | Data | json |  | 8000 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `disable_auto_reflow` | Disable Auto Reflow | boolean |  | 40 |  |  | false |
| `dispatched_events` | Dispatched Events | glide_list | `sys_ux_event` | 4001 |  |  |  |
| `ext_controller_dep` | External Controller Dependencies | json |  | 8000 |  |  |  |
| `extends` | Extends | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `extension_point` | Extension Point | reference | `sys_ux_extension_point` | 32 |  |  |  |
| `form_factors` | Form Factors | json |  | 8000 |  |  | {} |
| `handled_events` | Handled Events | glide_list | `sys_ux_event` | 4001 |  |  |  |
| `interactions` | Interactions | json |  | 8000 |  |  |  |
| `interfaces` | Interfaces | glide_list | `sys_ux_interface` | 1024 |  |  |  |
| `internal_event_mappings` | Internal Event Mappings | json |  | 8000 |  |  |  |
| `keyboard_shortcuts` | Keyboard Shortcuts | json |  | 8000 |  |  | {} |
| `layout` | Layout model | json |  | 8000 |  |  |  |
| `macroponent_dependencies` | Macroponent dependencies | glide_list | `sys_ux_macroponent` | 1024 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `output_prop_mapping` | Output Prop Mapping | json |  | 8000 |  |  |  |
| `props` | Properties | json |  | 8000 |  |  |  |
| `required_sys_props` | Required System Properties | string |  | 8000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `root_component` | Root element definition | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `root_component_config` | Root element configuration | string |  | 8000 |  |  |  |
| `root_component_definition` | Root element metadata | string |  | 8000 |  |  |  |
| `schema_version` | Schema version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0') |
| `state_persistence_config` | State Persistence Config | json |  | 8000 |  |  |  |
| `state_properties` | State | json |  | 8000 |  |  |  |
| `style_config` | Style | json |  | 8000 |  |  | {} |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_macroponent_type` (UX Macroponent Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 273 |  |  |  |
| `label` | Label | string |  | 255 | yes |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_macroponent_variant` (UX Macroponent Variant)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `default_macroponent` | Default Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `device_type` | Device Type | choice |  | 40 |  |  | mobile |
| `name` | Name | string |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `variant_macroponent` | Variant Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |

### `sys_ux_managed_service_worker` (UX Managed Service Worker)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `asset` | Asset | reference | `sys_ux_lib_asset` | 32 |  |  |  |
| `content_meta` | Content metadata | string |  | 8000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  | 100 |
| `registered_scopes` | Registered Scopes | string |  | 4000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `universal` | Universal | boolean |  | 40 |  |  | false |

### `sys_ux_page` (UX App Shell UI)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `root_element` | Root element | reference | `sys_ux_page_element` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `title` | Title | string |  | 255 |  |  |  |

### `sys_ux_page_action` (UX Page Action Registry)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `name` | Action name | string |  | 255 | yes |  |  |
| `page` | Page | reference | `sys_ux_page` | 32 | yes |  |  |
| `publishers` | Publishers | glide_list | `sys_ux_page_element` | 1024 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_page_action_binding` (Action Binding)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action` | Action | reference | `sys_ux_page_action` | 32 | yes |  |  |
| `publisher` | Action source | reference | `sys_ux_page_element` | 32 |  |  |  |
| `subscriber` | Subscriber | reference | `sys_ux_page_element` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `target_prop` | Payload target | reference | `sys_ux_lib_component_prop` | 32 |  |  |  |

### `sys_ux_page_element` (UX Page Element)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `attrs` | Attributes | glide_var | `sys_ux_lib_component_attr` | 32 |  |  |  |
| `children` | Available Child Slots | reference | `sys_ux_children` | 32 |  |  |  |
| `component` | Component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `is_root` | Is a root element | boolean |  | 40 |  |  | false |
| `layout` | Layout | reference | `sys_ux_children_layout` | 32 |  |  |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `macroponent_config` | Macroponent Config | string |  | 8000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `page` | Page | reference | `sys_ux_page` | 32 |  |  |  |
| `parent` | Parent element | reference | `sys_ux_page_element` | 32 |  |  |  |
| `parent_slot` | Slot | reference | `sys_ux_children_slot` | 32 |  |  |  |
| `picker` | Picker | reference | `sys_ux_content_picker` | 32 |  |  | javascript:(new UxPageElementInvariants(current).pickerDefaultValue()) |
| `picker_condition` | Picker Condition | glide_var | `sys_ux_lib_picker_slot_var` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `tree_root` | Tree root | reference | `sys_ux_page_element` | 32 |  |  | javascript:(new UxPageElementInvariants(current).treeRootDefaultValue()) |

### `sys_ux_page_element_m2m_role` (UX Page Element Permissions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `element` | Element | reference | `sys_ux_page_element` | 32 |  |  |  |
| `group` | Group | reference | `sys_user_group` | 32 |  |  |  |
| `role` | Role | reference | `sys_user_role` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_page_property` (UX Page Property)

Parent table: `sys_metadata`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `choices` | Choices | string |  | 512 |  |  |  |
| `description` | Description | translated_text |  | 512 |  |  |  |
| `name` | Name | string |  | 100 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 1000 |
| `page` | Page | reference | `sys_ux_page_registry` | 32 | yes |  |  |
| `required_translations` | Required Translations | json_translations |  | 8000 |  | yes |  |
| `route` | Route | reference | `sys_ux_app_route` | 32 |  |  |  |
| `suffix` | Suffix | string |  | 100 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | global |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | string |  | 40 |  |  | string |
| `unique_name` | Unique name | string |  | 255 |  |  |  |
| `value` | Value | string |  | 8000 |  |  |  |

### `sys_ux_page_registry` (UX Application)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `admin_panel` | Admin panel | document_id |  | 32 |  |  |  |
| `admin_panel_table` | Admin panel table | table_list |  | 40 |  |  |  |
| `auth_routes` | Auth Routes | json |  | 8000 |  |  |  |
| `page` | Page | reference | `sys_ux_page` | 32 |  |  |  |
| `parent_app` | Parent App | reference | `sys_ux_app` | 32 |  |  |  |
| `path` | URL path | string |  | 255 | yes |  |  |
| `root_macroponent` | App Shell UI | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `title` | Title | translated_field |  | 255 |  |  |  |

### `sys_ux_registry_m2m_category` (UX Application Category M2M)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `experience_category` | Experience Category | reference | `sys_ux_experience_category` | 32 |  |  |  |
| `order` | Order | decimal |  | 15 |  |  |  |
| `page_registry` | UX Application | reference | `sys_ux_page_registry` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_route_permission` (UX Dashboard Route Permission)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `groups` | Groups | glide_list | `sys_user_group` | 1024 |  |  |  |
| `roles` | Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `route` | Route | reference | `sys_ux_app_route` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  | read |
| `users` | Users | glide_list | `sys_user` | 1024 |  |  |  |

### `sys_ux_screen` (UX Screen)

Parent table: `sys_metadata`. Scope: `global`. Fields: 19.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `app_config` | App Configuration | reference | `sys_ux_app_config` | 32 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `disable_auto_reflow` | Disable Auto Reflow | boolean |  | 40 |  |  | false |
| `disable_interoperable` | Restrict use across experiences | boolean |  | 40 |  |  |  |
| `event_mappings` | Event Mappings | json |  | 8000 |  |  |  |
| `macroponent` | Page Definition | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `macroponent_config` | Macroponent Configuration | json |  | 8000 |  |  |  |
| `name` | Screen Name | translated_field |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `parent_macroponent` | Parent Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `rollback_screen` | Rollback screen | reference | `sys_ux_screen` | 32 |  |  |  |
| `screen_condition` | Screen Condition | string |  | 512 |  |  |  |
| `screen_type` | Screen Collection | reference | `sys_ux_screen_type` | 32 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_screen` | 32 |  |  |  |

### `sys_ux_screen_attrs` (UX Screen Attributes)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `advanced_performance_settings` | Advanced performance settings | json |  | 4000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `screen` | Screen | reference | `sys_ux_screen` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_screen_condition` (UX Screen Condition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `conditions_params_mapping` | Parameter Mapping | json |  | 8000 |  |  |  |
| `is_result_memoizable` | Cache Result | boolean |  | 40 |  |  | true |
| `screen` | Screen | reference | `sys_ux_screen` | 32 |  |  |  |
| `screen_condition` | Screen Condition | string |  | 512 |  |  |  |
| `script` | Script | script |  | 8000 |  |  |  |
| `scripted_condition` | Scripted Condition | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_screen_type` (UX Screen Collection)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_screen_type_condition_script` (UX Screen Collection Condition Script)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `namespace_key` | Namespace Key | string |  | 8000 | yes |  |  |
| `object_keys` | Object Keys | string |  | 8000 | yes |  |  |
| `screen_type` | Screen Collection | reference | `sys_ux_screen_type` | 32 | yes |  |  |
| `script` | Script | script |  | 8000 | yes |  | /*  *  @param {params} params are limited to the required parameters of the rou |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_style` (UX Style)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `style` | Style | json |  | 8000 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_style` | 32 |  |  |  |
| `type` | Type | choice |  | 255 | yes |  | core |

### `sys_ux_template_type` (UX Template Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 273 |  |  |  |
| `base_macroponent` | Base Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `composition_restriction_type` | Composition Restriction Type | choice |  | 40 |  |  |  |
| `label` | Label | string |  | 255 | yes |  |  |
| `macroponent_type_restrictions` | Restricted Macroponent Types | glide_list | `sys_ux_macroponent_type` | 1024 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_theme` (UX Theme)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `parent` | Extends | reference | `sys_ux_theme` | 32 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_theme` | 32 |  |  |  |
| `theme` | Theme | json |  | 8000 |  |  |  |

### `sys_ux_theme_asset` (UX Theme Asset)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `category` | Category | string |  | 40 | yes |  | image |
| `name` | Name | string |  | 400 | yes |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_theme_asset` | 32 |  |  |  |

### `sys_ux_theme_customization` (Ux Theme Customization)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `customization` | Customization | json |  | 8000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_theme_customization` | 32 |  |  |  |
| `theme` | Theme | reference | `sys_ux_theme` | 32 | yes |  |  |

### `sys_ux_theme_m2m_asset` (UX Theme Assets)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `asset` | Asset | reference | `sys_ux_theme_asset` | 32 | yes |  |  |
| `properties` | Asset Properties | json |  | 8000 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Override | reference | `sys_ux_theme_m2m_asset` | 32 |  |  |  |
| `theme` | Theme | reference | `sys_ux_theme` | 32 | yes |  |  |

### `sys_ux_theme_property` (UX Theme Property)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `custom_property` | CSS custom property | string |  | 255 |  |  |  |
| `default_value` | Default value | string |  | 255 |  |  |  |
| `display_name` | Display name | string |  | 255 |  | yes |  |
| `inherits` | Inherits | reference | `sys_ux_theme_property` | 32 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `namespace` | Namespace | string |  | 255 |  |  |  |
| `schema` | Schema | reference | `sys_ux_theme_property_schema` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `variable` | SCSS variable | string |  | 255 |  |  |  |

### `sys_ux_theme_property_schema` (UX Theme Property Schema)

Parent table: `sys_metadata`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_type` (UX Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 273 |  | yes |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `label` | Label | string |  | 255 | yes |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `schema` | JSON Schema | json |  | 8000 |  |  |  |
| `schema_version` | Schema version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Process Automation Designer Core - Model (30 tables)


### `sys_pd_activity` (Activity)

Parent table: `sys_pd_derivative`. Scope: `global`. Fields: 12.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `lane` | Lane | reference | `sys_pd_lane` | 32 |  |  |  |
| `launch_agent_when_activity_start` | Launch Agent When Activity Start | boolean |  | 40 |  |  |  |
| `order` | Activity Order | integer |  | 40 | yes |  |  |
| `restart_rule` | Restart Rule | choice |  | 40 | yes |  | RUN_ONLY_ONCE |
| `start_rule` | Start Rule | reference | `sys_pd_activity_start_rule_definition` | 32 |  |  |  |
| `start_rule_name` | Start Rule Name | choice |  | 40 |  |  |  |
| `start_rule_vars` | Start Rule Variables | glide_var | `sys_pd_activity_start_rule_var` | 32 |  |  |  |
| `starts_after_activities` | Starts After Activities | glide_list | `sys_pd_activity` | 1024 |  |  |  |
| `starts_after_branches` | Starts After Branches | string |  | 4000 |  |  |  |
| `starts_after_lanes` | Starts After Lanes | glide_list | `sys_pd_lane` | 1024 |  |  |  |
| `swim_lane` | Swim Lane | reference | `sys_pd_swim_lane` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_activity_action_override` (Activity Action Override)

Parent table: `none`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_assignment` | Action Assignment | reference | `sys_declarative_action_assignment` | 32 | yes |  |  |
| `activity` | Activity | reference | `sys_pd_activity` | 32 | yes |  |  |
| `display_order` | Display Order | integer |  | 40 | yes |  |  |
| `label` | Action override label | translated_text |  | 40 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_activity_definition` (Activity Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 32.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `access` | Accessible From | string |  | 40 | yes |  | public |
| `active` | Active | boolean |  | 40 |  |  | true |
| `activity_type` | UI Layout | reference | `sys_pd_activity_type` | 32 |  |  |  |
| `additional_functionality` | Additional Functionality | choice |  | 40 |  |  |  |
| `ai_agent_execution_mode` | Autonomous support | radio |  | 40 |  |  | off |
| `ai_agent_field_display_preferences` | AI Agent Field Display Preferences | string |  | 4000 |  |  | enable_ai_agent=all;ai_agent_objective=all;ai_agent_run_as=all;ai_agent_executio |
| `ai_agent_obj_additional_detail` | AI agent autonomous instructions | string |  | 8000 |  |  |  |
| `ai_agent_objective` | AI agent instructions | string |  | 8000 |  |  |  |
| `ai_agent_run_as` | Run as | radio |  | 40 |  |  | playbook_user |
| `ai_agent_run_with_roles` | AI Agent run with roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `ai_agent_supported_actions` | Supported actions | glide_list |  | 1024 |  |  |  |
| `ai_agent_user` | User | string |  | 240 |  |  |  |
| `badge` | Badge | user_image |  | 40 |  |  |  |
| `category` | Category | reference | `sys_hub_category` | 32 |  |  |  |
| `conversational_agents` | Additional AI agents | glide_list |  | 1024 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `enable_ai_agent` | AI agent support | radio |  | 40 |  |  | off |
| `experience_display_preferences` | Experience Display Preferences | string |  | 4000 |  |  |  |
| `input_display_preferences` | Input Display Preferences | string |  | 4000 |  |  |  |
| `inputs` | Inputs | glide_var |  | 32 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `outputs` | Outputs | glide_var |  | 32 |  |  |  |
| `public_access` | Allow activity in a Playbook with Public Access | boolean |  | 40 |  |  | false |
| `required_roles` | Required Roles | glide_list | `sys_user_role` | 5000 |  |  |  |
| `source` | Flow or Action | document_id |  | 32 | yes |  |  |
| `source_type` | Type | short_table_name |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `system_level` | System level | boolean |  | 40 |  | yes | false |
| `table` | Table | table_name |  | 80 |  |  | global |
| `type_vals` | Type Values | glide_var | `sys_pd_activity_type_prop` | 32 |  |  |  |
| `wait_for_completion` | Wait | boolean |  | 40 |  |  | true |

### `sys_pd_activity_m2m_app_object` (Diagram View App Objects)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `activity` | Activity | reference | `sys_pd_activity` | 32 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `target_record` | Target record | document_id |  | 32 |  |  |  |
| `target_table` | Target table | table_name |  | 80 |  |  |  |

### `sys_pd_activity_override` (Activity Variant Override)

Parent table: `none`. Scope: `global`. Fields: 15.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `order` | Display Order Override | integer |  | 40 |  |  |  |
| `override_parent` | Override Parent | reference | `sys_pd_activity` | 32 | yes |  |  |
| `start_rule` | Start Rule Override | reference | `sys_pd_activity_start_rule_definition` | 32 |  |  |  |
| `start_rule_name` | Start Rule Name | choice |  | 40 |  |  |  |
| `start_rule_vars` | Start Rule Variables | glide_var | `sys_pd_activity_start_rule_var` | 32 |  |  |  |
| `starts_after_activities` | Starts After Activities | glide_list | `sys_pd_activity` | 1024 |  |  |  |
| `starts_after_branches` | Starts After Branches | string |  | 4000 |  |  |  |
| `starts_after_lanes` | Starts After Lanes | glide_list | `sys_pd_lane` | 1024 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `variant` | Variant | reference | `sys_pd_process_variant` | 32 | yes |  |  |

### `sys_pd_activity_start_rule_definition` (Activity Start Rule Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `name` | Name | string |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_activity_start_rule_var` (Activity Start Rule Variable)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_activity_start_rule_definition` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_asset_configuration` (Asset Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 13.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `description_field_name` | Description field name | field_name |  | 80 | yes |  |  |
| `filter_condition` | Filter Conditions | conditions |  | 4000 |  |  |  |
| `generic_activity_definition_launcher` | Generic activity definition launcher | reference | `sys_pd_activity_definition` | 32 |  |  |  |
| `has_system_level_data` | Has System Level Data | boolean |  | 40 |  |  | false |
| `label_field_name` | Label field name | field_name |  | 80 | yes |  |  |
| `name` | Name | string |  | 240 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `search_filter` | Search Filter | reference | `sys_search_filter` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `system_level_field_name` | System level field name | field_name |  | 80 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |

### `sys_pd_derivative` (Derivative)

Parent table: `none`. Scope: `global`. Fields: 28.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `activity_definition` | Activity definition | reference | `sys_pd_activity_definition` | 32 | yes |  |  |
| `ai_agent_execution_mode` | Autonomous support | radio |  | 40 |  |  | off |
| `ai_agent_obj_additional_detail` | AI agent autonomous instructions | string |  | 8000 | yes |  |  |
| `ai_agent_objective` | AI agent instructions | string |  | 8000 | yes |  |  |
| `ai_agent_run_as` | Run as | radio |  | 40 |  |  | playbook_user |
| `ai_agent_run_with_roles` | AI Agent run with roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `ai_agent_supported_actions` | Supported actions | glide_list |  | 1024 |  |  |  |
| `ai_agent_user` | User | string |  | 240 |  |  |  |
| `condition_to_run` | Condition to run | conditions |  | 10000 |  |  |  |
| `conversational_agents` | Additional AI agents | glide_list |  | 1024 |  |  |  |
| `derivative_order` | Derivative Order | integer |  | 40 | yes |  |  |
| `derivative_parent` | Derivatives Parent | reference | `sys_pd_activity` | 32 |  |  |  |
| `description` | Description | string |  | 1000 |  |  |  |
| `enable_ai_agent` | AI agent support | boolean |  | 40 |  |  |  |
| `inputs` | Inputs | glide_var |  | 32 |  |  |  |
| `label` | Label | string |  | 240 | yes |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `outputs` | Outputs | glide_var |  | 32 |  |  |  |
| `process_definition` | Process definition | reference | `sys_pd_process_definition` | 32 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `type_vals` | Type Values | glide_var | `sys_pd_activity_type_prop` | 32 |  |  |  |
| `variant` | Variant | reference | `sys_pd_process_variant` | 32 |  |  |  |

### `sys_pd_execution_history` (Playbook Execution History)

Parent table: `none`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `parent_record` | Parent Record | document_id |  | 32 | yes | yes |  |
| `pd_context` | Process Context | reference | `sys_pd_context` | 32 |  | yes |  |
| `pd_definition` | Process Definition | reference | `sys_pd_process_definition` | 32 |  | yes |  |
| `pd_snapshot` | Process Snapshot | reference | `sys_pd_snapshot` | 32 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_lane` (Lane)

Parent table: `none`. Scope: `global`. Fields: 23.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `condition_to_run` | Condition to run | conditions |  | 10000 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `label` | Label | string |  | 240 | yes |  |  |
| `lane_condition` | Lane condition | conditions |  | 1000 |  |  |  |
| `name` | Name | string |  | 240 | yes | yes |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `permission` | Permission | json |  | 8000 |  | yes | javascript:PDUtils.getDefaultLanePermission(); |
| `process_definition` | Process definition | reference | `sys_pd_process_definition` | 32 |  |  |  |
| `restart_rule` | Restart Rule | choice |  | 40 | yes |  | RUN_ONLY_ONCE |
| `start_rule` | Start Rule | reference | `sys_pd_lane_start_rule_definition` | 32 |  |  |  |
| `start_rule_name` | Start Rule Name | choice |  | 40 |  |  |  |
| `start_rule_vars` | Start Rule Variables | glide_var | `sys_pd_lane_start_rule_var` | 32 |  |  |  |
| `starts_after_activities` | Starts After Activities | glide_list | `sys_pd_activity` | 1024 |  |  |  |
| `starts_after_branches` | Starts After Branches | string |  | 4000 |  |  |  |
| `starts_after_lanes` | Starts After Lanes | glide_list | `sys_pd_lane` | 1024 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `visible_rule` | Visible Rule | glide_list | `user_criteria` | 1024 |  |  |  |

### `sys_pd_lane_start_rule_definition` (Lane Start Rule Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `name` | Name | string |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_lane_start_rule_var` (Lane Start Rule Variable)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_lane_start_rule_definition` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_panel_override` (Panel Override)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `activity_definition` | Activity Definition | reference | `sys_pd_activity_definition` | 32 |  |  |  |
| `additional_functionality` | Additional Functionality | choice |  | 40 |  |  |  |
| `item_type` | Item Type | choice |  | 40 | yes |  |  |
| `name` | Name | translated_text |  | 240 |  |  |  |
| `process_type` | Playbook type | reference | `sys_pd_process_type` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `ui_component` | UI Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |

### `sys_pd_process_definition` (Process Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 37.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `access` | Accessible from | string |  | 40 |  |  | public |
| `active` | Active | boolean |  | 40 |  |  | true |
| `allow_as_nested` | Allow this playbook to be nested | boolean |  | 40 |  |  | false |
| `copied_from` | Copied from Id | GUID |  | 32 |  | yes |  |
| `copied_from_label` | Copied from Label | string |  | 240 |  | yes |  |
| `data_retention_period_override` | Data retention period | choice |  | 40 |  |  | 6_week |
| `description` | Description | string |  | 1000 |  |  |  |
| `designer_state` | Designer State | json |  | 8000 |  | yes |  |
| `engine_major_version` | Run on Engine Version | integer |  | 40 |  |  |  |
| `evaluate_variant_children_after` | Evaluate Variants After Activity | reference | `sys_pd_activity` | 32 |  |  |  |
| `execution_type` | Execution type | choice |  | 40 |  |  | record_driven |
| `label` | Label | string |  | 240 | yes |  |  |
| `launcher_description` | On-demand Launcher Description | translated_html |  | 4000 |  |  |  |
| `launcher_inputs` | On-demand Launcher Input Variables | glide_var | `sys_pd_process_input` | 32 |  |  |  |
| `launcher_record_form_view` | On-demand Launcher Create Record Form View | reference | `sys_ui_view` | 32 |  |  |  |
| `launcher_show_record_form` | On-demand Launcher Show Create Record Form | boolean |  | 40 |  |  | false |
| `launcher_template_fields` | Launcher template fields | template_value |  | 65000 |  |  |  |
| `launcher_title` | On-demand Launcher Title | translated_text |  | 80 |  |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `now_assist_kb` | Now Assist KB | reference | `kb_knowledge` | 32 |  | yes |  |
| `now_assist_prompt` | Now Assist Prompt | string |  | 13000 |  | yes |  |
| `permission` | Permission | json |  | 8000 |  | yes | javascript:PDUtils.getDefaultPermission(); |
| `process_type` | Playbook type | reference | `sys_pd_process_type` | 32 |  |  | 52c6d3eeff1be2102c2fffffffffff44 |
| `public_access` | Allow this playbook to be publicly accessible and embedded on public pages | boolean |  | 40 |  |  | false |
| `restartable` | Restartable | choice |  | 40 |  |  | RESTARTABLE_FALSE |
| `run_on_pad_engine` | Force PAD engine execution | boolean |  | 40 |  |  | false |
| `run_strategy` | Run Strategy | choice |  | 40 |  |  | run_once |
| `run_strategy_on_process_definition` | Run Strategy On Process Definition | boolean |  | 40 |  |  |  |
| `schema_version` | Schema Version | integer |  | 40 |  |  |  |
| `snapshot` | Snapshot | reference | `sys_pd_snapshot` | 32 |  |  |  |
| `start_non_blocking` | Start Playbook Asynchronous | boolean |  | 40 |  |  |  |
| `status` | Status | choice |  | 40 |  | yes | draft |
| `summary` | Summary | string |  | 10000 |  |  |  |
| `sync_state` | Sync state | choice |  | 40 |  | yes | COMPLETE |
| `synced_on` | Synced on | glide_date_time |  | 40 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `view_type` | View Type | choice |  | 40 |  |  | DIAGRAM |

### `sys_pd_process_input` (Playbook Inputs)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_process_output` (Playbook Outputs)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_process_type` (Playbook Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `activity_picker_override` | Activity picker override | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `data_retention_period` | Default data retention period (used when creating Playbooks) | choice |  | 40 |  |  | 6_week |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `enable_activate` | Activation | boolean |  | 40 |  |  | true |
| `enable_all_activities` | Allow All Activities | boolean |  | 40 |  |  | true |
| `enable_canvas_view` | Canvas view | choice |  | 40 |  |  | all |
| `enable_decisions` | Decisions | boolean |  | 40 |  |  | true |
| `enable_duplicate` | Duplication | boolean |  | 40 |  |  | true |
| `enable_optional_activities` | Optional activities | boolean |  | 40 |  |  | true |
| `enable_public_access` | Allow Public Access | boolean |  | 40 |  |  | false |
| `enable_stages` | Stages | boolean |  | 40 |  |  | true |
| `enable_test_button` | Test button | boolean |  | 40 |  |  | true |
| `enable_variants` | Variants | boolean |  | 40 |  |  | true |
| `name` | Name | translated_text |  | 240 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `trigger_setup` | Trigger Setup | boolean |  | 40 |  |  | true |

### `sys_pd_process_type_activity_definition_map` (Playbook Type Activity Definitions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `activity_definition` | Activity Definition | reference | `sys_pd_activity_definition` | 32 | yes |  |  |
| `category` | Category | reference | `sys_hub_category` | 32 |  |  |  |
| `process_type` | Playbook Type | reference | `sys_pd_process_type` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_process_variant` (Process Variant)

Parent table: `none`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `color` | Color | string |  | 30 | yes |  |  |
| `condition` | Condition | conditions |  | 10000 |  |  |  |
| `designer_state` | Designer State | json |  | 8000 |  | yes |  |
| `favorite` | Favorite | boolean |  | 40 |  |  | false |
| `label` | Label | translated_text |  | 400 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `parent_variant` | Parent Variant | reference | `sys_pd_process_variant` | 32 |  |  |  |
| `process_definition` | Process Definition | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_snapshot_input` (Playbook Snapshot Inputs)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_snapshot` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_snapshot_output` (Playbook Snapshot Outputs)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_snapshot` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_swim_lane` (Process Definition Swim Lane)

Parent table: `none`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `image` | Image | reference | `sys_pd_swim_lane_image` | 32 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `process_definition` | Process Definition | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_swim_lane_image` (Process Definition Swim Lane Images)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `image` | Image | reference | `db_image` | 32 |  |  |  |
| `label` | Label | translated_text |  | 240 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_timer_attributes` (Timer attributes)

Parent table: `none`. Scope: `global`. Fields: 17.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `duration_type` | Duration type | choice |  | 40 |  |  | explicit_duration |
| `percentage_timer_input_datetime` | Percentage complete date | glide_date_time |  | 40 |  |  |  |
| `process_definition` | Process definition | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `source` | Lane or Activity | document_id |  | 32 | yes |  |  |
| `source_type` | Type | short_table_name |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `timer_duration` | Timer duration | glide_duration |  | 40 |  |  |  |
| `timer_percentage` | Percentage complete input | integer |  | 40 |  |  |  |
| `timer_relative_duration_datetime` | Timer relative date | glide_date_time |  | 40 |  |  |  |
| `timer_relative_duration_operator` | Timer relative duration operator | choice |  | 40 |  |  |  |
| `timer_schedule` | Timer schedule | reference | `cmn_schedule` | 32 |  |  |  |

### `sys_pd_trigger_definition` (Trigger Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `short_description` | Short Description | translated_text |  | 100 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `trigger_inputs` | Input Variables | glide_var | `sys_pd_trigger_input` | 32 |  |  |  |
| `trigger_type` | Trigger Type | reference | `sys_pd_trigger_type` | 32 | yes |  |  |

### `sys_pd_trigger_input` (Trigger Connector)

Parent table: `var_dictionary`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `internal_link` | Internal link | reference | `sys_pd_trigger_input` | 32 |  |  |  |
| `model` | Model | reference | `sys_pd_trigger_type` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_trigger_instance` (Trigger Instance)

Parent table: `none`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `label` | Label | translated_text |  | 240 |  |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `playbook_inputs` | Playbook Input Variables | glide_var | `sys_pd_process_input` | 32 |  |  |  |
| `process_definition` | Process Definition | reference | `sys_pd_process_definition` | 32 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_scope` | Application | reference | `sys_scope` | 32 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `trigger_definition` | Trigger Template | reference | `sys_pd_trigger_definition` | 32 |  |  |  |
| `trigger_inputs` | Input Variables | glide_var | `sys_pd_trigger_input` | 32 |  |  |  |
| `trigger_type` | Process Trigger Type | reference | `sys_pd_trigger_type` | 32 | yes | yes |  |

### `sys_pd_trigger_license` (Licensed Trigger Tables for Process Automation Definitions)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `plugin_id` | Allowed Plugin | string |  | 255 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_scope` | Allowed Scope | reference | `sys_scope` | 32 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `table_name` | Allowed Table | table_name |  | 80 | yes |  |  |

### `sys_pd_trigger_type` (Trigger Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `label` | Label | translated_text |  | 240 | yes |  |  |
| `name` | Name | string |  | 240 |  | yes |  |
| `order` | Order | integer |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Entity View Action Mapper (EVAM) (11 tables)


### `sys_ux_composite_data` (EVAM Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `base_filter_label` | Base Filter Label | translated_field |  | 100 | yes |  | Default |
| `name` | Name | string |  | 100 | yes |  |  |
| `query_parameters` | Query Parameters | string |  | 8000 |  |  |  |
| `required_roles` | Required Roles | user_roles |  | 255 |  |  |  |
| `sort_order` | Sort Order | choice |  | 40 |  |  | descend |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_composite_data_filter` (EVAM Data Filter)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `dataset` | EVAM Definition | reference | `sys_ux_composite_data` | 32 | yes |  |  |
| `label` | Label | translated_field |  | 100 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_composite_data_m2m_datasource` (EVAM Datasource M2M)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dataset` | EVAM Definition | reference | `sys_ux_composite_data` | 32 |  |  |  |
| `datasource` | Datasource | reference | `sys_ux_composite_datasource` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_composite_data_m2m_predicate_bundle` (EVAM View Config Bundle M2M)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dataset` | EVAM Definition | reference | `sys_ux_composite_data` | 32 |  |  |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `predicate_bundle` | View Config Bundle | reference | `sys_ux_composite_data_template_predicate_bundle` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_composite_data_template` (View Template)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `name` | Name | string |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `template` | Template | json |  | 8000 |  |  |  |

### `sys_ux_composite_data_template_predicate` (EVAM View Config)

Parent table: `sys_metadata`. Scope: `global`. Fields: 12.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `condition` | Condition | conditions |  | 4000 |  |  |  |
| `custom_condition` | Custom Condition | string |  | 500 |  |  |  |
| `custom_field_list` | Custom Fields | string |  | 1000 |  |  |  |
| `field_list` | Table Fields | field_list |  | 4000 |  |  |  |
| `name` | Name | string |  | 100 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `predicate_bundle` | View Config Bundle | reference | `sys_ux_composite_data_template_predicate_bundle` | 32 |  |  |  |
| `required_roles` | Required Roles | user_roles |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `ux_template` | View Template | reference | `sys_ux_composite_data_template` | 32 |  |  |  |

### `sys_ux_composite_data_template_predicate_bundle` (EVAM View Config Bundle)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `name` | Name | string |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_composite_datasource` (EVAM Datasource)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `condition` | Condition | conditions |  | 4000 |  |  |  |
| `encoded_query_script` | Encoded Query Script | script |  | 16000 |  |  |  |
| `name` | Name | string |  | 100 | yes |  |  |
| `sort_by` | Interleave Field | field_name |  | 80 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |

### `sys_ux_composite_datasource_filter` (EVAM Data Source Filter)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `base_condition` | Base Condition | string |  | 40 |  | yes |  |
| `condition` | Filter Condition | conditions |  | 1000 |  |  |  |
| `datasource` | Data Source | reference | `sys_ux_composite_datasource` | 32 | yes |  |  |
| `datasource_table` | Table | string |  | 40 | yes | yes |  |
| `filter` | Data Filter | reference | `sys_ux_composite_data_filter` | 32 | yes |  |  |
| `name` | Name | string |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_predicate_m2m_action_assignment` (EVAM View Config Action Assignment M2M)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `declarative_action_assignment` | Declarative Action | reference | `sys_declarative_action_assignment` | 32 |  |  |  |
| `predicate` | View Configuration | reference | `sys_ux_composite_data_template_predicate` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_query_variable` (Composite Dataset)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `default_value` | Default Value | string |  | 40 |  |  |  |
| `name` | Name | string |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## UX Data Broker (10 tables)


### `sys_ux_data_broker` (Data Broker)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 273 |  | yes |  |
| `batch_exclude` | Batch Exclude | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 100 | yes |  |  |
| `private` | Private | boolean |  | 40 |  |  | false |
| `props` | Properties | string |  | 8000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `schema_version` | Schema version | string |  | 40 | yes | yes | javascript:gs.getProperty('com.glide.uxf.schema.version', '1.0.0') |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_composite` (Composite Data Broker)

Parent table: `sys_ux_data_broker`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `data_drivers` | Data drivers | string |  | 8000 |  |  |  |
| `operations` | Operations | string |  | 8000 |  |  |  |
| `output_properties` | Output properties | string |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_graphql` (GraphQL Data Broker)

Parent table: `sys_ux_data_broker_simple`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `query` | Query | string |  | 8000 |  |  |  |
| `script` | Script | script |  | 8000 |  |  | (function buildQuery(query, inputs) {          var qb = new GraphQLQueryBuilder |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | string |  | 40 |  |  | query |
| `use_record_domain` | Use Record Domain | boolean |  | 40 |  |  | false |

### `sys_ux_data_broker_proxy` (Proxied Data Broker)

Parent table: `sys_ux_data_broker`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `operations` | Operations | string |  | 8000 |  |  |  |
| `restricted_to_single_instance` | Restricted to single instance | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_rest` (REST Data Broker)

Parent table: `sys_ux_data_broker_simple`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_url` | API | string |  | 4000 |  |  |  |
| `http_method` | Http Method | string |  | 40 |  |  | GET |
| `parameters` | Parameters | string |  | 8000 |  |  |  |
| `request_body` | Request Body | string |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_rest_external` (External REST Data Broker)

Parent table: `sys_ux_data_broker_simple`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `endpoint` | Endpoint | string |  | 4000 |  |  |  |
| `http_method` | Http Method | string |  | 40 |  |  | GET |
| `parameters` | Parameters | string |  | 8000 |  |  |  |
| `request_body` | Request Body | string |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_scriptlet` (Data Broker Scriptlet)

Parent table: `sys_ux_data_broker_simple`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `script` | Script | script |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_simple` (Simple Data Broker)

Parent table: `sys_ux_data_broker`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `mutates_server_data` | Mutates server data | boolean |  | 40 |  |  |  |
| `output_schema` | Output schema | string |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_data_broker_transform` (Data Broker Server Script)

Parent table: `sys_ux_data_broker_simple`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `acl_failure_result` | ACL Failure Result | json |  | 8000 |  |  |  |
| `script` | Script | script |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_macroponent_data_element_attribute` (Macroponent Data Element Attribute)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `apply_to_macroponent` | Apply to Macroponent | boolean |  | 40 |  |  | false |
| `data_element_id` | Data Element Id | string |  | 40 |  |  |  |
| `exclude_from_early_evaluation` | Exclude from Early Evaluation | boolean |  | 40 |  |  | false |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `priority` | Priority | integer |  | 40 |  |  | 100 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## @devsnc/uibtk-api (9 tables)


### `sys_uib_bundle_extension` (Bundle Extension)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `bundle` | Bundle | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `description` | Description | translated_text |  | 255 | yes |  |  |
| `modifications` | Modifications | json |  | 4000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_hook` (UI Builder Hook)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `context_table_document_id` | Context table document id | GUID |  | 32 | yes |  |  |
| `context_table_name` | Context table name | table_name |  | 80 | yes |  |  |
| `hook_payload` | Hook payload | json |  | 4000 | yes |  |  |
| `hook_type` | Hook type | choice |  | 255 |  |  | NOW_ALERT#DUPLICATE_BANNER |
| `order` | Order | integer |  | 40 | yes |  | 100 |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_search_facet` (UI Builder Search Facet)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 255 | yes |  |  |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  | 100 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_search_facet_item` (UI Builder Search Facet Item)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api_name` | API Name | string |  | 255 | yes |  |  |
| `canonical_api_name` | Canonical API Name | string |  | 255 | yes | yes |  |
| `description` | Description | translated_text |  | 255 |  |  |  |
| `label` | Label | translated_field |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  | 1000 |
| `search_facet` | Search Facet | reference | `sys_uib_search_facet` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uib_search_facet_item_m2m_element` (UI Builder Search Facet Item Elements)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `element_table` | Element Table | table_name |  | 80 |  |  |  |
| `search_facet_item` | Search Facet Item | reference | `sys_uib_search_facet_item` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `target_id` | Target id | document_id |  | 32 |  |  |  |

### `sys_ux_diagnostic_rule` (UX Diagnostic Rules)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `builder_context` | Builder Context | glide_list |  | 1024 | yes |  |  |
| `category` | Category | choice |  | 40 | yes |  |  |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `notification_text` | Notification Text | translated_text |  | 1000 |  |  |  |
| `order` | Order | integer |  | 40 | yes |  | 1000 |
| `severity` | Severity | choice |  | 40 | yes |  | warning |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `test_script` | Test script | script |  | 8000 |  |  |  |

### `sys_ux_diagnostic_rule_dismiss` (UX Diagnostic Rule Dismiss)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dismiss_targets` | Dismiss targets | json |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table_name` | Table | table_name |  | 80 | yes |  |  |
| `target_id` | Record | document_id |  | 32 | yes |  |  |

### `sys_ux_diagnostic_rule_m2m_document` (UX Diagnostic Rule Subscription)

Parent table: `sys_metadata`. Scope: `sn_uibtk_api`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `diagnostic_rule` | Diagnostic Rule | reference | `sys_ux_diagnostic_rule` | 32 | yes |  |  |
| `subscribed_id` | Subscribed Table ID | document_id |  | 32 |  |  |  |
| `subscribed_table` | Subscribed Table | table_name |  | 80 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_macroponent_rule` (UX Macroponent Rules)

Parent table: `sys_ux_diagnostic_rule`. Scope: `sn_uibtk_api`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `run_once` | Run once | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `target_id` | Target id | document_id |  | 32 |  |  |  |
| `target_table` | Target table | table_name |  | 80 |  |  |  |
| `target_type` | Target type | choice |  | 40 |  |  |  |
| `tests` | Tests | json |  | 8000 |  |  |  |

## Declarative Actions (9 tables)


### `sys_declarative_action_assignment` (Action Assignment)

Parent table: `sys_metadata`. Scope: `global`. Fields: 64.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action` | Action | reference | `sys_declarative_action_definition` | 32 |  |  |  |
| `action_attributes` | Component Attributes | simple_name_values |  | 4000 |  |  |  |
| `action_name` | Action name | string |  | 40 |  |  |  |
| `action_payload` | Action Payload | string |  | 65535 |  |  |  |
| `action_type` | Decorator applies to | choice |  | 40 |  |  | type |
| `active` | Active | boolean |  | 40 |  |  | true |
| `animate_icon` | Animate icon | boolean |  | 40 |  |  | false |
| `button_position` | Button Position | choice |  | 40 |  |  | right |
| `button_type` | Button type | choice |  | 40 |  |  | primary |
| `client_action` | Specify client action | reference | `sys_declarative_action_payload_definition` | 32 | yes |  |  |
| `client_conditions` | Client Conditions | simple_name_values |  | 4000 |  |  |  |
| `client_conditions_on_fields` | Client Conditions on Fields | glide_list | `sys_declarative_action_model_field` | 1024 |  |  |  |
| `client_script` | Client Script | script_plain |  | 8000 |  |  | function onClick() { } |
| `confirmation_message` | Confirmation Message | translated_text |  | 4000 |  |  |  |
| `confirmation_required` | Confirmation Required | boolean |  | 40 |  |  | false |
| `create_access` | Requires create access | boolean |  | 40 |  |  |  |
| `declarative_action_render_mode` | Render Mode | reference | `sys_declarative_action_render_mode` | 32 |  |  |  |
| `declarative_action_type` | Implemented as | choice |  | 40 |  |  | server_script |
| `delete_access` | Requires delete access | boolean |  | 40 |  |  |  |
| `dependency` | Dependency | string |  | 255 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `design_icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `dynamic_record_condition` | Dynamic Record Conditions | conditions |  | 4000 |  |  |  |
| `dynamic_script_condition` | Dynamic Script Condition | condition_string |  | 254 |  |  |  |
| `enable_dynamic_evaluation` | Enable Dynamic Evaluation | boolean |  | 40 |  |  | false |
| `enable_for_all_experiences` | Enable for all Configurable Experiences | boolean |  | 40 |  |  | false |
| `enabled` | Enabled | boolean |  | 40 |  |  | true |
| `experience_restricted` | Experience Restricted | boolean |  | 40 |  |  | false |
| `field_name` | Field Name | field_name |  | 80 |  |  |  |
| `field_type` | Field type | choice |  | 40 |  |  | glide_date |
| `form_fields_required` | Form Fields Required | boolean |  | 40 |  |  | false |
| `form_position` | Form position | string |  | 40 |  |  |  |
| `group` | Group | reference | `sys_declarative_action_group` | 32 |  |  |  |
| `group_by` | Group By | boolean |  | 40 |  |  | false |
| `icon` | Icon | string |  | 40 |  |  |  |
| `interaction` | UI interaction | reference | `sys_ui_interaction` | 32 | yes |  |  |
| `interaction_input_map` | Input Map | json |  | 8000 |  |  |  |
| `label` | Action label | translated_text |  | 40 | yes |  |  |
| `model` | Action Model | reference | `sys_declarative_action_model_definition` | 32 | yes |  |  |
| `model_conditions` | Client Conditions | conditions |  | 8000 |  |  |  |
| `model_field_required` | Model Fields required | glide_list | `sys_declarative_action_model_field` | 1024 |  |  |  |
| `order` | Order | order_index |  | 40 |  |  | 0 |
| `payload_map` | Payload Map | template_value |  | 8000 |  |  |  |
| `read_access` | Requires read access | boolean |  | 40 |  |  |  |
| `record_conditions` | Record Conditions | conditions |  | 1000 |  |  |  |
| `record_selection_required` | Record Selection Required | boolean |  | 40 |  |  |  |
| `required_roles` | Required Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `required_user_role_names` | Required user role names | user_roles |  | 255 |  |  |  |
| `requires_value` | Requires Value | boolean |  | 40 |  |  | false |
| `script_condition` | Script Condition | condition_string |  | 254 |  |  |  |
| `scripted_client_condition` | Scripted Client Condition | condition_string |  | 254 |  |  |  |
| `server_script` | Server Script | script |  | 8000 |  |  |  |
| `specificity` | Specificity | integer |  | 40 |  | yes |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_declarative_action_assignment` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  | global |
| `tooltip` | Tooltip | translated_text |  | 255 |  |  |  |
| `ui_component` | Specify UI component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `view` | View | reference | `sys_ui_view` | 32 |  |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 |  |  |  |
| `write_access` | Requires write access | boolean |  | 40 |  |  |  |

### `sys_declarative_action_definition` (Action Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_component` | Action Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `action_component_tag` | Action Component Tag | string |  | 255 | yes | yes |  |
| `action_type` | Action Type | choice |  | 40 |  |  | action_component |
| `applicable_to` | Applicable To | glide_list | `sys_declarative_action_model_definition` | 1024 | yes |  |  |
| `confirmation_message` | Confirmation Message | translated_text |  | 4000 |  |  |  |
| `confirmation_required` | Confirmation Required | boolean |  | 40 |  |  | false |
| `description` | Description | string |  | 4000 |  |  |  |
| `dispatch_action` | Action Dispatch | string |  | 40 |  |  |  |
| `name` | Action Name | string |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 |  |  |  |

### `sys_declarative_action_group` (Declarative Action Group)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `group` | Group | string |  | 40 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_declarative_action_model_definition` (Action Model Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model_field_table` | Model field table | string |  | 250 |  | yes |  |
| `name` | Name | string |  | 40 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_declarative_action_model_field` (Action Model Field)

Parent table: `var_dictionary`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `field_label` | Field Label | string |  | 40 |  |  |  |
| `model` | Model | reference | `sys_declarative_action_model_definition` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_declarative_action_payload_definition` (Action Payload Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_key` | Key | string |  | 100 | yes |  |  |
| `applicable_to` | Applicable To | glide_list | `sys_declarative_action_model_definition` | 1024 | yes |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `label` | Label | string |  | 100 |  |  |  |
| `payload_field_table` | Payload field table | string |  | 250 |  | yes |  |
| `payload_template` | Payload | json |  | 4000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_declarative_action_payload_field` (Action Payload Field)

Parent table: `var_dictionary`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `configurable` | Configurable | boolean |  | 40 |  |  | true |
| `model` | Model | reference | `sys_declarative_action_payload_definition` | 32 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_declarative_action_payload_mapping` (Action Payload Mapping)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_payload_definition` | Action Payload Definition | reference | `sys_declarative_action_payload_definition` | 32 | yes | yes |  |
| `label` | Label | string |  | 100 |  |  |  |
| `model` | Model | reference | `sys_declarative_action_model_definition` | 32 | yes | yes |  |
| `payload_map` | Map | template_value |  | 8000 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_declarative_action_render_mode` (Declarative Action Render Mode)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `applicable_to` | Applicable To | glide_list | `sys_declarative_action_model_definition` | 1024 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `label` | Label | translated_text |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## UX Actions (9 tables)


### `sys_ux_action_config` (UX Actions Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_applicability_m2m_layout` (Layout Applicability)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_layout` | Layout | reference | `sys_ux_form_action_layout` | 32 |  |  |  |
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_form_action` (UX Form Actions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_type` | Action Type | choice |  | 40 |  |  | ui_action |
| `active` | Active | boolean |  | 40 |  |  | true |
| `declarative_action` | Declarative Action | reference | `sys_declarative_action_assignment` | 32 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | translated_text |  | 255 | yes |  |  |
| `specificity` | Specificity | integer |  | 40 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  | global |
| `ui_action` | UI Action | reference | `sys_ui_action` | 32 |  |  |  |

### `sys_ux_form_action_layout` (UX Form Actions Layout)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_config` | Action Config | reference | `sys_ux_action_config` | 32 |  |  |  |
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `specificity` | Specificity | integer |  | 40 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  | global |
| `use_layout_items_only` | Use layout items only | boolean |  | 40 |  |  | false |

### `sys_ux_form_action_layout_group` (UX Form Actions Layout Group)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `actions` | Actions | glide_list | `sys_ux_form_action` | 1024 |  |  |  |
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  | global |
| `type` | Type | integer |  | 40 |  |  | 0 |
| `use_m2m` | Use M2M | boolean |  | 40 |  |  | false |

### `sys_ux_form_action_layout_item` (UX Form Actions Layout Item)

Parent table: `sys_metadata`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action` | Action | reference | `sys_ux_form_action` | 32 |  |  |  |
| `active` | Active | boolean |  | 40 |  |  | true |
| `animate_icon` | Animate icon | boolean |  | 40 |  |  | false |
| `color` | Color | string |  | 40 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `item_type` | Item Type | choice |  | 40 |  |  | action |
| `label` | Label | translated_field |  | 40 | yes |  |  |
| `layout_group` | Group | reference | `sys_ux_form_action_layout_group` | 32 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `overflow` | Overflow | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  | global |

### `sys_ux_m2m_action_assignment_action_config` (M2m Action Assig Ux Action Config)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_assignment` | Declarative Action Assignment | reference | `sys_declarative_action_assignment` | 32 |  |  |  |
| `action_configuration` | Action Configuration | reference | `sys_ux_action_config` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_m2m_action_layout_group_action` (Sys Ux M2m Action Layout Group Actions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action` | Action | reference | `sys_ux_form_action` | 32 | yes |  |  |
| `active` | Active | boolean |  | 40 |  |  | true |
| `group` | Group | reference | `sys_ux_form_action_layout_group` | 32 | yes |  |  |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `label` | Label | translated_text |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_m2m_action_layout_item` (Sys Ux M2m Action Layout Item)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `animate_icon` | Animate icon | boolean |  | 40 |  |  | false |
| `display_type` | Display type | string |  | 40 |  |  |  |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 |  | yes | global |
| `ux_form_action_layout` | UX Form Action Layout | reference | `sys_ux_form_action_layout` | 32 | yes |  |  |
| `ux_form_action_layout_item` | UX Form Action Layout Item | reference | `sys_ux_form_action_layout_item` | 32 | yes |  |  |
| `variant` | Variant | string |  | 40 |  |  |  |

## Agent Workspace - Form (8 tables)


### `sys_aw_form_default_section` (Default Form Section)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `condition` | Conditions | conditions |  | 1000 |  |  |  |
| `form_section` | Form Section | reference | `sys_ui_form_section` | 32 | yes |  |  |
| `name` | Name | string |  | 40 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `view_rule` | View rule | reference | `sysrule_view_workspace` | 32 | yes |  |  |

### `sys_aw_form_header` (Form Header)

Parent table: `sys_metadata`. Scope: `global`. Fields: 17.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `header_image` | Header Image | field_name |  | 80 |  |  |  |
| `hide_tags` | Hide Tags | boolean |  | 40 |  |  | false |
| `ignore_highlight` | Ignore Highlight | boolean |  | 40 |  |  | false |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `primary_field` | Primary field | field_name |  | 80 |  |  |  |
| `secondary_fields` | Secondary fields | field_list |  | 5000 |  | yes |  |
| `show_live_presence` | Show Live Presence | boolean |  | 40 |  |  | true |
| `show_view_switcher` | Show View Switcher | boolean |  | 40 |  |  | true |
| `specificity` | Specificity | integer |  | 40 |  | yes |  |
| `subheading` | Subheading | field_name |  | 80 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_script_client` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 |  |  |  |

### `sys_aw_form_header_secondary_values` (Secondary Values)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `conditions` | Conditions | conditions |  | 16777215 |  |  |  |
| `field` | Field | field_name |  | 80 |  |  |  |
| `form_header` | Form Header | reference | `sys_aw_form_header` | 32 |  |  |  |
| `label` | Label | string |  | 40 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `roles` | Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_aw_form_uiaction_group` (UI Action Group)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `color` | Color | string |  | 40 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | translated_field |  | 40 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `overflow` | Overflow | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | integer |  | 40 |  |  | 0 |
| `ui_action_layout` | UI Action layout | reference | `sys_aw_form_uiaction_layout` | 32 | yes |  |  |
| `ui_actions` | UI Actions | glide_list | `sys_ui_action` | 1024 | yes |  |  |

### `sys_aw_form_uiaction_layout` (UI Action Layout)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `fixed_button_number` | Fixed button number | integer |  | 40 |  |  | 0 |
| `layout_name` | Layout name | translated_field |  | 255 | yes |  |  |
| `specificity` | Specificity | integer |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_form_uiaction_layout` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `view` | View | reference | `sys_ui_view` | 32 |  |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 |  |  |  |

### `sys_aw_registered_scripting_modal` (Registered Scripting Modal)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `api` | API | string |  | 20 | yes |  |  |
| `component` | Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `public_api` | Public API | string |  | 100 |  | yes |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_m2m_workspace_header_ux_header_config` (M2m Workspace Header Ux Header Config)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `header_config` | Ux Header Configuration | reference | `sys_ux_header_config` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `workspace_form_header` | Form Header | reference | `sys_aw_form_header` | 32 |  |  |  |

### `sys_ux_m2m_workspace_view_rule_ux_view_rule_config` (Sys Ux M2m Workspace View Rule Ux View Rule Config)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `view_rules_configuration` | UX View Rules Configuration | reference | `sys_ux_view_rules_configuration` | 32 |  |  |  |
| `workspace_view_rule` | Workspace View Rule | reference | `sysrule_view_workspace` | 32 |  |  |  |

## Process Automation Designer Core - Runtime (7 tables)


### `sys_pd_activity_context` (Activity Execution)

Parent table: `none`. Scope: `global`. Fields: 43.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `activity` | Activity | reference | `sys_pd_activity` | 32 |  | yes |  |
| `activity_definition` | Activity definition | reference | `sys_pd_activity_definition` | 32 |  | yes |  |
| `activity_id` | Activity ID | string |  | 32 |  | yes |  |
| `activity_type` | UI Layout | reference | `sys_pd_activity_type` | 32 |  | yes |  |
| `ai_agent_action_summary` | AI Agent Action Summary | string |  | 4000 |  |  |  |
| `ai_agent_status` | AI Agent Status | choice |  | 40 |  |  |  |
| `ai_agent_ui_staging` | AI Agent UI staging | json |  | 65000 |  | yes |  |
| `associated_record` | Associated Record | document_id |  | 32 |  | yes |  |
| `associated_table` | Associated Table | table_name |  | 80 |  | yes |  |
| `branch_activities` | Branch activities | glide_list | `sys_pd_activity` | 1024 |  | yes |  |
| `branch_condition` | Branch condition | string |  | 10000 |  | yes |  |
| `completed_by` | Completed by | string |  | 40 |  | yes |  |
| `completed_on` | Completed on | glide_date_time |  | 40 |  | yes |  |
| `condition_to_run` | Condition to run | string |  | 10000 |  | yes |  |
| `context` | Context | reference | `sys_pd_context` | 32 |  | yes |  |
| `dependencies` | Dependencies | glide_list | `sys_pd_activity` | 1024 |  | yes |  |
| `derivatives` | Derivatives | json |  | 8000 |  | yes |  |
| `execution_index` | Execution index | integer |  | 40 |  | yes |  |
| `experience_properties` | Experience properties | json |  | 65000 |  | yes |  |
| `inputs` | Inputs | json |  | 65000 |  | yes |  |
| `label` | Label | string |  | 250 |  | yes |  |
| `lane` | Lane | reference | `sys_pd_lane` | 32 |  | yes |  |
| `lane_context` | Lane context | reference | `sys_pd_lane_context` | 32 |  | yes |  |
| `locals` | Locals | json |  | 65000 |  | yes |  |
| `name` | Name | string |  | 250 |  | yes |  |
| `order` | Order | integer |  | 40 | yes |  |  |
| `outputs` | Outputs | json |  | 65000 |  | yes |  |
| `properties` | Properties | json |  | 65000 |  | yes |  |
| `restart_rule` | Restart Rule | choice |  | 40 |  | yes | RUN_ONLY_ONCE |
| `scheduled_start_time` | Scheduled Start Time | glide_date_time |  | 40 |  | yes |  |
| `start_condition_record` | Start Condition Record | reference | `sys_rw_action` | 32 |  | yes |  |
| `start_options` | Start options | json |  | 65000 |  | yes |  |
| `start_rule` | Start Rule | reference | `sys_pd_activity_start_rule_definition` | 32 |  |  |  |
| `start_rule_name` | Start Rule Name | string |  | 255 |  | yes |  |
| `start_rule_vars` | Start Rule Variables | glide_var | `sys_pd_activity_start_rule_var` | 32 |  | yes |  |
| `state` | State | string |  | 40 |  | yes | PENDING |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `type_vals` | Activity Type Var | glide_var | `sys_pd_activity_type_prop` | 32 |  | yes |  |

### `sys_pd_context` (Playbook Executions)

Parent table: `none`. Scope: `global`. Fields: 23.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `archive` | Archive | json |  | 1000 |  | yes |  |
| `execution_index` | Execution index | integer |  | 40 |  | yes | 0 |
| `execution_stack` | Execution stack | string |  | 1024 |  |  |  |
| `flow_context` | Flow Context | reference | `sys_flow_context` | 32 |  | yes |  |
| `input` | Input | glide_var | `sys_pd_snapshot_input` | 32 |  | yes |  |
| `input_record` | Input Record | document_id |  | 32 |  | yes |  |
| `input_table` | Input Table | table_name |  | 80 |  | yes |  |
| `label` | Label | string |  | 250 |  | yes |  |
| `name` | Name | string |  | 260 |  | yes |  |
| `output` | Output | glide_var | `sys_pd_snapshot_output` | 32 |  | yes |  |
| `parent_activity_context` | Parent Activity Context | reference | `sys_pd_activity_context` | 32 |  | yes |  |
| `process_definition` | Process Definition | reference | `sys_pd_snapshot` | 32 |  | yes |  |
| `restartable` | Restartable | choice |  | 40 |  | yes | RESTARTABLE_FALSE |
| `state` | State | choice |  | 40 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `variant` | Process Variant | string |  | 32 |  | yes |  |

### `sys_pd_context_chunk` (Playbook Execution Archive Chunk)

Parent table: `none`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `data` | Data | string |  | 1000000 |  | yes |  |
| `document_id` | Playbook Execution Context | reference | `sys_pd_context` | 32 |  | yes |  |
| `field` | Field | string |  | 40 |  | yes |  |
| `length` | Length | integer |  | 40 |  | yes |  |
| `position` | Position | integer |  | 40 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_context_log` (Execution Log)

Parent table: `none`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `context` | Context | reference | `sys_pd_context` | 32 |  | yes |  |
| `level` | Level | string |  | 40 |  | yes | 0 |
| `message` | Message | string |  | 4000 |  | yes |  |
| `order` | Order | counter |  | 40 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_lane_context` (Lane Execution)

Parent table: `none`. Scope: `global`. Fields: 19.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `condition_to_run` | Condition to run | string |  | 10000 |  | yes |  |
| `context` | Context | reference | `sys_pd_context` | 32 |  | yes |  |
| `dependencies` | Dependencies | glide_list | `sys_pd_lane` | 1024 |  | yes |  |
| `label` | Label | string |  | 250 |  | yes |  |
| `lane` | Lane | reference | `sys_pd_lane` | 32 |  | yes |  |
| `lane_id` | Lane ID | string |  | 32 |  | yes |  |
| `name` | Name | string |  | 250 |  | yes |  |
| `order` | Order | int |  | 40 |  | yes |  |
| `restart_rule` | Restart Rule | choice |  | 40 |  | yes | RUN_ONLY_ONCE |
| `scheduled_start_time` | Scheduled Start Time | glide_date_time |  | 40 |  | yes |  |
| `start_condition_record` | Start Condition Record | reference | `sys_rw_action` | 32 |  | yes |  |
| `start_options` | Start options | json |  | 65000 |  | yes |  |
| `state` | State | string |  | 40 |  | yes | PENDING |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_snapshot` (Process Definition Snapshot)

Parent table: `none`. Scope: `global`. Fields: 13.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `access` | Accessible from | string |  | 40 |  |  | public |
| `derivatives` | Derivatives | json |  | 1000 |  |  |  |
| `name` | Name | string |  | 240 |  |  |  |
| `process_definition` | Process definition | json |  | 1000 |  |  |  |
| `process_dependencies` | Process dependencies | json |  | 1000 |  |  |  |
| `process_plan` | Process plan | json |  | 1000 |  |  |  |
| `source` | Source | reference | `sys_pd_process_definition` | 32 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_pd_trigger_execution` (Trigger Execution)

Parent table: `none`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `execution_hash` | Execution Identifier | string |  | 240 |  | yes |  |
| `pd_context` | Process Context | reference | `sys_pd_context` | 32 | yes | yes |  |
| `pd_snapshot` | Process Snapshot | reference | `sys_pd_snapshot` | 32 | yes | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `trigger_instance` | Process Trigger Instance | reference | `sys_pd_trigger_instance` | 32 | yes | yes |  |

## Glide PAR Seismic Dashboards (6 tables)


### `par_dashboard` (Par Dashboard)

Parent table: `analytics_dashboard`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `experience` | Experience | reference | `sys_ux_page_registry` | 32 |  | yes |  |
| `grid` | Grid | integer |  | 40 |  |  | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_ux_app_config` | UX App Configuration | reference | `sys_ux_app_config` | 32 |  | yes |  |
| `sys_ux_app_route` | UXF Page Route | reference | `sys_ux_app_route` | 32 |  | yes |  |
| `sys_ux_macroponent` | UXF Page Macroponent | reference | `sys_ux_macroponent` | 32 |  | yes |  |
| `sys_ux_screen` | UX Screen | reference | `sys_ux_screen` | 32 |  | yes |  |
| `sys_ux_screen_type` | UX Screen Collection | reference | `sys_ux_screen_type` | 32 |  | yes |  |

### `par_dashboard_canvas` (PAR Dashboard Page Canvas)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dashboard` | Dashboard | reference | `par_dashboard` | 32 |  | yes |  |
| `dashboard_tab` | Dashboard Tab | reference | `par_dashboard_tab` | 32 |  | yes |  |
| `layout` | Layout | string |  | 8000 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `par_dashboard_canvas` | 32 |  |  |  |

### `par_dashboard_permission` (Par Dashboard Permission)

Parent table: `sys_metadata`. Scope: `global`. Fields: 12.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `can_read` | Read | boolean |  | 40 |  |  | true |
| `can_share` | Share | boolean |  | 40 |  |  | false |
| `can_write` | Write | boolean |  | 40 |  |  | false |
| `dashboard` | Dashboard | reference | `par_dashboard` | 32 |  |  |  |
| `group` | Group | reference | `sys_user_group` | 32 |  |  |  |
| `owner` | Owner | boolean |  | 40 |  |  | false |
| `role` | Role | reference | `sys_user_role` | 32 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `par_dashboard_permission` | 32 |  |  |  |
| `user` | User | reference | `sys_user` | 32 |  |  |  |

### `par_dashboard_user_metadata` (PAR Dashboard Metadata)

Parent table: `sys_metadata`. Scope: `global`. Fields: 37.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `background_color` | Background color | string |  | 32 |  |  |  |
| `cache_expiration_time` | Cache expiration time | integer |  | 40 |  |  |  |
| `card_bg_image` | Card Image Preview | user_image |  | 40 |  |  |  |
| `created_by_user` | Created By | reference | `sys_user` | 32 | yes |  |  |
| `created_on` | Created On | glide_date_time |  | 40 | yes |  |  |
| `dashboard` | Dashboard | reference | `par_dashboard` | 32 | yes |  |  |
| `edit_locked` | Edit Locked | string |  | 1024 |  |  |  |
| `enable_data_cache` | Enable data cache | boolean |  | 40 |  |  |  |
| `include_custom_insights` | Show Custom Insights | boolean |  | 40 |  |  | true |
| `include_insight_sentiment` | Show Insight Sentiment | boolean |  | 40 |  |  | true |
| `include_key_contributors` | Show Key Contributors | boolean |  | 40 |  |  | true |
| `include_kpi_signals` | Show KPI Signals | boolean |  | 40 |  |  | true |
| `include_predictive_target` | Show Predictive Target | boolean |  | 40 |  |  | true |
| `include_predictive_thresholds` | Show Predictive Thresholds | boolean |  | 40 |  |  | true |
| `include_process_mining` | Show Process Mining | boolean |  | 40 |  |  | true |
| `include_severity` | Show Severity | boolean |  | 40 |  |  | true |
| `include_target` | Show Target | boolean |  | 40 |  |  | true |
| `include_thresholds` | Show Thresholds | boolean |  | 40 |  |  | true |
| `include_trends` | Show Trends | boolean |  | 40 |  |  | true |
| `include_widget_notification` | Show widget Notification | boolean |  | 40 |  |  | true |
| `last_deactivated_on` | Last Deactivated On | glide_date_time |  | 40 |  |  |  |
| `last_updated_on` | Last Updated On | glide_date_time |  | 40 | yes |  |  |
| `po_project_id_list` | PO Project Id | string |  | 2048 |  |  |  |
| `refresh_information` | Refresh Information | boolean |  | 40 |  |  |  |
| `refresh_interval` | Refresh Interval | integer |  | 40 |  |  |  |
| `requested_by_user` | Requested By | reference | `sys_user` | 32 |  |  |  |
| `schedule_repetition` | Schedule Repetition | boolean |  | 40 |  |  |  |
| `show_ai_insights_panel` | Show AI Insights Panel | boolean |  | 40 |  |  | true |
| `show_ai_summary` | Show AI Summary | boolean |  | 40 |  |  | true |
| `show_insights_panel` | Show Insights Panel | boolean |  | 40 |  |  | true |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `par_dashboard_user_metadata` | 32 |  |  |  |
| `updated_by_user` | Last Updated By | reference | `sys_user` | 32 | yes |  |  |
| `use_custom_tab_colors` | Use custom tab colors | boolean |  | 40 |  |  |  |
| `widgets_margin` | Widgets margin | string |  | 40 |  | yes | $now-global-space--sm |

### `par_dashboard_visibility` (Par Dashboard Visibility)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `dashboard` | Dashboard | reference | `par_dashboard` | 32 | yes |  |  |
| `experience` | Experience | reference | `sys_ux_page_registry` | 32 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `par_dashboard_visibility` | 32 |  |  |  |

### `par_dashboard_widget` (Par Dashboard Widget)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `canvas` | Dashboard Canvas | reference | `par_dashboard_canvas` | 32 | yes | yes |  |
| `component` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `component_props` | Component Properties | string |  | 8000 |  |  |  |
| `h` | H | integer |  | 40 |  |  |  |
| `name` | Name | translated_field |  | 100 |  |  |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  |  |  |
| `stored_component` | Stored Component | reference | `par_component` | 32 |  | yes |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `par_dashboard_widget` | 32 |  |  |  |
| `visualization` | Stored Visualization | reference | `par_visualization` | 32 |  | yes |  |
| `w` | W | integer |  | 40 |  |  |  |
| `widget_props` | Widget Properties | string |  | 8000 |  |  |  |
| `x` | X | integer |  | 40 |  |  |  |
| `y` | Y | integer |  | 40 |  |  |  |

## UX Configurations (6 tables)


### `sys_ux_header_config` (UX Header Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_highlighted_value_config` (UX Highlighted Value Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `enable_background_color` | Enable Background Color | boolean |  | 40 |  |  | false |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_list_menu_config` (UX List Menu Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_ribbon_config` (UX Ribbon Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_ribbon_config_setting` (Ribbon Configuration Setting)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `configuration` | Configuration | reference | `sys_ux_ribbon_config` | 32 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `ribbon` | Ribbon | reference | `sys_aw_ribbon_setting` | 32 | yes |  |  |
| `specificity` | Specificity | integer |  | 40 |  | yes | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `width` | Width | integer |  | 40 | yes |  | 2 |

### `sys_ux_view_rules_configuration` (UX View Rules Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Agent Workspace - List (5 tables)


### `sys_aw_crud_exclusions` (New Button List Exclusion)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_crud_exclusions` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `workspace_settings` | Agent Workspace | reference | `sys_aw_master_config` | 32 |  |  | 7b24ceae5304130084acddeeff7b12a3 |

### `sys_aw_list` (Workspace List)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `category` | Category | reference | `sys_aw_list_category` | 32 | yes |  |  |
| `columns` | Columns | field_list |  | 1000 | yes |  |  |
| `condition` | Conditions | conditions |  | 4000 |  |  |  |
| `groups` | Groups | glide_list | `sys_user_group` | 1024 |  |  |  |
| `list_attributes` | List Attributes | string |  | 40 |  |  |  |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `roles` | Roles | user_roles |  | 255 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_list` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `title` | List name | translated_field |  | 40 | yes |  |  |
| `user` | User | reference | `sys_user` | 32 |  |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 | yes |  | 7b24ceae5304130084acddeeff7b12a3 |

### `sys_aw_list_attribute` (Workspace List Attribute)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `attribute` | Attribute | string |  | 40 | yes |  |  |
| `list` | List | reference | `sys_aw_list` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_aw_list_category` (Workspace List Category)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_list_category` | 32 |  |  |  |
| `title` | Title | translated_field |  | 40 | yes |  |  |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 | yes |  | 7b24ceae5304130084acddeeff7b12a3 |

### `sys_aw_my_list` (My Workspace List)

Parent table: `none`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `columns` | Columns | field_list |  | 1000 | yes |  |  |
| `condition` | Conditions | conditions |  | 4000 |  |  |  |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `title` | List name | translated_field |  | 40 | yes |  |  |

## Agent Workspace - Main Configuration (5 tables)


### `sys_aw_master_config` (Workspace)

Parent table: `sys_metadata`. Scope: `global`. Fields: 18.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `brand_color` | Brand color 1 | color |  | 40 |  |  |  |
| `compiled_page` | UX page | reference | `sys_ux_page` | 32 |  |  |  |
| `compiled_page_registry` | UX page registry | reference | `sys_ux_page_registry` | 32 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `global_search` | Global Search View Config | reference | `sys_aw_global_search_config` | 32 | yes |  |  |
| `global_search_data` | Global Search Data Config | reference | `sys_search_context_config` | 32 | yes |  |  |
| `hide_search_results_count` | Hide Search Results Count | boolean |  | 40 |  |  | false |
| `name` | Name | string |  | 255 | yes |  |  |
| `navigation_type` | Navigation | string |  | 40 | yes |  | tab |
| `notifications_enabled` | Notifications enabled | boolean |  | 40 |  |  |  |
| `primary_color` | Brand color 2 | color |  | 40 |  |  |  |
| `search_enabled` | Search enabled | boolean |  | 40 |  |  |  |
| `show_search_result_redaction_warning` | Show Search Result Redaction Warning | boolean |  | 40 |  |  | false |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `user_preference_controls_enabled` | User Preference Controls enabled | boolean |  | 40 |  |  | true |
| `workspace_logo` | Custom Logo | user_image |  | 40 |  |  |  |
| `workspace_url` | Workspace URL | string |  | 80 | yes |  |  |

### `sys_aw_module` (Workspace Module)

Parent table: `sys_metadata`. Scope: `global`. Fields: 23.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `content` | Compiled content | reference | `sys_ux_custom_content_root_elem` | 32 |  | yes |  |
| `content_attrs` | Content attributes | glide_var | `sys_ux_lib_component_attr` | 32 |  |  |  |
| `content_component` | Content component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `content_tag` | Content Tag | string |  | 255 | yes | yes |  |
| `detail` | Compiled detail | reference | `sys_ux_custom_content_root_elem` | 32 |  | yes |  |
| `detail_attrs` | Detail attributes | glide_var | `sys_ux_lib_component_attr` | 32 |  |  |  |
| `detail_component` | Detail component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `detail_tag` | Detail Tag | string |  | 255 | yes | yes |  |
| `hide_until_ready` | Hide Until Ready | boolean |  | 40 |  |  | false |
| `icon` | Icon | string |  | 40 | yes |  |  |
| `id` | ID | string |  | 40 | yes |  |  |
| `label` | Label | translated_field |  | 40 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `roles` | Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_module` | 32 |  |  |  |
| `sys_props` | Required system properties | string |  | 8000 |  |  |  |
| `toolbar_button` | Compiled toolbar button | reference | `sys_ux_custom_content_root_elem` | 32 |  | yes |  |
| `type` | Type | string |  | 40 | yes |  |  |
| `workspace_config` | Workspace | reference | `sys_aw_master_config` | 32 | yes |  |  |

### `sys_aw_new_menu_item` (New Record Menu Item)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `order` | Order | integer |  | 40 |  |  | 100 |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_new_menu_item` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `workspace_config` | Workspace settings | reference | `sys_aw_master_config` | 32 | yes |  |  |

### `sys_aw_renderer` (Workspace Renderer)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `custom_renderer` | Custom Renderer | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `custom_renderer_tag` | Custom Renderer Tag | string |  | 255 | yes | yes |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 |  |  |  |
| `module_flag` | Module flag | boolean |  | 40 |  |  | true |
| `renderer_type` | Renderer Type | choice |  | 40 |  |  | record |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 |  |  |  |
| `type_ext` | Renderer Type Extension | reference | `sys_aw_renderer_type` | 32 | yes |  |  |
| `workspace_config` | Workspace Settings | reference | `sys_aw_master_config` | 32 | yes |  |  |
| `workspace_module` | Workspace Module | reference | `sys_aw_module` | 32 |  |  |  |

### `sys_aw_renderer_type` (Workspace Renderer Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `renderer_type` | Renderer Type | string |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Diagram Builder (4 tables)


### `sn_diagram_builder_configuration` (Diagram Configuration)

Parent table: `sys_metadata`. Scope: `sn_diagram_builder`. Fields: 22.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `advanced` | Advanced Properties | boolean |  | 40 |  |  |  |
| `alerts_component` | Alerts Component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `content_alignment` | Content Alignment | choice |  | 40 |  |  | Center |
| `diagram_options` | Diagram Options | script |  | 8000 |  |  | javascript: BuilderConfiguration.getDefaultDiagramOptions() |
| `diagram_template` | Diagram Template | reference | `sn_diagram_builder_diagram_template` | 32 |  |  |  |
| `enable_animation` | Enable Animation | boolean |  | 40 |  |  |  |
| `enable_dragging` | Enable Dragging | boolean |  | 40 |  |  |  |
| `enable_layout_customization` | Override Default Layout | boolean |  | 40 |  |  |  |
| `enable_search` | Enable Search | boolean |  | 40 |  |  | true |
| `header` | Header | boolean |  | 40 |  |  |  |
| `layout` | Layout | script |  | 8000 |  |  | // You can either update the TreeLayout configuration or re-implement your own l |
| `left_component` | Left Panel component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `left_panel` | Left Panel | boolean |  | 40 |  |  |  |
| `name` | Name | string |  | 60 | yes |  |  |
| `palette_configuration` | Palette Configuration | reference | `sn_diagram_builder_palette_configuration` | 32 |  |  |  |
| `props` | Properties | json |  | 8000 |  |  |  |
| `right_component` | Right Panel component | reference | `sys_ux_lib_component` | 32 |  |  |  |
| `right_panel` | Right Panel | boolean |  | 40 |  |  |  |
| `rtc_enabled` | Real Time Collaboration | boolean |  | 40 |  |  |  |
| `rtc_props` | RTC Properties | json |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `theme` | Theme | string |  | 500 |  |  |  |

### `sn_diagram_builder_instance` (Diagram Instances)

Parent table: `sys_metadata`. Scope: `sn_diagram_builder`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `builder_configuration` | Builder Configuration | reference | `sn_diagram_builder_configuration` | 32 | yes |  |  |
| `diagram_json` | Diagram JSON | json |  | 8000 |  | yes |  |
| `name` | Name | string |  | 60 | yes |  |  |
| `read_only` | Read Only | boolean |  | 40 |  |  | false |
| `sequence_id` | Sequence ID | integer |  | 25 |  | yes | 0 |
| `state` | State | string |  | 40 |  | yes |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sn_diagram_builder_node_type` (Node Type)

Parent table: `sys_metadata`. Scope: `sn_diagram_builder`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `allow_delete` | Allow Delete | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 4000 |  |  |  |
| `icon` | Icon | string |  | 40 |  |  |  |
| `node_type` | Node Type | string |  | 40 | yes |  |  |
| `shape_template` | Shape template | reference | `sn_diagram_builder_shape_template` | 32 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sn_diagram_builder_shape` (Shape)

Parent table: `sys_metadata`. Scope: `sn_diagram_builder`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `component_name` | Component Name | string |  | 40 | yes |  |  |
| `component_type` | Component Type | string |  | 40 |  |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `is_custom` | Is Custom | boolean |  | 40 |  |  | false |
| `script` | Script | script |  | 8000 |  |  | function getGeometry($, go) {	return function(shape, w, h) {		var geo = new go |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## UX Keyboard Shortcut (4 tables)


### `sys_ux_keyboard_shortcut` (UX Keyboard Shortcut)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `category` | Category | choice |  | 40 |  |  | general |
| `definition` | Definition | reference | `sys_ux_keyboard_shortcut_definition` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `label` | Label | translated_field |  | 100 | yes |  |  |
| `name` | Name | translated_field |  | 100 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  | 0 |
| `shortcut` | Shortcut | json |  | 4000 | yes |  | {       	"mac": {        		"shiftKey": false,        		"altKey": false,        	 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  | global |

### `sys_ux_keyboard_shortcut_applicability` (Keyboard Shortcut Applicability)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `keyboard_shortcut` | Keyboard Shortcut | reference | `sys_ux_keyboard_shortcut` | 32 | yes |  |  |
| `keyboard_shortcut_definition` | Keyboard Shortcut Definition | reference | `sys_ux_keyboard_shortcut_definition` | 32 | yes |  |  |
| `label` | Label | translated_field |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_keyboard_shortcut_definition` (UX Keyboard Shortcut Definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_key` | Action Key | string |  | 100 | yes |  |  |
| `action_payload` | Action Payload | json |  | 4000 |  |  |  |
| `component` | Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `name` | Name | translated_field |  | 100 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_keyboard_shortcut_deny_list` (UX Keyboard Shortcut Deny List)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `name` | Name | translated_field |  | 100 | yes |  |  |
| `shortcut` | Shortcut | json |  | 4000 | yes |  | {       	"mac": {        		"shiftKey": false,        		"altKey": false,        	 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Usage Insights Request Manager (4 tables)


### `sys_uxa_cohort` (UXA Cohort)

Parent table: `none`. Scope: `sn_uxa_req_manager`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_sys_id` | App Sys Id | GUID |  | 32 |  |  |  |
| `description` | Description | string |  | 255 |  |  |  |
| `legacy_id` | Legacy Id | string |  | 30 |  |  |  |
| `name` | Name | string |  | 40 |  |  |  |
| `pinned` | Pinned | boolean |  | 40 |  |  |  |
| `status` | Status | string |  | 30 |  |  |  |
| `steps` | Steps | json |  | 4000 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `type` | Type | integer |  | 40 |  |  |  |

### `sys_uxa_event` (Usage Insights Event)

Parent table: `none`. Scope: `sn_uxa_req_manager`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `application_id` | Application ID | reference | `sys_analytics_app` | 32 |  | yes |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `display_name` | Display name | string |  | 255 |  |  |  |
| `event_id` | Event ID | string |  | 255 |  | yes |  |
| `fingerprint` | Fingerprint | json |  | 8000 |  | yes |  |
| `fingerprint_id` | Fingerprint ID | string |  | 255 |  | yes |  |
| `page_id` | Page ID | string |  | 255 |  | yes |  |
| `properties` | Properties | simple_name_values |  | 4000 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `tagged_event_properties` | Tagged event properties | string |  | 4000 |  | yes |  |
| `type` | Type | choice |  | 40 |  | yes | tagged |

### `sys_uxa_funnel` (UXA Funnel)

Parent table: `none`. Scope: `sn_uxa_req_manager`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_sys_id` | App Sys Id | GUID |  | 32 |  |  |  |
| `description` | Description | string |  | 255 |  |  |  |
| `legacy_id` | Legacy Id | string |  | 30 |  |  |  |
| `name` | Name | string |  | 40 |  |  |  |
| `pinned` | Pinned | boolean |  | 40 |  |  |  |
| `read_only` | Read Only | boolean |  | 40 |  |  |  |
| `status` | Status | string |  | 30 |  |  |  |
| `steps` | Steps | json |  | 4000 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_uxa_screen_display_name` (UXA Screen Display Names)

Parent table: `none`. Scope: `sn_uxa_req_manager`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_sys_id` | App Sys Id | string |  | 32 |  |  |  |
| `display_name` | DisplayName | string |  | 60 |  |  |  |
| `name` | Name | string |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

## @servicenow/now-record-list-menu-connected (3 tables)


### `sys_ux_list` (UX List)

Parent table: `sys_metadata`. Scope: `sn_rec_list_menu_c`. Fields: 69.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `category` | Category | reference | `sys_ux_list_category` | 32 | yes |  |  |
| `columns` | Columns | field_list |  | 1000 | yes |  |  |
| `condition` | Conditions | conditions |  | 4000 |  |  |  |
| `configuration` | Configuration | reference | `sys_ux_list_menu_config` | 32 | yes |  |  |
| `enable_column_calculations` | Allow column calculations | boolean |  | 40 |  |  | true |
| `enable_infinite_scroll` | Enable Infinite Scroll | boolean |  | 40 |  |  | false |
| `enable_related_hierarchy` | Allow viewing related lists inline | boolean |  | 40 |  |  | false |
| `fixed_query` | Fixed query | conditions |  | 4000 |  |  |  |
| `group_by_column` | Group by column | field_name |  | 80 |  |  |  |
| `groups` | Groups [DO NOT USE] | glide_list | `sys_user_group` | 1024 |  |  |  |
| `hide_cell_filter` | Hide cell filter | boolean |  | 40 |  |  | false |
| `hide_checkbox_hover` | Show checkboxes on hover | boolean |  | 40 |  |  | true |
| `hide_column_filtering` | Hide column filtering | boolean |  | 40 |  |  | false |
| `hide_column_grouping` | Hide column grouping | boolean |  | 40 |  |  | false |
| `hide_column_resizing` | Hide column resizing | boolean |  | 40 |  |  | false |
| `hide_column_sorting` | Hide column sorting | boolean |  | 40 |  |  | false |
| `hide_context_actions` | Hide context actions | boolean |  | 40 |  |  | false |
| `hide_drag_and_drop` | Hide drag and drop | boolean |  | 40 |  |  | true |
| `hide_empty_state_image` | Hide empty-state image | boolean |  | 40 |  |  | false |
| `hide_first_page` | Hide first page | boolean |  | 40 |  |  | false |
| `hide_header` | Hide header | boolean |  | 40 |  |  | false |
| `hide_highlight_content` | Hide highlight content | boolean |  | 40 |  |  | false |
| `hide_highlighted_values` | Hide Highlighted Values | boolean |  | 40 |  |  | false |
| `hide_inline_editing` | Hide inline editing | boolean |  | 40 |  |  | false |
| `hide_last_page` | Hide last page | boolean |  | 40 |  |  | false |
| `hide_last_refreshed_text` | Hide "Last refreshed" text | boolean |  | 40 |  |  | false |
| `hide_links` | Hide links | boolean |  | 40 |  |  | false |
| `hide_list_actions` | Hide list actions | boolean |  | 40 |  |  | false |
| `hide_menu_button` | Hide menu button | boolean |  | 40 |  |  | false |
| `hide_next_page` | Hide next page | boolean |  | 40 |  |  | false |
| `hide_option_to_save_as` | Hide option to save as | boolean |  | 40 |  |  | false |
| `hide_pages` | Hide pages | boolean |  | 40 |  |  | false |
| `hide_pagination` | Hide pagination | boolean |  | 40 |  |  | false |
| `hide_panel_advanced` | Hide panel advanced | boolean |  | 40 |  |  | false |
| `hide_panel_button` | Hide panel button | boolean |  | 40 |  |  | false |
| `hide_panel_condition_delete` | Hide panel condition delete | boolean |  | 40 |  |  | false |
| `hide_panel_footer` | Hide panel footer | boolean |  | 40 |  |  | false |
| `hide_panel_restore` | Hide panel restore | boolean |  | 40 |  |  | false |
| `hide_personalization` | Hide column personalization | boolean |  | 40 |  |  | false |
| `hide_previous_page` | Hide previous page | boolean |  | 40 |  |  | false |
| `hide_quick_edit` | Hide quick edit | boolean |  | 40 |  |  | false |
| `hide_range` | Hide range | boolean |  | 40 |  |  | false |
| `hide_record_count_badge` | Hide record count badge | boolean |  | 40 |  |  | false |
| `hide_reference_links` | Hide reference links | boolean |  | 40 |  |  | false |
| `hide_refresh_button` | Hide refresh button | boolean |  | 40 |  |  | false |
| `hide_row_count` | Hide row count | boolean |  | 40 |  |  | false |
| `hide_row_selector` | Hide row selector | boolean |  | 40 |  |  | false |
| `hide_rows_per_page_selector` | Hide rows per page selector | boolean |  | 40 |  |  | false |
| `hide_select_all` | Hide select all | boolean |  | 40 |  |  | false |
| `hide_sharing_button` | Hide sharing button | boolean |  | 40 |  |  | false |
| `hide_title` | Hide title | boolean |  | 40 |  |  | false |
| `highlight_content_color` | Highlight content color | color |  | 255 |  |  |  |
| `highlight_content_pattern` | Highlight content pattern | string |  | 4000 |  |  |  |
| `list_attributes` | List Attributes | string |  | 40 |  |  |  |
| `live_updates` | Live Updates | choice |  | 40 |  |  | off |
| `max_characters` | Max characters | decimal |  | 15 |  |  | 4000 |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `override_word_wrap_user_pref` | Override word wrap user preference | boolean |  | 40 |  |  | false |
| `roles` | Roles [DO NOT USE] | user_roles |  | 255 |  |  |  |
| `show_filter_overview` | Show Filter Overview | boolean |  | 40 |  |  | false |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_ux_list` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `title` | Title | translated_field |  | 40 | yes |  |  |
| `view` | View | reference | `sys_ui_view` | 32 |  |  |  |
| `word_wrap` | Word wrap | boolean |  | 40 |  |  | false |

### `sys_ux_list_category` (UX List Category)

Parent table: `sys_metadata`. Scope: `sn_rec_list_menu_c`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `configuration` | Configuration | reference | `sys_ux_list_menu_config` | 32 | yes |  |  |
| `description` | Description | string |  | 4000 |  |  |  |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_ux_list_category` | 32 |  |  |  |
| `title` | Title | translated_field |  | 40 | yes |  |  |

### `sys_ux_my_list` (My UX List)

Parent table: `none`. Scope: `sn_rec_list_menu_c`. Fields: 23.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `columns` | Columns | field_list |  | 1000 | yes |  |  |
| `condition` | Conditions | conditions |  | 4000 |  |  |  |
| `fixed_query` | Fixed query | conditions |  | 4000 |  |  |  |
| `limit` | Limit | decimal |  | 15 |  |  |  |
| `max_columns` | Max columns | decimal |  | 15 |  |  |  |
| `opened_by_link` | Opened by link | boolean |  | 40 |  | yes | false |
| `order` | Order | decimal |  | 15 | yes |  |  |
| `run_highlighted_values_query` | Run highlighted values query | boolean |  | 40 |  |  |  |
| `shared_groups` | Shared groups | glide_list | `sys_user_group` | 5000 |  |  |  |
| `shared_users` | Shared users | glide_list | `sys_user` | 5000 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `tiny_id` | Tiny ID | reference | `sys_tiny_url` | 32 |  | yes |  |
| `title` | Title | translated_field |  | 40 | yes |  |  |
| `view` | View | reference | `sys_ui_view` | 32 |  |  |  |

## Agent Workspace - Ribbon (3 tables)


### `sys_aw_ribbon_component` (Ribbon Component)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | UX Component | reference | `sys_ux_lib_component` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 1000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `tag` | Tag name | string |  | 255 | yes | yes |  |

### `sys_aw_ribbon_component_opt` (Ribbon Component Option)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_aw_ribbon_component` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_aw_ribbon_setting` (Ribbon Setting)

Parent table: `sys_metadata`. Scope: `global`. Fields: 15.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `attrs` | Attributes | glide_var | `sys_aw_ribbon_component_opt` | 32 |  |  |  |
| `component` | Ribbon component | reference | `sys_aw_ribbon_component` | 32 | yes |  |  |
| `experience_restricted` | Experience restricted | boolean |  | 40 |  |  | true |
| `is_inheritable` | Inherit | boolean |  | 40 |  |  | false |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_aw_ribbon_setting` | 32 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `tag` | Tag | string |  | 255 |  | yes |  |
| `width` | Width | integer |  | 40 | yes |  | 2 |
| `workspace` | Workspace | reference | `sys_aw_master_config` | 32 |  |  |  |

## Banner Announcements - NOW Experiences (3 tables)


### `sys_ux_banner_announcement` (Banner Announcement)

Parent table: `none`. Scope: `global`. Fields: 25.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `add_link` | Add a link | boolean |  | 40 |  |  | false |
| `color` | Color | choice |  | 40 |  |  | info |
| `content_position` | Content position | choice |  | 40 |  |  | start |
| `end` | End | glide_date_time |  | 40 |  |  |  |
| `group` | Groups | glide_list | `sys_user_group` | 1024 |  |  |  |
| `heading` | Heading | translated_field |  | 100 | yes |  |  |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `icon_tooltip` | Icon tooltip | translated_field |  | 40 |  |  |  |
| `link_click_behavior` | Click behavior | choice |  | 40 |  |  | same |
| `link_label` | Label | translated_field |  | 50 |  |  |  |
| `link_url` | URL | url |  | 1024 |  |  |  |
| `non_dismissible` | Non-dismissible | boolean |  | 40 |  |  | false |
| `non_stackable` | Non-stackable | boolean |  | 40 |  |  | false |
| `roles` | Roles | glide_list | `sys_user_role` | 1024 |  |  |  |
| `show_for` | Show for | choice |  | 40 |  |  | logged_in_users |
| `start` | Start | glide_date_time |  | 40 | yes |  |  |
| `summary` | Summary | translated_field |  | 200 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  |  |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_ux_banner_announcement_config` (Banner Announcement Config)

Parent table: `none`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_field |  | 3000 |  |  |  |
| `name` | Name | translated_field |  | 255 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  |  |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_ux_m2m_banner_announcement` (Banner Announcement Mapping)

Parent table: `none`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `announcement` | Announcement | reference | `sys_ux_banner_announcement` | 32 | yes |  |  |
| `announcement_config` | Announcement Config | reference | `sys_ux_banner_announcement_config` | 32 | yes |  |  |
| `order` | Order | integer |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  |  |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

## UI interactions (3 tables)


### `sys_ui_interaction` (UI interactions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 14.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `inputs` | Inputs | json |  | 8000 |  |  |  |
| `label` | Label | translated_text |  | 255 | yes |  |  |
| `on_start` | On start | string |  | 8000 |  |  |  |
| `required_builder_translations` | Required builder translations | json_translations |  | 8000 |  | yes |  |
| `required_translations` | Required translations | json_translations |  | 8000 |  | yes |  |
| `step_definitions` | Step definitions | glide_list | `sys_ui_interaction_step_definition` | 1024 |  | yes |  |
| `steps` | Steps | json |  | 8000 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  | yes | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_ui_interaction` | 32 |  |  |  |
| `type` | Type | reference | `sys_ui_interaction_type` | 32 | yes |  |  |

### `sys_ui_interaction_step_definition` (UI interaction step definition)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `associated_types` | Associated types | glide_list | `sys_ui_interaction_type` | 1024 |  |  |  |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `events` | Events | json |  | 8000 |  |  |  |
| `input_definitions` | Input definitions | json |  | 8000 |  |  |  |
| `label` | Label | translated_text |  | 255 | yes |  |  |
| `required_builder_translations` | Required builder translations | json_translations |  | 8000 |  | yes |  |
| `step_options` | Step options | json |  | 8000 |  |  |  |
| `step_type` | Step type | choice |  | 40 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `toolbox_category` | Toolbox category | choice |  | 40 | yes |  |  |

### `sys_ui_interaction_type` (UI interaction type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `label` | Label | translated_text |  | 255 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## NG shared components (2 tables)


### `sys_ux_widget` (Base UX Widget)

Parent table: `sys_metadata`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `chat_compatible` | Chat compatible | boolean |  | 40 |  |  | false |
| `component` | Component | script |  | 8000 |  |  | import {html} from 'lit'; import {AIUXWidgetElement} from '@servicenow/aiux-com |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `id` | Custom element name | string |  | 100 |  |  |  |
| `input_schema` | Input schema | json |  | 8000 |  |  |  |
| `interactive_view_compatible` | Interactive view compatible | boolean |  | 40 |  |  | false |
| `name` | Widget name | string |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `template` | Template | string |  | 8000 |  |  |  |
| `template_translations` | Template translations | json_translations |  | 8000 |  | yes |  |
| `type` | Type | string |  | 40 |  |  |  |

### `sys_ux_widget_action` (UX Widget actions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_handler` | Action handler | script |  | 8000 |  |  | (function(data) {    })(data); |
| `client_action` | Client action | boolean |  | 40 |  |  | false |
| `description` | Description | translated_text |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 |  |  |  |
| `overrides` | Overrides | reference | `sys_ux_widget_action` | 32 |  |  |  |
| `payload_schema` | Payload schema | json |  | 8000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `type` | Action type | string |  | 255 | yes |  |  |
| `widget` | Widget | reference | `sys_ux_widget` | 32 | yes |  |  |

## Polaris Menu Provider (2 tables)


### `sys_polaris_configurable_menu_item` (Unified Navigation Configurable Menu Item)

Parent table: `sys_metadata`. Scope: `global`. Fields: 10.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `application_id` | Application | reference | `sys_app_application` | 32 | yes |  |  |
| `category` | Category | string |  | 40 | yes |  |  |
| `menu_id` | Menu | reference | `sys_polaris_menu_config` | 32 | yes |  |  |
| `module_id` | Module | reference | `sys_app_module` | 32 | yes |  |  |
| `order` | Order | integer |  | 40 | yes |  | 100000 |
| `sys_domain` | Domain | domain_id |  | 32 |  |  |  |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_polaris_configurable_menu_item` | 32 |  |  |  |
| `type` | Type | choice |  | 40 |  |  | application |

### `sys_polaris_utility_menu_config` (Utility Menu Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 16.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | false |
| `condition` | Condition | string |  | 4000 |  |  |  |
| `custom_element_name` | Custom Element Name | string |  | 255 |  |  |  |
| `icon` | Icon | string |  | 40 |  |  |  |
| `id` | ID | string |  | 40 | yes |  |  |
| `label` | Label | translated_text |  | 40 | yes |  |  |
| `lit_widget` | LIT Widget | reference | `sys_ux_widget` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 1 |
| `render_before_open` | Render Before Open | boolean |  | 40 |  |  | false |
| `sys_domain` | Domain | domain_id |  | 32 |  |  |  |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  | / |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_overrides` | Overrides | reference | `sys_polaris_configurable_menu_item` | 32 |  |  |  |
| `type` | Type | choice |  | 40 | yes |  |  |
| `uri` | URL | url |  | 255 |  |  |  |
| `window_manager` | Use Window Manager | boolean |  | 40 |  |  | false |

## Process Automation Definition Shared (2 tables)


### `sys_pd_activity_type` (Activity UI Layout)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `color` | Color | color |  | 40 |  |  |  |
| `color_category` | Color Category | reference | `sys_ux_theme_property` | 32 |  |  |  |
| `default_activity_ui` | Default Activity UI | reference | `sys_playbook_experience_activity_ui` | 32 |  |  | 0f3d316cff313010667053ea793bf150 |
| `icon` | Icon | reference | `st_sys_design_system_icon` | 32 |  |  |  |
| `name` | Name | string |  | 240 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_pd_activity_type_prop` (Experience Property)

Parent table: `var_dictionary`. Scope: `global`. Fields: 2.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `model` | Model | reference | `sys_pd_activity_type` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Scoped App Client (2 tables)


### `sys_app_version` (Application Version)

Parent table: `none`. Scope: `sn_appclient`. Fields: 43.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `auto_update` | Auto-update | boolean |  | 40 |  |  | false |
| `block_install` | Block Install | boolean |  | 40 |  |  |  |
| `block_message` | Block Message | string |  | 500 |  |  |  |
| `build_version` | Build version | version |  | 40 |  |  |  |
| `compatibilities` | Compatibilities | string |  | 500 |  |  |  |
| `contains_plugins` | Contains Plugins | boolean |  | 40 |  | yes | false |
| `custom_table_count` | Custom table count | integer |  | 40 |  | yes |  |
| `delivery_source` | Delivery Source | choice |  | 40 |  | yes |  |
| `demo_data` | Has demo data | choice |  | 40 |  | yes | no_demo_data |
| `dependencies` | Dependencies | glide_list |  | 4000 |  |  |  |
| `display_message` | Display message | string |  | 128 |  |  |  |
| `hide_on_ui` | Hidden on ui | boolean |  | 40 |  |  | false |
| `indicators` | Application indicators | string |  | 1024 |  | yes |  |
| `installed_as_dependency` | Installed via Dependency | boolean |  | 40 |  |  | false |
| `is_store_app` | Is Store App | boolean |  | 40 |  |  | false |
| `lob` | LOBs | string |  | 256 |  | yes |  |
| `logo` | Logo | string |  | 40 |  |  |  |
| `manifest` | Manifest | string |  | 4096000 |  |  |  |
| `name` | Name | string |  | 100 |  |  |  |
| `needs_app_engine_licensing` | Needs app engine licensing | boolean |  | 40 |  | yes |  |
| `number` | Number | string |  | 40 |  |  |  |
| `price_type` | Price type | choice |  | 40 |  | yes |  |
| `publish_date` | Published | glide_date_time |  | 40 |  |  |  |
| `remote_application` | Remote Application | reference | `sys_remote_app` | 32 |  |  |  |
| `repo_latest_updated_time` | Repo latest updated time | string |  | 40 |  |  |  |
| `scope` | Scope | string |  | 20 |  |  |  |
| `short_description` | Short description | string |  | 500 |  |  |  |
| `source_app_id` | Source App Id | string |  | 32 |  |  |  |
| `store_application` | Store Application | reference | `sys_store_app` | 32 |  |  |  |
| `store_latest_updated_time` | Store latest updated time | string |  | 40 |  |  |  |
| `sys_code` | Code | string |  | 100 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `title` | Title | string |  | 160 |  |  |  |
| `uninstall_blocked` | Uninstall blocked | boolean |  | 40 |  |  | false |
| `upload_info` | Upload info | string |  | 512 |  |  |  |
| `vendor` | Vendor | string |  | 40 |  |  |  |
| `vendor_key` | Vendor key | string |  | 40 |  |  |  |
| `version` | Version | version |  | 40 |  |  |  |

### `sys_store_app` (Store Application)

Parent table: `sys_scope`. Scope: `sn_appclient`. Fields: 40.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `apps_in_jumbo` | Apps in jumbo | string |  | 4096 |  | yes |  |
| `assigned_build_version` | Assigned Build version | version |  | 40 |  |  |  |
| `assigned_version` | Assigned version | version |  | 40 |  |  |  |
| `auto_update` | Auto update | boolean |  | 40 |  |  | false |
| `batch_install_plan` | Batch Installation Plan | reference | `sys_batch_install_plan` | 32 |  | yes |  |
| `build_version` | Build version | version |  | 40 |  |  |  |
| `compatibilities` | Compatibilities | string |  | 500 |  |  |  |
| `conditional_content` | Contains conditional content | boolean |  | 40 |  | yes |  |
| `contains_plugins` | Contains Plugins | boolean |  | 40 |  | yes | false |
| `custom_table_count` | Custom table count | integer |  | 40 |  | yes |  |
| `customization` | Customization | reference | `sys_app_customization` | 32 |  | yes |  |
| `demo_data` | Demo data | choice |  | 40 |  | yes | no_demo_data |
| `dependencies` | Dependencies | glide_list |  | 4000 |  |  |  |
| `display_message` | Display message | string |  | 128 |  |  |  |
| `hide_on_ui` | Hidden on ui | boolean |  | 40 |  |  | false |
| `hosted_plugins` | Contains hosted plugins | boolean |  | 40 |  |  |  |
| `indicators` | Application indicators | string |  | 1024 |  | yes |  |
| `install_date` | Install date | glide_date_time |  | 40 |  |  |  |
| `installation_info` | Installation details | string |  | 1024 |  | yes |  |
| `installed_as_dependency` | Installed via Dependency | boolean |  | 40 |  |  | false |
| `is_store_app` | Is Store App | boolean |  | 40 |  |  | false |
| `last_installed_from` | Last Installed From | choice |  | 40 |  | yes |  |
| `latest_version` | Latest version | version |  | 40 |  |  |  |
| `license_definition` | License Definition | reference | `sys_app_license_defn` | 32 |  |  |  |
| `lob` | LOBs | string |  | 256 |  | yes |  |
| `needs_app_engine_licensing` | Needs app engine licensing | boolean |  | 40 |  | yes |  |
| `optional_apps_available` | Optional apps available | boolean |  | 40 |  | yes | false |
| `parent_app` | Parent App | reference | `sys_store_app` | 32 |  | yes |  |
| `price_type` | Price type | choice |  | 40 |  | yes |  |
| `products` | Products | string |  | 4096 |  |  | [] |
| `repo_latest_updated_time` | Repo latest updated time | string |  | 40 |  |  |  |
| `shared_internally` | Shared Internally | boolean |  | 40 |  |  | false |
| `static_content` | Static content | boolean |  | 40 |  |  | true |
| `store_latest_updated_time` | Store latest updated time | string |  | 40 |  |  |  |
| `sys_code` | Code | string |  | 100 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `uninstall_blocked` | Uninstall blocked | boolean |  | 40 |  |  | false |
| `update_available` | Update Available | boolean |  | 40 |  |  | false |
| `update_date` | Update date | glide_date_time |  | 40 |  |  |  |
| `upload_info` | Upload info | string |  | 512 |  |  |  |

## Sitemap Generator (2 tables)


### `sys_ux_seo_sitemap_config` (UX Sitemap Configuration)

Parent table: `none`. Scope: `sn_ux_seo_sitemap`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `description` | Description | string |  | 60 |  |  |  |
| `name` | Sitemap Name | string |  | 40 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_ux_sitemap_definition` (UX Sitemap Definition)

Parent table: `none`. Scope: `sn_ux_seo_sitemap`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `script` | Script | script |  | 65000 |  |  |  |
| `sitemap_config` | SEO Sitemap Config | reference | `sys_ux_seo_sitemap_config` | 32 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `type` | Type | string |  | 40 |  |  | static |
| `xml` | Static XML | xml |  | 65000 |  |  |  |

## UX ATF Action (2 tables)


### `sys_ux_atf_action` (UX ATF Action)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `action_name` | Action Name | string |  | 4000 | yes |  |  |
| `action_type` | Action Type | choice |  | 40 | yes |  | driver |
| `component` | Component | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `description` | Description | translated_text |  | 1000 | yes |  |  |
| `label` | Label | translated_field |  | 100 | yes |  |  |
| `params` | Parameters | json |  | 4000 |  |  |  |
| `returns` | Returns | json |  | 4000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_uxf_snapshot` (UXF Snapshot)

Parent table: `none`. Scope: `global`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `client_json` | Client JSON | json |  | 8000 |  | yes |  |
| `hash` | Hash | string |  | 40 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `test_step` | Test Step | reference | `sys_atf_step` | 32 | yes | yes |  |
| `url` | Page URL | url |  | 8000 | yes | yes |  |
| `version` | Version | string |  | 40 |  | yes |  |

## UX Framework Dynamic Route (2 tables)


### `sys_ux_dynamic_route_config` (Route Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 255 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

### `sys_ux_dynamic_route_mapping` (Route Mapping)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `param_payload` | Parameter payload | json |  | 4000 |  |  | {    "route" : "record",    "targetRoute": "",    "fields": {"table":"{{table}}" |
| `route_config` | Route configuration | reference | `sys_ux_dynamic_route_config` | 32 |  |  |  |
| `source_component` | Source component | string |  | 255 |  |  |  |
| `sys_domain` | Domain | domain_id |  | 32 |  |  | global |
| `sys_domain_path` | Domain Path | domain_path |  | 255 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | table_name |  | 80 |  |  |  |

## UX Framework User Criteria (2 tables)


### `sys_ux_criteria_m2m_exclusion` (User Criteria Exclusions)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Audience | reference | `sys_ux_applicability` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `user_criteria` | Cannot Read | reference | `user_criteria` | 32 |  |  |  |

### `sys_ux_criteria_m2m_inclusion` (User Criteria Inclusion)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Audience | reference | `sys_ux_applicability` | 32 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `user_criteria` | Can Read | reference | `user_criteria` | 32 |  |  |  |

## Usage Insights Commons (2 tables)


### `sys_uxa_component_configs` (UXA Component Configs)

Parent table: `none`. Scope: `sn_uxa_commons`. Fields: 11.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `additional_filters` | Additional Filters | json |  | 4000 |  |  |  |
| `channel` | Channel | string |  | 40 |  |  |  |
| `component_id` | Component Id | string |  | 32 |  |  |  |
| `default_filters` | Default Filters | json |  | 4000 |  |  |  |
| `source_type` | Source Type | string |  | 40 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

### `sys_uxa_filters` (UXA Filters)

Parent table: `none`. Scope: `sn_uxa_commons`. Fields: 13.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `custom_property` | Custom Property | boolean |  | 40 |  |  |  |
| `filter_id` | Filter Id | string |  | 40 |  |  |  |
| `filter_type` | Filter Type | integer |  | 40 |  |  |  |
| `label` | Label | translated_text |  | 40 |  |  |  |
| `params` | Params | json |  | 4000 |  |  |  |
| `source_type` | Source Type | string |  | 40 |  |  |  |
| `static_items` | Static Items | json |  | 4000 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

## @servicenow/sn-component-builder (1 tables)


### `sys_cb_metadata` (Component Builder Metadata)

Parent table: `sys_metadata`. Scope: `sn_cmpnt_builder`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | Component | reference | `sys_uib_toolbox_component` | 32 | yes |  |  |
| `macroponent` | Macroponent | reference | `sys_ux_macroponent` | 32 | yes |  |  |
| `preview_image` | Preview Image | image |  | 500 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `usage_guidelines` | Usage Guidelines | translated_text |  | 4000 |  |  |  |

## AI Search (1 tables)


### `sys_ux_search_result_component` (Search Result Component)

Parent table: `none`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `component` | Component | string |  | 100 |  |  |  |
| `properties` | Properties | json |  | 4000 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

## Agent Workspace - Global Search (1 tables)


### `sys_aw_global_search_config` (Workspace Global Search Configuration)

Parent table: `sys_metadata`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `default` | Default | boolean |  | 40 |  | yes | false |
| `name` | Name | string |  | 40 | yes |  |  |
| `recent_items_count` | Recent items count | integer |  | 40 |  |  | 5 |
| `recent_terms_count` | Recent terms count | integer |  | 40 |  |  | 5 |
| `recent_ttl_in_days` | Recent TTL (days) | integer |  | 40 |  |  | 30 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `tab_drilldown_items_per_page` | Tab drilldown items per page | integer |  | 40 |  |  | 20 |
| `tab_overview_items_per_section` | Tab overview items per section | integer |  | 40 |  |  | 10 |

## Agent Workspace - Highlighted Values (1 tables)


### `sys_ux_m2m_highlighted_value_config` (Sys Ux M2m Highlighted Value Config)

Parent table: `sys_metadata`. Scope: `global`. Fields: 4.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `highlighted_value` | Highlighted Value | reference | `sys_highlighted_value` | 32 |  |  |  |
| `highlighted_value_config` | Ux Highlighted Value Configuration | reference | `sys_ux_highlighted_value_config` | 32 |  |  |  |
| `order` | Order | integer |  | 40 |  |  | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## CSS Theme support - core (1 tables)


### `sys_ui_theme` (Theme)

Parent table: `sys_metadata`. Scope: `global`. Fields: 6.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `base_theme` | Base Theme | reference | `sys_ui_base_theme` | 32 |  |  |  |
| `css` | CSS | string |  | 65000 |  |  |  |
| `device` | Device | string |  | 40 |  |  | browser |
| `name` | Name | translated_field |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## ES Latest Legacy Support (1 tables)


### `sys_es_latest_script` (ES Latest Script)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `id` | ID | document_id |  | 32 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `table` | Table | table_name |  | 80 | yes |  |  |
| `use_es_latest` | Use es latest | boolean |  | 40 |  |  | true |

## Flow Designer - Flow Engine (1 tables)


### `sys_pd_snapshot_chunk` (Process Definition Snapshot Chunk)

Parent table: `none`. Scope: `global`. Fields: 8.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `data` | Data | string |  | 1000000 |  | yes |  |
| `document_id` | Document ID | reference | `sys_pd_snapshot` | 32 |  | yes |  |
| `field` | Field | string |  | 40 |  | yes |  |
| `length` | Length | integer |  | 40 |  | yes |  |
| `position` | Position | integer |  | 40 |  | yes |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## Glide Metadata (1 tables)


### `sys_metadata_link` (Metadata Snapshot)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `directory` | Directory | string |  | 40 |  |  |  |
| `documentkey` | Document Key | char |  | 32 |  |  |  |
| `payload` | Payload | string |  | 4096000 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `tablename` | Table Name | string |  | 80 |  |  |  |

## Glide Metadata Delete (1 tables)


### `sys_metadata_delete` (Deleted Application File)

Parent table: `sys_metadata`. Scope: `global`. Fields: 7.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `sys_audit_delete` | Audit deleted | reference | `sys_audit_delete` | 32 |  |  |  |
| `sys_db_object` | Table name | reference | `sys_db_object` | 80 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_metadata` | Metadata id | string |  | 32 |  |  |  |
| `sys_parent` | Parent | reference | `sys_metadata` | 32 |  |  |  |
| `sys_scope_delete` | Deleted application | reference | `sys_metadata_delete` | 32 |  |  |  |
| `sys_update_version` | Version | reference | `sys_update_version` | 32 |  |  |  |

## Schema for contextual security (1 tables)


### `sys_security_type` (Type)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `description` | Description | string |  | 4000 |  |  |  |
| `name` | Name | string |  | 80 | yes |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## System (apps/system2) (1 tables)


### `sys_upgrade_history_log` (Upgrade Details)

Parent table: `none`. Scope: `global`. Fields: 32.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `application_category` | Product category | string |  | 255 |  |  |  |
| `auto_resolved_from_id` | Auto resolved from | document_id |  | 32 |  |  |  |
| `change_type` | Change type | choice |  | 40 |  |  | not_evaluated |
| `changed` | Changed by vendor | boolean |  | 40 |  |  | true |
| `claim_status` | Claim Status | string |  | 255 |  | yes | n/a |
| `comments` | Comment | string |  | 4000 |  |  |  |
| `disposition` | Disposition | integer |  | 40 |  |  | 1 |
| `file_name` | File name | string |  | 255 |  |  |  |
| `file_path` | File path | string |  | 2000 |  |  |  |
| `load_duration` | Load duration | integer |  | 40 |  |  |  |
| `order` | Order | integer |  | 40 |  |  |  |
| `payload` | Payload | string |  | 1024000 |  |  |  |
| `payload_diff` | File differences | html |  | 1024000 |  |  |  |
| `plugin` | Plugin | string |  | 255 |  |  |  |
| `reason` | Reason | string |  | 255 |  |  |  |
| `replace_on_upgrade` | Marked as replace on upgrade | boolean |  | 40 |  |  | false |
| `resolution_status` | Resolution | choice |  | 40 |  |  | not_reviewed |
| `resolved_from_table` | Resolved from table | string |  | 100 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_recorded_at` | Recorded at | counter |  | 40 |  | yes | javascript:GlideCounter.next('sys_upgrade_history_log') |
| `sys_source_table` | Table | reference | `sys_app_file_type` | 32 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `target_name` | Target name | string |  | 250 |  |  |  |
| `target_state` | Target state | choice |  | 40 |  |  | active |
| `type` | Type | string |  | 40 |  |  |  |
| `type_priority` | Priority | integer |  | 40 |  |  | 5 |
| `update_set` | Update set | reference | `sys_update_set` | 32 |  |  |  |
| `upgrade_history` | Upgrade history | reference | `sys_upgrade_history` | 32 |  |  |  |

## System (apps/system_upgrade) (1 tables)


### `sys_upgrade_history` (System Upgrades)

Parent table: `none`. Scope: `global`. Fields: 37.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `added` | Inserted | integer |  | 40 |  |  |  |
| `auto_resolved` | Auto resolved | integer |  | 40 |  |  |  |
| `changes_applied` | Changes applied | integer |  | 40 |  |  |  |
| `changes_processed` | Changes processed | integer |  | 40 |  |  |  |
| `changes_skipped` | Changes skipped | integer |  | 40 |  |  |  |
| `copies_to_review` | Copies to review | integer |  | 40 |  |  |  |
| `deleted` | Deleted | integer |  | 40 |  |  |  |
| `document_id` | Document ID | document_id |  | 32 |  |  |  |
| `document_table_name` | Document Table Name | table_name |  | 80 |  |  |  |
| `from_version` | From | string |  | 100 |  |  |  |
| `history_type` | History Type | choice |  | 40 |  |  | plugin |
| `optimization_mode` | Optimization Mode | choice |  | 40 |  |  | none |
| `skipped` | Skipped | integer |  | 40 |  |  |  |
| `skipped_and_different` | Skipped and different | integer |  | 40 |  |  |  |
| `skipped_and_not_different` | Skipped and not different | integer |  | 40 |  |  |  |
| `skipped_apply_once` | Skipped apply once | integer |  | 40 |  |  | 0 |
| `skipped_error` | Skipped error | integer |  | 40 |  |  |  |
| `skipped_manual_merge` | Skipped manual merge | integer |  | 40 |  |  |  |
| `summary` | Total | integer |  | 40 |  |  |  |
| `summary_complete_status` | Summary Complete Status | choice |  | 40 |  |  | waiting |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `task_board` | Task Board | reference | `vtb_board` | 32 |  |  |  |
| `to_version` | To | string |  | 100 |  |  |  |
| `tracker` | Tracker | reference | `sys_execution_tracker` | 32 |  |  |  |
| `unchanged` | Unchanged | integer |  | 40 |  |  |  |
| `update_set` | Update set | reference | `sys_update_set` | 32 |  |  |  |
| `updated` | Updated | integer |  | 40 |  |  |  |
| `updated_and_different` | Updated and different | integer |  | 40 |  |  |  |
| `updated_and_not_different` | Updated and not different | integer |  | 40 |  |  |  |
| `upgrade_finished` | Upgrade finished | glide_date_time |  | 40 |  |  |  |
| `upgrade_plan_history` | Upgrade Plan | reference | `sys_upgrade_plan_history` | 32 |  |  |  |
| `upgrade_started` | Upgrade started | glide_date_time |  | 40 |  |  |  |

## UX List Configurations (1 tables)


### `sys_ux_applicability_m2m_list` (List Applicability)

Parent table: `sys_metadata`. Scope: `global`. Fields: 5.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `active` | Active | boolean |  | 40 |  |  | true |
| `applicability` | Applicability | reference | `sys_ux_applicability` | 32 |  |  |  |
| `list` | List | reference | `sys_ux_list` | 32 |  |  |  |
| `order` | Order [DO NOT USE] | integer |  | 40 |  |  | 0 |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |

## UX Metrics (1 tables)


### `sys_ux_metrics_app` (UX Metrics Applications)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `app_name` | Application Name | string |  | 40 | yes |  |  |
| `app_type` | Application Type | string |  | 40 | yes |  |  |
| `channel` | Analytics Channel | choice |  | 40 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |

## UX Unified Cache (1 tables)


### `sys_ux_unified_cache_version` (UX Unified Cache Version)

Parent table: `sys_metadata`. Scope: `global`. Fields: 3.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `table` | Table | string |  | 255 | yes |  |  |
| `version` | Version | string |  | 50 | yes |  |  |

## UX User Override (1 tables)


### `sys_ux_user_override` (UX User Override)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `category` | Category | choice |  | 40 |  |  | shortcut |
| `overrides` | Overrides | json |  | 4000 | yes |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `user` | User | reference | `sys_user` | 32 | yes |  |  |

## Usage Insights (1 tables)


### `sys_uxa_stats` (Sys Uxa Stats)

Parent table: `none`. Scope: `global`. Fields: 9.

| Field | Label | Type | Reference | Max length | Mandatory | Read only | Default |
|---|---|---|---|---|---|---|---|
| `key` | Key | string |  | 100 |  |  |  |
| `node_id` | Node ID | string |  | 200 |  |  |  |
| `sys_created_by` | Created by | string |  | 40 |  |  |  |
| `sys_created_on` | Created | glide_date_time |  | 40 |  |  |  |
| `sys_id` | Sys ID | GUID |  | 32 |  |  |  |
| `sys_mod_count` | Updates | integer |  | 40 |  |  |  |
| `sys_updated_by` | Updated by | string |  | 40 |  |  |  |
| `sys_updated_on` | Updated | glide_date_time |  | 40 |  |  |  |
| `value` | Value | string |  | 1000 |  |  |  |
