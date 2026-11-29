# UIBS-28: Platform Analytics dashboards in a workspace — result

Status: PARTIAL (2 of 4 points). Run 2026-11-28, about 18:00 to 18:03 Denver time, as admin. Files `rows-*.json` (the same reads as test UIBS-21).

## Technical dashboard
On the page "UIBM T17 Dashboards" (`/now/uibm-t2c/uibm-t17-dashboards`): More actions > Create new > **Technical editor** ("Take advantage of some additional capabilities like scripting and data binding.") > name "UIBM T28 Tech Dash" > Create new dashboard. The page then shows the dashboard with a button **Edit in UI Builder** and "No content available".

Rows written:

| Table | Row |
|---|---|
| `par_dashboard` `cb9cfd5e83705710d6401665eeaad322` | `experience` = `8adc36706f01011089060168e25b3693` (experience "Advanced Dashboards", path `advanced_dashboards`), `sys_ux_app_config` = `02dc36706f01011089060168e25b3691`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_macroponent` = the four new rows below |
| `sys_ux_screen_type` | "UIBM T28 Tech Dash" |
| `sys_ux_app_route` | `name` "UIBM T28 Tech Dash", `route_type` `uibm_t28_tech_dash-1726111140` (name in lower case with underscores, a hyphen and a number), `app_config` = the Advanced Dashboards config, `parent_macroponent` = `47bcb58553030110aab9ddeeff7b12c2` ("UXR Base Experience Shell - Advanced") |
| `sys_ux_screen` | "UIBM T28 Tech Dash default", `macroponent_config` `{}` |
| `sys_ux_macroponent` | `category` `page`, `extends` = `2395ddb853772110784cddeeff7b1251` ("Technical dashboard template"), `dispatched_events` = `9965b79853030110aab9ddeeff7b1240` (`ADVANCED_DASHBOARD#REDIRECT`), empty `composition` |
| `sys_uib_screen_test_values` | one row for the screen (`{ }`) |
| `par_dashboard_permission`, `par_dashboard_visibility`, `par_dashboard_user_metadata` | one row each (owner; visibility for the experience the user was in, "UIBM T2 Clicks") |

No `par_dashboard_tab` and no `par_dashboard_canvas` row for the technical dashboard.

## Other steps
- Platform Analytics page in a workspace: the Dashboards template was used in "UIBM T2 Clicks" (see UIBS-17). The dialog proposes the path `dashboards`. Templates "Analytics center", "KPI Details" and "Dashboard library" exist and were not used.
- Convert a dashboard to a page: the More actions menu of an in-line dashboard has Create new, Duplicate, Share, Export, Schedule, Printer friendly, Clear all filters, Add to bookmarks, Open record (view mode) and Delete (edit mode). No convert entry on an empty dashboard. Not done.
- Dashboard migration (Migration Center): not done.

## Open points

| Tag | Statement in the monograph | What the runtime wrote | Settled |
|---|---|---|---|
| U-1016 (ch17c, F-WSP-056) | "The dashboard is a page or a variant in the Platform Analytics experience. … Records: not yet observed" | A technical dashboard is a new page (screen type, route, screen, macroponent that extends "Technical dashboard template") in the experience "Advanced Dashboards" (`advanced_dashboards`), linked from five reference fields of the `par_dashboard` row. It was made from a workspace page, not from the Platform Analytics experience. "Edit in UI Builder" was not clicked. | yes |
| U-1017 (ch17c, F-WSP-057) | "Convert a dashboard to a page: … Records: not yet observed" | No convert action found in the menus of an empty in-line dashboard. | no |
| U-1018 (ch17c, F-WSP-060) | "Routes with the paths `ac-kpi-details`, `all-dashboards` and `dashboards`. … Records beyond the routes: not yet observed" | One of the pages made (Dashboards): rows in UIBS-17, proposed path `dashboards`, 6 optional parameters, a relay event row. The other pages and the navigation between them were not made. | partly |
| U-1019 (ch17c, F-WSP-063) | "Dashboard migration: … Records: not yet observed" | Not tested. | no |

## Records
Dashboard "UIBM T28 Tech Dash" `cb9cfd5e83705710d6401665eeaad322`; in the experience "Advanced Dashboards" (not a UIBM experience): screen type `9f9cf99e83705710d6401665eeaad332`, route `4cacf99e83705710d6401665eeaad34b`, screen `d39cf99e83705710d6401665eeaad33e`, macroponent `df9cf99e83705710d6401665eeaad337`, all named "UIBM T28 Tech Dash".
