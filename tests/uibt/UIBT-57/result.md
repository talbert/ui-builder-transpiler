# UIBT-57 UXF client action to a page event (set F)

Status: **PASS** (Q, R and both N ran; I not run)

Files: `../UIBT-56/write-actions-stepA.js`, `../UIBT-56/write-actions-stepB.js`, `records-readback.json`.

## Written by us
1. `sys_ux_event` `UIBM_T57_CLICKED` (props `sysId`, `table`).
2. Page = "UIBM T50 Record Default" (`40489ba3bf854b7f80a5e72f910476ed`): `handled_events` got the event sys_id appended; `internal_event_mappings` got the key `global.UIBM_T57_CLICKED` with one `CLIENT_SCRIPT` target; a `sys_ux_client_script` "UIBM T57 handler" that emits `NOW_UXF_PAGE#ADD_NOTIFICATIONS` with the payload as text.
3. `sys_declarative_action_payload_definition` "UIBM T57 Payload": `action_key` = `UIBM_T57_ACTION`, `applicable_to` = Form, `payload_template` = `{ "table": "{{table}}", "sysId": "{{sysId}}" }`, `payload_field_table` as in the chapter.
4. `sys_declarative_action_assignment` "UIBM T57 Event": model Form, `incident`, `action_bar`, `uxf_client_action`, `client_action` = row 3, same record condition as T56.
5. `sys_ux_addon_event_mapping`: `parent_macroponent` = the page, `source_element_id` = `ui_action_bar`, `source_da` = row 4, `target_event` = row 1, `MAP_CONTAINER` with two `EVENT_PAYLOAD_BINDING` entries.
6. Link row to the layout of UIBT-56.

## Written by the platform on the Table API insert
- Two `sys_declarative_action_payload_field` rows (`table`, `sysId`; `default_value` = the token, `internal_type` = `string`, `max_length` = `100`, `configurable` = `true`, `model` and `model_id` = the definition, `name` = `var__m_sys_declarative_action_payload_field_<definition sys_id>`).
- One `sys_declarative_action_payload_mapping`: `payload_map` = `table={{table}}^sysId={{sysId}}^EQ`, `label` = `UIBM T57 Payload 360935e9534723003eddddeeff7b127d`.
- `sys_ux_form_action` + `sys_ux_form_action_layout_item` for the assignment (as in UIBT-56). `specificity` = 21.

## Runtime
"UIBM T57 Event" shows on the test incident. Click shows the notification `UIBM T57 event handled: {"sysId":"0c67638008004b1ea9921d75c2d0e855","table":"incident","__uxfCompositio...`. So the payload reached the page event and the client script.

N1 (mapping `active` = `false`): the button still shows; a click does nothing; no console message.
N2 (mapping active, `source_element_id` = `uibm_wrong_bar`): the button shows; a click does nothing; no console message.
Mapping restored to `ui_action_bar`, active.

## Deviations from the chapter (18.6.6)
- Rows 4 and 5 (payload field rows and mapping row) ARE made on a plain Table API insert, not only on an interactive save. Do not write them twice over the Table API. (For XML the chapter rule stays.)
- The mapping label is `<definition label> <model SYS_ID>`, not `<definition label> <model name>` as the chapter says ("Approve Evam").
- Form model tokens are `{{table}}` and `{{sysId}}` (the chapter example with `{{sys_id}}` is the Evam model).
- The handler's `event.payload` holds extra keys that start with `__uxfComposition`.
- `source_element_id` = `ui_action_bar` is right for the Workspace() record page.
- Question 33: `action_key` (`UIBM_T57_ACTION`) matches no other value in the chain, and the chain works. The add-on event mapping alone ties the action to the event.
- The api name key in `internal_event_mappings` for a Global event is `global.<event_name>`.

## sys_ids
event `f7c083999f3542119e322752024ff110`; client script `117fcd6820cd4e1dbcf08b0507ad3cc1`; payload definition `fa6da2c06faa439da67fde1945e41d31`; assignment `4506d458de39489bacc51e058e1eea0e`; add-on event mapping `578ce0b23dc64fe292f263bb607304b4`; payload mapping (platform) `8872514683f49310d6401665eeaad368`; form action (platform) `8472514683f49310d6401665eeaad375`; layout item (platform) `c072514683f49310d6401665eeaad37a`; link row `03a9fdcc3128428d846a188bd82c3471`.
