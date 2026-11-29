# B1-16 Experience settings in the builder (sweep S4-settings, 2026-11-28)

Status: **PASS** (all five steps done interactively in UI Builder 30.1.12; rows read with `now-sdk query -a pdi`).

Files: `snap.py` (snapshot and diff script), `00-created.json` to `07-home-heading-added.json` (one full snapshot of the experience per step).

Starting experience: made in UI Builder with **Create > Experience** (Global scope, App shell UI = Workspace App Shell, URL path `uibm-s16`, Landing path `home`, Roles `canvas_user` left as offered). Not by Table API.

## What each step wrote

| Step (click) | Rows written | Detail |
|---|---|---|
| Create > Experience > **Create** | `sys_ux_app_config` (insert), `sys_ux_page_registry` (insert), `sys_security_acl` `now.uibm-s16.*` (insert, by `system`, `type` = `ux_route`, `operation` = `read`), `sys_security_acl_role` (insert, `canvas_user`) | NO `sys_ux_page_property`, no route, no screen at this point. `sys_ux_page_registry.root_macroponent` = `c276387cc331101080d6d3658940ddd2`, `parent_app` = `c86a62e2c7022010099a308dc7c26022`, `admin_panel_table` = `sys_ux_app_config`. `sys_ux_app_config.landing_path` = `home`. |
| **Open experience** (first open of the overview) | `sys_ux_page_property` `chrome_header` and `chrome_footer` (insert, both `type` = `json`, `order` = 1000) | Written about 60 s after the create, when the overview opened. `chrome_header` = `{"privatePage":{"currentScreenLinkConfiguration":{},"globalTools":{"collapsingMenuId":0,"primaryItems":[],"secondaryItems":[]},"searchEnabled":false,"userPrefsEnabled":false},"publicPage":{"actionButtons":[],"logoRoute":{},"menuEnabled":false,"searchEnabled":false}}`. `chrome_footer` = `{"public_page":{"enable_footer_bar":false,"enable_footer_topbar":false,"footer_bar_options":{},"footer_topbar_options":{}}}`. `unique_name` = `global.<registry sys_id>.root.global.<name>`. |
| Settings: tick **Auto-dismiss** for Info, **Save** (first settings save) | 3 new `sys_ux_page_property` rows; `chrome_header` and `chrome_footer` updated; 1 `m2m_app_config_theme` row inserted | `alert_auto_dismiss_config`: `type` = `string`, value = JSON `{"alertTypes":{"critical":{"enabled":false,"timeout":5},"high":{...},"info":{"enabled":true,"timeout":5},"low":{...},"moderate":{...},"positive":{...},"warning":{...}},"showTimer":true}`. `auto_expand_now_alert_message`: `type` = `boolean`, value `false`. `globalSearchDataConfigId`: `type` = `string`, value = the text `null`. `chrome_header`: key `privatePage.notificationsEnabled` = `false` ADDED, key `publicPage.menuEnabled` REMOVED. `chrome_footer`: keys `enable_footer_bar` and `enable_footer_topbar` REMOVED. `m2m_app_config_theme`: `ux_app_configuration` = the app config, `theme` empty, `order` = 0. |
| Side navigation: **Add**, page "UIBM S16 Home", icon Home Outline, label "UIBM S16 Nav Home", group Top, **Save** | `sys_ux_page_property` `chrome_toolbar` (insert); `m2m_app_config_theme` deleted and inserted again | `type` = `json`. Value = `[{"id":"home","label":{"translatable":true,"message":"UIBM S16 Nav Home"},"icon":"home-outline","routeInfo":{"route":"home"},"group":"top","order":100,"badge":{},"presence":{},"availability":{},"viewportInfo":{}}]`. `required_translations` = `[{"message":"UIBM S16 Nav Home","code":"","comment":""}]`. |
| Notifications: tick **Turn on notifications**, **Save** | `chrome_header` updated; `m2m_app_config_theme` deleted and inserted again | `privatePage.notificationsEnabled` `false` -> `true`. No other row. |
| Global search: tick **Show global search** (a field **Search source** appears, default "Service Portal Default Search Application"), **Save** | `chrome_header` and `globalSearchDataConfigId` updated; `m2m_app_config_theme` deleted and inserted again | `privatePage.searchEnabled` `false` -> `true`. `globalSearchDataConfigId` value `null` -> `00731b9d5b231010d9a5ce1a8581c7dd` (the `sys_search_context_config` row of that name). `type` stays `string`. |
| App shell change | nothing | See below. |

Every settings Save deletes the experience's `m2m_app_config_theme` row and inserts a new one with an empty `theme` (4 saves: 3 DELETE and 4 INSERT entries in `sys_update_xml` / `sys_update_version`). One row is left: `6a5ec59683b41710d6401665eeaad39f`.

## App shell of the saved experience
The Experience settings page of 30.1.12 has NO app shell field. Sections: General (Title, URL path, Landing path as a page picker, Roles read-only with "Open access controls", Description, "Advanced settings"), Configure alerts, Branding and theming (Theme read-only, "Coral", note "Changing the theme will impact all experiences that share the same app shell", button Theme Builder), Side navigation, Notifications, Global search. The experience overview shows "App shell: Workspace App Shell" as plain text in a definition list, with no control. So the builder gives no way to change the app shell after Create. The only path is the platform form of `sys_ux_page_registry` ("Advanced settings" link); not tried.

## Other observations
- The settings page has one **Save** button in a sticky footer with the state text "Unsaved changes" / "All changes saved". Nothing is written before Save.
- "Advanced settings" links: General -> `sys_ux_page_registry.do`; Side navigation -> the `chrome_toolbar` property row; Notifications and Global search -> the `chrome_header` property row. "Open app config" -> `sys_ux_app_config.do`. "Open access controls" -> `sys_security_acl_list.do?sysparm_query=name=now.uibm-s16.*`.
- The alert **Timeout (seconds)** field shows only for a ticked type; default 5. "Show time label" is disabled until one type is ticked, then ticked (`showTimer` = true).
- Runtime `/now/uibm-s16/home`: the side navigation shows the home icon, the header shows the search icon. (The page body was empty at that time.)

## Deviations from the monograph
See `notes/instance/sweep-results-S4-settings.md`.

## Records created
- `sys_ux_page_registry` `5a0d0d5e83741710d6401665eeaad3ac` "UIBM S16 Settings" (path `uibm-s16`)
- `sys_ux_app_config` `9e0d0d5e83741710d6401665eeaad3a7`
- `sys_security_acl` `6c1dcd5e83741710d6401665eeaad368` (`now.uibm-s16.*`), `sys_security_acl_role` `e81dcd5e83741710d6401665eeaad373`
- `sys_ux_page_property`: `chrome_header` `254dc59e83741710d6401665eeaad310`, `chrome_footer` `ed4dc59e83741710d6401665eeaad314`, `alert_auto_dismiss_config` `81ed099283b41710d6401665eeaad3a7`, `globalSearchDataConfigId` `c5ed099283b41710d6401665eeaad3a2`, `auto_expand_now_alert_message` `c9ed099283b41710d6401665eeaad3ab`, `chrome_toolbar` `c61ecdd283b41710d6401665eeaad337`
- `m2m_app_config_theme` `6a5ec59683b41710d6401665eeaad39f` (three earlier ones deleted by the builder)
- Pages: see `../UIBS-03/result.md`.
