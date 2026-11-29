# UIBT-55 Workspace home with a dashboard

Status: **PASS** (Q, R ran; I not run; B not in the check list)

Run: 2026-11-28, about 02:41 to 02:45 Denver time. Global scope, Table API, user admin.
Files: `write.js` (step A), `write-stepB.js` (step B), `records-readback.json`. Ids: `../ids-G-workspace2.json`.

## Written
Step A, 7 rows:
1. `par_dashboard` "UIBM T55 Dashboard" (`name`, `active`, `certified` = `false`, `description`).
2. `par_dashboard_tab` "UIBM T55 Tab" (`dashboard`, `order` = `0`, `active`).
3. `par_dashboard_canvas` (`dashboard`, `dashboard_tab`; NO `layout` sent).
4. `par_dashboard_widget` "UIBM T55 Heading": `component` = `1f6e0643eca7a637e36bd7833549ec9e` (Heading), `component_props` = `{"variant":"header-secondary","label":"UIBM T55 Heading text",...}`, `x` 0, `y` 0, `w` 48, `h` 3, `canvas`.
5. `par_dashboard_widget` "UIBM T55 Active incidents by priority": copy of the stock donut widget `1c8274d0477bca5096bc6095d36d4387` of the dashboard "Overview" (`component` = `a2b0596cec6b9d49dd1ff9bf76b5084b`), with a new `headerTitle` and `dataSources[0].filterQuery` = `active=true`; `x` 0, `y` 3, `w` 24, `h` 14.
6. `par_dashboard_visibility`: `dashboard` = row 1, `experience` = the `sys_ux_page_registry` of "UIBM T50 Workspace" (`b1e5b5ed31f047068636b819f3ace6ee`).
7. `par_dashboard_permission`: `dashboard`, `user` = admin, `owner`, `can_read`, `can_write`, `can_share` = `true`.

Step B, 9 rows: a second dashboard "UIBM T55 Dashboard B" (6 rows of the same kind, one Heading widget "UIBM T55 Heading text B", also visible in the workspace), and a new route of the test workspace with the literal:
- `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` = `uibm-t55`, no fields), `sys_ux_screen` "UIBM T55 Dashboard Literal": `macroponent` = `163a913b532c0110aab9ddeeff7b1241` (the stock page "Dashboards"), and `macroponent_config` = the usual seven keys plus
  `"sysId": {"type":"JSON_LITERAL","value":"855a68c0eec24131959f973ec18668e7"}` and `"edit": {"type":"JSON_LITERAL","value":""}`.

No existing row of the workspace was changed. The home screen of UIBT-50 is as it was.

## Runtime
- Step A only: `/now/uibm-t50/home` shows "UIBM T55 Dashboard" with the heading text and the donut (134 active incidents, five priority slices). The text "You don't have any dashboards yet" is gone. The URL changes by itself to `/now/uibm-t50/home/params/sys-id/362a3ba8295b43a588aeb2024fd1bddb/edit/false`. So the home page needs NO literal: one visibility row is enough.
- After step B (two dashboards visible): `/now/uibm-t50/home` still opens "UIBM T55 Dashboard" (the one viewed last). `/now/uibm-t50/uibm-t55` opens "UIBM T55 Dashboard B". So the literal `sysId` in `sys_ux_screen.macroponent_config` picks the dashboard. The URL keeps the form `/now/uibm-t50/uibm-t55`.

## Read back (Q)
- All rows stored as sent. Scope Global, `sys_domain` = `global`.
- `par_dashboard.grid` = `48` and `ready_to_migrate` = `Not Applicable` were filled by the instance.
- `par_dashboard_canvas.layout` stays EMPTY after the insert and after the page views. The stock canvas rows hold a JSON copy of their widgets in `layout`; the dashboard renders without it.
- `par_dashboard_widget.stored_component` and `required_translations` stay empty (stock widgets have both). No harm seen.
- `par_dashboard_permission.sys_name` = the dashboard sys_id.

## Deviations from the chapter
- 18.6.5 part 3 and 9.10.2: a "home page literal" is not needed for the `Workspace()` home page. The stock page "Dashboards" binds `dashboardSysId` to its own prop `sysId`; with no value it shows a dashboard that is visible to the experience. The literal form that works is the prop `sysId` in `sys_ux_screen.macroponent_config` (not `dashboardSysId`, not `defaultDashboard`; those are props of the dashboard component on the Service Operations Workspace page).
- 9.10.4 (`Dashboard()` row list): `par_dashboard_canvas.layout` can stay empty.
- Question 30: ANSWERED from both sides. Without a dashboard nothing breaks (UIBT-50). With the six `par_dashboard*` rows the home page shows the dashboard.

## Side effect on a record without the "UIBM" prefix
The platform updated the admin user's `sys_user_preference` `com.snc.par.dashboards.ui.preferences` (list of recently viewed dashboards) when the page was viewed.

## sys_ids
dashboard `362a3ba8295b43a588aeb2024fd1bddb`; tab `2f21461e275045fba9df9a8b608128e1`; canvas `d0a0bff477fe428592d11ac79484c340`; widgets `a039829d353346259d2654732dc12e69`, `05e24a628c38497a810d6fd0b76bad06`; visibility `eacee622aad24fe0aead7159023ded7d`; permission `f6ace8787aae4ac58826d1a269301f07`.
Dashboard B `855a68c0eec24131959f973ec18668e7`; tab `b64a18e23e8d47829a75720e90c32278`; canvas `f375c445e5af4204985b6db77bff136b`; widget `c840d356c93b4a229c6f5f92b7296faf`; visibility `0ca7bf6fd41547468cdc7701f6153b35`; permission `e8ba1235dbe143db84c88c38d6da4caa`.
Screen type `220fe0f5744e403da217cf14c14541ba`; route `51afc371549746e6ab0626406c9c2f4d`; screen `fc05fe3d671540b1bc494f7348c54c4e`.
