# UIBT-126: action bar rules: specificity, layouts and UI actions

**Status: PASS, with two parts not run** (letters Q, R, N). I, B, S, F not run. Not run: the button "Upgrade Group" on a layout group (U-0406); a second look at `color` against `variant` (settled by sweep B1-18, question 34).
dev435256, UI Builder 30.1.12, 2026-11-28 about 17:05 to 17:25 Denver (2026-11-29 00:05 to 00:25 UTC), batch Q-backlog4, user `admin`.
Writes: Table API only (`writes.js`). Rows as stored at the end: `rows-after.json`. Runtime page: `/now/uibm-t50/record/incident/0c67638008004b1ea9921d75c2d0e855` (INC0010094, workspace "UIBM T50 Workspace", page property `view` = `uibm_t54`, action configuration `1d4f1305…`). All new declarative actions have the record condition `short_descriptionSTARTSWITHUIBM T56`; the two UI actions have the condition `current.short_description.startsWith('UIBM T56')`.

## 1. `specificity` that the platform stores (Table API insert)
| Row | `table` | `view` | `workspace` | `specificity` |
|---|---|---|---|---|
| assignment "UIBM T126 Global inactive" | `global` | - | - | **1** |
| "UIBM T126 Task", "UIBM T126 Same TASK" | `task` | - | - | **11** |
| "UIBM T126 Incident", "UIBM T126 Same INCIDENT" | `incident` | - | - | **21** |
| "UIBM T126 Inc View", "UIBM T126 Same INC VIEW" | `incident` | `uibm_t54` | - | **22** |
| "UIBM T126 Inc WS" | `incident` | - | "Agent Workspace" | **22** |
| "UIBM T126 Inc View WS" | `incident` | `uibm_t54` | "Agent Workspace" | **23** |
| "UIBM T126 Server inactive" | `cmdb_ci_server` | - | - | **51** |
| `sys_ux_form_action` made by the platform for each of them | | | | 0 (`global`), 10 (`task`), 20 (`incident`), 50 (`cmdb_ci_server`): ten times the table depth, no view digit |
| `sys_ux_form_action` written by hand for a UI action (`incident`) | | | | 20 (computed on insert) |
| `sys_ux_form_action_layout` "UIBM T126 Task Layout" (`task`) | | | | **20** |
| `sys_ux_form_action_layout` "UIBM T126 Incident Layout 2" (`incident`) | | | | **30** |
So the formula of section 10.4.6 is exact for an insert: tens digit = depth of the table (0 for `global`), units digit = 1 + 1 for a view + 1 for a workspace. `sys_declarative_action_assignment.workspace` is a reference to `sys_aw_master_config` (the old Agent Workspace record), not to `sys_ux_app_config`. A layout has no `view` field; its value is ten times (depth + 1) when `use_layout_items_only` is true, and every insert stores `use_layout_items_only` = `true` (sent: `false`). A later PATCH of `use_layout_items_only` or `order` does not change the stored `specificity`.

## 2. Which assignment shows
With link rows to the layout "UIBM T56 Incident Layout" for all eight active assignments, the bar ("More Actions") showed: "UIBM T126 Task", "UIBM T126 Incident", "UIBM T126 Inc View", "UIBM T126 Same INC VIEW".
- An action of a parent table (`task`) shows on the child record.
- A view row shows when the page's view is that view.
- A row with `workspace` = "Agent Workspace" does not show in a UI Builder workspace.
- Of three rows with one `action_name` (`uibm_t126_same`: 11, 21, 22) only the row with the highest `specificity` showed. After that row was switched off, "UIBM T126 Same INCIDENT" (21) took its place; "Same TASK" (11) never showed.
- An assignment inserted with `active` = `false` does not show, although the platform makes an active `sys_ux_form_action` and layout item for it.
- **Cache:** a Table API PATCH of `sys_declarative_action_assignment.active` (to false) and of `sys_ux_form_action.active` had no effect on the page for about three to five minutes; the button stayed. Inserts, a PATCH of a link row (`sys_ux_m2m_action_layout_item.active`) and a PATCH of `sys_ux_form_action_layout.active` acted at the next page load. A PATCH of `order` or `use_layout_items_only` on a layout acted within about two minutes.

## 3. Layouts
- Link rows by Table API: the platform overwrote what was sent. Sent `order` 5, `variant` `primary`, `table` `task`: stored `order` 710 (the layout item's), `variant` `secondary`, `table` `incident` (the layout's table). So a link row cannot carry its own order or variant on insert (same as the form save of sweep B1-18).
- Which layout wins, same action configuration: the `incident` layout (30) won over the `task` layout (20). Of two `incident` layouts with 30 and 30, the one with the lower `order` won: "UIBM T56 Incident Layout" (`order` 0) over "Layout 2" (`order` 100); after `order` = -100 on Layout 2, Layout 2 took the bar (Save + Compose Email, Create Incident Task, Create Outage, Delete; every UIBM button gone). Only ONE layout is used; layouts are not merged.
- Default link rows that the platform adds to a new layout: 5 for `task` (Save, Update, Compose Email, Copy URL, Delete; all layout items with `table` = `global`), 8 for `incident` (the same 5 plus "Create incident task", "Create outage", "Close Incident"). The instance has 13 active layout items on `global` and 21 on `incident`, so the platform does not take all of them; the rule of choice was not found.
- `use_layout_items_only`: with `true`, only linked items show. With `false` (Layout 2, after about two minutes): the two UI actions "UIBM T126 UIA NoFlag" and "UIBM T126 UIA Flag", which had no link row in that layout, joined the bar as buttons. No declarative action joined (not "UIBM T56 Button", not the T126 actions). So `false` lets UI actions with `form_button_v2` join; a declarative form action needs a link row in every case.
- Stock buttons: after each step and at the end the page showed Save, Compose Email, Create Incident Task, Create Outage, Delete.

## 4. UI actions
| UI action | Rows the platform made on insert | In the layout | Workspace click | Classic form click |
|---|---|---|---|---|
| "UIBM T126 UIA Flag" (`format_for_configurable_workspace` = `true`, `form_button_v2` = `true`, `client` = `true`) | `sys_ux_form_action` (20) + layout item; no link row | shows after a link row | "client_script_v2 ran" | "classic onclick ran" |
| "UIBM T126 UIA NoFlag" (`format_for_configurable_workspace` = `false`, else the same) | **none** | shows after a hand-written `sys_ux_form_action`, layout item and link row | "client_script_v2 ran" | "classic onclick ran" |
The classic form (`incident.do`) shows both UI actions as buttons (`form_button` = `true`) and no declarative action at all.

## Open points
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch09 9.7, ch10 10.10 (U-0374) | "`client`: With `true`, the workspace runs `client_script_v2` where the classic form runs `onclick`. This is a reading of the samples." | Seen: one UI action, workspace click runs `client_script_v2`, classic click runs `onclick`. | yes |
| ch09 9.x, ch10 10.10.1, 10.19, ch17c (U-0375) | "Whether `format_for_configurable_workspace` is needed for a UI action in a layout." | Not needed for showing. The flag is what makes the platform create `sys_ux_form_action` and the layout item. With these rows written by hand a UI action without the flag shows and runs. With `use_layout_items_only` = `false` it even shows with no link row. | yes |
| ch10 10.4.6, 10.9.4, 10.19, ch17c F-WSP-208 (U-0391) | "The tens digit is the depth of the table. The units digit is 1, plus 1 for a view or a workspace. We inferred the rule from the data" | Exact on insert (1, 11, 21, 22, 22, 23, 51). Form action: 10 x depth. Layout: 10 x (depth + 1). | yes |
| ch10 10.4.6 (U-0392) | "688 of the 701 rows fit ... So the rule is a close guess, not a proven formula." | The rule is what the platform computes on insert. The 13 odd rows can come from a later change of `view` or `workspace` or from a commit (UIBT-114: a commit stores the file value); not checked row by row. | partly |
| ch10 10.4.6 (U-0393), 10.19 (U-0424) | "The rule that picks the winning row at run time is not tested." / "Which row wins when several assignments, layouts or mappings match." | Assignments with one `action_name`: highest `specificity` wins, others are dropped. Layouts: highest `specificity`, then lowest `order`; one layout only. Two add-on event mappings for one action: not tested. | partly |
| ch10 10.9.5, 10.19, ch17c (U-0403) | "`use_layout_items_only` has no hint. By its name, a true value shows only the listed items. Other actions that apply to the table do not join the bar." | True for `true`. With `false`, UI actions (workspace form buttons) join without a link row; declarative actions still do not. | yes |
| ch10 10.9.5 (U-0404) | "the platform adds layout items for the default buttons. Two videos count 11 items ... How the platform picks them is not known." | It adds LINK rows to existing layout items: 5 for a `task` layout, 8 for an `incident` layout (9 in UIBT-56; the ninth was most likely the item of the UI action of UIBT-59, which is inactive now). All come from layout items of `global` and of the layout's table. Why these and not the other items of those tables: not found. | partly |
| ch10 10.9.6, 10.14, 10.19, ch17c (U-0405) | "Which of `color` and `variant`, and of the two `order` fields, the action bar uses." | Skipped as a runtime test: sweep B1-18 settled it (the link row wins). Added here: on a Table API insert the platform overwrites the link row's `order`, `variant` and `table` with the layout item's values. | - |
| ch10 10.9.8 (U-0406) | "The group form has a button **Upgrade Group** ..." | Not run. | no |

## Records
10 assignments, 12 form actions (10 platform, 1 platform for the flagged UI action, 1 by hand), 12 layout items, layouts "UIBM T126 Task Layout" `d830f9de83bc1710d6401665eeaad3c3` and "UIBM T126 Incident Layout 2" `9470391283fc1710d6401665eeaad319` (both left `active` = `false`) with 5 and 8 platform link rows, 11 link rows on "UIBM T56 Incident Layout", UI actions `eac0319283fc1710d6401665eeaad33a` (NoFlag) and `aac0319283fc1710d6401665eeaad39b` (Flag). Ids: `rows-after.json`.
Left switched off: assignment "UIBM T126 Same INC VIEW", its form action and its link row. Changed and put back: `use_layout_items_only` of "UIBM T56 Incident Layout" (true at the end).
Note for other batches: the two UI actions show on INC0010094 in every workspace and on the classic form (condition on the record only). For about four minutes (00:15 to 00:19 UTC) the incident record page of "UIBM T50 Workspace" showed only the buttons of Layout 2.
