# UIBT-65 EVAM card list

Status: **PASS** (Q, B, R ran; I not run). Worked at the first try.

Run: 2026-11-28, about 02:51 Denver time. Global scope, Table API, user admin.
Files: `records.json` (the 11 bodies, in order), `write.js`, `records-readback.json`. Ids: `../ids-G-workspace2.json`.
EVAM is the Entity View Action Mapper: it maps records to cards.

## Written (11 rows)
The seven EVAM tables, one row each:
1. `sys_ux_composite_data` "UIBM T65 EVAM Definition": `active`, `base_filter_label` = `Default`, `sort_order` = `descend`.
2. `sys_ux_composite_datasource` "UIBM T65 Critical incidents": `table` = `incident`, `condition` = `active=true^priority=1^EQ`, `sort_by` = `sys_updated_on`.
3. `sys_ux_composite_data_m2m_datasource`: `dataset` = row 1, `datasource` = row 2.
4. `sys_ux_composite_data_template_predicate_bundle` "UIBM T65 Bundle".
5. `sys_ux_composite_data_m2m_predicate_bundle`: `dataset` = row 1, `predicate_bundle` = row 4, `order` = `100`.
6. `sys_ux_composite_data_template` "UIBM T65 Incident Template": `template` = `{"component":"now-card-evam-record","staticValues":{...},"mappings":{"highlightedHeaderLabel":"priority","textHeaderLabel":"number","titleLabel":"short_description","subtitle":"caller_id.name","detailValueOne":"state","detailValueTwo":"opened_at"},"actionMappings":{}}`.
7. `sys_ux_composite_data_template_predicate` "UIBM T65 Incident View Config": `table` = `incident`, no `condition`, `field_list` = `number,short_description,priority,state,opened_at,caller_id.name`, `order` = `100`, `predicate_bundle` = row 4, `ux_template` = row 6.

The page, in the test workspace (4 rows):
8. `sys_ux_macroponent` "UIBM T65 EVAM Page" (set C shape). `data` = one entry: definition `e6af35d9dbb810106b3982c9689619e5` type `COMPOSITE` (the stock "EVAM Data Resource"), `elementId` = `evam_data_resource_1`, `inputValues` = `evamDefinitionId` (literal, row 1), `filterPreference` "", `pageCursor` "", `pageNumber` "0", `pageSize` "6", `readEvaluationMode` = `EAGER`. `composition` = a Heading and a Data set (`dec0b89ec87f44e66126f8cc78e53891`, `elementId` `data_set_1`) whose `data` property is `{"type":"DATA_OUTPUT_BINDING","binding":{"address":["evam_data_resource_1","compositeDataViews"]}}`.
9. to 11. `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` = `uibm-t65`), `sys_ux_screen`.

Not written: `sys_ux_composite_data_filter`, `sys_ux_composite_datasource_filter`, `sys_ux_predicate_m2m_action_assignment`, `sys_ux_query_variable`. The card list works without them.

## Runtime
`/now/uibm-t50/uibm-t65` shows the heading "UIBM T65 EVAM card list", the title "UIBM T65 Data set" and 6 cards in 2 rows of 3. Each card has a red "1 - Critical" label with the fire icon, the incident number, the short description, the caller name, and the two detail labels "UIBM T65 State" and "UIBM T65 Opened" with their values (for example INC0007001, "Employee payroll application server is down.", David Miller, New, 2018-10-16 22:47:10). All six cards show priority "1 - Critical"; the order by `sort_by` was not checked.

## UI Builder (B)
`/now/builder/ui/edit/experience/<registry>/<route>/<screen>` opens with no repair prompt. Content tree: Body > Heading 1, Data set 1. Data resources: "EVAM Data Resource 1". The canvas shows the six cards. Save is greyed out; Save was not pressed. `sys_ux_macroponent.sys_mod_count` stays 0.

## Read back (Q)
All 11 rows stored as sent (JSON fields reformatted with line breaks only). The instance filled `sys_name`, `sys_update_name`, and on the page `required_translations` (the two translated literals).

## Messages
The insert of the view template (row 6) queued two session messages, shown later as red alerts on the next workspace page:
- `WARNING: The View Template is missing a mapping to the 'cardLabel' field. Please add a mapping to this field or accessibilty issues may occur`
- `WARNING: The View Template is missing a mapping to the 'buttonLabel' field. ...`
The row was still stored and the cards render. A generator should add `cardLabel` and `buttonLabel` to `mappings` or `staticValues`.

## Deviations from the chapter
None in 5.13 or 5.13.10. Additions:
- The page reads the cards with a binding to the whole output `compositeDataViews` on the Data set `data` property (not `compositeDataViews.items`, which is the form for a repeater).
- `actionMappings` may be `{}`; then a card has no click action.
- `condition` on the view config may be empty: the view config then fits every row of its table.
- The two warnings above.

## sys_ids
definition `67f6984725af485db99897e441d7551a`; data source `56629ef16e8548ae923afe4ea94712da`; m2m data source `610116e0d25641e28e4a7eb4ffc8fb10`; bundle `eec7183ee8564d4d90479371ca08d164`; m2m bundle `f95574f1a99d45c7bcdbb878402ea3bc`; template `42452ac6fa4d474cb0cb68a29a7a020d`; view config `e082443e26f24506b82276cbc29dcd40`; page `ae6d2bddd495443ebe11f48fe3004fa3`; screen type `31f1270c55194b6db4dd175c4b39d7db`; route `627293f5cf3c422aa7d3df7fdd95c19b`; screen `2c07c1979cb84987bf4bd645ffad947e`.
