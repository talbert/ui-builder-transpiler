# Chapter 11. The Next Experience shell, Unified Navigation and theming

## 11.1 Scope of this chapter

Next Experience is the current user interface of the ServiceNow platform. Polaris is the code name that the record names and property names still use. [PDI] Chapter 1 gives the history of these names.

Unified Navigation is the header of Next Experience. It holds the logo, the menus, the search box and the user menu. [DOC]

A shell is a macroponent that draws the frame around a page. A macroponent is the record that stores one page, one shell or one component as JSON (JavaScript Object Notation). The Unified Navigation shell draws the header and leaves a space for the active experience. [PDI]

An experience is one web application with its own URL path. The platform stores it in `sys_ux_page_registry`. [PDI]

A theme is a named set of style values. A theme hook is one named style value, such as `--now-color--primary-1`. Components read theme hooks as CSS (Cascading Style Sheets) custom properties. [GH]

This chapter covers these record groups:

| Group | Tables |
|---|---|
| Shell application | `sys_ux_app`, `sys_ux_app_property`, `m2m_app_theme` |
| Shell experience | `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_page_property` (the rows of the Unified Navigation App only) |
| Menus | `sys_polaris_menu_config`, `sys_polaris_configurable_menu_item`, `sys_polaris_utility_menu_config`, `sys_ux_registry_m2m_category`, `sys_ux_experience_category` |
| Favorites and History | `sys_ui_bookmark`, `sys_ui_bookmark_group`, `sys_ui_navigator_history` |
| Themes | `sys_ux_theme`, `sys_ux_style`, `m2m_theme_style`, `m2m_app_config_theme`, `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset`, `m2m_style_asset`, `sys_ux_theme_property`, `sys_ux_theme_property_schema`, `sys_ux_theme_customization` |
| Classic themes | `sys_ui_theme`, `sys_ui_base_theme`, `sys_page_theme` |
| Settings | `sys_properties`, `sys_user_preference` |
| Keyboard shortcuts | `sys_ux_keyboard_shortcut_definition`, `sys_ux_keyboard_shortcut`, `sys_ux_keyboard_shortcut_applicability`, `sys_ux_keyboard_shortcut_deny_list` |
| Shell extras | `sys_ux_banner_announcement`, `sys_ux_banner_announcement_config`, `sys_ux_m2m_banner_announcement`, `sys_notification_next_experience_content` |

This chapter uses these terms:

| Term | Meaning |
|---|---|
| sys_id | The 32-character key of one record |
| Scope | The namespace of one application. Each application file belongs to one scope. |
| Update set | A group of recorded changes that an administrator moves to another instance |
| Store app | An application that an administrator installs from the ServiceNow Store |
| Data resource | A named data source on a page or a shell. Components bind to its output. |
| System property | A `sys_properties` row. It holds one setting for the instance. |
| User preference | A `sys_user_preference` row. It holds one setting for one user, or a default for all users. |

All row counts come from the instance dev435256 on 2026-11-26. [PDI] The scope `polaris_app_shell` had version 30.1.2 on that day. The scope `sn_themes` had version 30.1.0. [PDI] No record on the instance states the release family name. [UNSURE]

Our own write tests added four experiences on 2026-11-27. Some counts are higher after that day. The text names those counts. [PDI]

Some video notes name a table `sys_ux_theme_style`. No such table exists on the instance. The real table is `m2m_theme_style`, with the label "UX Theme Style". [PDI] This book uses `m2m_theme_style` only.

All tables in this chapter extend `sys_metadata` unless the text says otherwise. `sys_metadata` is the parent table of application files. So each row carries `sys_scope`, `sys_package`, `sys_policy`, `sys_name` and `sys_update_name`. [PDI]

These tables have no parent table. Their rows are data, not application files: `sys_user_preference`, `sys_ui_bookmark`, `sys_ui_bookmark_group`, `sys_ui_navigator_history`, `polaris_app_shell_app_counts`, `sys_ux_banner_announcement`, `sys_ux_banner_announcement_config` and `sys_ux_m2m_banner_announcement`. [PDI]

## 11.2 The shell at a glance

![A workspace that runs inside the Unified Navigation shell. The dark top bar is the shell. The area below belongs to Service Operations Workspace.](../images/09-runtime-sow-home.jpg)

The top bar in the figure belongs to the shell. The tab bar, the left toolbar and the dashboard belong to Service Operations Workspace. [PDI]

The header has these parts, from left to right: [VID _V2jegw6cmU 2:28] [DOC]

| Part | What it does | Evidence |
|---|---|---|
| Logo | Returns the user to the landing page | [VID j0AnuYdplBA 0:40] |
| Menus | All, Favorites, History, Workspaces, Admin, and menus that an administrator adds | [PDI] [VID svsT5rco43Q 20:17] |
| Contextual app pill | Shows the current location. Its star adds a favorite. | [VID 5IPB9g8aDjk 10:52] |
| Global search | Searches the instance or the current workspace | [VID TFMVBPjsj_g 0:14] |
| Globe | Opens the application scope picker and the update set picker | [VID 5IPB9g8aDjk 14:18] |
| Sidebar discussions | Opens record discussions | [VID xs_ZPqJ0JnI 3:20] |
| Help | Opens help for the page | [VID 5IPB9g8aDjk 15:18] |
| Notifications | Opens the notification list. The gear opens notification preferences. | [VID 5IPB9g8aDjk 16:29] |
| User menu | Profile, Preferences, Impersonate user, Elevate role, Printer friendly version, Log out | [VID 5IPB9g8aDjk 17:15] |

![The Unified Navigation header with the All menu open. The header shows the logo, the menus, the contextual app pill and the utility icons.](../images/req-ch11-02.jpg)

Only administrators see the globe icon. [VID T2XZKhKI3EI 0:00] A red ring around the globe means that a scoped application is selected. [VID 5IPB9g8aDjk 14:18]

More behaviour of the header parts, from the videos:

| Part | Behaviour | Evidence |
|---|---|---|
| Contextual app pill | It shows "ServiceNow" on the home page. It shows "UX Styles" on the list `sys_ux_style.list`. | [VID 5IPB9g8aDjk 10:52] |
| Global search | It groups results by type. An exact record number gives an "exact match" link. A selector limits the search to the instance or to the current workspace. | [VID 5IPB9g8aDjk 12:20] [VID Bg0WMlxYgTA 5:40] |
| Globe | Each picker has a filter and the links "open list", "open selected record" and "back to pickers". | [VID 5IPB9g8aDjk 14:18] |
| Sidebar discussions | The panel has the tabs All, Unread and Favorites. A user can pin it to the right. One discussion belongs to one record. | [VID xs_ZPqJ0JnI 3:20] |
| Help | The panel shows help for the page, or the text "No help article available" with a link. A user can pin it to the right. Guided tours start from it. | [VID 5IPB9g8aDjk 15:18] [VID K9jJ3SybEoA 5:35] |
| Notifications | The gear opens preferences with the sections Workspace and Core UI. | [VID 5IPB9g8aDjk 16:29] |
| User menu | During impersonation or an elevated role, the header shows a coloured top border and a coloured avatar. | [VID 5IPB9g8aDjk 17:15] |
| Phone | A phone icon places calls. | [VID 5IPB9g8aDjk 1:04] |

The header adapts to the browser width. The videos call this auto-reflow. [VID 1Hcr4odti6A 6:42]

Two tables hold reflow rules: `sys_ux_auto_reflow_engine` and `sys_ux_auto_reflow_rule`. Appendix A lists their fields. No source links these rows to the header. [PDI] [UNSURE]

Next Experience also changes classic lists. The New button on a list moved from the left side to the right side. The gear that personalizes a list moved to the top right. [VID T2XZKhKI3EI 1:37] [VID jL5DJecagyQ 6:36]

The record model has two layers. The first layer is the parent app, a `sys_ux_app` row. The second layer is the shell experience, a `sys_ux_page_registry` row with its own routes. Other experiences point at the parent app. [PDI]

![Records of the Unified Navigation shell and their references.](../diagrams/ch11-shell-records.svg)

## 11.3 The Unified Navigation app: records

### 11.3.1 The URL path

`/now/` is the URL prefix of every experience. It is not the path of the shell. The shell experience has `sys_ux_page_registry.path` = `nav/ui`. So shell URLs start with `/now/nav/ui/`. [PDI]

The system property `glide.uxf.framebuster_enabled_paths` has the value `/now/nav/ui,/now/demo/baseaw,/now/app-manager`. This value confirms the full path form. [PDI]

The general URL shape is:

```
/now/<sys_ux_page_registry.path>/<sys_ux_app_route.route_type>/<fields...>/params/<name>/<value>/...
```

The `fields` part holds the required values of the route, in order. The `params` part holds name and value pairs from `sys_ux_app_route.optional_parameters`. [PDI]

### 11.3.2 The registry row

The shell experience is the row `a84adaf4c700201072b211d4d8c260b7` in `sys_ux_page_registry`. Its scope is `polaris_app_shell`. Its package is "Polaris app shell". [PDI]

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_page_registry.title` | `Unified Navigation App` | [PDI] |
| `sys_ux_page_registry.path` | `nav/ui` | [PDI] |
| `sys_ux_page_registry.active` | `true` | [PDI] |
| `sys_ux_page_registry.admin_panel_table` | `sys_ux_app_config` | [PDI] |
| `sys_ux_page_registry.admin_panel` | `e42a5af4c700201072b211d4d8c2607c` ("Unified Navigation App Config") | [PDI] |
| `sys_ux_page_registry.root_macroponent` | `76a83a645b122010b913030a1d81c780` ("UXR Base Experience Shell") | [PDI] |
| `sys_ux_page_registry.parent_app` | `c86a62e2c7022010099a308dc7c26022` ("Unified Navigation app shell") | [PDI] |
| `sys_ux_page_registry.auth_routes` | `{ "custom404":"custom404", "custom403":"custom403" }` | [PDI] |
| `sys_ux_page_registry.page` | empty | [PDI] |

The form label of `root_macroponent` is "App Shell UI". The macroponent "UXR Base Experience Shell" lives in scope `sn_canvas_blank`. It has `category` = `chrome`, `root_component` = `sn-canvas-root` and one property `appId`. [PDI]

The `auth_routes` value names the routes for two error pages. `custom404` is the route for a page that does not exist. `custom403` is the route for a page that the user may not open. Both routes exist on the shell. Section 11.5 lists them. [PDI]

### 11.3.3 The app config row

The row `e42a5af4c700201072b211d4d8c2607c` in `sys_ux_app_config` holds the settings of the shell experience. [PDI]

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_app_config.name` | `Unified Navigation App Config` | [PDI] |
| `sys_ux_app_config.landing_path` | `home` | [PDI] |
| `sys_ux_app_config.active` | `true` | [PDI] |
| `sys_ux_app_config.encode_query_string` | `false` | [PDI] |
| `sys_ux_app_config.disable_auto_reflow` | `false` | [PDI] |
| `sys_ux_app_config.icon` | empty | [PDI] |
| `sys_ux_app_config.description` | empty | [PDI] |

The `landing_path` value `home` is a `route_type`. So `/now/nav/ui` opens `/now/nav/ui/home`. [PDI]

### 11.3.4 The parent app: `sys_ux_app`

`sys_ux_app` has the label "UX App". Reference fields call it "Parent App". One `sys_ux_app` row is a shell-level application that many experiences share. The instance has 22 rows. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_app.name` | Name | translated_field, mandatory | Name of the parent app | `Unified Navigation app shell` [PDI] |
| `sys_ux_app.user_preference_namespace` | UX App namespace | string | Prefix for user preferences and system properties of this app | `glide.ui.polaris` [PDI] |
| `sys_ux_app.theme` | Base theme | reference to `sys_ux_theme` | The default theme of the parent app | `Polaris` [PDI] |
| `sys_ux_app.shell_root` | App Shell Root UI | reference to `sys_ux_macroponent` | The macroponent that draws the shared frame | `Unified Navigation App Shell` [PDI] |
| `sys_ux_app.shell_root_config` | App Shell Root Config | json | Property values for the shell root | see below [PDI] |
| `sys_ux_app.primary_experience` | Primary Experience | reference to `sys_ux_page_registry` | The main experience of the parent app | `Unified Navigation App` [PDI] |
| `sys_ux_app.multiple_experiences` | Multiple Experiences | boolean, default `false` | States that the parent app holds more than one experience | `true` [PDI] |
| `sys_ux_app.active` | Active | boolean, default `true` | Turns the parent app on | `true` [PDI] |

The field hint of `user_preference_namespace` reads: "Use this value as a prefix for UXF user preferences and system properties, for example [namespace].theme.variant". [PDI]

The field hint of `theme` reads: "This theme can be overridden by the [namespace].theme.custom system property". [PDI]

With the namespace `glide.ui.polaris`, the two hints give the names `glide.ui.polaris.theme.variant` and `glide.ui.polaris.theme.custom`. Share update sets and the official documents use exactly these names. [SHARE] [DOC] Section 11.13 covers them.

The table-level ACL (access control list) rules of `sys_ux_app` need the role `ui_builder_admin` for all four operations. [PDI]

The Unified Navigation parent app has this `shell_root_config`:

```json
{ "globalNavigationConfig": { "type":"APP_PROPERTY", "id":"globalNavigationConfig" } }
```

The value type `APP_PROPERTY` tells the shell root to read a `sys_ux_app_property` row. The `id` is the name of that row. [PDI]

The instance has these 22 parent apps: [PDI]

| Name | Namespace | Base theme | Shell root | Primary experience | Multiple | Scope |
|---|---|---|---|---|---|---|
| Unified Navigation app shell | `glide.ui.polaris` | Polaris | Unified Navigation App Shell | Unified Navigation App | true | `polaris_app_shell` |
| IAR Base App | `glide.ui.iar` | IAR Configuration Workspace Theme | Unified Navigation App Shell | empty | true | `global` |
| NLU WB App Shell | empty | NLU WB Theme | Unified Navigation App Shell | NLU Workbench | false | `sn_nlu_workbench` |
| Unified Developer App Shell | `glide.ui.udc` | ServiceNow developer, tools and admin theme | Unified Developer App Shell | empty | false | `sn_udc` |
| Builder App Shell | `glide.ui.builder` | ServiceNow developer, tools and admin theme | empty | empty | false | `sn_udc` |
| Unified Developer App Shell - Search | empty | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_udc` |
| Workflow Studio New Asset Creation | `sn_wfs_asset_creation` | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_workflow_studio` |
| Trigger designer | `sn_trigger_ux` | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_triggers` |
| Creator Studio Navigation App shell | `cs.nav.app.shell` | Polaris | empty | empty | false | `sn_creatorstudio` |
| Catalog Builder UX App | empty | ServiceNow developer, tools and admin theme | Catalog Builder App Shell | empty | true | `sn_catalog_builder` |
| ServiceNow Studio Base App | empty | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_sns` |
| Process Automation Base App | empty | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_pa_designer` |
| SN BA Core App Shell | empty | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_studio_commons` |
| Theme Builder Base App | empty | ServiceNow developer, tools and admin theme | UXR Base Unified AppShell | empty | false | `sn_theme_builder` |
| ServiceNow Base Theme App Shell | empty | ServiceNow developer, tools and admin theme | empty | empty | false | `sn_cmpnt_builder` |
| Playbook Portal App | empty | Polaris | UXR Base Unified AppShell | Playbook Experience Portal | false | `sn_playbook_exp` |
| Playbook Mobile App | empty | Polaris | UXR Base Unified AppShell | Playbook Experience Mobile | false | `sn_playbook_exp` |
| PAR Export App | empty | Polaris | empty | empty | false | `sn_dynamic_render` |
| ACE Base App | empty | ACE Base Theme | UXR Base Unified AppShell | empty | false | `sn_ace` |
| UXR Base Unified App | empty | empty | UXR Base Unified AppShell | empty | false | `sn_canvas_blank` |
| Conversational Interfaces App | empty | CI Settings Theme | CI Settings App Shell | empty | false | `sn_ci_landing_exp` |
| Portal UI Template Parent App | empty | Portal UI Template Theme | Portal App Shell (Deprecated) | empty | false | `sn_portal_starte_0` |

No parent app lives in a customer scope (a scope that starts with `x_`) on this instance. [PDI]

### 11.3.5 The parent app property: `sys_ux_app_property`

`sys_ux_app_property` stores one named value for a parent app. The instance has one row. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_app_property.parent_app` | Parent App | reference to `sys_ux_app`, mandatory | The parent app that owns the value | `Unified Navigation app shell` [PDI] |
| `sys_ux_app_property.name` | Name | translated_field, mandatory | The name that `shell_root_config` uses as `id` | `globalNavigationConfig` [PDI] |
| `sys_ux_app_property.value` | Value | string (8000) | The value, here JSON text | see below [PDI] |

The one row has the sys_id `9d47e267c7023010099a308dc7c260fe` and the scope `polaris_app_shell`. Its `value` is: [PDI]

```json
{ "features": {
    "record": { "_default": { "experiencePriorityList": [ ] } },
    "list":   { "_default": { "experiencePriorityList": [ { "name": "Polaris App", "sysId": "a84adaf4c700201072b211d4d8c260b7" } ] } },
    "search": { "_default": { "experiencePriorityList": [ { "name": "Polaris App", "sysId": "a84adaf4c700201072b211d4d8c260b7" } ] } },
    "inbox":  { "_default": { "experiencePriorityList": [
        { "name": "Service Operations Workspace", "sysId": "aa881cad73c4301045216238edf6a716" },
        { "name": "CSM/FSM Configurable Workspace", "sysId": "c4e321a3530210102c30ddeeff7b12f6" } ] } } } }
```

The JSON keys have these meanings in the data:

| Key | What it holds | Evidence |
|---|---|---|
| `features` | One entry per shell feature: `record`, `list`, `search`, `inbox` | [PDI] |
| `_default` | The default entry of a feature. No other entry name appears on the instance. | [PDI] |
| `experiencePriorityList` | An ordered list of experiences that can serve the feature | [PDI] |
| `name` | A label for the experience | [PDI] |
| `sysId` | The sys_id of a `sys_ux_page_registry` row | [PDI] |

`a84adaf4...` is the Unified Navigation App itself. `aa881cad...` is Service Operations Workspace. `c4e321a3...` has no registry row on this instance, because the CSM workspace is not installed. [PDI]

The name "Polaris App" in the JSON does not match the registry title "Unified Navigation App". The `sysId` is the same row. [PDI]

The shell reads this value together with the page property `featureRoutes` of the chosen experience. Section 11.4 shows that pairing. No record states the exact run-time rule. [UNSURE]

### 11.3.6 The shell root macroponent

`sys_ux_app.shell_root` points at the macroponent "Unified Navigation App Shell" (`f51912f4c700201072b211d4d8c26010`). Its scope is `polaris_app_shell`. Its `category` is `chrome`. [PDI]

It extends the macroponent "UXR Base Unified AppShell" (`aededa80c782201072b211d4d8c2604c`) in scope `sn_canvas_blank`. That parent has `root_component` = `sn-canvas-appshell-root`. [PDI]

The shell root has one property, `globalNavigationConfig`, with `fieldType` `object`. [PDI]

Its composition is this tree of element IDs and components: [PDI]

```
snCanvasAppshellLayout   sn-canvas-appshell-layout (sn_canvas_core)
    globalNavigationConfig = "@context.props.globalNavigationConfig"
  polarisLayout          sn-polaris-layout (polaris_app_shell)
      userMeta = "@elements.snCanvasAppshellLayout.canvasSession.user"
      userPreferences = "@elements.snCanvasAppshellLayout.canvasSession.user.preferences"
      userSession = "@elements.snCanvasAppshellLayout.canvasSession"
      userSettingsAccess = "@data.polaris_user_settings_access_query.output.data.GlideUserSettingsAccess_Query.userSettingsAccess"
      polarisSearchContexts = "@data.polaris_page_properties_query.output.data.GlidePolarisPageProperties_Query.polarisPageProperties.searchContextProperties"
      selectedContent = "@elements.snCanvasAppshellLayout.selectedContent"
      headerConfig = "@elements.snCanvasAppshellLayout.activeExperienceChromeSettings"
      headerLogoTarget = "@data.polaris_app_shell_header_logo_target.output.data"
      coreUILogoSrc = "@data.polaris_app_shell_header_company_logo.output.result"
      menuHeaders = "@data.polaris_app_shell_menu_headers.output.result"
      nowAssistSettings = "@data.polaris_app_shell_now_assist_settings.output.data.now.nowAssistUtility"
    snCanvasAppshellMain sn-canvas-appshell-main (sn_canvas_core)
    snCanvasLayoutError  sn-canvas-error (sn_canvas_chrome)
  snCanvasLayoutUCM      sn-canvas-ucm (sn_canvas_chrome)
```

The tree shows four facts:

1. The component `sn-polaris-layout` draws the header. [PDI]
2. The component `sn-canvas-appshell-main` is the place where the active experience renders. [PDI]
3. The header reads its menus from the data resource `polaris_app_shell_menu_headers`. [PDI]
4. The header reads `headerConfig` from `activeExperienceChromeSettings`. So each experience gives its own header settings to the shell. [PDI]

The shell root reads at least six data resources. Their names are in the bindings: `polaris_user_settings_access_query`, `polaris_page_properties_query`, `polaris_app_shell_header_logo_target`, `polaris_app_shell_header_company_logo`, `polaris_app_shell_menu_headers` and `polaris_app_shell_now_assist_settings`. [PDI]

### 11.3.7 The second shell experience: ATF Unified Nav

The scope `polaris_app_shell` holds a second registry row for the Automated Test Framework (ATF). [PDI]

| Record | Field | Value | Evidence |
|---|---|---|---|
| `sys_ux_page_registry` | `title` | `ATF Unified Nav` | [PDI] |
| `sys_ux_page_registry` | `path` | `atf/unified` | [PDI] |
| `sys_ux_app_config` (`0d996e47076320105fca5d1aead30067`) | `name` | `ATF Unified Navigation Config` | [PDI] |
| `sys_ux_app_config` | `landing_path` | `nav` | [PDI] |
| `sys_ux_page_property` | `name`, `type`, `value` | `isATF`, `boolean`, `true` | [PDI] |
| `sys_ux_app_route` | `route_type` | `nav` | [PDI] |
| `sys_ux_screen` | `name` | `nav default` | [PDI] |

The screen "nav default" uses a macroponent `nav` with an empty composition. Its `macroponent_config` is: [PDI]

```json
{"label":"","bare":true,"scrollable":"y","headerLevel":"1","interceptNotifications":false,"propagateNotifications":false}
```

## 11.4 Page properties on the shell experience

A page property is a `sys_ux_page_property` row. It stores one named setting for one experience. Chapter 3 gives the full field list. This section gives the fields again in short and then the six rows of the shell.

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_ux_page_property.page` | reference to `sys_ux_page_registry`, mandatory | The experience | `Unified Navigation App` [PDI] |
| `sys_ux_page_property.name` | string (100) | The setting name | `featureRoutes` [PDI] |
| `sys_ux_page_property.type` | string, default `string` | One of `string`, `integer`, `boolean`, `choicelist`, `short_string`, `json` | `json` [PDI] |
| `sys_ux_page_property.value` | string (8000) | The setting value | see below [PDI] |
| `sys_ux_page_property.route` | reference to `sys_ux_app_route` | The route that the value applies to. Empty means the whole experience. | `Search Results` [PDI] |
| `sys_ux_page_property.order` | integer, default 1000 | Evaluation order. Lower values go first. | `1000` [PDI] |
| `sys_ux_page_property.unique_name` | string | A generated key | `global.a84adaf4c700201072b211d4d8c260b7.root.featureRoutes` [PDI] |

The table has more fields: `choices`, `description`, `suffix`, `required_translations`, `sys_domain` and `sys_domain_path`. [PDI] Chapter 3 covers them.

Three patterns of `unique_name` appear: `<scope>.<page sys_id>.root.<name>`, `<scope>.<page sys_id>.root.global.<name>` and `<scope>.<page sys_id>.route.<name>.<route sys_id>`. [PDI]

The first part is not always the scope of the row. The `featureRoutes` row is in scope `polaris_app_shell`, but its `unique_name` starts with `global`. [PDI]

The Unified Navigation App has six page properties. Three of them belong to other scopes. [PDI]

| # | `name` | `type` | `route` | Scope of the row | Evidence |
|---|---|---|---|---|---|
| 1 | `featureRoutes` | `json` | empty | `polaris_app_shell` | [PDI] |
| 2 | `global_search_configurations` | `json` | Search Results | `polaris_app_shell` | [PDI] |
| 3 | `globalSearchDataConfigId` | `string` | Search Results | `polaris_app_shell` | [PDI] |
| 4 | `chrome_header` | `json` | empty | `sn_upgrade_mgmt` | [PDI] |
| 5 | `chrome_header` | `json` | empty | `sn_notif_dashboard` | [PDI] |
| 6 | `chrome_footer` | `json` | empty | `sn_upgrade_mgmt` | [PDI] |

### 11.4.1 `featureRoutes`

`featureRoutes` maps a shell feature to a route of this experience. The exact value is: [PDI]

```json
{ "list": { "_default": { "routeInfo": { "route": "classic",
      "params": [ { "name": "target", "mapping": { "address": "target" } } ] } } },
  "search": { "_default": { "routeInfo": { "route": "search",
      "fields": [ { "name": "globalSearchViewConfigId", "mapping": { "address": "globalSearchViewConfigId" } } ],
      "params": [ { "name": "searchTerm", "mapping": { "address": "searchTerm" } },
                  { "name": "searchContext", "mapping": { "address": "searchContext" } },
                  { "name": "globalSearchDataConfigId", "mapping": { "address": "globalSearchDataConfigId" } },
                  { "name": "backButtonLabel", "mapping": { "address": "backButtonLabel" } } ] } } } }
```

| Key | What it holds | Evidence |
|---|---|---|
| top-level key (`list`, `search`) | The feature name. It matches a key under `features` in `globalNavigationConfig`. | [PDI] |
| `_default` | The default entry of the feature | [PDI] |
| `routeInfo.route` | A `sys_ux_app_route.route_type` of this experience | [PDI] |
| `routeInfo.fields` | Values for the required URL fields of the route | [PDI] |
| `routeInfo.params` | Values for the optional parameters of the route | [PDI] |
| `name` | The route field name or parameter name | [PDI] |
| `mapping.address` | The name of the incoming value to copy | [PDI] |

The pairing works like this in the data. For the feature `list`, `globalNavigationConfig` names "Polaris App" first. The `featureRoutes.list` entry of that experience names the route `classic` with the parameter `target`. So a list request opens the classic list page inside the shell. [PDI]

### 11.4.2 Search properties

`global_search_configurations` sits on the route "Search Results". Its value is: [PDI]

```json
{ "globalSearchViewConfigId": "0f8b85d0c7922010099a308dc7c2606a", "globalSearchRoute": "search" }
```

`globalSearchDataConfigId` sits on the same route. Its value is `c861cea2c7022010099a308dc7c26041`. [PDI]

### 11.4.3 Chrome properties from other scopes

Chrome is the word for the frame parts around a page, such as the header and the footer. The two `chrome_header` rows hold the same value: [PDI]

```json
{"privatePage": {"userPrefsEnabled": false, "searchEnabled": false, "currentScreenLinkConfiguration": {},
   "globalTools": {"collapsingMenuId": 0, "primaryItems": [], "secondaryItems": []}},
 "publicPage": {"menuEnabled": false, "searchEnabled": false, "logoRoute": {}, "actionButtons": []}}
```

The `chrome_footer` row holds: [PDI]

```json
{"public_page": {"enable_footer_topbar": false, "footer_topbar_options": {}, "enable_footer_bar": false, "footer_bar_options": {}}}
```

These three rows belong to the store apps `sn_upgrade_mgmt` and `sn_notif_dashboard`. They still have `page` = Unified Navigation App. The values look like builder defaults. No source says why they sit on the shell experience. [UNSURE]

A workspace export on GitHub supports the reading "builder defaults". UI Builder wrote `chrome_header` and `chrome_footer` for a new experience eight seconds after the registry row. Both rows have `type` = `json`. [GH] The values there are close to the values above:

```json
{ "privatePage": { "userPrefsEnabled": false, "searchEnabled": false, "currentScreenLinkConfiguration": {},
                   "globalTools": { "collapsingMenuId": 0, "primaryItems": [], "secondaryItems": [] },
                   "notificationsEnabled": false },
  "publicPage": { "searchEnabled": false, "logoRoute": {}, "actionButtons": [] } }
```

```json
{"public_page":{"footer_topbar_options":{},"footer_bar_options":{}}}
```

The export has the key `notificationsEnabled` and no key `menuEnabled`. So the default value differs a little between builder versions. [GH] [PDI]

Test UIBT-10 changed these two values on two new experiences. [TEST] The header value turned on the search box and added one user menu. The footer value set `enable_footer_topbar` and `enable_footer_bar` to `true`. One experience used the Portal App Shell (Deprecated). There the search box, the menu items and a footer element showed. The other experience used the Workspace App Shell inside Unified Navigation. There nothing of the values was visible. So in this test the header and footer values acted on the portal shell only.

The experience settings of UI Builder 30.1.12 show these values as switches. Test UIBT-10 saw the switches on the experience with the Portal App Shell (Deprecated). [TEST] `enable_footer_topbar` is "Primary footer". `enable_footer_bar` is "Secondary footer". `privatePage.searchEnabled` is "Enable for private pages" under Global search. For the experience with the Workspace App Shell, the same test recorded only the sections General, Configure alerts, and Branding and theming. It recorded no footer switch there. [TEST]

Test B1-16 saw another thing on the Workspace App Shell. [TEST] There the first settings Save removed the two keys `enable_footer_bar` and `enable_footer_topbar` from the `chrome_footer` value. So the two findings come from two shells. On the portal shell the settings page shows the two footer switches. On the workspace shell a settings Save drops the two footer keys. No test saved the settings page of a portal shell experience. [UNSURE]

Test B1-16 followed the settings page for a Workspace App Shell experience that the builder made. [TEST] Create > Experience wrote the app configuration, the registry row and the `ux_route` ACL `now.<path>.*` with the role `canvas_user`. It wrote no page property. `chrome_header` and `chrome_footer` came at the first open of the experience. The first settings Save then created three more properties: `alert_auto_dismiss_config` (`type` = `string`, JSON text), `auto_expand_now_alert_message` (`type` = `boolean`) and `globalSearchDataConfigId` (`type` = `string`, the text `null`). The Save that added the first side navigation item created `chrome_toolbar` with `type` = `json`. For this shell, **Turn on notifications** sets `privatePage.notificationsEnabled`, and **Show global search** sets `privatePage.searchEnabled` and fills `globalSearchDataConfigId`. The settings page has no app shell field. Chapter 3, section 3.15, and Chapter 9, section 9.3.1, give the full tables. Section 11.13.12 describes what each settings Save does to the theme link.

### 11.4.4 What the shell does not have

The shell experience has no page property for menus. The menus come from the `sys_polaris_*` tables through the data resource `polaris_app_shell_menu_headers`. [PDI]

A workspace has many more chrome properties than the shell. Asset Workspace has `chrome_tab`, `chrome_header`, `chrome_preferences`, `chrome_main`, `chrome_toolbar`, `view` and `featureRoutes`, plus five configuration ID properties. [PDI] Chapter 9 covers those properties.

## 11.5 Routes on the shell experience

A route is a `sys_ux_app_route` row. It maps one URL segment to one page. Chapter 3 gives the full field list. The fields that matter here are:

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_app_route.route_type` | The URL segment after the experience path | `classic` [PDI] |
| `sys_ux_app_route.fields` | Required URL values, as a comma list | `table,sysId` [PDI] |
| `sys_ux_app_route.optional_parameters` | Names of optional parameters, as a comma list | `target` [PDI] |
| `sys_ux_app_route.app_config` | The experience settings row that owns the route | `Unified Navigation App Config` [PDI] |
| `sys_ux_app_route.screen_type` | The page (screen collection) that the route opens | `Classic` [PDI] |
| `sys_ux_app_route.parent_macroponent` | The macroponent that holds the viewport for the page | `UXR Base Experience Shell` [PDI] |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | The element ID of that viewport | empty on the route `classic`; `viewport_ldd` on the route `move-event` [PDI] |

The Unified Navigation App Config has 13 routes. All have `interoperable` = `false` and `order` = `0`. Eleven have `parent_macroponent` = UXR Base Experience Shell and an empty `parent_macroponent_composition_element_id`. The text below the table names the other two. [PDI]

| Name | `route_type` | `fields` | `optional_parameters` | Scope or package |
|---|---|---|---|---|
| Home | `home` | empty | empty | `polaris_app_shell` |
| Classic | `classic` | empty | `target` | `polaris_app_shell` |
| Search Results | `search` | `globalSearchViewConfigId` | `searchTerm,globalSearchDataConfigId,backButtonLabel,searchContext,searchFilters,facetFilters,disableSpellCheck,paginationToken,sortFilters,routeConfigId,workspaceSiteName` | `sn_search_result_w`, package "@devsnc/sn-search-result-wrapper" |
| Notifications | `notifications` | `table,sysId` | empty | `polaris_app_shell` |
| Custom 404 | `custom404` | empty | empty | `polaris_app_shell` |
| custom403 | `custom403` | empty | empty | `polaris_app_shell` |
| Admin home record | `record` | `table,sysId` | `query,extraParams,views,selectedTabIndex` | `sn_admin_center` |
| Admin Home Dashboard Simple List | `simplelist` | `table` | `listTitle,query,disableInlineEditing,listView` | `sn_admin_center` |
| Admin Home Dashboard KPI | `ac_kpi_details` | `uuid` | `scoreDate,breakdowns,domain,aggregate` | `sn_admin_center` |
| Schedule | `schedule` | `table,sysId` | empty | `global`, package Advanced Schedules Support |
| Add Event | `add-event` | `dateRange,encodedQuery,scheduleSpanSysId,timeZone` | empty | `global`, package Advanced Schedules Support |
| Move Event | `move-event` | `sysId,difference,isSeries,newStartDate,newEndDate,curStartDate,timeZone` | empty | `global`, package Advanced Schedules Support |
| Excluded Password Lists | `excluded-password-lists` | empty | empty | `global`, package Password Policy |

The route "Add Event" has `parent_macroponent` = "Schedule Default" and the element ID `viewport_pux`. The route "Move Event" has the same parent and the element ID `viewport_ldd`. So these two pages open inside the Schedule page, not inside the shell viewport. [PDI]

The route "Excluded Password Lists" has `sys_policy` = `read`. [PDI]

Eight of the 13 routes belong to other scopes: three in `sn_admin_center`, four in `global` and one in `sn_search_result_w`. So a store app or a Global-scope plugin can add a page to the shell. It adds a route with `app_config` = Unified Navigation App Config from its own scope. It does not edit any `polaris_app_shell` record. [PDI]

This fact matters for a transpiler. Scope is a property of each record, not of the experience. [PDI]

## 11.6 The `classic` route: how the shell wraps UI16 pages

UI16 is the older user interface. This book calls its pages classic pages. Examples are `incident_list.do` and `home.do`. The shell shows a classic page through one route and one component. [PDI]

![The chain of records behind the classic route.](../diagrams/ch11-classic-route.svg)

The chain has five records:

| Step | Table | sys_id | Key values | Evidence |
|---|---|---|---|---|
| 1 | `sys_ux_app_route` | `a239f71a070c20105fca5d1aead300d6` | `route_type` = `classic`, `optional_parameters` = `target`, `fields` empty | [PDI] |
| 2 | `sys_ux_screen_type` | `1a39fbd6070c20105fca5d1aead300f8` | `name` = `Classic` | [PDI] |
| 3 | `sys_ux_screen` | `6239f71a070c20105fca5d1aead300a8` | `name` = `Classic Default`, `order` = 0, `active` = true, `macroponent_config` = `{ "target" : "home.do", "bare" : true }`, `event_mappings` = `[ ]` | [PDI] |
| 4 | `sys_ux_macroponent` | `1239fbd6070c20105fca5d1aead300ff` | `name` = `Classic`, `category` = `page`, extends "Page Template" (`19be392623033300f4b4c50947bf65ba`) | [PDI] |
| 5 | `sys_ux_macroponent` | `9928b8e08a055e1e590e0bca7c5456b0` | `name` = `sn-legacy-screen`, `category` = `component`, `root_component` = `sn-legacy-screen`, scope `polaris_app_shell` | [PDI] |

The URL shape is: [PDI] [DOC]

```
/now/nav/ui/classic/params/target/<URL-encoded classic URL>
```

The route record stores only the parameter name `target`. The `params/<name>/<value>` form is the general URL form for optional parameters. [PDI]

![The Incidents list inside the shell. The URL was `/now/nav/ui/classic/params/target/incident_list.do`.](../images/req-ch11-04.jpg)

The screen sets the default `target` to `home.do`. So `/now/nav/ui/classic` with no target opens `home.do`. [PDI]

The page macroponent "Classic" has these parts: [PDI]

| Field | Value |
|---|---|
| `sys_ux_macroponent.props` | One property `target`: string, `readOnly` true, `defaultValue` `""` |
| `sys_ux_macroponent.layout` | `default.type` = `grid`; rules `"grid-template-rows":"minmax(400px,auto)"`, `"grid-template-columns":"1fr"`, `"grid-template-areas":"\"main\""`, `"height":"100%"` |
| `sys_ux_macroponent.composition` | One element: `elementId` = `legacy_screen_1`, `elementLabel` = "Legacy Screen 1", `slot` = `Main`, `definition.id` = `9928b8e08a055e1e590e0bca7c5456b0` |

The component `sn-legacy-screen` has two properties: [PDI]

| Property | Type | Mandatory | Description on the record |
|---|---|---|---|
| `src` | string | yes | "The url of the classic screen to load" |
| `userSettings` | json | yes | "User preferences" |

The rows of `sn-legacy-screen` do not say how the classic URL loads (read-only case UIBT-148). They hold only `src`, `userSettings` and the source script name `polaris-app-shell`. [PDI] The code of that script does say it (read-only case UIBT-135). The asset `polaris-app-shell/index` in `sys_ux_lib_asset.content` defines `sn-legacy-screen` with `view:()=>null`. The app shell itself makes `<iframe id="gsft_main">` for the classic route. [PDI] So an inline frame is the way. The DOM was not opened, so the place of the frame is not seen. [UNSURE]

A classic page can detect the shell. The official documents give two client globals: `NOW.isUsingPolaris` and `NOW.isPolarisWrapper`. They also give this script, which moves a bare classic page into the shell: [DOC]

```js
if (NOW.isUsingPolaris && (!top.NOW || top.NOW.isPolarisWrapper !== "true")) {
    var currentPath = window.location.pathname + window.location.search;
    top.window.location.href = "/now/nav/ui/classic/params/target/" + encodeURIComponent(currentPath)
}
```

Two system properties support the wrapper: [PDI]

| Property | Value | Description on the record |
|---|---|---|
| `glide.ui.concourse.onmessage_enforce_same_origin` | `true` | "Enforce origin check before propagating messages (sent via window.postMessage) in the UI." |
| `glide.ui.next_experience.navigate_without_reload_supported` | `true` | none |

The History table stores classic pages and experience pages in different ways. A classic page has `sys_ui_navigator_history.url` = `incident_list.do?sysparm_clear_stack=true` and an empty `ui_type`. The row does not store the `/now/nav/ui/classic` prefix. An experience page has a URL such as `/now/app-manager/home/plugin/id/com.glide.hub.action_step.jsonparser/details` and `ui_type` = `polaris`. [PDI]

Classic lists and forms still use Jelly, the older server-side template language. The shell wraps them and gives them new styles. UI macros and UI pages keep working. [VID E-CFQsJgLKg 10:59]

## 11.7 The `home` route: landing pages

The route `home` opens the screen collection "Next Experience Home" (`c7d73ab4c740201072b211d4d8c26016`). It has three screens on the shell app config. A screen is one variant of a page. [PDI]

| Screen name | `order` | Scope | Evidence |
|---|---|---|---|
| Admin Next Experience Landing Page | 90 | `sn_admin_center` | [PDI] |
| Next Experience Landing Page - Admin Role | 99 | `polaris_app_shell` | [PDI] |
| Next Experience Landing Page | 1000 | `polaris_app_shell` | [PDI] |

The lowest `order` that fits the user wins. Chapter 3 gives the variant rules. So an administrator with the Admin Center role sees the Admin Center landing page. [PDI]

The default landing page uses the macroponent `7e476d4909697010f8778f1fbf1997d2`. That macroponent has these parts: [PDI]

- A data resource `landing_page_favorites_getter_1` of the REST type.
- A dispatched event `GLOBAL_NAVIGATION_REQUESTED`.
- A client state parameter `collapsedHeader`.
- Layout CSS that uses theme hooks directly: `rgb(var(--now-color_surface--brand-6))` and `rgb(var(--now-color_brand--secondary))`.

Landing pages are normal UI Builder pages in the Unified Navigation App experience. The shipped admin variant and default variant are locked. An author can duplicate them into another scope, add a new variant, or add a new page. Users cannot build their own landing pages. [VID 5fvAfQ3E8dg 17:01]

Related settings:

| Setting | Kind | Value | What it does | Evidence |
|---|---|---|---|---|
| `glide.ui.polaris.landing_page_header_collapsed` | user preference, system default | `false` | Stores the collapsed state of the landing page header | [PDI] |
| `glide.next_experience.user_selected_landing_page_enabled` | system property | `true` | No description on the record. A video says that a property lets users pick a start page in Preferences. | [PDI] [VID FWfn39HqYlg 0:03] |
| `glide.login.home` | system property | `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac` | The home page path after login, and the target of `/`, for a user with no start page preference and no fitting homepage destination rule (test UIBT-151, section 11.7.1). A video gives the default landing path as `/now/nav/ui/home`. | [PDI] [TEST] [VID 5fvAfQ3E8dg 33:58] |
| `glide.banner.image.url` | system property | empty | Description on the record: "URL used when clicking the banner image". A video names it as the target of the logo click. | [PDI] [VID 5fvAfQ3E8dg 46:05] |

The video states that `glide.login.home` must point into `now/nav/ui/`. The last segment can be any page path that you create. [VID 5fvAfQ3E8dg 45:16] The value on the instance is a classic UI page, so the instance does not follow that statement. [PDI] Test UIBT-151 showed that the rule is not needed. [TEST] The platform wraps any value itself: it opens `/now/nav/ui/classic/params/target/<the value, URL-encoded>`. For a value `/now/<path>/<route>` the shell then goes on to that experience.

On an upgraded instance, the old home page stays the landing page until an administrator changes these two properties. [VID 5fvAfQ3E8dg 39:38]

The first login shows an onboarding pop-up on the landing page. [VID FWfn39HqYlg 0:03] The user preference `overview_help.visited.navui` records that the user saw it. Section 11.11 lists the rows. [DOC] [PDI]

With the selector on, a user picks a landing page in Preferences. One video shows it under Display and one under "User experience". [VID FWfn39HqYlg 0:03] [VID 74_UkoNGIfE 8:10]

### 11.7.1 The page after login: test UIBT-151

Test UIBT-151 changed `glide.login.home` on dev435256 for 3 minutes on 2026-11-28, with the owner's agreement. [TEST] Three test users logged in for real at `/login.do`. Then the test set the old value back.

| Value of `glide.login.home` | User | Lands on after login | `/` and `/navpage.do` open |
|---|---|---|---|
| `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac` (stock) | a user with `canvas_user` only, or with no role | `/now/nav/ui/classic/params/target/ui_page.do%3Fsys_id%3D9463...` | the same |
| the same | a user with `itil` and the Service Operations Workspace roles | `/now/sow/home` | `/now/sow` |
| `/now/uibm-t50/home` | a user with `canvas_user` only | `/now/nav/ui/classic/params/target/%2Fnow%2Fuibm-t50%2Fhome`, then the shell goes on to `/now/uibm-t50/home` | `/now/uibm-t50/home` |
| the same | the user with the Service Operations Workspace roles | `/now/sow/home`, as before | `/now/sow`, as before |
| the same, and the user has `my_home_navigation_page` = `$pa_dashboard.do` | a user with `canvas_user` only | the Dashboard Library of Platform Analytics | the same |

**The order of the sources after login.** [TEST]

1. A URL that the same browser asked for as a guest, before the login. The platform returns the user to that URL, for this one login. This is the normal deep link behaviour.
2. The user preference `my_home_navigation_page` (section 11.11). It wins over the property. A row that `admin` wrote for the user worked at the next login of the user.
3. A homepage destination rule (`sys_homepage_destination_rule`) for the roles of the user. On dev435256 the stock rule "SOW Landing Page" sends a user with the Service Operations Workspace roles to `/now/sow/home`. The property `glide.ui.homepage_destination_rules.enabled` is `true`.
4. `glide.login.home`.

The test did not set a preference and a destination rule against each other. [UNSURE] `/now/nav/ui/home` did not change for any user. It stays the Unified Navigation home. [TEST]

More facts from the test. [TEST]

- The new value worked at once, with no cache flush by hand.
- A value with a leading slash, `/now/uibm-t50/home`, works. A classic value with no leading slash, `ui_page.do?...`, works.
- A value `now/...` with no leading slash gave no result. A script timed out before it read the result. [UNSURE]
- **Writing the property seems to flush a cache.** The row has `ignore_cache` = false. After each write some `/$uxapp.do` transactions took 12 to 15 seconds, for a few minutes. Change the property at a quiet time.

An earlier access test saw a test user land on a custom portal page after login. The cause was point 1 above: that browser had asked for the page as a guest. No record made the custom page the landing page. So open `/logout.do` first in a landing page test, and do not open a page as a guest before the login.

## 11.8 How an experience runs inside the shell

### 11.8.1 The link: `sys_ux_page_registry.parent_app`

An experience runs inside the Unified Navigation shell when its `sys_ux_page_registry.parent_app` points at "Unified Navigation app shell" (`c86a62e2c7022010099a308dc7c26022`). On the instance, 81 of 150 experiences do that. [PDI]

Test UIBT-63 found one more case. A Workspace App Shell experience with an empty `parent_app` was still served inside the Unified Navigation frame. [TEST] The stock experience "PA New Model Experience" shows the same. [PDI] A Portal App Shell (Deprecated) experience with an empty `parent_app` was served alone, with no frame. [TEST] With `parent_app` = "UXR Base Unified App", both shells were served with no frame and no styles. [TEST] Section 11.13.13 has the table.

| `parent_app` value | Experiences | Evidence |
|---|---|---|
| Unified Navigation app shell | 81 | [PDI] |
| empty | 34 | [PDI] |
| ServiceNow Studio Base App | 8 | [PDI] |
| Unified Developer App Shell | 6 | [PDI] |
| UXR Base Unified App | 5 | [PDI] |
| 16 other parent apps | 1 each | [PDI] |

On 2026-11-27 the instance had 154 experiences, and 85 of them pointed at the Unified Navigation shell. The four new rows are our test experiences. All four use "Workspace App Shell". [PDI]

An experience has two shell pointers. They do different jobs.

| Field | Points at | Job | Evidence |
|---|---|---|---|
| `sys_ux_page_registry.parent_app` | `sys_ux_app` | Picks the shared outer frame. The frame comes from `sys_ux_app.shell_root`. | [PDI] |
| `sys_ux_page_registry.root_macroponent` | `sys_ux_macroponent` | Picks the inner frame of this experience, for example the workspace tab bar and toolbar. | [PDI] |

The `root_macroponent` values among all 150 experiences are: [PDI]

| App Shell UI (`root_macroponent`) | Experiences |
|---|---|
| UXR Base Experience Shell | 60 |
| Workspace App Shell | 27 |
| ACE Unified Nav App Shell | 19 |
| empty | 15 |
| Breadcrumb App Shell | 4 |
| UIB Blank AppShell | 2 |
| Form Builder App Shell | 2 |
| Portal App Shell (Deprecated) | 2 |
| 19 product-specific shells | 1 each |

Real pairs from the instance: [PDI]

| Experience | `path` | `root_macroponent` | `parent_app` |
|---|---|---|---|
| Service Operations Workspace | `sow` | Workspace App Shell | Unified Navigation app shell |
| Asset Workspace | `assetworkspace` | Workspace App Shell | Unified Navigation app shell |
| CMDB Workspace | `cmdb` | Breadcrumb App Shell | Unified Navigation app shell |
| Admin Center | `admin-center` | ACE Unified Nav App Shell | Unified Navigation app shell |
| Application Manager | `app-manager` | UXR Base Experience Shell | Unified Navigation app shell |
| Sample Experience | `sample-experience` | UXR Base Experience Shell | Unified Navigation app shell |
| UI Builder | `builder/ui` | UIB App Shell | empty |
| Theme Builder | `theme-builder` | UXR Base Experience Shell | Theme Builder Base App |
| Studio | `servicenow-studio` | ServiceNow Studio Appshell | Unified Developer App Shell |

UI Builder itself has no parent app. So it opens with its own frame and without the Unified Navigation header. [PDI] Builder experiences open in a new browser tab. Workspaces and classic pages open in the same tab. [VID rUprX1lhVZY 6:19]

Experiences from Share follow the same pattern. Six Share apps in our notes use `parent_app` = `c86a62e2c7022010099a308dc7c26022`. Five of them use the root macroponent `c276387cc331101080d6d3658940ddd2` ("Workspace App Shell"). One uses "UXR Base Experience Shell". [SHARE] The sys_id of the parent app is the same on every instance that we saw. [SHARE] [PDI]

Community exports show the same pair. A workspace that UI Builder made in 2024 has `parent_app` = `c86a62e2c7022010099a308dc7c26022` and `root_macroponent` = `c276387cc331101080d6d3658940ddd2`. UI Builder wrote both values when the author picked the app shell "Workspace app shell". [GH] A workspace export on GitLab from December 2025 carries the same parent app sys_id. [GH]

The display name of `c276387cc331101080d6d3658940ddd2` changed over time. Exports from 2022 show "Agent Workspace App Shell". Newer exports and the instance show "Workspace App Shell". The sys_id is the same. [GH] [PDI]

### 11.8.2 What the shell takes over

The shell is a parent app shell. It takes over search, help, the user profile and Now Assist for the experiences inside it. [VID QjHOqdHRybk 27:46]

The experience still controls its own header settings. The shell binds `headerConfig` to `activeExperienceChromeSettings`. That value comes from the chrome page properties of the active experience. [PDI] Chapter 9 gives the keys of `chrome_header`.

The official documents state the benefit in one sentence: "Access the Core UI and dashboards in the same pane as your Workspace." [DOC]

### 11.8.3 Features and priority lists

The shell asks an experience to serve four features: `record`, `list`, `search` and `inbox`. [PDI]

| Feature | Priority list in `globalNavigationConfig` | Route that serves it |
|---|---|---|
| `record` | empty | none named |
| `list` | Unified Navigation App | `classic` with `target`, from `featureRoutes.list` of the shell experience |
| `search` | Unified Navigation App | `search`, from `featureRoutes.search` of the shell experience |
| `inbox` | Service Operations Workspace, then CSM/FSM Configurable Workspace | from `featureRoutes` of that workspace |

A workspace declares its own feature routes. Asset Workspace has a `featureRoutes` value that starts `{"record":{"_default":{"routeInfo":{"route":"record...`. [PDI]

Our notes hold no test of how the shell picks between the priority list and the active experience. [UNSURE]

### 11.8.4 Session data from the shell

Pages inside the shell can read session data. The bindings are `@context.session.user.*` in a property and `api.context.session.user.*` in a client script. The values include `fullName`, `firstName`, `sys_id`, the date format, roles, the time zone and preferences. [VID QjHOqdHRybk 48:48] [VID 8wq_IGtMYNE 5:35]

### 11.8.5 The Workspaces menu link

An experience shows in the Workspaces menu when it has a category row. The row lives in `sys_ux_registry_m2m_category` and points at the `sys_ux_experience_category` row "Workspace". [DOC] [VID OhoLGbbXCEM 0:39]

The fields of `sys_ux_registry_m2m_category` are: [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `sys_ux_registry_m2m_category.page_registry` | UX Application | reference to `sys_ux_page_registry` | The experience |
| `sys_ux_registry_m2m_category.experience_category` | Experience Category | reference to `sys_ux_experience_category` | The category, here "Workspace" |
| `sys_ux_registry_m2m_category.order` | Order | decimal | Position in the menu, when sorting is on |

Seven shipped experiences have that row on the instance: Knowledge Center, Service Operations Workspace, Process Mining Workspace, Asset Workspace, ITOM Infra Services Workspace, CMDB Workspace and Request App Workspace. Their `order` is empty. [PDI]

Two of our test workspaces also have the row, with `order` = `1000`: "UIBM Scoped WS" and "UIBM GlobalApp WS". [PDI] Section 11.9.5 gives the steps.

`sys_ux_experience_category` has two rows on the instance, both in scope `global`: [PDI]

| `name` | sys_id |
|---|---|
| Workspace | `afb4e3e173322010f0ca1e666bf6a726` |
| Portal | `e1015c1e737a2010f0ca1e666bf6a78c` |

Community exports use the same Workspace sys_id. One GitHub export has `order` = `500`. The author typed that value in the related list "UX Application Category M2Ms". One GitLab export has an empty `order`. [GH] So a transpiler can hard-code `afb4e3e173322010f0ca1e666bf6a726` for the Workspace category. [GH] [PDI]

### 11.8.6 Walk-through: Service Operations Workspace

| Record | Value | Evidence |
|---|---|---|
| `sys_ux_page_registry` | sys_id `aa881cad73c4301045216238edf6a716`, `path` = `sow`, scope `sn_sow` | [PDI] |
| `sys_ux_page_registry.root_macroponent` | "Workspace App Shell" (`c276387cc331101080d6d3658940ddd2`) | [PDI] |
| `sys_ux_page_registry.parent_app` | "Unified Navigation app shell" | [PDI] |
| `sys_ux_page_registry.admin_panel` | `sys_ux_app_config` `4d69d0ed73c4301045216238edf6a7ea` | [PDI] |
| `sys_ux_app_config` | `name` = "Service Operations Workspace", `landing_path` = `home`, `icon` = `workflow_outline` | [PDI] |
| `sys_ux_app_route` | 85 routes on that app config | [PDI] |
| `m2m_app_config_theme` | theme "Service Operations Workspace Theme" | [PDI] |
| `sys_ux_registry_m2m_category` | category Workspace | [PDI] |
| `sys_app_module` | link `/now/sow`, role `sn_sow.sow_home` | [PDI] |
| `sys_ux_app_property` | named in `globalNavigationConfig.features.inbox` | [PDI] |

The URL `/now/sow` has no `nav/ui` part. The shell still draws the header, because the registry row names the parent app. [PDI]

## 11.9 Menus, Favorites and History

### 11.9.1 What users see

The header has five menus on the instance: All, Favorites, History, Workspaces and Admin. [PDI] The first four shipped with the first Next Experience release. Administrators could add menus one release later. [VID svsT5rco43Q 20:17]

| Menu | Content | Evidence |
|---|---|---|
| All | The application navigator: applications, optional categories and modules that the user's roles allow | [VID _V2jegw6cmU 4:02] |
| Favorites | Pages, modules and applications that the user starred | [VID 5IPB9g8aDjk 2:24] |
| History | Pages that the user visited | [VID 5IPB9g8aDjk 7:04] |
| Workspaces | Experiences with the Workspace category that the user can open | [VID _V2jegw6cmU 8:04] |
| Admin | Admin Center items. Only users with the role `sn_admin_center.admin` see it. | [PDI] |

Behaviour that the videos show:

- A user can pin a menu. A pinned menu docks at the left. Only one menu can be pinned at a time. [VID 5IPB9g8aDjk 9:41]
- A filter in the All menu also shows matching favorites first. The filter does not search History. [VID jK1PO0mlar4 5:50]
- The filter text `incident.list` opens the incident list. [VID 5IPB9g8aDjk 1:36]
- `<table>.list` opens in the same frame. `<table>.LIST` opens a new tab. [VID MEzCfNIZSW4 22:19]
- The Workspaces menu hides when the user can open no workspace. With exactly one workspace, the menu label becomes the name of that workspace. [VID _V2jegw6cmU 8:04] Test UIBT-11 saw the filter by route access: a user with fewer roles saw fewer workspaces than `admin`. [TEST]
- When the header is too narrow, menus move behind a three-dot overflow button. [VID rUprX1lhVZY 6:19] The figure in section 11.2 shows that button.
- An administrator cannot change the shipped menus, because ACL rules protect them. [VID svsT5rco43Q 29:13]
- The filter text stays in a menu until the user clears it. [VID rUprX1lhVZY 7:24]
- The All menu has a pencil to edit a module and an icon "Refresh menu items". [VID _V2jegw6cmU 4:02]
- A star on an application adds all its modules as one favorite. A star on a module adds one favorite. [VID 5IPB9g8aDjk 2:24]
- The pencil in Favorites opens "Edit your favorites". The user can drag to reorder, rename, set a colour, set an icon and remove. "Save edits" stores the changes. [VID 5IPB9g8aDjk 2:24]
- For a favorite of an application, the user can change only the name. Icons change for module favorites only. [VID 5IPB9g8aDjk 2:24]
- History shows each item with a relative time. A later release also records pages that open inside workspaces. [VID 5IPB9g8aDjk 7:04] [VID jK1PO0mlar4 9:40]
- The older Agent Workspace opens in a separate browser tab from the Workspaces menu. [VID 5IPB9g8aDjk 9:16]
- Some menus stay empty after a click on some instances. The speaker says that a cleared browser cache helps. [VID LoPLYSLVquM 38:50]

### 11.9.2 `sys_polaris_menu_config` (Unified Navigation Menu)

One row is one header menu. The package is "Polaris Menu Provider". The instance has 5 rows. The navigator module is "Now Experience Framework > Unified Navigation Menus". [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_polaris_menu_config.name` | Name | string (40), mandatory | The menu label | `All` [PDI] |
| `sys_polaris_menu_config.order` | Order | integer, mandatory, default 100000 | Position in the header. A lower value is further left. | `1` [PDI] [VID fnMZc1ETaFk 0:53] |
| `sys_polaris_menu_config.active` | Menu Active | boolean, default `true` | Turns the menu on | `true` [PDI] |
| `sys_polaris_menu_config.type` | Type | choice, read-only, default `snc_external` | `snc_external` (External), `snc_internal` (Internal) or `system` (System) | `system` [PDI] |
| `sys_polaris_menu_config.visible_roles` | Visible Roles | user_roles | Roles that can see the menu | `sn_admin_center.admin` [PDI] |
| `sys_polaris_menu_config.hidden_roles` | Hidden Roles | user_roles | Roles that cannot see the menu | empty on all rows [PDI] |

"Hidden roles takes precedence over visible roles." [VID fnMZc1ETaFk 0:53]

The five rows: [PDI]

| `name` | `order` | `type` | `visible_roles` | Scope | sys_id |
|---|---|---|---|---|---|
| All | 1 | `system` | empty | `global` | `d6e462a5c3533010cbd77096e940dd8c` |
| Favorites | 2 | `system` | empty | `global` | `1b682fe1c3133010cbd77096e940dd18` |
| History | 3 | `system` | empty | `global` | `c51543a5c3133010cbd77096e940dd43` |
| Workspaces | 4 | `system` | empty | `global` | `63242b61c3133010cbd77096e940dd23` |
| Admin | 5 | `snc_internal` | `sn_admin_center.admin` | `sn_admin_center` | `e708a3f75372011010baddeeff7b120a` |

The default `type` is `snc_external`. So a menu that a customer creates gets `snc_external`. Test UIBT-151 confirmed it. [TEST] A Table API insert of "UIBM T151 Menu" with no `type` was stored with `type` = `snc_external`. The item of that menu could not be made by Table API. An insert into `sys_polaris_configurable_menu_item` answered HTTP 403, "ACL Exception Insert Failed due to security constraints". The create ACL script needs the parent menu record: `parent.type == 'snc_external'` with the roles `next_experience_admin` and `admin`, or `maint`. A Table API call has no parent record. [TEST] With no item the menu did not show in the header. The classic form from the related list of the menu was not tried. [UNSURE]

ACL rules on the table: read and create need `next_experience_admin`. Write and delete need `admin`, `maint` or `next_experience_admin`. [PDI]

A menu shows only after it has at least one item. [VID svsT5rco43Q 29:13] Test UIBT-151 fits this: the menu with no item did not show. [TEST]

### 11.9.3 `sys_polaris_configurable_menu_item` (Unified Navigation Configurable Menu Item)

One row is one item in a menu that is not a system menu. The instance has 10 rows. All belong to the Admin menu. The navigator module is "Now Experience Framework > Configurable Menu Items". [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_polaris_configurable_menu_item.menu_id` | Menu | reference to `sys_polaris_menu_config`, mandatory | The menu | `Admin` [PDI] |
| `sys_polaris_configurable_menu_item.type` | Type | choice, default `application` | `application` (Application), `module` (Module), `separator` (Line separator) or `category` (Category) | `module` [PDI] |
| `sys_polaris_configurable_menu_item.module_id` | Module | reference to `sys_app_module` | The module to show, when `type` is `module` | `Admin Home` [PDI] |
| `sys_polaris_configurable_menu_item.application_id` | Application | reference to `sys_app_application` | The application menu to show, when `type` is `application` | empty on all 10 rows [PDI] |
| `sys_polaris_configurable_menu_item.category` | Category | string (40) | A category label | empty on all 10 rows [PDI] |
| `sys_polaris_configurable_menu_item.order` | Order | integer, mandatory, default 100000 | Position in the menu | `100` [PDI] |

The dictionary marks `module_id`, `application_id` and `category` as mandatory. Yet all 10 rows leave `application_id` and `category` empty. So the form must make them mandatory by `type`. Read-only case UIBT-148 found the three UI policies that do it. [PDI] "Hide module for non module type" has the condition `type!=module`. "Hide application for non application type" has `type!=application`. "Hide category for non category types" has `type!=category`. Each one sets its field to not mandatory and not visible, and has `reverse_if_false` = `true`. So each field is mandatory and visible only for its own type. [PDI] The table has no data policy. All 10 rows have `type` = `module`. [PDI]

The 10 rows, all with `type` = `module`: [PDI]

| Module | `order` | Scope of the row |
|---|---|---|
| Admin Home | 100 | `sn_admin_center` |
| AI Admin Hub | 100 | `sn_nowassist_admin` |
| AI Search Admin Home | 150 | `sn_ai_search_admin` |
| Adoption Blueprints | 200 | `sn_admin_center` |
| Application Manager | 250 | `sn_admin_center` |
| Security Center | 300 | `sn_admin_center` |
| Configuration Hub | 300 | `sn_admin_center` |
| Workflow Data Fabric Home | 300 | `sn_wdf_unified_hub` |
| Subscription Management | 300 | `sn_sub_man` |
| Upgrade Console | 600 | `sn_upgrade_mgmt` |

Each store app adds its own item row to the shared Admin menu from its own scope. [PDI]

### 11.9.4 The All menu: `sys_app_application` and `sys_app_module`

The All menu shows the classic application navigator. Its records are `sys_app_application` (application menus) and `sys_app_module` (modules). [PDI]

`sys_app_module` has four fields that link a module to an experience: [PDI]

| Field | Type | What it holds | State on the instance |
|---|---|---|---|
| `sys_app_module.route` | reference to `sys_ux_app_route` | A route to open | empty on the 197 modules that we read |
| `sys_app_module.screen` | reference to `sys_ux_screen` | A screen to open | not checked |
| `sys_app_module.ux_list` | reference to `sys_ux_list` | A workspace list to open | not checked |
| `sys_app_module.karuna_route` | string | A path to a replacement experience | empty on the 197 modules that we read |

The hint of `karuna_route` reads: "Path to this module's Karuna replacement experience, offered alongside the module's own link. Clients that render Karuna experiences use this path; every other client keeps using the link above." [PDI] No source explains the word Karuna. [UNSURE]

The common way to open an experience from the All menu is a module with `link_type` = `DIRECT`. The URL goes in `sys_app_module.query`, which has the label "Arguments". [PDI]

| Module title | `query` (Arguments) | `roles` | `window_name` | Scope |
|---|---|---|---|---|
| UI Builder ➚ | `/now/builder/ui/home` | `admin,ui_builder_admin` | `_blank` | `global` |
| Theme Builder ➚ | `now/theme-builder/home` | `ui_builder_admin` | `_blank` | `sn_theme_builder` |
| Service Operations Workspace | `/now/sow` | `sn_sow.sow_home` | empty | `sn_sow` |
| Asset Workspace | `/now/assetworkspace/home` | not recorded | `Asset Workspace` | not recorded |
| Performance Analyzer | `/now/performance-analyzer` | `admin,maint` | not recorded | not recorded |

A Fluent source must write the roles of a module as names. Test OPS-1 is a native game in a scoped Fluent app (dev435256, UI Builder 30.1.12, SDK path, 2026-12-24). It first gave `roles` of a `Record()` on `sys_app_module` a Role object. The build showed no error. The field then held the text `[object Object]`, and the link did not show in the menu. The role name as text works. `ApplicationMenu()` does take a Role object. [TEST]

A scoped app can add a module to the All menu that links to an experience page. [VID aq5Ww9NPXEc 15:53]

A newer tool edits the All menu in place. Its store app is "Next Experience All Menu Editing" in scope `sn_ne_menu_editor`, version 30.0.1 on the instance. [PDI] It adds a plus button "Create menu" to the All menu. It creates application menus with "Next Experience modules" of the kinds List, New record, Dashboard, Single record, Page and Folder. [VID eDGekDV2WEY 1:34]

The same dialog offers "Classic modules" of these kinds: Line separator, List of records, Script, Map page, URL, Documentation link, Run a report and HTML. [VID eDGekDV2WEY 1:34] A menu has a title, a role and a description. The author orders modules by drag and drop. The editor saves by itself. [VID OJsgx_6z1oU 3:11] Test UIBS-22 clicked the "+" on dev435256. [TEST] It opens a separate experience, "Next Experience All menu editing", at the page `/now/all-menu-editor/create`. The form asks for Title, Roles and Description. **Create** wrote one `sys_app_application` row (`title`, `order` 100, `active` true, `device_type` `browser`, a `category`). The row went into the update set. No module (`sys_app_module`) was added in the test.

The editor of a module has three areas: the menu at the left, the page in the middle and a top bar with module settings. The settings include override roles, the table and the default view. An author can reorder or add classic modules there, but cannot configure them. [VID OJsgx_6z1oU 3:11]

Read-only case UIBT-148 read what the instance holds. [PDI] `sys_app_module` has four experience fields: `route` (reference to `sys_ux_app_route`), `screen` (reference to `sys_ux_screen`), `ux_list` (reference to `sys_ux_list`) and `karuna_route` (string). Only 1 row fills one of them: "UI interactions" (`9454bbbe4fb13210c2c01cf0b1ce0b7d`), with `screen` = "List". [PDI] The scope `sn_ne_menu_editor` owns 250 `sys_metadata` rows and no table. No module made by the editor exists on the instance. So the record data of such a module is still not seen. [UNSURE]

One system property hides application menus from the new navigation:

| Property | Value | Evidence |
|---|---|---|
| `glide.polaris.disabled.menus` | `3bb69c02d73321002ae9602b6e6103b2,5cb5869d876013002ae97e2526cb0b7f,e6c0a6619f311200d5f9b3e2957fcfcb,614fb7a20a0006b962ac04ee694addcb` | [PDI] |

The package of that property is Connect. The four values are not `sys_polaris_menu_config` rows. [PDI] Read-only case UIBT-148 resolved them. Three are `sys_app_application` rows. The fourth is a `sys_app_module` row. [PDI]

| Value | Table | Name |
|---|---|---|
| `3bb69c02d73321002ae9602b6e6103b2` | `sys_app_application` | Connect |
| `5cb5869d876013002ae97e2526cb0b7f` | `sys_app_application` | Live Feed (device type `browser`) |
| `614fb7a20a0006b962ac04ee694addcb` | `sys_app_application` | Live Feed (device type `mobile`) |
| `e6c0a6619f311200d5f9b3e2957fcfcb` | `sys_app_module` | Connect Chat (menu "Self-Service") |

All rows are [PDI]. So the list takes module sys_ids too, not only menus.

### 11.9.5 The Workspaces menu

No table in this family stores the Workspaces menu items. The menu lists experiences by category. [PDI]

Steps to add an experience to the menu: [DOC]

1. Open "Now Experience Framework > Experiences" and open the experience.
2. In the related list "UX Application Category M2Ms", select New.
3. Set "Experience Category" to "Workspace".
4. Fill the fields Application, UX Application and Order.

The field names behind these labels are `experience_category`, `sys_scope`, `page_registry` and `order`. Section 11.8.5 lists them. [PDI]

The change always shows in a new session. In a running session, a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. [UNSURE] In test UIBT-11 time alone did not help within 6 hours, on UI Builder 30.1.12 on dev435256. [TEST] In test UIBT-143 a new row showed after one page reload, about 15 seconds after the insert. [TEST] One video says that the change takes one to three minutes, and that the user must sometimes log in again. [VID OhoLGbbXCEM 0:39]

Test UIBT-11 wrote the `sys_ux_registry_m2m_category` row by Table API for a hand-made experience. [TEST] The row was stored as sent, with `order` = `500`. The Workspaces menu did not list the experience. We reloaded the page 20 and 45 minutes after the insert. The menu still listed the two Fluent test workspaces, which have the same kind of row. The first run did not try a new login.

A recheck on 2026-11-28 ruled the row shape out. [TEST] The row has the same fields as the rows of the two Fluent test workspaces. Only `order` and the scope differ. The menu of the running `admin` session was stale. It still showed the old list 6 hours after the insert. It also lacked "UIBM T50 Workspace" and "UIBM T82 Workspace", which got their rows on the same evening. Fluent `Workspace()` made the row of "UIBM T82 Workspace". So the row shape is not the cause. A new session shows the entry. The impersonated user `uibm.roletest` saw "UIBM T04 One Variant", "UIBM T50 Workspace" and "UIBM T82 Workspace" in the menu. No row was changed. So one `sys_ux_registry_m2m_category` row is enough, and the user sees the entry in a new session. Back as `admin`, the menu was still the old list.

Test UIBT-143 saw another result at about 17:00 Denver time on the same day. [TEST] Two new rows each showed in the menu of the running `admin` session after one page reload. The menu then also listed the three test workspaces that were missing before. No cache flush and no new login was needed. Why the menu was stale before is not known. A newer `admin` session or a cache reset by the upgrade tests of that afternoon are possible causes. [UNSURE]

The menu also filters by route access. [TEST] `uibm.roletest` did not see Asset Workspace, CMDB Workspace, Request App Workspace and Service Operations Workspace. `admin` sees them. A cache flush as a way to refresh a running session is not tested. [UNSURE]

To sort the menu, create the system property `glide.ui.next_experience.workspace_sorting` with the value `Order`. Then set Order on each row at `sys_ux_registry_m2m_category_list.do`. The lowest value shows first. [DOC] The property does not exist on the instance. [PDI]

One product hides its workspace with its own property. `promin.workspace.hide_from_navigation` = `false` has the description "Hide Process Mining Workspace in Unified Navigation (doesn't apply to Process Mining Analysts)". [PDI]

### 11.9.6 `sys_polaris_utility_menu_config` (Utility Menu Configuration)

One row is one utility item at the right side of the header. All 6 rows are in scope `global`, package "Polaris Menu Provider". [PDI]

The table is in use when `glide.polaris.utility_menu.config.enabled` is `true`. The property description reads: "Enable table-based utility menu configuration. When enabled, utility menus are configured via sys_polaris_utility_menu_config table. When disabled, menus use default hardcoded configuration." The value on the instance is `true`. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_polaris_utility_menu_config.id` | ID | string (40), mandatory | The item key | `help-button` [PDI] |
| `sys_polaris_utility_menu_config.label` | Label | translated_text (40), mandatory | The item label | `Help Button` [PDI] |
| `sys_polaris_utility_menu_config.type` | Type | choice, mandatory | `oob` (OOB (Out-of-Box)) or `custom` (Custom) | `oob` [PDI] |
| `sys_polaris_utility_menu_config.order` | Order | integer, default 1 | Position | `150` [PDI] |
| `sys_polaris_utility_menu_config.active` | Active | boolean, default `false` | Turns the item on | `true` [PDI] |
| `sys_polaris_utility_menu_config.icon` | Icon | string (40) | An icon name | empty on all rows [PDI] |
| `sys_polaris_utility_menu_config.uri` | URL | url | A link target | empty on all rows [PDI] |
| `sys_polaris_utility_menu_config.condition` | Condition | string (4000) | A condition | empty on all rows [PDI] |
| `sys_polaris_utility_menu_config.custom_element_name` | Custom Element Name | string | The tag name of a custom element | empty on all rows [PDI] |
| `sys_polaris_utility_menu_config.lit_widget` | LIT Widget | reference to `sys_ux_widget` | A widget to render | empty on all rows [PDI] |
| `sys_polaris_utility_menu_config.render_before_open` | Render Before Open | boolean, default `false` | Renders the content before the user opens it | `false` [PDI] |
| `sys_polaris_utility_menu_config.window_manager` | Use Window Manager | boolean, default `false` | Opens the content through the window manager | `false` [PDI] |

The six rows, all `type` = `oob` and `active` = `true`: [PDI]

| `id` | `label` | `order` |
|---|---|---|
| `concourse-pickers` | Concourse Pickers | 110 |
| `now-assist-button` | Now Assist Button | 120 |
| `chat-button` | Chat Button | 130 |
| `usage-analytics-button` | Usage Analytics Button | 140 |
| `help-button` | Help Button | 150 |
| `experience-notifications` | Experience Notifications | 170 |

The fields `uri`, `icon`, `custom_element_name` and `lit_widget` suggest that a `custom` row can add an own utility item. No such row exists on the instance. Test UIBT-151 inserted one: `id` "uibm-t151-util", `type` `custom`, `order` 105, `active` true, `icon` "star-outline", `uri` "/stats.do". The insert worked (201). After a reload the header showed the same utility icons as before. The custom item did not show. [TEST] `custom_element_name` and `lit_widget` were not tried. So how a `custom` row works is still open. [UNSURE]

The table-level ACL rules of this table have no role row. [PDI]

### 11.9.7 Instance tools

One release added an "instance tools" bar. It shows the application scope picker, the update set picker and more pickers under the header. The videos name pickers for the domain, the encryption context and the language. [VID GfCCcR7gVoI 11:25] [VID eB1Kr7kp1_4 5:09]

A video dictates the property name as `glide.ui.next_experience.instance_tools_disabled`, type string, value `false`. An administrator must create the property by hand. The user must then do a hard refresh of the browser. [VID GfCCcR7gVoI 11:25]

With the bar on, the globe icon becomes the Instance Tools button. The bar stays open or closed as the user left it. [VID eB1Kr7kp1_4 5:09] One speaker advises to keep the bar off in production. [VID tIzhbxppOFU 3:45]

The property is not on the instance, and the figure in section 11.2 shows the scope and update set text in the header. No written source confirms the exact property name. [UNSURE]

The text of `glide.product.description` shows in that area. [VID GfCCcR7gVoI 34:20] The value on the instance is `Service Management`. [PDI]

### 11.9.8 Favorites: `sys_ui_bookmark` and `sys_ui_bookmark_group`

`sys_ui_bookmark` stores favorites. It has the label "Bookmark" and no parent table. So it is not an application file. Its package is "UI11 - Navpage layout with multiple panes (DEPRECATED)". [PDI]

| Field | What it holds | Example |
|---|---|---|
| `sys_ui_bookmark.title` | The favorite label | `Home` [PDI] |
| `sys_ui_bookmark.url` | The target URL | `home.do` [PDI] |
| `sys_ui_bookmark.user` | The owner. Hint: "Null users indicates this is a system default". | System Administrator [PDI] |
| `sys_ui_bookmark.group` | Reference to `sys_ui_bookmark_group` | empty [PDI] |
| `sys_ui_bookmark.module` | Reference to `sys_app_module` | empty [PDI] |
| `sys_ui_bookmark.ui_type` | Choice: `all` (All) or `polaris` (Polaris) | not recorded |
| `sys_ui_bookmark.pinned` | Boolean, default `true`. Hint: "Creates a button on the edge". | not recorded |
| `sys_ui_bookmark.order` | Position | `0`, `1` [PDI] |
| `sys_ui_bookmark.icon` | Icon name, default `icon-view color-green` | `home` [PDI] |
| `sys_ui_bookmark.color` | Colour name, default `normal` | `green` [PDI] |
| `sys_ui_bookmark.open_in_form`, `flyout`, `flyout_width`, `flyout_sizing`, `auto_add`, `separator`, `uncancelable`, `window_name`, `image` | Older navigator options. `flyout_sizing` has the choices `auto` and `body`. | not recorded |

The instance has 2 rows: a system default "Home" with no user, and "Home" for System Administrator. [PDI]

`sys_ui_bookmark_group` stores favorite groups. Its fields are `title`, `order`, `application` (reference to `sys_app_application`), `parent_group` (reference to the same table), `user` and `color`. It has 0 rows on the instance. Its package is "Navigator API". [PDI]

Favorite groups came one release after custom menus. A user creates a group in "Edit favorites" with a name and a colour. [VID jK1PO0mlar4 4:50]

The user preference `glide.ui.nav.auto_favorite` has the system default `true`. Its description reads: "Indicates if a favorite should be created every time a link in the navigator is clicked". [PDI]

### 11.9.9 History: `sys_ui_navigator_history`

`sys_ui_navigator_history` stores the History menu. Its fields are `title`, `url`, `description`, `user` and `ui_type`. The only choice of `ui_type` is `polaris`. The instance has 96 rows. It had 101 rows one day later, so the count grows with use. The table has no parent table. The package is "Navigator API". [PDI]

Two properties control recording: [PDI]

| Property | Value on the instance | Description on the record |
|---|---|---|
| `glide.ui.polaris.history.recording` | `ALL` | "Choose how history is recorded for experiences. This does not include the classic UI. \"NONE\" will not record history and \"ENTRY\" will make a history item every time you enter an experience" |
| `glide.ui.polaris.history.url.param_blocklist` | `[]` | "URL Parameters excluded from similar URL checks..." |

The official documents give the default of the second property as `["tinyId"]`. The instance has `[]`. The sources disagree. [DOC] [PDI]

A video names `glide.ui.nav.history_length` as the property for the number of History entries, with the default 30. [VID 5IPB9g8aDjk 8:04] The instance has the row: type `integer`, value `30`, description "Initial number of records pulled for condensed history." [PDI] One other video says "30 days". [VID rUprX1lhVZY 8:20] The description on the record supports a number of entries, not a number of days.

History does not record pages that open in a new browser tab. It does not record UI pages. [VID _V2jegw6cmU 7:16]

### 11.9.10 `polaris_app_shell_app_counts`

This table has the label "App Status Counts" and no parent table. Its scope is `polaris_app_shell`. Its fields are `status` (choices `ready_to_install`, `ready_to_update`) and `status_count`. It has 2 rows: "Ready to update" 175 and "Ready to install" 2372. [PDI] The table probably feeds a count in the shell. [UNSURE]

## 11.10 System properties

A system property is a `sys_properties` row. This section lists every Next Experience property that our sources name. All rows are in scope `global` unless the table says otherwise.

### 11.10.1 Properties found on the instance

| `sys_properties.name` | Value | Type | Package | Meaning (record description in quotes) |
|---|---|---|---|---|
| `glide.ui.polaris.experience` | `true` | boolean | Unified Navigation Admin Configuration | "Enables Unified Navigation experience on platform" [PDI] |
| `glide.ui.polaris.menus` | `true` | boolean | same | "Toggle the Unified Navigation menus in the header." [PDI] |
| `glide.ui.polaris.global_search` | `true` | boolean | same | "Toggle the Unified Navigation search functionality in the header." [PDI] |
| `glide.ui.polaris.dark_themes_enabled` | `true` | boolean | same | "Show dark theme variants in the Unified Navigation theme preferences." [PDI] |
| `glide.ui.polaris.history.recording` | `ALL` | string | same | See section 11.9.9 [PDI] |
| `glide.ui.polaris.history.url.param_blocklist` | `[]` | string | same | See section 11.9.9 [PDI] |
| `glide.ui.polaris.nav_filter_accuracy_score` | `75` | integer | same | Sets how strict the menu filter is. "A value of 100 will make the filtering default to a non-fuzzy, \"includes\" search." [PDI] |
| `glide.ui.polaris.login.show_illustrations` | `true` | string | same | "Enables display of illustrative graphics on the stylized login page." [PDI] |
| `glide.ui.polaris.list_style.enable_highlighted_value_style` | `true` | boolean | same | "Enable highlighted value style on list cells. Only applicable when Unified Navigation is enabled." [PDI] |
| `glide.ui.polaris.style.hide_empty_list_image` | `false` | boolean | same | "Hides the image on an empty list in Classic Environment." [PDI] |
| `glide.ui.polaris.style.list_sticky_group_header` | `true` | boolean | same | "This feature will make the group headers sticky." [PDI] |
| `glide.ui.polaris.style.list_v3` | `true` | boolean | same | "This uses the new Polaris stylesheet for List v3." [PDI] |
| `glide.ui.polaris.ais_ready` | `false` | boolean | scope `sn_aisearch_global` | Switches the header search input to AI Search when indexing is complete [PDI] |
| `glide.ui.polaris.core.notification_preference.enabled` | `false` | boolean | Notification Preference User Interface | Enables the newer preferences page for notifications [PDI] |
| `glide.polaris.utility_menu.config.enabled` | `true` | boolean | Polaris Menu Provider | See section 11.9.6 [PDI] |
| `glide.polaris.disabled.menus` | 4 sys_ids | string | Connect | No description. See section 11.9.4 [PDI] |
| `glide.polaris.follow.table_denylist` | `vtb_board` | string | Unified Navigation Admin Configuration | No description [PDI] |
| `glide.next_experience.user_selected_landing_page_enabled` | `true` | string | same | No description [PDI] |
| `glide.ui.next_experience.navigate_without_reload_supported` | `true` | boolean | same | No description [PDI] |
| `glide.ui.next_experience.disable_batch_api_list` | empty | string | same | No description [PDI] |
| `glide.ui.next_experience.seismic_developer_tool_user_pref_enabled` | `true` | boolean | same | No description [PDI] |
| `glide.ui.next_experience.seismic_developer_tool_chrome_webstore_url` | `https://chromewebstore.google.com/detail/next-experience-developer/ilkodijinjhpdnnfpccijledlapkfmhc?hl=en&authuser=0` | string | same | No description [PDI] |
| `glide.ui.concourse.onmessage_enforce_same_origin` | `true` | boolean | System (glidesoft) | "Enforce origin check before propagating messages (sent via window.postMessage) in the UI." [PDI] |
| `glide.ui.concourse.onmessage_enforce_same_origin_whitelist` | empty | string | System (glidesoft) | "List of trusted origins..." [PDI] |
| `glide.sp.polaris.theme.portal_id` | `f548bd34845a1110f87767389929c667` | string | Service Portal - Core | "Service Portal Polaris Light Theme sys_id" [PDI] |
| `glide.sp.polaris.theme.allowed.portals` | 4 sys_ids | string | Service Portal - Core | Lists the portals that may use the Polaris light theme [PDI] |
| `next_experience.dashboard.tab.timeout` | `20` | integer | Glide PAR Seismic Dashboards | Minutes after which a dashboard tab refreshes when the user switches to it [PDI] |
| `glide.ui.nav.history_length` | `30` | integer | not read | "Initial number of records pulled for condensed history." [PDI] |
| `glide.login.home` | `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac` | string | not read | The home page after login. `ignore_cache` = false. See section 11.7.1 [PDI] [TEST] |
| `glide.banner.image.url` | empty | string | not read | "URL used when clicking the banner image" [PDI] |
| `glide.banner.image.url_target` | `gsft_main` | string | not read | "Target frame used when clicking the banner image (\"gsft_main\" for the main frame, \"_top\" to replace the current browser window, \"_blank\" for a new window/tab)" [PDI] |
| `glide.banner.image.title` | `ServiceNow Home Page` | string | not read | "Banner mouse-over text." [PDI] |
| `glide.product.description` | `Service Management` | string | not read | No description read. See section 11.9.7 [PDI] |
| `glide.product.image.light` | `now-next-experience-logo.svg` | uploaded_image | UI16 | Description: "Banner image for UI16". The header logo reads it only as the fallback after the company record (section 11.15). [PDI] UIBT-148 |

Related properties of the UX Framework that touch the shell: [PDI]

| `sys_properties.name` | Value | Meaning |
|---|---|---|
| `glide.uxf.framebuster_enabled_paths` | `/now/nav/ui,/now/demo/baseaw,/now/app-manager` | "Enable frame buster by adding the workspace base paths as comma separated." |
| `glide.uxf.nxui_engine_version` | `18` | "Now Experience User Interface (NXUI) engine version" |
| `glide.ux.response_headers_whitelist` | `Content-Security-Policy, X-Frame-Options, Access-Control-Allow-Origin` | No description |
| `glide.ux.banner_announcement.realtime` | `true` | Turns on real-time updates of banner announcements |
| `glide.ux.banner_announcement.metrics` | `false` | Logs performance of the banner announcement API to `syslog` |
| `glide.uxf.lib.sn_workspace_kbs_suggestions` | `on` | "Provide keyboard shortcut error message and suggestions when remapping fails. Empty value means ON." |
| `sn_now_analytics.restricted.uxfweb` | empty | A comma list of experience sys_ids to exclude from usage tracking. The description gives `a84adaf4c700201072b211d4d8c260b7` as an example. |
| `promin.workspace.hide_from_navigation` | `false` | See section 11.9.5 |

Chapter 16 lists the other `glide.uxf.*` and `glide.ux.*` properties.

No property on the instance has a name that contains `sn_ux` or `ui_builder`. [PDI]

### 11.10.2 Properties from the official documents

The official property page lists these properties. The last column says whether the instance has the row. [DOC] [PDI]

| Property | Default in the documents | Meaning in the documents | On the instance |
|---|---|---|---|
| `glide.ui.polaris.experience` | `true` | The main switch. It "takes precedence over all other Next Experience properties and user preferences". | yes, `true` |
| `glide.ui.next_experience.opt_out` | `false` | Stops the automatic turn-on at upgrade | no row |
| `glide.ui.polaris.on_off_user_pref_enabled` | `true` | Shows a user toggle. The toggle sets the user preference `glide.ui.polaris.use`. | no row |
| `glide.ui.polarisberg` | `true` | "Disables the Core UI styles for lists and forms in the Next Experience." | no row |
| `glide.ui.polaris.dark_themes_enabled` | `true` | Dark theming | yes, `true` |
| `glide.ui.polaris.core_ui_exclude_dark_mode` | `true` | No dark theme in the classic environment | no row |
| `glide.ui.polaris.global_search` | `true` | Header search | yes, `true` |
| `glide.ui.polaris.menus` | `true` | Header menus | yes, `true` |
| `glide.ui.polaris.history.url.param_blocklist` | `["tinyId"]` | History de-duplication | yes, `[]` |
| `glide.ui.polaris.list_style.enable_highlighted_value_style` | `true` | A highlight in place of a dot | yes, `true` |
| `glide.ui.polaris.style.hide_empty_list_image` | `true` | Core UI only | yes, `false` |
| `glide.ui.polaris.login.show_illustrations` | `true` | Login graphics | yes, `true` |
| `glide.ui.polaris.login.style.background` | empty | Login page colour as RGB values | no row |
| `glide.ui.polaris.login.style.background_gradient_begin` | empty | Login page colour as RGB values | no row |
| `glide.ui.polaris.login.style.background_gradient_end` | empty | Login page colour as RGB values | no row |
| `glide.ui.polaris.login.style.mountain_primary` | empty | Login page colour as RGB values | no row |
| `glide.ui.polaris.login.style.mountain_secondary` | empty | Login page colour as RGB values | no row |
| `overview_help.visited.navui` | `true` | The onboarding pop-up | no `sys_properties` row; a `sys_user_preference` row exists. See section 11.11 |
| `glide.ui.polaris.nav_filter_accuracy_score` | `75` | Menu filter match threshold | yes, `75` |
| `glide.ui.next_experience.workspace_sorting` | none (create it) | Value `Order` sorts the Workspaces menu | no row |
| `glide.ui.polaris.theme.custom` | none | sys_id of a `sys_ux_theme`. See section 11.13. | no row |
| `glide.ui.polaris.theme_builder.override_logo` | none | The logo property of Theme Builder | no row |

A property with "no row" still works through its built-in default, when the platform has one. So a transpiler must create the row before it sets the value. Share authors say the same about `glide.ui.polaris.theme.custom`: "You may need to create the property". [SHARE]

The documents give `true` as the default of `glide.ui.polaris.style.hide_empty_list_image`. The instance row has `false`. The sources disagree. [DOC] [PDI]

### 11.10.3 Properties named only in videos

The last column says whether the instance has a row with that name. [PDI]

| Property as heard | What the video says | Evidence | On the instance |
|---|---|---|---|
| `glide.ui.nav.history_length` | Number of History entries, default 30 | [VID 5IPB9g8aDjk 8:04] | yes, `30` |
| `glide.login.home` | Home page path after login | [VID 5fvAfQ3E8dg 33:58] | yes |
| `glide.banner.image.url` | Target of the logo click. The speaker is not sure of the name. | [VID 5fvAfQ3E8dg 46:05] | yes, empty |
| `glide.ui.next_experience.instance_tools_disabled` | Value `false` shows the instance tools bar. The name is not certain. | [VID GfCCcR7gVoI 11:25] [UNSURE] | no row |
| `glide.product.description` | Text that shows in the instance tools area | [VID GfCCcR7gVoI 34:20] | yes |
| `glide.ui.journal.use_html` | Value `true` turns on rich text in work notes and comments | [VID CwGXfXsxQdU 0:32] | not checked |

The videos describe three more properties, but we could not read their names. One turns on the dark theme on classic lists and forms. [VID enjB3abGMjs 49:25] One turns on guided tours under Next Experience. [VID K9jJ3SybEoA 29:00] One turns Next Experience off after an upgrade. [VID GfCCcR7gVoI 8:15] [UNSURE]

## 11.11 User preferences

A user preference is a `sys_user_preference` row. The fields are: [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_user_preference.name` | string (100) | The preference name |
| `sys_user_preference.value` | string (65000) | The value |
| `sys_user_preference.type` | choice | `string`, `integer`, `boolean` or `reference` |
| `sys_user_preference.system` | boolean | `true` marks the default for all users |
| `sys_user_preference.user` | reference to `sys_user` | The owner. Empty on a system default row. |
| `sys_user_preference.description` | string | A description |

System default rows on the instance (`system` = `true`, `user` empty): [PDI]

| `name` | `value` | Description on the record |
|---|---|---|
| `glide.ui.polaris.use` | `true` | "Enable the polaris experience for all users by default" |
| `glide.ui.polaris.landing_page_header_collapsed` | `false` | none |
| `glide.css.theme` | empty | none (classic theme) |
| `glide.css.theme.ui16` | `system` | none (UI16 theme selector) |
| `use.concourse` | `true` | none |
| `glide.ui.accessibility` | `false` | "Enables universal access, which increases accessibility when using a screen reader or keyboard" |
| `glide.ui.accessibility.accessible.dateFormat` | `false` | "Displays the format next to the date and time field labels." |
| `glide.ui.accessibility.accessible.tooltips` | `false` | "Displays a help icon next to fields that have hints." |
| `glide.ui.accessibility.focus_first_field` | `true` | "When enabled, sets focus to first input field on the page" |
| `glide.ui.accessibility.slushbucket.record_preview_tooltips` | `true` | none |
| `glide.ui.accessibility.voice_input.nava` | `true` | "Default value for enabling voice input for Now Assist in Virtual Agent" |
| `glide.ui.report.accessibility.screen_reader_table` | `false` | "Enable screen readers to read charts and graphs" |
| `glide.ui.concourse_picker.max_recent_items` | `5` | "Maximum number of recently selected items to show in the Concourse Picker" |
| `glide.ui.nav.auto_favorite` | `true` | "Indicates if a favorite should be created every time a link in the navigator is clicked" |
| `glide.ui.menu.main.pinned.id` | `null` | "Main Menu Pinned ID" |
| `glide.ui.menu.contextual.pinned.id` | `null` | "Contextual Menu Pinned ID" |
| `glide.ui.menu.superFilter.enabled` | `true` | "Show results from other menus when filtering menu items" |
| `glide.ui.keyboard.shortcuts.navigator_filter.key_combo` | `ctrl+alt+f` | none |
| `glide.ui.keyboard.shortcuts.navigator_filter.enabled` | `true` | none |
| `glide.ui.keyboard.shortcuts.navigator_toggle.key_combo` | `ctrl+alt+c` | none |
| `glide.ui.keyboard.shortcuts.navigator_toggle.enabled` | `true` | none |

Rows for one user on the instance (System Administrator): `workspace.showAgentAssist` = `true`, `workspace.showRibbon` = `true`, `workspace.wrapListText` = `false`, `menu.08771d0cc0a8016401f604303b94b999.expanded` = `true`. [PDI]

Rows for the onboarding pop-up on the instance: [PDI]

| `name` | `value` | `system` | `user` |
|---|---|---|---|
| `overview_help.visited.navui` | `true` | `false` | System Administrator |
| `overview_help.visited.NextExperience` | `false` | `true` | empty |
| `overview_help.visited.ui16` | `true` | `true` | empty |
| `overview_help.visited.ui15` | `true` | `true` | empty |
| `overview_help.visited.helsinki` | `true` | `true` | empty |

Theme preferences from the other sources:

| `name` | Value | Evidence |
|---|---|---|
| `glide.ui.polaris.theme` | The user's chosen theme, a `sys_ux_theme.sys_id` | [DOC] [TEST] UIBT-61 |
| `glide.ui.polaris.theme.variant` | The sys_id of the chosen variant, a `sys_ux_style` row. Empty for the default variant. | [DOC] [SHARE] [TEST] UIBT-60 |

Before the tests the instance had no row with either name. A query for names that contain `theme.variant` or `.theme.` returned only `glide.css.theme.ui16`. [PDI] The cause was that no user had picked a theme. On 2026-11-28 `admin` again had 0 theme preference rows (read-only case UIBT-148). [PDI] Tests UIBT-60 and UIBT-61 showed it: the Preferences dialog wrote both rows for `admin` on the first choice, and the Table API read them. [TEST] The test deleted the rows again. A running session does not read such a row when the Table API writes it (section 11.13.11). [TEST]

The Preferences dialog opens from the user menu. Its tabs are Display, Theme, Accessibility, Notifications and Debugging. [VID 5IPB9g8aDjk 19:22] A later release adds language and region. [VID _l_HTDZ9Hc0 8:07]

| Tab | Settings that the videos show | Evidence |
|---|---|---|
| Display | Tabs for form sections and related lists, wrap list rows, compact spacing, help text on forms, navigation at the top of a new window, date format, time format, time zone, loading of related lists | [VID 5IPB9g8aDjk 20:09] |
| Theme | The published themes and their variants, for example Default and Dark | [VID 5IPB9g8aDjk 27:25] |
| Accessibility | Date format on date fields, chart patterns, keyboard shortcuts, data table for charts, reduce motion, extended keyboard navigation in the classic UI, voice input for Now Assist | [VID 5IPB9g8aDjk 28:12] [VID _-SpcwCjVpU 10:07] |
| Notifications | Notification settings, with sections Workspace and Core UI | [VID 5IPB9g8aDjk 16:29] |
| Debugging | Script Debugger, ATF page inspector | [VID 5IPB9g8aDjk 29:49] |

Test UIBS-22 mapped the Display tab and the start page to preference names. [TEST] It ran as `admin` on UI Builder 30.1.12 and read the newest `sys_user_preference` rows after each click. Each write is a delete and an insert.

| Setting in Preferences | `sys_user_preference.name` | Value |
|---|---|---|
| Display: Organize form sections and related lists into tabs in classic forms | `tabbed.forms` | `true` or `false` |
| Display: Put line breaks in lists | `table.wrap` | `true` or `false` |
| Display: Show help tips on forms | `glide.ui.accessibility.accessible.tooltips` | `true` or `false` |
| Display: Show ability to quick edit favorites | `glide.ui.favorites.quick_edit_enabled` | `true` or `false` |
| Display: Use compact spacing mode | `glide.ui.compact` and `glide.ui.polaris.theme.infodensity` | `true` or `false`; `compact` or `default` |
| Display: Always show top navigation | `glide.ui.polaris.ui16_tabs_inside_polaris` | `true` or `false` |
| Display: Show results from other menus when filtering menu items | `glide.ui.menu.superFilter.enabled` | `true` or `false` |
| User Experience > Current start page: Use the page I'm on now | `my_home_navigation_page`, `glide.next_experience.continue_landing_page`, `glide.next_experience.homepage_title` | the path, for example `/now/uibm-t50/list`; `false`; the page title |
| … Use Dashboards | the same 3 names | `my_home_navigation_page` = `$pa_dashboard.do` |
| … Continue where I last left off | the same 3 names | `glide.next_experience.continue_landing_page` = `true`; `my_home_navigation_page` = the current page |
| … Use the default | the same 3 names | `my_home_navigation_page` empty; `continue_landing_page` = `false` |

Test UIBT-151 showed that `my_home_navigation_page` wins over `glide.login.home` at the next login. [TEST] A row that `admin` wrote for the user worked too (section 11.7.1).

Date format, time format and time zone are not on the Display page of this release. They are under Language & Region. Not mapped: Accessibility, Notifications, Debugging, Language & Region and the list "Load related lists in classic forms". [UNSURE] Batch H covers the Theme tab.

**A server write does not reach a session that is signed in.** [TEST] Test OPS-1 wrote `sys_user_preference` by `GlideRecord` and by `gs.getUser().savePreference` in a background script. The open session did not read the new value, because it serves its own copy. Only a save from that session changed what the page read. This agrees with the Table API result of test UIBT-61. So change a preference from the page of the user, or let the user log in again before you check it.

**Workspace tabs are kept in the browser.** [TEST] A drag of a workspace tab to another place writes no server record. The tabs and their order are in the browser `localStorage`, one key for each experience: `__nxui__unified_cache__CANVAS_SESSION_TABS_LOCAL_STORAGE__ux-runtime__canvasSessionTabsData_<sys_ux_page_registry sys_id>`. The value has the keys `nextTabId`, `userId`, `experienceId`, `tabConfig`, `language`, `root` and `tab_<n>`. So another browser does not get the tabs. Chapter 9, sections 9.5.9 and 9.6.3, has the list preferences and the Personalize form preference.

**The local storage of the browser can be full.** [TEST] The shell keeps old copies of its menus in the same storage, under the key `headerMenuItems`. In the test browser of OPS-1 this one key held 35 copies and 4.1 MB. The browser allows 5 MB for one site. Charts then stay empty, because they also write to this storage. The Workspaces menu can stay old too (chapter 9, section 9.11). Chapter 16, section 16.11.6, has the signs and the fix.

## 11.12 Turning Next Experience on or off

Three switches decide whether a user sees Next Experience.

| Level | Record | Effect | Evidence |
|---|---|---|---|
| Instance | `sys_properties` `glide.ui.polaris.experience` | `true` gives Next Experience. `false` gives UI16. | [PDI] [DOC] [VID ggdArv3rN7s 0:48] |
| All users | `sys_user_preference` `glide.ui.polaris.use` with `system` = `true` and empty `user` | The default for every user | [PDI] [VID 71WSWbL7618 0:00] |
| One user | `sys_user_preference` `glide.ui.polaris.use` with `user` set and `system` = `false` | Overrides the default for that user | [SHARE] [VID HJHe5aQ6bAY 1:35] |

The instance property wins over all other Next Experience properties and user preferences. [DOC]

Facts about the instance switch:

- New instances have the property on. [VID svsT5rco43Q 17:03]
- On the first release, an upgrade left it off. [VID HJHe5aQ6bAY 1:35] A later release turns it on at upgrade for all customers. [VID GfCCcR7gVoI 7:50]
- `glide.ui.next_experience.opt_out` stops the automatic turn-on at upgrade. [DOC]
- The property is in Global scope. An author must switch the application picker to Global to change it. [VID GVEfTat6JVc 0:00]
- After a change, reload the page or log out and log in. [VID _l_HTDZ9Hc0 2:27]
- No workspace is needed. Service Portal is not affected. [VID svsT5rco43Q 17:03]

Facts about the user toggle:

- `glide.ui.polaris.on_off_user_pref_enabled` = `true` shows a toggle "Turn off Next Experience" in Preferences. [DOC] [VID bmiroJ_4WUo 0:11]
- Videos say that the property does not exist by default and that the author must create it. [VID HJHe5aQ6bAY 1:35] The documents give its default as `true`. The sources disagree. The instance has no row. [DOC] [PDI]
- The toggle writes the user preference `glide.ui.polaris.use` for that user. [DOC]
- A user returns from UI16 through the UI16 settings gear and "Turn on Next Experience". [VID GVEfTat6JVc 1:37]

The Share project "Rollout Next Experience" shows the exact row for one user. Its script include `x_snc_enable_ne.PrefMgmtUtil` writes: [SHARE]

```js
prefs.newRecord();
prefs.setValue("name", "glide.ui.polaris.use");
prefs.setValue("user", userId);
prefs.setValue("value", prefValue.toString());
prefs.system = "false";
prefs.description = "Enable Next Experience for user";
prefs.insert();
```

| Field | Value written | Evidence |
|---|---|---|
| `sys_user_preference.name` | `glide.ui.polaris.use` | [SHARE] |
| `sys_user_preference.user` | The sys_id of the `sys_user` row | [SHARE] |
| `sys_user_preference.value` | `"true"` or `"false"` | [SHARE] |
| `sys_user_preference.system` | `false` | [SHARE] |

The project sets no system property and grants no role. It reads users from `sys_user_has_role` or `sys_user_grmember` to do a bulk change. Its notification tells the user to log out and log in again. [SHARE]

So a pilot for one group is a set of per-user preference rows. [SHARE] [VID 71WSWbL7618 0:00]

Work to do before the switch: remove UI scripts that change the UI16 header or the application navigator, and remove direct changes of the page DOM. The store app "Next Experience Readiness Checker" reports unsupported features. [VID svsT5rco43Q 16:13]

## 11.13 Theming

### 11.13.1 The model in short

A theme is a `sys_ux_theme` row. A style is a `sys_ux_style` row that holds one JSON document of theme hooks. The table `m2m_theme_style` joins styles to a theme. [PDI] [DOC]

A style has a type. A `core` style always applies. A `variant` style is a choice that the user picks in Preferences, such as Dark. [DOC] [VID MEzCfNIZSW4 7:36]

Three tables apply a theme:

| Target | Table or record | Evidence |
|---|---|---|
| A parent app, such as the Unified Navigation shell | `sys_ux_app.theme` (base theme) and `m2m_app_theme` (published themes) | [PDI] [DOC] |
| The Unified Navigation shell, older way | `sys_properties` `glide.ui.polaris.theme.custom`. It did nothing on dev435256, where `m2m_app_theme` has rows (test UIBT-61). | [DOC] [SHARE] [TEST] UIBT-61 |
| One experience | `m2m_app_config_theme` | [PDI] [SHARE] |

![Theme records and their references.](../diagrams/ch11-theme-records.svg)

Most of the visual style of a component comes from the theme, not from UI Builder. [VID QjHOqdHRybk 42:57]

Two generations of themes exist on the instance. Older themes put every hook in the inline field `sys_ux_theme.theme` and have no styles. Examples are "Default" and "Builder Theme (Deprecated)". Newer themes leave `theme` empty and attach `sys_ux_style` rows. Examples are Polaris, Coral and Sand. The theme "Vega" uses both. [PDI]

### 11.13.2 Theme hooks

A theme hook has three spellings for the same token: [GH]

| Spelling | Example |
|---|---|
| ID | `now-color--primary-1` |
| CSS custom property | `--now-color--primary-1` |
| SCSS variable | `$now-color--primary-1` |

Theme JSON uses the CSS custom property spelling as the key. [GH] [PDI]

The name grammar is: [GH]

```
--now-<namespace>[_<subnamespace>]--<variant>--<css-property>[--<state modifier>]
```

An underscore separates a sub-element. Two hyphens separate the variant, the CSS property and the state. [GH]

| Example hook | Reading |
|---|---|
| `--now-color--neutral-0` | The lightest neutral colour |
| `--now-color_brand--primary` | The primary brand colour |
| `--now-color_chrome--brand-5` | Step 5 of the header colour scale |
| `--now-button--primary--background-color` | Background of a primary button |
| `--now-alert--critical--color--hover` | Text colour of a critical alert on hover |
| `--now-unified-nav_header--background-color` | Background of the Unified Navigation header |
| `--now-datavis_color--qualitative-28` | Colour 28 of the chart palette |

The theme-tools repository stores one definition per hook in the file `data/hooks.json`. The definition splits the name into its grammar parts. A real definition: [GH]

```json
{
 "id": "now-accordion--font-style",
 "customProperty": "--now-accordion--font-style",
 "scssVariable": "$now-accordion--font-style",
 "fallbacks": ["now-view-control--font-style"],
 "defaultValue": "normal",
 "location": {"package": "@servicenow/now-accordion", "path": "src/_theme.scss"},
 "namespace": "accordion", "subnamespace": [], "variant": [],
 "cssProperty": ["font-style"], "modifier": [],
 "path": "accordion.fontStyle",
 "schema": "font-style",
 "usage": "component"
}
```

| Key | What it holds | Evidence |
|---|---|---|
| `id` | The hook ID | [GH] |
| `customProperty` | The CSS custom property. `null` means that a theme cannot set the hook. | [GH] |
| `scssVariable` | The SCSS variable | [GH] |
| `fallbacks` | The hooks that give the value when this hook is not set | [GH] |
| `defaultValue` | The built-in value | [GH] |
| `location` | The npm package and the file that define the hook | [GH] |
| `namespace` | The component or group, here `accordion` | [GH] |
| `subnamespace` | The sub-element after the underscore, as a list | [GH] |
| `variant` | The variant part, as a list | [GH] |
| `cssProperty` | The CSS property part, as a list | [GH] |
| `modifier` | The state part, such as `hover`, as a list | [GH] |
| `schema` | The value kind. The table below lists the kinds. | [GH] |
| `usage` | The level of the hook: `component`, `category` or a `system` kind | [GH] |

The instance table `sys_ux_theme_property` has the same ideas under other names. `custom_property` matches `customProperty`. `variable` matches `scssVariable`. `inherits` matches `fallbacks`. [PDI] [GH] Section 11.13.9 covers that table.

One release of the component packages, version `19.4.1`, renamed 875 hooks to this grammar. Hooks from older themes can use the old names. [GH]

| Old ID | New ID |
|---|---|
| `now-color--brand-1` | `now-color_brand--primary` |
| `now-color--chrome-5` | `now-color_chrome--brand-5` |
| `now-accordion-divider--width` | `now-accordion_divider--width` |
| `now-accordion--disabled--color` | `now-accordion--color--disabled` |

The newest release that the repository tracks is package version `21.9.2`. It has 1973 hooks. The repository does not map package versions to release family names. [GH]

| `usage` | Hooks | | `schema` | Hooks |
|---|---|---|---|---|
| `component` | 1370 | | `color` | 1371 |
| `system.base` | 209 | | `proportion` | 108 |
| `system.datavis` | 190 | | `size` | 106 |
| `category` | 148 | | `font-weight` | 86 |
| `system` | 44 | | `font-style` | 84 |
| `system.ui` | 12 | | `text-transform` | 83 |
| | | | `font-family` | 82 |
| | | | `scale` | 11 |
| | | | `font-size`, `drop-shadow` | 5 each |
| | | | `z-index` | 4 |
| | | | `text-wrap` | 2 |
| | | | `text-decoration` | 1 |
| | | | no schema | 25 |

The hook count grew from 1062 in version `19.0.0` to 1580 in `20.1.7` and 1973 in `21.9.2`. [GH] The instance catalogue has 2255 rows. So the two lists are not the same, and the instance list is the larger one. [PDI]

Category hooks are shared by groups of components. Their prefixes are `now-actionable`, `now-container`, `now-display-type`, `now-form-control`, `now-identifier`, `now-indicator`, `now-loading`, `now-messaging`, `now-navigation`, `now-view-control` and `now-window`. [GH]

Hooks have three levels: generic (such as neutral, primary and secondary colours), categorical (such as text or buttons) and component (one component). A component hook overrides a categorical hook. A categorical hook overrides a generic hook. [VID enjB3abGMjs 6:20]

Each hook can name fallback hooks. `now-button--primary--background-color` falls back to `now-color--primary-1`. [GH]

A hook has a value schema. The schema fixes the kind of value: [GH]

| Schema | Accepted value | Can a theme set it |
|---|---|---|
| `color` | RGB triplet `r,g,b`, each 0 to 255. Not hex. | yes |
| `font-family` | A CSS font stack, such as `"Open Sans", sans-serif` | yes |
| `font-style` | `normal`, `italic`, `oblique` | yes |
| `font-weight` | `light`, `normal`, `semibold`, `bold`, or `300`, `400`, `600`, `700` | yes |
| `proportion` | A number from 0 to 1 | yes |
| `scale` | A multiplier. `1` means no change. | yes |
| `size` | A number with a unit, such as `12px` or `2.2rem` | yes |
| `text-decoration` | `none`, `underline` | yes |
| `text-transform` | `none`, `uppercase`, `lowercase` | yes |
| `text-wrap` | `normal`, `nowrap` | yes |
| `drop-shadow`, `font-size`, `z-index` | For reference only | no |

Every schema that a theme can set "also accepts a reference to another style hook with the same schema". [GH]

Colours are RGB triplets with no `rgb()` wrapper. Component CSS adds the wrapper, as in `rgb(var(--now-color--primary-1))`. So a component can add an alpha value on its own. [GH] [VID 3KDrbJK25FA 29:26]

A hard-coded RGB value in a categorical or component hook does not adapt in a dark variant. A reference to a derived hook does adapt. [VID enjB3abGMjs 14:50]

Value forms seen in real records:

| Form | Example | Where | Evidence |
|---|---|---|---|
| RGB triplet | `"79,82,189"` | styles and inline themes | [PDI] |
| RGB triplet with spaces | `"136, 0, 115"` | Share styles | [SHARE] |
| Reference to a hook, bare name | `"--now-color--neutral-4"` | styles | [PDI] |
| Reference without leading hyphens | `"now-color_brand--primary"` | inline `sys_ux_theme.theme` | [PDI] |
| CSS `var()` | `"var(--now-color--primary-3)"` | inline `sys_ux_theme.theme` | [PDI] [SHARE] |
| CSS literal | `"0px"`, `"600"`, `"bold"`, `"75ms"` | styles and inline themes | [PDI] |
| Bare number | `2` | inline `sys_ux_theme.theme` | [PDI] |
| URL of an asset | `"/uxta/3508c221776131107bd04a833f5a991a.assetx"` | Imagery styles | [PDI] |

The theme validator of the theme-tools repository rejects two of these forms. It reports "Reference values should not be wrapped in \"var(...)\" statement" and "Reference values should start with \"--\"". [GH] Shipped inline themes still use both forms. [PDI] So the validator is stricter than the platform data.

The validator reads a key without leading hyphens as `--now-<key>`. [GH] Shipped data uses that short form, for example `"button--border-radius": "0px"` in the Process Mining theme. [PDI]

Some hooks cannot be themed. They exist as SCSS variables only. The repository lists 34 of them, all named `now-global-*`. [GH]

The instance catalogues hooks in `sys_ux_theme_property`. Section 11.13.9 covers that table.

A hook can also stand in the `styles` of a Container or a component on one page. It then acts only inside that part, and no theme row is needed (chapter 7, section 7.7.4). [TEST PONDLIGHT] [TEST AD2027]

### 11.13.3 `sys_ux_theme` (UX Theme)

One row is one theme. The package is "UX Framework". The instance has 31 rows. The navigator module is "Now Experience Framework > Themes". [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_theme.name` | Name | string (255), mandatory | The theme name | `Polaris` [PDI] |
| `sys_ux_theme.parent` | Extends | reference to `sys_ux_theme` | The theme that this theme extends | `Vega`.parent = `Polaris` [PDI] |
| `sys_ux_theme.active` | Active | boolean, default `true` | Turns the theme on | `true` on all 31 rows [PDI] |
| `sys_ux_theme.description` | Description | string (4000) | Free text | `Default Polaris theme (sn_themes)` [PDI] |
| `sys_ux_theme.theme` | Theme | json | A flat JSON object of hook name to value. Hint: "JSON Theme Variables". | see below [PDI] |

The dictionary gives `theme` a maximum length of 8000. Real values are far longer. The theme "Default" holds 1795 keys in 129,782 characters. [PDI]

The table has no choice fields. ACL rules: create, write and delete need `ui_builder_admin`. The read rule has no role row. [PDI]

The table also has the domain fields `sys_domain` (default `global`), `sys_domain_path` (default `/`) and `sys_overrides` (reference to `sys_ux_theme`). [PDI] Update sets from Share carry `sys_domain` = `global` and `sys_domain_path` = `/` on theme rows. [SHARE] Themes are domain separated. [VID 3KDrbJK25FA 27:52]

The same three domain fields exist on `sys_ux_style`, `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset`, `sys_ux_theme_customization`, `m2m_theme_style`, `m2m_style_asset`, `m2m_app_theme` and `m2m_app_config_theme`. [PDI]

One video compares the two shipped shell themes. Coral has rounder fields and buttons than Polaris, and bold list column headers. The row hover on a list is light blue in Coral and grey in Polaris. [VID Dcwiwnf_Gc4 0:40]

The 31 themes on the instance: [PDI]

| Theme | Extends | Scope | Inline `theme` | Styles |
|---|---|---|---|---|
| Polaris (`31bf91ae07203010e03948f78ad30095`) | none | `sn_themes` | empty | 9 |
| Coral (`fad87d2ca304121029a4d1aed31e610f`) | none | `sn_themes` | empty | 13 |
| Sand (`0280a8833e6543998b24e7dd653a699a`) | none | `global` | empty | 8 |
| Default (`a309795273230010fd843c78caf6a724`) | none | `global` | 1795 keys | 0 |
| Builder Theme (Deprecated) | none | `global` | 149 keys | 0 |
| Mobile Legacy | none | `global` | empty | 1 |
| ServiceNow developer, tools and admin theme (`26feff95479d2910d0a3d4fe536d430c`) | none | `sn_tls_admin_theme` | empty | 8 |
| Theme Builder Base Theme (Deprecated) | none | `sn_theme_builder` | empty | 3 |
| U.S. Web Design System | none | `sn_theme_builder` | empty | 3 |
| Diagram Builder | none | `sn_diagram_builder` | 7 keys | 0 |
| Flow Diagramming | none | `sn_flow_diagram` | 2 keys | 0 |
| Vega (`5d60688a53d21110aae2ddeeff7b1263`) | Polaris | `sn_ui_builder` | 3 keys | 6 |
| IAR Configuration Workspace Theme | Polaris | `global` | empty | 6 |
| Base Agent Workspace theme (`c012213bc39b10101d590cf06e40dd32`) | Default | `sn_uib_base_aw` | 32 keys | 0 |
| Service Operations Workspace Theme (`c278c20f53603010bf68ddeeff7b12bc`) | Default | `sn_sow` | 16 keys | 0 |
| SOW Admin Center | Default | `sn_sow_admin` | empty | 0 |
| Documents Custom Theme | Default | `global` | empty | 0 |
| Form Builder Preview Theme | Default | `sn_table_builder` | has keys | 0 |
| NLU WB Theme | Default | `sn_nlu_workbench` | empty | 0 |
| Portal UI Template Theme | Default | `sn_portal_starte_0` | has keys | 0 |
| Asset Workspace Theme (`776d1942530130108125ddeeff7b1234`) | Base Agent Workspace theme | `sn_itam_workspace` | `{ }` | 0 |
| Process Mining theme | Base Agent Workspace theme | `sn_po` | 3 keys | 0 |
| ACE Base Theme | Builder Theme (Deprecated) | `sn_ace` | has keys | 0 |
| AES Catalog Builder Theme | Builder Theme (Deprecated) | `sn_aes_cat_builder` | has keys | 0 |
| Adoption Services Theme | Builder Theme (Deprecated) | `sn_ads_setup` | has keys | 0 |
| Adoption Services Builder | Adoption Services Theme | `sn_ads_setup` | has keys | 0 |
| CI Settings Theme | Builder Theme (Deprecated) | `sn_ci_landing_exp` | has keys | 0 |
| Catalog Builder Theme | Builder Theme (Deprecated) | `sn_catalog_builder` | has keys | 0 |
| IHUB Studio App Theme | Builder Theme (Deprecated) | `global` | has keys | 0 |
| Spoke Builder Theme | Builder Theme (Deprecated) | `sn_spoke_builder` | empty | 0 |
| Table Builder Theme | Builder Theme (Deprecated) | `sn_table_builder` | 1 key | 0 |

No theme lives in a customer scope on the instance. Seven themes are in scope `global`, owned by platform packages. [PDI] Three themes have `sys_policy` = `read`: Form Builder Preview Theme, Table Builder Theme, and ServiceNow developer, tools and admin theme. [PDI]

The official documents call Polaris and Coral "fixed, base themes" that "cannot be copied or edited". They add: "Starting in Zurich, Coral is the default theme for new instances". Upgraded instances keep their theme. [DOC]

Real inline `theme` values:

Vega, complete: [PDI]

```json
{ "--now-color--neutral": "79,86,100", "--now-color--primary": "1,119,142", "--now-color--secondary": "1,119,142" }
```

Service Operations Workspace Theme, all 16 keys in short: [PDI]

```json
{ "--now-scalable-space--xxs": 2, "--now-scalable-space--xs": 4, "--now-scalable-space--sm": 8,
  "--now-scalable-space--md": 12, "--now-scalable-space--lg": 16, "--now-scalable-space--xl": 24,
  "--now-scalable-space--xxl": 32, "--now-scalable-space--3xl": 40,
  "--now-scale-space--xxs": 1, "--now-scale-space--xs": 1, "--now-scale-space--sm": 1, "--now-scale-space--md": 1,
  "--now-scale-space--lg": 1, "--now-scale-space--xl": 1, "--now-scale-space--xxl": 1, "--now-scale-space--3xl": 1 }
```

Base Agent Workspace theme, 4 of 32 keys: [PDI]

```json
{ "--now-canvas-header-container--background-color": "now-color_brand--primary",
  "--now-canvas-nav-item--default--color": "--now-color--neutral-4",
  "--now-canvas-notification-tray--background-color": "--now-color--neutral-15",
  "--now-dragdrop_badge--background-color": "--now-color_alert--info-2" }
```

Process Mining theme, all 3 keys: [PDI]

```json
{ "button--border-radius": "0px",
  "--now-canvas-header-container--background-color--left": "now-color_brand--primary",
  "--now-canvas-header-container--background-color--right": "now-color_brand--primary" }
```

"Light Theme" from a Share workspace and from a community repository, complete: [SHARE] [GH]

```json
{ "canvas-nav-item--main-nav-navigation--selected--box-shadow": "var(--now-color--primary-3)",
  "canvas-menu--background-color": "var(--now-color--primary-0)",
  "--now-button--border-radius": "4px",
  "--now-color--primary-0": "227, 235, 237", "--now-color--primary-1": "71, 123, 138",
  "--now-color--primary-2": "53, 92, 104",   "--now-color--primary-3": "36, 62, 69",
  "--now-button--border-width": "0", "--now-card--border-radius": "4px" }
```

That theme has `parent` = `a309795273230010fd843c78caf6a724` ("Default"). [SHARE]

The inline `theme` field is a flat object. It has no `base` or `properties` wrapper. [PDI] [SHARE] CSS rules in this field do not work. Only hook values work. [VID V-wu7gaAzuc 26:14]

Extend a shipped theme. Do not edit it. A child theme overrides values and can add new hooks. [VID 3KDrbJK25FA 16:37]

### 11.13.4 `sys_ux_style` (UX Style)

One row is one group of hooks, or one variant layer, as one JSON document. The package is "UX Framework". The instance has 46 rows. [PDI]

No navigator module opens this table. Type `sys_ux_style.list` in the menu filter. [VID 0XKjy2GaOHE 1:38]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_style.type` | Type | choice, mandatory, default `core` | `core` (Core), `variant` (Variant), `mobile` (Mobile) or `tablet` (Tablet) | `core` [PDI] |
| `sys_ux_style.name` | Name | translated_field (255), mandatory | The style name | `Colors` [PDI] |
| `sys_ux_style.style` | Style | json | The hook values. Hint: "JSON Style Variables". | see below [PDI] |

The instance has 37 `core` rows and 9 `variant` rows. It has no `mobile` or `tablet` rows. [PDI]

The dictionary gives `style` a maximum length of 8000. One real value has 599,353 characters. [PDI] A Share style has 119,519 characters. [SHARE]

The `style` JSON has these top-level keys:

| Key | Type | What it holds | Evidence |
|---|---|---|---|
| `properties` | object | Hook name to value. The value is an RGB triplet, a CSS literal, or the name of another hook. | [PDI] 42 of 46 rows; [SHARE] all 37 styles |
| `base` | object | Seed colours: one RGB triplet per colour group, with no shade number | [PDI] 11 rows; [SHARE] [DOC] |
| `isDark` | string `"true"` or `"false"` | Marks a dark variant | [PDI] 6 rows; [SHARE] |
| `nativeMobile` | object | Mobile colour role name to a hook or an RGB triplet | [PDI] 4 rows; [GH] |
| `colorGenerationVersion` | string `"V1"` | Meaning unknown. One Share style only. | [SHARE] [UNSURE] |

`isDark` is a string, not a boolean. [PDI] [SHARE]

The official skeleton of a style is: [DOC]

```json
{
  "base": {
  },
  "properties": {
  }
}
```

The documents say that main colours go in `base` as RGB values. Shapes and typefaces go in `properties`. [DOC]

The platform derives numbered shades from the `base` seeds. A style with `base["--now-color--primary"]` does not list `--now-color--primary-0` to `-3`. The Polaris "Colors" style has no `base` and lists every shade in `properties`. [PDI] A video confirms the rule: the engine generates the numbered scales from one colour per hook. [VID zuITYAOBlUU 6:47] The speaker calls the algorithm proprietary. [VID enjB3abGMjs 13:55]

The platform does not validate the Style field. Empty or invalid JSON gives a white screen in the shell. The smallest safe value is `{}`. JSON comments are not allowed. To recover, open the style record in a direct `.do` tab. [VID zuITYAOBlUU 16:34] We did not test this. [UNSURE]

Three real shapes of a style:

Shape (a), full palette and no `base`. Share theme "Rose", 217 hooks in total: [SHARE]

```json
{ "properties":{
  "--now-color--neutral-0": "255,255,255",
  "--now-color--neutral-1": "247,246,246",
  "--now-color--primary-0": "255,209,218",
  "--now-color--primary-1": "255,78,112",
  "--now-color_focus-ring_shadow": "255,255,255",
  "--now-color_focus-ring": "66,98,254" } }
```

Shape (b), seeds plus overrides plus the dark flag. Share variant "Now Red Dark", shortened: [SHARE]

```json
{ "isDark": "true",
  "base": {
    "--now-font-family": "'Source Sans Pro', Arial, sans-serif",
    "--now-color--neutral": "79,86,100",
    "--now-color--primary": "226,0,0",
    "--now-color--secondary": "226,0,0",
    "--now-color_selection--primary": "0,150,105",
    "--now-color--interactive": "226,0,0",
    "--now-color_alert--critical": "219,53,72",
    "--now-color_surface--brand": "226,0,0",
    "--now-color_chrome--brand": "37,0,0",
    "--now-color_chrome--divider": "42,41,65",
    "--now-color_grouped--blue": "0,130,151" },
  "properties": {
    "--now-alert--critical--color": "--now-color_alert--critical-5",
    "--now-unified-nav_menu-subitem--color": "209,210,238",
    "--now-dropdown-list--background-color-alpha--focus": "1",
    "--now-datavis_color--qualitative-32": "--now-datavis_color--olive-4",
    "--now-opacity--least": "0.2",
    "--now-opacity--less": "0.35" } }
```

Shape (c), the smallest working variant. A Share script builds it: [SHARE]

```json
{ "isDark": "false",
  "base": { "--now-color--neutral": "0,177,46", "--now-color--primary": "0,53,168",
            "--now-color--secondary": "207,13,0", "--now-color_chrome--brand": "0,53,168" },
  "properties": { "--now-color_brand--neutral": "0,177,46", "--now-color_brand--primary": "0,53,168",
                  "--now-color_brand--secondary": "207,13,0" } }
```

Real styles from the instance:

Polaris "Colors" (`a197a38107b03010e03948f78ad30059`), 19 of 5682 hooks: [PDI]

```json
{ "properties": {
  "--now-actionable_label--primary--color": "--now-color_text--primary-actionable",
  "--now-actionable_icon--primary--color": "--now-actionable_label--primary--color",
  "--now-actionable--primary--border-color": "--now-color--primary-1",
  "--now-actionable--primary--background-color": "--now-color--primary-1",
  "--now-actionable--primary--background-color--hover": "--now-color--primary-2",
  "--now-color--primary-0": "209,210,238",
  "--now-color--primary-1": "79,82,189",
  "--now-color--primary-2": "53,55,128",
  "--now-color--primary-3": "28,29,66",
  "--now-color--neutral-0": "255,255,255",
  "--now-color--neutral-18": "21,25,32",
  "--now-color_brand--primary": "79,82,189",
  "--now-color_brand--secondary": "48,47,75",
  "--now-color_background--primary": "--now-color--neutral-0",
  "--now-color_text--primary": "--now-color--neutral-18",
  "--now-color_alert--critical-2": "228,35,56",
  "--now-color_chrome--brand-10": "24,24,38",
  "--now-unified-nav_header--background-color": "--now-color_chrome--brand-10",
  "--now-unified-nav_header--color": "--now-color--neutral-0"
} }
```

Hook families in that one style, by count: `now-color` 399, `now-actionable` 347, `now-button-stateful` 276, `now-grouped-button_button` 192, `now-datavis_color` 171, `now-highlighted-value` 165, `now-indicator` 117, `now-badge` 110, `now-dropdown` 96, `now-button` 93, `now-color_grouped` 66, `now-color_alert` 42, `now-color_chrome` 22. [PDI]

Shell hooks start with `--now-unified-nav_`. Examples are `--now-unified-nav_button--color--hover`, `--now-unified-nav_nav-menu-trigger--background-color--pinned` and `--now-unified-nav_menu--background-color`. [PDI]

Polaris "Dark" variant (`e09ef7ae07103010e03948f78ad3002c`), 3 of 466 hooks: [PDI]

```json
{ "isDark": "true", "base": {}, "properties": {
  "--now-actionable--primary_bare--background-color--selected": "--now-color--primary-1",
  "--now-actionable_link_label--secondary--color--active": "--now-color--neutral-0",
  "--now-actionable_label--primary-ai_bare--color": "--now-color--secondary-brand-10" } }
```

"Vega Overrides" (`8032f99253121110aae2ddeeff7b122a`), complete: [PDI]

```json
{ "base": { "--now-color--neutral": "79,86,100", "--now-color--primary": "1,119,142", "--now-color--secondary": "1,119,142" } }
```

"Mobile Colors Default", shortened: [PDI]

```json
{"nativeMobile": {"Brand": "--now-color_brand--secondary", "Primary": "--now-color--primary-1",
                  "Destructive": "--now-color_alert--critical-3", "Navigation Bar Selected": "--now-color--primary-1"}}
```

Samples from the other style categories: [PDI]

| Style | Sample hooks |
|---|---|
| Shape and Form (Polaris) | `"--now-actionable--border-radius": "4px"`, `"--now-actionable--border-width": "1px"`, `"--now-actionable--contained--border-radius": "--now-actionable--border-radius"` |
| Typography | `"--now-actionable--font-size--md": "--now-font-size--md1"`, `"--now-actionable--font-family": "--now-font-family"`, `"--now-actionable--font-weight": "bold"` |
| Spacing | `"--now-space--xxs": "0.125rem"`, `"--now-space--xs": "0.25rem"`, `"--now-space--sm": "0.5rem"`, `"--now-space--md": "0.875rem"`, `"--now-space--md1": "1rem"` |
| Motion | `"--now-motion--duration--fastest": "75ms"`, `"--now-motion--duration--normal": "200ms"`, `"--now-motion--delay--shortest": "50ms"` |
| Imagery (Polaris) | `"--now-illustration--add-attachment-sm--url": "/uxta/3508c221776131107bd04a833f5a991a.assetx"` |
| Imagery (Coral) | `"--now-illustration-custom-banner_customer_general":"/images/banner_customer_general.svg"` |
| UI16 Dashboard Visualization Compatibility | `"--now-par_chart-line--color": "10,184,217"`, `"--now-par_chart--background-color": "255,255,255"` |
| CVD Red Green | `"--now-color_alert--critical-2": "164,68,0"` |

The value of `--now-actionable--border-radius` differs by theme: Polaris `4px`, Coral `6px`, Sand `8px`, tools and admin theme `6px`. [PDI]

All 46 styles on the instance: [PDI]

| sys_id (first 8) | Name | `type` | Scope | Content |
|---|---|---|---|---|
| a197a381 | Colors | core | `sn_themes` | `properties` 5682 (Polaris) |
| 36d87d2c | Colors | core | `sn_themes` | `properties` 5682 (Coral) |
| c6b37175 | Colors | core | `global` | `properties` 5682 (Sand) |
| 915f37d5 | Colors | core | `sn_tls_admin_theme` | `base` 203, `properties` 1892 |
| 2bb733b4 | Colors | core | `sn_theme_builder` | `base` 173, `properties` 1227 (U.S. Web Design System) |
| 649864d4 | Colors (Deprecated) | core | `sn_theme_builder` | `base` 31, `properties` 1376 |
| 68907fc5 | IAR Colours | core | `global` | `base` 29, `properties` 1222 |
| 8032f992 | Vega Overrides | core | `sn_ui_builder` | `base` 3 |
| fc482381, fad8f120, e7b1fdd6 | Shape and Form | core | `sn_themes`, `sn_themes`, `global` | `properties` 1668 each (Polaris, Coral, Sand) |
| 5b65886d | Shape and Form | core | `sn_tls_admin_theme` | `properties` 1079 |
| 8b983fb4 | Shape and Form | core | `sn_theme_builder` | `properties` 215 |
| 1449e8d4 | Shape and Form (Deprecated) | core | `sn_theme_builder` | `properties` 208 |
| a60c45a5, b6d8f120, 483f0e3b | Typography | core | `sn_themes`, `sn_themes`, `global` | `properties` 1083 each |
| 0d6f37d5 | Typography | core | `sn_tls_admin_theme` | `properties` 363 |
| 60f7bbb4 | Typography | core | `sn_theme_builder` | `properties` 350 |
| 9ae8a8d4 | Typography (Deprecated) | core | `sn_theme_builder` | `properties` 349 |
| cf727700, eba37788, 5ef8716d | Spacing | core | `sn_themes`, `sn_themes`, `global` | `properties` 39 each |
| 9fc1ffc8, f013f3cc, 6600f723, fc15501a | Motion | core | `sn_themes` (2), `global`, `sn_tls_admin_theme` | `properties` 25 each |
| eca03055 | Imagery | core | `sn_themes` | `properties` 111 (Polaris) |
| 72d8f120 | Imagery | core | `sn_themes` | `properties` 18 (Coral) |
| e83604ad | Imagery | core | `sn_tls_admin_theme` | `properties` 39 |
| f538502c | Imagery | core | `global` | `{"properties":{}}` |
| 883625aa, 38bfd626 | UI16 Dashboard Visualization Compatibility | core | `sn_themes` | `properties` 11 each |
| d9e451f7, de1640ff | Mobile Colors Default | core | `global` | `nativeMobile` 98 each |
| ff7ffb8f | Mobile Colors | core | `global` | `nativeMobile` 80 |
| 4ed92c37 | Mobile Colors Legacy | core | `global` | `nativeMobile` 98 |
| e09ef7ae | Dark | variant | `sn_themes` | `isDark`, `base` 0, `properties` 466 (Polaris) |
| f4697560 | Dark | variant | `sn_themes` | `isDark`, `properties` 572 (Coral) |
| 576e40fb | Dark | variant | `global` | `properties` 5682, no `isDark` (Sand) |
| b628a1d2 | Dark | variant | `sn_tls_admin_theme` | `isDark`, `base` 374, `properties` 2522 |
| 1a33c9c2 | (Deprecated) Dark, with a long deprecation text in the name | variant | `sn_ui_builder` | `isDark`, `base` 390, `properties` 1698 |
| 84ef2062 | Enhanced Contrast | variant | `sn_themes` | `properties` 44 |
| 8630b062 | CVD Red Green | variant | `sn_themes` | `properties` 74 |
| 1392acaa | Dark Enhanced Contrast | variant | `sn_themes` | `isDark`, `properties` 573 |
| c7507c62 | Dark CVD Red Green | variant | `sn_themes` | `isDark`, `properties` 596 |

Four of the 46 styles have `sys_policy` = `read`. [PDI]

### 11.13.5 `m2m_theme_style` (UX Theme Style)

One row attaches one style to one theme. The package is "UX Framework". The instance has 57 rows. [PDI] The theme form shows these rows in a tab named "Compositional: App Theme", with the columns Applicability, Order, Style and Type. [DOC]

![The `sys_ux_theme` form of "Polaris" with the tab "Compositional: App Theme". The list has nine rows: eight Core and one Variant, "Dark".](../images/req-ch11-03.jpg)

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `m2m_theme_style.theme` | Theme | reference to `sys_ux_theme` | The theme | `Polaris` [PDI] |
| `m2m_theme_style.style` | Style | reference to `sys_ux_style` | The style | `Colors` (`a197a381...`) [PDI] |
| `m2m_theme_style.order` | Order | integer, default 0 | Decides which style wins for the same hook | `0`; `100` on one row [PDI] |
| `m2m_theme_style.applicability` | Applicability | reference to `sys_ux_applicability` | An audience that limits the style to some users. Empty means all users. | empty on all 57 rows [PDI] [DOC] |

The table also has `sys_domain`, `sys_domain_path` and `sys_overrides`. [PDI] Share update sets carry `sys_domain` and `sys_overrides` on these rows. [SHARE]

The dictionary does not make `theme` or `style` mandatory. One Share update set ships four rows with an empty `theme`. Those styles are joined to no theme. [SHARE]

Order rule: a higher `order` overrides a lower `order`. Base styles have order 0. [DOC] The Vega theme follows that rule. It links "Vega Overrides" at order 100 above the Polaris styles at order 0. [PDI] One video says "the highest order will apply first", which means the same. [VID 0rOc_po2eY8 0:50] Test B1-19 proved the rule with a swap of two orders. [TEST] The end of this section gives the result.

The word "order" does not mean the same thing on every table. On some tables the lowest value wins. On other tables the highest value wins. This table puts the rules side by side:

| Record | Field | Rule | Evidence |
|---|---|---|---|
| Theme style | `m2m_theme_style.order` | The highest value wins for the same hook. | [DOC] [PDI] [TEST] B1-19 |
| Published theme | `m2m_app_theme.order` | The lowest value is the default theme. It is also the order of the tiles in Preferences > Theme. | [DOC] [TEST] UIBT-61 |
| Experience theme | `m2m_app_config_theme.order` | The row with the lowest value gives the theme. The other rows are not used and not merged. | [TEST] UIBT-63 (follow-up of 2026-11-28) |
| Page variant | `sys_ux_screen.order` | The lowest value that fits the user wins. Chapter 3 gives the rule. | Chapter 3 |
| Header menu | `sys_polaris_menu_config.order` | A lower value is further left. | [PDI] [VID fnMZc1ETaFk 0:53] |
| Workspaces menu entry | `sys_ux_registry_m2m_category.order` | The lowest value shows first, when sorting is on. | [DOC] |
| Keyboard shortcut | `sys_ux_keyboard_shortcut.order` | The highest value wins when two shortcuts collide. | [PDI] |

So a writer of theme records must use a high `order` for an override style and a low `order` for a default theme. [DOC] [TEST]

**The write test.** Test B1-19 ran on 2026-11-28 and proved the theme style rule. [TEST] It made the theme "UIBM B119 Merge Theme" with two core styles of our own. Style A sets the header hook to green (`0,120,60`). Style B sets the same hook to orange (`200,90,0`). The theme also links four stock Polaris core styles at order 0. The check was the answer of the theme request (section 11.13.13).

| `m2m_theme_style.order` of style A | `m2m_theme_style.order` of style B | Header value served |
|---|---|---|
| 0 | 100 | `200,90,0` (style B) |
| 100 | 0 | `0,120,60` (style A) |
| 100 | 100 | `200,90,0` (style B) |
| 0 | 0 | `200,90,0` (style B) |
| -5 | 100 | `200,90,0` (style B) |

The test proves four facts. [TEST]

1. The highest `m2m_theme_style.order` wins for the same hook. The swap of the two orders swapped the result.
2. The styles merge hook by hook. Each style also set one hook of its own, and both hooks were in every answer.
3. The field accepts a negative value.
4. The change shows in the next theme request. No reload of anything else was needed.

At a tie, style B won both times. Style B has the newer link row. With both styles at order 0, style B also won over the stock styles at order 0. These are single samples. Do not rely on a tie. Give an override style a higher `order`.

![The shell with "UIBM B119 Merge Theme" chosen (test B1-19). The header is orange: style B at order 100 wins over style A at order 0.](../images/req-ch11-12.jpg)

The same follow-up tested `m2m_app_config_theme.order`. [TEST] Test UIBT-63 put a second theme row on a Portal App Shell experience with an empty `parent_app`. The second theme was "UIBM H4 Second Theme".

| `order` of the first row | `order` of the second row | Theme served |
|---|---|---|
| 0 | 100 | the first theme only |
| 100 | 0 | the second theme only |
| 0 | 0 | the first theme (the older row) |
| 0 | -10 | the second theme only |

The row with the lowest `order` gives the whole theme. The instance does not use the other row. The two themes do not merge: with the second theme in front, the border radius of the first theme was gone. The tie is one sample. No row had an audience, so the test does not cover "the lowest row that fits the user".

Theme to styles on the instance: [PDI]

| Theme | Core styles | Variant styles |
|---|---|---|
| Polaris | Colors a197a381, Shape and Form fc482381, Typography a60c45a5, Spacing cf727700, Motion 9fc1ffc8, Imagery eca03055, UI16 Dashboard Visualization Compatibility 883625aa, Mobile Colors Default d9e451f7 | Dark e09ef7ae |
| Coral | Colors 36d87d2c, Shape and Form fad8f120, Typography b6d8f120, Spacing eba37788, Motion f013f3cc, Imagery 72d8f120, UI16 Dashboard Visualization Compatibility 38bfd626, Mobile Colors Default de1640ff | Dark f4697560, Enhanced Contrast 84ef2062, CVD Red Green 8630b062, Dark Enhanced Contrast 1392acaa, Dark CVD Red Green c7507c62 |
| Sand | Colors c6b37175, Shape and Form e7b1fdd6, Typography 483f0e3b, Spacing 5ef8716d, Motion 6600f723, Imagery f538502c, Mobile Colors ff7ffb8f | Dark 576e40fb |
| ServiceNow developer, tools and admin theme | Colors 915f37d5, Shape and Form 5b65886d, Typography 0d6f37d5, Motion fc15501a, Imagery e83604ad, UI16 Dashboard Visualization Compatibility 883625aa | Dark b628a1d2, deprecated Dark 1a33c9c2 |
| Vega | Polaris Colors, Shape and Form, Typography, Imagery (order 0); Vega Overrides 8032f992 (order 100) | Polaris Dark e09ef7ae |
| IAR Configuration Workspace Theme | IAR Colours 68907fc5; Polaris Typography, Shape and Form, Imagery, UI16 Dashboard Visualization Compatibility | Polaris Dark |
| Theme Builder Base Theme (Deprecated) | the three "(Deprecated)" styles | none |
| U.S. Web Design System | Colors 2bb733b4, Typography 60f7bbb4, Shape and Form 8b983fb4 | none |
| Mobile Legacy | Mobile Colors Legacy | none |

Two facts about scope follow from the table. A theme can link a style that another scope owns. The tools and admin theme links the `sn_themes` style 883625aa. And the join row can sit in a third scope. The row for the deprecated Dark style belongs to `sn_ui_builder`. [PDI]

ACL rules: create, write and delete need `ui_builder_admin`. [PDI]

### 11.13.6 Variants and dark mode

A variant is a `sys_ux_style` row with `type` = `variant`, joined to a theme by `m2m_theme_style`. The user picks it in Preferences > Theme. [SHARE] [VID MEzCfNIZSW4 7:36]

![The Theme tab of the Preferences dialog. The Coral tile is the default and has six variant swatches. The Polaris tile has two.](../images/req-ch11-01.jpg)

Test UIBT-60 added a variant of our own to a published custom theme. [TEST] The test needed two rows: a `sys_ux_style` row with `type` = `variant`, and its `m2m_theme_style` row. The tile of the theme then showed a second round swatch. The tooltip of the swatch is `sys_ux_style.name`. A click on the swatch applied the variant at once, with no reload. The test did not add a variant to stock Polaris or Coral, to leave the stock themes untouched.

![Preferences > Theme with the custom theme "UIBM T61 Shell Theme" first and its variant "UIBM T60 Variant" chosen (test UIBT-60). The variant applies live.](../images/req-ch11-11.jpg)

The test found four more facts. [TEST]

- The style used shape (c) of section 11.13.4, with `base` seeds. The server turned the seed `--now-color--primary` into the shades `--now-color--primary-0` to `-3`.
- The variant won over a core style for the same hook. Both link rows had `m2m_theme_style.order` = 100. This is one sample.
- Hooks that only the core style sets stayed in place.
- The dialog wrote the two user preferences `glide.ui.polaris.theme` and `glide.ui.polaris.theme.variant` (section 11.13.11).

A variant holds only the differences from the core styles. [VID enjB3abGMjs 46:55] On the instance, the Polaris Dark variant has 466 hooks and the Polaris Colors style has 5682. [PDI]

Dark mode is a variant with `"isDark": "true"` in the JSON. [PDI] [SHARE]

A dark variant points surface hooks at the dark end of the neutral scale. Real lines from a Share dark variant: [SHARE]

```json
"--now-color_background--primary": "--now-color--neutral-20",
"--now-color_background--secondary": "--now-color--neutral-19",
"--now-color_text--primary": "--now-color--neutral-5"
```

In the theme-tools data, the scale hooks keep their meaning in dark mode. `--now-color--neutral-0` stays `255,255,255`. The semantic hooks change: `--now-color_background--primary` becomes `8,8,10` and `--now-color_text--primary` becomes `255,255,255`. [GH]

The fixed neutral positions in the theme-tools generator are: [GH]

| Hook | Light | Dark |
|---|---|---|
| `--now-color_background--primary` | neutral-0 | neutral-20 |
| `--now-color_background--secondary` | neutral-1 | neutral-18 |
| `--now-color_text--primary` | neutral-18 | neutral-0 |
| `--now-color_text--secondary` | neutral-12 | neutral-3 |
| `--now-color_text--tertiary` | neutral-9 | neutral-6 |
| `--now-color_border--primary` | neutral-7 | neutral-8 |
| `--now-color_border--secondary` | neutral-5 | neutral-10 |
| `--now-color_border--tertiary` | neutral-3 | neutral-12 |

The Sand "Dark" variant (`576e40fb`) has no `isDark` key and 5682 hooks. So it is a full palette, not a difference layer. [PDI] No source says how the platform treats a dark variant with no `isDark` key. Tests UIBT-60 and B1-19 did not cover it. [UNSURE]

Rules for the theme picker in Preferences:

| Rule | Evidence |
|---|---|
| `glide.ui.polaris.dark_themes_enabled` = `true` shows dark variants in the picker. | [PDI] [DOC] |
| A theme with only core styles still gets a tile with one swatch when four themes are published. The Theme tab stays (tests UIBT-60 and B1-19). Two videos say that a theme with only core styles shows no Theme section. The test did not cover the case of exactly one published theme. | [TEST] UIBT-60, B1-19 [VID pp3gekZJ1ok 5:54] [VID 0rOc_po2eY8 0:50] |
| The chosen variant is the user preference `glide.ui.polaris.theme.variant`. The value is a `sys_ux_style.sys_id`. With the default variant the value is empty. | [SHARE] [DOC] [TEST] UIBT-60 |
| A row with `system` = `true` and no user sets the default variant for the instance. | [SHARE] |
| A core style with an audience and a higher order applies to that audience and is not a choice. | [VID 0rOc_po2eY8 0:50] |
| "Dark variants don't apply to the Core UI". | [DOC] |

The last rule changed over time in the videos. One slide says that a later release extended dark mode to forms, lists and dashboards. [VID LoPLYSLVquM 21:59] The property `glide.ui.polaris.core_ui_exclude_dark_mode` controls it in the documents. [DOC] The sources do not agree on one state. Check it on the target release.

The documents use two words. A "variant" is a user choice, mainly for accessibility. An "alternate color palette" is a cosmetic variant made in Theme Builder. Both are `sys_ux_style` rows of type Variant. [DOC] [VID LoPLYSLVquM 23:34] "The Dark theme is the only variant shipped with Next Experience." [DOC] The instance shows more: Coral has five variants. [PDI] The sentence in the documents may be older than Coral.

**Three places that stay light under a dark theme of your own.** [TEST AD2027] The game has a dark theme made from the neutral colours. Three things stayed light until the theme set their hooks by name:

| What stayed light | Hook that changes it |
|---|---|
| A Highlighted value with the variant `tertiary`: light words on pale yellow | `--now-highlighted-value--tertiary_<color>--background-color`, for each of critical, high, warning, moderate, positive, info and low |
| The veil behind a modal: white | `--now-modal_overlay--background-color` |
| The line under the open tab: green | `--now-color_selection--primary-2` |

The stock theme gives the first two hooks a value of their own. So a change of the hooks behind them, `--now-indicator--...` and `--now-window_overlay--background-color`, does nothing. The scroll bar in the body of a modal stayed white, and no hook for it was found. So keep the content of such a modal low enough that it does not scroll: about 500 px for size `lg` on a page 833 px high.

**The colours of a Toggle and of a tertiary Button.** [TEST AD2027] Under the same dark theme the round part of the Toggle was as dark as its track, so on and off looked the same. These hooks change it:

| Hook | What it colours |
|---|---|
| `--now-toggle_handle--background-color` | The round part, off |
| `--now-toggle_handle--background-color--checked` | The round part, on |
| `--now-toggle_track--background-color--checked`, and the same name with `_hover` at the end | The track, on |
| `--now-button--tertiary--color`, `--now-button--tertiary--border-color` | The text and the frame of a Button with `variant` `tertiary` |

The two button hooks do not reach a Button bare. That one has `--now-button--bare_tertiary--color`. So a gray tertiary Button can stand for "not now", and the user can still press it. A disabled Button cannot be pressed.

### 11.13.7 Theme assets: `sys_ux_theme_asset`

One row is one font or one image. The package is "UX Framework". The instance has 126 rows: 85 images and 41 fonts. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_theme_asset.name` | Name | string (400), mandatory | The asset name. For a font, the font family name. | `polaris_header_logo`, `Lato` [PDI] |
| `sys_ux_theme_asset.category` | Category | string (40), mandatory, default `image` | `image` (Image) or `font` (Font) | `font` [PDI] |

The file is not a column. It is an attachment on the asset row. A Share update set shows it: a `sys_attachment` row with `table_name` = `sys_ux_theme_asset`, `file_name` = `ServiceNow_logo_GG.png` and `content_type` = `image/png`, plus `sys_attachment_doc` chunks. All of them sit inside the same `<record_update>` element. [SHARE]

Test UIBT-63 wrote an asset through the Table API and the Attachment API. [TEST] The asset row had `name` and `category` = `image`. The image went in with this call.

```text
POST /api/now/attachment/file?table_name=sys_ux_theme_asset&table_sys_id=<asset sys_id>&file_name=uibm-t63-logo.svg
```

The content type was `image/svg+xml`. The result was one `sys_attachment` row with `table_name` = `sys_ux_theme_asset` and `table_sys_id` = the asset. The image of 296 bytes had two `sys_attachment_doc` rows. [TEST] Test UIBT-107 imported the asset as update set XML. [TEST] The attachment goes in as three more elements in the payload of the `sys_ux_theme_asset` row: one `sys_attachment` element and two `sys_attachment_doc` elements. After the commit, `/uxta/<asset sys_id>.assetx` answered 200 with `image/svg+xml` and 296 bytes. Chapter 18, section 18.6.7, shows the shape.

The platform serves an asset at this URL: [PDI] [TEST]

```
/uxta/<sys_ux_theme_asset.sys_id>.assetx
```

Test UIBT-63 confirms the URL for a logo. The page held `<img src="/uxta/2a92e43516af47cf98a79380e9d55e07.assetx?uxpcb=...">`. The sys_id is that of the asset row. [TEST]

**A new file under an old asset is not shown.** [TEST AD2027] An install brought a new logo for the same `sys_ux_theme_asset`. The attachment had the new hash, and `sys_attachment.do` gave the new picture. The page went on with the old one. The value of `uxpcb` was the `sys_updated_on` of the asset, and the install did not change that date, also when it changed the `name`. The address with no browser cache and with another `uxpcb` gave the old picture too. So the server seems to keep the picture by the id of the asset.

Give the asset a new sys_id when its file changes, for example one made from the hash of the file, and point the `sys_ux_theme_m2m_asset` row at it. The new picture was there after the next load. An asset that came as an XML file in `metadataDir` stays on the instance after such an install, so the old one is left over. This was seen on one instance, before and after.

The Polaris Imagery style uses that URL form. The sys_id `3508c221776131107bd04a833f5a991a` is the asset `polaris-add-attachment-sm.svg`. [PDI]

Assets by scope: [PDI]

| Scope | Images | Fonts | Named rows |
|---|---|---|---|
| `sn_tls_admin_theme` | 42 | 0 | |
| `global` | 1 | 40 | |
| `sn_themes` | 39 | 0 | |
| `polaris_app_shell` | 1 | 0 | `polaris_header_logo` (`0850a525073220105fca5d1aead30038`) |
| `sn_uib_base_aw` | 1 | 0 | `header_logo` |
| `sn_table_builder` | 1 | 0 | `fb_favicon.ico` |
| `sn_diagram_builder` | 0 | 1 | `Poppins` |

Font names on the instance: `Source Sans Pro`, `ServiceNowSans`, `Cabin`, `Lato`, `Open Sans`, `Poppins`. [PDI]

ACL rules: read and write also allow `virtual_agent_admin`. [PDI]

A wrong position value or a missing attachment gives a broken image. [VID V-wu7gaAzuc 42:21] Fonts load before the page renders. So a small font file is better. [VID 3KDrbJK25FA 37:00]

### 11.13.8 Asset links: `sys_ux_theme_m2m_asset` and `m2m_style_asset`

Two tables link an asset. The older table links it to a theme. The newer table links it to a style.

`sys_ux_theme_m2m_asset` (UX Theme Assets), 29 rows on the instance: [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_theme_m2m_asset.theme` | Theme | reference to `sys_ux_theme`, mandatory | The theme | `Default` [PDI] |
| `sys_ux_theme_m2m_asset.asset` | Asset | reference to `sys_ux_theme_asset`, mandatory | The asset | `Source Sans Pro` [PDI] |
| `sys_ux_theme_m2m_asset.properties` | Asset Properties | json | How to use the asset. Hint: "JSON Asset Properties". | see below [PDI] |

`m2m_style_asset` (UX Style Assets), 144 rows on the instance: [PDI] [SHARE]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `m2m_style_asset.style` | Style | reference to `sys_ux_style`, mandatory | The style, usually Typography or Imagery | `Typography` (`a60c45a5...`) [PDI] |
| `m2m_style_asset.asset` | Asset | reference to `sys_ux_theme_asset`, mandatory | The asset | `Lato` [PDI] |
| `m2m_style_asset.properties` | Asset Properties | json (8000) | How to use the asset | see below [PDI] |
| `m2m_style_asset.sys_domain`, `sys_domain_path`, `sys_overrides` | Domain, Domain Path, Override | domain fields | Domain separation | `global`, `/` [PDI] |

The `properties` JSON has two shapes:

| Asset kind | `properties` value | Evidence |
|---|---|---|
| Font | `{ "font-style":"normal", "font-weight": "400" }` | [PDI] |
| Font, weight as a word | `{"font-style":"normal","font-weight":"bold"}` | [PDI] [SHARE] |
| Font, weight range | `{"font-style":"italic","font-weight":"400 700"}` | [SHARE] [PDI] |
| Image, header logo | `{ "position": "header_logo" }` | [PDI] [SHARE] |
| Image, favicon | `{"position": "favicon"}` | [PDI] |
| Image, full header logo | `{ "position": "sn_full_header_logo" }` | [PDI] |
| Image used by URL in an Imagery style | empty | [PDI] |

The font keys are CSS font descriptors. The `position` key names a place in the shell. [PDI] [SHARE]

Test UIBT-63 proved the value `{"position": "header_logo"}` on a `sys_ux_theme_m2m_asset` row. The logo showed at the top left of the page. [TEST] It showed only in a Portal App Shell experience with an empty `sys_ux_page_registry.parent_app`. Section 11.13.13 gives the reason. Stock rows write the JSON with line breaks. [PDI]

Real theme links on the instance (`sys_ux_theme_m2m_asset`): [PDI]

| Theme | Asset | `properties` |
|---|---|---|
| Default | Source Sans Pro, 8 rows | normal and italic at 300, 400, 600, 700 |
| Builder Theme (Deprecated) | Open Sans, 3 rows | 400, 600, 700 |
| Base Agent Workspace theme | `header_logo` | `{"position": "header_logo"}` |
| Documents Custom Theme | `now-logo-dark` | `{ "position": "header_logo" }` |
| Form Builder Preview Theme | `fb_favicon.ico` | `{"position": "favicon"}` |
| Diagram Builder | Poppins | empty |
| Flow Diagramming | Open Sans | not recorded |

Thirteen rows (Lato 7, Cabin 6) point at the theme sys_id `4b862f9d076920105fca5d1aead300fc`. That theme does not exist on the instance. One row for `fb_favicon.ico` has an empty `theme`. [PDI] So shipped data contains dangling references.

Real style links on the instance (`m2m_style_asset`): [PDI]

| Style | Scope of the style | Assets | Rows |
|---|---|---|---|
| Typography `a60c45a5` (Polaris) | `sn_themes` | Lato | 9 |
| Typography `b6d8f120` (Coral) | `sn_themes` | Lato | 9 |
| Typography `483f0e3b` (Sand) | `global` | ServiceNowSans | 15 |
| Typography `0d6f37d5` | `sn_tls_admin_theme` | Open Sans (400, 600, 700) | 3 |
| Typography `60f7bbb4` | `sn_theme_builder` | Source Sans Pro | 7 |
| Typography (Deprecated) `9ae8a8d4` | `sn_theme_builder` | fonts such as Open Sans, Cabin and Source Sans Pro | 18 |
| Imagery `eca03055` (Polaris) | `sn_themes` | 40 images such as `polaris-error-sm.svg`; 2 rows with an empty asset | 42 |
| Imagery `e83604ad` | `sn_tls_admin_theme` | 41 images such as `no-data-sm.svg` and `servicenow-full-logo-standard` | 41 |

So Polaris and Coral load their fonts and images through `m2m_style_asset`. They have no `sys_ux_theme_m2m_asset` rows. [PDI]

The theme-tools documents say the same in general words about a font family: "You must also attach the appropriate font source files to your theme as UX Attachments … or extend another theme that attaches the font source files." [GH]

A Share workspace theme has 17 `m2m_style_asset` rows that join its Typography style to the stock fonts Open Sans, Lato, Source Sans Pro and Cabin. The update set does not ship the font asset rows. It relies on the stock rows. [SHARE] A community theme repository uses `m2m_style_asset` with `{ "position": "header_logo" }` for its logo. [GH]

The recipe for a custom font from the videos: [VID 3KDrbJK25FA 37:00]

1. Create an asset with category font. Use the font family name as the name.
2. Attach the font file to the asset row.
3. Set the asset properties, for example `{"font-style": "normal", "font-weight": "normal"}`.
4. Set `--now-font-family` in the theme JSON, for example `"Julius Sans One", sans-serif`.

A font name with more than one word needs quotes inside the JSON string. A last fallback of `cursive` shows at once whether the font loaded. [VID 3KDrbJK25FA 37:00]

A nested component shares hooks with its parent. An alert holds an icon and a bare button. So a change of the secondary colour also changes alerts. Use a component hook when many components share a generic hook. [VID 3KDrbJK25FA 50:29]

### 11.13.9 The hook catalogue: `sys_ux_theme_property` and `sys_ux_theme_property_schema`

`sys_ux_theme_property` lists theme hooks with display names. It holds data about hooks, not the values of a theme. The instance has 2255 rows. Scope `sn_themes` owns 2253 of them. The navigator module is "Now Experience Framework > Theme Properties". [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_theme_property.name` | Name | string, mandatory | The hook ID | `now-display-type--font-weight` [PDI] |
| `sys_ux_theme_property.display_name` | Display name | string, read-only | A readable name | `Display Type - Font Weight` [PDI] |
| `sys_ux_theme_property.namespace` | Namespace | string | The component or group | `display-type` [PDI] |
| `sys_ux_theme_property.custom_property` | CSS custom property | string | The key to use in theme JSON | `--now-display-type--font-weight` [PDI] |
| `sys_ux_theme_property.variable` | SCSS variable | string | The SCSS name | `$now-display-type--font-weight` [PDI] |
| `sys_ux_theme_property.default_value` | Default value | string | The built-in value | `normal` [PDI] |
| `sys_ux_theme_property.schema` | Schema | reference to `sys_ux_theme_property_schema` | The value kind | `font-weight` [PDI] |
| `sys_ux_theme_property.inherits` | Inherits | reference to `sys_ux_theme_property` | The hook that gives the value when this hook is not set | `Opacity - Less` [PDI] |

Fill counts: `custom_property` on 2200 rows, `variable` on 2246, `default_value` on 649, `inherits` on 1606. [PDI]

The largest namespaces: `color` 230, `highlighted-value` 227, `button` 210, `datavis` 192, `badge` 118, `date-time` 117, `form-field` 71, `global` 37. [PDI]

Example rows: [PDI]

| `name` | `schema` | `inherits` |
|---|---|---|
| `now-tabs--opacity--disabled` | `proportion` | "Opacity - Less" |
| `now-highlighted-value--primary_low--border-color` | `color` | "Color Alert - Low 3" |
| `now-badge--primary_brown--color` | not recorded | "Badge - Primary - Color" |
| `now-datavis-border--color` (scope `global`) | not recorded | "Color - Neutral 4" |
| `now-datavis-border--padding` (scope `global`) | `size` | "Global Space - Lg" |

`sys_ux_theme_property_schema` has one field, `name` (string, mandatory). It has 13 rows, all in `sn_themes`. [PDI]

| Schema `name` | Hooks that use it |
|---|---|
| `color` | 1513 |
| `proportion` | 157 |
| `size` | 129 |
| `font-weight` | 98 |
| `font-style` | 96 |
| `text-transform` | 95 |
| `font-family` | 93 |
| `scale` | 10 |
| `z-index` | 6 |
| `font-size` | 5 |
| `drop-shadow` | 5 |
| `text-wrap` | 2 |
| `text-decoration` | 1 |

Forty-five hooks have no schema. [PDI]

The 13 schema names match the 13 schema names in the theme-tools repository. [GH] [PDI] A video calls the catalogue a manually kept table that is not authoritative. [VID zuITYAOBlUU 48:18] No Share theme writes to these two tables. [SHARE] A transpiler can use the catalogue to check hook names. It does not need to write to it.

### 11.13.10 `sys_ux_theme_customization`

This table stores a named customization JSON for a theme. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `sys_ux_theme_customization.name` | string, mandatory | A name |
| `sys_ux_theme_customization.theme` | reference to `sys_ux_theme`, mandatory | The theme |
| `sys_ux_theme_customization.customization` | json | The customization data |

The instance has 1 row in scope `sn_theme_builder`: `name` = `feedback-customization-DO_NOT_DELETE`, with empty `theme` and empty `customization`. [PDI]

A ServiceNow-published app on GitHub ships one filled row. Its `theme` is "Award Management Theme". Its `customization` starts: [GH]

```json
{"colors":[{"id":"--now-color_background--primary","value":"255, 255, 255","type":"color_hook_overridden"},
           {"id":"--now-color_chrome--brand","value":"0, 86, 153","type":"color_hook_overridden"}],"feedback":[],"groupName":""}
```

The row looks like saved state of a theme editor. No source confirms which tool writes it. [UNSURE]

### 11.13.11 Applying a theme to the shell: `sys_ux_app.theme`, `m2m_app_theme` and `glide.ui.polaris.theme.custom`

Three records can name the theme of the Unified Navigation shell.

**1. The base theme.** `sys_ux_app.theme` of "Unified Navigation app shell" is Polaris. [PDI]

**2. The published themes.** `m2m_app_theme` has the label "UX Parent App Theme". One row publishes one theme for one parent app. [PDI] [DOC]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `m2m_app_theme.ux_app` | UX App | reference to `sys_ux_app`, mandatory | The parent app | `Unified Navigation app shell` [PDI] |
| `m2m_app_theme.theme` | Theme | reference to `sys_ux_theme`, mandatory | The theme | `Coral` [PDI] |
| `m2m_app_theme.order` | Order | integer, default 0 | Order of the tiles in the Preferences theme picker. The row with the lowest value is the default theme. A negative value works. | `0`, `1` [PDI] [DOC] [TEST] UIBT-61 |
| `m2m_app_theme.applicability` | Applicability | reference to `sys_ux_applicability` | An audience that decides which users get the theme | empty [PDI] |
| `m2m_app_theme.sys_domain`, `sys_domain_path`, `sys_overrides` | Domain, Domain Path, Override | domain fields | Domain separation | `global`, `/` [PDI] |

The instance has 2 rows, both in scope `global`: [PDI]

| `ux_app` | `theme` | `order` |
|---|---|---|
| Unified Navigation app shell | Coral | 0 |
| Unified Navigation app shell | Polaris | 1 |

So Coral is the default theme on this instance, and Polaris is the second choice. [PDI] [DOC]

Theme Builder adds rows to this table when it publishes a theme. The rows apply to web experiences. Mobile takes one published theme. [DOC]

A role can limit a theme. Create an audience with the role. Put the audience in `m2m_app_theme.applicability`. A user without the role falls back to another published theme. [VID BXSbZBA_5yo 38:14] Chapter 15 covers audiences.

ACL rules: all four operations need `ui_builder_admin`. [PDI]

**3. The older property.** `glide.ui.polaris.theme.custom` holds the sys_id of a `sys_ux_theme`. [DOC] [SHARE]

| Attribute of the `sys_properties` row | Value in a Share update set |
|---|---|
| `name` | `glide.ui.polaris.theme.custom` |
| `value` | `f3b9d6798787d990c45b0e99cebb35f7` (the shipped custom theme) |
| `type` | `string` |
| `ignore_cache` | `true` |
| `description` | `Override the default UI theme` |

The property does not exist by default. [SHARE] [VID AFYdrWNdE30 12:22] One trainer says the opposite: a property with a default Polaris theme sys_id already exists. [VID 0XKjy2GaOHE 14:33] The instance has no row. [PDI]

The documents call the property a legacy override. It is "only considered if the UX Parent App Themes table is empty". If the table is empty and the property is empty, "the Unified Navigation base theme is displayed". [DOC]

**A theme set alone has no effect.** A Share update set of 2022, "Servicenow default themes", was committed on dev435256 on 2026-11-28. [TEST] It holds one `sys_ux_theme` row, 8 `sys_ux_style` rows and 14 `m2m_theme_style` rows. It has no `m2m_app_theme` row and no property. The preview showed 0 problems, and 23 rows were inserted. Nothing changed on the screen, because nothing links the new theme to the shell. The author's instruction to set the property no longer applies here. So a generator must write the `m2m_app_theme` row when the theme is meant to be used. We did not add that row, because it changes the look of the instance for every user. The theme picker of the user preferences was not opened. Chapter 16, section 16.4.12, has the import.

So the order of checks for the shell is as follows. [DOC] Test UIBT-61 proved step 1. [TEST] Steps 2 and 3 are not tested, because they need an empty `m2m_app_theme` table.

1. `m2m_app_theme` rows for the parent app. The lowest applicable `order` is the default. The user can pick another row in Preferences.
2. If the table has no rows: `glide.ui.polaris.theme.custom`.
3. If the property is empty: `sys_ux_app.theme`.

On the instance, `m2m_app_theme` has two rows. So the property has no effect there. [PDI] [DOC] Test UIBT-61 confirmed it: the property with a valid theme sys_id changed nothing. [TEST] Older Share themes and older videos use only the property. They come from releases before the published-theme table was in use. [SHARE] [VID ATFPf9Kpej4 28:18]

A Share UI action sets the property with one line: [SHARE]

```js
gs.setProperty('glide.ui.polaris.theme.custom', current.getUniqueValue());
```

Test UIBT-61 created the property with a valid theme sys_id. The look did not change, because `m2m_app_theme` has rows. [TEST] One video says that the look changes as soon as the property exists, even with an empty value. [VID M1IT2sMRcYE 0:00] The test did not try an empty value or an empty `m2m_app_theme` table. [UNSURE]

**The write test: one `m2m_app_theme` row is enough.** Test UIBT-61 ran in full on 2026-11-28. [TEST] It used the custom theme "UIBM T61 Shell Theme". Each step changed one thing. The check was the answer of the theme request (section 11.13.13).

| Step | Only change | Theme served |
|---|---|---|
| 0 | none | Coral |
| 1 | `sys_properties` `glide.ui.polaris.theme.custom` = the custom theme | Coral |
| 2 | property deleted; `sys_user_preference` `glide.ui.polaris.theme` = the custom theme, written by the Table API; theme not published | Coral |
| 3 | preference deleted; `m2m_app_theme` row for the custom theme, `order` = 2 | Coral |
| 4 | step 3 plus the preference by the Table API again | Coral |
| 5 | preference deleted; `m2m_app_theme.order` = 0 (a tie with Coral) | the custom theme |
| 6 | `m2m_app_theme.order` = -1 | the custom theme |
| 7 | `order` back to 2; the theme chosen in Preferences > Theme | the custom theme |

The steps prove these rules. [TEST]

1. One `m2m_app_theme` row applies a theme to the whole Unified Navigation shell. The row needs `ux_app` = `c86a62e2c7022010099a308dc7c26022`, `theme` and `order`. It needs no property and no preference.
2. The row with the lowest `m2m_app_theme.order` is the default theme for every user with no preference.
3. `m2m_app_theme.order` is also the order of the tiles in Preferences > Theme. The tiles showed in the order 0, 1, 2, 3. At -1 the custom theme was first.
4. The property `glide.ui.polaris.theme.custom` did nothing.
5. The user preference `glide.ui.polaris.theme` beats `m2m_app_theme.order`, but only for a published theme. A published theme is a theme with an `m2m_app_theme` row.
6. The running session does not read a `sys_user_preference` row that the Table API wrote. Three tries had no effect. A choice in the Preferences dialog works at once. A new login was not tried.
7. No new login, no hard reload and no cache flush is needed. The next theme request after the write had the new theme. A normal navigation was enough.
8. An open tab keeps the old look until its next navigation or reload.

At the tie of step 5, the newer custom row won over Coral. This is one sample. Do not rely on a tie.

The whole shell changed: the header, the buttons of classic lists, and every experience with this parent app. So a script cannot switch the theme of a logged-in user with a preference row. It can change the default theme for all users with `m2m_app_theme.order`.

![The Unified Navigation shell with the custom theme "UIBM T61 Shell Theme" as the default (test UIBT-61). One `m2m_app_theme` row with `order` = -1 applied it. The header is purple and the "New" button is magenta.](../images/req-ch11-10.jpg)

The test did not cover an audience in `m2m_app_theme.applicability`, a second user, or an update set import. Every check ran as `admin`. After the test the shell was set back to Coral.

The user's choices are two user preferences: `glide.ui.polaris.theme` and `glide.ui.polaris.theme.variant`. [DOC] [TEST] The values are a `sys_ux_theme.sys_id` and a `sys_ux_style.sys_id`. The type is `string`. On every choice, the Preferences dialog deletes both rows and inserts new ones. With the default variant, the variant row has an empty value (test UIBT-60). [TEST]

The videos show one problem. With exactly one published custom theme and no variant, Preferences shows no Theme tab. A second published theme, such as Polaris, brings the tab back. [VID BXSbZBA_5yo 33:30] Our tests did not cover this case. With four published themes, a theme with no variant still had a tile (tests UIBT-60 and B1-19). [TEST]

Other parent apps have their own namespace. The hint on `sys_ux_app.user_preference_namespace` implies names such as `glide.ui.udc.theme.variant` for the Unified Developer App Shell. Test UIBS-23 saw this row. [TEST] The light or dark choice of UI Builder writes `sys_user_preference` `glide.ui.udc.theme.variant`. Dark is `b628a1d278730210f8771243c40be6be`, a `sys_ux_style` row named "Dark" with `type` `variant`. Light is the row with an empty value. The dialog says the choice holds "across builders".

### 11.13.12 Applying a theme to one experience: `m2m_app_config_theme`

`m2m_app_config_theme` has the label "UX App Theme". One row assigns a theme to one experience through its `sys_ux_app_config` row. The instance has 52 rows. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `m2m_app_config_theme.ux_app_configuration` | UX App Configuration | reference to `sys_ux_app_config` | The experience settings row | `Service Operations Workspace` [PDI] |
| `m2m_app_config_theme.theme` | Theme | reference to `sys_ux_theme` | The theme | `Service Operations Workspace Theme` [PDI] |
| `m2m_app_config_theme.order` | Order | integer, default 0 | The row with the lowest value gives the theme. The other rows are not used (section 11.13.5). | `0`; `1` on one row [PDI] [TEST] UIBT-63 |
| `m2m_app_config_theme.applicability` | Applicability | reference to `sys_ux_applicability` | An audience for the theme | empty on all 52 rows [PDI] |

The table is domain separated. It has `sys_domain`, `sys_domain_path` and `sys_overrides`. [GH] [PDI] The dictionary does not make `ux_app_configuration` or `theme` mandatory. [PDI]

Real rows on the instance: [PDI]

| `ux_app_configuration` | `theme` |
|---|---|
| Service Operations Workspace | Service Operations Workspace Theme |
| Asset Workspace App Config | Asset Workspace Theme |
| CMDB Workspace App Config, Service Graph Workspace, Request App Workspace | Base Agent Workspace theme |
| UI Builder App Config, AES App Config, Creator Studio App Config, Decision Builder Config, Diagram App Config, Service Catalog Builder, Table builder, Role Builder App Config, Spoke Builder App Config, Notification Builder App Config, IntegrationHub Designer App config, WS New Asset Creation Config | ServiceNow developer, tools and admin theme |
| Subscription Management, Upgrade Management Guided Setup Pages | Polaris |
| Platform Editing SNS | Coral (order 0) and Polaris (order 1) |
| SOW Admin Center | SOW Admin Center |
| PO Config | Process Mining theme |

Eighteen rows have an empty `theme`. Examples are Knowledge Center (2 rows), ITOM Infra Services Workspace, Platform Analytics workspace, Security Center Monitoring, Trigger designer and Upgrade Management. One row points at the missing theme `4b862f9d...`. [PDI]

A workspace in a community repository also ships a row with an empty `theme`. [GH] So a join row with no theme is common.

Two more exports point at UI Builder as the writer. In a GitHub workspace export, the row has `order` = `0`, an empty `theme` and an empty `applicability`. Its creation time is the same second as the `chrome_toolbar` page property. The author had just saved the side navigation in the experience settings. [GH] A GitLab export from December 2025 has the same row shape. [GH] Test B1-16 proved it on UI Builder 30.1.12. [TEST] The first Save of the Experience settings page inserted one `m2m_app_config_theme` row with `ux_app_configuration` = the experience, an empty `theme` and `order` = 0.

**A settings Save rewrites this row only when its `theme` is empty.** Test B1-16 saved the Experience settings four times. The row had no theme. Each later Save deleted the `m2m_app_config_theme` row of the experience and inserted a new row with an empty `theme`. The update records show four inserts and three deletes. It did not matter what the Save changed: an alert option, a side navigation item, notifications or global search. Test UIBT-F1 then ran the case that was missing. [TEST] It inserted a row with `theme` = "UIBM T62 Theme" for the experience "UIBM TW10" and saved the settings twice. The row stayed the same row: same sys_id, `theme` still set, `sys_mod_count` 0, no DELETE in `sys_update_xml`. So a settings Save does not remove a theme that an author or a transpiler put on this row. The earlier warning in this book was too wide. Limits: one experience, the Workspace App Shell, two Saves. The "Branding and theming" section shows the theme as read-only text ("Coral"), with a button **Theme Builder**. It says: "Changing the theme will impact all experiences that share the same app shell".

A transpiler can write the row with an empty `theme`, or leave the row out. Both forms exist in real apps. [GH] [PDI] The builder adds the empty row at the first settings Save in any case (test B1-16). [TEST]

A Share workspace uses the audience field: [SHARE]

```
ux_app_configuration = 704a90da2f4121101dc093acf699b64c (Dashboard and Reports Manager Config)
theme = dd4a90dabe412110c5835c7888162ec5 (Light Theme)   order = 0
applicability = 954a90da5e4121103dee4ba0013ad7c5 (display "Public")
```

A second row binds "Starter Workspace Theme" with an empty `applicability`. So one experience can have one theme for one audience and another theme for the rest. [SHARE]

In UI Builder, the path is the experience settings, section "Branding and theming". [VID NXf4ynzcjXU 11:00] From the record side, the path is the registry row, then UX App Configuration, then the Themes related list. [VID 3KDrbJK25FA 25:22]

The rule is one theme per experience per user. A theme cannot differ by page variant or by URL. [VID 3KDrbJK25FA 27:52]

The instance reads this row only when the page has an empty parent app (tests UIBT-62 and UIBT-63, section 11.13.13). [TEST] Tests UIBT-62 and UIBT-63 wrote the row with `ux_app_configuration`, `theme` and `order` = `0`. The instance stored it as sent. [TEST]

### 11.13.13 Which theme wins inside the shell

An experience inside the Unified Navigation shell can have two theme sources. The parent app gives one. Its own `m2m_app_config_theme` row gives another. Service Operations Workspace is an example. Its row names "Service Operations Workspace Theme". Its parent app publishes Coral and Polaris. [PDI]

No record states which source wins. [PDI] Tests UIBT-62 and UIBT-63 settled it on dev435256: the parent app wins. [TEST] The end of this section gives the cause. The other sources say this:

| Statement | Evidence |
|---|---|
| "If you have a theme set for an experience that is different from the parent app, the parent app's theme wins." | [VID QjHOqdHRybk 27:46] |
| Only one theme applies to an instance. With Next Experience on, that theme also applies to configurable workspaces. | [VID GfCCcR7gVoI 20:55] |
| The theme "cascades" into configurable workspaces. | [VID zuITYAOBlUU 45:49] |
| A theme per workspace is not directly supported. Use audiences on theme style rows, or domains. | [VID enjB3abGMjs 42:00] |
| The compositional theme is the usual case. The exceptions are experiences with no parent app, or with an app shell other than the Breadcrumb App Shell or the Agent Workspace App Shell. | [DOC] |
| In Workspace Builder, a workspace theme can be picked "only if Polaris isn't enabled for the instance". | [DOC] |

The statements agree on the main point: inside the shell, the shell theme wins. The `m2m_app_config_theme` row matters for an experience with no parent app, and when Next Experience is off.

Test UIBT-62 supports the main point. [TEST] It wrote a `sys_ux_theme` row and an `m2m_app_config_theme` row for a workspace inside the Unified Navigation shell. The instance stored both rows as sent. No style changed after several full reloads. The computed value of `--now-color--primary-1` stayed `0,128,163`. The page HTML reports `resolvedThemeId` = `fad87d2ca304121029a4d1aed31e610f`. That is Coral, the `m2m_app_theme` row with `order` = `0` of the shell. The HTML holds neither our theme sys_id nor the Default theme sys_id.

A follow-up on 2026-11-28 and test UIBT-63 found the cause. The result is not a cache effect. [TEST] The paragraphs after the JSON give the detail. Tests UIBT-61 and B1-19 later covered themes built from `sys_ux_style` rows, as shell themes. [TEST] No test covered a style-built theme on `m2m_app_config_theme`. [UNSURE]

The theme row of test UIBT-62 had `parent` = Default (`a309795273230010fd843c78caf6a724`). Its `theme` field held this flat JSON.

```json
{
  "--now-color--primary-0": "255, 235, 205",
  "--now-color--primary-1": "200, 30, 120",
  "--now-color--primary-2": "160, 20, 95",
  "--now-color--primary-3": "110, 10, 65",
  "--now-button--border-radius": "14px",
  "--now-card--border-radius": "14px"
}
```

The Service Operations Workspace Theme holds only spacing hooks. The Polaris and Coral styles do not need those 16 hooks to draw colours. No source says whether the shell theme and the experience theme merge. On dev435256 they do not merge inside the shell: the page loads the theme of the parent app only (see below). [TEST]

**The cause: the theme request names the parent app.** [TEST] Every page loads one theme stylesheet. The request is one URL; it is shown here on three lines.

```text
/$uxappimmutables.do?sysparm_request_type=ux_theme
  &sysparm_app_config_sys_id=<app config>&sysparm_app_sys_id=<parent app>
  &sysparm_page_registry=<registry>&uxpcb=<cache key>&deviceAdaptiveStyles=true
```

`sysparm_app_sys_id` holds `sys_ux_page_registry.parent_app`. When `parent_app` is set, the instance serves the theme of the parent app. When `parent_app` is empty, the instance serves the theme of the `m2m_app_config_theme` row.

The follow-up of test UIBT-62 shows both sides with the same rows. [TEST]

- For the test workspace the parent app is `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell). The URL as the page sends it returns 530 KB of CSS with `--now-color--primary-1:0,128,163`. That is Coral.
- The same URL with an empty `sysparm_app_sys_id` returns 100 KB of CSS with `--now-color--primary-1:200, 30, 120` and a border radius of `14px`. These are the values of "UIBM T62 Theme".
- The answer is the same with and without the cache key `uxpcb`. A hard reload of the page changes nothing. So no cache hides the theme. The follow-up ran no cache flush.
- No URL form opened the workspace outside the frame. The forms tried include `sysparm_embed=true`, `sysparm_use_polaris=false` and `sysparm_nostack=true`.

Stock workspaces behave the same. Service Graph Workspace, CMDB Workspace and Request App Workspace each have an `m2m_app_config_theme` row for "Base Agent Workspace theme". Their pages also report `resolvedThemeId` = Coral. [PDI] So this is the normal state of a workspace inside the Unified Navigation shell. It is not a fault of the test rows.

Test B1-19 repeated the check with a custom shell theme. [TEST] With "UIBM B119 Merge Theme" as the shell theme, the test workspace of UIBT-62 got that theme. The answer held no value of "UIBM T62 Theme". After the restore the same page got Coral again. So the theme of the parent app wins, whatever the shell theme is. The result does not depend on Coral.

Test UIBT-63 made two new experiences with the same theme, "UIBM T63 Theme". The theme had green `--now-color--primary-0` to `-3` values, two border radius hooks of 14px and a logo. [TEST]

| Shell | `parent_app` | What the page showed |
|---|---|---|
| Workspace App Shell | `c4b650c2c702201072b211d4d8c260a4` (UXR Base Unified App), filled by the insert | Outside the Unified Navigation frame. No styles at all. `uxGlobals.theme` was empty. No logo. |
| Workspace App Shell | empty, by a PATCH | Inside the Unified Navigation frame. `resolvedThemeId` = Coral. No logo. |
| Portal App Shell (Deprecated) | UXR Base Unified App, filled by the insert | The same as the first row: an empty theme. |
| Portal App Shell (Deprecated) | empty, by a PATCH | The page alone. `uxGlobals.theme.name` = "UIBM T63 Theme". `--now-color--primary-1` = `0, 130, 60`. `--now-button--border-radius` = `14px`. The logo shows. |

So three rules hold on UI Builder 30.1.12. [TEST]

1. A theme from `m2m_app_config_theme` shows only when the page is served with an empty parent app. A logo follows the same rule.
2. The app "UXR Base Unified App" has no theme. A page with that parent app has no styles.
3. A Workspace App Shell experience with an empty `parent_app` is still served inside the Unified Navigation frame, with the shell theme. The stock experience "PA New Model Experience" shows the same. [PDI]

**A theme of one experience leaves the shell alone.** [TEST] Test PV110-T9 linked a theme with one `m2m_app_config_theme` row to a Portal App Shell experience with an empty `parent_app`, on both paths. The two rows of `m2m_app_theme` and the shell colours (`0,128,163` and `3,45,66`) were the same before and after. Another Portal App Shell experience without a theme of its own was not looked at. [UNSURE]

Two stock experiences use their own theme this way: "Document Permalink" (`/now/documents`, Portal App Shell) and "NOW Form Builder Preview" (`/now/preview/form`). [PDI] Chapter 3, section 3.4, describes the business rule that fills `parent_app` on insert.

### 11.13.14 Walk-through: how Vega extends Polaris

Vega is the shipped theme "Default Vega theme for Builders". Its scope is `sn_ui_builder`. [PDI]

![The Vega theme: a parent theme, reused styles at order 0, and one override style at order 100.](../diagrams/ch11-vega.svg)

| Record | Field | Value |
|---|---|---|
| `sys_ux_theme` `5d60688a53d21110aae2ddeeff7b1263` | `name` | `Vega` |
| | `description` | `Default Vega theme for Builders` |
| | `active` | `true` |
| | `parent` | Polaris (`31bf91ae07203010e03948f78ad30095`) |
| | `theme` | the three seed colours from section 11.13.3 |
| `m2m_theme_style`, 5 rows, `order` 0 | `style` | Polaris Colors a197a381, Shape and Form fc482381, Typography a60c45a5, Imagery eca03055, Dark e09ef7ae |
| `m2m_theme_style`, 1 row, `order` 100 | `style` | Vega Overrides 8032f992 |
| `sys_ux_style` 8032f992 | `type`, `style` | `core`, `{"base": {...the same three seed colours...}}` |

All six join rows belong to `sn_ui_builder`. [PDI]

Vega does not link Spacing, Motion, the UI16 compatibility style or Mobile Colors Default. Those probably come from the parent chain. No record states the merge order. [UNSURE]

So a child theme on this instance has three parts: [PDI]

1. `sys_ux_theme.parent` points at Polaris.
2. `m2m_theme_style` rows reuse the base styles that the theme wants.
3. One small `sys_ux_style` holds only the changed hooks. Its join row has a higher `order`.

"IAR Configuration Workspace Theme" follows the same pattern. It replaces Colors with its own full style "IAR Colours". That style has 29 seeds, such as `"--now-color--primary": "79,82,189"`, `"--now-color_selection--primary": "0,123,88"` and `"--now-color--link": "60,89,231"`. [PDI]

The older pattern is a chain of inline themes. "Asset Workspace Theme" (`theme` = `{ }`) extends "Base Agent Workspace theme" (32 inline hooks and a `header_logo` asset). That theme extends "Default" (1795 inline hooks and 8 font links). [PDI]

### 11.13.15 Real themes from Share

We read six theme projects from ServiceNow Share and one from GitHub. We did not import any of them. [SHARE] [GH]

| Short name | `sys_ux_theme` | `sys_ux_style` | `m2m_theme_style` | Other records |
|---|---|---|---|---|
| "Servicenow UI16 Themes" | 1 | 8 variant | 15 (14 insert, 1 delete) | none |
| "Polaris Theme Pack" | 1 | 8 variant | 14 | `sys_properties` 2 |
| "UI22 Classic Themes" | 1 | 5 core, 11 variant | 21 | none |
| "Now Red Dark" | 0 | 1 variant | 1, to stock Polaris | none |
| Theme generator "Basic Configuration Polaris" | 0, rows made at run time | 0 | 0 | 3 properties, a business rule, an event, a script action |
| Workspace "Dashboards Reports Manager" | 2 | 4 core | 4 | `m2m_style_asset` 17, `sys_ux_theme_asset` 1, `sys_ux_theme_m2m_asset` 1, `m2m_app_config_theme` 3 |
| GitHub theme "DaleNow" | 1 | 24 | 24 | `m2m_style_asset` 40, `sys_ux_theme_asset` 24 |

All Share shell themes are in `sys_scope` = `global` and `sys_domain` = `global`. No file ships a `sys_user_preference` row or a UI script for theming. [SHARE]

**A whole custom shell theme ("Polaris Theme Pack").** [SHARE]

```
sys_ux_theme:  name = Polaris Theme Pack   active = true   parent = (empty)   theme = (empty)
               description = A selection of coloured themes for users to pick from
               sys_id = f3b9d6798787d990c45b0e99cebb35f7   sys_scope = global   sys_domain = global   sys_domain_path = /
```

The theme row leaves `parent` and `theme` empty. All content is in styles. It links the stock Polaris core styles at order 0. It links its own variants at order 100, 200 and so on up to 800. It ships `glide.ui.polaris.theme.custom` with the theme sys_id. It also ships `glide.ui.polaris.dark_themes_enabled` = `true`. [SHARE]

The stock rows that such themes link by sys_id: [SHARE] [PDI]

| Stock record | sys_id |
|---|---|
| Theme `Polaris` | `31bf91ae07203010e03948f78ad30095` |
| Theme `Default` | `a309795273230010fd843c78caf6a724` |
| Theme `Base Agent Workspace theme` | `c012213bc39b10101d590cf06e40dd32` |
| Style `Colors` | `a197a38107b03010e03948f78ad30059` |
| Style `Typography` | `a60c45a507203010e03948f78ad300c0` |
| Style `Shape and Form` | `fc48238107b03010e03948f78ad30079` |
| Style `Imagery` | `eca0305507b03010e03948f78ad3009c` |
| Style `UI16 Dashboard Visualization Compatibility` | `883625aa53213010e1f7ddeeff7b1299` |
| Style `Dark` | `e09ef7ae07103010e03948f78ad3002c` |
| Style `Mobile Colors Default` | `d9e451f75bc11110848b28582d81c788` |

The first eight characters of each stock style sys_id match the instance. [PDI] So these sys_ids are the same on every instance that we saw. A transpiler can hard-code them, as the Share authors do. [SHARE]

**One variant added to stock Polaris ("Now Red Dark").** The update set has two records: one `sys_ux_style` of type `variant` and one `m2m_theme_style` row to the stock theme Polaris. It ships no property. [SHARE] This is the smallest theme change.

**A theme built by script (the theme generator).** Three colour properties hold the input: `custom.polaris.theme.primary` = `#0035a8`, `custom.polaris.theme.secondary` = `#cf0d00` and `custom.polaris.theme.neutral` = `#00b12e`. Their `type` is `color`. A business rule on `sys_properties` queues the event `polaris.update.theme`. A script action then writes the records: [SHARE]

```js
var ux = new GlideRecord('sys_ux_style');
ux.name = "My Company Theme"; ux.style = JSON.stringify(style); ux.type = 'variant';
var styleInsertedRecord = ux.insert();
var theme = new GlideRecord('m2m_theme_style');
theme.theme = '31bf91ae07203010e03948f78ad30095'; // Add to Polaris Theme
theme.style = styleInsertedRecord;  theme.insert();
// then: sys_user_preference  name = 'glide.ui.polaris.theme.variant', system = true, value = <style sys_id>
```

The script writes three rows: a style, a join row, and a system default preference. The style JSON is shape (c) in section 11.13.4. [SHARE]

**Order values in the Share themes.** [SHARE]

| Theme | Stock core styles | Own core styles | Variants |
|---|---|---|---|
| "Servicenow UI16 Themes" | 0 | none | 0 |
| "Polaris Theme Pack" | 0 | none | 100 to 800 |
| "UI22 Classic Themes" | 0 | 0, 1 or 10 | 20 |

In "UI22 Classic Themes", the default colour style "La Jolla" is a core style at order 10. It sits above the stock styles at order 0. That fits the rule that a higher order wins. [SHARE] One video says that order on variant rows "doesn't matter". [VID 1CEXKORgWXE 1:43] Another source reads the variant order as the picker order. [SHARE] [UNSURE]

The author of "UI22 Classic Themes" notes how to change the default: change "La Jolla" to `variant` and another style to `core`. [SHARE]

**Hooks that the Share themes use.** The `base` object uses 52 distinct hooks over all files. The common ones are: [SHARE]

- `--now-color--neutral`, `--now-color--primary`, `--now-color--secondary`
- `--now-color--interactive`, `--now-color--link`, `--now-color--focus`
- `--now-color_selection--primary`, `--now-color_selection--secondary`
- `--now-color_alert--critical`, `--high`, `--warning`, `--moderate`, `--info`, `--positive`, `--low`
- `--now-color_surface--brand`, `--now-color_chrome--brand`, `--now-color_chrome--divider`
- `--now-color_grouped--blue`, `--brown`, `--gray`, `--green`, `--green-yellow`, `--magenta`, `--orange`, `--pink`, `--purple`, `--teal`, `--yellow`

A full-palette variant has 217 colour hooks in `properties`. The shade counts are: [SHARE]

| Hook pattern (N = shade index) | Shades |
|---|---|
| `--now-color--neutral-N` | 0 to 21 |
| `--now-color--primary-N`, `--now-color--secondary-N`, `--now-color--link-N` | 4 each |
| `--now-color--interactive-N`, `--now-color_selection--primary-N`, `--now-color_selection--secondary-N` | 5 each |
| `--now-color--focus-N` | 3 |
| `--now-color_alert--<level>-N` for 7 levels | 6 each |
| `--now-color_grouped--<colour>-N` for 11 colours | 6 each |
| `--now-color_chrome--brand-N`, `--now-color_chrome--divider-N` | 11 each |
| `--now-color_surface--brand-N`, `--now-color_surface--divider-N`, `--now-color_surface--neutral-N` | 6 each |
| `--now-color_background--<level>`, `--now-color_border--<level>`, `--now-color_divider--<level>`, `--now-color_text--<level>` | no shade |
| `--now-color_brand--neutral`, `--primary`, `--secondary`; `--now-color_focus-ring`; `--now-color_focus-ring_shadow` | no shade |

"Polaris Theme Pack" adds nine component hooks to that palette: `--now-tabs--border-color--active`, `--hover` and `--selected`; `--now-tabs--color--hover` and `--selected`; `--now-button--secondary--color`; `--now-button--secondary--border-color`; `--now-unified-nav_menu-item--color`; `--now-unified-nav_menu-subitem--color`. [SHARE]

Over all Share files, `properties` uses 1960 distinct hooks. The largest families are highlighted 225, button 219, datavis 190, badge 116, alert 94 and unified 93. [SHARE]

**Traps in the Share data.** Each one is a good negative test. [SHARE]

| Trap | Detail |
|---|---|
| Hooks without the `--now-` prefix | `--unified_nav-input--background-color`, `--unified_nav-input--border-color`, `--unified_nav-input--color` and three more |
| Typing mistakes shipped as keys | `-now-color_selection--primary` with one hyphen, and one key that starts with a hyphen and a long dash |
| A dangling style reference | "Polaris Theme Pack" links style `e1dbd63d8787d990c45b0e99cebb3500` ("Polaris - Default"). The style is not stock and not shipped. |
| A delete action | "Servicenow UI16 Themes" holds one `m2m_theme_style` with `action = DELETE` next to a new insert |
| Old display values | A join row shows "Clean" for a style that is now named "Cobalt Contrast UI" |
| Free white space | Tabs, blank lines and spaced triplets such as `"136, 0, 115"` all ship |

No source says whether the platform ignores the misspelled keys. [UNSURE]

**A workspace theme with a logo and fonts ("Dashboards Reports Manager").** This theme uses the older inline `theme` field plus four core styles made by a builder tool. [SHARE]

| `sys_ux_style.name` | `type` | Hooks | Sample |
|---|---|---|---|
| `Colors` | core | `base` 52, `properties` 1277 | `"--now-container--border-color": "--now-color_border--tertiary"` |
| `Typography` | core | 349 | `"--now-display-type--primary--font-weight": "600"` |
| `Shape and Form` | core | 206 | `"--now-actionable--border-radius": "8px"` |
| `Imagery` | core | 0 | `{"properties":{}}` |

Its logo is one `sys_ux_theme_asset` row (`name` = `now-logo-dark`, `category` = `image`) with the attachment. One `sys_ux_theme_m2m_asset` row links it to "Light Theme" with `{ "position": "header_logo" }`. [SHARE]

**The same template on GitLab.** One GitLab export from 2022 holds the same two theme names. It is an App Engine Studio app with two experiences. It ships 9 `sys_ux_theme` rows, 5 `sys_ux_theme_asset` rows and 5 `sys_ux_theme_m2m_asset` rows. [GH]

| `sys_ux_theme.name` | Rows | `parent` |
|---|---|---|
| `Light Theme` | 5 | Default (`a309795273230010fd843c78caf6a724`) |
| `Starter Workspace Theme` | 4 | Base Agent Workspace theme (`c012213bc39b10101d590cf06e40dd32`) |

The export also holds delete records for seven experiences. So some of these theme rows belong to experiences that the author deleted. The builder did not remove the theme rows. [GH]

No GitLab repository that we found ships a `sys_ux_style` row. All style examples in this chapter come from the instance, from Share and from GitHub. [GH]

### 11.13.16 The colour model and generators

**One key for the primary button.** [TEST] In the prompt v1.1 rerun of test T9 (2026-11-29), a theme for one Portal App Shell experience set only `--now-color--primary-1` (`0, 121, 107`) and `--now-canvas-header-container--background-color` (`38, 50, 56`). The primary button was `rgb(0, 121, 107)` and the header `rgb(38, 50, 56)`, on both paths. The Coral theme of the platform shell was the same before and after. The detail is in `tests/prompt-v1.1/results-T9.md`.


The theme-tools repository holds a colour generator. It shows how seed colours become scales. ServiceNow does not publish the platform's own algorithm. So this is a model and not the product code. [GH] [VID enjB3abGMjs 13:55]

| Group | Hook prefix | Scale indexes |
|---|---|---|
| Neutrals | `now-color--neutral` | 0 to 21. 0 is white and 21 is black. |
| Primary, secondary | `now-color--primary`, `now-color--secondary` | 0 to 3 |
| Selection, interactive | `now-color_selection--primary`, `now-color_selection--secondary`, `now-color--interactive` | 0 to 4 |
| Link, focus | `now-color--link`, `now-color--focus` | start at 1 |
| Brand | `now-color_brand--neutral`, `--primary`, `--secondary` | one colour, no index |
| Surface | `now-color_surface--neutral`, `--divider`, `--brand` | 1 to 6 |
| Chrome (the header) | `now-color_chrome--brand`, `now-color_chrome--divider` | 0 to 10 |
| Secondary navigation (workspace toolbar) | `now-color_secondary-nav--brand`, `--divider` | 0 to 10 |
| Alert | `now-color_alert--critical`, `high`, `warning`, `moderate`, `info`, `positive`, `low` | 0 to 5 |
| Grouped | `now-color_grouped--<11 colours>` | 0 to 5 |

The generator builds lighter steps by mixing the base colour toward white. It builds darker steps by mixing toward black. [GH]

The rest of this section gives the generator rules in detail. A transpiler needs them to build a whole palette from two or three colours. All of it comes from the repository code. [GH]

![How the theme-tools generator turns three input colours into a palette. The dashed edge shows where the page code and the library code differ.](../diagrams/ch11-colour-generation.svg)

**The base position on each scale.** Each scale has one index that holds the seed colour itself: [GH]

| Scale | Hook that holds the seed colour |
|---|---|
| Neutrals | `--now-color--neutral-11` |
| Primary, secondary | `--now-color--primary-1`, `--now-color--secondary-1` |
| Selection, interactive | `--now-color_selection--primary-2`, `--now-color_selection--secondary-2`, `--now-color--interactive-2` |
| Link, focus | `--now-color--link-2`, `--now-color--focus-2` |
| Surface brand | `--now-color_surface--brand-6` |
| Chrome | `--now-color_chrome--brand-5`, `--now-color_chrome--divider-5` |
| Alert, grouped | `--now-color_alert--<level>-2`, `--now-color_grouped--<colour>-2` |

**The scale algorithm.** The function is `generateColorScale` in `lib/generate-colors-s/index.js`. The site names it "Color Generator Algo V1". [GH] The Share style key `colorGenerationVersion` = `"V1"` in section 11.13.4 may refer to it. [UNSURE]

1. A lighter step mixes the base colour toward `#ffffff`. Step `i` uses the weight `(i+1) * lightPercentage / lightVariations`.
2. A darker step mixes the base colour toward `#000000`. It uses `darkPercentage / darkVariations` in the same way.
3. The mix works per colour channel: `round(c2 * ratio + c1 * (1 - ratio))`.
4. `includeEnds` adds pure white and pure black at the two ends.
5. The output runs from the lightest colour to the darkest. The names are `--<hook>-<startIndex + i>`.
6. `isReverse` turns the order around. The dark mode scales use it.
7. `totalVariations` fixes the length of the scale. Then the lightness of the base colour decides its index. A light brand colour lands near index 0. A dark brand colour lands near the end.

The settings per scale, from `color-gen-configs.js`: [GH]

| Scale | Light share / steps | Dark share / steps | Other settings |
|---|---|---|---|
| `neutrals` | 0.95 / 10 | 0.9 / 9 | `startIndex` 0, `includeEnds` true. The result has 22 colours. |
| `lightPrimary`, `lightSecondary` | 0.74 / 1 | 0.65 / 2 | `totalVariations` 4 |
| `darkPrimary`, `darkSecondary` | 0.6 / 2 | 0.7 / 1 | `isReverse` true |
| `chromeBrand`, `secondaryNavBrand` | 0.99 / 5 | 0.81 / 5 | `totalVariations` 11 |
| `chromeDivider`, `secondaryNavDivider` | 0.92 / 5 | 0.86 / 5 | `totalVariations` 11. The code first lowers the saturation of the base to 5 or less. |
| Selection primary | 0.85 / 2 | 0.5 / 2 | 5 colours |
| Selection secondary | 0.74 / 2 | 0.65 / 2 | |
| Interactive | 0.74 / 2 | 0.7 / 2 | |
| Link | 0.32 / 1 | 0.63 / 2 | `startIndex` 1, 4 colours |
| Focus | 0.3 / 1 | 0.63 / 1 | `startIndex` 1, 3 colours |
| Surface neutral | 0.95 / 6 | none | Starts from neutral-4. The base is removed. |
| Surface divider | 0.9 / 6 | none | Starts from neutral-8 |
| Surface brand | 0.9 / 5 | none | |

The neutral base is a grey with a little of the brand colour. The function `getNeutralBaseColorsFromBrandPrimaryHex` keeps the hue of the brand primary colour. It limits the saturation to 5 and sets the lightness to 35. [GH]

Some hooks are single colours at fixed positions on the neutral scale. Section 11.13.6 gives the positions for light and dark mode. A second data file adds these positions for the light mode: [GH]

| Hook | Position |
|---|---|
| `--now-color_divider--primary`, `--secondary`, `--tertiary` | neutral-7, neutral-5, neutral-3 |
| `--now-color_background--tertiary` | neutral-2 |
| `--now-color_focus-ring_shadow` | neutral-0 |
| `--now-datavis_color--primary` | neutral-0 |
| `--now-datavis_color_chart--primary`, `--secondary`, `--tertiary` | neutral-2, neutral-4, neutral-7 |

The colour at index 10 of the neutral scale seeds the two secondary navigation scales, unless the author sets them by hand. [GH]

**"Auto Generate Colors".** This tool on the site builds a full palette from three inputs: Brand Neutral, Brand Primary and Brand Secondary. [GH]

| Generated slot | Source |
|---|---|
| `primary`, `interactive`, `chromeBrand`, `brandPrimary` | Brand Primary |
| `secondary`, `selectionPrimary`, `surfaceBrand`, `brandSecondary` | Brand Secondary |
| `selectionSecondary` | The hue of Brand Secondary at lightness 85 |
| `neutrals` and every slot that comes from neutrals | The neutral base from Brand Primary in the page code. The library function `autoGeneration()` uses Brand Neutral. The two code paths differ. |
| `chromeDivider` | The page code ends with Brand Primary. An earlier line sets the Brand Primary hue at lightness 37, and a later duplicate key overwrites it. |
| Alert colours | Fixed: critical `#FF334B`, high `#FD9700`, warning `#F0E000`, moderate `#8B6BFF`, info `#38AAF4`, positive `#51AE00`, low `#9698A4` |
| Grouped colours | Fixed: blue `#67D2E6`, brown `#D3A675`, gray `#A3ABAC`, green `#51B962`, green-yellow `#C8DA6E`, magenta `#E869BF`, orange `#FF8C72`, pink `#E080A0`, purple `#BD7AEA`, teal `#51C2C2`, yellow `#FFC651` |
| `link`, `focus` | Fixed: `#4262FE` |

The "Copy" button gives all generated `--now-color` hooks as RGB triplets. It adds the hooks for the workspace toolbar and for Unified Navigation. [GH]

**Contrast rules.** The tools use the relative luminance formula of WCAG (Web Content Accessibility Guidelines). The thresholds in the code are: [GH]

| Content | Level AA | Level AAA |
|---|---|---|
| Normal text | 4.5 | 7 |
| Large text | 3 | 4.5 |
| Non-text content | 3 | not given |

**Dynamic colour mapping for the navigation.** The folder `lib/dynamic-color-mapping/` picks the colours of items that sit on a navigation background. A map file is a tree. A background hook is the parent. The hooks on top of it are the children. The function `mapColors` walks the tree with four kinds of rule: [GH]

| Rule | Keys of the node | Result |
|---|---|---|
| Direct | A string, or `{value}`. The text `INITIAL_COLOR` means the background of the parent. | The node gets that value. |
| Contrast ratio | `{comparisonValue, threshold, pass, fail}` | The node gets `pass` when the contrast with the background reaches `threshold`. If not, it gets `fail`. |
| Direct compare | `{is, then, otherwise}` | The node gets `then` when the background equals `is`. |
| Offset | `{scale, offset, targetScale}` | The node gets the colour that is `offset` steps away on the scale. |

Results for the Unified Navigation header: [GH]

| Hook | Rule |
|---|---|
| Header background | Starts from `--now-color_brand--primary` |
| `--now-unified-nav_header--color` | `--now-color--neutral-21` (black) when it reaches 4.5:1 on the header. If not, `--now-color--neutral-0` (white). |
| `--now-unified-nav_favorite-icon--color` | `--now-color_grouped--yellow-1` or `--now-color_grouped--yellow-5`, by a 3:1 test |
| `--now-unified-nav_contextual-app-pill--border-color` | `--now-color_chrome--divider-1` or `--now-color_chrome--divider-10` |
| `--now-unified-nav_nav-menu-trigger--color--hover` | The same pass and fail pattern |
| Menu panel | Mapped on the background `255,255,255` |

Results for the workspace toolbar: the mapping starts from `--now-color_secondary-nav--brand-2`. It sets `--now-toolbar-nav--background-color-start` and `--now-toolbar-nav--background-color-end`. It sets the hover and active backgrounds of `--now-canvas-toolbar-button` two steps away on the brand scale. It sets `--now-canvas-toolbar-button--color` to black or white by a 3:1 test. [GH]

An older function, `getNavHooksFromBrandPrimary`, picks the base index on the chrome scale from the lightness of the brand primary colour. It uses bands of about 9 points. Lightness 91 to 100 gives index 0. Lightness 46 to 54 gives index 5. Lightness 0 to 8 gives index 10. [GH]

So a header text colour is not a free choice in this model. The contrast test on the header background decides it. A transpiler that sets a header background should run the same test. [GH]

**The Polaris mapping layer.** The repository ships three theme files: `Initial` (2047 keys), `Polaris` (1823 keys) and `Polaris Dark` (2043 keys). The `Polaris` file holds no palette keys. Of its 1823 values, 1465 are references to other hooks, 132 are RGB triplets and 226 are other literals. So it maps component hooks and category hooks to the colour hooks. The palette comes from the generator. [GH]

Literal values in that file: [GH]

| Hook | Value |
|---|---|
| `--now-font-family` | `Lato, Arial, sans-serif` |
| `--now-display-type--header-primary--font-family` | `Cabin, Arial, sans-serif` |
| `--now-actionable--border-radius`, `--now-container--border-radius` | `4px` |
| `--now-form-control--border-radius` | `2px` |
| `--now-opacity--least`, `--now-opacity--less` | `0.1`, `0.25` |

The instance agrees on two of these values. The Polaris Typography style links the font Lato. The Polaris Shape and Form style has `"--now-actionable--border-radius": "4px"`. [PDI]

The default Polaris seed colours in the repository are: neutrals `#4F5664`; primary, secondary and interactive `#4F52BD`; brand secondary and chrome brand `#302F4B`; chrome divider `#2A2941`; link and focus `#3C59E7`. [GH] The instance agrees on the primary: Polaris "Colors" has `"--now-color--primary-1": "79,82,189"`, which is `#4F52BD`. [PDI]

Header defaults in the repository data: [GH]

| Hook | Default |
|---|---|
| `--now-unified-nav_header--background-color` | `--now-color_chrome--brand-10` |
| `--now-unified-nav_header--color` | `--now-color--neutral-0` |
| `--now-unified-nav_menu--background-color` | `--now-color_chrome--brand-5`, with alpha `0.9` |
| `--now-unified-nav_favorite-icon--color` | `--now-color_grouped--yellow-1` |

The instance has the same first two values in Polaris "Colors". [PDI]

So the smallest way to recolour the header is one hook: `--now-unified-nav_header--background-color`, or the seed `--now-color_chrome--brand`. [GH] [VID zuITYAOBlUU 22:15] This holds for the Unified Navigation header only.

**A portal page reads another hook.** [TEST] Test T9 of prompt v1.0 (2026-11-29, dev435256) gave one experience on the Portal App Shell `1e3d29d9…` its own theme, with `--now-color--primary-0` to `--now-color--primary-3` and `--now-unified-nav_header--background-color` = `38, 50, 56`. The page is served alone, with no Unified Navigation frame. The primary colour applied: the button was teal. The header stayed white, `rgb(255, 255, 255)`. The page root did hold the value of the unified navigation hook, but the portal header does not use it. The header is `.sn-canvas-header-container` inside `sn-canvas-header`, and its CSS reads `--now-canvas-header-container--background-color`. A PATCH that added `"--now-canvas-header-container--background-color": "38, 50, 56"` to the theme made the header `rgb(38, 50, 56)`. The platform shell theme did not change at any step. So on a portal page, set `--now-canvas-header-container--background-color`. The Base Agent Workspace theme above uses the same hook. The test also shows that this non-deprecated Portal App Shell takes an experience theme, and that a value with spaces, `38, 50, 56`, works. The detail is in `tests/prompt-v1/T9/A/result.md`. One video uses a style with only a header colour to mark non-production instances. [VID 5Ilx2y9mJAs 1:22]

`--now-unified-nav_menu--background-image-alpha` = `0` hides the wave image in the menu. [VID zuITYAOBlUU 22:15] The spelling is right: 7 `sys_ux_style` rows hold exactly this key (read-only case UIBT-148). [PDI] Four rows have the value `0`, among them two "Dark" variants. Three rows have the value `1`. [PDI] Nobody looked at the effect of `0` in a browser for this read.

The site theme.deoprototypes.com hosts the tools: a hook list, a validator, a decoder and colour generators. Its "Copy" output is one flat JSON object of hooks. Wrap it as `{ "properties": <JSON> }` for a `sys_ux_style`. [GH] [VID 0XKjy2GaOHE 8:06]

The validator rules are useful checks for a transpiler: [GH]

| Check | Message |
|---|---|
| A key starts with `now` | "Hook names should start with \"--\"" |
| A value starts with `$now` | "Reference values should start with \"--\" not \"$\"" |
| A colour hook holds a hex value | "Colors should be in RGB format not hex format" |
| A hook was renamed | "Hook was renamed in prior release \"…\", update to use the new name" |
| A hook cannot be themed | "Hook is static and cannot be themed, defining this value will do nothing" |
| The same hook appears in short and long form | "Hook is defined twice, once using shorthand syntax … and once using longhand syntax …" |

The repository tracks 78 package versions and 2359 hook IDs over all versions. One version renamed 875 hooks. [GH] So hook names change between releases. The instance catalogue `sys_ux_theme_property` is the list for that instance. [PDI]

### 11.13.17 Theme Builder

Theme Builder is a store app in scope `sn_theme_builder`, version 7.1.3 on the instance. [PDI] It is free. [VID BXSbZBA_5yo 1:04]

| Item | Value | Evidence |
|---|---|---|
| Menu | "Now Experience Framework > Theme Builder" | [PDI] [DOC] |
| Module link | `now/theme-builder/home`, `window_name` = `_blank` | [PDI] |
| Role | `ui_builder_admin` | [PDI] [DOC] |
| Experience | `sys_ux_page_registry` "Theme Builder", `path` = `theme-builder` | [PDI] |
| Parent app | "Theme Builder Base App" | [PDI] |
| Component asset | `@devsnc/sn-theme-builder/index` | [PDI] |

Theme Builder has three pages: [DOC]

| Page | What it does |
|---|---|
| Home | The start page |
| Manager | Lists Published and Unpublished themes. Drag a theme to publish it. Set the default and the order. |
| Editor | Global styles (Overview, Color, Imagery, Typography, Shape), Component styles with theme hooks, and an Accessibility inspector |

![The Manager page of Theme Builder. Published and Unpublished are stacked sections. Published holds Coral (Default) and Polaris.](../images/req-ch11-05.jpg)

The create wizard asks for a name, a primary and a secondary colour, a logo, a font and a corner shape. Colours can be HEX, RGB or HSL values. [DOC] Videos also show a neutral colour and additional colours. [VID BXSbZBA_5yo 7:01] The corner shapes are Square, Less rounded, More rounded and Most rounded. [VID 9NbMjf7UIDs 2:55] The preset fonts are Source Sans Pro, Cabin, Lato and Open Sans. [VID BXSbZBA_5yo 7:01]

More wizard facts from the videos:

- The secondary colour defaults to the primary colour. [VID BXSbZBA_5yo 7:01]
- The neutral colour is "for divider lines and surface containers". [VID 9NbMjf7UIDs 2:55]
- Without an upload, the logo falls back to the ServiceNow logo. [VID BXSbZBA_5yo 7:01]
- One speaker gives logo limits: PNG or JPG, at most 400 by 50 pixels, less than 120 KB. We did not check them. [VID 1yGPjoN4_6o 0:47] [UNSURE]
- The wizard writes the theme record as the author goes through the steps. [VID BXSbZBA_5yo 7:01]
- A later version has a base picker with Polaris and Coral, and a step "Add custom fonts". [VID Dcwiwnf_Gc4 2:05]

Editor facts from the videos:

- The preview has two modes. "UI styles preview" shows forms, lists and a Service Portal sample. "Experience preview" shows one experience, by default Application Manager. [VID BXSbZBA_5yo 13:30]
- The colour categories are background, border, divider, focus state, interactive, navigation, system and text. [VID BXSbZBA_5yo 13:30]
- The component editor has the states default, hover, pressed and disabled, and a button "Remove override". [VID BXSbZBA_5yo 13:30]
- The editor saves each edit by itself. One video says that it has no undo. [VID BXSbZBA_5yo 13:30] [VID MEzCfNIZSW4 9:16]
- A header icon warns about low contrast: "This theme includes inaccessible components". [VID BXSbZBA_5yo 27:00]
- A shipped theme is read-only in the Editor while the session scope is Global. The header of Theme Builder has a scope picker. [VID BXSbZBA_5yo 6:30]

Manager facts from the videos:

- The Manager has the buttons Web and Mobile, a grid view and a list view, and the actions edit, publish and duplicate. [VID BXSbZBA_5yo 3:08]
- An older build has "Apply" in place of "Publish". Its message says that the theme "will replace Polaris in all web and mobile applications". [VID PO8sAUxPqH0 5:47]
- "Add alternate color palette" adds a palette, for example a dark palette, to a theme. The Manager shows a theme and its palettes as one group. [VID DVD5-lfYr8k 6:50] [VID GfCCcR7gVoI 39:05]
- An alternate palette changes colours only. It takes the logo, the typefaces and the shape from its theme. [VID GfCCcR7gVoI 39:05]

The videos tie features to Theme Builder versions. We give them as the speakers state them. [UNSURE]

| Version as stated | Feature | Evidence |
|---|---|---|
| first version | No variants, no dark theme, Core styles only, no handling of clones | [VID enjB3abGMjs 37:00] [VID MEzCfNIZSW4 10:04] |
| 2.1 | Component styles for heading, text link, badges and highlighted value; a contrast checker | [VID h24e-6Db9Y8 51:21] |
| 3.0 | Editing at component level; a contrast checker for WCAG 2.1 | [VID W93-ZsbNcPk 7:45] |
| 5.0 | Styles for the Unified Navigation header, menus and menu items | [VID _-SpcwCjVpU 39:28] [VID mufYgqCsikg 0:05] |

WCAG means Web Content Accessibility Guidelines. Before version 5.0, an author changed the colours of the menus by hand in `sys_ux_style.style`. [VID mufYgqCsikg 0:05]

Rules from the documents: [DOC]

- "Only themes that are created in Theme Builder can be edited and published using Theme Builder."
- A cloned copy of a Theme Builder theme cannot be edited in Theme Builder.
- A theme can have up to 10 custom font families.
- The contrast target is 3:1 for content and interface variables.
- Domain separation: "No support".
- A Theme Builder theme has five style records. The fifth is Mobile Colors.
- "At least one Core type style must be defined."
- In a dark palette, only the primary colour can be edited.

What Theme Builder writes:

| Record | Evidence |
|---|---|
| A normal `sys_ux_theme` row with styles | [VID IB-_Hyo9gD0 5:46] |
| `m2m_app_theme` rows when it publishes | [DOC] |
| `sys_ux_theme_customization` rows, probably | [PDI] [UNSURE] |

Shipped Theme Builder data on the instance: the themes "Theme Builder Base Theme (Deprecated)" and "U.S. Web Design System", and six styles. [PDI]

Never edit a Theme Builder theme on the record. The next change in Theme Builder overwrites the edit. Clone the theme for manual work. [VID GfCCcR7gVoI 38:35]

One speaker names three levels of support: the shipped themes, a Theme Builder theme, and a custom theme made by hand. The speaker says that ServiceNow gives no official support for the third level. [VID LoPLYSLVquM 26:30]

UI Builder has its own switch for light and dark mode. It affects only UI Builder. [VID 1Hcr4odti6A 45:09]

The uploaded logo needs the property `glide.ui.polaris.theme_builder.override_logo`. [DOC] A video hears its value as `true`. [VID 1yGPjoN4_6o 11:27]

Theme Builder themes need data preservers for a clone. The documents list these tables: `sys_ux_theme`, `sys_ux_style`, `m2m_theme_style`, `m2m_style_asset`, `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset`, `sys_ux_theme_customization` and `m2m_app_theme`. They also list the theme properties and preferences. [DOC]

The same list is a good checklist for an update set of a theme.

Limits: "Theming applies to the classic environment in Lists, Forms, and Dashboards. Custom components don't reflect theming." [DOC] Theme Builder themes the Unified Navigation shell. It does not theme Service Portal. [VID LoPLYSLVquM 37:40] The local component development server does not load the instance theme. [VID kiT_9OGvX5A 26:20]

A "branding editor" by that name is not in the documents that we read. [DOC] [UNSURE]

### 11.13.18 Theme delivery at run time

The compiled code of components lives in `sys_ux_lib_asset`. Some asset names show how themes reach the browser. [PDI]

| Asset name | Scope | Category |
|---|---|---|
| `@devsnc/uxf-effect-theme-loader/26.0.8-webux.4/index` | `polaris_app_shell` | library |
| `@servicenow/behavior-theme/30.1.0/index` | `sn_label_value`, `sn_alert`, `sn_tabs`, `sn_stepper` | library |
| `@servicenow/behavior-theme/29.0.49/index` | `sn_vis_navigator`, `sn_par_ranges` | library |
| `@servicenow/behavior-theme/27.8.0/index` | `sn_datagrid` | library |
| `@servicenow/sn-cb-theme-picker/index` | `sn_cb_theme` | component |
| `app-unified-developer-core/components/theme-variant-switcher/index` | `sn_udc`, `sn_glider` | not recorded |

The names suggest that the shell loads the theme, and that each component package ships its own copy of the theme behaviour. No record states this. [UNSURE]

Colour changes show at once after a save. [VID 3KDrbJK25FA 22:44] Tests UIBT-61 and B1-19 confirmed it for Table API writes. [TEST] The next theme request has the new values. No login, hard reload or cache flush is needed. An open tab keeps the old look until its next navigation or reload.

The same tests showed more about the theme request. [TEST]

- The URL of the theme request is the same for every user and every variant. The server reads the preference of the session and merges the variant.
- The cache key `uxpcb` was different on every fetch of the shell HTML, also with no change.
- The server serves a hook name of our own, such as `--uibm-probe`, unchanged in the theme CSS.

A custom component project brings in the hook names at build time. The project template of the component command-line tool shows how. The npm package of that tool is `@servicenow/cli`. [NPM]

| Template version | File | Line that brings in the hooks |
|---|---|---|
| 24.0.1 | `now-cli.json` | `"styles": { "themes": [{ "module": "@servicenow/sass-theme", "main": ["theme.scss"], "copyFiles": ["type/*", "*.scss"] }] }` |
| 24.0.1 | `styles.scss` | `@import '@servicenow/sass-kit/host';` |
| 30.2.0 | `package.json` | A dependency on `@servicenow/sass-kit` at `"latest"` |
| 30.2.0 | `now-cli.json` | No `styles` key. The key `copyFiles` is an error in this version. |

So the SCSS variables of section 11.13.2 come from the packages `@servicenow/sass-theme` and `@servicenow/sass-kit` at build time. At run time, the component reads the CSS custom properties that the shell theme sets. [NPM] [GH] Chapter 12 covers the component project.

## 11.14 Classic theme tables

Classic pages have their own, older theme tables. They still matter, because the shell wraps classic pages.

### 11.14.1 `sys_ui_theme` (Theme)

One row is one UI16 colour theme as variable text. The instance has 22 rows, all in scope `global`. The navigator module is "System UI > Themes". [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ui_theme.name` | Name | translated_field (40) | The theme name | `Polaris`, `Cobalt`, `DarkNOW` [PDI] |
| `sys_ui_theme.active` | Active | boolean, default `true` | Turns the theme on | 19 rows `true` [PDI] |
| `sys_ui_theme.base_theme` | Base Theme | reference to `sys_ui_base_theme` | The base variables | `Polaris Base`, `Cobalt`, `La Jolla` [PDI] |
| `sys_ui_theme.device` | Device | string, default `browser` | `browser` (Browser), `doctype` (Doctype) or `concourse` (Concourse) | 13 `concourse`, 9 `doctype` [PDI] |
| `sys_ui_theme.css` | CSS | string (65000) | Variable lines | `$navpage-header-bg: #182838` [PDI] |

Rows with `device` = `concourse`: Contrast UI, Cobalt Contrast UI, Terminal, Blimey, Black and White, DarkNOW, Clean, Blues, Evening, Rose, Halloween, Cobalt, Flamingo Nights. Rows with `device` = `doctype`: Kiwi, Tangerine, Flamingo, Sky, High Contrast, Sea Foam, Light, Heisenberg, Polaris. Three rows are inactive: Evening, Halloween and Flamingo Nights. [PDI]

The row "Polaris" (`abbbaf99c7a62010b0fd409b9b9763f5`) has `base_theme` = "Polaris Base". Its `css` is one comment line: `# Just a placeholder - Place all color variables in Polaris Base`. [PDI]

### 11.14.2 `sys_ui_base_theme` (Base Theme)

The fields are `name` (translated_field) and `css` (string, 65000). The instance has 3 rows in scope `global`: Cobalt (12,340 characters), La Jolla (12,196 characters) and Polaris Base (23,198 characters). [PDI]

"Polaris Base" (`ef592f19c7a62010b0fd409b9b97639b`) is the bridge from classic pages to theme hooks. Its variables read the hooks, with a fallback value. Its first lines are: [PDI]

```
$accent-color-dark: RGB(var(--now-color--primary-2,23,100,82))
$accent-color-light: RGB(var(--now-color--primary-0,221,237,233))
$accent-color: RGB(var(--now-color--primary-1,30,133,109))
$brand-info: RGB(var(--now-color_alert--info-2,14,120,196))
```

So a classic page inside the shell takes its colours from the same `--now-color--*` hooks that `sys_ux_style` sets. [PDI] That is why the UI16 colour settings of Basic Configuration have no effect under Next Experience. [VID AFYdrWNdE30 0:03]

Custom UI macros with hard-coded colours can become hard to read in a dark theme. [VID E-CFQsJgLKg 10:59]

### 11.14.3 `sys_page_theme` (Page theme support)

This table is an allow list and deny list of classic pages and plugins. The package is "Unified Navigation Admin Configuration". The instance has 27 rows. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_page_theme.name` | Name | string (40) | A plugin ID or a page name without extension | `login`, `navpage`, `com.glide.hub.designer` [PDI] |
| `sys_page_theme.type` | Type | string, default `page` | `page` or `plugin` | `page` [PDI] |
| `sys_page_theme.action` | Action | string, default `allow` | `allow` or `deny` | `allow` [PDI] |
| `sys_page_theme.customer` | Customer | boolean, default `true` | Hint: "Customer managed record" | `false` on all 27 shipped rows [PDI] |

| `type` | `action` | Names |
|---|---|---|
| `page` | `allow` | `$pwd_change`, `$pwd_confirm`, `$pwd_error`, `$pwd_new`, `$pwd_reset`, `$pwd_success`, `$pwd_verify`, `cmn_notif_device`, `cmn_notif_message`, `external_logout_complete`, `login`, `login_cpw`, `login_locate_sso`, `multi_factor_auth_setup_page`, `navpage`, `np`, `sys_notif_subscription`, `validate_multifactor_auth_code`, `welcome` |
| `page` | `deny` | `context_workflow` |
| `plugin` | `allow` | `com.glide.hub.designer`, `com.glide.ui.vtb`, `com.snc.cmdb.it_service` |
| `plugin` | `deny` | `com.glide.dev-studio`, `com.glide.upgrade_center`, `com.glideapp.workflow.authoring`, `com.snc.unified_plugin` |

The label suggests that the table decides which classic pages get Polaris styles. No record describes the exact effect of `allow` and `deny`. [UNSURE]

### 11.14.4 Classic theme preferences

Two system default preferences belong to classic themes: `glide.css.theme` (empty) and `glide.css.theme.ui16` (`system`). [PDI]

A separate table `sys_aix_theme` exists under the menu "Lux Framework > Themes". This book does not cover it. [PDI]

## 11.15 Branding

Branding is the logo, the favicon, the colours and the login page. The records come from the earlier sections.

| Goal | Records | Evidence |
|---|---|---|
| Header colour | One hook, such as `--now-unified-nav_header--background-color`, in a `sys_ux_style` on the shell theme | [PDI] [GH] |
| Header colour of a portal page (Portal App Shell, served alone) | `--now-canvas-header-container--background-color` in the experience theme. The unified navigation hook has no effect there (prompt v1.0 test T9, section 11.13.16). | [TEST] |
| Brand colours | The `base` seeds `--now-color--primary`, `--now-color--secondary`, `--now-color--neutral`, `--now-color_chrome--brand` | [SHARE] |
| Logo of a workspace theme | `sys_ux_theme_asset` (image, with attachment) plus `sys_ux_theme_m2m_asset` with `{ "position": "header_logo" }`. It shows only in an experience with an empty `parent_app` that is served alone (test UIBT-63). | [PDI] [SHARE] [TEST] |
| Logo of a style-based theme | `sys_ux_theme_asset` plus `m2m_style_asset` with `{ "position": "header_logo" }` | [GH] |
| Logo from Theme Builder | The wizard upload plus `glide.ui.polaris.theme_builder.override_logo` | [DOC] |
| Favicon | `sys_ux_theme_m2m_asset` with `{"position": "favicon"}` | [PDI] |
| Font | `sys_ux_theme_asset` (font) plus an asset link with font descriptors, plus `--now-font-family` | [PDI] [SHARE] |
| Login page pictures | `glide.ui.polaris.login.show_illustrations` | [PDI] |
| Login page colours | `glide.ui.polaris.login.style.*` properties with RGB values | [DOC] |
| Login page colours by hook | `--now-login--background-color`, `--now-login_mountain--primary--fill-color`, `--now-login_mountain--secondary--fill-color`, `--now-login_mountain--secondary--stroke-color` | [SHARE] |
| Empty-state pictures | An Imagery style that maps each illustration hook to an image URL | [PDI] [VID ATFPf9Kpej4 30:44] |

The shell has its own logo asset: `polaris_header_logo` in scope `polaris_app_shell`. [PDI] The shell root reads the logo through two data resources, `polaris_app_shell_header_company_logo` and `polaris_app_shell_header_logo_target`. [PDI]

Three system properties on the instance look related: `glide.product.image.light` = `now-next-experience-logo.svg` (type `uploaded_image`), `glide.banner.image.url` (empty) and `glide.banner.image.url_target` = `gsft_main`. [PDI] Read-only case UIBT-148 traced the logo picture. [PDI]

1. The data resource `polaris_app_shell_header_company_logo` is the REST data broker "Get Header logo" (`a4367e327782a1108c7921e9ff5a9934`). It calls `/api/now/get_core_ui_logo_source/getCoreLogoSrc`.
2. That operation calls `new MyCompany().getBannerSrc()`.
3. The script include `MyCompany` reads `core_company.banner_image_light` of the user's company. Then it tries the parent companies and the primary company.
4. If none has a picture, it reads the property `glide.product.image.light`.

So the company record comes first, and `glide.product.image.light` is the fallback. [PDI] With the user preference `use.concourse` = `false`, the script reads `banner_image` and `glide.product.image`. [PDI]

The logo click target is not proven. The data resource `polaris_app_shell_header_logo_target` is a GraphQL data broker with the query `GlideHeaderLogo_Query { getLogoURL { external target url type } }`. Its resolver is not a row. The field names `url` and `target` fit `glide.banner.image.url` and `glide.banner.image.url_target`. No row proves that link. [UNSURE]

The older "Change instance banner logo" function still exists in the documents. [DOC]

The Imagery style maps about 12 empty-state illustrations in 3 sizes each. Copy the Polaris Imagery record as a template. SVG images that use theme hooks follow the theme. [VID ATFPf9Kpej4 30:44]

Service Portal has separate theme records. Two properties tie a portal to a Polaris light theme: `glide.sp.polaris.theme.portal_id` and `glide.sp.polaris.theme.allowed.portals`. [PDI] The store app "Portal Next Experience Theme" has scope `sn_sppolaris_theme`. [PDI]

## 11.16 Keyboard shortcuts in the shell

### 11.16.1 The four tables

Four tables hold keyboard shortcuts. The package is "UX Keyboard Shortcut". All four extend `sys_metadata`, so the rows are application files. [PDI]

| Table | Label | What one row is | Rows |
|---|---|---|---|
| `sys_ux_keyboard_shortcut_definition` | UX Keyboard Shortcut Definition | An action that a component can run: `component`, `action_key`, `action_payload` | 62 |
| `sys_ux_keyboard_shortcut` | UX Keyboard Shortcut | A key combination for one definition, with `category`, `type`, `order`, `active` | 61 |
| `sys_ux_keyboard_shortcut_applicability` | Keyboard Shortcut Applicability | A link from a shortcut to a definition | 1 |
| `sys_ux_keyboard_shortcut_deny_list` | UX Keyboard Shortcut Deny List | A key combination that nobody may assign, because the browser owns it | 24 |

The row counts are from before test OPS-1, which added three definitions and three shortcuts. The model has two halves. The definition names the component that handles the action. The shortcut names the keys and points at one definition. [PDI]

A page can also name a shortcut. The field `sys_ux_macroponent.keyboard_shortcuts` holds the sys_id of a `sys_ux_keyboard_shortcut` row and what the page does on these keys (test OPS-1, section 11.16.7). [TEST] Chapter 4, section 4.4.13, also shows the node key `triggers`. Chapter 6 shows how a shortcut differs from an event. This section gives the fields of the four tables, the shell rows and a tested shortcut of a page.

The rows come from many scopes. The definitions sit in 17 scopes: `polaris_app_shell` 19, `sn_canvas_chrome` 5, `global` 5, `sn_rec_list` 5, `sn_now_list_common` 4, `sn_now_record_form` 4, `sn_activity_stream` 3, `sn_interaction_bui` 3, and nine more. [PDI] So a component package ships its own shortcut rows in its own scope.

### 11.16.2 `sys_ux_keyboard_shortcut_definition`

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_keyboard_shortcut_definition.name` | Name | translated_field, mandatory | A name for the action | `Toggle the List Split View` [PDI] |
| `sys_ux_keyboard_shortcut_definition.component` | Component | reference to `sys_ux_macroponent`, mandatory | The component that registers the shortcut and handles the action | `Record List Header` [PDI] |
| `sys_ux_keyboard_shortcut_definition.action_key` | Action Key | string (100), mandatory | The action to start. Field help: "Action to be triggered - Registered in component code". | `OPEN_LIST_SPLIT_VIEW` [PDI] |
| `sys_ux_keyboard_shortcut_definition.action_payload` | Action Payload | json | A JSON object that the action gets as its payload. The field help says that it does not support data binding. | `{"actionName": "create-new-uxf"}` [PDI] |

The examples in the table come from different rows. The row "Toggle the List Split View" has an empty `action_payload`. [PDI]

The `action_key` is a name inside the code of the component. So a record alone probably cannot add a new action to a component. It can start an action that the component already has. [PDI] [UNSURE] A page is different. With the type `page_level` the page itself says what the keys do, and the `action_key` is not used (test OPS-1, section 11.16.7). [TEST]

Fourteen of the 62 definitions have a value in `action_payload`. [PDI]

| `name` | Component | `action_key` | `action_payload` | Scope |
|---|---|---|---|---|
| Save Record | Action bar | `TRIGGER_ACTION` | `{"actionName":"sysverb_ws_save"}` | `global` |
| Compose Email | Action bar | `TRIGGER_ACTION` | `{"actionName": "compose_email_workspace"}` | `global` |
| Create a new list record | Action bar | `TRIGGER_ACTION` | `{"actionName": "create-new-uxf"}` | `global` |
| Go to action button(s) | Action bar | `GO_TO_ACTION_BAR` | `{}` | `sn_scrptng_ui_cmp` |
| Toggle Agent Inbox | `sn-canvas-toolbar` | `CLICK_TOOLBAR_BUTTON_SHORTCUT` | `{"id": "inbox"}` | `sn_canvas_chrome` |
| Open the list search | Record List Header | `OPEN_SEARCH_POPOVER` | `{"action": "NOW_RECORD_LIST_HEADER#SEARCH_REQUESTED"}` | `sn_now_list_common` |
| Refresh the list | Record List Header | `REFRESH_LIST` | `{"action": "NOW_RECORD_LIST_HEADER#REFRESH_BUTTON_CLICKED"}` | `sn_now_list_common` |
| Refresh list (3 rows) | `now-record-list`, `now-record-list-related`, `now-record-list-snapshot` | `LIST_REFRESH_REQUESTED` | `{}` | `sn_rec_list` |
| Open filter panel (2 rows) | `now-record-list`, `now-record-list-related` | `OPEN_FILTER_PANEL` | `{}` | `sn_rec_list` |
| Go to first multi form field | Multi form | `FOCUS_FIRST_MULTI_FORM_FIELD` | `{}` | `sn_now_record_form` |
| Duplicate element | Builder core | `BUILDER_CORE#DUPLICATE_ELEMENT` | `{"context": "hotkey"}` | `sn_builder_core` |

`TRIGGER_ACTION` is the generic action of the Action bar component. The payload key `actionName` names the action to run. The three values above look like names of declarative actions and UI actions. No record states where the Action bar looks up the name. [PDI] [UNSURE]

The row "Toggle Agent Inbox" shows a second pattern. The payload `{"id": "inbox"}` names one toolbar item by its `id`. [PDI] Chapter 9 covers the toolbar items of `chrome_toolbar`.

### 11.16.3 `sys_ux_keyboard_shortcut`

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_keyboard_shortcut.name` | Name | translated_field, mandatory | A name for the shortcut | `Go to global search` [PDI] |
| `sys_ux_keyboard_shortcut.label` | Label | translated_field, mandatory | The label that the user sees | `Go to global search` [PDI] |
| `sys_ux_keyboard_shortcut.description` | Description | translated_text | A longer text | `Focus on the global search` [PDI] |
| `sys_ux_keyboard_shortcut.definition` | Definition | reference to `sys_ux_keyboard_shortcut_definition`, mandatory | The action that the keys start | `408319853c5bdbb56f52f88bb0c9a211` [PDI] |
| `sys_ux_keyboard_shortcut.shortcut` | Shortcut | json, mandatory | The keys, one object per platform | see below [PDI] |
| `sys_ux_keyboard_shortcut.category` | Category | choice, default `general` | `general` (General), `global_navigation` (Global Navigation), `page_navigation` (Page Navigation) or `page_actions` (Page Actions). The shortcut help dialog groups by it. | `global_navigation` [PDI] |
| `sys_ux_keyboard_shortcut.type` | Type | choice, default `global` | `global` (Global) or `page_level` (Page Level). Field help: "this determines the scope of the shortcut". | `global`, or empty [PDI] |
| `sys_ux_keyboard_shortcut.order` | Order | integer, mandatory, default `0` | Decides which shortcut wins when two collide. Field help: "Highest value wins." | `0` [PDI] |
| `sys_ux_keyboard_shortcut.active` | Active | boolean, default `true` | Turns the shortcut on | `true` [PDI] |

Values on the 61 stock rows of the instance: [PDI]

| Field | Values |
|---|---|
| `category` | `general` 28, `global_navigation` 15, `page_actions` 9, `page_navigation` 4, empty 5 |
| `type` | `global` 23, empty 38, `page_level` 0 |
| `order` | `0` on all 61 rows |
| `active` | `true` on all 61 rows |

All 19 shell shortcuts have an empty `type` and `active` = `true`. No record states how the platform reads an empty `type`. [PDI] [UNSURE] The three rows of test OPS-1 are the first `page_level` rows on the instance. [TEST]

The `sys_ux_keyboard_shortcut.shortcut` field is JSON with one object per platform. A real value: [PDI]

```json
{"windows":{"altKey":true,"ctrlKey":true,"shiftKey":false,"key":"g"},
 "mac":{"altKey":true,"shiftKey":false,"key":"g","metaKey":true}}
```

| Key | What it holds |
|---|---|
| `windows`, `mac` | One object per platform |
| `ctrlKey`, `altKey`, `shiftKey`, `metaKey` | `true` when the modifier key is part of the combination |
| `key` | The main key |

The `windows` object uses `ctrlKey`. The `mac` object uses `metaKey` in its place. Some rows write a modifier key that is `false`. Other rows leave it out. Both forms exist on the instance. [PDI]

**Save rules of `sys_ux_keyboard_shortcut` (test UIBT-151).** [TEST] The business rule "Validate and Convert Platform Shortcuts" acts on a Table API insert.

1. Send one platform only. An insert that sends both `windows` and `mac` is refused: "Conflicting modifications detected: Simultaneous modification of both platform shortcuts is not allowed. Please allow auto-conversion to take place."
2. The rule adds the other platform by itself. From `windows` it makes `mac`, and `ctrlKey` becomes `metaKey`. It stores the letter in upper case: sent "g", stored "G".
3. A second row for the same definition with the same `order` is refused with HTTP 403: "... To override a shortcut, the order must be incremented."

These rules hold for the Table API. A Fluent install runs no business rule. So a Fluent source must write both platforms itself. Test OPS-1 did so, and the keys work. [TEST]

**What `order` does (test UIBT-151).** [TEST]

- Within one definition, the row with the higher `order` replaces the keys. The test row "UIBM T151 Search upper" had the definition "Go to global search", the keys Ctrl+Alt+U and `order` 10. After a reload, Cmd+Alt+U opened the global search. The stock keys Cmd+Alt+G no longer did.
- Between two definitions, a higher `order` does not take the keys away. The test row "UIBM T151 Collide" had the definition "Focus on active alert", the stock keys of the global search and `order` 100. Cmd+Alt+G still opened the global search.
- The upper-case letter works with a normal key press. So the match ignores case for shortcuts.

**Warning:** a shortcut row acts for every user of the instance. A test shortcut with a higher `order` on a stock definition takes the keys of the stock shortcut instance-wide. While the test rows were active, Cmd+Alt+G did not open the global search, and the stock keys of "Focus on active alert" were replaced. Set a test row to `active` = `false` at once after the check.

### 11.16.4 `sys_ux_keyboard_shortcut_applicability` and `sys_ux_keyboard_shortcut_deny_list`

`sys_ux_keyboard_shortcut_applicability` gives one shortcut a second definition. [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `sys_ux_keyboard_shortcut_applicability.label` | Label | translated_field, mandatory | A label for the link |
| `sys_ux_keyboard_shortcut_applicability.keyboard_shortcut` | Keyboard Shortcut | reference to `sys_ux_keyboard_shortcut`, mandatory | The shortcut |
| `sys_ux_keyboard_shortcut_applicability.keyboard_shortcut_definition` | Keyboard Shortcut Definition | reference to `sys_ux_keyboard_shortcut_definition`, mandatory | The extra definition |

The one row on the instance has the label "Go to Contextual Sidebar" and the scope `now_ctx_sidebar`. [PDI]

| Part | Record | Component | Scope |
|---|---|---|---|
| The shortcut | `7599196337be09b5c0954b08f4e69f1e`, keys alt+shift+x | | `now_uxf_tab_set` |
| Its own definition (`sys_ux_keyboard_shortcut.definition`) | `214a98bec45d8cd1fa71f60ea6b95a4c` | Tabs | `now_uxf_tab_set` |
| The extra definition, from the applicability row | `caff97d17ae72873c14a3b65f3b836e4` | Legacy Contextual sidebar | `now_ctx_sidebar` |

Both definitions have the name "Go to Contextual Sidebar" and `action_key` = `ACTIVE_SIDEBAR_TAB_FOCUSED`. [PDI] So the same keys start the same action in two components. Each component has its own definition row. The applicability row lets the second component reuse the keys of the first. That is our reading of one row. [UNSURE]

This fits the counts. The instance has 62 definitions and 61 shortcuts. So at least one definition has no shortcut of its own. [PDI]

`sys_ux_keyboard_shortcut_deny_list` lists key combinations that a shortcut may not use. The browser or the operating system owns them. [PDI]

| Field | Label | Type | What it holds | Example |
|---|---|---|---|---|
| `sys_ux_keyboard_shortcut_deny_list.name` | Name | translated_field, mandatory | A readable name of the keys | `CTRL/CMD + TAB` [PDI] |
| `sys_ux_keyboard_shortcut_deny_list.shortcut` | Shortcut | json, mandatory | The keys, in the same JSON form as `sys_ux_keyboard_shortcut.shortcut` | see below [PDI] |
| `sys_ux_keyboard_shortcut_deny_list.description` | Description | translated_text | A longer text | empty on the rows that we read [PDI] |
| `sys_ux_keyboard_shortcut_deny_list.active` | Active | boolean, default `true` | Turns the row on | `true` on all 24 rows [PDI] |

A real `shortcut` value, from the row `CTRL/CMD + TAB`: [PDI]

```json
{ "mac": { "shiftKey": false, "altKey": false, "metaKey": true, "key": "TAB" },
  "windows": { "altKey": false, "ctrlKey": true, "shiftKey": false, "key": "TAB" } }
```

All 24 rows are in scope `global`. Their names are: [PDI]

| Group | Names |
|---|---|
| Letters | `CTRL/CMD + A`, `+ C`, `+ F`, `+ H`, `+ L`, `+ M` (two rows), `+ N`, `+ O`, `+ Q`, `+ R`, `+ T`, `+ V`, `+ X`, `+ Y`, `+ Z` |
| Other keys | `CTRL/CMD + TAB`, `CTRL/CMD + =`, `CTRL/CMD + -` |
| Function keys | `CTRL/CMD + F2`, `CTRL/CMD + F4`, `CTRL/CMD + F5`, `CTRL/CMD + SHIFT + F5`, `SHIFT + F5` |

The deny list writes letters in upper case, such as `"key": "A"`. The shell shortcuts write them in lower case, such as `"key": "g"`. [PDI] Test UIBT-151 shows that the save rule itself writes upper case for a new shortcut row, and that such a row works with a normal key press. So the match ignores case for shortcuts. [TEST] The deny list was not tested. [UNSURE]

A transpiler should check each new shortcut against this list before it writes the row. The system property `glide.uxf.lib.sn_workspace_kbs_suggestions` = `on` belongs here. Its description reads: "Provide keyboard shortcut error message and suggestions when remapping fails. Empty value means ON." [PDI]

### 11.16.5 The shell rows

Scope `polaris_app_shell` owns 19 shortcuts and 19 definitions. The definition component is `sn-polaris-layout` (`3540853c3b405ed5e94f39d8a28776e4`), the header component. [PDI]

One more definition uses the header component from scope `global`: "Landmark Focus (Forward)" with `action_key` = `LANDMARK_FOCUS_FORWARD`. [PDI]

The 19 shell shortcuts, with the Windows combination from the JSON: [PDI]

| `name` | `category` | Windows keys |
|---|---|---|
| Open All menu | `global_navigation` | ctrl+alt+a |
| Open Favorites menu | `global_navigation` | ctrl+alt+f |
| Open History menu | `global_navigation` | ctrl+alt+h |
| Open Workspaces menu | `global_navigation` | ctrl+alt+w |
| Open Admin menu | `global_navigation` | ctrl+shift+a |
| Go to global search | `global_navigation` | ctrl+alt+g |
| Open landing page | `global_navigation` | ctrl+alt+z |
| Open notifications menu | `global_navigation` | ctrl+shift+k |
| Open Sidebar discussions | `global_navigation` | alt+shift+d |
| Open help | `global_navigation` | ctrl+shift+/ |
| Open user menu | `global_navigation` | ctrl+shift+u |
| Impersonate user | `global_navigation` | ctrl+shift+i |
| Open Instance toolbar | `global_navigation` | ctrl+alt+t |
| Open keyboard shortcut help | `global_navigation` | ctrl+/ |
| Favorite/unfavorite current page | `global_navigation` | ctrl+shift+f |
| Go to main page content | `general` | ctrl+alt+p |
| Open Phone | `general` | alt+shift+z |
| Open voice input for ServiceNow Otto | `general` | alt+shift+v |
| Open ServiceNow Otto panel | `page_actions` | alt+shift+a |

Eighteen of the 19 `action_key` values start with `POLARIS#`. One starts with `KEYBOARD_SHORTCUTS_BEHAVIOR#`. All 19 definitions have an empty `action_payload`. [PDI]

| Definition `name` | `sys_ux_keyboard_shortcut_definition.action_key` |
|---|---|
| Open All menu | `POLARIS#ALL_MENU_FOCUSED_REQUESTED` |
| Open Favorites menu | `POLARIS#FAVORITES_MENU_FOCUSED_REQUESTED` |
| Open History menu | `POLARIS#HISTORY_MENU_FOCUSED_REQUESTED` |
| Open Workspaces menu | `POLARIS#WORKSPACES_MENU_FOCUSED_REQUESTED` |
| Open Admin menu | `POLARIS#ADMIN_MENU_FOCUSED_REQUESTED` |
| Go to global search | `POLARIS#GLOBAL_SEARCH_FOCUSED` |
| Open landing page | `POLARIS#OPEN_LANDING_PAGE_REQUESTED` |
| Open notifications menu | `POLARIS#NOTIFICATIONS_MENU_FOCUSED_REQUESTED` |
| Open Sidebar discussions | `POLARIS#CHAT_MENU_FOCUSED_REQUESTED` |
| Open help | `POLARIS#HELP_MENU_FOCUSED_REQUESTED` |
| Open user menu | `POLARIS#USER_MENU_FOCUSED_REQUESTED` |
| Impersonate user | `POLARIS#IMPERSONATION_OPEN_REQUESTED` |
| Open Instance toolbar | `POLARIS#TOOLBAR_FOCUSED_REQUESTED` |
| Open keyboard shortcut help | `KEYBOARD_SHORTCUTS_BEHAVIOR#MODAL_OPENED` |
| Favorite/unfavorite current page | `POLARIS#FAVORITE_CURRENT_PAGE_REQUESTED` |
| Go to main page content | `POLARIS#MAIN_CONTENT_FOCUSED_REQUESTED` |
| Open Phone | `POLARIS#OPEN_FRAME_FOCUSED_REQUESTED` |
| Open voice input for ServiceNow Otto | `POLARIS#VOICE_INPUT_PANEL_FOCUSED_REQUESTED` |
| Open ServiceNow Otto panel | `POLARIS#NOW_ASSIST_PANEL_FOCUSED_REQUESTED` |

The action key for the ServiceNow Otto panel has the words `NOW_ASSIST` in it. [PDI]

The shortcut "Open Instance toolbar" shows that the instance tools bar of section 11.9.7 exists in this version. [PDI]

### 11.16.6 Rules and related settings

When two shortcuts collide, the highest `sys_ux_keyboard_shortcut.order` wins. [PDI] All 61 rows on the instance have `order` = `0`. So the instance shows no real case of an override. [PDI] The rule is the opposite of the variant rule, where the lowest order wins. Section 11.13.5 puts the order rules side by side.

The field help of `order` reads: "Allows for overridden shortcuts and shortcut preference during shortcut collisions. Highest value wins." [PDI] Test UIBT-151 proved it within one definition. [TEST] A second shortcut row with a higher `order` on the same definition replaces the keys of the shipped shortcut. The stock keys stop working. A higher `order` on another definition with the same keys did not stop the stock shortcut. So `order` ranks the rows of one definition. It does not rank two definitions that collide on one key combination. Section 11.16.3 has the save rules.

The project template of the component command-line tool has a place for shortcuts. In the npm package `@servicenow/cli` version 30.2.0, the template of the file `now-ui.json` has a part named `shortcuts`. The generator leaves that part out when it runs for Now CLI. [NPM] Our notes do not hold the keys of that part. [UNSURE] Chapter 12 covers `now-ui.json`.

Two older user preferences hold classic navigator shortcuts: `glide.ui.keyboard.shortcuts.navigator_filter.key_combo` = `ctrl+alt+f` and `glide.ui.keyboard.shortcuts.navigator_toggle.key_combo` = `ctrl+alt+c`. [PDI]

One release added Unified Navigation keyboard shortcuts and a shortcut framework for custom components. [VID W93-ZsbNcPk 6:12] A user turns shortcuts on or off in Preferences > Accessibility. [VID 5IPB9g8aDjk 28:12]

### 11.16.7 A keyboard shortcut of your own page (test OPS-1)

Test OPS-1 gave its Shift page three shortcuts: Alt+P for pause, Alt+1 and Alt+2 for two choices. [TEST] All three work. The test ran in Chrome on a Mac as `admin`. Each shortcut has three parts.

| Part | Fields |
|---|---|
| `sys_ux_keyboard_shortcut_definition` | `name`; `component` = the stock Button `d37ce8abca89d02905fed903c8e34d8e`; `action_key` = a free name. Both fields are mandatory, and this type does not use them. |
| `sys_ux_keyboard_shortcut` | `name`, `label`, `definition`, `type` = `page_level`, `category` = `page_actions`, `order` = 0, `active` = `true`, `shortcut` = the JSON below |
| `sys_ux_macroponent.keyboard_shortcuts` | One key for each shortcut: the sys_id of the `sys_ux_keyboard_shortcut` row, not of the definition. The value is a list of targets. |

The stored `shortcut` of Alt+P:

```json
{"mac": {"shiftKey": false, "altKey": true, "metaKey": false, "key": "P"},
 "windows": {"shiftKey": false, "altKey": true, "ctrlKey": false, "key": "P"}}
```

The page field. A target has the same eight keys as in `internal_event_mappings` (chapter 6, section 6.10.8). The first key runs a client script. The second one sends an event of the page:

```json
{
  "<sys_id of shortcut 1>": [
    {"broker": null, "clientScript": {"payload": {"type": "JSON_LITERAL", "value": {}}, "sysId": "<client script sys_id>"},
     "conditional": null, "declarativeAction": null, "event": null, "operation": null,
     "targetId": "key_pause", "type": "CLIENT_SCRIPT"}
  ],
  "<sys_id of shortcut 2>": [
    {"broker": null, "clientScript": null, "conditional": null, "declarativeAction": null,
     "event": {"apiName": "x_906694_opsfloor.OPSFLOOR_SHIFT#CHOICE", "sysId": "<sys_ux_event sys_id>",
               "payload": {"type": "JSON_LITERAL", "value": {"choice": "close"}}},
     "operation": null, "targetId": "key_close", "type": "EVENT"}
  ]
}
```

What the test showed: [TEST]

- **A script that only this field names does not run.** The runtime does not send it to the browser. The page takes the key, nothing happens, and no error shows. The first try with Alt+1 and Alt+2 failed for this reason. Name the script also on a part or an event of the page, or send a page event that has a handler. Alt+P runs the script of the Pause button. Alt+1 and Alt+2 send a page event.
- The keys work only on a page that names the shortcut. On another page the key press goes on untouched, and a text field still gets the letter.
- The shortcut help of the shell lists the three entries on every page. The list grew from 19 to 22 entries.
- The stock shortcuts went on to work. Cmd+Option+G still opened the global search.
- The keys need Alt, Ctrl or Cmd. A plain letter is not possible as a shortcut, and an arrow key is not possible even with Alt, because the key must be one character. [PDI] A page can hear plain letters in another way: a hidden Input URL that has the focus (chapter 6, section 6.19.11). [TEST PONDLIGHT]

To take a shortcut away, work in this order: empty `keyboard_shortcuts` on the page, delete the shortcut row, delete the definition last. This order is a precaution from a read of the runtime code: a shortcut with no definition could stop the shortcuts of all users. [PDI] [UNSURE] For a quick stop, set `active` = `false` on the shortcut row.

Not tested: Windows, a key that is held down, and a user without `admin`. [UNSURE]

## 11.17 Banner announcements in the shell

A banner announcement is a message bar above the header. [TEST] Three tables hold the data. The package is "Banner Announcements - NOW Experiences". [PDI]

None of the three tables extends `sys_metadata`. So the rows have no `sys_scope`, and an update set does not capture them as application files. All three tables are domain separated. [PDI]

| Table | Label | What one row is | Rows |
|---|---|---|---|
| `sys_ux_banner_announcement` | Banner Announcement | One message | 2 |
| `sys_ux_banner_announcement_config` | Banner Announcement Config | One place that shows messages | 1 |
| `sys_ux_m2m_banner_announcement` | Banner Announcement Mapping | A link from a message to a place | 2 |

Fields of `sys_ux_banner_announcement`: [PDI]

| Field | Label | Type | What it holds |
|---|---|---|---|
| `heading` | Heading | translated_field, mandatory | The title |
| `summary` | Summary | translated_field | The text |
| `start` | Start | glide_date_time, mandatory | When the message starts to show |
| `end` | End | glide_date_time | When the message stops |
| `color` | Color | choice, default `info` | `info`, `critical`, `high`, `warning`, `moderate`, `positive`, `low` |
| `content_position` | Content position | choice, default `start` | `start`, `center`, `end` |
| `icon` | Icon | reference to `st_sys_design_system_icon` | An icon |
| `icon_tooltip` | Icon tooltip | translated_field | Hover text for the icon |
| `add_link` | Add a link | boolean, default `false` | Turns the link on |
| `link_label` | Label | translated_field | The link text |
| `link_url` | URL | url | The link target |
| `link_click_behavior` | Click behavior | choice, default `same` | `same` (same window or tab) or `new` (new window or tab) |
| `non_dismissible` | Non-dismissible | boolean, default `false` | The user cannot close the message |
| `non_stackable` | Non-stackable | boolean, default `false` | The message does not stack with others |
| `show_for` | Show for | choice, default `logged_in_users` | `logged_in_users`, `specified_users`, `logged_in_users_and_anonymous` |
| `roles` | Roles | glide_list of `sys_user_role` | Roles, when `show_for` is `specified_users` |
| `group` | Groups | glide_list of `sys_user_group` | Groups, when `show_for` is `specified_users` |
| `sys_domain`, `sys_domain_path` | Domain, Domain Path | domain fields | Domain separation |

Fields of `sys_ux_banner_announcement_config`: `name` (mandatory), `description`, `active` (default `true`), `sys_domain`, `sys_domain_path`. [PDI]

Fields of `sys_ux_m2m_banner_announcement`: `announcement` (mandatory), `announcement_config` (mandatory), `order`, `sys_domain`, `sys_domain_path`. [PDI]

The instance has one config row: "Unified Navigation" (`36aefd8153223010f296ddeeff7b12e9`). Its description reads: "Announcements associated to this configuration will be displayed for any experiences that use the Unified Navigation App Shell". [PDI]

So a banner shows in the shell only when a mapping row links it to the "Unified Navigation" config. A video gives the same rule: save the announcement, then add a mapping to "Unified Navigation", or nothing shows. [VID tUrXvf3QNGE 0:49]

We tested this on dev435256 with the banner "UIBM test banner". [TEST] The banner needed two rows. One row was in `sys_ux_banner_announcement`. The other row was in `sys_ux_m2m_banner_announcement` and mapped to the config "Unified Navigation". [TEST] The banner rendered above the header, not under it. [TEST] `sys_ux_banner_announcement` has no Active field. An end date in the past turns the banner off. [TEST]

![The banner "UIBM test banner" on the classic Incidents list in the Unified Navigation frame. The colour is `info` (blue). The banner sits above the header.](../images/req-ch11-06.jpg)

A real row: heading "Security Update: MFA Implementation", `color` = `info`, `show_for` = `specified_users`, `roles` = `admin`, link label "Acknowledge". A second row has a `link_url` that starts `/now/nav/ui/classic/params/target/system_properties_ui.do%3F`. That link uses the classic route of section 11.6. [PDI]

We found no page property that tells the shell to use the "Unified Navigation" config row. [UNSURE]

A later release added the fields `non_dismissible` and `non_stackable`. [VID GfCCcR7gVoI 10:30] Save a new announcement with Save, not Submit. Then the related list "Banner Announcement Mapping" shows on the form. [VID tUrXvf3QNGE 0:49]

A workspace can read banners in another way. Service Operations Workspace has the page property `announcementsConfig`. Its JSON has table names as keys, among them `sys_ux_banner_announcement`. [PDI] Chapter 9 covers it.

The navigator modules are "UX Banner Announcements" and "UX Banner Announcement Configuration" under "Now Experience Framework". The module roles are `admin`, `ui_builder_admin`, `canvas_admin`, `uxframework_designer` and `announcement_admin`. [PDI]

Two properties apply: `glide.ux.banner_announcement.realtime` = `true` and `glide.ux.banner_announcement.metrics` = `false`. [PDI]

Banner announcements are separate records from Service Portal announcements. [VID GfCCcR7gVoI 18:40]

## 11.18 Notifications in the shell

The bell in the header shows in-product notifications and a count. An administrator sets conditions for the trigger, the recipients and the content. [VID LoPLYSLVquM 17:09]

Records that connect notifications to the shell:

| Record | Value | Evidence |
|---|---|---|
| `sys_ux_app_route` on the shell | `route_type` = `notifications`, `fields` = `table,sysId` | [PDI] |
| `sys_polaris_utility_menu_config` | `id` = `experience-notifications`, `order` 170 | [PDI] |
| Shortcut | "Open notifications menu", `POLARIS#NOTIFICATIONS_MENU_FOCUSED_REQUESTED` | [PDI] |
| Plugin | `com.glide.notification.provider.next.experience` ("Notification Provider for Next Experience") | [PDI] |
| Store app | `sn_unif_nav_pref` ("Notification Advanced Preferences"), experience "Platform Notifications" at `platform-notifications` | [PDI] |
| Property | `glide.ui.polaris.core.notification_preference.enabled` = `false` | [PDI] |
| Workspace page property | `chrome_notification_uiRoute`, one row, on Service Operations Workspace | [PDI] |

The table `sys_notification_next_experience_content` gives a `sys_notification` an in-product body. Its label is "Notification Next Experience Content". It extends `sys_notification_content`, and that table extends `sys_metadata`. The fields `name`, `notification`, `is_default` and `active` come from the parent table. [PDI]

A Share update set shows a real row, and the instance dictionary gives the field types. [SHARE] [PDI]

| Field | Label | Type | Value in the Share row |
|---|---|---|---|
| `sys_notification_next_experience_content.name` | Name | string, mandatory | `Record Mention` |
| `sys_notification_next_experience_content.notification` | Notification | reference to `sys_notification`, mandatory | `8dacff864791f9104fb86285d36d43b5` |
| `sys_notification_next_experience_content.message_heading` | Message heading | email_script (4000), mandatory | `Mention on ${number}` |
| `sys_notification_next_experience_content.message` | Message | email_script (4000) | `You've been tagged on a record. Click this notification to navigate to the record and review changes` |
| `sys_notification_next_experience_content.route` | Route | reference to `notification_route`, mandatory, default `bccd1214533201107cd3ddeeff7b1289` | `bccd1214533201107cd3ddeeff7b1289` (display "Next Experience Route") |
| `sys_notification_next_experience_content.use_action` | Use action | boolean, default `false` | `false` |
| `sys_notification_next_experience_content.action_payload` | Action payload | email_script (4000) | not set |
| `sys_notification_next_experience_content.action_name` | Action name | string (255) | not in the Share row |
| `sys_notification_next_experience_content.is_default` | Is default | boolean, default `false` | `false` |
| `sys_notification_next_experience_content.active` | Active | boolean, default `true` | `true` |

The Share project has four records. An event registration `mention.polaris.notification`. A flow that fires the event when a `live_notification` row is created. A `sys_notification` named "Mentioned in Polaris" that the event triggers. And the content row above. Together they make a classic @mention show in the bell. [SHARE]

The Follow button on a classic form also gives in-product notifications. [VID TFMVBPjsj_g 0:14] The property `glide.polaris.follow.table_denylist` = `vtb_board` probably lists tables without Follow. [PDI] [UNSURE]

Chapter 9 covers workspace notification settings such as `chrome_header.privatePage.notificationsEnabled`. The switch **Turn on notifications** in the Experience settings of UI Builder 30.1.12 sets that key to `true` and writes no other row (test B1-16). [TEST]

## 11.19 Features that Next Experience does not support

The videos name features that did not work in Next Experience at the time of each video. The list changed by release. Check each item on the target release. [UNSURE]

| Feature | Replacement or note | Evidence |
|---|---|---|
| Connect Chat | Sidebar | [VID jK1PO0mlar4 8:05] |
| Connect Support | Agent Chat | [VID jK1PO0mlar4 8:05] |
| Live Feed | none named | [VID W93-ZsbNcPk 16:50] |
| Field Watcher | One admin account on the old UI | [VID GfCCcR7gVoI 22:10] |
| Guided tours on workspaces | Tours work on classic forms and lists | [VID jK1PO0mlar4 8:05] |
| Creating or editing homepages | Dashboards | [VID W93-ZsbNcPk 16:50] |
| UI scripts that change the header or navigator | Remove them before the switch | [VID svsT5rco43Q 16:13] |
| Table schema map and Visual Task Boards, on the first release | A later video shows Visual Task Boards in the same tab | [VID E-CFQsJgLKg 4:42] [VID PkMGTBdAsSo 32:21] |
| The JavaScript log developer preference | none named | [VID 5fvAfQ3E8dg 23:23] |
| Sound for notifications | none named | [VID GfCCcR7gVoI 44:50] |

Guided tours work on classic forms and lists inside the shell. A tour can also point at the Unified Navigation header. [VID jK1PO0mlar4 8:05]

Sidebar had no notifications and no public interface for developers on its first release. An administrator turns Sidebar off in the settings page of Conversational Interfaces. [VID xs_ZPqJ0JnI 37:30]

## 11.20 What a transpiler must write: test seeds

Each row is one test case. The records come from the sections above.

| # | Case | Records to write | How to verify | Evidence |
|---|---|---|---|---|
| S1 | Put an experience inside the shell | `sys_ux_page_registry.parent_app` = `c86a62e2c7022010099a308dc7c26022` | The Unified Navigation header shows above the experience | [PDI] [SHARE] |
| S2 | Add a page to the shell experience | `sys_ux_app_route` with `app_config` = `e42a5af4c700201072b211d4d8c2607c`, plus `sys_ux_screen_type`, `sys_ux_screen` and a page macroponent, all in the author's scope | `/now/nav/ui/<route_type>` opens the page | [PDI] |
| S3 | Link to a classic page inside the shell | A URL `/now/nav/ui/classic/params/target/<encoded URL>` | The classic page opens under the header | [PDI] [DOC] |
| S4 | Add a header menu | `sys_polaris_menu_config` plus at least one `sys_polaris_configurable_menu_item` | The menu shows for the visible roles | [PDI] [VID svsT5rco43Q 29:13] |
| S5 | Add an item to the Admin menu | `sys_polaris_configurable_menu_item` with `menu_id` = `e708a3f75372011010baddeeff7b120a`, `type` = `module` | The item shows in the Admin menu | [PDI] |
| S6 | List an experience in the Workspaces menu | `sys_ux_registry_m2m_category` row with category Workspace | The experience shows in the Workspaces menu in a new session. In a running session a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. The menu lists only experiences that the user can open (test UIBT-11). | [DOC] [PDI] [TEST] UIBT-11, UIBT-143 |
| S7 | Open an experience from the All menu | `sys_app_module` with `link_type` = `DIRECT` and `query` = `/now/<path>` | The module opens the experience | [PDI] |
| T1 | Add a colour variant to stock Polaris | `sys_ux_style` (`type` = `variant`, shape (c)) plus `m2m_theme_style` to `31bf91ae07203010e03948f78ad30095` | The variant shows in Preferences > Theme. Test UIBT-60 proved the two rows on a published custom theme, not on stock Polaris. | [SHARE] [TEST] UIBT-60 |
| T2 | Add a dark variant | As T1 with `"isDark":"true"`; `glide.ui.polaris.dark_themes_enabled` = `true` | The variant shows as a dark choice | [SHARE] [PDI] |
| T3 | Write a whole custom shell theme | `sys_ux_theme`, `m2m_theme_style` rows to the stock core styles, own styles, then one `m2m_app_theme` row. The property `glide.ui.polaris.theme.custom` did nothing on dev435256. | The shell uses the theme when the row has the lowest `m2m_app_theme.order`, or when the user picks it in Preferences | [SHARE] [DOC] [TEST] UIBT-61 |
| T4 | Extend Polaris with a few changed hooks | `sys_ux_theme.parent` = Polaris, `m2m_theme_style` rows at order 0, one override style at order 100 | The changed hooks apply | [PDI] |
| T5 | Set the default variant for the instance | `sys_user_preference` `glide.ui.polaris.theme.variant`, `system` = `true`, `value` = style sys_id | New users get the variant. Not tested. A running session does not read a preference row written by the Table API (test UIBT-61). | [SHARE] |
| T6 | Theme one experience | `sys_ux_theme` (with `parent`) plus `m2m_app_config_theme` | The experience uses the theme only when `sys_ux_page_registry.parent_app` is empty and the page is served alone. Test UIBT-63 saw this for a Portal App Shell experience. Inside the Unified Navigation shell test UIBT-62 saw no effect. | [PDI] [SHARE] [TEST] UIBT-62 (failed at runtime), UIBT-63 (passed) |
| T7 | Add a logo to a workspace theme | `sys_ux_theme_asset` with attachment plus `sys_ux_theme_m2m_asset` with `{"position":"header_logo"}` | The header shows the logo, served from `/uxta/<asset sys_id>.assetx`. It showed in a Portal App Shell experience with an empty `parent_app`. It did not show on the Workspace App Shell. | [SHARE] [TEST] UIBT-63 |
| T8 | Add a font to a style | `sys_ux_theme_asset` (font) plus `m2m_style_asset` with font descriptors, plus `--now-font-family` | Text uses the font | [PDI] [SHARE] |
| T9 | Limit a theme to an audience | `m2m_app_theme.applicability` or `m2m_theme_style.applicability` = a `sys_ux_applicability` row | Only that audience gets the theme | [DOC] [VID BXSbZBA_5yo 38:14] |
| U1 | Turn Next Experience on for one user | `sys_user_preference` `glide.ui.polaris.use` = `true`, `user` set, `system` = `false` | The user sees Next Experience after a new login | [SHARE] |
| U2 | Turn Next Experience off for the instance | `sys_properties` `glide.ui.polaris.experience` = `false` | All users see UI16 | [PDI] [DOC] |
| B1 | Show a banner in the shell | `sys_ux_banner_announcement` plus `sys_ux_m2m_banner_announcement` to config `36aefd8153223010f296ddeeff7b12e9` | The banner shows above the header | [PDI] [TEST] |
| N1 | Give a notification an in-product body | `sys_notification_next_experience_content` on a `sys_notification` | The bell shows the heading and the message | [SHARE] |
| K1 | Add a keyboard shortcut for an action that a component already has | `sys_ux_keyboard_shortcut_definition` (`component`, `action_key`, optional `action_payload`) plus `sys_ux_keyboard_shortcut` (`name`, `label`, `definition`, `shortcut` JSON with `windows` and `mac`, `category`) | The shortcut shows in the shortcut help (ctrl+/) and starts the action | [PDI] |
| K4 | Add a keyboard shortcut to a page of your own | The two rows of K1 with `type` = `page_level`, plus one key in `sys_ux_macroponent.keyboard_shortcuts` (section 11.16.7) | The keys run the script or the event on that page only | [TEST] OPS-1 |
| K2 | Give a form action a shortcut | A definition with `component` = Action bar, `action_key` = `TRIGGER_ACTION`, `action_payload` = `{"actionName": "<action name>"}`, plus a shortcut row | The keys run the action on a record page | [PDI] |
| K3 | Refuse a browser shortcut | No record. Compare the new keys with `sys_ux_keyboard_shortcut_deny_list` first. | The writer reports ctrl+T as not allowed | [PDI] |
| T10 | Override one hook of a theme | A second `sys_ux_style` with the hook, joined by `m2m_theme_style` with a higher `order` than the style that it overrides | The browser shows the value of the style with the higher `order` | [DOC] [PDI] [TEST] B1-19 |
| T11 | Build a palette from two or three colours | `sys_ux_style` with `base` seeds only (shape (c)), or a full `properties` palette from the rules in section 11.13.16 | The numbered shades exist in the browser. Test UIBT-60 saw the shades `--now-color--primary-0` to `-3` from one `base` seed. | [SHARE] [GH] [TEST] UIBT-60 |

Rules for the writer of these records:

1. Use the stock sys_ids from section 11.13.15. They are the same on every instance that we saw. [SHARE] [PDI]
2. Write colours as RGB triplets, never as hex values. [GH]
3. Write a reference as the bare hook name, with no `var()`. [GH]
4. Write `isDark` as a string. [PDI]
5. Always write valid JSON in `sys_ux_style.style`. The smallest safe value is `{}`. [VID zuITYAOBlUU 16:34]
6. Create a property row before you set it. Many Next Experience properties have no row by default. [PDI] [SHARE]
7. Put each record in the author's scope. A route or a menu item for the shell does not need the scope of the shell. [PDI]
8. Banner announcement rows are data, not application files. An update set does not capture them by default. [PDI]
9. Check the direction of each `order` field. A high `m2m_theme_style.order` wins. A low `m2m_app_theme.order` wins. A low `m2m_app_config_theme.order` wins. A high `sys_ux_keyboard_shortcut.order` wins. [DOC] [PDI] [TEST] UIBT-61, UIBT-63, B1-19
10. Use the stock sys_id `afb4e3e173322010f0ca1e666bf6a726` for the experience category "Workspace". [PDI] [GH]
11. Do not use a key combination from `sys_ux_keyboard_shortcut_deny_list`. [PDI]
12. When you set a header background, pick the header text colour by the 4.5:1 contrast test. [GH]
13. Apply a shell theme with an `m2m_app_theme` row, not with the property `glide.ui.polaris.theme.custom` (test UIBT-61). [TEST]
14. Do not write `sys_user_preference` rows to switch the theme of a logged-in user. The running session does not read them (test UIBT-61). [TEST]
15. Do not give two rows the same `order`. The winner of a tie is not a rule that we can rely on. [TEST]
16. A Save of the Experience settings page in UI Builder does not remove a theme from `m2m_app_config_theme`. The Save deletes the row and inserts a new one only when the row has an empty `theme` (test B1-16). It leaves a row with a theme alone (test UIBT-F1, section 11.13.12). So write the row with a theme, and you need no repair step after a Save. [TEST]
17. A script that a page shortcut starts must also be named on a part or an event of the page (test OPS-1, section 11.16.7). [TEST]
18. Write role names, not Role objects, in `roles` of a `Record()` on `sys_app_module` (test OPS-1, section 11.9.4). [TEST]

Our own write tests cover eight of these cases. Test UIBT-63 proved T7, and T6 for an experience with an empty parent app. Test UIBT-62 showed that T6 has no effect inside the shell. Test UIBT-61 proved T3. Test UIBT-60 proved T1 on a custom theme, and T11. Test B1-19 proved T10. Tests UIBT-61 and B1-19 together cover T4 in part: both themes link the stock styles at order 0 and an own style above them, but they set no `sys_ux_theme.parent`. [TEST] Test OPS-1 proved K4. The other cases are not proven by our own write tests yet.

## 11.21 Open questions

| # | Question | Why it matters |
|---|---|---|
| 1 | Which theme wins when an experience inside the shell has its own `m2m_app_config_theme` row? | Decides whether T6 has any effect under Next Experience. ANSWERED for this instance by tests UIBT-62 and UIBT-63: the shell theme wins (11.13.13). The page asks for the theme of its parent app. It is not a cache effect. [TEST] |
| 2 | Do the theme of the parent chain and the `m2m_theme_style` rows of a child theme merge, and in which order? | Decides whether a child theme must link every base style again. PARTLY ANSWERED by test B1-19: the styles of one theme merge hook by hook. [TEST] The parent chain is not tested. |
| 3 | Does `glide.ui.polaris.theme.custom` still work when `m2m_app_theme` has rows? | ANSWERED by test UIBT-61: no. The property with a valid theme sys_id changed nothing (11.13.11). [TEST] The case of an empty table is not tested. |
| 4 | What does the platform do with a hook key that it does not know? | Share themes ship misspelled keys |
| 5 | How does the shell choose between `globalNavigationConfig` priority lists and the active experience? | Decides where a list or a record opens |
| 6 | What are the exact effects of `allow` and `deny` in `sys_page_theme`? | Decides the look of custom UI pages |
| 7 | Which records does Theme Builder write, field by field? | Needs a write test with Theme Builder on the instance |
| 8 | What is the exact name of the instance tools property? | The videos give it only by ear |
| 13 | Which property feeds the header logo and the logo click target? | PARTLY ANSWERED [PDI] (UIBT-148, section 11.15): the logo picture comes from `core_company.banner_image_light`, with the fallback `glide.product.image.light`. The click target is not proven. [UNSURE] |
| 14 | Does `glide.login.home` have to point into `now/nav/ui/`? | ANSWERED [TEST] by test UIBT-151: no. The platform wraps any value as `/now/nav/ui/classic/params/target/<value>`. A user preference and a homepage destination rule win over the property (section 11.7.1). |
| 9 | How do `custom` rows of `sys_polaris_utility_menu_config` work? | Could add own header buttons. A row with `icon` and `uri` did not show (test UIBT-151). [TEST] `custom_element_name` and `lit_widget` are not tested. |
| 10 | Why are the theme preference rows missing on the instance? | Decides how to verify T1, T2 and T5 by query. ANSWERED by tests UIBT-60 and UIBT-61: `admin` had made no choice. The Preferences dialog writes both rows on the first choice, and the Table API reads them. [TEST] |
| 11 | What does `sys_app_module.karuna_route` do? | It is a second link from a module to an experience |
| 12 | Do `mobile` and `tablet` styles work the same way as `core` styles? | No such rows exist on the instance |
| 15 | Does the higher `m2m_theme_style.order` win in a write test? | ANSWERED by test B1-19: yes. A swap of the two orders swapped the result (11.13.5). [TEST] |
| 16 | What does `m2m_app_config_theme.order` decide when one experience has two rows? | ANSWERED by the follow-up of test UIBT-63: the row with the lowest `order` gives the theme. The other row is not used and not merged (11.13.5). [TEST] |
| 17 | How does the platform read an empty `sys_ux_keyboard_shortcut.type`? | 38 of 61 rows have it, among them all 19 shell rows |
| 18 | Where does the Action bar look up the `actionName` of a `TRIGGER_ACTION` payload? | Decides which actions case K2 can reach |
| 19 | Does the deny list match keys without regard to case? | The deny list uses upper case letters. The shell rows use lower case. PARTLY ANSWERED [TEST]: the shortcut match ignores case (test UIBT-151). The deny list is not tested. |
| 20 | What are the keys of the `shortcuts` part of `now-ui.json`? | It could let a custom component ship its own shortcuts |
| 21 | Does UI Builder write the `m2m_app_config_theme` row with an empty `theme`? | ANSWERED [TEST]: yes. When the row has an empty `theme`, every Save of the Experience settings page deletes the row and inserts one with an empty `theme` (test B1-16, section 11.13.12). A Save over a row that holds a theme changes nothing on the row (test UIBT-F1). |
| 22 | Does `glide.ui.polaris.theme.custom` work when `m2m_app_theme` is empty? | The documents say yes. The test needs a delete of the stock rows, so it did not run. |
| 23 | Does a new login read a theme preference row that the Table API wrote? | Test UIBT-61 saw no effect in the running session. A new login was not tried. |
| 24 | Does the Theme tab go away with exactly one published theme and no variant? | A video says so. Our tests had four published themes. |
| 25 | How do audiences in `m2m_app_theme.applicability`, `m2m_theme_style.applicability` and `m2m_app_config_theme.applicability` change the result? | No test set an audience on a theme row. |

One planned write test covered questions 1, 2 and 15. It needed one custom theme with two styles that set the same hook. The orders were 0 and 100, and then the test swapped them. A second step gave one experience inside the shell its own `m2m_app_config_theme` row. The test read which value the browser showed.

The second step ran first, as test UIBT-62 on 2026-11-27. [TEST] Its follow-up and test UIBT-63 ran on 2026-11-28 and answered question 1. [TEST] The first step ran as test B1-19 on 2026-11-28 and answered question 15. [TEST] On the same day tests UIBT-60 and UIBT-61 ran in full. The owner had allowed a change of the shell look for that run. Test UIBT-61 applied its theme to the whole shell and answered question 3. Test UIBT-60 showed its variant in Preferences > Theme. [TEST] All test themes are applied nowhere now, and the shell shows Coral again.
