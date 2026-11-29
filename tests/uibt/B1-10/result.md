# B1-10 Presets and bundles (sweep S3-layout, 2026-11-28, UI Builder 30.1.12, dev435256)

Status: DONE (8 of 8 steps; "Reset" and "Unbind" are not labels of the 30.1.12 editor, see below).
Page: "UIBM S10 b10 Presets", `/now/uibm-s10/b10`. `sys_ux_macroponent` ff6f2ca9bd421c82dfdfbb83b0138775,
`sys_ux_screen` 19d8d4f6be7bfaa1a81d25b4ca456d9f, `sys_ux_app_route` d494fd0e689aedf530a750a2e2dc9b43.
The empty page came from the Table API (S3-layout-experience/build-browser.js). All content below was made with clicks.
Each file `NN-b10-*.json` is the `sys_ux_macroponent` row after one Save (JSON fields parsed).

| Step | Editor action | What the Save wrote (diff against the step before) | File |
|---|---|---|---|
| 0 | start | empty `composition`, `bundles` = "" | 00-b10-start.json |
| 1 | Add content > Form. The dialog "Select configuration for Form Default" opened; kept "Apply default configuration with added URL parameters" (11 parameters). | `bundles` = `[{"definitionId":"d6c0f4f531825510f8773d3775164e01","instanceId":"_1","name":"Form 1","useByReference":false}]`. 7 nodes, each with `bundleLink` `{bundleInstanceId:"_1", elementType:"root" or "member", originalElementId}`. Roots: `form_default`, `domain_form_layout`. Members: `modalcontainerviewport` (original id `modalContainerViewport`), `reference_info_popover` and its 3 children. 6 of the 7 nodes have `preset` `{controllerElementId:"record", id:<sys_ux_component_preset sys_id>}`; 3 of them (`form_default`, `domain_form_layout`, `modalcontainerviewport`) also have `disabledEventTargetIds:[]`, the popover and its two preset children do not. `reference_info_content` has `preset` null. `data` gets the controller `record` (definition 029f04e053610110ac9bddeeff7b1294, type `CONTROLLER`) with `bundleLinks` `[{bundleInstanceId:"_1", elementType:"controller", originalElementId:"record"}]`; each target of its 5 event mappings has `bundleLinks` `[{bundleInstanceId:"_1", elementType:"eventMappingTarget"}]`. `props` gets 11 entries. `sys_ux_app_route.fields` = `table,sysId`, `optional_parameters` = the other 9. The builder wrote test values `{"table":"task","sysId":"08a027f0..."}` into the screen row of `sys_uib_screen_test_values`. | 01-b10-form-added.json |
| 2 | Override: Configure > Related Lists (a preset pill `record ... lists`) > pencil icon > typed `[]`. | One new key in `propertyValues` of the node: `"relatedLists":{"type":"JSON_LITERAL","value":"[]"}`. Nothing else. `preset` is unchanged. The value is the typed text (a string), not an array. | 02-b10-override-property.json |
| 3 | Events tab > circle-slash icon on the preset event "Add AI Decorations". | `preset.disabledEventTargetIds` = `["c3e3e028ad529fed7925788722f1cc7c"]`. Nothing else. | 03-b10-disable-event.json |
| 4 | Reset: hover the overridden field > wand icon, tooltip "Reapply preset value". | The key `relatedLists` is gone from `propertyValues`. `disabledEventTargetIds` keeps its entry. | 04-b10-reapply-preset-value.json |
| 5 | Preset box > "Remove current preset" (no confirm dialog). | `preset` = `null` (the `disabledEventTargetIds` entry is lost with it). `propertyValues` grows from 10 keys to 36 keys: every property that the preset supplied becomes a `JSON_LITERAL` with the sample value the stage showed ("Example Section", `fields`, `sections`, ...). `bundleLink` stays. `bundles` stays. The controller `record` stays in `data`. | 05-b10-remove-preset.json |
| 6 | Add content > Record list. No dialog. | `bundles` gets `{"definitionId":"69785d8f4725211030576848946d43e3","instanceId":"_2","name":"Record list 1","useByReference":false}`. Root `list_bundle` (a container, `preset` null). Members: `list_viewport_modal`, `record_list_header_1`, `resizable_panes_1` (children `presentational_list_1`, `list_panel_viewport`), `pagination_control_1`, `record_list_footer_container_1` (child `view_all_link_1`). `data` gets `list_controller` (definition 5865e308432021105571609dc7b8f23b). `props` and the route do not change. | 06-b10-record-list-added.json |
| 7 | "Unbind": select Pagination control > preset box > "Remove current preset". | Only that node: `preset` = `null` and 20 literal `propertyValues`. `bundleLink` stays (`elementType` `member`). `bundles` does not change. | 07-b10-list-member-preset-removed.json |
| 8 | Delete Pagination control (dialog: "Pagination control is part of a bundle. Deleting it might break the functionality of the other components within the bundle."). | The node and its layout item are gone. `bundles` does not change. | 08-b10-list-member-deleted.json |

## What the editor offers
- The bundle panel has "View bundle content (N)" with one button, "Delete all bundle content". There is no "unbind" action. The tree menu of a member has Add before, Add after, Duplicate, Rename, Delete.
- There is no "Reset component" button. The per-property reset is the wand icon "Reapply preset value". The field toolbar has three icons: wand (preset value), pencil (static value), data (bind data).

## Deviations from the monograph
- F-EDT-137: `instanceId` is `"_1"`, not `"form_1"`, and the entry has a `name` key ("Form 1").
- F-EDT-138: `instanceId` is `"_2"` and the name is "Record list 1".
- F-EDT-133: confirmed and made exact. An override is one more key in `propertyValues` next to `preset`. The node key `overrides` is not used for this.
- F-EDT-134: no "Reset component" seen; "Reapply preset value" removes the `propertyValues` key.
- F-EDT-135: `preset` becomes `null`, and the builder also writes every former preset property as a literal (36 keys).
- F-EDT-136: confirmed. The switch writes a target id into `preset.disabledEventTargetIds`.
- F-EDT-139: now observed (steps 7 and 8).

Not tested: re-enable of the event; what the id c3e3e028... points to (not a `sys_metadata` row found by sys_id); "Use preset" after a removal.
