# UIBT-58b UXF client action on a list (custom page with a list component)

Status: **PASS** (Q, B, R, N ran; I not run). Worked at the first try.

Run: 2026-11-28, about 02:53 Denver time. Global scope, Table API, user admin.
Files: `records.json` (the 10 bodies, in order), `write.js`, `records-readback.json`. Ids: `../ids-G-workspace2.json`.
Background: test UIBT-58 ran its list action as a server script, because the list page of the workspace is a platform page that we may not change. Here the list sits on our own page.

## Written by us (10 rows)
1. `sys_ux_event` `UIBM_T58B_LIST_CLICKED` (props `sysIds`, `table`).
2. `sys_ux_macroponent` "UIBM T58b List Page": a Heading and a List (`66ee7d86e81f696c9f9be19d8424cc0d`, `elementId` = `list_1`) with the literals `table` = `incident`, `query`, `columns`, `listTitle`, `actionConfigId` = `1d4f13050f3940ada5895777b3a45d64` ("UIBM T58 Action Config" of UIBT-58), `hideDeclarativeActions` = `false`. `handled_events` = row 1. `internal_event_mappings` = `{"global.UIBM_T58B_LIST_CLICKED":[{... "clientScript":{"sysId":"<row 3>"}, "type":"CLIENT_SCRIPT"}]}`.
3. `sys_ux_client_script` "UIBM T58b handler" (writes the payload to the console and raises `NOW_UXF_PAGE#ADD_NOTIFICATIONS`).
4. `sys_declarative_action_payload_definition` "UIBM T58b Payload": `applicable_to` = model List (`c3547169534723003eddddeeff7b126c`), `payload_template` = `{ "table": "{{table}}", "sysIds": "{{sysIds}}" }`, `action_key` = `UIBM_T58B_ACTION`.
5. `sys_declarative_action_assignment` "UIBM T58b List Event": model List, `table` = `incident`, `declarative_action_type` = `uxf_client_action`, `client_action` = row 4, `record_selection_required` = `true`, `experience_restricted` = `true`.
6. `sys_ux_m2m_action_assignment_action_config`: row 5 to the existing "UIBM T58 Action Config".
7. `sys_ux_addon_event_mapping` "UIBM T58b Mapping": `parent_macroponent` = row 2, `source_element_id` = `list_1`, `source_da` = row 5, `target_event` = row 1, `target_payload_mapping` = `MAP_CONTAINER` with `sysIds` and `table` as `EVENT_PAYLOAD_BINDING`.
8. to 10. `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` = `uibm-t58b`), `sys_ux_screen` in "UIBM T50 Workspace".

## Written by the platform on the insert
- Two `sys_declarative_action_payload_field` rows (`sysIds`, `table`; `default_value` = the token).
- One `sys_declarative_action_payload_mapping`: `payload_map` = `sysIds={{sysIds}}^table={{table}}^EQ`, `label` = `UIBM T58b Payload c3547169534723003eddddeeff7b126c`.
- On the assignment: `specificity` = `21`, `required_user_role_names` = `snc_internal`, `client_script` = `function onClick() { }`, `button_position` = `right`, `read_access` = `true`.
- No `sys_ux_form_action` row (the model is List).

## Runtime
`/now/uibm-t50/uibm-t58b` shows the list "UIBM T58b incidents" (29 rows). With INC0010094 selected, the header menu "More Actions" lists "UIBM T58 List Action" and "UIBM T58b List Event". A click on "UIBM T58b List Event" shows the notification `UIBM T58b event handled: {"sysIds":"0c67638008004b1ea9921d75c2d0e855","table":"incident",...` and the console line
`UIBM T58b handler payload {"sysIds":"0c67638008004b1ea9921d75c2d0e855","table":"incident","__uxfCompositionElId":"8b9908c764fc4d64bf358844fd8e5e3e"}`.
So the list action raised the page event with the selected sys_id. `__uxfCompositionElId` is the sys_id of the `sys_ux_screen` row.

N (no mapping for the page): on the platform list page `/now/uibm-t50/list` the same button shows (same action configuration). A click does nothing: no notification, no console message. The add-on event mapping names our page only.

## UI Builder (B)
The page opens with no repair prompt. Content tree: Body > Heading 1, List 1. Client scripts: "UIBM T58b handler". Save was not pressed; `sys_mod_count` stays 0.

## Deviations from the chapter
None. Additions for 18.6.6:
- For a List model action the tokens are `{{table}}` and `{{sysIds}}` (a comma list when more rows are selected was not tested: one row was selected).
- `source_element_id` is the `elementId` of the list component on the page (`list_1`).
- A list on a custom page shows an experience-restricted action only when its `actionConfigId` property names the action configuration. Here it was a literal; the stock pages bind it to the page property.
- List actions past the stock buttons go into the "More Actions" menu of the list header.

## sys_ids
event `72fb17732bb5407981b10a0984bd0f1d`; page `82848fc44785435f97f8bca88c8449e9`; client script `2443f548ed83426383cef3f07874ec1d`; payload definition `5c9c28ca44f94147abc6cf741da18769`; assignment `a27e5f0d6a884d029f93684fb9b12df8`; m2m action config `1b2cfd8e45d042b3a30d2c11185bc7eb`; add-on event mapping `8f06583a85824797b03f9cde17ac8e67`; screen type `59a306e9d64f4640bffda7ad5b4f5cb9`; route `8d5c488f7f9442f680439ab1af1a6c2d`; screen `8b9908c764fc4d64bf358844fd8e5e3e`. Platform: payload fields `04dca2c283f0d310d6401665eeaad3ad`, `0cdca2c283f0d310d6401665eeaad32c`; payload mapping `14dca2c283f0d310d6401665eeaad3e4`.
