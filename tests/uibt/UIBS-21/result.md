# UIBS-21: A dashboard that a user saves in a workspace — result

Status: PARTIAL. Run 2026-11-28, about 18:00 Denver time, as admin (no test user: the brief forbids impersonation).
Page "UIBM T17 Dashboards" of "UIBM T2 Clicks" (made from the template Dashboards), URL `/now/uibm-t2c/uibm-t17-dashboards`. Files `rows-*.json`.

## What the runtime wrote
"Create new dashboard" > dialog "New dashboard" (In-line editor or Technical editor, Name, Description) > In-line editor, name "UIBM T21 Dash":
- `par_dashboard` `925c319e83705710d6401665eeaad331` (`grid` 48, `active` true, `certified` false)
- `par_dashboard_tab` ("New Tab 3", `order` 0)
- 2 `par_dashboard_canvas` (one with `dashboard_tab`, one without; `layout` `[]`)
- `par_dashboard_permission` for the owner (`user`, `owner`, `can_read`, `can_write`, `can_share` all true)
- `par_dashboard_visibility` (`experience` = the `sys_ux_page_registry` of the experience the user was in)
- `par_dashboard_user_metadata` (display options of the dashboard)
- no `sys_ux_app_route`, no `sys_ux_route_permission`, no screen, no macroponent.

More actions > Share > role `canvas_user` > Add as viewer > Confirm: one more `par_dashboard_permission` row (`role` set, `can_read` true, `can_write` false, `can_share` false, `owner` false). No `sys_ux_route_permission` row.

## The route form of the monograph could not be made by clicks
The route of F-ROUTE-015 has `parent_macroponent` = "Dashboard viewport" `3119f143532510102b54ddeeff7b126e`. On dev435256 no `sys_ux_app_route` has that parent, no macroponent uses that component in its composition, and the toolbox does not show it (test B1-06, table 2). The 5 `sys_ux_route_permission` rows on the instance are one shipped row of 2021 and 4 rows written by another test today. So the older dashboard component that writes these rows is not reachable in a page here.

## Open points

| Tag | Statement in the monograph | What the runtime wrote | Settled |
|---|---|---|---|
| U-0072 (ch02, ch03, ch09, ch17a F-ROUTE-015, ch17c) | "We know no UI Builder step for this. The rows seem to come from a dashboard that a user saved at run time" | A dashboard that a user creates and shares today (Platform Analytics dashboard, tables `par_dashboard*`) writes no route and no route permission. The route form belongs to the older component "Dashboard viewport", which no page on this instance uses. Not reproduced. | no (narrowed: not the current dashboards) |
| U-0671 (ch15) | "This reading comes from the names only. (… the rows look like the share list of a dashboard that a user made. The owner has `write`.)" | For current dashboards the share list is `par_dashboard_permission` (owner row with all rights; one row for each user, group or role). The reading of `sys_ux_route_permission` stays untested. | no |

## Records
Dashboard "UIBM T21 Dash" `925c319e83705710d6401665eeaad331` with its tab, 2 canvas rows, 2 permission rows, visibility row and metadata row (ids in `rows-*.json`).
