# B1-18 Declarative action chain made in the product UI (sweep S4-settings, 2026-11-28)

Status: **PARTIAL**. The whole chain was made on classic forms and works at runtime. Question 34 (which `order` and `variant` win) is answered. The step "map it to a page event in UI Builder" could not be done in UI Builder 30.1.12 as a mapping step: the editor shows no declarative action in any event list, so the `sys_ux_addon_event_mapping` row was made on its classic form. No new `sys_ux_event` was made; the mapping targets the handled event of test UIBT-57.

Files: `snap18.py` (snapshot and diff script), `01-...json` to `07-...json` (one snapshot of the whole chain per step).

How the forms were filled: each record was opened on its classic form (`<table>.do?sys_id=-1`), the field values were set with the form's own client API (`g_form.setValue`) and the form's **Submit** / **Update** button was clicked. The JSON field of the mapping was set through its script editor. No Table API write. So every insert ran as an interactive form save.

## Rows per step

| # | Step in the product UI | Rows the user saved | Rows the platform added |
|---|---|---|---|
| 1 | Form "Action Payload Definition" (`sys_declarative_action_payload_definition`): Key `UIBM_S18_ACTION`, Label "UIBM S18 Payload", Applicable To = Form, Payload = `{ "table": "{{table}}", "sysId": "{{sysId}}", "note": "UIBM S18" }` | 1 definition row. `payload_field_table` = `var__m_sys_declarative_action_payload_field_<definition sys_id>` was filled by the platform. | 3 `sys_declarative_action_payload_field` rows (`table`, `sysId`, `note`; `default_value` = `{{table}}`, `{{sysId}}`, and the literal `UIBM S18`; `internal_type` string, `max_length` 100, `configurable` true, `order` 100, `sys_mod_count` 1). 3 `sys_documentation` rows (one label per field). 1 `sys_declarative_action_payload_mapping`: `label` = **`UIBM S18 Payload Form`**, `model` = Form, `payload_map` = `sysId={{sysId}}^note=UIBM S18^table={{table}}^EQ`. |
| 2 | Classic incident form: INC0010095 "UIBM S18 test incident" | 1 `incident` | (not part of the chain) |
| 3 | Module "Form Actions" form (`sys_declarative_action_assignment.do?sys_id=-1&sysparm_query=model=<Form>^form_position=action_bar&sysparm_view=form_action`): Action label "UIBM S18 Action", Action name `uibm_s18_action`, Implemented as = UXF Client Action, Specify client action = row 1, Table = incident, Order 450, button type secondary, Record Conditions `short_descriptionSTARTSWITHUIBM S18^EQ` | 1 assignment row. Stored: `model` = Form and `form_position` = `action_bar` (from the module query), `enable_for_all_experiences` false, `experience_restricted` false, `action_type` = `type`, `button_position` = `right`, `client_script` = `function onClick() { }`, `specificity` = **21**. | 1 `sys_ux_form_action` (`action_type` = `declarative_action`, `declarative_action` = the assignment, `table` incident, `specificity` 20). 1 `sys_ux_form_action_layout_item` (`action` = the form action, `item_type` = `action`, `label` and `name` = the action label, `order` 450, `color` = `secondary`, `overflow` false, `table` incident). No link row. |
| 4 | Form `sys_ux_m2m_action_layout_item`: UX Form Action Layout Item = the item of step 3, UX Form Action Layout = "UIBM T56 Incident Layout" (`35812969958b47e2a7c520c978941db5`, the layout of the test workspace). Order left 0, Variant and Display type left "None". | 1 link row | On insert the platform set `order` = 450, `variant` = `secondary`, `display_type` = `0` (copied from the layout item) and `table` = `incident` (from the layout). The form values 0 / None were overwritten. |
| 5 | Update the link row: Order -200, Variant primary | link row updated | nothing else. The layout item kept 450 / secondary. |
| 6 | Update the layout item: Order 900, Color primary-negative | layout item updated | nothing else. The link row kept -200 / primary. The assignment kept 450 / secondary. No sync in either direction. |
| 7 | UI Builder: open "UIBM T50 Record Default", apply test values (Table incident, sysId INC0010095), Save | `sys_uib_screen_test_values` (`macroponent_config` = `{"table":"incident","sysId":"42afc55e...","query":null,"extraParams":null,"views":null,"selectedTab":null}`) | The page `sys_ux_macroponent` was saved too: only `bundles` `""` -> `[]` and `state_properties` `""` -> `[]` changed. `handled_events` and `internal_event_mappings` unchanged. |
| 8 | Form "UX Add-on Event Mapping" (`sys_ux_addon_event_mapping`): Name "UIBM S18 Mapping", Source element ID `ui_action_bar`, Source Declarative Action = step 3, Parent Macroponent = the page, Target Event = "UIBM T57 clicked", Target Payload Mapping = `MAP_CONTAINER` with three `EVENT_PAYLOAD_BINDING` entries (`sysId`, `table`, `note`), Active | 1 mapping row; `sys_domain` = `global` | nothing else. The page row did not change. |

## Which `order` and `variant` the button uses (question 34)
The link row `sys_ux_m2m_action_layout_item` wins for both.

| State | Layout item | Link row | Button seen on INC0010095 in "UIBM T50 Workspace" |
|---|---|---|---|
| after step 4 | 450, secondary | 450, secondary | right of Save, secondary (outline) |
| after step 5 | 450, secondary | -200, primary | LEFT of Save, primary (filled) |
| after step 6 | 900, primary-negative | -200, primary | unchanged: left of Save, primary. Not red, not last. |

The values of the layout item are only the defaults that the platform copies into a new link row. After that the link row alone decides. `sys_declarative_action_assignment.order` and `button_type` are also only defaults (they feed the layout item at its creation).

## UI Builder and the page event
- Action bar component (`ui_action_bar`), tab Events, **Add event mapping**: the list holds five events only: Add Notifications, DA client script execution requested, Redirect requested, Refresh requested, UI action selected. No declarative action is listed, with or without test values, and a search for "UIBM" is empty. The two existing add-on mappings of the page (T57 and S18) are not shown anywhere in the editor.
- Page (Body), tab Events, "Page event mappings": lists the handled event "UIBM T57 clicked" with its handler "Execute - Client script / UIBM T57 handler". **Add event mapping** there offers the page events (Focus Element, Page error, Page Notification Record Link Clicked, Page property changed, Page ready, Page viewport load completed, Page viewport routes initialized) and the handled event "UIBM T57 clicked". So UI Builder edits the handler side (`internal_event_mappings`) of a handled event. It does not create the add-on mapping row. No control to add a new handled event was found in the page menu or on the Configure tab within the time budget.
- So the product path for the link is the classic form of `sys_ux_addon_event_mapping`. The form has two more reference fields that are not on the default view: `controller` and `source_component`.

## Runtime
After step 8 and a page reload, a click on "UIBM S18 Action" showed the notification `UIBM T57 event handled: {"note":"UIBM S18","sysId":"42afc55e83b41710d6401665eeaad384","table":"inciden...`. The mapping was active at the next page load. No `cache.do`, no new login.

Not valid: two earlier clicks (one with an empty `target_payload_mapping`, one right after the payload update) missed the button by a few pixels. So the case "mapping without payload JSON" was NOT tested.

## Compared with test UIBT-57 (Table API) and section 18.6.6

| Point | UIBT-57 (Table API insert) | This test (form save) | 18.6.6 |
|---|---|---|---|
| Payload field rows and payload mapping row | made by the platform | made by the platform, same shape | right for both paths; only XML import needs them written |
| `sys_declarative_action_payload_mapping.label` | `<definition label> <model sys_id>` | `<definition label> <model name>` = "UIBM S18 Payload Form" | the chapter value "Approve Evam" is the form-save form; the sys_id form is a Table API effect |
| `payload_map` order | `table=...^sysId=...^EQ` | `sysId={{sysId}}^note=UIBM S18^table={{table}}^EQ` | order of the parts is not the template order; do not rely on it |
| Literal value in the template | not tested | a key with a literal (`"note": "UIBM S18"`) gets a field row with `default_value` = the literal, and reaches the handler | new |
| `sys_documentation` rows for the field labels | not recorded | 3 rows made | not in the chapter |
| `sys_ux_form_action` + layout item on assignment insert | made by the platform | made by the platform, same values (`specificity` 20; item `order` and `color` from the assignment) | right |
| `sys_declarative_action_assignment.specificity` | 21 | 21 | right |
| Link row values | copied from the layout item | copied from the layout item even when the form sent 0 / None | right ("two business rules fill it before insert") |
| `source_element_id` | `ui_action_bar` | `ui_action_bar` | right |
| `action_key` | ties nothing | ties nothing (`UIBM_S18_ACTION` matches no other value) | right |
| Mapping active after save | yes | yes, at the next page load | F-WSP-250: no cache clear needed here |

## Records created (all "UIBM S18")
- `sys_declarative_action_payload_definition` `ab6f0d1e83b41710d6401665eeaad35d`
- `sys_declarative_action_payload_field` `127f8d1e83b41710d6401665eeaad359` (sysId), `127f8d1e83b41710d6401665eeaad377` (note), `9e7f8d1e83b41710d6401665eeaad326` (table); 3 `sys_documentation` rows
- `sys_declarative_action_payload_mapping` `2e7f8d1e83b41710d6401665eeaad395`
- `incident` INC0010095 `42afc55e83b41710d6401665eeaad384`
- `sys_declarative_action_assignment` `20df819e83b41710d6401665eeaad329`
- `sys_ux_form_action` `deef8d5e83b41710d6401665eeaad337`
- `sys_ux_form_action_layout_item` `1eefcd9e83b41710d6401665eeaad3f8` (now order 900, color primary-negative)
- `sys_ux_m2m_action_layout_item` `ab0059de83b41710d6401665eeaad348` (now order -200, variant primary; in layout `35812969958b47e2a7c520c978941db5`)
- `sys_ux_addon_event_mapping` `e551195a83f41710d6401665eeaad30f`
- `sys_uib_screen_test_values` `3141555a83f41710d6401665eeaad328` (screen `e54f8cfc511e40c0853964e8dbb08725`)

## Records changed that this test did not create
- `sys_ux_macroponent` "UIBM T50 Record Default" `40489ba3bf854b7f80a5e72f910476ed` (test UIBT-50): one UI Builder Save; `bundles` and `state_properties` went from empty to `[]`.
- The layout "UIBM T56 Incident Layout" got one more link row. The "UIBM S18 Action" button now shows first on every incident whose short description starts with "UIBM S18" in "UIBM T50 Workspace" only by its condition; other incidents are not affected.
