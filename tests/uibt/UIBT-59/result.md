# UIBT-59 UI action as a workspace button

Status: **PASS** (Q, R ran; I not run). The button is NOT limited to the test workspace: see below.

Files: `../UIBT-56/write-actions-stepA.js`, `records-readback.json`.

## Written by us
`sys_ui_action` "UIBM T59 UI Action": `table` = `incident`, `form_button_v2` = `true`, `format_for_configurable_workspace` = `true`, `client` = `true`, `client_script_v2` = `function onClick(g_form) { g_form.addInfoMessage(...) }`, `condition` = `current.short_description.startsWith('UIBM T56')`, all classic flags `false`, `show_insert` = `false`.

## Written by the platform on insert
`sys_ux_form_action` (`action_type` = `ui_action`, `table` = `incident`, `specificity` = 20) and `sys_ux_form_action_layout_item` (`order` = 700, `color` = `secondary`). When the layout of UIBT-56 was inserted later, the platform linked this item by itself.

## Runtime
- The button showed on the test incident BEFORE any `sys_ux_form_action_layout` existed. Click: info message "UIBM T59 clicked on INC0010094".
- It also shows on the test incident in "UIBM GlobalApp WS" (a workspace with no `actionConfigId` property) and in Service Operations Workspace. It shows on no other incident (condition).

## Deviations from the chapter
- 10.10.1 / 10.16: "In a custom workspace with no action configuration, a ticked UI action does not render" is NOT true on this instance (UI Builder 30.1.12): the UI action rendered in a workspace without `actionConfigId` and without any layout.
- 18.13.8 lists `sys_ux_form_action` + layout item as rows to generate: the Table API insert of the UI action makes both.
- A UI action button cannot be limited to one experience by action configuration; only its condition limits it. (We did not change any existing UI action.)

## sys_ids
UI action `6381b484209d4c0b9b2d5e3354afe67e`; form action (platform) `5872514683f49310d6401665eeaad3a9`; layout item (platform) `5c72514683f49310d6401665eeaad3ba`; link row (platform) `fda2158683f49310d6401665eeaad332`.
