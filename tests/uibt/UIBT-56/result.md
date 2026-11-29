# UIBT-56 Form button, client script type

Status: **PASS** (Q, R ran; I not run)

Files: `write-actions-stepA.js` (all action rows of UIBT-56 to 59), `write-actions-stepB.js` (layout and link rows), `records-readback.json`.

## Written by us
- `incident` "UIBM T56 test incident" (INC0010094), the only record the buttons show on (`record_conditions` = `short_descriptionSTARTSWITHUIBM T56^EQ`).
- `sys_ux_action_config` "UIBM T58 Action Config" + page property `actionConfigId` on the test workspace.
- `sys_declarative_action_assignment` "UIBM T56 Button": model Form, `table` = `incident`, `form_position` = `action_bar`, `declarative_action_type` = `client_script`, `client_script` = an `onClick()` that calls `g_form.addInfoMessage`.
- Step B: `sys_ux_form_action_layout` "UIBM T56 Incident Layout" (`table` = `incident`, `action_config` = our config) and `sys_ux_m2m_action_layout_item` rows for the items of T56 and T57.

## Written by the platform (Table API insert runs the rules)
- On insert of the assignment: one `sys_ux_form_action` (`action_type` = `declarative_action`, `table` = `incident`, `specificity` = `20`) and one `sys_ux_form_action_layout_item` (`name` and `label` = the action label, `order` = `500` from the assignment, `color` = `secondary` from `button_type`). No `sys_ux_m2m_action_layout_item` row (there was no layout yet).
- `sys_declarative_action_assignment.specificity` = `21` (20 for incident + 1 for `sys_domain`). Fits 18.6.6.
- On insert of the layout: `use_layout_items_only` was sent `false` and stored `true`; `specificity` stored `30`. The platform also inserted 9 link rows by itself: Save (-100), Update (100), Compose Email (100, overflow), Create incident task (100, overflow), Create outage (100, overflow), Close Incident (300), UIBM T59 UI Action (700), Copy URL (1000, overflow), Delete (1000, overflow, `primary-negative`). All are UI-action wrappers plus Copy URL. Our two declarative form actions were NOT linked by the platform. The auto rows have an empty `table`.
- Our own link rows: `table` set to `incident`, and `order`, `display_type` (`0`), `variant` copied from the layout item (as 18.6.6 says). A second link row for the T59 item was refused by the rule "Abort duplicate actions on layout" (HTTP 403).

## Runtime
- With assignment + form action + layout item but NO layout: the button did not show (only Save, the UI action of T59, and the overflow menu).
- With the layout and the link row: "UIBM T56 Button" shows on INC0010094. Click shows the info message "UIBM T56 clicked on INC0010094".
- Not shown on INC0010092 (condition), not shown on the test incident in "UIBM GlobalApp WS" or in Service Operations Workspace.

## Deviations from the chapter
- 18.6.6: "A generator must write those two rows itself" stays true for update set XML, but a Table API insert makes `sys_ux_form_action` and the layout item by itself. A generator that uses the Table API must NOT write them again.
- A declarative form action needs a `sys_ux_form_action_layout` for its table in the action configuration of the experience, plus a link row. The chapter names the link row only as "can also need".
- 10.9.5 open point on `specificity` and `use_layout_items_only`: a new layout gets `use_layout_items_only` = `true` and specificity 30 (table depth 20 + 10) from the platform, whatever was sent.

## sys_ids
incident `0c67638008004b1ea9921d75c2d0e855`; action config `1d4f13050f3940ada5895777b3a45d64`; actionConfigId property `290cbdfdbdea460dbb45bf6f358afe16`; assignment `b09688e47afe4d03ad0f0a6be08e396c`; form action (platform) `e362114683f49310d6401665eeaad3a8`; layout item (platform) `2362114683f49310d6401665eeaad3bb`; layout `35812969958b47e2a7c520c978941db5`; link row `41c122afcdf543b89718cd6b018c176d`.
