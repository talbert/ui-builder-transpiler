# UIBS-22: Runtime user actions and their stored preferences — result

Status: PARTIAL (7 of 14 points settled, 2 partly, 5 not tested). Run 2026-11-28, about 17:44 to 17:51 Denver time, workspace "UIBM T50 Workspace" (`/now/uibm-t50/list` and one incident record).
All actions were done as **admin**, not as a test user, because the brief forbids impersonation. So "for that user only" was not checked with a second user.
After each action the newest `sys_user_preference` rows of admin were read. Files: `admin-prefs-after-run.json`, `my-list-row.json`.
Every preference write of these screens is a delete and insert (the row always has `sys_created_on` = `sys_updated_on`).

## Catalogue: action > stored record

| Action | Stored | Name and value |
|---|---|---|
| Click a column header (sort) | 2 `sys_user_preference` rows | `incident.db.order` = `short_description`; `incident.db.order.direction` = `DESC`. The names are the classic list names `<table>.db.order` and `<table>.db.order.direction`. |
| Column menu > Filter contains "UIBM" > Apply | nothing on the server | The filter icon gets a count badge. No preference row. |
| Cell menu > Show Matching | nothing on the server | Same. (Entries of the cell menu: Show Matching, Filter Out.) |
| Collapse / expand the list panel (icon left of the list title) | 1 preference row | `workspace.layout.listMenuOpen` = `false` / `true` |
| My Lists > Add new list > Start from existing > "UIBM T51 Open" > name > Create | 1 `sys_ux_my_list` row | `title`, `table` = `incident`, `columns` = `number,short_description,priority,state`, `condition` = `active=true^EQ`, `order` 10, `active` true, `opened_by_link` false, `run_highlighted_values_query` false. The row has no user field and no workspace field; the owner is only in `sys_created_by`. |
| Drag a workspace tab to another place | no server record | The order changes at once. Tabs are kept in the browser: `localStorage` key `__nxui__unified_cache__CANVAS_SESSION_TABS_LOCAL_STORAGE__ux-runtime__canvasSessionTabsData_<sys_ux_page_registry sys_id>` (keys `nextTabId`, `userId`, `experienceId`, `tabConfig`, `language`, `root`, `tab_<n>`). |
| Form section menu > Personalize Form > untick Number > Update Form | 1 preference row | `personalize_incident_uibm_t54` = `number`: name `personalize_<table>_<view name>`, value = comma list of the hidden fields. Tick again > value empty. Mandatory fields are greyed in the dialog. |
| Preferences > Display: Organize form sections and related lists into tabs in classic forms | preference | `tabbed.forms` (true / false) |
| … Put line breaks in lists | preference | `table.wrap` |
| … Show help tips on forms | preference | `glide.ui.accessibility.accessible.tooltips` |
| … Show ability to quick edit favorites | preference | `glide.ui.favorites.quick_edit_enabled` |
| … Use compact spacing mode | 2 preferences | `glide.ui.compact` (true / false) and `glide.ui.polaris.theme.infodensity` (`compact` / `default`) |
| … Always show top navigation | preference | `glide.ui.polaris.ui16_tabs_inside_polaris` |
| … Show results from other menus when filtering menu items | preference | `glide.ui.menu.superFilter.enabled` |
| Preferences > User Experience > "Current start page": Use the page I'm on now | 3 preferences | `my_home_navigation_page` = `/now/uibm-t50/list`; `glide.next_experience.continue_landing_page` = `false`; `glide.next_experience.homepage_title` = `UIBM T50 List Page` |
| … Use Dashboards | same 3 | `my_home_navigation_page` = `$pa_dashboard.do` |
| … Continue where I last left off | same 3 | `glide.next_experience.continue_landing_page` = `true`; `my_home_navigation_page` = the current page |
| … Use the default | same 3 | `my_home_navigation_page` empty; `continue_landing_page` = `false` |
| All menu > "+" | no record yet | Opens the experience "Next Experience All menu editing", page `/now/all-menu-editor/create` ("Tell us about your application menu": Title, Roles, Description). |
| … Title "UIBM T22 Menu" > Create | 1 `sys_app_application` row `3e0a79d283705710d6401665eeaad3ab` | `title`, `order` 100, `active` true, `device_type` `browser`, `category` `e0355b31ef303000a61d5a3615c0fb78`; in the update set. Next page "Add modules to your application menu": Next Experience modules (List, New record, Dashboard, Single record, Folder, Line separator) and Classic modules (List of records, URL, Script, Documentation link, New record, Run a report, …). No module was added. |

Not offered on this list (30.1.12, list of the workspace page): a pin entry or a "Show visualization" entry in the column menu (it holds "Group by" and "Filter" only), and a context menu on the header. The list gear menu holds Rename, Save, Save as, Delete, Edit columns, Reset widths (for a personal list).

## Open points

| Tag | Statement in the monograph | What the runtime wrote | Settled |
|---|---|---|---|
| U-0449 (ch11) | "Our notes do not map each dialog setting to a preference name." | Display (7 switches) and User Experience (start page) mapped, see the catalogue. Theme: see batch H. Accessibility, Notifications, Debugging, Language & Region and the list "Load related lists in classic forms": not done. | partly |
| U-1004 (ch17c, F-WSP-030) | "The tab order changes for the session. Records: not yet observed" | No server record. Browser `localStorage`, one key per experience. | yes |
| U-1005 (ch17c, F-WSP-032) | "Tab hover details … Records: not yet observed" | Not tested. | no |
| U-1015 (ch17c, F-WSP-052) | "One source says a preference stores the user's dashboard choice. The preference name is not yet observed" | Not tested here. (Batch G saw `com.snc.par.dashboards.ui.preferences` with the recently viewed dashboards.) | no |
| U-1022 (ch17c, F-WSP-090) | "One `sys_ux_my_list` row for the user. dev435256 has 0 rows, so the written fields are not yet observed" | Fields observed, see the catalogue. No user reference field. | yes |
| U-1023 (ch17c, F-WSP-094) | "One source says a column sort writes two user preference rows: the sort field and the direction. The preference names are not yet observed" | `<table>.db.order` and `<table>.db.order.direction`. These are the names of the classic list, so the sort is shared with the classic list of that table. Cell edit, export and copy link: not done. | yes |
| U-1024 (ch17c, F-WSP-095) | "Header search and right-click filters: … Stored records: not yet observed" | Nothing is stored on the server for a column filter or for Show Matching. | yes |
| U-1025 (ch17c, F-WSP-096) | "Pin columns, visualization and gallery view: User actions. Stored records: not yet observed" | No pin or visualization entry was found on this list. Not tested. | no |
| U-1029 (ch17c, F-WSP-133) | "Activity stream filters and email tab: … Stored records: not yet observed" | Not tested. | no |
| U-1034 (ch17c, F-WSP-428) | "The change applies to that user only. … Stored records: not yet observed" | One preference `personalize_<table>_<view>` with the hidden field names. A second user was not checked. | yes |
| U-1037 (ch17c, F-WSP-150) | "Search scope choice: … Records: not yet observed" | Not tested. | no |
| U-1048 (ch17c, F-WSP-286) | "Edit the All menu in place: One source calls this "Build Anywhere". Records: not yet observed" | A separate experience `/now/all-menu-editor`; Create writes a `sys_app_application` row. Modules (`sys_app_module`) were not added. | partly |
| U-1051 (ch17c, F-WSP-297) | "Display preferences: Options: … The preference names are not yet observed" | 7 names, see the catalogue. Date and time format and time zone are not on the Display page (they are under Language & Region, not done). | yes for the Display page |
| U-1052 (ch17c, F-WSP-298) | "Landing page choice: … The preference that holds the choice: not yet observed" | `my_home_navigation_page`, with `glide.next_experience.continue_landing_page` and `glide.next_experience.homepage_title`. | yes |

## State left on admin
- All Display switches and the start page were set back by clicks. Their preference rows now exist with the default values (`admin-prefs-after-run.json`).
- The two sort rows `incident.db.order` and `incident.db.order.direction` were deleted with the Table API to restore the default sort.
- Left in place: `workspace.layout.listMenuOpen` = true, `personalize_incident_uibm_t54` = empty, personal list "UIBM T22 My List" `7429751283705710d6401665eeaad39e`, application menu "UIBM T22 Menu" `3e0a79d283705710d6401665eeaad3ab` (no modules).
