# UIBS-25: Other builders — result

Status: PARTIAL (3 of 7 builders: controller, preset, component). Run 2026-11-28, about 18:03 to 18:07 Denver time, admin, UI Builder 30.1.12, Global scope.
Not done: App Engine Studio workspace and portal, Workspace Builder edit, guided tour, the Admin Center of Service Operations Workspace (time, and the session ended at 18:12).
Files: `controller-*.json`, `preset-*.json`, `component-*.json`.

## Create > Controller
Dialog "Create a controller": Name, Description. Create opens `/now/builder/ui/controller/<sys_ux_controller sys_id>` with a guided tour pop-up. The editor has "Data and scripts" on the left, the views "Available data" and "Output values", and on the right "Controller configuration" with the tabs Inputs, Outputs, Events.

| Step | Rows and fields |
|---|---|
| Create | `sys_ux_controller` `c70db11283b05710d6401665eeaad398` (`name`, `controller_macroponent`, `controller_config_guidance` `{}`); `sys_ux_macroponent` `4f0db11283b05710d6401665eeaad38f` (`category` `controller`, `extends` empty, no content fields yet); `sys_uib_screen_test_values` (`macroponent` set, `screen` empty, `macroponent_config` `{"mcpTestValues":{},"dataTestValues":{}}`) |
| Inputs > Properties + Add > Add property > String > Save (dialog) | after Save: `sys_ux_macroponent.props` = one entry `{"name":"string1","label":"String 1","fieldType":"string","valueType":"string","mandatory":false,"readOnly":false,"selectable":false,"disabled":false,"icon":"text-outline","description":"","typeMetadata":{"translatable":true}}` |
| Outputs > Output Property Mappings + Add > + Add (default name) > Save (dialog) | after Save: `sys_ux_macroponent.output_prop_mapping` = `{"newOutputPropMapping1":null}` |
| Save | also writes `composition` `[]`, `data` `[]`, `layout` (flex, `version` 3.0.0), `bundles` `[]`, `state_properties` `[]`, `internal_event_mappings` `{}` |

The Settings view of a controller ("Controller settings") has Name, Description and "Property Defaults" with a field "Input Property Defaults" that showed `{"propMapping":{}}`. It was not changed, so its field was not proven (the name suggests `controller_config_guidance`).

## Create > Preset
Dialog "Create a preset": Name, Component (search list of components), Controller (search list), Description. Create opens `/now/builder/ui/preset/<sys_id>` with a guided tour pop-up (left: the controller with its inputs as test values; middle: "Data preview"; right: the component's Configure and Events tabs).
Rows: one `sys_ux_component_preset` `22ad3d5283b05710d6401665eeaad321`: `name`, `component` = `d37ce8abca89d02905fed903c8e34d8e` (Button macroponent), `controller` = the `sys_ux_controller`, `is_repeater` false, `is_repeated_element` false, `allow_extended_component` false, `required_translations` `[ ]`. No other row. No property was configured.

## Create > Component
Dialog "Tell us about your component": Name, Categories ("We suggest adding up to two categories"), Description, Icon. Create opens `/now/builder/ui/component/<sys_ux_macroponent sys_id>` with a guided tour pop-up. The editor adds the blocks "Properties and policy" (Component properties, Configuration panel policy) and "Events" (Dispatched events with two entries: Open or close modal dialog, Open page or URL) on the left.
Rows at Create:
- `sys_ux_macroponent` `52edb99283b05710d6401665eeaad3a6`: `category` `component`, `associated_types` `d8899a0473000010f7353c78caf6a750`, `dispatched_events` = two shipped events (`882eed40…`, `8b82bf18…`), `disable_auto_reflow` true, `layout` flex `version` 3.1.0
- `sys_uib_toolbox_component` `9eed3d9283b05710d6401665eeaad3f8`: `label`, `macroponent`, `icon` `Puzzle`, `order` 0, `internal_component` false, `external_configuration_sources` = `[{"label":"Edit component","type":"URL","configProperties":{"url":"/now/builder/ui/component/<sys_id>"}}…]`
- `sn_ui_builder_props_config` `12ed3d9283b05710d6401665eeaad3fd`: `name`, `target_table` `sys_ux_macroponent`, `target` = the macroponent, `icon`, `active`
- `sys_uib_screen_test_values` (`macroponent` set, `{"mcpTestValues":{},"dataTestValues":{}}`)
No property and no output was added to the component.

## Open points

| Tag | Statement in the monograph | What the builder wrote | Settled |
|---|---|---|---|
| U-0294 (ch07) | "The field `sys_ux_macroponent.output_prop_mapping` "maps internal binding values to external API". …" | The controller editor writes it: tab Outputs, "Output Property Mappings". A new mapping with no value is `{"<name>":null}`. A component built in UI Builder was created, but no output was set on it, and the component editor showed no Outputs tab on its first screen. | partly |
| U-0345 (ch08) | "We did not create any of these through the builder on the instance, except the experiences in chapter 3." | Controller, preset and component were created through the builder; rows above. | partly (3 kinds) |
| U-0793 (ch17a, F-HOME-017) | "Create: Controller: Records: see Chapter 8. Not yet observed by our tests" | 3 rows at Create. | yes |
| U-0794 (ch17a, F-HOME-018) | "Create: Preset: Records: see Chapter 8. Not yet observed" | 1 row at Create. | yes |
| U-0806 (ch17a, F-EXP-027) | "Workspace from App Engine Studio: … Not yet observed" | Not tested. | no |
| U-0807 (ch17a, F-EXP-028) | "Portal from App Engine Studio: … Records: not yet observed" | Not tested. | no |
| U-0961 (ch17b, F-EDT-325) | "Script for a preset: The choices of `sys_ux_client_script.target` are `macroponent`, `preset` and `controller_preset`. …" | Not tested (no script was added to the preset). | no |
| U-0985 (ch17b, F-EDT-399) | "Custom controller: A `sys_ux_controller` row with `controller_macroponent`. The macroponent has `category` `controller` or …" | Confirmed for a builder-made controller: `category` = `controller`. | yes |
| U-0998 (ch17c, F-WSP-006) | "Workspace from App Engine Studio or Workspace Builder: …" | Not tested. | no |
| U-0999 (ch17c, F-WSP-007) | "Lists made by the wizard: …" | Not tested. | no |
| U-1000 (ch17c, F-WSP-008) | "Edit a workspace in Workspace Builder: …" | Not tested. | no |
| U-1010 (ch17c, F-WSP-045) | "Guided tour on a workspace page: …" | Not tested. (UI Builder itself opens guided tours in the controller, preset and component editors; closing one asks "Do you want to stop this tour from auto launching again?".) | no |
| U-1020 (ch17c, F-WSP-064) | "Service Operations Workspace Admin Center: …" | Not tested. | no |

## Records
"UIBM T25 Controller": `sys_ux_controller` `c70db11283b05710d6401665eeaad398`, macroponent `4f0db11283b05710d6401665eeaad38f`, test values `470d351283b05710d6401665eeaad3f5`. "UIBM T25 Preset": `22ad3d5283b05710d6401665eeaad321`. "UIBM T25 Component": macroponent `52edb99283b05710d6401665eeaad3a6`, toolbox row `9eed3d9283b05710d6401665eeaad3f8`, props config `12ed3d9283b05710d6401665eeaad3fd`, test values `56edb99283b05710d6401665eeaad3ac`.
