# Chapter 9. Workspaces

## 9.1 Scope of this chapter

A configurable workspace is an experience that uses the Workspace App Shell. An experience is one web application that lives at one URL path. The Workspace App Shell is the frame that draws the tabs, the side navigation and the page area.

This chapter describes a configurable workspace as a set of records. It names each table and each field as `table.field`. It also shows the JSON that the shell reads.

Chapter 3 describes the skeleton tables field by field. Those tables are `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and `sys_ux_page_property`. This chapter repeats only what a workspace needs from them. Chapter 10 describes declarative actions and UX actions. A declarative action is a button or menu item that a record defines, with no page code. Chapter 13 describes the Fluent SDK in full.

The chapter uses these short forms.

| Short form | Full form | Meaning |
|---|---|---|
| UI Builder | UI Builder | The editor for experiences, pages and components |
| SOW | Service Operations Workspace | The shipped workspace for IT service desk work, used as the worked example |
| AES | App Engine Studio | A low-code tool that can generate a workspace for a custom application |
| PDI | personal developer instance | The test instance dev435256 |
| ACL | access control list | A rule that grants one operation to roles |
| m2m | many-to-many | A table whose rows link two other tables |
| EVAM | Entity View Action Mapper | A framework that turns records into cards |
| AWA | Advanced Work Assignment | The product that sends work items to an agent inbox |

## 9.2 What a configurable workspace is in records

### 9.2.1 No single workspace record

The platform has no table named "workspace" for configurable workspaces. A workspace is a `sys_ux_page_registry` row plus the rows that point at it. [PDI]

Four things make an experience a workspace.

1. `sys_ux_page_registry.root_macroponent` points at the macroponent "Workspace App Shell". A macroponent is a record that stores a page or a component as JSON. [PDI]
2. `sys_ux_page_property` rows on the experience hold the shell settings. A page property is one name and value pair for one experience. [PDI]
3. `sys_ux_app_route` rows give the experience its pages, such as `home`, `list` and `record`. A route is one URL segment that opens one page. [PDI]
4. One `sys_ux_registry_m2m_category` row puts the experience in the category "Workspace". This row adds the experience to the Workspaces menu. [PDI] [DOC]

![Records that make one workspace](../diagrams/ch09-workspace-records.svg)

### 9.2.2 The core rows

The table lists the core rows of one workspace. The sample values come from SOW on the PDI.

| Table | Rows per workspace | What it holds | SOW sample |
|---|---|---|---|
| `sys_ux_page_registry` | 1 | Title, URL path, shell, parent app | `title` = Service Operations Workspace, `path` = `sow`, sys_id `aa881cad73c4301045216238edf6a716` [PDI] |
| `sys_ux_app_config` | 1 | Name, landing path, icon | `name` = Service Operations Workspace, `landing_path` = `home`, `icon` = `workflow_outline`, sys_id `4d69d0ed73c4301045216238edf6a7ea` [PDI] |
| `sys_ux_page_property` | many | Shell JSON and pointers to configuration records | 32 rows [PDI] |
| `sys_ux_app_route` | many | One row per page or sub page | 85 rows, 33 of them top-level [PDI] |
| `sys_ux_screen_type` | many | A screen collection: the set of variants for one route | 53 rows for the 85 routes [PDI] |
| `sys_ux_screen` | many | One variant of a page | 65 rows [PDI] |
| `sys_ux_macroponent` | many | The page content | One row per page variant [PDI] |
| `sys_ux_registry_m2m_category` | 1 | The link to the category "Workspace" | sys_id `433802f053213010ad3cddeeff7b12c0` [PDI] |
| `sys_security_acl` | 1 or more | The route ACL of type `ux_route` | See 9.3.1 [TEST] |

### 9.2.3 The fields that tie the rows together

| Field | Points at | Value in a workspace |
|---|---|---|
| `sys_ux_page_registry.root_macroponent` | `sys_ux_macroponent` | `c276387cc331101080d6d3658940ddd2`, name "Workspace App Shell", `category` = `chrome`, scope `sn_app_shell_aw` [PDI] |
| `sys_ux_page_registry.parent_app` | `sys_ux_app` | `c86a62e2c7022010099a308dc7c26022`, name "Unified Navigation app shell" [PDI] |
| `sys_ux_page_registry.admin_panel` | `sys_ux_app_config` | The app configuration row of the workspace [PDI] |
| `sys_ux_page_registry.admin_panel_table` | table name | `sys_ux_app_config` [SDK] |
| `sys_ux_page_property.page` | `sys_ux_page_registry` | The workspace [PDI] |
| `sys_ux_app_route.app_config` | `sys_ux_app_config` | The app configuration row [PDI] |
| `sys_ux_app_route.parent_macroponent` | `sys_ux_macroponent` | The Workspace App Shell for a top-level page [PDI] |
| `sys_ux_screen.screen_type` | `sys_ux_screen_type` | The screen collection of the route [PDI] |
| `sys_ux_screen.macroponent` | `sys_ux_macroponent` | The page content of the variant [PDI] |
| `sys_ux_registry_m2m_category.page_registry` | `sys_ux_page_registry` | The workspace [PDI] |
| `sys_ux_registry_m2m_category.experience_category` | `sys_ux_experience_category` | `afb4e3e173322010f0ca1e666bf6a726`, name "Workspace" [PDI] |

The parent app "Unified Navigation app shell" is the Next Experience frame. It draws the header with the All menu, the search box and the user menu. The workspace renders inside that frame. [PDI] Chapter 11 describes the frame.

The Workspace App Shell extends the macroponent "UXR Base Experience Shell" (`76a83a645b122010b913030a1d81c780`). [PDI]

### 9.2.4 Other shells that people call a workspace

Older sources use the name "Agent Workspace App Shell". It is an older display name of the same macroponent. Exports from 2022 show the sys_id `c276387cc331101080d6d3658940ddd2` with the display name "Agent Workspace App Shell". [GH] [SHARE] On the PDI, the scope `sn_app_shell_aw` has the plugin id `com.snc.app_shell_aw`. The plugin name is still "Agent Workspace App Shell". [PDI]

Community repositories show 2 experiences with the old display name and 7 with "Workspace App Shell". [GH] The GitLab exports agree. Two apps from 2022 use the name "Agent Workspace App Shell". One app from December 2025 uses "Workspace App Shell" for the same sys_id. [GH] One video from the San Diego release picks "Agent Workspace app shell" in the create dialog. [VID z27BOcWKqQM 0:40] The official documents name the "Workspace App Shell" as the shell for a configurable workspace. They also use the older name in some places. [DOC]

So the shell name "Agent Workspace App Shell" does not mean the legacy product. The legacy Agent Workspace is a different product. Section 9.8 describes it.

The Horizon Design System site documents three app shells for the Brazil release: the Workspace App Shell, the Breadcrumb App Shell and the Header App Shell. [DOC] ([Horizon](https://horizon.servicenow.com/workspace/app-shells)) It has no page for a portal shell. It says that the Header App Shell has no properties that an author can set in UI Builder. So the other shells in this book are not part of the public design system.

### 9.2.5 The URL of a workspace

`sys_ux_page_registry.path` holds only the path of the workspace. The URL prefix depends on the scope string of the row. [TEST]

| Scope string of the registry row | URL | Evidence |
|---|---|---|
| `global` (true Global, or a named application in global scope) | `/now/<path>/<landing path>` | [TEST] |
| `x_<vendor>_<app>` | `/x/<vendor>/<path>/<landing path>` | [TEST] |
| `sn_...` store application, for example `sn_sow` | `/now/<path>/...`, for example `/now/sow/home` | [PDI] |

The test on the PDI opened `/now/uibm-scoped/home` for a workspace in scope `x_906694_uibm_a`. The instance answered "The page you are looking for could not be found." The URL `/x/906694/uibm-scoped/home` worked. [TEST] The Fluent SDK guide gives `/now/{path}/{landingPath}` as the URL. That form is wrong for an `x_` scope on this instance. [SDK] [TEST]

## 9.3 Ways to create a workspace

There are four ways to create a configurable workspace. Each way writes a different set of records.

| Way | Tool | Pages it creates | Chrome properties it creates |
|---|---|---|---|
| UI Builder | Create > Experience with the Workspace App Shell | None | `chrome_header`, `chrome_footer` [TEST] |
| App Engine Studio | Add an experience > Workspace, then Workspace Builder | Home, List, Record, Search, Analytics pages [DOC] | A full set [VID FSf0qUo4qPQ 18:26] |
| Fluent SDK | `Workspace()` | `home`, `list`, `record`, `simplelist` [SDK] [TEST] | `chrome_header`, `chrome_footer`, `chrome_toolbar`, `chrome_tab` [SDK] [TEST] |
| By hand | Platform forms or update set XML | What the author writes | What the author writes |

ServiceNow staff give this advice in several videos. Use a shipped workspace first. Create a workspace from App Engine Studio for a custom application. Build from scratch only when you must. [VID FSf0qUo4qPQ 18:26] [VID -jd7_dDKKxU 1:22] The platform has no feature that clones a workspace. [VID sOQzachwvCc 34:49]

### 9.3.1 UI Builder: Create > Experience

The user opens UI Builder and chooses Create > Experience. [DOC]

![The Create an experience dialog in UI Builder](../images/10-create-experience-dialog.jpg)

| Dialog field | Rule | Record field |
|---|---|---|
| Name | Shown on the browser tab [DOC] | `sys_ux_page_registry.title` and `sys_ux_app_config.name` [TEST] |
| App shell UI | Required. Choose "Workspace App Shell". [DOC] | `sys_ux_page_registry.root_macroponent` [TEST] |
| URL path | Added to the URL of the experience [DOC] | `sys_ux_page_registry.path` [TEST] |
| Landing path | Default `home`. A page with a matching path must exist. [DOC] | `sys_ux_app_config.landing_path` [TEST] |
| Roles | An empty field opens the experience to all logged-in users. [DOC] Test UIBT-09 shows a limit: an experience with no route ACL at all needs `canvas_user` or one of three App Engine Studio roles (section 15.4.9). [TEST] | One `sys_security_acl_role` row per role [TEST] |

The write test on the PDI gave this order of records. [TEST]

| Step | Records written |
|---|---|
| Create experience | `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl` (type `ux_route`, operation read), `sys_security_acl_role` (`canvas_user`) |
| First open of the experience in UI Builder | Two `sys_ux_page_property` rows: `chrome_header` and `chrome_footer`, both type `json` |
| Create page "Home" from scratch | `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` = `home`), `sys_ux_macroponent` (category `page`), `sys_ux_screen`, `sys_uib_screen_test_values` |

The route ACL name depends on the scope. A Global experience gets `now.<path>.*`. A scoped experience gets `x.<vendor>.<path>.*`. [TEST] A store application with an `sn_` scope gets `now.<path>.*`. [PDI]

This short rule has one exception. A business rule on `sys_ux_app_route` builds the prefix in four steps. In that rule, a scope that starts with `x_sn_` or `x_snc_` gets `now`. One exported app fits the rule. One Share file does not fit it. [PDI] [GH] [SHARE] [UNSURE] Chapter 18, section 18.7.8, gives the four steps and the evidence.

UI Builder writes every row to the current update set of the selected application. [TEST]

One community app confirms this order of records. The app is "Cafeteria Management" in the scope `x_1183263_servic_0`. Its export holds the records of each UI Builder step, with the creation times. [GH]

| UI Builder step | Records in the export | Creation time |
|---|---|---|
| Create experience | `sys_ux_page_registry` and `sys_ux_app_config` | `2024-10-28 10:18:04`, the same second |
| Side effect | `sys_security_acl` of type `ux_route`, name `x.1183263.cafteria-management-workspace.*`, and `sys_security_acl_role` for `canvas_user`. The user `system` created both. | `10:18:06` and `10:18:07` |
| Side effect | Page properties `chrome_header` and `chrome_footer`, type `json` | `10:18:12` |
| Save the experience settings with two side navigation items | Page property `chrome_toolbar` (type `json`), page property `globalSearchDataConfigId` (type `string`), one `m2m_app_config_theme` row. The same save rewrote `chrome_header` and `chrome_footer`. | `2024-10-29 09:25:30`, the same second |

The last row is a reading of the shared time. The export alone does not prove that one save wrote all five rows. [GH] Test B1-16 proved the link on the PDI. [TEST]

Test B1-16 made an experience with Create > Experience in UI Builder 30.1.12 and saved the Experience settings four times. [TEST] The experience was Global, with the path `uibm-s16`.

| Click | Records written |
|---|---|
| Create > Experience > **Create** | `sys_ux_app_config`, `sys_ux_page_registry`, the `ux_route` ACL `now.uibm-s16.*` with the role `canvas_user`. No `sys_ux_page_property` row. |
| First open of the experience | `chrome_header` and `chrome_footer`, both `type` = `json`, about 60 seconds after the create |
| First settings Save (any change) | New rows `alert_auto_dismiss_config` (`type` = `string`, JSON text), `auto_expand_now_alert_message` (`type` = `boolean`, `false`) and `globalSearchDataConfigId` (`type` = `string`, the text `null`). Updates of `chrome_header` and `chrome_footer`. One `m2m_app_config_theme` row with an empty `theme`. |
| Save with the first side navigation item | New row `chrome_toolbar`, `type` = `json` (9.4.4) |
| Tick **Turn on notifications**, Save | `chrome_header.privatePage.notificationsEnabled` = `true` |
| Tick **Show global search**, Save | `chrome_header.privatePage.searchEnabled` = `true`; `globalSearchDataConfigId` = the sys_id of the search source (9.9.1) |
| Every settings Save, when the `m2m_app_config_theme` row has an empty `theme` | Delete of the `m2m_app_config_theme` row of the experience, then insert of a new row with an empty `theme` and `order` = 0 |
| Every settings Save, when the row holds a theme | No write to the row (test UIBT-F1) |

**Correction (test UIBT-F1).** A settings Save does not remove a theme. The builder deletes and inserts the `m2m_app_config_theme` row only when the row has an empty `theme`. This is what test B1-16 saw, also for a Save that changed only an alert option. Test UIBT-F1 saved the settings twice over a row that held a theme. [TEST] The row kept its sys_id, its `theme` and `sys_mod_count` 0. So a workspace that gets its theme from this row keeps the theme. The test used one experience on the Workspace App Shell (section 11.13.12).

The first settings Save also changes three default keys. It adds `chrome_header.privatePage.notificationsEnabled` = `false`. It removes `chrome_header.publicPage.menuEnabled`. It removes `enable_footer_bar` and `enable_footer_topbar` from `chrome_footer`. This explains the values in the export from 2024 below.

The settings page of UI Builder 30.1.12 has no app shell field. Its sections are General, Configure alerts, Branding and theming, Side navigation, Notifications and Global search. The experience overview shows the app shell as plain text. So the builder cannot change the app shell after Create. [TEST]

Three details of that export matter to a generator. [GH]

- The `path` is the typed name in lower case with hyphens: `cafteria-management-workspace`.
- The value of `globalSearchDataConfigId` is the 4-character text `null`.
- The `m2m_app_config_theme` row has an empty `theme`. It has only `ux_app_configuration` and `order` = 0.

The ACL row has `local_or_existing` = `Local`, `decision_type` = `allow` and `admin_overrides` = `true`. [GH] The `Workspace()` function of the Fluent SDK does not write this ACL (9.3.3).

The two chrome properties that UI Builder writes have these values. [TEST] [SHARE]

```json
{"privatePage":{"userPrefsEnabled":false,"searchEnabled":false,"currentScreenLinkConfiguration":{},"globalTools":{"collapsingMenuId":0,"primaryItems":[],"secondaryItems":[]}},"publicPage":{"menuEnabled":false,"searchEnabled":false,"logoRoute":{},"actionButtons":[]}}
```

```json
{"public_page":{"enable_footer_topbar":false,"footer_topbar_options":{},"enable_footer_bar":false,"footer_bar_options":{}}}
```

The first value is `chrome_header`. The second value is `chrome_footer`.

The values change at the first settings Save (test B1-16, table above). [TEST] In the "Cafeteria Management" export from 2024, `chrome_header.privatePage` also has `notificationsEnabled` = `false`. Its `publicPage` has no `menuEnabled` key. Its `chrome_footer` is `{"public_page":{"footer_topbar_options":{},"footer_bar_options":{}}}`. The export shows these values after one save of the experience settings. [GH]

Opening an existing experience in UI Builder can also write rows. The test opened SOW with a scoped application selected. UI Builder created a `chrome_footer` row on SOW in that scoped application. [TEST]

A workspace from this dialog is an empty shell. It has no pages, no tabs and no side navigation. [VID O9wzfnGujvY 19:53] [VID rYC-uvFaa_8 25:32] The author must add the rest. One ServiceNow video lists the steps in this order. [VID rYC-uvFaa_8 18:43]

| Step | What the author does | Record that results |
|---|---|---|
| 1 | Create a page `record` from the "Standard record" template | Route `record` with fields `table,sysId`, screen, macroponent |
| 2 | Create a list page from a list template | Route `list` |
| 3 | Create a page `home` | Route `home` |
| 4 | Set the landing path in the experience settings | `sys_ux_app_config.landing_path` |
| 5 | Add side navigation items Home and List | Page property `chrome_toolbar` |
| 6 | Add the UX Application Category M2M row with category Workspace | `sys_ux_registry_m2m_category` |
| 7 | Add the page property `chrome_tab` (type `json`) | `sys_ux_page_property` |
| 8 | Add the page property `chrome_main` (type `json`) | `sys_ux_page_property` |
| 9 | Create a UX List Menu Configuration with a category and a list | `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list` |
| 10 | Add the page property `listConfigId` with the configuration sys_id | `sys_ux_page_property` |
| 11 | Add the page property `actionConfigId` with a UX Action Configuration sys_id | `sys_ux_page_property`, `sys_ux_action_config` |

The speaker copies the `chrome_tab` and `chrome_main` values from another workspace. [VID rYC-uvFaa_8 30:49] A second video gives a shorter list: the category row, a landing path that matches a real page, and the page properties `chrome_tab` and `actionConfigId`. [VID Y8gfGxmj-zM 10:34]

Without a landing path that matches a page, the workspace shows "Page not found". [VID 2gp_fgKEWcc 2:00]

The "Cafeteria Management" export shows the records behind steps 5, 6, 7, 9 and 10. [GH]

| Step | Record in the export |
|---|---|
| 5 | `chrome_toolbar` with the items `home` and `list` (9.4.4) |
| 6 | `sys_ux_registry_m2m_category` with `experience_category` = `afb4e3e173322010f0ca1e666bf6a726` and `order` = 500 |
| 7 | `chrome_tab` with type `json` (9.4.5) |
| 9 | One `sys_ux_list_menu_config`, two `sys_ux_list_category` rows and six `sys_ux_list` rows |
| 10 | `listConfigId` with type `string` and the sys_id of the configuration as the value |

The author made the rows of steps 7 and 10 on the platform form. Both rows have `sys_ux_page_property.suffix` equal to `name`. The four rows that UI Builder wrote have an empty `suffix`. All six rows have the same `unique_name` pattern (9.14.1). So `suffix` did not change `unique_name`. [GH] The export does not show whether `suffix` matters at run time. [UNSURE]

The same app copied the List template and the "Standard record" template. The copy is a deep copy. It also brings rows from the source application. [GH]

- The copy gets a new `sys_ux_macroponent` row and new `sys_ux_client_script` rows. References inside the copy point at the new sys_ids.
- The copy brings five `sys_ux_addon_event_mapping` rows. Their `source_da` still points at declarative actions of the platform, such as `create_new`.
- The copy brings two nested routes for the element `modalContainerViewport`. One route kept `app_config` = `4d69d0ed73c4301045216238edf6a7ea`. That sys_id is the SOW app configuration. The other route has an empty `app_config`.
- The viewport of the copied list page has the `defaultRoute` `list_modal_page`. The app has no route with that `route_type`. [UNSURE]

So a page that an author copies from a template is not a clean set of rows. A generator must not treat such an export as a minimal example.

![Page templates in UI Builder, with "Standard record" first](../images/11-page-templates.jpg)

### 9.3.2 App Engine Studio and Workspace Builder

App Engine Studio has a wizard that generates a workspace for a custom application. Workspace Builder is the store application "Workspace Builder for App Engine". It edits a generated workspace in a preview canvas. [DOC]

The wizard asks for these values. [DOC]

| Field | Rule |
|---|---|
| Name | The workspace name |
| Description | Free text |
| URL | The URL path |
| Roles | "You must specify at least one role" [DOC] |
| Primary Table | The main table of the workspace |
| Secondary Tables | Only tables with default views. The wizard generates a record page for each table. [DOC] |

One video shows that the wizard did not offer `incident` as the primary table. The speaker gives the reason that `incident` is a child of `task`. [VID ktoBZ_GBg3I 0:50] The default primary table is `task` when the application has no tables. [VID -jd7_dDKKxU 12:00]

The wizard creates these default pages. [DOC]

| Page | Notes |
|---|---|
| Home | A dashboard record named after the application backs the page. [VID -jd7_dDKKxU 14:18] |
| List | A primary table that extends `task` gets several lists, such as Open with `active=true`. Another table gets only "All". [VID cGVDIlO0oco 6:02] |
| Record | One record page per table, with related lists [DOC] [VID -jd7_dDKKxU 14:18] |
| Search | [DOC] |
| Analytics Overview | With Analytics Q&A, Indicator Scorecard and Dashboards Overview [DOC] |

The wizard also adds a "New" entry for each table to the "+" menu. [VID -jd7_dDKKxU 14:18] The generated workspace has no inbox, no presence and no agent chat. [VID rG8yXWN8ouA 0:51]

A workspace from App Engine Studio uses tabbed navigation. The author cannot change that later. A workspace with breadcrumb navigation must come from UI Builder. [DOC]

Workspace Builder has limits. [DOC]

- It edits the home page, the list pages and the contextual side panel of the record page.
- The author cannot hide or remove the home page.
- A workspace needs a home page and lists to be editable in Workspace Builder.
- Removing the list page or its route forces the author to use UI Builder.
- A workspace created before the Tokyo release must be edited in UI Builder.
- It works only on workspaces that App Engine Studio created. It does not open shipped workspaces such as SOW. [VID UIpIx6n_uyg 14:33]
- An author who edits a page other than the home page must work on a variant or a copy. The documents say that otherwise the pages "won't get the latest code in a system upgrade". [DOC]
- An application made from an application template cannot add a playbook or a contextual side panel in Workspace Builder. [DOC]

Workspace Builder has two groups of settings. [DOC]

| Group | Settings |
|---|---|
| General | Name, URL, Description, User access, Search configuration, Workspace theme |
| Record navigation | Navigation type, Table, Label |

One video describes the generated home page. It has a "My work" list. To change the table of that list, the author makes a variant of the home page and changes the Table property of the list. [VID cO9wiUCRY7k 6:31]

One GitHub repository holds a generated workspace with 16 page properties. The notes do not say which wizard generated it. [GH] [UNSURE] The table shows the 16 names. It is the best record of a full generated set.

| `sys_ux_page_property.name` | `type` | Value or target |
|---|---|---|
| `chrome_header` | `json` | Header configuration (9.4.3) |
| `chrome_toolbar` | `json` | Side navigation (9.4.4) |
| `chrome_tab` | `json` | Tabs (9.4.5) |
| `chrome_main` | `json` | `{"maxCachedPageCount":5,"maxActivePageCount":3,"timeLeftWarning":15}` |
| `chrome_footer` | `json` | `{"public_page":{"footer_topbar_options":{},"footer_bar_options":{}}}` |
| `chrome_preferences` | `json` | An array of user preference names (9.4.7) |
| `chrome_notification_uiRoute` | `string` | `cb1af195872023002941b53046cb0b4e` |
| `view` | `string` | A `sys_ui_view.name` such as `workspace-uampi-conference-notes-0` |
| `listConfigId` | `string` | sys_id of a `sys_ux_list_menu_config` row |
| `ribbonConfigId` | `string` | sys_id of a `sys_ux_ribbon_config` row |
| `ribbonLocation` | `string` | `sidebar` |
| `wbApplicabilityConfigId` | `string` | sys_id of a `sys_ux_applicability` row. Description: "sys_ux_applicability sys_id for Workspace audience" |
| `actionConfigId` | `string` | sys_id of a `sys_ux_action_config` row |
| `routeConfigId` | `string` | sys_id of a `sys_ux_dynamic_route_config` row |
| `globalSearchDataConfigId` | `string` | sys_id of a `sys_search_context_config` row |
| `global_search_configurations` | `json` | `{"globalSearchViewConfigId":"97a574ea53c0130084acddeeff7b12a6","globalSearchRoute":"search"}` |

The same repository ships a generated view (`sys_ui_view`) and list layouts for that view. [GH] A second generated workspace in the repositories adds `viewRuleConfigId`. [GH] One video from the Washington release says the wizard did not create `viewRuleConfigId`. [VID ktoBZ_GBg3I 5:52]

### 9.3.3 Fluent SDK: `Workspace()`

Fluent is the TypeScript language of the ServiceNow SDK. The function `Workspace()` creates a workspace from one call. [SDK]

```typescript
import { Workspace } from '@servicenow/sdk/core'

export const BasicWorkspaceExample = Workspace({
    $id: Now.ID['basic-workspace'],
    title: 'Test Workspace',
    path: 'test_workspace',
    tables: ['incident', 'problem', 'sys_user'],
})
```

| Property | Required | Default | Record field |
|---|---|---|---|
| `$id` | Yes | none | sys_id of the `sys_ux_page_registry` row [SDK] |
| `title` | Yes | none | `sys_ux_page_registry.title` and `sys_ux_app_config.name` [SDK] |
| `path` | Yes | none | `sys_ux_page_registry.path` [SDK] |
| `landingPath` | No | `home` | `sys_ux_app_config.landing_path` [SDK] |
| `active` | No | `true` | `sys_ux_page_registry.active`. The build always writes `sys_ux_app_config.active` = `true`. [SDK] |
| `order` | No | `1000` | `sys_ux_registry_m2m_category.order` [SDK] |
| `listConfig` | No | `d305c0a873601010a0a79329faf6a7cb` | Value of the page property `listConfigId` [SDK] |
| `tables` | No | none | The `newTabMenu` array inside the page property `chrome_tab` [SDK] |
| `defaultRecordOverrides` | No | `{}` | Field overrides for the generated records [SDK] |

The default `listConfig` sys_id is the list menu configuration "Default" in the Global scope. [PDI]

One call writes 23 records. [SDK] [TEST]

| Table | Rows | Notes |
|---|---|---|
| `sys_ux_page_registry` | 1 | `root_macroponent` = `c276387cc331101080d6d3658940ddd2`, `parent_app` = `c86a62e2c7022010099a308dc7c26022`, `admin_panel_table` = `sys_ux_app_config` |
| `sys_ux_app_config` | 1 | `description` = "Workspace created by Fluent" |
| `sys_ux_registry_m2m_category` | 1 | `experience_category` = `afb4e3e173322010f0ca1e666bf6a726` |
| `sys_ux_page_property` | 7 | `chrome_toolbar`, `view`, `wbApplicabilityConfigId`, `chrome_tab`, `listConfigId`, `chrome_header`, `chrome_footer` |
| `sys_ux_screen_type` | 4 | One per page |
| `sys_ux_app_route` | 4 | One per page |
| `sys_ux_screen` | 4 | One per page |
| `sys_ux_macroponent` | 1 | Only the record page, named "Record Default" |

The four pages have these values. [SDK]

| Page | `sys_ux_app_route.route_type` | `sys_ux_app_route.fields` | `sys_ux_app_route.optional_parameters` | `sys_ux_screen.macroponent` |
|---|---|---|---|---|
| Record Default | `record` | `table,sysId` | `query,extraParams,views,selectedTab` | A new macroponent per workspace |
| List Page | `list` | empty | `listId` | `2c08111d0fc21010036a83fa68767ef6`, name "List", scope `sn_uib_base_aw` [PDI] |
| Dashboards Default | `home` | empty | `sysId,edit,tabSysId,filter,element` | `163a913b532c0110aab9ddeeff7b1241`, name "Dashboards", scope `sn_app_analytics_w` [PDI] |
| Simple List | `simplelist` | `table` | `listTitle,query,disableInlineEditing` | `8515f3e853031010ffa5ddeeff7b1297`, name "Simple List", scope `sn_uib_base_aw` [PDI] |

Three of the four screens point at shipped page macroponents. The workspace does not own those pages. [SDK]

The page property values that `Workspace()` writes are these. [SDK]

| `name` | `type` | `value` |
|---|---|---|
| `chrome_toolbar` | `json` | Two items, `home` and `list` (9.4.4) |
| `view` | `string` | `workspace-<sys_ux_app_config sys_id>` |
| `wbApplicabilityConfigId` | `string` | The `sys_ux_app_config` sys_id |
| `chrome_tab` | `json` | One `newTabMenu` entry per table in `tables` (9.4.5) |
| `listConfigId` | `string` | The `listConfig` value |
| `chrome_header` | `json` | The same value that UI Builder writes (9.3.1) |
| `chrome_footer` | `json` | The same value that UI Builder writes (9.3.1) |

Two of these values look odd. The property `view` names a view that the build does not create. The property `wbApplicabilityConfigId` holds an app configuration sys_id, but the name suggests a `sys_ux_applicability` sys_id. Two write tests show the effect. [TEST] The value `workspace-<app config sys_id>` names no `sys_ui_view` row. The form then falls back to the default view (test UIBT-54). The app configuration sys_id in `wbApplicabilityConfigId` does no harm (test UIBT-50). The test did not try a `sys_ux_applicability` sys_id there.

`Workspace()` does not create these records. [SDK] [TEST]

- A list menu configuration. Use `UxListMenuConfig()` (9.5.8).
- An audience. An audience is a `sys_ux_applicability` row that names roles. Use `Applicability()`.
- A route ACL. Use `Acl()` with `type: 'ux_route'`.
- A dashboard. Use `Dashboard()` (9.10.4).
- The page properties `chrome_main` and `actionConfigId`.

The SDK guide gives this ACL for a workspace with the path `asset-management`. [SDK]

```typescript
Acl({
  $id: Now.ID['asset_management_workspace_ACL'],
  localOrExisting: 'Existing',
  type: 'ux_route',
  operation: 'read',
  roles: ['x_snc_asset.user'],
  table: 'now',
  field: 'asset-management.*',
});
```

The guide says "The dashboard is mandatory for the workspace to function correctly". [SDK] The test workspace had no dashboard. Its home page loaded and showed "You don't have any dashboards yet". [TEST] Test UIBT-55 later added a dashboard to a workspace of the same shape. The home page then showed it (section 9.10.2). [TEST]

An install from the SDK is an application install. It writes no `sys_update_set` row and no `sys_update_xml` row. [TEST] The install does not run the business rule that fills `sys_ux_page_property.unique_name`. The test application had 8 page property rows: the 7 rows from `Workspace()` and one extra test row. All 8 rows had an empty `unique_name`. [TEST] The test did not check whether the empty value matters at run time. Test UIBT-103 checked it for rows from an update set commit: rows with an empty `unique_name` gave the header menu, the search box and the footer, and UI Builder used them. [TEST] The field is also not unique: two rows with one name got the same value. [TEST] Route-level properties with an empty value are not tested. [UNSURE] A Table API insert is different. It runs the business rule. Test UIBT-50 sent seven page property rows with an empty `unique_name`. The instance stored `global.<registry sys_id>.root.global.<name>` on all seven. [TEST]

The SDK can read a workspace back from an instance. It regenerates the 23 default records and compares each field. It writes each record that differs into `defaultRecordOverrides`. A page that the author added in UI Builder is not part of the `Workspace()` call. The SDK reports such rows as `unhandledRecords`. [SDK]

### 9.3.4 By hand in platform forms

An older path uses the platform forms. The user opens Now Experience Framework > Experiences and creates a row. The form asks for Title, App shell, URL path and Admin panel. The admin panel is a new UX App Configuration row with a name, an icon and a landing page. The user then opens the admin panel record and chooses "Open in UI Builder". [VID i6YusOVasao 1:38]

A transpiler writes the same rows as update set XML. Section 9.14 lists the minimal set.

### 9.3.5 Other generators

A feature named UI generation builds a landing page, a filtered list and a simple record page. It also builds the "+" entry, the list menu and the list page. [VID 0BHBzarHrT8 12:05]

Before the Quebec release, the Guided App Creator made legacy workspaces. The user chose tabbed or single page layout there. [VID M1lsoidXHzw 10:23] Section 9.8 covers the legacy tables.

## 9.4 The Workspace App Shell

### 9.4.1 What the shell is

The Workspace App Shell is one `sys_ux_macroponent` row. [PDI]

| Field | Value |
|---|---|
| `sys_id` | `c276387cc331101080d6d3658940ddd2` |
| `name` | Workspace App Shell |
| `category` | `chrome` (label "App Shell UI") |
| `sys_scope` | `sn_app_shell_aw`, name "Workspace App Shell" |
| `extends` | `76a83a645b122010b913030a1d81c780`, name "UXR Base Experience Shell" |
| `props` | `[{fieldType:"string", label:"Application Id", name:"appId", valueType:"string"}]` |
| `root_component_definition` | `{"hasUtilityPanel": true}` |

The prop `appId` is the sys_id of the `sys_ux_page_registry` row. [PDI]

### 9.4.2 How page properties reach the shell

The shell has a data resource with the element id `uxr_app_shell_data_source_1`. A data resource is a named data source on a page. Its label is "UXR App Shell Data Source". It takes the input `uxPageRegistrySysId` from the prop `appId`. [PDI]

The data resource returns an output named `uxPropertiesAndAuthRoutes`. Each page property of the experience is one key in that output. The shell binds its parts to these keys. [PDI]

| Shell element | Component | Reads |
|---|---|---|
| `wsLayout` | `sn-canvas-layout` | `chrome_header`, `chrome_notification_uiRoute`, `global_search_configurations` |
| `wsTabsData` | `sn-canvas-tabsdata` | `chrome_tab` |
| `wsToolbar` | `sn-canvas-toolbar` | `chrome_toolbar`, through the data resource `uxr_chrome_state_manager_1` |
| `wsTabs` | `sn-canvas-tabs` | The main tab bar |
| `wsSubTabs` | `sn-canvas-tabs` | The sub-tab bar |
| `wsContent` | `sn-canvas-main` | `chrome_main`, as the prop `mainConfig` |
| `wsInboxSidebar` | viewport | The route `inbox-sidebar`, and `chrome_tab.maxMainTabLimit` |

A viewport is an element that renders another page inside it.

![How the shell reads the chrome properties](../diagrams/ch09-shell-layout.svg)

A page inside the workspace reads the same properties with a context binding of category `app`. For example, a list menu binds its configuration to `@context.app.listConfigId`. [GH] [VID pZD_ClasOGc 4:30]

The official documents list the `chrome_*` properties but give no JSON shape for them. [DOC] The shapes below come from the PDI, the SDK and the repositories. Chapter 3 lists every key.

### 9.4.3 `chrome_header`

`chrome_header` configures the header of the workspace. The Next Experience frame draws the header from this value. [PDI]

The SOW value has this structure. [PDI]

```
privatePage:
  notificationsEnabled: true
  searchEnabled: true
  userPrefsEnabled: true
  currentScreenLinkConfiguration: { _roles: ["workspace_admin"], enabled: true, position: 150 }
  globalTools:
    collapsingMenuId: 0
    primaryItems: [ user menu with "Configure workspace", "Settings", "Logout" ]
    secondaryItems: []
publicPage: { actionButtons: [] }
```

| Key | Meaning | Evidence |
|---|---|---|
| `privatePage` | Settings for a logged-in user | [GH] |
| `publicPage` | Settings for a public page | [GH] |
| `privatePage.notificationsEnabled` | Turns on notifications in the header | [PDI] |
| `privatePage.searchEnabled` | Turns on the search box. `false` removes the box. | [PDI] [VID V-wu7gaAzuc 15:39] |
| `privatePage.userPrefsEnabled` | Turns on the user preferences | [PDI] |
| `_roles` | An array of role names that gates one item | [PDI] |
| item `type` | `menu`, `navigation`, `toggle` or `divider` | [PDI] [GH] |
| toggle `value._meta` | Binds a toggle to a user preference, with `_type` = `userPreferences` | [PDI] |

The SOW user menu has an item "Configure workspace" for the role `ui_builder_admin`. It opens `/nav_to.do?uri=/sys_ux_app_config.do?sys_id=4d69d0ed73c4301045216238edf6a7ea`. [PDI]

The "Settings" menu in SOW has five toggles. [PDI]

| Label | User preference | Default |
|---|---|---|
| Show ribbon | `workspace.showRibbon` | true |
| Show sidebar | `workspace.showAgentAssist` | true |
| Wrap list text | `workspace.wrapListText` | false |
| Show Banners | `workspace.notifications.showPopups` | true |
| Show Badge Count | `workspace.notifications.showBadgeCount` | true |

In the experience settings of UI Builder, "Turn on notifications" and "Show global search" edit this property. Each has an "Advanced settings" link that opens the JSON in the platform. [DOC]

Test B1-16 ticked both switches in UI Builder 30.1.12. [TEST] **Turn on notifications** set `privatePage.notificationsEnabled` from `false` to `true`. It wrote no other row and no `chrome_notification_uiRoute` property. **Show global search** set `privatePage.searchEnabled` to `true`. It also filled the property `globalSearchDataConfigId` (9.9.1). Both "Advanced settings" links open the `chrome_header` property row. At run time the header then showed the search icon.

Test UIBT-10 wrote changed `chrome_header` and `chrome_footer` values for two new experiences. [TEST] The header value had `searchEnabled` = `true` and one menu "UIBM T10 Menu" in `globalTools.primaryItems`. The footer value had `enable_footer_topbar` = `true` and `enable_footer_bar` = `true`. One experience used the Workspace App Shell. The other used the Portal App Shell (Deprecated).

The result differs by shell. [TEST] On the portal shell the header showed a search box and a user menu with our items. The page also had a footer element. On the Workspace App Shell, inside Unified Navigation, nothing of these values was visible. The instance stored the values as sent in both cases. So in this test the changed values acted on the portal shell only. The test does not explain how the SOW user menu reaches the header. [UNSURE]

On the insert, the instance filled `sys_ux_page_property.required_translations` with the three menu labels. [TEST] So a rule reads the labels of the form `{"translatable":true,"message":"..."}` from a page property.

### 9.4.4 `chrome_toolbar`: the side navigation

`chrome_toolbar` is a JSON array. Each object is one icon in the left side navigation. Speakers also call it the "L1 menu". [PDI] [VID sOQzachwvCc 18:19] The documents describe the property as "Level 1 toolbar configuration." [DOC]

`Workspace()` writes this value. [SDK]

```json
[
  {"id":"home","label":{"translatable":true,"message":"Home"},"icon":"home-fill",
   "routeInfo":{"route":"home"},"group":"top","order":100,
   "badge":{},"presence":{},"availability":{},"viewportInfo":{}},
  {"id":"list","label":{"translatable":true,"message":"List"},"icon":"list-fill",
   "routeInfo":{"route":"list"},"group":"top","order":200,
   "badge":{},"presence":{},"availability":{},"viewportInfo":{}}
]
```

| Key | Meaning | Evidence |
|---|---|---|
| `id` | A unique id for the item | [PDI] |
| `label.message` | The hover label | [PDI] |
| `label.translatable` | Marks the label for translation | [VID YKHqQ7Rm-Wo 2:05] |
| `icon` | An icon name, such as `home-outline` or `list-fill` | [PDI] [SDK] |
| `routeInfo.route` | A `sys_ux_app_route.route_type` of the workspace | [PDI] |
| `routeInfo.fields` | Required route parameters, such as `{"table":"...","sysId":"-1"}`. An item with `{"route":"shift","fields":{"mode":"runbook"}}` works (test OPS-1). | [GH] [TEST] |
| `routeInfo.optionalParams` | Optional route parameters, such as `{"configId":"<sys_id>"}` | [SHARE] |
| `group` | `top` or bottom placement | [PDI] [DOC] |
| `order` | Sort order | [PDI] |
| `badge` | A counter, such as `{"count":0}` on the inbox. `{"count":7}` shows the badge "7" on the icon (test UIBT-137). | [PDI] [TEST] |
| `presence` | Empty in all samples. `{"status":"available"}` shows a presence dot on the icon (test UIBT-137). | [PDI] [TEST] |
| `availability.roles` | An array that holds one comma-joined string of role names. It is not a safe way to hide an item: in test OPS-1 the shell drew the icon for a user without the role too (see below). | [PDI] [TEST] |
| `availability.plugin` | A plugin id that must be active, such as `com.glide.awa` | [PDI] |
| `viewportInfo` | A viewport target. The SOW inbox uses `{route:"inbox-sidebar", fields:{opened:false}, viewportElementId:"wsInboxSidebar"}`. | [PDI] |
| `show` | `false` on the SOW inbox item. `false` hides the icon. A tab of the item's route still takes its label and icon from the hidden item (test UIBT-137). The hidden item also keeps its route in the first tab (test OPS-1, section 9.4.5). | [PDI] [TEST] |

Test UIBT-137 also proved the value `group` = `bottom`. The icon then sits at the bottom end of the side navigation. [TEST]

SOW has six items. [PDI]

| `id` | Label | `icon` | `routeInfo.route` | `order` | `availability` |
|---|---|---|---|---|---|
| `home` | Home | `home-outline` | `home` | 100 | roles `itil,sn_sow.sow_home,sn_sow_srm.srm_responder` |
| `inbox` | Inbox | `inbox-outline` | `inbox` | 150 | roles `awa_agent`, plugin `com.glide.awa` |
| `list` | List | `list-outline` | `list` | 200 | roles `itil,sn_sow.sow_list` |
| `teams` | Teams | `user-group-outline` | `teams` | 300 | plugin `com.snc.on_call_rotation` |
| `schedules` | Schedules | `calendar-clock-outline` | `schedules` | 400 | 7 roles, plugin `com.snc.on_call_rotation` |
| `it-agent-dashboard` | Dashboard | `activity-outline` | `dashboard` | 500 | roles `itil,sn_sow.it_agent_dashboard_user` |

Five of the six `routeInfo.route` values match a route of SOW on the PDI: `home`, `list`, `teams`, `schedules` and `dashboard`. SOW has no route with the `route_type` `inbox` or `inbox-sidebar` among its 85 routes on the PDI. The inbox item also needs the plugin `com.glide.awa`. [PDI] Section 9.4.9 covers the inbox.

The experience settings of UI Builder have a "Side navigation" section. It edits this property. [DOC] [VID BbkUbv8BfAI 29:17]

![The Side navigation section of the SOW experience settings. The columns are URL path, Icon, Label and Group. It has six rows.](../images/req-ch09-01.jpg)

| Setting | Stored key |
|---|---|
| URL path (the page) | `routeInfo.route` |
| Icon | `icon` |
| Label | `label.message` |
| Group (Top or Bottom) | `group` |

The documents say "You can add up to seven pages to your side navigation." [DOC] The "Advanced side navigation settings" link opens the `sys_ux_page_property` row. [DOC]

Known problems with the side navigation:

- The `sys_ux_page_property.type` of `chrome_toolbar` must be `json`. This rule is safe. Every stored sample has the type `json`. [PDI] [SDK] [GH]
- UI Builder 30.1.12 writes the row with the type `json`. Test B1-16 added one item in the Side navigation section, and the icon showed at once. [TEST] One export from October 2024 shows the same type. [GH] Two older videos show UI Builder writing the row with the type `string`, and no side navigation until the type was `json`. [VID z27BOcWKqQM 6:16] [VID BU79zq1-L6g 21:11]
- An item that points at a page with required parameters, and does not give them, shows "Page not found". The record page is such a page. [VID HR32lso2q1Y 5:13] Give the values in `routeInfo.fields`. Test OPS-1 did this for a page with one required parameter, and the route opened. [TEST]
- `availability.roles` did not hide an icon. Test OPS-1 is a native game of 16 pages in a workspace shell (dev435256, UI Builder 30.1.12, desktop Chrome, 2026-12-24). It gave one item `"availability": {"roles": ["x_906694_opsfloor.lead"]}`. The shell drew the icon for a user without that role too. The cause is not known. [TEST] [UNSURE] The game now sets `"show": false` on the item and opens the page with a button and a link in the All menu. The access rule of the page is what keeps other users out.
- The tooltip of an icon can cover the icon above it (seen with the two small games of section 9.4.5). That is how the shell works. [TEST]
- An item whose `routeInfo.route` names no route opens a tab "Not found" with the text "Page not found". Test UIBT-52 proved this. [TEST]
- A duplicate object gives two icons that highlight together. [VID FPH6RTC0P7c 0:00]
- An icon did not render in one video. The presenter typed the icon name by hand in the advanced settings. [VID 94NunUG9KyE 4:48]
- Copying the SOW inbox object into another workspace adds the Inbox icon. The inbox pages must also exist in that workspace. [VID T4s4rCz5iVw 13:55]

- One video repairs a workspace with no side navigation. The presenter copies the `chrome_toolbar` value from another workspace and sets the type to `json`. The presenter then replaces the route with the route of the own page. After that, the "Side navigation" section works. [VID k8ORDYeI7fQ 11:39]
- A change that the author saves in UI Builder shows in the workspace after a refresh of the browser tab. [VID WsJ4SX35LPA 0:53]

The item that the builder wrote in test B1-16 has ten keys. [TEST]

```json
[{"id":"home","label":{"translatable":true,"message":"UIBM S16 Nav Home"},
  "icon":"home-outline","routeInfo":{"route":"home"},"group":"top","order":100,
  "badge":{},"presence":{},"availability":{},"viewportInfo":{}}]
```

The `id` is the route of the chosen page. The first item gets `order` = 100. The "Advanced settings" link of the Side navigation section opens this property row.

`sys_ux_page_property.required_translations` also holds the labels of the items. [GH] [SHARE] [TEST] The platform fills this field on insert. It reads each `{"translatable": true, "message": ...}` object in the JSON value. It does so for a row from the plain platform form too. In one export, the entries are in alphabetical order, not in the order of the JSON. [GH]

The "Side navigation" section of UI Builder writes the same item shape as `Workspace()`. The "Cafeteria Management" export has two items, `home` and `list`. Each item has `id`, `label`, `icon`, `routeInfo.route`, `group` = `top`, `order`, and the four empty objects `badge`, `presence`, `availability` and `viewportInfo`. The icons are `home-outline` and `list-outline`. Both items have `order` = 100. [GH] So two items can share one `order` value.

### 9.4.5 `chrome_tab`: tabs, sub-tabs and the "+" menu

`chrome_tab` turns on workspace tabs. It also holds the "+" menu and the tab limits. [PDI] [SDK]

![The "+" menu of Service Operations Workspace with New Interaction and New Incident.](../images/req-ch09-04.jpg)

`Workspace()` writes one `newTabMenu` entry per table. [SDK]

```json
{
  "contextual": ["record"],
  "newTabMenu": [
    {
      "label": { "translatable": true, "message": "New incident" },
      "routeInfo": { "route": "record", "fields": { "table": "incident", "sysId": "-1" }, "multiInstField": "sysId" },
      "condition": { "tableDescription": { "table": "incident", "canCreate": true } }
    }
  ],
  "maxMainTabLimit": 10,
  "maxTotalSubTabLimit": 30
}
```

| Key | Meaning | Evidence |
|---|---|---|
| `contextual` | An array of route types that open as a tab | [PDI] [VID YKHqQ7Rm-Wo 2:05] |
| `newTabMenu` | The entries of the "+" menu | [PDI] |
| `newTabMenu[].label.message` | The menu text | [PDI] |
| `newTabMenu[].routeInfo.route` | The route type of the target page | [PDI] |
| `newTabMenu[].routeInfo.fields` | The required parameters of that page. `sysId` = `-1` means a new record. | [PDI] [VID z27BOcWKqQM 7:15] |
| `newTabMenu[].routeInfo.params` | Optional parameters, such as a `query` that fills fields. Test UIBT-137 wrote `{query, listTitle}`. The entry opened `/now/uibm-t137/simplelist/incident/params/list-title/UIBM T137 P1/query/priority=1`. The list was filtered and titled. So `params` holds the optional parameters of the route. | [VID ahSTqx3AMTM 0:52] [TEST] |
| `newTabMenu[].routeInfo.multiInstField` | The field that makes one tab instance unique | [GH] |
| `newTabMenu[].condition.tableDescription` | Shows the entry only when the user can create on the table | [PDI] [VID YKHqQ7Rm-Wo 2:05] |
| `newTabMenu[].condition.roles` | An array of role names | [PDI] |
| `newTabMenu[].condition.plugin` | A plugin id that must be active | [PDI] |
| `maxMainTabLimit` | The maximum number of main tabs | [PDI] |
| `maxTotalSubTabLimit` | The maximum number of sub-tabs | [PDI] |

The key name `params` first came from a spoken description in a video. Test UIBT-137 then proved it. [TEST]

The menu label from `Workspace()` is the raw table name, such as "New incident". It is not the table label. [SDK]

A hand-made value in one export has the same keys. The "Cafeteria Management" app has `contextual` = `["record"]`, two `newTabMenu` entries, `maxMainTabLimit` = 10 and `maxTotalSubTabLimit` = 30. Each entry has `label`, `routeInfo` with `route`, `fields` and `multiInstField`, and `condition.tableDescription`. The labels are free text, such as "Order Food". [GH] [VID YKHqQ7Rm-Wo 2:05]

SOW has this value. [PDI]

```
contextual: ["record","kb_view","group-list","overall-experience","application"]
newTabMenu:
  New Interaction     route record, fields {table:"interaction", sysId:"-1"}, multiInstField "sysId"
                      condition: canCreate on interaction, roles ["sn_service_desk_agent","itil"]
  New Incident        route record, fields {table:"incident", sysId:"-1"}, multiInstField "sysId"
                      condition: canCreate on incident, roles ["sn_incident_write","itil"]
  New Change Request  route create-change-request-page, fields {}, multiInstField ""
                      condition: canCreate on change_request, plugin "com.snc.uib.sow_change"
  New Problem         route record, fields {table:"problem", sysId:"-1"}, multiInstField ""
                      condition: canCreate on problem, plugin "com.snc.uib.sow_problem"
maxMainTabLimit: 10
maxTotalSubTabLimit: 30
```

Tab behaviour at run time:

- A record that the user opens from a list opens in a main tab. [VID Xzd9dt6Lu-w 7:21]
- A record that the user opens from inside a record opens as a sub-tab in a second row. The sub-tabs change with the main tab. [VID w-TPY5-C0uw 7:30]
- Without `chrome_tab`, a record opens in the same view with no tabs. The user has no way back. [VID Y8gfGxmj-zM 86:00] [VID f9LgeUoMEE0 8:08]
- After the author adds `chrome_tab`, a Home tab appears and each record opens in its own tab. [VID Y8gfGxmj-zM 86:00]
- With one `newTabMenu` entry, "+" opens the new record page directly. [VID rYC-uvFaa_8 30:49]
- With two `newTabMenu` entries, "+" opens a menu with both entries. Test UIBT-53 wrote "New incident" and "New problem". "New problem" opened a new problem form in a tab. [TEST]
- The URL of a new record ends in `-1_uid_<n>`, for example `/now/uibm-t50/record/problem/-1_uid_1`. The key `multiInstField` = `sysId` makes this value (test UIBT-53). [TEST]
- Users can drag main tabs and sub-tabs to reorder them. The Home tab cannot move. [VID 8VscbX1FiSA 0:48]
- A dot on the tab marks a record with unsaved changes. [VID w-TPY5-C0uw 41:00] A page of your own can set the same dot from a script. Set it and clear it from the same event (test OPS-1, chapter 6, section 6.11.9). [TEST]

**Which page opens in the first tab (tests OPS-1, PV110-T13 and PV110-T14).** [TEST] PV110-T13 and PV110-T14 are two small games that a model built with prompt v1.10, as a scoped Fluent app and as an update set (2026-12-24, `tests/prompt-v1.10/results-T13-T14.md`).

- A route that is named in `chrome_toolbar` opens in the first tab, and its page stays in the browser when the user goes to another page of the list.
- Any other route opens a new tab. So tabs pile up when a page is missing from the list.
- An entry with `"show": false` has no icon, but its route still opens in the first tab. The entry needs the route and its required `fields`. OPS-1 has two such entries, one for each mode of its Shift page:

```json
{"id": "runbook", "label": {"translatable": true, "message": "Runbook"}, "icon": "change-outline",
 "routeInfo": {"route": "shift", "fields": {"mode": "runbook"}}, "group": "bottom", "order": 300, "show": false,
 "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {}}
```

- A button with the "Open page or URL" handler finds the page that is open already. It does not make a second one.
- The experience need not be in the Workspaces menu. The two pages of each small game stayed in the first tab without such an entry.
- The tab strip of this shell cannot be hidden. OPS-1 found no setting for it. A page with the platform header and no tabs is possible with another shell: the UXR Base Experience Shell under Unified Navigation (test PONDLIGHT; chapter 3, section 3.4).
- A script names the tab with `helpers.screen.updateStatus({title, icon})` (chapter 6, section 6.6.3).

A query in a "+" entry can fill fields on the new record. One video sets `priority=1^impact=1^urgency=1`. The speaker sets priority too, because the form does not calculate priority until save. [VID ahSTqx3AMTM 1:40]

In UI Builder, the path to this property is View experience settings > General > Advanced settings. [VID BbkUbv8BfAI 39:16]

### 9.4.6 `chrome_main`

`chrome_main` has the same value in SOW and in the generated workspace. [PDI] [GH]

```json
{"maxCachedPageCount":5,"maxActivePageCount":3,"timeLeftWarning":15}
```

The shell passes it to the element `wsContent` as the prop `mainConfig`. [PDI] The element `wsContent` is the component `sn-canvas-main`. The value reaches the prop `mainConfig` of `sn-canvas-main` (test UIBT-137). [TEST] The documents say only "Main configuration." [DOC]

Test UIBT-137 changed `maxCachedPageCount` from 5 to 1. [TEST] It is the number of pages that are not shown and are kept alive in the DOM. With 5, the page elements of earlier pages stay in the DOM. With 1, only one hidden page is kept, and the next one is dropped. The keys `maxActivePageCount` and `timeLeftWarning` were not tested. [UNSURE]

A page that is kept alive is not asleep. Its client state stays, and its timers go on. The shell tells the page through the page property `screen` with the key `isActive` (tests OPS-1, PV110-T13 and PV110-T14). [TEST] When the user comes back, "Page ready" does not fire again (code read). [PDI] Chapter 6, section 6.9.2, has the property and the handler. OPS-1 runs with `{"maxCachedPageCount":10,"maxActivePageCount":5,"timeLeftWarning":15}`. It did not test each key alone.

Nine experiences on the PDI have this property. [PDI] `Workspace()` does not write it. [SDK]

### 9.4.7 Other shell properties

| `sys_ux_page_property.name` | `type` | Value in SOW | Meaning |
|---|---|---|---|
| `chrome_preferences` | `json` | An array of 18 user preference names, such as `workspace.showRibbon`, `workspace.wrapListText`, `rowcount`, `glide.ui.date_format`, `list_export.fileType` | The user preferences that the shell loads. The documents say "User preferences for the app shell." [PDI] [DOC] |
| `chrome_notification_uiRoute` | `string` | `cb1af195872023002941b53046cb0b4e` | A sys_id for the notification tray. The documents leave the description unfinished. [DOC] The target is the `ui_notification_route` row "Agent Workspace" (read-only case UIBT-148). That table extends `notification_route` and has 2 rows. The other row is "Next Experience Route". This page property row is the only one with this name. [PDI] |
| `chrome_footer` | `json` | Not among the 32 SOW rows from the store application | Footer settings for a public page [PDI] |
| `featureRoutes` | `json` | See below | Maps a feature to the route that supports it [PDI] [DOC] |
| `alert_auto_dismiss_config` | `string` | JSON with `alertTypes` and `showTimer` | Auto-dismiss per alert type. Critical, high, moderate and warning are off with timeout 5. Info, positive and low are on with timeout 3. [PDI] |
| `auto_expand_now_alert_message` | `boolean` | `true` | Auto-expand of alert messages [PDI] |
| `fuzzyCount` | `json` | `{"default":-1}` | `-1` gives an exact record count on lists. A value N shows "N+". [PDI] [VID WLZoI1XLHSs 23:10] |

`featureRoutes` in SOW has these parts. [PDI]

| Feature | Route | Fields and parameters |
|---|---|---|
| `record._default` | `record` | fields `table`, `sysId`; params `selectedTabIndex`, `query` |
| `record.conditionalMappings[0]` | `kb_view` | When `table` is `kb_knowledge` or one of four `kb_template_*` tables |
| `list._default` | `list` | params `listId`, `tinyId` |
| `inbox._default` | `inbox` | A viewport target with `viewportInfo.route` = `inbox-sidebar` |

A link to a record from a notification needs a `featureRoutes` property. [DOC] The documents also name a fallback. The fallback uses the keys `experiencePriorityList` under `_default` and `conditionalExperienceMappings` in `globalNavigationConfig`. [DOC] Chapter 11 describes that configuration.

In-product notifications use Notification Triggers. The module path is Workspace Experience > Administration > Notification Triggers. A trigger has a name, a table, an insert or update choice, a condition and recipients. The author adds a content record and chooses "Next Experience". The notification then shows under the bell in the header and links to the record. [VID jK1PO0mlar4 14:30] [VID mzaUOKkZoRQ 4:31] The videos do not name the tables. [UNSURE]

The "Configure alerts" section of the experience settings edits the alert properties. An event-level setting overrides the experience setting. [DOC]

Test B1-16 used this section on a new experience in UI Builder 30.1.12. [TEST] The first settings Save created `alert_auto_dismiss_config` with `type` = `string` and a JSON text. All seven alert types had `enabled` = `false` and `timeout` = 5. The same Save created `auto_expand_now_alert_message` with `type` = `boolean` and the value `false`. A tick on **Auto-dismiss** for Info set `alertTypes.info.enabled` = `true` and `showTimer` = `true`. The field **Timeout (seconds)** shows only for a ticked type. So the SOW values in the table above are settings of SOW, not builder defaults.

### 9.4.8 The standard pages

A workspace has three main pages: the landing page, the list page and the record page. [VID ZWvozg3cmHw 5:09] The table shows the standard routes. The SOW column comes from the PDI. The Fluent column comes from the SDK.

| Page | `route_type` | `fields` in SOW | `optional_parameters` in SOW | Fluent `optional_parameters` |
|---|---|---|---|---|
| Home | `home` | empty | empty | `sysId,edit,tabSysId,filter,element` |
| List | `list` | empty | `listId,configId,tinyId` | `listId` |
| Record | `record` | `table,sysId` | `query,extraParams,views,selectedTabIndex,selectedTab` | `query,extraParams,views,selectedTab` |
| Simple List | `simplelist` | `table` | `listTitle,listView,disableInlineEditing,query,userPrefs` | `listTitle,query,disableInlineEditing` |
| Search results | `search` | `globalSearchViewConfigId` | `searchTerm` | not created |
| Dashboard | `dashboard` | empty | `sysId,tabSysId,filter,edit,element` | not created |

The route type is the contract between the shell and the pages. `chrome_toolbar` names `home` and `list`. `chrome_tab` names `record`. `global_search_configurations` names `search`. Dashboard drill-down needs the simple list page (9.10.5). A missing route gives "The page you're looking for could not be found". [VID yZVH38ikxcg 5:07]

The page types in the Create page dialog are None, Dashboard, Knowledge base, List and Record. A landing page gets the type Landing by default. [DOC]

The documents list the page properties that each list template reads. [DOC]

| Template | Page properties | Page parameters |
|---|---|---|
| List page | `actionConfigId`, `highlightedValueConfigId`, `listConfigId`, `routeConfigId`, `routeParentTables` | not listed |
| Simple List | `actionConfigId`, `highlightedValueConfigId`, `routeParentTables` | `table` (required), `listTitle`, `query`, `disableInlineEditing` |
| Search Results | `globalSearchDataConfigId`, `routeConfigId` | not listed |

### 9.4.9 Inbox and agent chat

The inbox is a workspace page for work that Advanced Work Assignment (AWA) sends to an agent. One ServiceNow speaker says the inbox page lives inside a workspace and does not work outside one. The same speaker says agent chat depends on the workspace. SOW has both. A custom workspace needs extra configuration. [VID DiDfB5d0qHE 22:55]

The shell has a part for the inbox. The element `wsInboxSidebar` is a viewport for the route `inbox-sidebar`. The SOW `chrome_toolbar` item `inbox` names the route `inbox` and that viewport. `featureRoutes` has an `inbox._default` entry for the same routes. [PDI]

One video adds the inbox and agent chat to a custom workspace. The presenter first activates the plugins Advanced Work Assignment and Agent Chat. The presenter then creates the pages "Inbox empty" (path `inbox`), "Inbox" (path `inbox-sidebar`) and "Agent chat shell" (path `chat`). The presenter copies the macroponent and route fields from another workspace. The presenter says the UI Builder editor alone cannot do this. [VID sU6qnKndb0o 0:06] The path `inbox-sidebar` is a doubtful caption reading in that video, but it matches the shell data on the PDI. [PDI]

A workspace from App Engine Studio has no inbox, no presence and no agent chat (9.3.2). [VID rG8yXWN8ouA 0:51]

### 9.4.10 Inside the shell macroponent

This section lists the internal parts of the Workspace App Shell row. All values come from the `sys_ux_macroponent` row `c276387cc331101080d6d3658940ddd2` on the PDI. [PDI] A transpiler does not write this row. It needs the names, because routes and page properties point at them.

The row has `schema_version` = `1.0.0` and an empty `layout` (`{}`). Its `composition` is about 124 KB of JSON. Its `style_config` has the classes `display-chat-shell` and `hide-chat-shell`. [PDI]

The field `data` holds four data resources. [PDI]

| Element id | Label | Kind | Inputs |
|---|---|---|---|
| `uxr_app_shell_data_source_1` | UXR App Shell Data Source | `sys_ux_data_broker_composite`, scope `sn_canvas_core`, type `COMPOSITE` | `uxPageRegistrySysId` = a `CONTEXT_BINDING` with `address` `["appId"]` and `category` `props` |
| `uxr_chrome_state_manager_1` | Chrome State For App Shell UI | `sys_ux_data_broker_proxy`, scope `sn_canvas_chrome`, type `CLIENT_STATE` | `experienceId`, `toolbarButtonsConfig` (from `chrome_toolbar`), `notificationConfiguration` |
| `save_user_preference_1` | Save User Preference | A GraphQL data broker, scope `sn_canvas_core` | not in the notes |
| `look_up_user_preferences_1` | Look Up User Preferences | type `COMPOSITE`, Global scope | `preferences` = a `STATE_BINDING` to `userPrefKey` |

The input `notificationConfiguration` has three keys. `notificationsEnabled` is `false`. `uiRoute` reads the page property `chrome_notification_uiRoute`. `viewportConfiguration` is `{screenRoute:"notificationtray", viewportElementId:"wsSidepanel"}`. [PDI]

The table shows the element tree of `composition`. A child is one level below its parent. [PDI]

| Level | Element id | Label or component | What it does |
|---|---|---|---|
| 1 | `wsLayout` | "Workspace App Shell Layout", `sn-canvas-layout` | The root. Its property `experienceChromeSettings` holds `chrome_header`, `notifications_config`, `screenConfigurationLink` and `search_config`. |
| 2 | `wsTabsData` | "Chrome Session Tab Data Provider", `sn-canvas-tabsdata` | Reads `chrome_tab` as the property `tabConfig` |
| 3 | `wsToolbar` | "Workspace App Shell Toolbar for L1", `sn-canvas-toolbar` | The side navigation. Reads `toolbarButtons` from `uxr_chrome_state_manager_1`. |
| 3 | `wsTabs` | "Chrome Session Tab", `sn-canvas-tabs` | The main tab bar |
| 3 | `wsSidebarContentContainer` | Container | Holds the sidebar parts |
| 4 | `wsConditionalSidebar` | A node of type `CONDITIONAL` | Shows its child when the state `preloadInbox` or `preloadOngoing` is true |
| 5 | `wsSidebarContent` | Container | Holds two conditional children |
| 6 | `wsInboxSidebar` | A node of type `MACROPONENT_VIEWPORT` | The viewport for the route `inbox-sidebar`. It has `isNonDestructive` = `true`. |
| 6 | `wsOngoingSidebar` | not in the notes | The second conditional child |
| 3 | `wsResizablePanes` | Resizable panes | Two slots, `left` and `right` |
| 4 | `wsConditionalChatShellResize` | A node of type `CONDITIONAL`, child of `wsResizablePanes` | Shows `wsResizeChatShellContainer` ("Chat Shell Container") when the state `enableResizeChatShellContainer` is true. The container holds the viewport `wsChatShell`, with the route `chat`. [PDI] UIBT-148 |
| 4 | `wsUtilityPanel` | `sn-canvas-appshell-utility-panel`, slot `left` | The utility panel. It has `hoistedContent` = `{id:"utilityPanel", position:"left", type:"INJECTION_POINT_TARGET"}`. |
| 4 | `rightContainer` | Container, slot `right` | Holds the sub-tabs and the content |
| 5 | `wsSubTabs` | `sn-canvas-tabs` | The sub-tab bar |
| 5 | `wsContent` | "Workspace App Shell Content", `sn-canvas-main` | The page area. Reads `chrome_main` as `mainConfig`. |
| 5 | `wsConditionalChatShellNonResize` | A node of type `CONDITIONAL`, child of `rightContainer` | Shows `wsChatShellContainer` when the state `enableNonResizeChatShellContainer` is true. It also holds a viewport `wsChatShell` with the route `chat`. [PDI] UIBT-148 |

`wsLayout` also reads `notificationsEnabled` from a key named `chrome_notificationsEnabled`. [PDI] Read-only case UIBT-148 read the binding. It is a `DATA_OUTPUT_BINDING` with the address `["uxr_app_shell_data_source_1","uxPropertiesAndAuthRoutes","chrome_notificationsEnabled","global"]`. The sibling `notificationUiRoute` uses the same path with `chrome_notification_uiRoute`. So the key is a page property name. [PDI] No `sys_ux_page_property` row on the instance has that name. So the binding gives no value here. [PDI] The table above lacked two chat shell nodes; they are now in it.

The shell nodes use these keys: `elementId`, `elementLabel`, `definition`, `propertyValues`, `eventMappings`, `slot`, `isHidden`, `isNonDestructive`, `overrides`, `conditionals`, `hoistedContent`, `preset` and `styles`. [PDI] Chapter 4 describes each key. The key `isNonDestructive` is `true` on eight nodes of this shell: four viewport nodes and four `MACROPONENT` nodes. [PDI]

A route tells the shell where to render. [PDI]

| `sys_ux_app_route.parent_macroponent` | `parent_macroponent_composition_element_id` | Where the page renders |
|---|---|---|
| The Workspace App Shell | empty | The main content element, `wsContent` |
| The Workspace App Shell | `wsSidepanel` | The side panel. The SOW route `notificationtray` uses it. |

The field `state_properties` holds 11 client state parameters. A client state parameter is a named value that the page keeps in the browser. [PDI]

| Name | Initial value | Use, where the data shows it |
|---|---|---|
| `preloadInbox` | `false` | Condition of `wsConditionalSidebar` |
| `preloadOngoing` | `false` | Condition of `wsConditionalSidebar` |
| `resizePaneConfig` | `{defaultDisplayedPane:"right", defaultDividerPosition:0, displayDividerButton:false, dividerStyles:{"z-index":21}}` | `wsResizablePanes` binds `defaultDisplayedPane`, `displayDividerButton` and `dividerStyles` to its three keys [PDI] |
| `leftPaneConstraints` | `{minPixels:400}` | Property `leftPaneConstraints` of `wsResizablePanes` [PDI] |
| `rightPaneConstraints` | `{minRatio:20}` | Property `rightPaneConstraints` of `wsResizablePanes` [PDI] |
| `dividerPosition` | 0 | Property `defaultDividerPosition` of `wsResizablePanes` [PDI] |
| `savedDividerPosition` | 0 | No binding. Client script `2875ffb743341210db435014cfb8f2dd` copies it into `dividerPosition`. [PDI] |
| `route` | empty string | No state binding in `composition` or `data`. Use not known. [UNSURE] |
| `enableResizeChatShellContainer` | `false` | Condition of `wsConditionalChatShellResize` [PDI] |
| `enableNonResizeChatShellContainer` | `false` | Condition of `wsConditionalChatShellNonResize` [PDI] |
| `userPrefKey` | empty string | Input of `look_up_user_preferences_1` |

The pane values belong to `wsResizablePanes` and to the agent chat. Read-only case UIBT-148 read the bindings; the table above has them. [PDI] `wsResizablePanes` also has `panesPosition` = the literal `left-right`. [PDI]

The field `internal_event_mappings` has one key, `sn_app_shell_aw.CHAT_SCREEN_ACTION_TO_APP_SHELL`. Its one target has the type `CLIENT_SCRIPT` and the script sys_id `2875ffb743341210db435014cfb8f2dd`. The field `handled_events` holds one `sys_ux_event` sys_id, `6959ff3b43341210db435014cfb8f288`. [PDI] So a page inside the shell can send a chat action to the shell with this event. Read-only case UIBT-148 read the event and the script. [PDI] The event has `event_name` = `CHAT_SCREEN_ACTION_TO_APP_SHELL`. Its `props` hold one payload field:

```json
{"name":"chatRenderedPayload","label":"Chat rendered payload","fieldType":"json","valueType":"string"}
```

The script is "Update Resize Left Panel in App Shell". It reads `event.payload.chatRenderedPayload.isChatShown`. It acts only when no utility panel content is hoisted. Then it sets `resizePaneConfig.defaultDisplayedPane` to `both` when `api.context.app.enable_resize_shell_container` and `isChatShown` are both true. If not, it sets `right`. With `both` it also sets `dividerPosition` from `savedDividerPosition`. [PDI]

The shell also maps three events to client scripts: `sn_uxf.DATA_FETCH_SUCCEEDED` on `uxr_app_shell_data_source_1`, `sn_canvas_core.UXF#HOISTED_CONTENT_UPDATED` on `wsLayout`, and `sn_canvas_core.MAIN_SELECTED_CONTENT_CHANGED` on `wsContent`. [PDI]

## 9.5 List configuration

### 9.5.1 The chain of records

The list page of a workspace shows a list menu on the left. The list menu has categories. Each category has lists. Four tables store this, and one page property points at them. [PDI]

![The list menu of Service Operations Workspace. It has the tabs "Default lists" and "My lists" and seven categories.](../images/req-ch09-02.jpg)

```
sys_ux_page_property (name = listConfigId)  ->  sys_ux_list_menu_config
     sys_ux_list_category.configuration     ->  sys_ux_list_menu_config
     sys_ux_list.category                   ->  sys_ux_list_category
     sys_ux_list.configuration              ->  sys_ux_list_menu_config   (set again on the list)
     sys_ux_applicability_m2m_list.list     ->  sys_ux_list
     sys_ux_applicability_m2m_list.applicability -> sys_ux_applicability
```

![Configuration records that a workspace points at. Grey boxes are Agent Workspace tables.](../diagrams/ch09-config-pointers.svg)

Row counts on the PDI: 9 `sys_ux_list_menu_config`, 26 `sys_ux_list_category`, 104 `sys_ux_list`, 102 `sys_ux_applicability_m2m_list`, 66 `sys_ux_applicability`, 0 `sys_ux_my_list`. [PDI]

### 9.5.2 `listConfigId` and how the page finds the lists

The page property `listConfigId` holds the sys_id of one `sys_ux_list_menu_config` row. Its `type` is `string`. [PDI] [DOC]

The List menu component has a property named Configuration. The template binds it to `@context.app.listConfigId`. The list page shows no lists until the property exists and points at a configuration with a category and a list. [VID pZD_ClasOGc 4:30] An author can also set "List menu configuration ID" on the List controller of a template list page. [VID yZVH38ikxcg 3:23] The property has a picker on `sys_ux_list_menu_config`. [VID IYjQT2mk3H4 1:15]

One export shows the stored form of this binding. The list menu node `list_nav` on a copied list page has this property value. [GH]

```json
"configurationId": {
  "type": "CONTEXT_BINDING",
  "binding": { "address": ["listConfigId"], "category": "app" }
}
```

So the API name of the Configuration property is `configurationId`. The text `@context.app.listConfigId` is a `CONTEXT_BINDING` with the category `app`. [GH]

The list on the right does not read `sys_ux_list` rows itself. It reads a data resource of type `CLIENT_STATE` named `list_navigation_information`. The list menu fills its output `listMenuData`. [GH]

| List property | Binding address | Source field |
|---|---|---|
| `table` | `["list_navigation_information","listMenuData","table"]` | `sys_ux_list.table` |
| `columns` | `["list_navigation_information","listMenuData","columns"]` | `sys_ux_list.columns` |
| `query` | `["list_navigation_information","listMenuData","conditions"]` | `sys_ux_list.condition` |
| `view` | An `ELEMENT_BINDING` to `["list_nav","view"]` | The `view` output of the list menu node |

The first three bindings have the type `DATA_OUTPUT_BINDING`. The same page binds 38 list properties to `listMenuData.hide*` keys. Some names differ between the two sides. [GH]

| List property | `listMenuData` key |
|---|---|
| `hideFilterPanel` | `hidePanelButton` |
| `hideDeclarativeActions` | `hideListActions` |
| `hideListSharing` | `hideSharingButton` |
| `hideLimitSelector` | `hideRowsPerPageSelector` |
| `hideTitleRowCount` | `hideRecordCountBadge` |
| `isRefList` | `hideReferenceLinks` |
| `maxCharLimit` | `maxCharactersValue` |

A row click on that page runs a chain of four steps. The list sends `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED`. A client script named "Open Record From List" sets the route `record` and emits `NAV_ITEM_SELECTED`. The page maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` in `internal_event_mappings`. The target is `sn_canvas_core.NAV_ITEM_SELECTED`. [GH]

An admin creates a configuration by hand at `sys_ux_list_menu_config.list`. The form has the related lists "UX List Categories" and "UX Lists". [VID IYjQT2mk3H4 1:15]

A side navigation item can pass a configuration too. One shared workspace has `"routeInfo": {"route": "list", "optionalParams": {"configId": "0b62b8ba77d650102c30945caa106138"}}` in `chrome_toolbar`. [SHARE] The SOW route `list` has the optional parameters `listId,configId,tinyId`. [PDI]

Experiences on the PDI that set `listConfigId`: [PDI]

| Experience | `listConfigId` value | Configuration name |
|---|---|---|
| Service Operations Workspace | `48c6565ec3013010965e070e9140dd39` | Default - SOW |
| CMDB Workspace | `33d5b1848f06e010960c53ac37bdeedb` | CMDB Workspace |
| Asset Workspace | `d3f7cc71535230105a50ddeeff7b1275` | Asset Operations List Config |
| Knowledge Center | `3b118e324f512210e9c359bc32ce0b97` | Knowledge Center List Configuration |
| Platform Analytics | `f1ec283cc3212110997a985cb140dd2d` | Platform Analytics Workspace |
| UI interactions demo workspace | `0b62b8ba77d650102c30945caa106138` | No matching row on the PDI |

The documents do not mention a property named `wbListConfigId`. [DOC]

### 9.5.3 `sys_ux_list_menu_config` (UX List Menu Configuration)

Parent table `sys_metadata`. Package "UX Configurations". [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `name` | string, mandatory | Name of the configuration | Default - SOW |
| `description` | string | Free text | Default list configuration for Service Operations Workspace |
| `active` | boolean, default `true` | "Configuration in use?" | true |

The 9 rows on the PDI: [PDI]

| sys_id | Scope | `name` | Categories | Lists |
|---|---|---|---|---|
| `d305c0a873601010a0a79329faf6a7cb` | global | Default | 5 | 14 |
| `48c6565ec3013010965e070e9140dd39` | `sn_sow` | Default - SOW | 8 | 29 |
| `3b118e324f512210e9c359bc32ce0b97` | `sn_km_center` | Knowledge Center List Configuration | 6 | 34 |
| `33d5b1848f06e010960c53ac37bdeedb` | `sn_cmdb_ws` | CMDB Workspace | 1 | 10 |
| `20cd62ceff1472104603ffffffffff88` | `sn_cmdb_ws` | Service Graph Workspace | 1 | 9 |
| `d3f7cc71535230105a50ddeeff7b1275` | `sn_itam_workspace` | Asset Operations List Config | 1 | 2 |
| `ae8cff95779a311055f78f71ef5a99a6` | `sn_creatorstudio` | Creator Studio Workspace | 1 | 4 |
| `f1ec283cc3212110997a985cb140dd2d` | `sn_app_analytics_w` | Platform Analytics Workspace | 2 | 2 |
| `984ecf3b53053210526a657920e5e665` | `sn_ne_menu_editor` | Platform | 1 | 0 |

The row "Default" is in the Global scope. Its 5 categories and 14 lists are in the scope `sn_rec_list_menu_c`. That scope is the component package "@servicenow/now-record-list-menu-connected". The categories are Incidents, Problems, Requests, Catalog Tasks and Tasks. [PDI] This is the configuration that `Workspace()` uses by default. [SDK]

### 9.5.4 `sys_ux_list_category` (UX List Category)

Parent table `sys_metadata`. Package "@servicenow/now-record-list-menu-connected". [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `title` | translated_field, mandatory | "Label appearing in Menu (translated)" | Incidents |
| `configuration` | reference to `sys_ux_list_menu_config`, mandatory | The configuration that owns the category | Default - SOW |
| `order` | decimal, mandatory | Position of the category in the menu | 2000 |
| `active` | boolean, default `true` | "Category in use?" | true |
| `description` | string | Free text | SGW related list menu |
| `sys_domain` | domain_id, default `global` | Domain of the row | global |
| `sys_domain_path` | domain_path, default `/` | Domain path | / |
| `sys_overrides` | reference to `sys_ux_list_category` | A row that this row overrides. Empty on all 26 rows. | empty |

A category shows only when it has at least one list. [VID cmSlW4yKcWk 7:27]

One presenter gives two pieces of advice. Create the category and list rows in the same application scope as the workspace. Give each list a distinct title, because the picker shows only the title. [VID 8VvQZMAS0tE 5:26]

### 9.5.5 `sys_ux_list` (UX List)

Parent table `sys_metadata`. Package "@servicenow/now-record-list-menu-connected". [PDI]

Core fields:

| Field | Type | What it holds | Example |
|---|---|---|---|
| `title` | translated_field, mandatory | "Label appearing in Menu (translated)" | Assigned to you |
| `table` | table_name, mandatory | The table of the list | `incident` |
| `category` | reference to `sys_ux_list_category`, mandatory | "The category where this list item should reside" | Incidents |
| `configuration` | reference to `sys_ux_list_menu_config`, mandatory | The configuration, repeated from the category | Default - SOW |
| `order` | decimal, mandatory | Position inside the category | 100 |
| `active` | boolean, default `true` | Whether the list is in use | true |
| `condition` | conditions | The filter as an encoded query | `active=true^EQ` |
| `fixed_query` | conditions | "Current fixed query conditions applied to the list." Users cannot change it. | `sys_class_name!=kb_knowledge_block` |
| `columns` | field_list, mandatory in the dictionary | The columns. The `view` field must be empty to use it. | `number,priority,state,assigned_to,short_description` |
| `view` | reference to `sys_ui_view` | A view that sets the columns. The `columns` field must be empty to use it. | Service Operations Workspace |
| `group_by_column` | field_name | "Select a column to group the list" | empty on all rows |
| `list_attributes` | string | "List of Attributes Applied to List" | empty on all rows |
| `max_characters` | decimal, default 4000 | "Specify the character limit to be displayed until truncating." | 4000 |
| `word_wrap` | boolean, default `false` | "Select to wrap text in all columns." | false |
| `override_word_wrap_user_pref` | boolean, default `false` | Ignores the user preference for word wrap | false |
| `highlight_content_color` | color | Colour for highlighted content | empty |
| `highlight_content_pattern` | string | A regex pattern for highlighted content | empty |
| `live_updates` | choice, default `off` | `off`, `manual_refresh` or `automatic_refresh` | off |
| `roles` | user_roles | Label "Roles [DO NOT USE]". Empty on all rows. | empty |
| `groups` | glide_list of `sys_user_group` | Label "Groups [DO NOT USE]". Empty on all rows. | empty |
| `sys_domain` | domain_id, default `global` | Domain of the row | global |
| `sys_domain_path` | domain_path, default `/` | Domain path | / |
| `sys_overrides` | reference to `sys_ux_list` | A row that this row overrides. Empty on all rows. | empty |

`columns` and `view` are alternatives. On the PDI, 44 lists use `columns` and 60 use `view`. [PDI] The dictionary marks `columns` as mandatory, but 60 rows leave it empty. [PDI]

`live_updates` works only when the system property `glide.lists.live_list_enabled` allows it. [PDI] [DOC] The property has the value `false` on the PDI. [PDI]

Feature switches that are on by default or turn a feature on:

| Field | Default | Hint text |
|---|---|---|
| `enable_column_calculations` | `true` | "Allows users to add column calculations to specific columns in the list." (text cut short in the notes) |
| `enable_infinite_scroll` | `false` | "Select to enable infinite scrolling on the list." |
| `enable_related_hierarchy` | `false` | "Allow users to view related lists of records with the chevron button in each row." |
| `show_filter_overview` | `false` | "Filter overview provides a summary of the filters currently applied to the list." |

The 41 `hide_*` switches. All are boolean. The default is `false` except where the table says `true`. [PDI]

![The UX List "Open" of the category Incidents. The section "List Feature Flags" holds the Hide tick boxes.](../images/req-ch09-05.jpg)

| Field | Default | What it hides or turns off |
|---|---|---|
| `hide_cell_filter` | false | The cell filter popover with "show matching" and "filter out" |
| `hide_checkbox_hover` | true | Label "Show checkboxes on hover". A checkbox shows only when the user hovers over a row. |
| `hide_column_filtering` | false | Filters from the column heading |
| `hide_column_grouping` | false | Column grouping |
| `hide_column_resizing` | false | Drag to resize a column |
| `hide_column_sorting` | false | Sorting |
| `hide_context_actions` | false | Row-level declarative actions |
| `hide_drag_and_drop` | true | Drag and drop of rows |
| `hide_empty_state_image` | false | The image for an empty list |
| `hide_first_page` | false | The first page control |
| `hide_header` | false | The list header and all its contents |
| `hide_highlight_content` | false | Text highlighting, used with search results |
| `hide_highlighted_values` | false | Highlighted values on this list |
| `hide_inline_editing` | false | Inline editing |
| `hide_last_page` | false | The last page control |
| `hide_last_refreshed_text` | false | The "Last refreshed" text |
| `hide_links` | false | All links. Reference fields render as plain text. |
| `hide_list_actions` | false | List declarative actions |
| `hide_menu_button` | false | The menu button in the header |
| `hide_next_page` | false | The next page control |
| `hide_option_to_save_as` | false | The option to save the list as a "My List" |
| `hide_pages` | false | Page numbers |
| `hide_pagination` | false | All pagination controls |
| `hide_panel_advanced` | false | The button that opens the advanced filter panel |
| `hide_panel_button` | false | The filter panel button |
| `hide_panel_condition_delete` | false | The control that removes a filter |
| `hide_panel_footer` | false | The footer of the filter panel |
| `hide_panel_restore` | false | The button that restores the default filters |
| `hide_personalization` | false | Label "Hide column personalization". Add, remove and reorder of columns. |
| `hide_previous_page` | false | The previous page control |
| `hide_quick_edit` | false | Quick edit, which opens the record in a side panel |
| `hide_range` | false | The count of records on the page |
| `hide_record_count_badge` | false | The row count in the header |
| `hide_reference_links` | false | Links on reference fields |
| `hide_refresh_button` | false | The refresh button |
| `hide_row_count` | false | The total count of records |
| `hide_row_selector` | false | The row checkboxes |
| `hide_rows_per_page_selector` | false | The rows per page control |
| `hide_select_all` | false | Select all |
| `hide_sharing_button` | false | The sharing button |
| `hide_title` | false | The title in the header |

Values on the PDI differ from the default in a few fields. `hide_checkbox_hover` is `true` on 55 rows and `false` on 49. `hide_drag_and_drop` is `true` on 42 rows and `false` on 62. `hide_quick_edit` is `true` on 5 rows. `enable_column_calculations` is `false` on 103 rows. [PDI]

The Fluent build writes `false` for `hide_checkbox_hover` and `hide_drag_and_drop`. The dictionary default is `true` for both. [SDK] [PDI] Test UIBT-51 confirms the defaults. [TEST] It sent two `sys_ux_list` rows with no `hide_*` field. The instance stored `hide_checkbox_hover` = `true` and `hide_drag_and_drop` = `true`. The other 39 `hide_*` fields were `false`. It also stored `live_updates` = `off`, `max_characters` = `4000` and `enable_column_calculations` = `true`.

One export confirms the form defaults. Six lists that an author made on the platform form have `hide_checkbox_hover` = `true`, `hide_drag_and_drop` = `true`, `max_characters` = 4000 and `word_wrap` = `false`. The other `hide_*` fields are `false`. The filter is in `sys_ux_list.condition` as an encoded query that ends in `^EQ`, such as `state=Cancelled^EQ`. [GH]

Inline related lists use the checkbox with the label "Allow viewing related lists inline". That label belongs to `sys_ux_list.enable_related_hierarchy`. [PDI] [VID CwGXfXsxQdU 5:54]

### 9.5.6 Audiences for lists: `sys_ux_applicability` and `sys_ux_applicability_m2m_list`

An audience is a `sys_ux_applicability` row. It names the roles that may see something. Chapter 3 and Chapter 15 describe the table in full. [PDI]

| `sys_ux_applicability` field | Type | What it holds | Example |
|---|---|---|---|
| `name` | string, mandatory | Name | SOW ITIL Audience |
| `api_name` | string | `<scope>.<name>`. The instance fills it. A Table API insert fills it too (test UIBT-51). [TEST] | `sn_sow.SOW Common Audience` |
| `role_names` | user_roles | Role names as a comma-separated string | `itil` |
| `roles` | glide_list of `sys_user_role` | Role sys_ids. Hint: "Recommend do not use. ... If "Role names" field is populated, this field does not take effect." | sys_ids |
| `active` | boolean, default `true` | Whether the audience is in use | true |
| `description` | string | Free text | |

`sys_ux_applicability_m2m_list` (label "List Applicability") links one audience to one list. Package "UX List Configurations". [PDI]

| Field | Type | What it holds |
|---|---|---|
| `list` | reference to `sys_ux_list` | The list |
| `applicability` | reference to `sys_ux_applicability` | The audience |
| `active` | boolean, default `true` | Whether the link is in use |
| `order` | integer, default 0 | Label "Order [DO NOT USE]". 0 on all 102 rows. |

Behaviour that the sources state:

- An admin sees a new list at once. Other users need a `sys_ux_applicability_m2m_list` row. [VID cmSlW4yKcWk 7:27] Test UIBT-115 confirms both parts. [TEST]
- The audience applies to a list, not to a category. [VID cmSlW4yKcWk 7:27]
- The SDK guide says: when lists do not appear, check `active` on the category and the list, and check that the audience includes the user's roles. [SDK]
- One repository ships a list with no m2m row next to a list with one. [GH] A second repository ships six lists and no m2m row at all. [GH] Test UIBT-51 shows one case. [TEST] The user `admin` sees a list that has no `sys_ux_applicability_m2m_list` row. Test UIBT-115 opened the same list menu as other users. [TEST] A list with no `sys_ux_applicability_m2m_list` row is hidden from users without the role `admin`.
  - The category has four lists on `incident`. A user with `itil` saw only "UIBM T51 Open", whose audience holds `itil` and `admin`.
  - The two lists with no link row did not show. The list whose audience the user is not in did not show.
  - A user with `canvas_user` and no `itil` got "No lists available" and "You can request list access from your admin."
  - So the link row is not optional. Write one for every list that a normal user must see. The two repositories with no m2m row ship lists that only an admin sees.
  - `sys_ux_list` also has its own fields `roles` and `groups`. They were not tested. [UNSURE]
- The workspace is slow to show list changes. A hard refresh helps. [VID cmSlW4yKcWk 7:27] [VID rYC-uvFaa_8 41:18]

Each m2m row lives in the scope of the application that owns the list. Several audiences with the same display name exist in different scopes. "SOW ITIL Audience" exists in `sn_sow`, `sn_sow_inc` and `sn_sow_itsm_common`. [PDI]

### 9.5.7 `sys_ux_my_list` (My UX List)

A user can save a personal list under "My lists". The table `sys_ux_my_list` stores it. The table has no parent table, so its rows are not application files. The PDI had 0 rows before test UIBS-22. [PDI] The test made one row at run time: My Lists > Add new list > Start from existing > name > Create. [TEST] The row had `title`, `table` = `incident`, `columns` = `number,short_description,priority,state`, `condition` = `active=true^EQ`, `order` 10, `active` true, `opened_by_link` false and `run_highlighted_values_query` false. The table has no user field and no workspace field. The owner is only in `sys_created_by`. The test ran as `admin`; a second user was not checked.

| Field | Type | What it holds |
|---|---|---|
| `title` | translated_field, mandatory | Label in the menu |
| `table` | table_name, mandatory | The table |
| `columns` | field_list, mandatory | "The columns to be shown in the list" |
| `view` | reference to `sys_ui_view` | A view in place of columns |
| `condition` | conditions | The filter |
| `fixed_query` | conditions | A fixed filter |
| `order` | decimal, mandatory | Position |
| `active` | boolean, default `true` | Whether the list is in use |
| `limit` | decimal | Not described in the dictionary |
| `max_columns` | decimal | Not described in the dictionary |
| `opened_by_link` | boolean, default `false` | "Flag to determine if the list is opened by a shared link" |
| `shared_users` | glide_list of `sys_user` | "List of users the list is shared with" |
| `shared_groups` | glide_list of `sys_user_group` | "List of groups the list is shared with" |
| `tiny_id` | reference to `sys_tiny_url` | A short URL id for a shared list |
| `run_highlighted_values_query` | boolean | Not described in the dictionary |
| `sys_domain`, `sys_domain_path` | domain fields | Domain of the row |

The system property `glide.ui.sys_ux_my_list.auto_deletion_threshold_days` has the value 5 on the PDI. Its description says the system deletes shared lists after that number of days "if they exceed the threshold". [PDI]

What the user does at run time:

- "Add new list" starts from an existing list or from a source table. [VID bx6uWNXLmRU 0:48]
- "Save a copy", or gear > "Save as", stores a list under "My lists". [VID 74_UkoNGIfE 18:35]
- The user can share a My list. A shared list has its own URL. [VID _-SpcwCjVpU 25:40]
- The user deletes a My list through the gear icon on the open list. [VID bx6uWNXLmRU 0:48]

`sys_ux_list.hide_option_to_save_as` turns off "save as" for one list. [PDI]

### 9.5.8 Fluent: `UxListMenuConfig()` and `Applicability()`

`UxListMenuConfig()` writes the whole chain from one call. [SDK]

```typescript
const applicability = Applicability({
    $id: Now.ID['workspace_applicability'],
    name: 'Workspace Audience',
    roles: [role1, role2],
})

const listConfig = UxListMenuConfig({
    $id: Now.ID['workspace_list_config'],
    name: 'Workspace List Config',
    description: 'List configuration for workspace',
    categories: [
        {
            $id: Now.ID['incidents_category'],
            title: 'Incidents',
            order: 10,
            lists: [
                {
                    $id: Now.ID['incidents_open'],
                    title: 'Open',
                    order: 10,
                    condition: 'active=true^EQ',
                    table: 'incident',
                    columns: 'number,short_description,priority,state',
                    applicabilities: [
                        { $id: Now.ID['incidents_open_applicability'], applicability: applicability },
                    ],
                },
            ],
        },
    ],
})
```

| Fluent level | Table | Implicit fields |
|---|---|---|
| top level (`name`, `description`, `active`, `categories`) | `sys_ux_list_menu_config` | none |
| `categories[]` (`title`, `order` default 100, `active`, `description`, `lists`) | `sys_ux_list_category` | `configuration` = the parent |
| `lists[]` (`table`, `title`, `columns`, `condition`, `fixedQuery`, `view`, `order` default 100, all switches in camel case) | `sys_ux_list` | `category` = the parent, `configuration` = the menu configuration |
| `applicabilities[]` (`applicability`, `active`, `order` default 0) | `sys_ux_applicability_m2m_list` | `list` = the parent |

Each Fluent property name is the camel case form of the field name. For example `hideQuickEdit` writes `sys_ux_list.hide_quick_edit` and `fixedQuery` writes `sys_ux_list.fixed_query`. [SDK]

The Fluent type does not cover every switch. The table `sys_ux_list` has 41 `hide_*` fields. The Fluent type has 40 `hide*` properties. It has no property for `sys_ux_list.hide_context_actions`. [SDK] [PDI] So `UxListMenuConfig()` cannot set that field.

`Applicability()` writes one `sys_ux_applicability` row. `roles` takes `Role` objects or strings and writes `sys_ux_applicability.roles` as one comma-joined string. `roleNames` writes `sys_ux_applicability.role_names`. The document says to use one of the two, not both. [SDK]

The write test built one configuration with one category, two lists and two m2m rows in each of two applications. All rows arrived on the PDI. The instance filled `sys_ux_applicability.api_name` as `x_906694_uibm_a.UIBM Scoped Audience` in the scoped application and `global.UIBM GlobalApp Audience` in the named global application. [TEST]

The SDK guide gives these encoded query patterns for `condition`. [SDK]

```typescript
condition: 'active=true^EQ'                                           // Active records
condition: ''                                                          // All records
condition: 'assigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe^EQ'    // Assigned to current user
condition: 'priority=1^ORpriority=2'                                  // High priority
```

The SDK bundle has one round-trip defect. The transform from the instance emits the key `override_word_wrap_user_pref`. The build reads `overrideWordWrapUserPref`. [SDK]

### 9.5.9 List features at run time

| Feature | How it is controlled | Evidence |
|---|---|---|
| Row click opens the record | The List controller event "Reference link clicked" routes to `record` with `table` and `sysId` | [VID yZVH38ikxcg 5:07] |
| Inline cell edit by double-click | `sys_ux_list.hide_inline_editing`; ACLs apply | [VID w-TPY5-C0uw 44:10] [PDI] |
| Personalize columns, with "reset columns" | `sys_ux_list.hide_personalization` | [VID w-TPY5-C0uw 44:10] [PDI] |
| Export to Excel, CSV, JSON, PDF | Not named in the notes | [VID w-TPY5-C0uw 44:10] |
| "Show matching" and "Filter out" on a cell | `sys_ux_list.hide_cell_filter` | [VID 74_UkoNGIfE 18:35] [PDI] |
| Quick edit in a side panel | `sys_ux_list.hide_quick_edit` | [PDI] |
| Live lists | System property `glide.lists.live_list_enabled`, `sys_ux_list.live_updates`, and the template property "Let users control live updates" (Never, Only by refreshing, Automatically) | [DOC] |
| Infinite scroll | `sys_ux_list.enable_infinite_scroll` | [PDI] |
| Column calculations | `sys_ux_list.enable_column_calculations` | [PDI] |
| Related lists in an expanded row | `sys_ux_list.enable_related_hierarchy` | [PDI] [VID t24x-oH_-j0 14:04] |
| List buttons and row actions | Declarative actions (Chapter 10); `sys_ux_list.hide_list_actions`, `sys_ux_list.hide_context_actions` | [PDI] |
| Highlighted values | `highlightedValueConfigId` (9.6.8); `sys_ux_list.hide_highlighted_values` | [PDI] |

`sys_ui_action` has no flag for a workspace list. A button on a workspace list is a declarative action. [PDI]

**Where the list choices of a user are stored (test UIBS-22).** [TEST] The test ran at run time on the list page of "UIBM T50 Workspace", as `admin`. After each action it read the newest `sys_user_preference` rows.

| Action of the user | Stored |
|---|---|
| Click a column header to sort | 2 `sys_user_preference` rows: `incident.db.order` = the field, `incident.db.order.direction` = `DESC`. The names are `<table>.db.order` and `<table>.db.order.direction`, the names of the classic list. So the sort is shared with the classic list of that table. |
| Column menu > Filter | nothing on the server; the filter icon gets a count badge |
| Cell menu > Show Matching or Filter Out | nothing on the server |
| Collapse or expand the list panel | 1 row: `workspace.layout.listMenuOpen` = `false` or `true` |
| Add a personal list | 1 `sys_ux_my_list` row (9.5.7) |

Each preference write of these screens is a delete and an insert. The column menu of this list had "Group by" and "Filter" only. It had no pin entry and no "Show visualization" entry. Cell edit, export and copy link were not done.

## 9.6 The record page

### 9.6.1 The Standard Record Page template

The record page opens one record in a tab. Its route has the `route_type` `record` and the required fields `table,sysId`. [PDI]

UI Builder offers a page template named "Standard record". [PDI] Speakers shorten "standard record page" to SRP. [VID OwlxigbrcMU 50:38] The SOW variant is named "SRP Record". [PDI] The documents also name the templates "Record page" and "Record page vertical" (plugin `sn_rec_pg_vertical`). [DOC]

![The Overview tab of INC0000002 in Service Operations Workspace. It shows the action bar, the record tabs, Compose/Activity and the side panel.](../images/req-ch09-03.jpg)

`Workspace()` generates a copy of the standard record page as a new `sys_ux_macroponent` named "Record Default". The table shows its fields. [SDK]

| `sys_ux_macroponent` field | Value |
|---|---|
| `name` | Record Default |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba`, name "Page Template" [PDI] |
| `handled_events` | `b94818a0cc2cebbe41369181e4c8d6a6` |
| `props` | `screen` (json), `activityLogs` (json), `extraParams` (string), `fields` (string), `query` (string), `userPrefs` (json) |
| `data` | Two data resources (see below) |
| `layout` | A grid with `templateId` `5832fd4d53c31010e6bcddeeff7b12db` and `version` `3.0.0` |
| `composition` | About 40 elements (see below) |
| `internal_event_mappings` | `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` runs the operation `SRP_UI_CTRL#RECORD_LINK_CLICKED` on the resource `record` |

The two data resources:

| Element id | Label | Definition | Type |
|---|---|---|---|
| `record` | Form Controller | `029f04e053610110ac9bddeeff7b1294` | `CONTROLLER` |
| `agent_assist_search_prefetch_1` | Agent Assist Search Prefetch 1 | `fb4d2bf1771211106c1ee297cd5a99a1` | `GRAPHQL` |

A controller is a data resource that manages a group of components. Chapter 8 describes controllers.

The top-level layout items are `top_container`, `ribbon_container`, `warning_messages_container`, `resizable_panes` and `domain_form_layout`. The item `resizable_panes` has a minimum width of 880px. [SDK]

The element labels of the composition show the parts of the page. [SDK]

| Area | Element labels |
|---|---|
| Header | Top Container, Top Container Left, Top Container Right, Title row, Header container, Header content, Header image, Primary field, Subheading, Secondary items, Record tags, Form record presence, Action bar, Open Record Button |
| Ribbon | Ribbon Container, Ribbon |
| Messages | Warning Messages Container, Security constraints, Record not found |
| Tabs | Main Tab, Details, RelatedList, list Related, Record History, Record History Related List, Form Template tab item |
| Form | Form, Display Only Form, Domain Form Layout, Details resizable panes, Resizable panes |
| Activity | Activity Stream, Activity Stream Compose |
| Side panel | Tab sidebar, Stackable Side By Side Panel, Agent assist, Attachment, Template |
| Overlays | Modal Container (Viewport), Confirm Modal, Reference Info Content, Reference Info Popover |

The template uses these event names. [SDK]

- `sn_now_record_form.CTRL_RECORD#POPOVER_OPEN_REQUESTED`
- `sn_now_record_form.CTRL_RECORD#FORM_LOADING_STATE_CHANGED`
- `sn_now_record_form.CTRL_RECORD#PHONE_REQUESTED`
- `sn_now_record_form.CTRL_RECORD#SCREEN_STATUS_CHANGED`
- `sn_now_record_form.CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUESTED`
- `sn_canvas_core.SCREEN_STATUS_CHANGED`
- `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED`
- `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE`

Fluent has no property that changes this template. An author edits the page in UI Builder, or uses `defaultRecordOverrides`. [SDK]

The system property `glide.uxf.ux_controller.override.mapping` (scope `sn_record_page`) holds JSON. Its description is "UI Controller override mapping details of Record controller and its Macroponent details". [PDI]

### 9.6.2 Page properties that the record page reads

The documents list these properties for the record page template. All have the data type string. [DOC]

| `sys_ux_page_property.name` | Target or values |
|---|---|
| `actionConfigId` | sys_id of a `sys_ux_action_config` row. Declarative actions for the action bar. |
| `featureRoutes` | JSON as a string. Maps a feature to a route. |
| `headerConfigId` | sys_id of a `sys_ux_header_config` row |
| `highlightedValueConfigId` | sys_id of a `sys_ux_highlighted_value_config` row |
| `record_secondary_values_location` | `header` or `sidebar` |
| `ribbonConfigId` | sys_id of a `sys_ux_ribbon_config` row |
| `ribbonLocation` | `header` or `sidebar` |
| `routeConfigId` | sys_id of a `sys_ux_dynamic_route_config` row |
| `routeParentTables` | Comma-separated parent tables, such as `task,kb_knowledge` |
| `View` | Name of a `sys_ui_view`, for example `workspace` |
| `viewRuleConfigId` | sys_id of a `sys_ux_view_rules_configuration` row |

The documents write `View` with a capital V. Every stored row on the PDI and in the repositories has the name `view` in lower case. [DOC] [PDI] [GH]

### 9.6.3 The form comes from a classic view

The Details form of a record page renders a classic form view. A view is a `sys_ui_view` row that names one layout of forms and lists. An admin changes the view in the classic form layout or in Form Builder. The workspace follows. UI Builder is not needed. [VID 7l9qz2sm-7I 0:50]

A field that an admin adds to the Default view does not reach the workspace. The admin must add it to the view that the workspace uses. [VID HvtgTlLWhfc 14:18] [VID QZaDPqlX6mw 58:07]

The record page can get its view in four ways. [VID sOQzachwvCc 32:22]

1. An optional page parameter with a view name, passed in a link. The `record` route has the optional parameter `views`. [PDI]
2. A view name property on the record controller, set in a page variant.
3. Workspace view rules (9.6.4).
4. The page property `view` on the workspace.

Values of the page property `view` on the PDI: [PDI]

| Experience | `view` value |
|---|---|
| Service Operations Workspace | `sow` |
| CMDB Workspace, Asset Workspace, Process Mining Workspace | `workspace` |
| Knowledge Center | `KnowledgeCenter` |
| CI Admin Experience, Conversational Interfaces Settings | `ci_admin_console` |

The value is a `sys_ui_view.name`. It is not a sys_id. [PDI]

Views on the PDI that workspaces use: [PDI]

| `sys_ui_view.name` | Title | Scope | Notes |
|---|---|---|---|
| `workspace` | Workspace | global, package "Agent Workspace" | sys_id `a71453b855b303102ca070799200e8f6`, `hidden` = `true`. The generic workspace view. |
| `sow` | Service Operations Workspace | `sn_sow` | sys_id `f5c0a49877413010dc2c885d9f5a999e` |
| `sow_new_record` | Service Operations Workspace New Record | `sn_sow` | View rules choose it for a new incident or interaction |
| `sow_incident_resolve_modal`, `sow_incident_assign_modal`, `sow_incident_summary_modal`, `sow_incident_overview`, `sow_incident_overview_asset`, `sow_landing_page` | SOW views | `sn_sow_inc` | Used by modals and by the landing page |
| `sow_modal`, `sow_landing_page_assigned` | | `sn_sow_itsm_common` | |
| `sow_landing`, `sow_team_members` | | `sn_sow` | |
| `agent_workspace` | Agent Workspace | `sn_agent_workspace` | Legacy |
| `cmdb_workspace` | CMDB Agent Workspace | `sn_cmdb_workspace` | Legacy CMDB view rules |
| `cmdb_browse` | CMDB - Workspace | `sn_cmdb_pg_templts` | Configurable CMDB view rules |
| `cmdb_ws` | CMDB Workspace | `sn_cmdb_ws` | `hidden` = `true` |
| `itam_workspace` | ITAM Workspace | `sn_itam_workspace` | |

The legacy Agent Workspace looks for a form view named "Workspace". Without it a message says that no workspace view exists. [VID M1lsoidXHzw 40:16]

The form layout uses the classic layout tables. The example is `incident` in the view `sow`. [PDI]

| Table | Row | What it holds |
|---|---|---|
| `sys_ui_form` | `0f15e35d77c13010dc2c885d9f5a99bb`, `name` = `incident`, `view` = Service Operations Workspace, scope `sn_sow_inc` | The form for one table and one view |
| `sys_ui_form_section` | Fields `sys_ui_form`, `sys_ui_section`, `position` | The order of sections: 0 Incident, 1 Impact, 2 Assignment, 3 Notes, 4 Related Records, 5 Cause, 6 Resolution |
| `sys_ui_section` | `name` = `incident`, `view` = `sow`, `caption` as above | One section |
| `sys_ui_element` | Fields `element`, `type`, `position`, `sys_ui_section`, `sys_ui_formatter` | One field or marker in a section |
| `sys_ui_related_list` | `953af02dffec071048b7ffffffffff7a`, `name` = `incident`, `view` = `sow` | The related lists of one table and one view |
| `sys_ui_related_list_entry` | 17 rows with `list_id`, `related_list`, `position` | One related list |

![Classic layout records behind a workspace form](../diagrams/ch09-record-form.svg)

`sys_ui_element` rows also hold markers that are not fields. `.begin_split`, `.split` and `.end_split` mark two columns. [PDI]

The system property `sn_agent_workspace.default_view_editable_tables` lists tables that are editable when a workspace renders them with the Default view. A name such as `cmdb*` matches all tables that start with `cmdb`. [PDI]

Run-time configuration: the form menu has Configure page > Form layout. It opens Form Builder on the view in use. [VID A1Cun1VSUAY 13:40] [VID OwlxigbrcMU 50:38] A user can also choose "Personalize form" to hide or show fields for that user only. [VID 7l9qz2sm-7I 0:50] Test UIBS-22 found the record. [TEST] Form section menu > Personalize Form > untick Number > Update Form wrote one `sys_user_preference` row: `personalize_incident_uibm_t54` = `number`. The name is `personalize_<table>_<view name>`. The value is a comma list of the hidden fields. A new tick empties the value. Mandatory fields are grey in the dialog. A second user was not checked.

### 9.6.4 Workspace view rules

A workspace view rule maps a table, with an optional condition, to a view. The table is `sysrule_view_workspace` (label "View Rule", parent `sysrule`, package "Agent Workspace - Form"). The PDI has 281 rows. [PDI]

Classic view rules are in a different table, `sysrule_view`. [PDI]

The fields `name`, `order` and `description` come from the parent table `sysrule`. The table lists the fields of `sysrule_view_workspace` itself. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `table` | table_name, mandatory | The table of the rule | `incident` |
| `condition` | conditions | When the rule applies | `sys_id=-1^EQ` |
| `view` | reference to `sys_ui_view`, mandatory | The view to use | Service Operations Workspace New Record |
| `active` | boolean, default `true` | Whether the rule is in use | true |
| `advanced` | boolean | `false` on all rows | false |
| `script` | script | Empty on all rows | empty |
| `roles` | user_roles | Empty on all rows | empty |
| `workspace` | reference to `sys_aw_master_config` | Ties the rule to the legacy Agent Workspace | Agent Workspace (129 rows) |
| `experience_restricted` | boolean, default `true` | Hint: "Make this view rule restricted to experiences" | false on 271 rows |
| `tabs_order` | order_list (JSON) | Hint: "Order Related lists and Related Items, configured for current table, view and workspace" | see below |
| `default_tab_focus` | choice, default `Details` | "Select Item to have default focus" | Details |
| `default_tab_order` | boolean, default `true` | Use the default tab order | true |
| `hide_details` | boolean | Label "Hide details & UI actions" | false |
| `hide_section_menu` | boolean | Label "Hide section navigation" | false |
| `hide_journal_input_fields` | boolean | Label "Hide Journal Input Fields" | false |
| `disable_section_collapse` | boolean | Label "Disable section collapsing". "Remove ability to collapse sections in workspace" | false |

A sample `tabs_order` value: [PDI]

```json
[{"label":"Details","value":"Details"},
 {"label":"Incident->Assignment group","value":"incident.assignment_group"},
 {"label":"Feedback","value":"REL:f9b6dfcecba3330016e9582df8076d45"}]
```

The values use `table.field` for a related list and `REL:<sys_id>` for a defined relationship. [PDI]

A configurable workspace does not read every rule. It reads the rules that its view rules configuration lists. Three records make the link. [PDI]

| Record | Table | Fields |
|---|---|---|
| Page property `viewRuleConfigId` | `sys_ux_page_property` | `value` = sys_id of the configuration |
| The configuration | `sys_ux_view_rules_configuration` (label "UX View Rules Configuration", package "UX Configurations") | `name` (mandatory), `description`, `active` |
| One link per rule | `sys_ux_m2m_workspace_view_rule_ux_view_rule_config` (package "Agent Workspace - Form") | `view_rules_configuration`, `workspace_view_rule` |

The PDI has 5 configurations and 149 link rows. [PDI]

| Experience | `viewRuleConfigId` | Configuration |
|---|---|---|
| Service Operations Workspace | `31b5b61c535130108e4dddeeff7b12bf` | SOW View Rules Config |
| CMDB Workspace and Service Graph Workspace | `991ab560532430100764ddeeff7b126e` | CMDB Workspace View Rules (129 links) |
| Asset Workspace | `afc54561180a3010f877214f1624bffc` | Asset Management Workspace (15 links) |
| Knowledge Center | `53181cf53b9036101f3107a693e45a9a` | Knowledge Center |
| Process Mining Workspace | `169b1f19535230104972ddeeff7b12a0` | Process Mining Workspace |

The SOW rules: [PDI]

| Rule name (scope) | `table` | `condition` | `view` |
|---|---|---|---|
| SOW Incident New Record (`sn_sow_inc`) | `incident` | `sys_id=-1^EQ` | `sow_new_record` |
| SOW Interaction New Record (`sn_sow_interaction`) | `interaction` | `sys_created_byISEMPTY^EQ` | `sow_new_record` |
| SOW Team Record (`sn_sow`) | `sys_user_group` | none | `sow`, with a `tabs_order` that lists `em_alert`, `incident`, `problem` and more by assignment group |
| Workspace view for knowledge (`sn_sow_inc`) | `kb_knowledge` | none | `workspace` |

Two rules in scope `sn_sla` have no link row to a configuration. They have `experience_restricted` = `false`. They map `task_sla` and `contract_sla` to the view "SLM SLA". [PDI] Test UIBT-141 shows that every configurable workspace applies such a rule as a fallback. [TEST]

**Fallback rules for view rules (test UIBT-141).** [TEST] The test used the table `cmn_cost_center` and two workspaces. Workspace A has a `viewRuleConfigId` property. Workspace B has none.

- An open view rule has an empty `workspace`, `experience_restricted` = `false` and no link row. It is a fallback for every configurable workspace.
- A workspace with no `viewRuleConfigId` uses the open rule.
- A workspace with a `viewRuleConfigId` uses the open rule when none of its linked rules matches.
- A linked rule beats the open rule. It wins also when the open rule has the lower `order`.
- A restricted rule (`experience_restricted` = `true`, the default) with a link row acts only in the workspace whose configuration links it.

**Warning:** an open view rule acts in every workspace of the instance that shows the table. A test row with no link acts instance-wide. Use a condition that only test records meet, or link the rule.

Other behaviour that the sources state:

- SOW applies workspace view rules by order. [VID VEwmfs3HHwI 19:30]
- A view rule reacts to fields that a declarative action payload fills in. [VID LXzvbmHRTkY 5:50]
- One video shows a new form view applied in a workspace before any view rule existed. The speaker advises: create a view rule when you create a view. [VID ktoBZ_GBg3I 9:58]
- Audiences apply only to page variants. View rules choose form views. [VID UIpIx6n_uyg 42:17]

`sys_aw_form_default_section` hangs off a view rule. It has the fields `view_rule`, `form_section` (reference to `sys_ui_form_section`), `condition`, `order`, `name` and `active`. It chooses the form section that opens first. The PDI has 0 rows. [PDI]

### 9.6.5 Related lists

The related list tabs of a record page come from the view. The table `sys_ui_related_list` holds one row per table and view. `sys_ui_related_list_entry` holds one row per related list. [PDI]

The 17 entries for `incident` in the view `sow`, in position order: [PDI]

`task_sla.task`, `task_ci.task`, `task_cmdb_ci_service.task`, `incident_task.incident`, `incident.parent_incident`, `sc_request.parent`, `wu_appointment.parent`, `kb_feedback_task.parent`, `m2m_kb_task.task`, `kb_knowledge.source`, `kb_submission.parent`, `em_alert.incident`, `task_outage.task`, `incident_alert.source`, `interaction_related_record.task`, `task_location.task`, `sn_sow_slo_reliability_task.parent`.

An admin adds or removes a related list with Configure > Related lists in that view. A custom related list uses a `sys_relationship` row. [VID nndxEX7M-kM 0:49] `sysrule_view_workspace.tabs_order` can reorder the tabs for one rule. [PDI]

Related lists show as tabs. Extra ones go under "More". [VID MLkK8OM-DIA 31:28] A workspace UI action does not refresh a related list in the background. A client state parameter bound to "Refresh requested" does. [VID 9Kldo72QG4I 15:39]

### 9.6.6 Form header

The header of a record page shows a primary field and secondary fields. The Agent Workspace table `sys_aw_form_header` stores the header for one table. `sys_aw_form_header_secondary_values` stores the secondary fields. A configurable workspace links to them through a header configuration. [PDI]

| Record | Table | Fields |
|---|---|---|
| Page property `headerConfigId` | `sys_ux_page_property` | `value` = sys_id of the configuration |
| The configuration | `sys_ux_header_config` (label "UX Header Configuration", package "UX Configurations") | `name` (mandatory), `description`, `active` |
| One link per header | `sys_ux_m2m_workspace_header_ux_header_config` (package "Agent Workspace - Form") | `header_config`, `workspace_form_header` |

`sys_aw_form_header` (label "Form Header", 163 rows): [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `table` | table_name, mandatory | The table | `incident` |
| `primary_field` | field_name | The title field | `short_description` |
| `subheading` | field_name | A field below the title | `sys_created_on` |
| `header_image` | field_name | A field that holds an image | `cat_item.picture` |
| `secondary_fields` | field_list | Not used. Empty on all rows. Child rows replace it. | empty |
| `show_live_presence` | boolean, default `true` | Show who else views the record | true |
| `show_view_switcher` | boolean, default `true` | Show the view switcher | true |
| `hide_tags` | boolean, default `false` | Hide record tags | false |
| `ignore_highlight` | boolean, default `false` | Ignore highlighted values | false |
| `order` | integer, default 100 | "Order in which to apply this configuration" | 100 |
| `specificity` | integer | A number that ranks rows. CMDB rows use 31 to 81 by class depth. | 51 |
| `workspace` | reference to `sys_aw_master_config` | Ties the header to the legacy Agent Workspace | Agent Workspace (130 rows) |
| `active` | boolean, default `true` | Whether the header is in use | true |
| `sys_domain`, `sys_domain_path` | domain fields | Domain of the row | global |
| `sys_overrides` | reference | The dictionary points it at `sys_script_client`. Empty on all rows. | empty |

`sys_aw_form_header_secondary_values` (label "Secondary Values", 775 rows): [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `form_header` | reference to `sys_aw_form_header` | The header | incident |
| `field` | field_name | The field to show. Dot-walking is allowed. | `priority` |
| `order` | integer, default 100 | Position | 200 |
| `conditions` | conditions | When to show the field | `request_itemISNOTEMPTY` |
| `roles` | glide_list of `sys_user_role` | Roles that see the field | |
| `label` | string | Empty on all rows | empty |
| `active` | boolean, default `true` | Whether the row is in use | true |

SOW has the header configuration "SOW Header Config" (`62167e1c535130108e4dddeeff7b12d6`). It links these headers. [PDI]

| Scope of the link | `table` | `primary_field` | Secondary fields (order) |
|---|---|---|---|
| `sn_sow_inc` | `incident` | `short_description` | priority (200), state (300), business_service (400), cmdb_ci (500), opened_at (600) |
| `sn_sow_inc` | `incident_task` | `short_description` | priority, state, cmdb_ci, opened_at |
| `sn_sow_req` | `sc_request` | `number` | request_state, price (with a condition), due_date |
| `sn_sow_req` | `sc_req_item` | `short_description`, `header_image` = `cat_item.picture` | state, price, recurring_price, recurring_frequency, quantity, due_date |
| `sn_sow_req` | `sc_task` | not in the notes | state, request_item (if not empty), assigned_to, assignment_group |
| `sn_sow` | `sys_user_group` | `name` | manager |
| `sn_sow` | `sysapproval_approver` | `sysapproval` | approver, state, sysapproval, due_date |
| `sn_sow` | `cmdb_ci` | `name` | sys_class_name, managed_by_group, discovery_source, sys_updated_on |
| `sn_sow_interaction` | `interaction` | `short_description` | type, state, opened_for |

The `cmdb_ci` header row belongs to the scope `sn_cmdb_pg_templts`. A second link row ties the same header row to the "CMDB Workspace" header configuration. One header row can serve two workspaces. [PDI]

Headers with no `workspace` and no link row also exist, for example in scope `sn_itsm_workspace`. Test UIBT-141 shows when they act. [TEST]

**Fallback rules for form headers (test UIBT-141).** [TEST] Headers follow other rules than view rules. `sys_aw_form_header` has no `experience_restricted` flag.

- A workspace with a `headerConfigId` uses linked headers only. It has no fallback. When its linked header was inactive, the form showed the default header (the record display value). The open header was not used.
- A workspace with no `headerConfigId` takes any active header of the table. Linked and open headers compete there. The lowest `order` wins. At a tie the older row won (one sample).

**Warning:** an unlinked header acts in every workspace that has no `headerConfigId` and shows the table.

Empty fields do not show in the header. [VID bAyAk6RdAEw 0:10] The page property `record_secondary_values_location` moves the secondary values to the `header` or the `sidebar`. [DOC]

### 9.6.7 Ribbon

The ribbon is a row of cards above the form or in the side panel. Three Agent Workspace tables store it. A configurable workspace links to them through a ribbon configuration. [PDI]

| Record | Table | Fields |
|---|---|---|
| Page property `ribbonConfigId` | `sys_ux_page_property` | `value` = sys_id of the configuration |
| Page property `ribbonLocation` | `sys_ux_page_property` | `header` or `sidebar` [DOC] [GH] |
| The configuration | `sys_ux_ribbon_config` (label "UX Ribbon Configuration") | `name` (mandatory), `description`, `active` |
| One row per card | `sys_ux_ribbon_config_setting` (label "Ribbon Configuration Setting") | see below |

`sys_ux_ribbon_config_setting`: [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `configuration` | reference to `sys_ux_ribbon_config`, mandatory | The configuration | SOW Ribbon Config |
| `ribbon` | reference to `sys_aw_ribbon_setting`, mandatory | The legacy ribbon setting | Configuration Item - CMDB Health |
| `table` | table_name, mandatory | The table | `cmdb_ci` |
| `width` | integer, mandatory, default 2 | Choices 2, 3, 4, 5, 6 | 6 |
| `order` | integer, default 100 | Position | 100 |
| `specificity` | integer, default 0 | Ranks rows | 20 |
| `active` | boolean, default `true` | Whether the card shows | true |

`sys_aw_ribbon_setting` (label "Ribbon Setting", 5 rows): [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `name` | translated_field, mandatory | Name | Configuration Item - CMDB Timeline |
| `table` | table_name, mandatory | The table | `cmdb_ci` |
| `component` | reference to `sys_aw_ribbon_component`, mandatory | The card component | CMDB Timeline |
| `tag` | string | The component tag | `sn-cmdb-timeline-card` |
| `attrs` | glide_var on `sys_aw_ribbon_component_opt` | Values for the component options. Empty on all 5 rows. | empty |
| `width` | integer, mandatory, default 2 | Choices 2 to 12 | 6 |
| `order` | integer, default 0 | Position | 0 |
| `is_inheritable` | boolean, default `false` | Label "Inherit". The setting applies to child tables. | true |
| `workspace` | reference to `sys_aw_master_config` | Ties the setting to the legacy Agent Workspace | 3 of 5 rows |
| `experience_restricted` | boolean, default `true` | Hint: "Restrict this setting to experiences if no workspace specified" | false |
| `active` | boolean, default `true` | Whether the setting is in use | true |
| `sys_domain`, `sys_domain_path`, `sys_overrides` | | Domain and override fields | |

`sys_aw_ribbon_component` (label "Ribbon Component", 8 rows) has the fields `name`, `component` (reference to `sys_ux_lib_component`, mandatory), `tag` (mandatory) and `description`. [PDI]

| `name` | `tag` | Scope |
|---|---|---|
| Active SLA | `sn-component-workspace-sla` | global |
| Customer360 | `sn-component-workspace-customer360` | global |
| Timeline | `sn-component-workspace-timeline` | global |
| CMDB Health | `sn-cmdb-health-card` | `sn_cmdb_workspace`, repeated in `sn_cmdb_pg_templts` |
| CMDB Relationships | `sn-cmdb-relationship-card` | `sn_cmdb_workspace` |
| CMDB Timeline | `sn-cmdb-timeline-card` | `sn_cmdb_workspace`, repeated in `sn_cmdb_pg_templts` |

`sys_aw_ribbon_component_opt` (label "Ribbon Component Option", parent `var_dictionary`, 13 rows) defines the options of a component. Its own field is `model`, a reference to `sys_aw_ribbon_component`. Examples: Customer360 has `primary_user`, `primary_reference_table`, `primary_fields` and matching `secondary_*` and `tertiary_*` options. Timeline has `caller_field` and `fulfiller_role`. CMDB Timeline has `days` with the default 14. [PDI]

On the PDI, the configuration "CMDB Workspace" has two active cards: Timeline (order 100) and Health (order 200). "SOW Ribbon Config" (`36177a5c535130108e4dddeeff7b1296`) has the same two cards with `active` = `false`. So SOW shows no ribbon on this PDI. No ribbon setting for `incident` or `task` exists on the PDI. [PDI]

The user preference `workspace.showRibbon` shows or hides the ribbon for one user. [PDI]

### 9.6.8 Highlighted values

A highlighted value marks a field value with a colour on lists and headers. Two tables in the package "Agent Workspace - Highlighted Values" store it. Both extend `sys_metadata`. [PDI]

`sys_highlighted_value` (label "Highlighted Value", 82 rows) names the field. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `table` | table_name, mandatory | The table | `incident` |
| `field` | field_name, mandatory | The field. Dot-walking occurs in the data. | `priority`, `caller_id` |
| `workspace` | reference to `sys_aw_master_config` | Ties the row to the legacy Agent Workspace | |

`sys_highlighted_value_condition` (label "Highlighted Value Condition", 311 rows) holds the colour rules. One row is one rule for one highlighted value. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `highlighted_value` | reference to `sys_highlighted_value` | The highlighted value that owns the rule | priority |
| `conditions` | conditions | When the rule applies | `priority=1^EQ` |
| `color` | choice, default `positive` | The colour (choices below) | `critical` |
| `variant` | choice, default `tertiary` | `primary`, `secondary` or `tertiary` | `tertiary` |
| `size` | choice, default `md` | `sm` = Small, `md` = Medium | |
| `status` | choice | `critical`, `high`, `moderate`, `warning`, `info`, `positive`, `low` | |
| `show_icon` | boolean | Label "Show Icon" | false |
| `icon` | reference to `st_sys_design_system_icon` | An icon | |
| `order` | integer, default 0 | Order of the rule | 100 |
| `value_override` | translated_field | Label "Value Override" | |
| `hide_form_label` | boolean | Label "Hide Label" | |
| `form_label_description` | translated_field | Label "Label" | |

The choices of `color` are `critical`, `high`, `moderate`, `warning`, `info`, `positive`, `low`, `magenta`, `orange`, `green`, `teal`, `yellow`, `blue`, `pink`, `gray`, `brown`, `purple` and `green-yellow`. [PDI]

The rules for `incident.priority` in scope `sn_sow_inc` show the pattern. [PDI]

| `conditions` | `color` | `order` |
|---|---|---|
| `priority=1^EQ` | `critical` | 100 |
| `priority=2^EQ` | `high` | 200 |
| `priority=3^EQ` | `info` | 300 |
| `priority=4^EQ` | `moderate` | 400 |
| `priority=5^EQ` | `positive` | 500 |

The rule for `incident.caller_id` has the condition `caller_id.vip=true^EQ`, the colour `teal` and `show_icon` = `true`. [PDI]

A workspace links to highlighted values through a configuration. [PDI]

| Record | Table | Fields |
|---|---|---|
| Page property `highlightedValueConfigId` | `sys_ux_page_property` | `value` = sys_id of the configuration |
| The configuration | `sys_ux_highlighted_value_config` (label "UX Highlighted Value Configuration") | `name` (mandatory), `description`, `active`, `enable_background_color` (boolean, default `false`) |
| One link per highlighted value | `sys_ux_m2m_highlighted_value_config` (package "Agent Workspace - Highlighted Values") | `highlighted_value_config`, `highlighted_value`, `order` (default 0) |

The PDI has 19 configurations and 65 link rows. "SOW Highlighted Value Config" (`8db6365c535130108e4dddeeff7b1296`) links 8 highlighted values: priority (4 rows), task.priority, state, time_left and caller_id. [PDI]

Experiences that set `highlightedValueConfigId`: Service Operations Workspace, Asset Workspace (`6767859777221110814d99f69c5a99d2`) and Playbook Experience Portal (`8e05636d4343311045ad9c7385b8f251`). [PDI]

### 9.6.9 The four wrappers follow one pattern

Ribbon, header, view rules and highlighted values use the same pattern. A small `sys_ux_*` configuration row has a name. A page property on the workspace holds its sys_id. A link table attaches rows of an Agent Workspace table to the configuration. [PDI]

| Page property | Configuration table (rows) | Link table (rows) | Legacy row it attaches |
|---|---|---|---|
| `ribbonConfigId` | `sys_ux_ribbon_config` (2) | `sys_ux_ribbon_config_setting` (4) | `sys_aw_ribbon_setting` |
| `headerConfigId` | `sys_ux_header_config` (4) | `sys_ux_m2m_workspace_header_ux_header_config` (11) | `sys_aw_form_header` |
| `viewRuleConfigId` | `sys_ux_view_rules_configuration` (5) | `sys_ux_m2m_workspace_view_rule_ux_view_rule_config` (149) | `sysrule_view_workspace` |
| `highlightedValueConfigId` | `sys_ux_highlighted_value_config` (19) | `sys_ux_m2m_highlighted_value_config` (65) | `sys_highlighted_value`, with rules in `sys_highlighted_value_condition` |

Cross-scope composition is normal. The SOW configuration rows are in scope `sn_sow`. The link rows come from `sn_sow`, `sn_sow_inc`, `sn_sow_req` and `sn_sow_interaction`. A custom application follows the same pattern. It adds its own link rows that point at the configuration of the workspace. [PDI]

Test UIBT-141 answered a part of the run-time rule for ties. [TEST] It wrote the wrapper pattern (page property > configuration row > link row) by Table API for view rules and headers. The pattern works. An experience with no configuration property falls back as sections 9.6.4 and 9.6.6 describe. Among headers the lowest `order` wins. Not tested: `specificity`, ties inside one configuration, ribbon settings and highlighted values. [UNSURE]

### 9.6.10 Contextual side panel

The contextual side panel is the panel on the right of the record page. It has tabs. [VID sOQzachwvCc 9:49]

In SOW, each tab is a nested route. A nested route renders inside a viewport of a page. The route names the viewport in `sys_ux_app_route.parent_macroponent_composition_element_id`. [PDI]

| `route_type` | `order` | `parent_macroponent_composition_element_id` |
|---|---|---|
| `requestor-info` (scope `sn_sow_interaction`) | 102 | `contextual_sidebar` |
| `collaborate` (scope `sn_sow_collab`) | 500 | `contextual_sidebar` |

The first data dump of these two rows shows an empty parent. A later query returned a stored `parent_macroponent` value, the sys_id `fc319b36537030102d05ddeeff7b12bd`. A query on `sys_ux_macroponent` finds no row with that sys_id on the PDI. [PDI] An older reading said that these rows add a tab to any page that has a viewport with that element id. Test UIBT-117 disproved it. [TEST] The test made two routes for `contextual_sidebar` on a record page that has this viewport. One route had an empty parent. One had a parent sys_id that no `sys_ux_macroponent` row has. Neither added a tab. So a route with a missing parent shows nothing. Why the two SOW rows name a sys_id with no row is not known. [UNSURE]

Test UIBT-64 wrote such a route by Table API. [TEST] The route had `parent_macroponent_composition_element_id` = `contextual_sidebar`, `icon` = `star-outline` and `order` = `50`. Its parent was the record page that Fluent `Workspace()` makes. No tab showed. That page has no element `contextual_sidebar`. Its viewports are `modalContainerViewport`, `record_page_tabs` and `viewport_gph`. Its side panel is the component `stackable_side_by_side_panel` with fixed items.

The tab showed after one change. [TEST] We copied the Global page "Record" (`6007171953b8301033cdddeeff7b12af`), which has the viewport `contextual_sidebar`. We added the copy as a second variant of the record screen, with `screen_condition` = `table=problem`. We set `parent_macroponent` of the route and of its screen to the copy. A problem record then showed one tab with a star icon. The route field `icon` gives the tab icon, and `order` gives its place. An incident record still got the `Workspace()` page. Both variants had `order` = `0`, so the variant whose condition matches wins.

SOW also has an extension point named "SOW - Sidebar tabs top". An extension point is a record that lets other applications add pages to a named place. 13 routes on the PDI use it in `sys_ux_app_route.extension_point`. [PDI] Chapter 8 describes extension points and page collections.

The 13 routes have an empty `app_config`. Their `parent_macroponent` is "UXR Base Experience Shell" (`76a83a645b122010b913030a1d81c780`). Their `parent_macroponent_composition_element_id` is empty. [PDI]

| `route_type` | `order` | Scope |
|---|---|---|
| `record_info` | 100 | `sn_sow` |
| `service-relationships` | 100 | `sn_sow` |
| `requestor-info` | 102 | `sn_sow_interaction` |
| `next_best_action` | 200 | `sn_sow` |
| `infrastructure-relationships` | 200 | `sn_sow` |
| `agent-assist` | 300 | `sn_sow` |
| `collab-tab` | 500 | `sn_sow_collab` |
| `checklist` | 600 | `sn_sow` |
| `attachments` | 700 | `sn_sow` |
| `response-templates` | 750 | `sn_sow_itsm_common` |
| `templates` | 800 | `sn_sow` |
| `playbooks` | 870 | `sn_sow_record` |
| `email-template` | 900 | `sn_sow` |

So the route type `requestor-info` exists twice. One row belongs to the SOW app configuration. The other row belongs to the extension point. [PDI]

**A hand-made tab on this extension point works.** [INST2] A proof of 2026-12-04 added one tab to the SOW side panel with five Global records. A server script wrote them. No vendor record changed.

| Record | Fields that matter |
|---|---|
| One `sys_ux_macroponent` | `category` = `page`; `extends` = `19be392623033300f4b4c50947bf65ba`; `extension_point` empty; three string props `recordSysId`, `recordTable` and `userSysId` |
| One `sys_ux_screen_type` | `name` only |
| One `sys_ux_app_route` | `extension_point` = the sys_id of "SOW - Sidebar tabs top" (`728ec88c43fa2110f20fff53e9b8f278`); `parent_macroponent` = `76a83a645b122010b913030a1d81c780`; `app_config` and `parent_macroponent_composition_element_id` empty; `screen_type` = the new screen type; `route_type` = a new unique name; `icon` = `user-outline`; `order` = `103` |
| Two `sys_ux_screen` | one for `incident` and one for `interaction`; both name the same macroponent and the same screen type; `parent_macroponent` = `76a83a645b122010b913030a1d81c780`; `app_config` empty; `order` = `100` |

What the proof showed:

- The tab showed on an incident and on an interaction. The tab that the vendor opens first stayed first.
- `sys_ux_app_route.name` is the label of the tab. `sys_ux_app_route.icon` is its icon. `sys_ux_app_route.order` gives its place: order 103 came after the vendor tab with order 100.
- `sys_ux_macroponent.extension_point` was empty and the tab still showed. So the route field is enough here too (chapter 3, section 3.8).
- The page loads only when the user opens the tab. Its two look-ups have `readEvaluationMode` = `EAGER`. The record page made 12 data calls before the click and 13 after it.
- The page gets nothing from the record page by default. The first version had no bindings on the screens. Its look-ups ran with empty props, and the tab showed labels with empty values.
- The screen passes the record to the page. `sys_ux_screen.macroponent_config` binds each page prop to a controller of the extension point. Chapter 3, section 3.12, has the JSON.
- The requester sits in another field on each table: `incident.caller_id` and `interaction.opened_for`. So the proof needed one screen for each table. Each screen has a condition on the table, in the form that the vendor screens use:

```
controller.sowrecordctrl.inputs.inputTable=incident^controller.sowrecordctrl.inputs.inputSysId!=-1
```

`sowrecordctrl` and `record` are the two `depKey` values in `sys_ux_extension_point.controller_dependencies` of this extension point. A screen condition and a binding name a controller by its `depKey`.

Not tested in the proof: a user without the admin role, a record with no requester, and an upgrade of SOW over these records.

The page property `hideContextualSidebar` in SOW holds this JSON. [PDI]

```json
[{"table":"sys_user_group","tab":"id=cllanqdxq01av3b7srbf5i3t3^route=team-schedule"}]
```

What an author does in UI Builder:

- Add a tab. Select the Contextual side panel component on the record page and choose Add. Set a label, an icon and an order. An order of -100 sorts first. UI Builder creates a sub page for the tab content. [VID XWp6TWkIf5w 0:56]
- Change a tab. Open the sub page, for example "Record information SNC". Duplicate the read-only variant. Edit the copy and set its order to 0. The shipped variant has order 100. [VID 7TOdfHdpLUg 1:42]
- Hide a tab. Open the page definition, open the related list Child screens, and edit the screen condition or set Active to false. [VID ZIYIAdQ52uA 1:06]

Tabs seen on a SOW incident: Record information, Recommendations, Agent Assist, Experts on call, Collaborate, Coaching assessment, Attachments, Templates and Response templates. [VID w-TPY5-C0uw 29:00] In the SOW Admin Center, each tab is a true or false switch. [VID WLZoI1XLHSs 8:15]

The user preference `workspace.showAgentAssist` has the label "Show sidebar" in the SOW settings menu. [PDI]

Two side panel tabs use records from outside UI Builder. Response templates come from System Definition > Response Template Configuration. A response template has a name, a short name, a table, a group visibility, conditions, a body and channels. Record templates have a name, a table, a user, a group and the template fields. The agent applies both from the side panel. [VID 5y_QAgwPqb8 0:46] [VID ULqNXRtQMfc 0:30]

The attachments panel is the drop zone for files in a configurable workspace. The whole page is not a drop zone. [VID PdfKkQXckoU 39:30]

The generated standard record page has the elements "Tab sidebar", "Stackable Side By Side Panel", "Agent assist", "Attachment" and "Template". [SDK]

The legacy Agent Workspace stores side panel tabs as records. One video shows the fields Name, Implemented as, UI component, Icon, Table, Workspace, View and Component attributes. The table name is not confirmed. [VID md_6g9EdwaE 24:18] [UNSURE]

### 9.6.11 Activity stream

The activity stream shows journal entries and field changes. The compose area has tabs for work notes, comments and email. [VID 5TErpVYNdoo 9:53]

| What | Record | Evidence |
|---|---|---|
| Elements on the page | "Activity Stream" and "Activity Stream Compose" in the standard record page | [SDK] |
| The formatter on the form layout | A `sys_ui_element` row with `element` = `activity.xml` and `type` = `formatter` in the Notes section of `incident`, view `sow` | [PDI] |
| The formatter record | `sys_ui_formatter` "Activities (filtered)", `formatter` = `activity.xml`, `table` = `global` | [PDI] |
| Tags | Page property `activityStreamProps` (type `json`), value `{"tags":[{"color":"","icon":"","label":"","tables":[]}]}` in SOW | [PDI] |
| Expandable tiles | Page property `enableExpandableActivityStreamTiles` (boolean), `false` in SOW | [PDI] |
| Hide journal input fields | `sysrule_view_workspace.hide_journal_input_fields` | [PDI] |

One video shows that the activity stream appears in the workspace after the admin puts the activity formatter back on the form layout. [VID ktoBZ_GBg3I 11:43]

An author sets activity stream tags per page variant and per table, in the Activity stream component properties. Agents cannot create tags. [VID WdDIT1QM7JM 2:27] A change to the tags needs an owned copy of the record page variant. [VID s9lgAOYkCvg 14:40]

### 9.6.12 Formatters

A formatter is a non-field element on a classic form. The table `sys_ui_formatter` has 120 rows on the PDI. [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `name` | string | Name | Activities (filtered) |
| `formatter` | string | A UI macro or file name | `activity.xml` |
| `table` | table_name | The table | `global` |
| `type` | string, default `formatter` | Choices `formatter` and `component`. All 120 rows have `formatter`. | formatter |
| `active` | boolean, default `true` | Whether it is in use | true |
| `seismic_component` | reference to `sys_ux_macroponent` | A component that renders the formatter in a workspace. 1 row has a value: `sn-template-formatter`. | |
| `angular_module` | string | "Application used in this formatter". 5 rows have a value. | `inlineChecklist` |
| `widget` | reference to `sys_ux_widget` | 1 row has a value: "Attached Knowledge" | |

The sources disagree in wording here. One ServiceNow speaker says formatters are not supported in a workspace, and components replace them. [VID eB1Kr7kp1_4 17:05] The data shows that the activity formatter on the form layout matters to the workspace. [PDI] [VID ktoBZ_GBg3I 11:43] The safe reading is narrow. Only a formatter with a workspace component renders. The activity formatter is one of them.

### 9.6.13 UI policies and client scripts

The notes hold only a few facts on this topic.

- UI policies and form views that an admin configured for Agent Workspace generally work in a configurable workspace. [VID UIpIx6n_uyg 23:34]
- Form Builder can add fields and UI policies to the view in use. The UI policies apply in the workspace form. [VID OwlxigbrcMU 50:38]
- A workspace form is separate from a classic form. One video reports a missing field and a missing button as parity defects. [VID gC0_JMwzJZ0 19:24]
- Workspace code on a UI action runs with `g_form`. Samples also use `g_user`, `g_modal.showFields`, `g_modal.showFrame`, `GlideAjax` and `getMessages`. [PDI] [SHARE]
- `g_aw.openRecord(...)` is the legacy Agent Workspace API. One global UI action still uses it. [PDI]
- The table `sys_aw_registered_scripting_modal` registers components that scripts can open as modals. It has the fields `api`, `public_api` and `component`. The PDI has 0 rows. [PDI]

The notes do not show which field on a client script or a UI policy turns it on for a workspace. [UNSURE]

### 9.6.14 Other record page parts

| Part | Record or control | Evidence |
|---|---|---|
| Overview tab in SOW | Nested route `incident-overview` (order 0, scope `sn_sow_inc`) under the macroponent "Record Page Tabs". A second `incident-overview` route (order 100) uses the extension point "SOW - Record tabs left". | [PDI] |
| Playbook tab in SOW | Nested route `sow-playbook` (order 1000, field `show`) under "Record Page Tabs". A second `sow-playbook` route (order 1000) uses the extension point "SOW - Record tabs right". A scripted screen condition calls `SOWDefaultRecordRouteUtil().hasPlaybook`. | [PDI] |
| Record tabs in SOW | One video names the tabs Overview, Investigation, Details and Related records. | [VID gIw06ID_1KY 33:22] |
| Modals | Routes `sowformmodal` and `sowformmodalv2` in the element `modalContainerViewport` | [PDI] |
| Form prefetch | Page property `hasFormPrefetchEnabled` = `true` | [PDI] |
| Recommended actions | Page property `hasRecommendationActionsEnabled` = `false` (scope `sn_sow_record`) | [PDI] |
| Reference search on click | Page property `ref_search_on_click` = `false` | [PDI] |
| Record preview | Opens in a new tab or a popover. The standard record page has a setting for it. | [VID A1Cun1VSUAY 13:40] |
| Keyboard save | Ctrl+S saves the record | [VID ktoBZ_GBg3I 33:27] |
| Banners on the record | Page property `announcementsConfig` (JSON). Its top-level keys are table names, such as `sys_ux_banner_announcement`, `incident` and `cmdb_ci_outage`. | [PDI] |

Some changes need an owned copy of the record page variant: modals, page-level events and activity stream tags. Page collections and declarative actions do not need one. [VID gIePb4VuGaY 6:49]

ServiceNow advises against reordering the SOW record tabs. Recommended actions depend on the tab order. [VID sOQzachwvCc 40:32]

### 9.6.15 Playbook tables behind the Playbook component

A playbook is a guided process with stages and activities. The Playbook component shows it on a record page as a set of cards. The component is `now-playbook-experience`, the `sys_ux_lib_component` row `9d0bc73916d784d8692b89e9553124dc`. [PDI]

A declarative action places the component on the page. The action is a `sys_declarative_action_assignment` row for the Form model. Its `ui_component` is `now-playbook-experience`. Its `action_attributes` holds the key `playbookExperienceId`. The value is the sys_id of a `sys_playbook_experience` row. [PDI] Chapter 10 describes the action tables.

One sample is the action `playbook` on `incident_task` (`32d2f5f50bee101039dd818393673ac6`, Global scope). [PDI]

| `sys_declarative_action_assignment` field | Value |
|---|---|
| `action_name` | `playbook` |
| `label` | Playbook |
| `table` | `incident_task` |
| `view` | The view with `sys_ui_view.name` = `workspace` |
| `form_position` | `related_item` |
| `ui_component` | `now-playbook-experience` |
| `script_condition` | `sn_playbook.PlaybookExperience.parentRecordContainsPlaybook(current)` |
| `action_attributes` | Keys `activityView` = `stacked`, `playbookExperienceId` = `98e09a560f2200102920c912d4767e1a`, `parentSysId`, `parentTable`, `compactMode`, `recordGeneratorQuery`, `isNewParentRecord` |

The same action exists for `incident`, `problem`, `problem_task`, `change_request` and `change_task`. It exists with the `form_position` values `related_item` and `contexual_sidebar`. The stored choice value has that spelling. [PDI]

The tables below drive what the component shows. Their package is "Playbook Experience Core" unless the row says otherwise. Row counts are from the PDI. [PDI]

| Table | Label | Rows | What it holds |
|---|---|---|---|
| `sys_playbook_experience` | Playbook Experience | 8 | One named playbook experience. The `playbookExperienceId` key points here. |
| `sys_playbook_experience_configuration` | not in the notes | 2 | Display options for one playbook experience |
| `sys_playbook_experience_activity_ui` | not in the notes | 75 | The page that draws one kind of activity card |
| `sys_playbook_activity_renderer` | Playbook Activity Override | 37 | A rule that replaces the card of one activity |
| `sys_playbook_experience_action_assignment_map` | not in the notes | 143 | The buttons on a card |
| `sys_playbook_experience_status_mapping` | Playbook Experience Status Mapping | not counted | Names the table and field that hold a status for one playbook experience |
| `sys_playbook_experience_state_to_status` | Playbook Experience Activity State To Experience Status Map | not counted | Maps an activity state to a status value |
| `sys_playbook_experience_status_to_state` | Playbook Experience Status To Activity State Map | not counted | Maps a status value to an activity state |
| `sys_playbook_experience_record_generator` | Playbook Experience Record Generator | 0 | Settings for an activity that creates a record |
| `sys_pd_activity_type` | Activity UI Layout | 62 | The layout of an activity. Package "Process Automation Definition Shared". |
| `sys_pd_panel_override` | Panel Override | 4 | A panel override for the playbook designer. Package "Process Automation Designer Core - Model". |

The PDI has these 8 `sys_playbook_experience` rows. [PDI]

| Name | Scope |
|---|---|
| Global Playbook Experience (`98e09a560f2200102920c912d4767e1a`) | global |
| SC Critical Update Playbook | global |
| SOW Playbook Experience | `sn_sow` |
| Remedial Action Playbook Experience | `sn_sow_inc` |
| Guided Setup Playbook Experience | `sn_ads_setup` |
| Upgrade Management Playbook Experience | `sn_upgrade_mgmt` |
| SGC Playbook Experience | `sn_sgc_central` |
| SC Best Practice Playbook | `sn_vsc` |

`sys_playbook_experience_configuration` has these fields. [PDI]

| Field | Type | Default | What it holds |
|---|---|---|---|
| `playbook_experience` | reference to `sys_playbook_experience`, mandatory | | The playbook experience |
| `active` | boolean | `true` | Whether the row is in use |
| `order` | order_index | 0 | Order of the row |
| `filter_fields` | string | | Fields for the filter, such as `assigned_to,state` |
| `filter_on_playbook_card_status` | boolean | `true` | Label "Filter on playbook card status" |
| `assigned_to_field` | string | | The field that names the assignee. Both rows have `assigned_to`. |
| `max_form_fields_on_card` | integer | 15 | Label "Max form fields on card". One row has 50. |
| `expand_first_prioritized_card` | boolean | `true` | Label "Expand first prioritized card" |
| `show_activity_state` | boolean | `true` | Label "Show Activity State" |
| `show_automated_manual_indicator` | boolean | `true` | Label "Show Automated Task Indicator" |
| `pending_activity_display` | choice | `SHOW_ALL` | Label "Pending Item Visibility" |
| `stage_visibility` | choice | `HIDE_STAGES_WITH_NO_ACTIVITIES` | Label "Stage Visibility" |
| `inaccessible_data_visibility` | choice | `HIDE_INACCESSIBLE_DATA` | Label "Inaccessible Data Visibility" |
| `playbook_table` | table_name | `sys_pd_process_definition` | Label "Playbook table" |
| `playbook_record` | document_id | | Empty on both rows |
| `sla_configuration` | reference to `sla_timer_config` | | Empty on both rows |
| `sys_domain`, `sys_domain_path` | domain fields | | Domain of the row |

`sys_playbook_experience_activity_ui` ties a card to a UI Builder page. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | string, mandatory | Name, such as "UM Preview app upgrade UI" |
| `playbook_experience` | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `experience_type` | reference to `sys_pd_activity_type`, mandatory | Label "Layout" |
| `macroponent` | reference to `sys_ux_macroponent` | The page content of the card. All 75 rows have a value. |
| `screen` | reference to `sys_ux_screen` | The screen of the card. All 75 rows have a value. |
| `ui_template` | reference to `sys_playbook_experience_activity_ui` | A base row, such as "Default" or "Iframe" |
| `aix_widget` | reference to `sys_aix_widget` | Label "AIX Widget". 19 rows have a value. |

So an activity card is a macroponent with a screen. A transpiler that writes a custom card must write both rows and one `sys_playbook_experience_activity_ui` row. This is a reading of the fields. The notes hold no write test for it. [UNSURE]

`sys_playbook_activity_renderer` has these fields. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | string, mandatory | Name |
| `playbook_experience` | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `type` | reference to `sys_pd_activity_type`, mandatory | Label "Layout" |
| `activity_definition` | reference to `sys_pd_activity_definition` | The activity that the rule covers |
| `ui_selector` | choice | Label "UI". Values `activity_ui` and `aix_widget`. |
| `activity_ui` | reference to `sys_playbook_experience_activity_ui` | The card to use |
| `aix_widget` | reference to `sys_aix_widget` | A widget to use in place of a card |
| `renderer` | reference to `sys_ux_lib_component` | Label "UI Component" |
| `activity_state` | choice | Label "Activity State". 5 rows have `SKIPPED`. |
| `expand_state` | string | Label "Prioritized". Values `expanded` and `collapsed`. |
| `input_table`, `input_table_conditions` | table_name, conditions | Labels "Parent Table" and "Parent Table Conditions" |
| `associated_table`, `associated_table_conditions` | table_name, conditions | Labels "Associated Table" and "Associated Record Conditions" |
| `activity_property_conditions`, `activity_property_conditions_table` | conditions, string | Label "Experience Property Conditions" |
| `roles`, `roles_required` | glide_list of `sys_user_role` | Empty on all 37 rows |
| `order` | order_index, default 0 | Order of the rule |
| `active` | boolean, mandatory, default `true` | Whether the rule is in use |
| `description` | string | Free text |

`sys_playbook_experience_action_assignment_map` links a card to a declarative action. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `playbook_experience` | reference to `sys_playbook_experience`, mandatory | The playbook experience |
| `declarative_action_assignment` | reference to `sys_declarative_action_assignment`, mandatory | The action. `restart_activity` has 32 rows and `skip_activity` has 16. |
| `activity_definition` | reference to `sys_pd_activity_definition` | Limits the button to one activity. 118 of 143 rows have a value. |
| `display_order` | number | 1 row has a value |

"Global Playbook Experience" has 97 of the 143 rows. [PDI]

The dictionary gives the fields of the four small tables. [PDI]

| Table | Fields |
|---|---|
| `sys_playbook_experience_status_mapping` | `playbook_experience` (reference to `sys_playbook_experience`), `experience_status_table` (table_name), `experience_status_field` (field_name), `order`, `active` |
| `sys_playbook_experience_state_to_status` | `experience_status_mapping_record` (reference to `sys_playbook_experience_status_mapping`), `activity_card_value` (choice), `experience_status_record_value` (string) |
| `sys_playbook_experience_status_to_state` | `experience_status_mapping_record` (reference to `sys_playbook_experience_status_mapping`), `experience_status_record_value` (string), `activity_card_value` (choice) |
| `sys_playbook_experience_record_generator` | `process_definition` (reference to `sys_pd_process_definition`), `table`, `template_fields` (template_value), `create_record_activity_name`, `create_record_form_view` (reference to `sys_ui_view`), `show_create_record_form`, `description`, `order`, `active` |

`sys_pd_activity_type` has the fields `name`, `icon` (reference to `st_sys_design_system_icon`), `color`, `color_category` (reference to `sys_ux_theme_property`) and `default_activity_ui`. The field `default_activity_ui` points at `sys_playbook_experience_activity_ui`. Its default is `0f3d316cff313010667053ea793bf150`, the row "Default". [PDI]

`sys_pd_panel_override` has these fields. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | translated_text | Name, such as "Questionnaire" |
| `item_type` | choice, mandatory | `process` = Process, `lane` = Stage, `activity` = Activity |
| `ui_component` | reference to `sys_ux_macroponent`, mandatory | The component, such as `sn-pd-config-questionnaire` |
| `process_type` | reference to `sys_pd_process_type` | Label "Playbook type" |
| `activity_definition` | reference to `sys_pd_activity_definition` | The activity |
| `additional_functionality` | choice | `placeholder` or `questionnaire` |

The engine tables of playbooks are out of scope for this book. The main ones on the PDI are `sys_pd_process_definition` (55 rows, the playbooks), `sys_pd_lane` (128 rows, the stages) and `sys_pd_activity` (204 rows). [PDI]

One community app ships a playbook next to its workspace. It has one row each in `sys_playbook_experience`, `sys_playbook_experience_configuration`, `sys_playbook_experience_record_generator` and `sys_pd_process_definition`. [GH]

In SOW, the route `sow-playbook` shows the Playbook tab (9.6.14). The side panel route `playbooks` belongs to the scope `sn_sow_record` (9.6.10). [PDI]

## 9.7 UI actions on the workspace form

A UI action is a `sys_ui_action` row. It is a button, link or menu item on a classic form or list. Some fields on the same row place it on a workspace form. [PDI]

| `sys_ui_action` field | Label | Type | Default | Meaning |
|---|---|---|---|---|
| `form_button_v2` | Workspace Form Button | boolean | false | Shows the action as a button on workspace forms. `true` on 92 rows. |
| `form_menu_button_v2` | Workspace Form Menu | boolean | false | Shows the action in the overflow menu of the form. `true` on 41 rows. |
| `client_script_v2` | Workspace Client Script | script | empty | Client code for the workspace. The body is `function onClick(g_form) { ... }`. |
| `format_for_configurable_workspace` | Format for Configurable Workspace | boolean | false | Hint: "Select if this ui action will be used in a configurable workspace." `true` on 61 rows. |
| `client` | Client | boolean | false | With `true`, the workspace runs `client_script_v2` where the classic form runs `onclick`. Test UIBT-126 saw both on one UI action. [TEST] |
| `onclick` | Onclick | string | | Classic forms only, for example `resolveIncident();` |

`sys_ui_action` has no column with a name that starts with `workspace`. The word "Workspace" is only in the labels. [PDI]

`client_script_v2` is not empty on 1,444 rows. Only 102 rows differ from the empty stub `function onClick(g_form) {\n\n}`. [PDI]

131 rows have a workspace flag. 95 are in the Global scope. [PDI]

The UI action "Resolve" on `incident` (`action_name` = `resolve_incident`) has `client` = `true`, `form_button_v2` = `true` and this `client_script_v2`. [PDI]

```js
function onClick() {
	g_form.setValue('incident_state', 6);
	g_form.setValue('state', 6);
	g_form.setValue('resolved_by', g_user.userID, g_user.getFullName());
	// Call the UI Action and skip the 'onclick' function
	g_form.submit(g_form.getActionName());
}
```

SOW does not use this UI action. Its action bar uses the declarative action `sow_incident_resolve`. [PDI]

Other samples on `incident`: [PDI]

| UI action | Flags | Notes |
|---|---|---|
| Close (`close_incident`, global) | `client` = `false`, `form_button_v2` = `true`, `format_for_configurable_workspace` = `true` | Server-side. A `sys_ux_form_action` row wraps it and places it in the SOW incident layout. |
| Report Knowledge Gap (`report_nowledge_gap_inc`, scope `sn_sow_inc`) | `form_menu_button_v2` = `true`, `format_for_configurable_workspace` = `true`, `client` = `true`, `isolate_script` = `true` | Uses `g_modal.showFields({...})` and `new GlideAjax("sn_sow_inc.SOWIncidentUtilsAjax")` |
| Assign to me (`ws_assign_incident_to_me`, scope `sn_itsm_workspace`) | `form_button_v2` = `true` | Server-side, with the condition `new global.IncidentUtils().canAssignToMe(current);` |

A UI action reaches a configurable workspace form in two steps. First, the admin sets the flag `form_button_v2` or `form_menu_button_v2` on the UI action. Second, a `sys_ux_form_action` row with `action_type` = `ui_action` and a layout item can set its order, overflow and group in the action bar. The second step is optional. [PDI] The notes do not show whether `format_for_configurable_workspace` must be `true` for the layout tables to apply. [UNSURE] Test UIBT-59 confirms that the second step is optional. [TEST] A UI action with `form_button_v2` = `true` and `format_for_configurable_workspace` = `true` showed with no layout. It showed in every workspace, also in one with no `actionConfigId`. Only its `condition` limited it. Chapter 10, section 10.10.1, has the detail.

The page property `actionConfigId` names the `sys_ux_action_config` row of the workspace. In SOW it is `f03cde97534130108b91ddeeff7b12f5`, name "SOW Actions". 12 experiences on the PDI set this property. [PDI] Chapter 10 covers the action tables.

## 9.8 Legacy Agent Workspace tables (`sys_aw_*`)

### 9.8.1 What the legacy workspace is

Agent Workspace is the older workspace product. Records drive it, not UI Builder pages. Its tables start with `sys_aw_`. [PDI]

The PDI has one legacy workspace. It is the `sys_aw_master_config` row "Agent Workspace" (`7b24ceae5304130084acddeeff7b12a3`, scope `sn_agent_workspace`). Its `active` field is `false`. [PDI]

The legacy workspace is also a UX page and a page registry row. The master configuration row is a settings form over them. [PDI]

| `sys_aw_master_config` field | Value on the PDI |
|---|---|
| `workspace_url` | `agent`. Hint: "Unique URL path that launches this Workspace, will be prepended by workspace/" |
| `compiled_page` | `sys_ux_page` "Workspace Core" (`b70867ad0f603300bb57f4a1ff767e15`) |
| `compiled_page_registry` | `sys_ux_page_registry` "Agent Workspace" (`09d6f2c28727030084aca571d5cb0b5b`) |
| `navigation_type` | `tab`. Choices: `tab` = Session Tabs, `breadcrumb` = Single Page. |
| `global_search` | `sys_aw_global_search_config` "Workspace search settings" |
| `global_search_data` | `sys_search_context_config` "Agent Workspace Search Config" |

A legacy workspace from a community repository shows the same model. Its registry row has `page` = Workspace Core, `path` = `workspace/simple_todo` and `admin_panel_table` = `sys_aw_master_config`. Its page properties are `ws_navigation_mode` = `tab` (type `choicelist`), `ws_active_search`, `ws_active_notification` and `ws_active_user_pref`. [GH]

A second export, from a GitLab repository of 2019, has the same model. It holds one `sys_aw_master_config` row with `workspace_url` = `configuration_veri`, `compiled_page` = Workspace Core and `navigation_type` = `tab`. It also holds 3 `sys_aw_module` rows, 7 `sys_aw_renderer` rows, 7 `sys_ux_custom_content_root_elem` rows and 4 page properties. Its home module has `id` = `home`, `icon` = `home-outline`, `type` = `full` and `content_component` = `sn-workspace-home`. [GH] A transpiler has one use for these tables. It must recognise a legacy workspace and skip it.

With Next Experience on, Agent Workspace still opens in a new browser tab and does not get the new styling. [VID 5fvAfQ3E8dg 21:49]

Videos show how an admin configures the legacy workspace. These facts come from videos only.

- The legacy application menu has modules for setup: Guided Setup, Settings, New record menu, New button list exclusions, Notification triggers and Search sources. It also has Form settings (ribbon and form header), List categories and List filters. [VID SPKbfm8JZWw 0:30]
- On a record, the user menu has Configure page with Form layout, Form header, UI actions, Ribbon and Side panel. [VID M1lsoidXHzw 40:16]
- A legacy workspace picks its landing page by the lowest Order among the active ones. In one video, a copy with order 0 won over rows with 200 and 1000. [VID YO-mKqtfmQA 18:20]

### 9.8.2 What configurable workspaces still read

| Table | Rows on the PDI | Still used by configurable workspaces? |
|---|---|---|
| `sys_aw_master_config` | 1 | Only as the target of `workspace` references. A row with that reference belongs to the legacy workspace. |
| `sys_aw_module` | 3 | No. Legacy modules Home, Lists, Inbox. |
| `sys_aw_new_menu_item` | 1 | No. The legacy "+" menu. `chrome_tab` replaces it. |
| `sys_aw_renderer`, `sys_aw_renderer_type` | 17, 2 | No. Legacy record renderers. |
| `sys_aw_list`, `sys_aw_list_category` | 37, 10 | No. `sys_ux_list` and `sys_ux_list_category` replace them. |
| `sys_aw_list_attribute`, `sys_aw_my_list` | 0, 0 | No. `sys_ux_my_list` replaces the second one. |
| `sys_aw_crud_exclusions` | 29 | No. The configurable equivalent is `sys_workspace_declarative_action_exclusion`. |
| `sys_aw_form_uiaction_layout`, `sys_aw_form_uiaction_group` | 0, 0 | No. `sys_ux_form_action_layout` and its child tables replace them. |
| `sys_aw_form_header`, `sys_aw_form_header_secondary_values` | 163, 775 | Yes, through `sys_ux_m2m_workspace_header_ux_header_config` (9.6.6) |
| `sys_aw_form_default_section` | 0 | It hangs off `sysrule_view_workspace` (9.6.4) |
| `sys_aw_ribbon_component`, `sys_aw_ribbon_component_opt`, `sys_aw_ribbon_setting` | 8, 13, 5 | Yes, through `sys_ux_ribbon_config_setting` (9.6.7) |
| `sysrule_view_workspace` | 281 | Yes, through `sys_ux_m2m_workspace_view_rule_ux_view_rule_config` (9.6.4) |
| `sys_aw_global_search_config` | 5 | Yes, through the page property `global_search_configurations` (9.9) |
| `sys_aw_registered_scripting_modal` | 0 | Not shown. Empty on the PDI. |

This table is a reading of the data on the PDI. [PDI]

The legacy rows have a flag named `experience_restricted`. `sys_aw_ribbon_setting.experience_restricted` and `sysrule_view_workspace.experience_restricted` both default to `true`. A row with an empty `workspace` and `experience_restricted` = `false` is tied to no experience. [PDI] For `sysrule_view_workspace`, every configurable workspace applies such a row as a fallback (test UIBT-141, section 9.6.4). [TEST] `sys_aw_ribbon_setting` was not tested. [UNSURE]

### 9.8.3 `sys_aw_master_config` (Workspace)

Package "Agent Workspace - Main Configuration". [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | string, mandatory | Name |
| `workspace_url` | string, mandatory | URL path after `workspace/` |
| `active` | boolean, default `true` | Whether the workspace is in use |
| `description` | string | Free text |
| `navigation_type` | string, mandatory, default `tab` | `tab` or `breadcrumb` |
| `compiled_page` | reference to `sys_ux_page` | The UX page |
| `compiled_page_registry` | reference to `sys_ux_page_registry` | The page registry row |
| `global_search` | reference to `sys_aw_global_search_config`, mandatory | Label "Global Search View Config" |
| `global_search_data` | reference to `sys_search_context_config`, mandatory | Label "Global Search Data Config" |
| `search_enabled` | boolean | Search in the header |
| `notifications_enabled` | boolean | Notifications in the header |
| `user_preference_controls_enabled` | boolean, default `true` | User preference controls |
| `hide_search_results_count` | boolean, default `false` | Hide the search result count |
| `show_search_result_redaction_warning` | boolean, default `false` | Warn when the number of returned records does not match the record count |
| `brand_color` | color | Label "Brand color 1". "Will be applied to the Workspace header" |
| `primary_color` | color | Label "Brand color 2". "Will be applied in key areas of the Workspace interface" |
| `workspace_logo` | user_image | "Replace the ServiceNow logo with your own" |

The hex value of a brand colour needs the `#` sign. [VID 3SOiAN_1acE 21:10]

### 9.8.4 Legacy modules, menu and renderers

`sys_aw_module` (label "Workspace Module") is one icon of the legacy left navigation. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `id` | string, mandatory | A readable id that shows in the URL: `home`, `list`, `inbox` |
| `label` | translated_field | Text under the icon |
| `icon` | string, mandatory | An icon name, such as `list-outline` |
| `type` | string, mandatory | `full` = Full, `master_detail` = Main Detail, `win` = Window |
| `order` | integer, default 100 | Position |
| `workspace_config` | reference to `sys_aw_master_config`, mandatory | The workspace |
| `content`, `detail`, `toolbar_button` | references to `sys_ux_custom_content_root_elem` | Compiled content, detail and toolbar button |
| `content_component`, `detail_component` | references to `sys_ux_lib_component` | Empty on all rows |
| `content_tag`, `detail_tag` | string | Empty on all rows |
| `content_attrs`, `detail_attrs` | glide_var | Empty on all rows |
| `roles` | glide_list of `sys_user_role` | Roles that see the module |
| `sys_props` | string | "List of System Properties to be valid for this module to render". The inbox module needs `glide.awa.enabled`. |
| `hide_until_ready` | boolean, default `false` | "Hide the button on page load." |
| `active`, `sys_domain`, `sys_domain_path`, `sys_overrides` | | Common fields |

`sys_aw_new_menu_item` (label "New Record Menu Item") has `table` (mandatory), `order` (default 100), `workspace_config` (mandatory) and `active`. The one row on the PDI is for `interaction`. [PDI] The agent needs the create ACL on the table. [VID md_6g9EdwaE 4:13]

`sys_aw_renderer` (label "Workspace Renderer") maps a table to a custom record renderer. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `table` | table_name | The table |
| `custom_renderer` | reference to `sys_ux_lib_component` | The component. 9 rows use `sn-knowledge-discussion-wrapper`. 3 use `sn-component-catalog-item`. |
| `custom_renderer_tag` | string, mandatory | The component tag |
| `macroponent` | reference to `sys_ux_macroponent` | Empty on all rows |
| `renderer_type` | choice, default `record` | `record` or `layout` |
| `type_ext` | reference to `sys_aw_renderer_type`, mandatory | The renderer type row |
| `module_flag` | boolean, default `true` | `false` on 16 of 17 rows |
| `workspace_config` | reference to `sys_aw_master_config`, mandatory | The workspace |
| `workspace_module` | reference to `sys_aw_module` | A module |
| `active` | boolean, default `true` | Whether it is in use |

`sys_aw_renderer_type` has one field, `renderer_type`. Its two rows are `record` and `layout`. [PDI]

### 9.8.5 Legacy lists

`sys_aw_list` (label "Workspace List", 37 rows) and `sys_aw_list_category` (label "Workspace List Category", 10 rows) are the legacy list menu. [PDI]

| `sys_aw_list` field | Type | What it holds |
|---|---|---|
| `title` | translated_field, mandatory | Label "List name" |
| `table` | table_name, mandatory | The table |
| `category` | reference to `sys_aw_list_category`, mandatory | The category |
| `columns` | field_list, mandatory | "The columns to be shown in the list" |
| `condition` | conditions | The filter |
| `order` | decimal, mandatory | Position |
| `roles` | user_roles | Roles that see the list, such as `itil` |
| `groups` | glide_list of `sys_user_group` | Groups that see the list |
| `list_attributes` | string | "List of Attributes Applied to List" |
| `user` | reference to `sys_user` | "The user who edited a list" |
| `workspace` | reference to `sys_aw_master_config`, mandatory | Default value is the sys_id of Agent Workspace |
| `active`, `sys_domain`, `sys_domain_path`, `sys_overrides` | | Common fields |

`sys_aw_list_category` has `title` (mandatory), `order` (mandatory), `description`, `workspace` (mandatory, same default) and `active`. [PDI]

The legacy list holds its roles on the list row. The configurable list uses audiences. This is the main difference between the two models. [PDI]

`sys_aw_list_attribute` has `list` and `attribute`. The choices of `attribute` are `omit_count` and `disable_highlighted_values`. [PDI]

`sys_aw_my_list` (label "My Workspace List") has `title`, `table`, `columns`, `condition`, `order` and `active`. It has no parent table. [PDI]

`sys_aw_crud_exclusions` (label "New Button List Exclusion", 29 rows) hides the New button for one table. It has `table` (mandatory), `workspace_settings` and `active`. [PDI]

### 9.8.6 Legacy UI action layout

`sys_aw_form_uiaction_layout` (label "UI Action Layout") and `sys_aw_form_uiaction_group` (label "UI Action Group") have 0 rows on the PDI. [PDI]

| Table | Fields |
|---|---|
| `sys_aw_form_uiaction_layout` | `layout_name` (mandatory), `table` (mandatory), `view`, `workspace`, `fixed_button_number` (choices 0, 1, 2; "Number of always displayed UI Actions (Groups)"), `specificity`, `active` |
| `sys_aw_form_uiaction_group` | `name` (mandatory), `ui_action_layout` (mandatory), `ui_actions` (glide_list of `sys_ui_action`, mandatory), `type` (0 = Menu, 1 = Split Button), `color` (choice `primary`), `order`, `overflow`, `description`, `active` |

### 9.8.7 Migration from Agent Workspace

The SOW Admin Center has a migration utility. It moves "the most common customizations" from the legacy ITSM Agent Workspace: a custom category and module, list actions, the record header, the record ribbon, UI actions, field decorators and related list actions. [VID 3YT1cdGrmP0 0:42]

There is no supported way to convert a legacy landing page to a configurable workspace landing page. The author rebuilds it. [VID 42ZmioVMfzA 6:40]

## 9.9 Workspace global search

### 9.9.1 Three records and two page properties

Search in a workspace uses two configuration records. One page property points at each. [PDI] [DOC]

| Page property | `type` | Target | SOW value |
|---|---|---|---|
| `globalSearchDataConfigId` | `string` | `sys_search_context_config`: the search application | `f1633693c3733010965e070e9140dd13`, name "Service Operations Workspace Search Config" |
| `global_search_configurations` | `json` | Key `globalSearchViewConfigId` = a `sys_aw_global_search_config` row. Key `globalSearchRoute` = the route of the results page. | `{"globalSearchViewConfigId":"e3147e93c3733010965e070e9140dd2e","globalSearchRoute":"search"}` |

The sys_id `e3147e93c3733010965e070e9140dd2e` is the `sys_aw_global_search_config` row "SOW - Search Configuration". [PDI]

The header also needs `chrome_header.privatePage.searchEnabled` = `true` (9.4.3). [PDI]

The results page is the route `search`. In SOW it has the required field `globalSearchViewConfigId` and the optional parameter `searchTerm`. [PDI] The documents name a "Search Results" page template with the properties `globalSearchDataConfigId` and `routeConfigId`. [DOC]

Test B1-16 ticked **Show global search** in the Experience settings of UI Builder 30.1.12. [TEST] A field **Search source** then shows. Its default is "Service Portal Default Search Application". The Save wrote two things:

- `chrome_header.privatePage.searchEnabled` = `true`;
- `globalSearchDataConfigId` = `00731b9d5b231010d9a5ce1a8581c7dd`, the sys_id of that `sys_search_context_config` row. The `type` stays `string`.

Before the tick, `globalSearchDataConfigId` held the text `null`. The first settings Save creates the row with that text. The Save wrote no `global_search_configurations` row.

A portal uses a different key. One portal repository has `global_search_configurations` = `{"globalSearchContextConfigId":"00731b9d5b231010d9a5ce1a8581c7dd"}`. [GH]

On the PDI, 24 `sys_ux_page_property` rows have the name `globalSearchDataConfigId` and 5 have `global_search_configurations`. Many `globalSearchDataConfigId` rows hold the literal string `null` or an empty value. [PDI]

### 9.9.2 `sys_search_context_config`: the search application

This table is the search application. The module name in the navigator is "Search Applications". [VID 3XFU6AkiAMU 1:48]

| Field | Type | What it holds | SOW value |
|---|---|---|---|
| `name` | translated_text, mandatory | Name | Service Operations Workspace Search Config |
| `search_engine` | choice, mandatory, default `ai_search` | The engine. Choices: `ai_search` = AI Search, `zing` = Zing. | `zing` |
| `search_results_limit` | integer, default 10 | Label "Search Results Limit" | 10 |
| `suggestions_to_show_limit` | integer, default 10 | Label "Suggestions Limit" | 10 |
| `search_profile` | reference to `ais_search_profile`, mandatory in the dictionary | The AI Search profile | |
| `view` | reference to `sys_ui_view` | A view | |
| `evam_definition` | reference to `sys_ux_composite_data` | An EVAM definition for result cards | |
| `ts_index_group` | reference to `ts_index_group` | Label "Text Index Group" | |
| `enable_exact_match` | boolean, default `true` | Label "Enable Exact Match" | |
| `spell_check` | boolean | Label "Enable Typo Handling" | |
| `hit_highlighting` | boolean | Label "Enable Hit-Highlighting" | |
| `collapse_attachment` | boolean, default `true` | Label "Show parent for results that are attachments" | |
| `attachment_limit` | integer, default 5 | Label "Attachment Limit" | |
| `genius_results_limit` | integer | Label "Genius Results Limit" | |
| `filter_genius_results_by_search_source` | boolean, default `false` | Label "Filter Genius Results by tab" | |
| `show_tab_counts` | boolean, default `true` | Label "Show counts for facets" | |
| `show_disabled_facets` | boolean, default `false` | Label "Show disabled facets" | |
| `log_signals_server_side` | boolean, default `false` | Label "Log Signals Server Side" | |

All rows of this table come from the dictionary and one record on the PDI. [PDI]

A search application lists its search sources through the table `m2m_search_context_config_search_source`. A search source is a `sys_search_source` row. [PDI]

| Table | Fields |
|---|---|
| `m2m_search_context_config_search_source` | `search_context_config` (reference to `sys_search_context_config`, mandatory), `source` (reference to `sys_search_source`, mandatory), `order` (decimal) |
| `sys_search_source` | `name` (translated_field, mandatory), `source_table` (table_name, mandatory), `condition` (conditions), `roles` (user_roles), `group` (reference to `sys_user_group`), `active` (boolean, default `true`) |

The `order` sets the order of the table sections on the results page. [VID 3XFU6AkiAMU 1:48]

The SOW search application has 9 sources. [PDI]

| `order` | `sys_search_source.name` | `source_table` | `condition` |
|---|---|---|---|
| 100 | Incidents | `incident` | empty |
| 200 | Change Requests | `change_request` | `active=true^EQ` |
| 300 | Change Tasks | `change_task` | `active=true^EQ` |
| 400 | Problems | `problem` | `active=true^EQ` |
| 500 | Problem Tasks | `problem_task` | `active=true^EQ` |
| 600 | Requests | `sc_request` | `active=true^EQ` |
| 700 | Catalog Tasks | `sc_task` | `active=true^EQ` |
| 800 | Users | `sys_user` | `active=true^user_nameISNOTEMPTY^sys_class_name=sys_user^EQ` |
| 900 | Knowledge | `kb_knowledge` | `workflow_state=published^active=true^valid_to>javascript:gs.endOfYesterday()^kb_knowledge_base.active=true` |

Several sources may use one table. [VID 3XFU6AkiAMU 1:48]

The columns of a search result card come from the list view named `text_search` on the table. Without that view, the default view applies. The title is the first string field that is not the number. [VID 3XFU6AkiAMU 6:46]

### 9.9.3 `sys_aw_global_search_config`: the view settings

This Agent Workspace table holds the view settings of search. Its label is "Workspace Global Search Configuration". Its package is "Agent Workspace - Global Search". [PDI]

| Field | Type | What it holds | Default |
|---|---|---|---|
| `name` | string, mandatory | Name | |
| `default` | boolean | Marks a default row | false |
| `recent_items_count` | integer | "Number of recently viewed items to remember per user" | 5 |
| `recent_terms_count` | integer | "Number of recently searched terms to remember per user" | 5 |
| `recent_ttl_in_days` | integer | "Time to keep recently viewed items and searched terms". Choices 7, 14, 30, 90. | 30 |
| `tab_drilldown_items_per_page` | integer | "Number of search results to display per page in global search drilldown view" | 20 |
| `tab_overview_items_per_section` | integer | "Number of search results to display per section in global search overview" | 10 |

The 5 rows on the PDI: [PDI]

| sys_id | `name` | `default` |
|---|---|---|
| `0f8b85d0c7922010099a308dc7c2606a` | Now Experience Search Configuration | true |
| `922b072777633110398eb3c64b5a99af` | Unified Developer Search Configuration | false |
| `97a574ea53c0130084acddeeff7b12a6` | Workspace search settings (global) | true |
| `e3147e93c3733010965e070e9140dd2e` | SOW - Search Configuration | false |
| `fcb22ff12b9622106fdfff32f291bff7` | KC - Search Configuration | false |

The generated workspace in the repository points at `97a574ea53c0130084acddeeff7b12a6`, the global row "Workspace search settings". [GH] [PDI]

### 9.9.4 Behaviour and related settings

- The search box of the Next Experience header defaults to "Search <workspace>". A drop-down switches to Global or to another workspace. Results open inside the workspace. [VID 3XFU6AkiAMU 0:56]
- In test OPS-1 the header search found a record of the game, but it opened the search page of the shell, not the `search` page of the workspace. [TEST] The notes of the game say that this page refuses a user with only the player role. For such users the game has a field of its own. It opens `search/<sys_id of the sys_aw_global_search_config row>/params/search-term/<word>`. The required field `globalSearchViewConfigId` must be in the path. An address `search/ops-floor/<word>`, typed by hand, gave "Page not found". [TEST]
- A result showed "No Title" at first. The title comes from a list view with the name `text_search` on the table. After the game got such a list, the result had its title (test OPS-1). [TEST]
- A click on a result uses the dynamic routes of the workspace. The page property `routeConfigId` names a `sys_ux_dynamic_route_config` row. SOW has a `sys_ux_dynamic_route_mapping` row for `kb_knowledge` with `source_component` = `workspace_global_search`. It sends the click to the route `kb_view`. [PDI]
- The system property `glide.ui.polaris.global_search` turns the header search on or off. [PDI]
- The system property `com.snc.agent_workspace.global_search.typeahead.exact_match_request_criterion_regex` has the value `\d{2}`. Terms that match it get an exact match search. [PDI]
- Workspace Builder has a "Search configuration" setting in General. [DOC]

## 9.10 Landing pages, dashboards and Platform Analytics

### 9.10.1 The landing page

The landing page is the page at the landing path. `sys_ux_app_config.landing_path` holds the path. In all samples it is `home`. [PDI] [SDK]

A landing page is an ordinary route with one or more variants. One user gets one variant only. [VID VEwmfs3HHwI 27:00] Chapter 3 describes how audiences and `sys_ux_screen.order` choose a variant.

To give a team its own landing page, an author duplicates the variant, sets a lower order and adds an audience. [VID Uxr0QaJKoA4 0:00]

### 9.10.2 A dashboard as the landing page

`Workspace()` makes the home page a dashboard page. The screen points at the shipped macroponent "Dashboards" (`163a913b532c0110aab9ddeeff7b1241`, scope `sn_app_analytics_w`). The route has the optional parameters `sysId,edit,tabSysId,filter,element`. [SDK] [PDI]

Test UIBT-55 confirms this page as the home page (2026-11-28, Table API, UI Builder 30.1.12). [TEST] The home page needs no literal. The page "Dashboards" binds `dashboardSysId` to its own prop `sysId`. With no value in `sysId`, it shows a dashboard that is visible to the experience (section 9.10.3). In the test, one `par_dashboard_visibility` row was enough. The URL then changed by itself to `/now/uibm-t50/home/params/sys-id/<par_dashboard sys_id>/edit/false`. So the route parameters `sysId` and `edit` appear in the URL. With two visible dashboards, the home page opened the one that the user viewed last. [TEST]

A literal can pick one dashboard. Write the prop `sysId` in `sys_ux_screen.macroponent_config` of a screen that points at the page "Dashboards". The test did this on a second route, and that route opened the chosen dashboard. [TEST]

```json
"sysId": { "type": "JSON_LITERAL", "value": "<par_dashboard sys_id>" },
"edit": { "type": "JSON_LITERAL", "value": "" }
```

The names `dashboardSysId` and `defaultDashboard` are not props of the page "Dashboards". They are props of the dashboard component on the Service Operations Workspace page, shown below. [PDI]

In UI Builder, the same result comes from a template. The author chooses Create > add a variant to the Home page > Dashboards template > "Use template". The author then selects the dashboard component and sets "Default dashboard". The variant needs the lowest order. [VID UbaWWaRoFz8 44:21] The dashboard that a user selects is stored as a user preference. [VID VEwmfs3HHwI 43:27]

The SOW manager landing page shows how the page binds a dashboard. Its macroponent has a data resource `dashboard_controller` of type `CONTROLLER`. [PDI]

| Input | Value |
|---|---|
| `dashboardSysId` | `{type:"JSON_LITERAL", value:"9d3cf2d553c7ba1056643fa350f7b403"}`, the dashboard "Service Desk Team Dashboard" |
| `experienceId` | `{type:"CONTEXT_BINDING", binding:{address:["appId"], category:"app"}}` |

The Dashboard component on that page has the props `dashboardSysId`, `defaultDashboard`, `defaultDrilldowns`, `drilldownToCoreUI`, `editMode`, `experienceId`, `filterId` and `hideHeader`. [PDI]

SOW also has the page property `tier1DefaultDashboard` = `f671f450477bca5096bc6095d36d43d7`. That sys_id is the `par_dashboard` row "Overview". [PDI]

![Service Operations Workspace home page on the PDI, with a dashboard as the landing page](../images/09-runtime-sow-home.jpg)

### 9.10.3 Which dashboards a workspace can show

A Platform Analytics dashboard is a `par_dashboard` row. A workspace shows only the dashboards that have a visibility row for it. The table `par_dashboard_visibility` holds these rows. [SDK] [VID D_1qP3bbP34 35:04] Test UIBT-55 confirms it. A new dashboard showed in the test workspace after one row with `dashboard` and `experience` = the `sys_ux_page_registry` row of the workspace. [TEST]

| `par_dashboard_visibility` field | Type | What it holds |
|---|---|---|
| `dashboard` | reference to `par_dashboard`, mandatory | The dashboard |
| `experience` | reference to `sys_ux_page_registry` | The workspace |
| `sys_domain`, `sys_domain_path`, `sys_overrides` | domain fields | Domain of the row |

The field types come from the dictionary on the PDI. [PDI]

SOW has 3 `par_dashboard_visibility` rows on the PDI. They are for the dashboards "Service Desk Team Dashboard", "Overview" and "IT Agent Dashboard". [PDI]

In the product, the user opens "Edit dashboard details" and adds the workspace under dashboard visibility. [VID 74_UkoNGIfE 14:50] A dashboard that a user creates in experience X shows in X and in Platform Analytics. [VID D_1qP3bbP34 47:32]

### 9.10.4 Fluent: `Dashboard()`

`Dashboard()` writes a `par_dashboard` row and its child rows. [SDK]

| Fluent part | Table | Main fields |
|---|---|---|
| top level | `par_dashboard` | `name`, `active`, `description`, `certified` |
| `tabs[]` | `par_dashboard_tab` plus one `par_dashboard_canvas` per tab | `name`, `active`, `dashboard`. `order` is the array index. |
| `tabs[].widgets[]` | `par_dashboard_widget` | `component`, `component_props` (JSON), `h`, `w`, `x`, `y`, `name`, `canvas` |
| `topLayout.widgets[]` | One `par_dashboard_canvas` with no tab, plus widgets | Widgets above the tabs |
| `visibilities[]` | `par_dashboard_visibility` | `experience`, `dashboard` |
| `permissions[]` | `par_dashboard_permission` | `user` or `group` or `role`, `can_read`, `can_write`, `can_share`, `owner` |

The link to a workspace is `visibilities`. [SDK]

```typescript
visibilities: [{
  $id: Now.ID['dashboard_visibility'],
  experience: assetWorkspace,
}],
```

When `visibilities` is empty, the build still writes one `par_dashboard_visibility` row. Its `experience` is `08c73d60537101100834ddeeff7b1287`. [SDK] That sys_id is the experience "Platform Analytics" with the path `platform-analytics-workspace`. [PDI]

The dashboard grid is 48 columns wide. [SDK] Chapter 13 covers widgets, component names and `componentProps`.

**Component names in `Dashboard()` (test UIBT-153).** A widget names its component in `component`. The SDK accepts a short name or a sys_id. Test UIBT-153 built and installed a dashboard with SDK 4.14.3 on dev435256 and opened it as the workspace home. [TEST]

| What the source holds | What the install writes to `par_dashboard_widget.component` | What the dashboard shows |
|---|---|---|
| `'list-simple'` | `list-simple`, as written. The name is not in the map of the SDK. | "Unknown error occurred" |
| `'2b1c080881e05dc63b917044290b233f'` (the macroponent "List - Simple") | The same sys_id | A list of 10 incidents, with the title from `listTitle` |
| `'indicator-scorecard'` | A wrong id. The map value of the SDK has 33 characters, with one extra `A`. The instance cuts it to 32 characters. No such macroponent exists. | "Unknown error occurred" |
| `'9d31ba4d773ce32ef350d4555b673f6e'` (the macroponent "Indicator scorecard") | The same sys_id | A scorecard with its value and trend line |

- So write the sys_id for these two components, not the name. [TEST]
- A name that is not in the map passes through as written. A 32-character hex value passes through too. [TEST]
- The install adds no default key to `par_dashboard_widget.component_props`. [TEST]
- `transform` drops the editor keys of a widget row. The next install then removes them from the row. [TEST]
- The name `filter` was not tested. [UNSURE]
- Chapter 13, sections 13.7.3 and 13.20, have the detail.

Test UIBT-55 wrote the same six kinds of row through the Table API, with no `Dashboard()` call. [TEST] The rows were one `par_dashboard`, one `par_dashboard_tab`, one `par_dashboard_canvas`, two `par_dashboard_widget`, one `par_dashboard_visibility` and one `par_dashboard_permission`. The dashboard rendered with a heading and a donut chart. These points add to the table above. [TEST]

- `par_dashboard_canvas.layout` can stay empty. The test sent only `dashboard` and `dashboard_tab`. Stock canvas rows hold a JSON copy of their widgets in `layout`. The field stayed empty after the page views, and the dashboard rendered.
- A widget needs `canvas`, `x`, `y`, `w`, `h`, `component` and `component_props`. `par_dashboard_widget.stored_component` and `par_dashboard_widget.required_translations` can stay empty. Stock widgets fill both.
- The instance filled `par_dashboard.grid` = `48` and `par_dashboard.ready_to_migrate` = `Not Applicable`.
- The permission row had `user`, `owner`, `can_read`, `can_write` and `can_share`. The instance set its `sys_name` to the dashboard sys_id.
- A page view updated the user preference `com.snc.par.dashboards.ui.preferences`. It lists the dashboards that the user viewed last.

Test UIBT-107 imported copies of the six kinds of `par_dashboard*` row as update set XML. The preview showed 0 problems, and the dashboard shows. [TEST] Only `admin` viewed the dashboard in that test. Test UIBT-200 opened it as a user with `canvas_user`. [TEST] That user got "You do not have permission to access this dashboard at the moment". The imported dashboard has no share for other users. So write `par_dashboard_permission` rows for the users who must see it.

### 9.10.5 Analytics Center pages

A workspace can host the Platform Analytics pages. An author adds the template pages and a side navigation item. One video adds the item with the route Analytics Center, the icon "Analytics Center Outline" and the label "Analytics Center". [VID gsV8oXPJ79U 6:49] The links between these pages navigate by route name, for example `all-dashboards`. So the URL paths must match what the components expect. [VID fWcUhdM3sTk 2:30]

The generated workspace in the repository has a side navigation item with the `id` `analytics-center`, the icon `analytics-center-outline` and the route `analytics-center`. [GH]

Dashboard drill-down expects a page at the path `simple-list` with the required parameter `table` and the optional parameter `query`. [VID D_1qP3bbP34 36:37] The stored route type in SOW and in the Fluent build is `simplelist`. [PDI] [SDK] The sources differ in spelling. Check the route type on the target instance.

A technical dashboard opens in UI Builder. The user creates it in Platform Analytics with the technical editor and then chooses "Edit in UI Builder". [VID rK7JuNJrLEw 4:02]

The system property `next_experience.dashboard.tab.timeout` has the value 20. Its description gives the number of minutes after which a dashboard tab refreshes when the user switches to it. [PDI]

### 9.10.6 The SOW landing page

The SOW home route has 5 variants. [PDI]

| `sys_ux_screen.order` | `active` | Screen name | Scope |
|---|---|---|---|
| 50 | true | Service desk manager landing page SNC | `sn_sow_itsm_common` |
| 100 | false | Service desk landing page SNC | `sn_sow_inc` |
| 200 | false | Tier2/3 specialist landing page SNC | `sn_sow_itsm_common` |
| 1000 | true | Service desk landing page PAR SNC | `sn_sow_itsm_common` |
| 2000 | true | Tier2/3 specialist landing page PAR SNC | `sn_sow_itsm_common` |

Each variant has audiences through `sys_ux_applicability_m2m_screen`. The manager variant uses the audience "Service desk managers" with `role_names` = `sn_sow_itsm_common.sn_service_desk_manager`. [PDI]

The landing pages hold viewports for nested routes. Under "Service desk landing page PAR SNC", the routes `announcement`, `quick-link` and `upcoming-task` render in the elements `viewport_xio`, `viewport_dbh` and `viewport_usi`. [PDI]

Page properties that affect the SOW landing page: `hideListOnLandingPage` = `true`, `tier1DefaultDashboard`, and `announcementsConfig`. [PDI]

ServiceNow describes the SOW landing page as "more data driven than UIB driven". [VID jFENqplU9bE 7:02] Older versions drive the cards with EVAM records and a client script include. [VID eF0aM1i9uEY 0:40] A later statement says the admin center configures the visualizations without scripts. [VID 9w7dS7y7W0w 31:07] The two sources describe different versions.

### 9.10.7 Banner announcements

A banner announcement is a message bar at the top of an experience. Three tables store it. None of them extends `sys_metadata`. So the rows have no `sys_scope`, and an update set does not capture them as application files. All three have domain fields. [PDI]

`sys_ux_banner_announcement` (label "Banner Announcement"): [PDI]

| Field | Type | What it holds |
|---|---|---|
| `heading` | translated_field, mandatory | The heading |
| `summary` | translated_field | The text |
| `start` | glide_date_time, mandatory | Start time |
| `end` | glide_date_time | End time |
| `color` | choice, default `info` | `info`, `critical`, `high`, `warning`, `moderate`, `positive`, `low` |
| `content_position` | choice, default `start` | `start`, `center`, `end` |
| `show_for` | choice, default `logged_in_users` | `logged_in_users`, `specified_users`, `logged_in_users_and_anonymous` |
| `roles` | glide_list of `sys_user_role` | Used with `specified_users` |
| `group` | glide_list of `sys_user_group` | Used with `specified_users` |
| `non_dismissible` | boolean, default `false` | The user cannot close the banner |
| `non_stackable` | boolean, default `false` | Label "Non-stackable" |
| `add_link` | boolean, default `false` | Adds a link |
| `link_label` | translated_field | The link text |
| `link_url` | url | The link target |
| `link_click_behavior` | choice, default `same` | `same` or `new` window |
| `icon` | reference to `st_sys_design_system_icon` | An icon |
| `icon_tooltip` | translated_field | The icon tooltip |

`sys_ux_banner_announcement_config` (label "Banner Announcement Config") has `name` (mandatory), `description` and `active`. The PDI has one row, "Unified Navigation". Its description says its announcements show in any experience that uses the Unified Navigation App Shell. [PDI]

`sys_ux_m2m_banner_announcement` (label "Banner Announcement Mapping") has `announcement` (mandatory), `announcement_config` (mandatory) and `order`. [PDI]

SOW reads banners through the page property `announcementsConfig`. The value is JSON. Its top-level keys are table names: `sys_ux_banner_announcement`, `incident` and `cmdb_ci_outage`. Each key has `transforms` with a `query` and `propValues`, such as `"highlightedHeaderBkgColor"`. [PDI]

Two system properties apply. `glide.ux.banner_announcement.realtime` = `true` turns on real-time updates. `glide.ux.banner_announcement.metrics` = `false` controls performance logging to syslog. [PDI]

The notes do not show how the Next Experience frame finds the "Unified Navigation" configuration row. [UNSURE]

### 9.10.8 Older dashboard tables: `pa_dashboards`

Platform Analytics dashboards use the `par_dashboard` tables (9.10.3). An older dashboard model also exists. Its tables start with `pa_`. They belong to Performance Analytics and to responsive dashboards. [PDI]

| Table | Label | Parent table | Package | Fields from the dictionary |
|---|---|---|---|---|
| `pa_dashboards` | Dashboard | `analytics_dashboard` | Performance Analytics | not read |
| `pa_tabs` | Tab | `sys_metadata` | Performance Analytics | not read |
| `pa_m2m_dashboard_tabs` | Dashboard Tab | `sys_metadata` | Performance Analytics | `dashboard` (reference to `pa_dashboards`), `tab` (reference to `pa_tabs`), `homepage` (reference to `sys_portal_page`), `home` (boolean), `order` (integer) |
| `pa_dashboards_permissions` | Dashboard Permissions | `sys_metadata` | Responsive Dashboards | `dashboard` (reference to `pa_dashboards`), `user`, `group`, `role`, `identity` (string), `type` (integer), `read`, `write`, `delete` (booleans) |

These rows can ship next to a UI Builder app. One exported workspace app holds 1 `pa_dashboards` row, 1 `pa_tabs` row and 1 `pa_m2m_dashboard_tabs` row. The same app holds 2 `par_dashboard` rows with their child rows. [GH] So a complete export of a workspace app can hold both dashboard models.

The Dashboard component on the SOW landing page takes a `par_dashboard` sys_id (9.10.2). [PDI] The notes show no workspace page that reads a `pa_dashboards` row. One Share utility converts an old dashboard. It adds a UI action on `pa_dashboards` and a script include named `parBoardConvertUtils`. It then opens `/now/platform-analytics-workspace/dashboards/params/edit/false/sys-id/<id>`. [SHARE] A second Share app ships `sys_scope_privilege` rows that let it read all four `pa_` tables. [SHARE]

Read-only case UIBT-148 read the field lists from `sys_dictionary`. [PDI]

| Table | Extends | Fields |
|---|---|---|
| `analytics_dashboard` | `sys_metadata` | `name` (translated_field, mandatory), `description`, `active`, `certified`, `base_dashboard` (reference to `analytics_dashboard`), `ready_to_migrate`, `sys_domain`, `sys_domain_path`, `sys_overrides` |
| `pa_dashboards` (23 own fields) | `analytics_dashboard` | `owner` (reference to `sys_user`, mandatory), `group` (reference to `pa_dashboards_group`), `order`, `color`, `no_tabs`, `experience_dashboard` (reference to `par_dashboard`), `breakdown_source`, `is_breakdown`, `managed_breakdown`, `managed_publisher`, `disable_multiple_element`, `no_bulk_migration`, `should_migrate_permissions`, `notification_text`, `notification_link_label`, `notification_link_url`, `visible_to`, `role_override`, `roles`, `restrict_to_roles`, `users`, `groups`, `sys_id` |
| `pa_tabs` (7 fields) | `sys_metadata` | `name` (translated_field, mandatory), `page` (reference to `sys_portal_page`, mandatory), `canvas_page` (reference to `sys_grid_canvas`), `sys_domain`, `sys_domain_path`, `sys_overrides`, `sys_id` |

All rows are [PDI]. `pa_dashboards` gets 10 more fields from `analytics_dashboard`. `pa_tabs` has 24 rows. A read of `pa_dashboards` gave 0 rows and no error. [PDI]

### 9.10.9 A dashboard that a user saved as a route

One GitLab export shows a different kind of route. The app has two experiences on the Workspace App Shell. Among its routes is this row. [GH]

| `sys_ux_app_route` field | Value |
|---|---|
| `name` | INCATech Help Desk |
| `route_type` | `cl39iuq7k0024396zn5k49gm7`, a generated id |
| `app_config` | empty |
| `parent_macroponent` | `3119f143532510102b54ddeeff7b126e`, name "Dashboard viewport" |
| `parent_macroponent_composition_element_id` | `PGx19X02X1991xXimVEbm9pPYokBTAyq5` |
| `screen_type` | `743b30892feb45107cd2d0e62799b654`, name "INCATech Help Desk" |

Two `sys_ux_route_permission` rows point at this route. [GH]

| `sys_ux_route_permission` field | Row 1 | Row 2 |
|---|---|---|
| `route` | The route above | The route above |
| `type` | `write` | `read` |
| `users` | One user sys_id | empty |
| `groups` | empty | empty |
| `roles` | empty | empty |
| `active` | `true` | `true` |

The label of `sys_ux_route_permission` is "UX Dashboard Route Permission". [PDI] So the reading is this. A user made a dashboard in the workspace. The platform saved it as a route under the macroponent "Dashboard viewport". The `sys_ux_route_permission` rows are its share list. The owner has the `write` row. This reading came from the names and the label. Test UIBT-207 confirms the share list part. [TEST] On a normal page route such rows have no effect at all, empty or filled (test UIBT-142). [TEST] Test UIBT-207 wrote six routes under "Dashboard viewport" and read them as three users through the Table API. The rows are the share list for the route record. They are read through `UxFrameworkScriptables.evaluateRoutePermission`. They do not decide page access.

| Case for a route under "Dashboard viewport" | Who can read the route row | Who can write it |
|---|---|---|
| No permission row | the test users | none of the test users |
| A `read` row with a user or a role | only that user or role | nobody in the test |
| A `write` row with a user | only that user | that user |
| A `read` row with all fields empty | nobody | nobody |

So the empty `read` row of the export means nobody but the user of the `write` row. [TEST] The test users all had `canvas_user`. No page was rendered through the "Dashboard viewport" component. [UNSURE] Chapter 3, section 3.10, lists the fields of `sys_ux_route_permission`.

Test UIBS-21 tried to make such a route by clicks and could not. [TEST] On dev435256 no `sys_ux_app_route` has the parent "Dashboard viewport", no macroponent uses that component, and the toolbox does not show it. So the route form belongs to an older dashboard component. A dashboard that a user makes today writes other rows (section 9.10.11).

A transpiler must expect two things in an export. A route can have an empty `app_config`. A `route_type` can be a generated id and not a readable name.

### 9.10.10 A UI Page inside a workspace (test UIBT-154)

A workspace can show a classic UI Page in a frame. Test UIBT-154 proved one way on dev435256 with SDK 4.14.3 and UI Builder 30.1.12. [TEST] The test has the status PARTIAL, because the React part of the recipe was not built. The frame part passed.

| Part | Record | Values in the test |
|---|---|---|
| The UI Page | Written by `UiPage()`. Its address is `/<scope>_<name>.do`. | `/x_906694_uibm_tg_t154.do` |
| A page of the workspace | `sys_ux_app_route`, `sys_ux_screen` and `sys_ux_macroponent`, written as `Record()` rows | Route type `uibm-uipage` |
| The frame component | One composition node with the component `sn-canvas-iframe` (`f0df29af8cbd7a633f5989a7d00bf192`) | `src` = the UI Page address, `headerLabel`, `disableSandbox` = true |
| The size | The layout item style of the node | `{"height":"600px","width":"100%"}` |
| The toolbar item | One more entry in the page property `chrome_toolbar` | `id`, `label`, `icon`, `routeInfo.route` = `uibm-uipage`, `group` = `top`, `order` = 300 |

- The side bar showed a third icon. A click opened a tab at `/x/906694/uibm-t132/uibm-uipage`. The UI Page showed inside the frame, with the header label above it. [TEST]
- Inside the frame, the page ran as a framed page and had a session token (`g_ck`). [TEST]
- The test set `chrome_toolbar` through a full `defaultRecordOverrides` entry of `Workspace()`. A partial entry empties the other fields (chapter 13, section 13.4.11). [TEST]
- The install dropped `engine: 21` of the UI Page with no message. [TEST]
- Not tested: a UI Page as the landing page, a user without `admin`, and the React component library. [UNSURE]
- Chapter 13, sections 13.12.9 and 13.14.3, have the detail.

### 9.10.11 What a user-made dashboard writes today (tests UIBS-21 and UIBS-28)

Sweep T2 made two dashboards at run time on a page from the template Dashboards, as `admin`, on UI Builder 30.1.12. [TEST] The dialog "New dashboard" offers **In-line editor** or **Technical editor**, a Name and a Description.

| Click | Rows written |
|---|---|
| Create new dashboard > In-line editor | `par_dashboard` (`grid` 48, `active` true, `certified` false); `par_dashboard_tab` (`order` 0); 2 `par_dashboard_canvas` (one with `dashboard_tab`, one without; `layout` `[]`); `par_dashboard_permission` for the owner (`user`, `owner`, `can_read`, `can_write`, `can_share` all true); `par_dashboard_visibility` (`experience` = the experience the user was in); `par_dashboard_user_metadata` |
| More actions > Share > a role > Add as viewer | one more `par_dashboard_permission` (`role` set, `can_read` true, `can_write` false, `can_share` false, `owner` false) |
| Create new > Technical editor | `par_dashboard`, plus a page: `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_ux_macroponent`, `sys_uib_screen_test_values`; `par_dashboard_permission`, `par_dashboard_visibility`, `par_dashboard_user_metadata`. No `par_dashboard_tab` and no `par_dashboard_canvas`. |

An in-line dashboard writes `par_dashboard*` rows only. It writes no `sys_ux_app_route`, no `sys_ux_route_permission`, no screen and no macroponent.

**The Technical editor makes a page in another experience.** [TEST] The four page rows do not go to the experience of the user. They go to the experience "Advanced Dashboards" (path `advanced_dashboards`). The `par_dashboard` row links them through its reference fields: `experience` and `sys_ux_app_config` for the experience, and `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and `sys_ux_macroponent` for the four new rows.

| Row | Values |
|---|---|
| `sys_ux_app_route` | `name` = the dashboard name; `route_type` = the name in lower case with underscores, a hyphen and a number (`uibm_t28_tech_dash-1726111140`); `app_config` = the Advanced Dashboards configuration; `parent_macroponent` = `47bcb58553030110aab9ddeeff7b12c2` ("UXR Base Experience Shell - Advanced") |
| `sys_ux_screen` | name "<dashboard name> default", `macroponent_config` `{}` |
| `sys_ux_macroponent` | `category` `page`; `extends` = `2395ddb853772110784cddeeff7b1251` ("Technical dashboard template"); `dispatched_events` = `9965b79853030110aab9ddeeff7b1240` (`ADVANCED_DASHBOARD#REDIRECT`); empty `composition` |

The page then shows a button **Edit in UI Builder**. It was not clicked. So a user with the right to make a technical dashboard writes application files into a shared experience. A transpiler that reads an instance must expect such pages there.

Not done: convert a dashboard to a page (the menus of an empty in-line dashboard have no such entry), the dashboard migration, and the templates "Analytics center", "KPI Details" and "Dashboard library".

## 9.11 The Workspaces menu

The Next Experience header has a Workspaces menu. An experience shows there when a `sys_ux_registry_m2m_category` row links it to the category "Workspace". [PDI] [DOC]

![The Workspaces menu in the Next Experience header. It has nine entries, among them Service Operations Workspace and two UIBM test workspaces.](../images/req-ch09-06.jpg)

`sys_ux_registry_m2m_category` (label "UX Application Category M2M", package "UX Framework"): [PDI]

| Field | Type | What it holds | Example |
|---|---|---|---|
| `page_registry` | reference to `sys_ux_page_registry` | Label "UX Application". The experience. | Service Operations Workspace |
| `experience_category` | reference to `sys_ux_experience_category` | The category | `afb4e3e173322010f0ca1e666bf6a726` (Workspace) |
| `order` | decimal | Position in the menu | empty on the SOW row |

`sys_ux_experience_category` has two rows, "Workspace" and "Portal". Both are in the Global scope. No experience on the PDI uses "Portal". [PDI]

Seven shipped experiences on the PDI have the Workspace category: Knowledge Center, Service Operations Workspace, Process Mining Workspace, Asset Workspace, ITOM Infra Services Workspace, CMDB Workspace and Request App Workspace. Their `order` is empty. [PDI] The two test workspaces from `Workspace()` also have a row, with `order` = 1000. [TEST]

The steps in the product: open Now Experience Framework > Experiences, open the experience, and open the related list UX Application Category M2Ms. Choose New and set Experience Category to Workspace. [DOC]

Sorting: create the system property `glide.ui.next_experience.workspace_sorting` with the value `Order`. Then set Order on the rows at `sys_ux_registry_m2m_category_list.do`. The lowest number shows first. [DOC]

`Workspace()` writes this row with `order` = 1000 by default. [SDK] UI Builder does not write it. The author adds it by hand. [TEST] [VID O9wzfnGujvY 19:53] The new entry always shows in a new session. In a running session, a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. [TEST] [UNSURE] Test UIBT-11 saw a stale menu for hours (below). Test UIBT-143 saw the new entry after one page reload. One video says that the entry can take some time or a refresh to show. [VID Y8gfGxmj-zM 10:34]

Test UIBT-11 wrote this row by Table API for a hand-made experience. [TEST] The row had `experience_category` = `afb4e3e173322010f0ca1e666bf6a726` and `order` = `500`. The instance stored it as sent. The Workspaces menu did not list the experience. We reloaded the page 20 and 45 minutes after the insert. The first run did not try a new login.

A recheck on 2026-11-28 ruled the row shape out. [TEST] The row has the same fields as the rows of the two Fluent test workspaces. Only `order` and the scope differ. The menu of the running `admin` session was stale. It still showed the old list 6 hours after the insert. It also lacked "UIBM T50 Workspace" and "UIBM T82 Workspace", which got their rows on the same evening. Fluent `Workspace()` made the row of "UIBM T82 Workspace". So the row shape is not the cause. A new session shows the entry. The impersonated user `uibm.roletest` saw "UIBM T04 One Variant", "UIBM T50 Workspace" and "UIBM T82 Workspace" in the menu. No row was changed. So one `sys_ux_registry_m2m_category` row is enough, and the user sees the entry in a new session. Back as `admin`, the menu was still the old list.

Test UIBT-143 saw the opposite on 2026-11-28 at about 17:00 Denver time. [TEST] It inserted a row for "UIBM T137 Workspace". About 15 seconds later, one reload of a `/now/` page in the same `admin` session listed the workspace. A second row, for "UIBM T141 Workspace B", showed after the next reload. The menu then also listed "UIBM T04 One Variant", "UIBM T50 Workspace" and "UIBM T82 Workspace", which the earlier check saw missing. No cache flush and no new login was needed. Test PV110-T7 (2026-12-24) saw it again: about 6 minutes after the commit the menu did not list the new workspaces, and after later page loads it did, with no new login. [TEST]

So a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. [UNSURE] Possible causes are a newer `admin` session, or a cache reset by the upgrade tests of the same afternoon. Neither was checked. A writer should tell the user: reload the page first, and log in again when the entry is still missing.

**A full browser storage can keep the old menu.** [TEST] In round 2 of tests PV110-T7 and PV110-T8 the new workspaces were not in the menu in three tries, also after reloads. The server gave the right menu: the answer of `/api/now/ui/polaris/menu` listed each new workspace. The `localStorage` of the test browser was full (chapter 16, section 16.11.6). So the shell most likely could not store the new menu and showed an old copy. [UNSURE] A new login was not tried, and the storage was not cleared. To see what the server gives, read `/api/now/ui/polaris/menu` in the signed-in browser.

The menu also filters by route access. [TEST] `uibm.roletest` did not see Asset Workspace, CMDB Workspace, Request App Workspace and Service Operations Workspace. `admin` sees them. A cache flush as a way to refresh a running session is not tested. Test UIBT-143 did not run `cache.do`, because its menu was already fresh. [UNSURE]

Other facts:

- A mark next to the workspace name in the menu shows unsaved changes. [VID w-TPY5-C0uw 41:00]
- SOW does not show in the menu until an admin installs its store application. [VID PkMGTBdAsSo 11:16]
- The system property `promin.workspace.hide_from_navigation` hides the Process Mining Workspace from the menu. [PDI]
- The system property `sn_cmdb_ws.cmdb_workspace.disabled` exists with the value `false`. It has no description. [PDI]

## 9.12 Worked example: Service Operations Workspace

This section puts the SOW records in one place. All values come from the PDI. [PDI]

### 9.12.1 Identity

| Record | Value |
|---|---|
| `sys_ux_page_registry` | sys_id `aa881cad73c4301045216238edf6a716`, `path` = `sow`, scope `sn_sow` ("Service Operations Workspace Core") |
| `sys_ux_app_config` | sys_id `4d69d0ed73c4301045216238edf6a7ea`, `landing_path` = `home`, `icon` = `workflow_outline` |
| `sys_ux_registry_m2m_category` | sys_id `433802f053213010ad3cddeeff7b12c0`, category Workspace |
| URL | `/now/sow/home` |

### 9.12.2 The 32 page properties, by purpose

| Purpose | `sys_ux_page_property.name` | Value |
|---|---|---|
| Shell | `chrome_header`, `chrome_toolbar`, `chrome_tab`, `chrome_main`, `chrome_preferences`, `chrome_notification_uiRoute` | See 9.4 |
| Routing | `featureRoutes` | See 9.4.7 |
| Routing | `routeConfigId` | `fd55321c535130108e4dddeeff7b1220`, the `sys_ux_dynamic_route_config` row "SOW Route Config" with 32 mappings |
| Routing | `routeParentTables` | `task,kb_knowledge` |
| Routing | `customRedirectionTables` | `on_call_escalation,cmn_rota` |
| Lists | `listConfigId` | `48c6565ec3013010965e070e9140dd39` (Default - SOW) |
| Lists | `fuzzyCount` | `{"default":-1}` |
| Lists | `hideListOnLandingPage` | `true` |
| Actions | `actionConfigId` | `f03cde97534130108b91ddeeff7b12f5` (SOW Actions) |
| Form | `view` | `sow` |
| Form | `viewRuleConfigId` | `31b5b61c535130108e4dddeeff7b12bf` |
| Form | `headerConfigId` | `62167e1c535130108e4dddeeff7b12d6` |
| Form | `ribbonConfigId` | `36177a5c535130108e4dddeeff7b1296` |
| Form | `highlightedValueConfigId` | `8db6365c535130108e4dddeeff7b1296` |
| Form | `hasFormPrefetchEnabled` | `true` |
| Form | `ref_search_on_click` | `false` |
| Form | `hasRecommendationActionsEnabled` | `false` (scope `sn_sow_record`) |
| Form | `hideContextualSidebar` | See 9.6.10 |
| Form | `activityStreamProps`, `enableExpandableActivityStreamTiles` | See 9.6.11 |
| Search | `globalSearchDataConfigId` | `f1633693c3733010965e070e9140dd13` |
| Search | `global_search_configurations` | See 9.9.1 |
| Landing | `tier1DefaultDashboard` | `f671f450477bca5096bc6095d36d43d7` (Overview) |
| Landing | `announcementsConfig` | See 9.10.7 |
| Alerts | `alert_auto_dismiss_config`, `auto_expand_now_alert_message` | See 9.4.7 |
| Other | `oneExtendConfig` | `sow` |

All 32 rows are in scope `sn_sow` except `hasRecommendationActionsEnabled`. None has `sys_ux_page_property.route` set. [PDI]

### 9.12.3 The list menu "Default - SOW"

All lists use `view` = Service Operations Workspace.

| Category (scope, `order`) | Lists (`table`, condition) | Audiences (`role_names`) |
|---|---|---|
| Interactions (`sn_sow_interaction`, 50) | Assigned to you, Active, All (`interaction`) | SOW - Interaction - Agent Audience (`interaction_agent`) |
| Requests (`sn_sow_req`, 100) | Open requests (`sc_request`, `sys_class_name=sc_request^active=true`), Open items (`sc_req_item`, `active=true`) | SOW - Request - ITIL (`itil`), SOW - Request - Request Read (`sn_request_read`) |
| Catalog tasks (`sn_sow_req`, 150) | Assigned to you, Assigned to your groups (`sc_task`) | The same two |
| Incidents (`sn_sow_inc`, 2000) | Assigned to you (`active=true^assigned_to=javascript:getMyAssignments()`), Unassigned (`active=true^assigned_toISEMPTY`), Open (`active=true`), Resolved (`state=6`), All (no condition) | SOW ITIL Audience (`itil`), SOW Incident Read Audience (`sn_incident_read`) |
| Tasks (`sn_sow_itsm_common`, 5000) | Assigned to you, Assigned to your group (`task`) | SOW ITIL Audience, SOW Incident Read Audience |
| Approvals (`sn_sow`, 5050) | My approvals (`sysapproval_approver`) | SOW ITIL Audience, SOW Change Read Audience (`sn_change_read`), SOW Request Read Audience (`sn_request_read`) |
| CMDB (`sn_sow`, 5500) | Applications, Cloud, Databases, Devices, Infrastructure gear, Others (`cmdb_ci` with class filters), PC (`cmdb_ci_computer`), Servers (`cmdb_ci_server`), Services (`cmdb_ci_service`) | SOW CMDB Read Audience (`cmdb_read`) |
| Knowledge (`sn_sow`, 6000) | Your unpublished articles, Your published articles, All articles (`kb_knowledge`), Your feedback tasks, Your tasks - flagged (`kb_feedback_task`) | SOW Knowledge Audience (`knowledge`) |

The configuration row is in scope `sn_sow`. Its categories come from five scopes. A plugin adds a category by adding rows that point at the configuration. [PDI]

### 9.12.4 The record page

The route `record` has the screen collection "Record" with 4 variants.

| `order` | Screen | Macroponent | `screen_condition` |
|---|---|---|---|
| 50 | Catalog Item Page SNC | Catalog Item Page | `__script_data__.record.variantToLoad=CatalogItemPageSNC` |
| 90 | SRP Record | SRP Record (`c5d9c00443fa2110f20fff53e9b8f2d0`, scope `sn_sow_record`) | none |
| 200 | Draft Email Page SNC | Compose Email | `table=sys_email_draft` |
| 300 | Preview Email Page SNC | Preview Email | `table=sys_email` |

The value `__script_data__.record.variantToLoad` comes from a `sys_ux_screen_type_condition_script` row named "Scripted routed conditions for SOW Record". [PDI]

```js
(function scriptedRouteConditionFunction(params) {
    return new sn_sow_record.SOWRecordTabUtil().getPageVariantForRecordTable(params);
})(inputProperties);
```

The "SRP Record" screen sets two extra keys in `sys_ux_screen.macroponent_config`: `__hasChatOnPage` and `__hasUtilityPanel`, both `true`. [PDI]

The route `record` has linked routes in `sys_ux_dependent_route`: Knowledge View, Recommended Actions ITSM Expanded Search, Map, Simple List, SOW Password Reset Main SNC and Impacted locations. [PDI]

For an incident, the form uses the view `sow`. A new incident uses the view `sow_new_record` through a view rule. The header shows `short_description` with priority, state, business_service, cmdb_ci and opened_at. The related lists are the 17 entries in 9.6.5. The ribbon is off. [PDI]

### 9.12.5 What makes SOW different

- The SOW build differs from other workspaces. Each product team builds its own workspace. [VID rYC-uvFaa_8 9:09] [VID m8g-rq7ycQs 6:26]
- ServiceNow wants most SOW configuration done in the SOW Admin Center. [VID m8g-rq7ycQs 23:21] The Admin Center mostly links out to platform records. [VID KnnESkgOeac 20:29]
- The Admin Center is itself a workspace for admins. It has the tabs Overview, Configurations and Learning. [VID WLZoI1XLHSs 1:55]
- An `itil` user lands on SOW. An admin does not. [VID JHm-BDJECC0 16:05]
- The contextual side panel items ship in the scope of each record type. ServiceNow advises against removing them in UI Builder. [VID VEwmfs3HHwI 20:06]
- Workspace Builder cannot edit SOW. UI Builder can. [VID rYC-uvFaa_8 10:26]

## 9.13 Related system properties

The values come from the PDI unless the row says otherwise. [PDI]

### 9.13.1 Workspace behaviour

| `sys_properties.name` | Value | Scope | Description |
|---|---|---|---|
| `sn_agent_workspace.default_view_editable_tables` | `cmdb_ci*,...` | global | Tables that are editable when rendered with the Default view |
| `sn_agent_workspace.max_tabs` | 10 | `sn_agent_workspace` | "Safeguard for the max number of tabs open in Agent Workspace" |
| `sn_agent_workspace.max_active_tabs` | 8 | `sn_agent_workspace` | Number of active tabs kept in memory |
| `sn_agent_workspace.max_tabs_ie` | 5 | `sn_agent_workspace` | The same limit for Internet Explorer |
| `sn_agent_workspace.total_sub_tabs` | 30 | `sn_agent_workspace` | "Safeguard for the max number of total sub tabs open in Agent Workspace" |
| `sn_agent_workspace.total_sub_tabs_ie` | 15 | `sn_agent_workspace` | The same limit for Internet Explorer |
| `sn_agent_workspace.email_client.version` | 2 | global | "Determines which version of the Email Client is used in Workspace" |
| `sn_agent_workspace.interaction_queues.enabled` | true | `sn_agent_workspace` | "Expose Interaction Queues in Service Workspace" |
| `glide.uxf.ux_controller.override.mapping` | JSON | `sn_record_page` | Override mapping for the Record controller |
| `glide.uxf.lib.sn_workspace_kbs_suggestions` | on | global | Keyboard shortcut error messages and suggestions |
| `sn_workspace_core.glide.uxf.upgrade_r_to_s_form_load_inner_components` | false | `sn_workspace_core` | No description |
| `glide.uxf.framebuster_enabled_paths` | `/now/nav/ui,/now/demo/baseaw,/now/app-manager` | global | "Enable frame buster by adding the workspace base paths as comma separated." |
| `glide.uxbuilder.tracking.enabled` | true | global | Web analytics for "Ux Builder based apps (agent workspace)" |
| `glide.ux.user_criteria_enabled` | false | global | "Enable use of User Criteria records instead of Roles fields for UX Framework variants." |
| `glide.next_experience.user_selected_landing_page_enabled` | true | global | No description |
| `sn_uib_collab.max_chats_in_collaboration_tab` | 500 | `sn_uib_collab` | Maximum chats in the collaboration tab "in Configurable Workspace" |
| `sn_uib_collab.enable_requester_in_sidebar_discussion` | true | `sn_uib_collab` | Sidebar for requesters |
| `sn_uib_collab.user_presence_refresh_duration` | 180 | `sn_uib_collab` | Refresh time for user presence, in seconds |

The tab limits in `sn_agent_workspace.max_tabs` and `sn_agent_workspace.total_sub_tabs` have the same numbers as `maxMainTabLimit` and `maxTotalSubTabLimit` in `chrome_tab`. The property descriptions name Agent Workspace. The notes do not show whether a configurable workspace reads the properties. [UNSURE]

### 9.13.2 Lists

| `sys_properties.name` | Value | Description |
|---|---|---|
| `glide.lists.live_list_enabled` | false | Allows live list updates [PDI] [DOC] |
| `glide.ui.sys_ux_my_list.auto_deletion_threshold_days` | 5 | Days after which shared lists are deleted (scope `sn_now_list_common`) |
| `glide.ui.polaris.list_style.enable_highlighted_value_style` | true | Highlighted value style on list cells. It applies to classic lists inside the Next Experience frame. |

### 9.13.3 Search, menu and banners

| `sys_properties.name` | Value | Description |
|---|---|---|
| `glide.ui.polaris.experience` | true | "Enables Unified Navigation experience on platform" |
| `glide.ui.polaris.menus` | true | "Toggle the Unified Navigation menus in the header." |
| `glide.ui.polaris.global_search` | true | "Toggle the Unified Navigation search functionality in the header." |
| `glide.ui.polaris.ais_ready` | false | Switches the search input to AI Search when indexing is complete |
| `com.snc.agent_workspace.global_search.typeahead.exact_match_request_criterion_regex` | `\d{2}` | Terms that match get an exact match search |
| `glide.ui.next_experience.workspace_sorting` | not on the PDI | Set to `Order` to sort the Workspaces menu [DOC] |
| `promin.workspace.hide_from_navigation` | false | Hides the Process Mining Workspace |
| `sn_cmdb_ws.cmdb_workspace.disabled` | false | No description |
| `glide.ux.banner_announcement.realtime` | true | Real-time updates of banner announcements |
| `glide.ux.banner_announcement.metrics` | false | Performance logging for the banner announcement API |
| `next_experience.dashboard.tab.timeout` | 20 | Minutes before a dashboard tab refreshes |
| `glide.ui.polaris.history.recording` | ALL | How history is recorded for experiences |

No system property on the PDI has a name that contains "declarative". [PDI]

One video names four controls for the SOW landing page. The first is a home page destination rule. The second is a property for a landing page that the user selects. The third is `glide.login.home`. The fourth is a user criteria property. The speaker says that with user criteria on, a tier 2 user sees the tier 2 page. [VID 74_UkoNGIfE 7:30] A second video describes the user criteria property. The value `false` gives one landing page for all users. The value `true` lets user criteria decide. [VID gIw06ID_1KY 22:14] The captions do not give exact spellings for the second and fourth names. [UNSURE] Two properties on the PDI are close matches: `glide.next_experience.user_selected_landing_page_enabled` and `glide.ux.user_criteria_enabled` (9.13.1). [PDI] Read-only case UIBT-148 read both rows. The first has the value `true` and no description. The second has the value `false`. Its description is "Enable use of User Criteria records instead of Roles fields for UX Framework variants." That fits what the second video says. [PDI] No other property name with `landing_page` or `user_criteria` fits. A row cannot prove a spoken name. [UNSURE]

### 9.13.4 Small related tables

| Table | Rows | What it is |
|---|---|---|
| `sys_ux_m2m_interoperable_route_applicability` | 0 | A link between a route and an audience [PDI] |
| `quickactions_workspace_action` | 1 | Label "Configurable Toolbar Control", package "Quick Actions", parent `sys_metadata`. Buttons on the agent chat toolbar. Not part of record page actions. The one row is "Search KB Article" in the scope `sn_oe_sfs`. [PDI] |
| `sys_ux_applicability_m2m_screen` | 132 | Label "Screen Applicability". Links an audience to a page variant. Fields `screen`, `applicability`, `order`, `active`. [PDI] |

`quickactions_workspace_action` has these fields in the dictionary. [PDI]

| Field | Type | What it holds |
|---|---|---|
| `name` | string | Name of the button |
| `quick_action` | reference to `quickactions_action` | The quick action that the button runs |
| `parameter_values` | string | Values for the quick action |
| `condition` | conditions | When the button shows |
| `icon` | reference to `st_sys_design_system_icon` | An icon |
| `use_custom_icon` | boolean | Use `icon_image` in place of `icon` |
| `icon_image` | user_image | A custom icon image |
| `apply_to_all_groups` | boolean | The button applies to all groups |
| `apply_to_groups` | slushbucket | The groups that get the button |
| `auto_submit` | boolean | Not described in the notes |
| `private_enabled` | boolean | Not described in the notes |
| `order` | integer | Position |
| `active` | boolean | Whether the button is in use |

The meaning column is a reading of the field names. The notes hold no hint text for this table. [UNSURE]

### 9.13.5 Other workspace features that the sources name

The notes hold only short facts on these features. Each one is a possible test case.

| Feature | What the source says | Evidence |
|---|---|---|
| Guided tours | A tour can have the type "Workspaces". The author picks a workspace, a page and a role. Tours do not work on the Portal app shell, on the Catalog Builder app shell, on custom app shells or on workspace modals. | [VID K9jJ3SybEoA 11:00] [VID GfCCcR7gVoI 27:56] |
| Auto reflow | The page stacks at 400% zoom. An admin turns it off with the system property `glide.ux.autoreflow.disable` = `true`, or with "Disable Auto Reflow" on the experience or on the page. The fields are `sys_ux_app_config.disable_auto_reflow` and `sys_ux_screen.disable_auto_reflow`. | [DOC] [PDI] |
| Workspace preferences | The preferences of a workspace show in the user Preferences only while that workspace is open. | [VID 3yi5f4xDngw 0:57] [VID okZJ88c7ec4 1:27] |
| Email and keyboard shortcuts | The email composer opens in a dialog that does not block the page. Drafts save automatically. `Cmd + /` lists the keyboard shortcuts. A system property can turn the list off. The video does not name it. | [VID ZH2_iP08dk0 6:42] |
| Sidebar discussions | The collaboration panel replaces Connect Chat. Agent chat with AWA replaces Connect Support. | [VID W93-ZsbNcPk 9:03] |
| Open UI Builder from SOW | One video says the "Open UI Builder" button left the "Configure workspace" screen of SOW in the Vancouver release. The author opens UI Builder from the All menu. | [VID lOoVB0NFNCc 0:01] |
| Number of workspaces | A ServiceNow speaker advises a small number of workspaces. Use audiences and variants in one workspace in place of a manager workspace and an agent workspace. | [VID svsT5rco43Q 42:15] |

### 9.13.6 UX Framework properties (`glide.uxf.*` and `glide.uxr.*`)

The UX Framework is the platform layer that renders experiences. Its system properties start with `glide.uxf.` or `glide.uxr.`. Section 9.13.1 lists three of them. The table lists the others on the PDI. A transpiler writes none of them. An admin reads them when a page behaves in an unexpected way. [PDI]

| `sys_properties.name` | Value | Scope | Description on the PDI |
|---|---|---|---|
| `glide.uxf.nxui_engine_version` | 18 | global | "Now Experience User Interface (NXUI) engine version" |
| `glide.uxf.lib.upgrade.australia_ready` | true | global | The description calls it a feature flag for form and list translators and for a modeless dialog change |
| `glide.uxf.lib._restricted_.ux_scripts.allow_compat_mode` | false | global | No description |
| `glide.uxf.js_server.onDemand` | false | global | "True to enable UXF onDemand Javascript evaluation, false to disable." |
| `glide.uxf.js_server.onDemand.use_proxy` | false | global | "True to use use proxies for lazy loading." |
| `glide.uxf.js_server.onDemand.exclusion_list` | A list that starts `sn-tinymce-20.0.4,sn-tinymce-19.0.16` | global | Asset names that the on-demand evaluation skips |
| `glide.uxf.minimum_content_client_cache.enabled` | true | `sn_canvas_core` | "Enable Minimum content client cache" |
| `glide.uxf.doc.ext.scripted.supported_scopes.sn_sow_itsm_common` | `sn_sow_itsm_common` | `sn_sow_itsm_common` | No description |
| `glide.uxf.lib.batchingOptions.useStreaming` | true | global | "Turn on Batch REST Streaming" |
| `glide.uxf.lib.batchingOptions.useDataBrokerSingleRequestStrategy` | true | global | "Only use batch streaming when one or less data broker requests are in the batch" |
| `glide.uxf.lib.priority_rendering_enabled` | true | global | Turns on priority-based rendering in the UX Framework |
| `glide.uxf.lib.performance.monitoring.enabled` | true | global | "Enable the Performance Monitoring sending from the client" |
| `glide.uxf.lib.performance.monitoring.interval` | 15000 | global | The interval for saving interactions into the Client interactions table |
| `glide.uxf.lib.performance.monitoring.metric.level` | 4 | global | Metric level, choices 1 to 5 |
| `glide.uxf.lib.performance.monitoring.network.latency.cache.ttl` | 300000 | global | How long a stored network latency value stays valid. The value 0 turns off the ping requests. |
| `glide.uxf.lib.ux.metrics.enabled` | true | global | "Enable/Disable the usage and performance metrics processing." |
| `glide.uxf.lib.ux.metrics.level` | 4 | global | Metric level, choices 0 to 5 |
| `glide.uxf.lib.ux.metrics.clear_interval` | 15000 | global | Interval in milliseconds for clearing generated marks from browser memory |
| `glide.uxr.prefetch.limit.default` | 0 | global | No description |
| `glide.uxr.prefetch.limit.max` | 10 | global | No description |
| `glide.par.export.use_uxf_renderer` | true | global | No description |

Notes on single rows:

- The name `glide.uxf.lib.upgrade.australia_ready` holds a release name. This book states no release for the PDI from it. [PDI]
- The suffix of `glide.uxf.doc.ext.scripted.supported_scopes.*` is a scope name. The PDI has one such row. The notes do not show what the property allows. [UNSURE]
- The two `glide.uxr.prefetch.limit.*` properties pair with the field `sys_ux_app_config.prefetch_limits`. This link is a reading of the names. [UNSURE] Chapter 3 describes the field.
- `glide.par.export.use_uxf_renderer` belongs to the package "WebKit HTML to PDF". The name suggests the export of Platform Analytics dashboards. [PDI] [UNSURE]
- Two dictionary defaults read properties that have no `sys_properties` row on the PDI. `com.glide.uxf.schema.version` has the fallback `1.0.0`. `com.glide.uxf.script_api_version` has the fallback `2.0.0`. [PDI]

Chapter 16 describes performance monitoring and usage tracking.

## 9.14 What a transpiler must write for a workspace

This section turns the chapter into a record list. Chapter 18 gives the full plan.

### 9.14.1 Minimal record set

| # | Record | Key fields | Evidence |
|---|---|---|---|
| 1 | `sys_ux_app_config` | `name`, `landing_path` = `home`, `active` = `true` | [SDK] [TEST] |
| 2 | `sys_ux_page_registry` | `title`, `path`, `root_macroponent` = `c276387cc331101080d6d3658940ddd2`, `parent_app` = `c86a62e2c7022010099a308dc7c26022`, `admin_panel`, `admin_panel_table` = `sys_ux_app_config` | [SDK] [TEST] |
| 3 | `sys_ux_registry_m2m_category` | `page_registry`, `experience_category` = `afb4e3e173322010f0ca1e666bf6a726`, `order` | [SDK] [TEST] UIBT-50; test UIBT-11 proved that this one row is enough for the menu entry (9.11) |
| 4 | `sys_security_acl` with `sys_security_acl_role` | `type` = `ux_route`, operation read, name `now.<path>.*` or `x.<vendor>.<path>.*`. See 9.3.1 and Chapter 18, section 18.7.8, for the `x_sn_` and `x_snc_` exception. | [TEST] [GH] |
| 5 | `sys_ux_page_property` `chrome_header` | `type` = `json` | [TEST] |
| 6 | `sys_ux_page_property` `chrome_footer` | `type` = `json` | [TEST] |
| 7 | `sys_ux_page_property` `chrome_toolbar` | `type` = `json`, items for `home` and `list` | [SDK] [TEST] UIBT-50, UIBT-52 |
| 8 | `sys_ux_page_property` `chrome_tab` | `type` = `json`, `contextual` = `["record"]` | [SDK] [TEST] UIBT-50, UIBT-53 |
| 9 | `sys_ux_page_property` `chrome_main` | `type` = `json` | [GH] [VID rYC-uvFaa_8 34:27] |
| 10 | `sys_ux_page_property` `listConfigId` | `type` = `string`, a `sys_ux_list_menu_config` sys_id | [SDK] [TEST] UIBT-51 |
| 11 | `sys_ux_page_property` `actionConfigId` | `type` = `string`, a `sys_ux_action_config` sys_id | [VID Y8gfGxmj-zM 132:55] [TEST] UIBT-56, UIBT-58 |
| 12 | Routes `home`, `list`, `record`, `simplelist`, each with a `sys_ux_screen_type` and a `sys_ux_screen` | See 9.3.3 | [SDK] [TEST] |
| 13 | A record page `sys_ux_macroponent` | See 9.6.1 | [SDK] [TEST] UIBT-50 |
| 14 | `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability`, `sys_ux_applicability_m2m_list` | See 9.5 | [SDK] [TEST] |

`sys_ux_page_property.unique_name` follows the pattern `<source>.<registry sys_id>.root.global.<name>` for rows that UI Builder writes. [TEST] A Table API insert fills the same pattern (test UIBT-50). [TEST] `<source>` is `sys_scope.source`, which is the scope string for an `x_` app. [PDI] One export has the same pattern on rows that the author made on the platform form. An example is `x_1183263_servic_0.5190fb4d532996109dac70c0a0490efa.root.global.listConfigId`. [GH] Chapter 3 covers the older forms of the pattern.

`sys_ux_page_property.suffix` can be empty or equal to `name`. Both forms occur in exports. [GH]

The `type` of every `chrome_*` row is `json`. A row with the type `string` can break the side navigation (9.4.4).

### 9.14.2 Features to test

Each row is one workspace feature that can become a test case.

| Feature | What to write | How to verify |
|---|---|---|
| Workspace opens | Rows 1 to 6 and a `home` route | The URL loads the shell and the page |
| Workspace in the Workspaces menu | Row 3 | The name shows under Workspaces in a new session. A running session keeps its old menu (test UIBT-11, 9.11). The user also needs route access to the experience. |
| Side navigation item | An object in `chrome_toolbar` | The icon shows and opens the route |
| Side navigation item with roles or plugin | `availability.roles`, `availability.plugin` | The icon should show only for the role. In test OPS-1 it showed for others too (9.4.4). Test with a second user. |
| Tabs | `chrome_tab` with `contextual` | A record opens in a tab |
| "+" menu entry | A `newTabMenu` object | The entry shows and opens a new record |
| "+" entry with roles | `condition.roles` | The entry shows only for the role |
| Tab limits | `maxMainTabLimit`, `maxTotalSubTabLimit` | The values are stored |
| Notification tray | A route `notificationtray` with the element id `wsSidepanel` | The tray opens in the side panel |
| Header search on or off | `chrome_header.privatePage.searchEnabled` | The search box shows or hides |
| Notifications on or off | `chrome_header.privatePage.notificationsEnabled` | The bell shows or hides |
| User menu toggle | A `toggle` item with `_meta` | The toggle sets the user preference |
| List menu category and list | `sys_ux_list_category`, `sys_ux_list` | The list shows in the menu |
| List by columns | `sys_ux_list.columns` set, `view` empty | The columns match |
| List by view | `sys_ux_list.view` set, `columns` empty | The columns match the view |
| List audience | `sys_ux_applicability_m2m_list` | Only the role sees the list. With no row, only `admin` sees the list (test UIBT-115). [TEST] |
| Fixed query | `sys_ux_list.fixed_query` | The user cannot remove the filter |
| Each `hide_*` switch | One field | The control hides |
| Live updates | `sys_ux_list.live_updates` | The list refreshes |
| Fuzzy record count | Page property `fuzzyCount`, such as `{"default":-1}` | `-1` gives an exact count. A number N gives "N+". |
| List menu binding | `configurationId` bound to `@context.app.listConfigId` on the list menu node | The menu shows the categories |
| Default form view | Page property `view` = a `sys_ui_view.name` (test UIBT-54) | The form uses the view |
| View rule | `sysrule_view_workspace` plus a link row and `viewRuleConfigId` | The form uses the rule's view |
| Tab order of related lists | `sysrule_view_workspace.tabs_order` | The tabs follow the order |
| Form header | `sys_aw_form_header`, secondary values, a link row and `headerConfigId` | The header shows the fields |
| Ribbon | `sys_aw_ribbon_setting`, `sys_ux_ribbon_config_setting`, `ribbonConfigId` | The card shows |
| Ribbon location | `ribbonLocation` | The ribbon moves |
| Highlighted value | `sys_highlighted_value`, a `sys_highlighted_value_condition` rule, a link row and `highlightedValueConfigId` | The value shows with a colour |
| Related list | `sys_ui_related_list_entry` in the workspace view | The tab shows |
| Personalize form | No record to write. The user picks "Personalize form" in the form menu. The choice goes to the user preference `personalize_<table>_<view name>` (test UIBS-22). | The user can hide and show fields for that user only |
| Playbook on a record | A Form model `sys_declarative_action_assignment` row with `ui_component` = `now-playbook-experience` and `playbookExperienceId` | The Playbook tab or panel shows the cards |
| Playbook display options | `sys_playbook_experience_configuration` | The cards follow the options |
| Playbook card button | `sys_playbook_experience_action_assignment_map` | The button shows on the card |
| Side panel tab | A nested route in the side panel viewport. The record page must have the viewport `contextual_sidebar` (test UIBT-64). | The tab shows |
| UI action button | `sys_ui_action.form_button_v2` | The button shows on the form |
| UI action menu item | `sys_ui_action.form_menu_button_v2` | The item shows in the menu |
| UI action client script | `sys_ui_action.client_script_v2` | The script runs |
| Search application | `sys_search_context_config`, sources, `globalSearchDataConfigId` | Search returns the tables |
| Search view settings | `sys_aw_global_search_config`, `global_search_configurations` | The page size matches |
| Dashboard landing page | A `home` screen on the Dashboards macroponent, and a dashboard with a `par_dashboard_visibility` row for the workspace (test UIBT-55) | The home page shows a dashboard |
| Dashboard visibility | `par_dashboard_visibility` | The dashboard shows in the picker. In test UIBT-55 it showed on the home page. |
| Chat toolbar button | `quickactions_workspace_action` | The button shows on the agent chat toolbar |
| Banner announcement | `sys_ux_banner_announcement` and a mapping row | The banner shows |

### 9.14.3 Results of the workspace write tests (UIBT-50 to UIBT-54, UIBT-64)

**A workspace with no list menu.** [TEST] The prompt v1.1 rerun of test T8 (2026-11-29) made two workspaces that need no list menu, one on each path. The update set workspace had **no** `listConfigId` page property: `/list` opened, the list menu said "No lists available. You can request list access from your admin.", the main area kept a loading spinner, and nothing else broke. The Fluent workspace had its own `UxListMenuConfig()` with no categories: the Lists tab was empty, and My Lists still showed the user's personal lists. In test PV110-T8 a list menu of the app with no categories worked on both paths, and the Lists tab said "No lists available". [TEST] Both record pages and their form buttons worked. The detail is in `tests/prompt-v1.1/results-T7T8.md`.

**A just-installed `Workspace()` record page as the source of a copy.** [TEST] In the same rerun, the record page that the Fluent install of test T8 had built was the source for the update set workspaces of tests T7 and T8. The copies, the original and their buttons all worked side by side. A `now-sdk query` read of the page with all 45 fields, written into an `<unload>` file, was equal to the browser's "Export > XML" file (SHA-256 per field).

**The record page can also come from a `Workspace()` build that is never installed.** [TEST] Test PV110-T7 (path A) built a small Fluent project, took the `sys_ux_macroponent` file out of the build and put it into an update set. The import, the read-back, the run time and the editor were all clean. Against a page that was read from the instance, only three empty fields are missing: `extension_point`, `keyboard_shortcuts` and `required_sys_props`. The detail is in `tests/prompt-v1.10/T7/A/result.md`.


Six tests wrote a workspace by Table API on 2026-11-27. [TEST] The instance was dev435256 with UI Builder 30.1.12. The user was `admin`, in the Global scope. The test workspace is "UIBM T50 Workspace" with the path `uibm-t50`. No test imported the rows as an update set. No other user opened the pages.

| Test | What it wrote | Result |
|---|---|---|
| UIBT-50 | 23 rows: rows 1 to 3, 5 to 8, 10, 12 and 13 of 9.14.1, plus the page properties `view` and `wbApplicabilityConfigId` | The home, list and record routes render. UI Builder opens the experience and writes nothing. |
| UIBT-51 | An audience, a list menu configuration, one category, two lists, one `sys_ux_applicability_m2m_list` row | The category and both lists show on `/list`. |
| UIBT-52 | A custom page with its route, and two new `chrome_toolbar` items | The third item opens the page. The item with an unknown route opens "Page not found". |
| UIBT-53 | Two `newTabMenu` entries in `chrome_tab` | "+" shows "New incident" and "New problem". |
| UIBT-54 | A `sys_ui_view` named `uibm_t54` with one section, and the page property `view` = `uibm_t54` | The form shows the four fields of the view. |
| UIBT-64 | A nested route for `contextual_sidebar` | No tab on the `Workspace()` record page. A tab on a copy of the Global "Record" page (9.6.10). |

The record page of test UIBT-50 is a copy of the "Record Default" page that Fluent `Workspace()` makes. The test wrote no route ACL. UI Builder shows "Roles: No roles found" for the experience. With no route ACL of its own, the experience falls under the two `ux_route` ACLs named `*`. So a user needs `canvas_user` or one of three App Engine Studio roles to open it (test UIBT-09, section 15.4.9). [TEST] Test UIBT-106 confirmed this for two more workspaces with real logins: a workspace of a named app in the global scope and a Fluent workspace in an `x_` scope. A user with `canvas_user` got the home page, and a user with no role got "Access Denied". [TEST]

With no dashboard, the home page shows "You don't have any dashboards yet" and the button "Create new dashboard". Nothing else breaks (test UIBT-50). [TEST]

Tests T7 and T8 of prompt v1.0 (2026-11-29) copied a `Workspace()` record page into an update set file in the same way. [TEST] Two facts came out. First, the page came from an "Export > XML" of the record, which is a plain `<unload>` record file and not an update set (chapter 16, section 16.2.5). The page had to be wrapped in one `sys_update_xml` row before it could go into the file. After that, the workspace, its list and its record page worked, and the T8 form button showed only on the test incidents. Second, the offline checker gave 11 errors on the copied stock page (9 flat node `styles`, 1 layout finding, and 1 script id in `propertyValues.initiallyCollapsed.script` that is not a `sys_ux_client_script`), although the page works. So a copied stock page does not pass the rules that hold for generated nodes. The detail is in `tests/prompt-v1/T7/A/result.md` and `tests/prompt-v1/T8/A/result.md`.

The instance changed these fields on the insert. [TEST]

- `sys_ux_page_property.unique_name` was sent empty. The instance stored `global.<registry sys_id>.root.global.<name>`.
- `sys_ux_page_property.required_translations` of `chrome_toolbar` got the label messages `Home` and `List`. A later update of the value built the list again.
- `sys_ux_macroponent.required_translations` of the record page was sent empty. The instance stored a computed list of the label messages.
- `sys_ux_screen.macroponent_config` was stored as pretty JSON with the same content.
- `sys_ux_applicability.api_name` was not sent. The instance stored `global.UIBM T51 Audience`.

The toolbar item of test UIBT-52 had this shape. The route `uibm-no-such-route` does not exist.

```json
{
  "id": "t52n",
  "label": { "translatable": true, "message": "T52 no route" },
  "icon": "circle-info-fill",
  "routeInfo": { "route": "uibm-no-such-route" },
  "group": "top",
  "order": 400,
  "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {}
}
```

The page property `view` must hold a `sys_ui_view.name` to select a form layout (test UIBT-54). [TEST] A one-section form needed a `sys_ui_view` row, one `sys_ui_section` row and its `sys_ui_element` rows. It needed no `sys_ui_form` row.

### 9.14.4 Results of batch G-workspace2 (UIBT-55, UIBT-58b, UIBT-63, UIBT-65)

Four more tests ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST] They wrote new rows by Table API in the Global scope. Three of them added a route to "UIBM T50 Workspace". Only `admin` opened the pages. No test imported the rows as an update set.

| Test | What it wrote | Result |
|---|---|---|
| UIBT-55 | A dashboard with a `par_dashboard_visibility` row for the workspace. A second dashboard and the route `uibm-t55` with the literal `sysId`. | The home page shows the dashboard with no literal. The route `uibm-t55` opens the second dashboard (9.10.2 to 9.10.4). |
| UIBT-58b | The route `uibm-t58b`: a page with a List component, and a List model `uxf_client_action` | A click on the list action raises the page event with `sysIds` and `table`. On the platform list page the same button does nothing (10.12.10). |
| UIBT-63 | A theme with a logo, and two new experiences | The theme and the logo show only in the Portal App Shell experience with an empty `parent_app` (11.13.13). |
| UIBT-65 | Seven EVAM rows and the route `uibm-t65` with a Data set | Six incident cards render (Chapter 5, section 5.13.11). |

Test UIBT-63 also showed three facts about the experience row. [TEST]

- A Table API insert of `sys_ux_page_registry` with no `parent_app` stored `c4b650c2c702201072b211d4d8c260a4` ("UXR Base Unified App"). This happened for the Workspace App Shell too. The page was then served outside the Unified Navigation frame, with no styles at all.
- A Workspace App Shell experience with an empty `parent_app` is still served inside the Unified Navigation frame. The test emptied the field with a PATCH after the insert. The stock experience "PA New Model Experience" shows the same. [PDI]
- A PATCH of `sys_ux_page_registry.root_macroponent` was refused with HTTP 403. So the shell of an experience cannot change after the insert.

So a workspace writer must send `parent_app` = `c86a62e2c7022010099a308dc7c26022` on the insert. Chapter 3, section 3.4, describes the two business rules.

### 9.14.5 Results of the native games (OPS-1, PV110-T13, PV110-T14)

Three games ran in the Workspace App Shell on 2026-12-24 on dev435256 with UI Builder 30.1.12 and desktop Chrome. [TEST] Two later games use other shells (chapter 18, section 18.13.17). OPS-1 is a scoped Fluent app with 16 pages. A second user with only the player role also opened it.

| Test | What it proved for a workspace shell | Section |
|---|---|---|
| OPS-1 | Routes of `chrome_toolbar` share the first tab. Hidden entries do too. `availability.roles` did not hide an icon. | 9.4.4, 9.4.5 |
| OPS-1 | A kept page goes on with its state and its timers. | 9.4.6 |
| OPS-1 | The unsaved mark, the tab name, sub-pages under two parents | Chapter 6, sections 6.6.3, 6.11.7 and 6.11.9 |
| OPS-1 | Page-level keyboard shortcuts | Chapter 11, section 11.16.7 |
| PV110-T13 | A game with a clock, a window, a saved score and a chart, as a scoped Fluent app at `/x/906694/uibm-k20/`. It passed with no hand fix. | 9.4.5; chapter 6, section 6.19.10 |
| PV110-T14 | A game with a clock and a window, as an update set in Global at `/now/uibm-k21/`. It passed with no hand fix. | 9.4.5; chapter 6, section 6.19.10 |

## 9.15 Open points

- ANSWERED in part [TEST]: `maxCachedPageCount` in `chrome_main` is the number of hidden pages that stay alive in the DOM (test UIBT-137, 9.4.6). `maxActivePageCount` and `timeLeftWarning` are not tested.
- Why did `chrome_toolbar[].availability.roles` not hide the icon for a user without the role in test OPS-1 (9.4.4)? The SOW items use the same shape. [UNSURE]
- How to hide the tab strip of the Workspace App Shell. Test OPS-1 found no way (9.4.5). [UNSURE] A page that needs no tabs can use the other shell of section 9.4.5. [TEST PONDLIGHT]
- The target table of `chrome_notification_uiRoute` is not confirmed.
- ANSWERED [TEST]: the key `params` inside `newTabMenu[].routeInfo` works. Its values become the optional URL parameters (test UIBT-137, 9.4.5).
- The run-time rule for ties between configuration rows. ANSWERED in part [TEST]: among headers the lowest `order` wins (test UIBT-141). `specificity` and ties inside one configuration are not tested.
- ANSWERED [TEST] for view rules: a row with `experience_restricted` = `false` and an empty `workspace` is a fallback in every configurable workspace (test UIBT-141, 9.6.4). `sys_aw_ribbon_setting` is not tested.
- ANSWERED [TEST]: an experience with no `viewRuleConfigId` uses open view rules. An experience with no `headerConfigId` takes any active header of the table, and the lowest `order` wins. An experience with a `headerConfigId` has no header fallback (test UIBT-141, 9.6.4 and 9.6.6).
- The effect of the `view` and `wbApplicabilityConfigId` values that `Workspace()` writes: ANSWERED in part by tests UIBT-50 and UIBT-54 (9.3.3). [TEST] The `view` value names no view, so the form uses the default view. An audience sys_id in `wbApplicabilityConfigId` changed nothing for `admin` (test UIBT-137). [TEST] Test UIBT-200 opened the page as two more users. [TEST] Both got the page and the menu entry. But the audience has no roles, so no user is outside it. A user outside the audience was not run. [UNSURE]
- The effect of an empty `sys_ux_page_property.unique_name` after an SDK install is not tested. After an update set commit an empty value did no harm at runtime or on a UI Builder visit (test UIBT-103). [TEST]
- The effect of `sys_highlighted_value_condition.variant`, `size` and `status` at run time is not tested.
- `sys_ux_app_route.parent_macroponent` on the two `contextual_sidebar` routes of SOW holds a sys_id with no matching `sys_ux_macroponent` row. The reason is not known. Such a route shows no tab (test UIBT-117, 9.6.10). [TEST]
- The tables behind Notification Triggers are not named in the sources.
- The table behind the legacy contextual side panel records is not confirmed.
- The field that turns a client script or a UI policy on for a workspace is not in the notes.
- The full record set that the App Engine Studio wizard writes was not captured on the PDI.
- ANSWERED [TEST]: `format_for_configurable_workspace` need not be `true` for the action layout tables to apply. The flag only makes the platform create the helper rows (test UIBT-126, chapter 10, section 10.10.1).
- How the Next Experience frame finds its banner announcement configuration is not known.
- ANSWERED [TEST]: UI Builder 30.1.12 writes `chrome_toolbar` with the type `json` (test B1-16, 9.4.4). Two older videos show the type `string`; one export from 2024 shows `json`.
- The route ACL name for a scope that starts with `x_sn_` or `x_snc_` is not settled. The sources disagree (Chapter 18, section 18.7.8).
- ANSWERED [PDI] (read-only case UIBT-148, 9.4.10): the use of 7 of those 8 `state_properties` of the Workspace App Shell. Only the use of `route` is not known.
- ANSWERED [PDI] (UIBT-148, 9.4.10): the shell event `sn_app_shell_aw.CHAT_SCREEN_ACTION_TO_APP_SHELL` has one payload field, `chatRenderedPayload`.
- ANSWERED [PDI] (UIBT-148, 9.4.10): `chrome_notificationsEnabled` is a page property name. No experience on the instance has that page property.
- The effect of `sys_ux_page_property.suffix` at run time is not known.
- Who sees a `sys_ux_list` row that has no `sys_ux_applicability_m2m_list` row: `admin` sees it (test UIBT-51). [TEST] ANSWERED [TEST] by test UIBT-115: no other user sees it (section 9.5.6). The fields `sys_ux_list.roles` and `sys_ux_list.groups` are not tested. [UNSURE]
- The Workspaces menu of a running session. A new session always lists a new entry. A reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known (9.11). [UNSURE] Still open too: whether a cache flush refreshes a running session.
- The three playbook status tables were not counted or sampled on the PDI. No write test covers a custom playbook card.
- The fields of `pa_dashboards` and `pa_tabs` are not in the notes.
- ANSWERED [TEST] by test UIBT-207: an empty `read` row in `sys_ux_route_permission` means nobody, for a route under "Dashboard viewport" (9.10.9). On a normal page route the rows have no effect (test UIBT-142). [TEST]
- The meaning of the fields of `quickactions_workspace_action` comes from the field names only.
