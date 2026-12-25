# Chapter 17a. Feature catalogue A: builder home, experiences, pages, variants and settings

## 1. What this catalogue is

This chapter lists the features of UI Builder that sit outside the page editor. UI Builder is the ServiceNow tool that builds pages for the Next Experience user interface. The chapter covers the builder home, experiences, pages, variants, routes, page collections, preview, saving and scopes. Catalogue B covers the editor. Catalogue C covers workspaces, actions, lists, forms and theming.

Each row describes one feature. Each row can become one test case for the UI Builder transpiler. A transpiler here is a prompt that makes a model write UI Builder records as update set XML. An update set is the ServiceNow package that carries changed records between instances.

### 1.1 How to read a row

| Column | What it holds |
|---|---|
| ID | A stable number. The middle part names the feature area. |
| Feature | The name of the feature, as UI Builder shows it where we know the label. |
| What you do in UI Builder | The clicks and the values that the user gives. |
| Records and JSON that result | The tables and fields that change, written as `table.field`. |
| How to verify | A read-only check. Most checks are a list filter or a `now-sdk query`. |
| Evidence | The source of the row. |

The text "not yet observed [UNSURE]" means that no source shows the records. Those rows are open test cases. Do not treat them as facts.

### 1.2 Area codes

| Code | Feature area | Section |
|---|---|---|
| F-HOME | Builder home | 3 |
| F-EXP | Create and configure an experience | 4 |
| F-SET | Experience overview and experience settings | 5 |
| F-PAGE | Pages | 6 |
| F-PAR | URL parameters | 7 |
| F-VAR | Variants | 8 |
| F-ROUTE | Routes | 9 |
| F-SUB | Sub-pages in viewports | 10 |
| F-PC | Page collections | 11 |
| F-PRV | Preview and test values | 12 |
| F-SAVE | Save, undo, redo and shared editing | 13 |
| F-SCOPE | Editing in another scope | 14 |

### 1.3 Evidence tags

| Tag | Meaning |
|---|---|
| [PDI] | We saw it on the instance dev435256, by a read-only query or on a screenshot. |
| [TEST] | Our write test on dev435256 proved it. |
| [DOC] | The official documentation says it. |
| [VID id m:ss] | A video says or shows it. The id is the YouTube video id. |
| [GH] | A public repository on GitHub or GitLab holds the records. |
| [SHARE] | An update set from ServiceNow Share holds the records. |
| [SDK] | The ServiceNow SDK 4.14.3 (Fluent) shows it. |
| [NPM] | The source of an npm package shows it. |
| [UNSURE] | No source confirms it. |

### 1.4 Terms used in this chapter

| Term | Plain meaning |
|---|---|
| Experience | A web interface that lives at one URL. The record is a row of `sys_ux_page_registry`. |
| App shell | The frame around every page of an experience, such as the header and the menus. |
| Macroponent | A record of `sys_ux_macroponent`. It stores a page, a component or an app shell as JSON. |
| Page | A URL path inside an experience, with one or more variants. |
| Variant | One version of a page. The record is a row of `sys_ux_screen`. |
| Screen collection | A row of `sys_ux_screen_type`. It groups the variants of one page. |
| Route | A row of `sys_ux_app_route`. It maps a URL segment to a screen collection. |
| Audience | A row of `sys_ux_applicability`. It names a set of roles or user criteria. |
| Page property | A row of `sys_ux_page_property`. It holds one named setting of an experience. |
| Page collection | A row of `sys_ux_extension_point`. It holds pages that other pages show in tabs or viewports. |
| Viewport | A component that shows another page inside a page. |
| Scope | The application that owns a record. The field is `sys_scope`. |
| ACL | Access control list. An ACL is a rule that allows or denies access. The table is `sys_security_acl`. |
| sys_id | The 32-character key of a record. |
| PDI | Personal developer instance. Ours is dev435256. |
| SOW | Service Operations Workspace. It is a shipped workspace experience with the path `sow`. |
| Diagnostic rule | A row of `sys_ux_diagnostic_rule`. It holds one check that UI Builder runs on a page. |
| Tombstone | A delete record in an exported app. It shows that the author deleted a row. |

### 1.5 Features that have a row in two catalogues

Six features have a row here and a row in catalogue B or catalogue C. One row is the main row. The other row is a pointer. Change the main row first when a fact changes.

| Feature | Row in this chapter | Row in another catalogue | Main row |
|---|---|---|---|
| Editor and Settings toggle | F-SET-012 | F-EDT-001 (catalogue B) | F-EDT-001 |
| Save | F-SAVE-001 | F-EDT-005 (catalogue B) | F-EDT-005 for the rows of each edit. F-SAVE-001 for the save rules. |
| Clear the UI Builder cache | F-SAVE-014 | F-WSP-418 (catalogue C) | F-SAVE-014 |
| Workspaces menu entry | F-EXP-025 | F-WSP-013 (catalogue C) | F-EXP-025 |
| Route ACL name | F-EXP-016 | F-WSP-002 (catalogue C) | F-EXP-016 |
| UI Builder dark mode | F-HOME-025 | F-WSP-349 (catalogue C) | F-HOME-025 |

## 2. The record chain that these features write

Our write test created two experiences in UI Builder. One was in the scoped application TT10 Scoped Test (`x_906694_tt10`). One was in Global. Each test did three steps: create the experience, open it, and create one page from scratch. The test never pressed Save. [TEST]

UI Builder wrote the same tables in both scopes. [TEST]

![Records that UI Builder writes in three steps](../diagrams/ch17a-create-steps.svg)

| Step | Table | Rows | Key values in the test |
|---|---|---|---|
| Create experience | `sys_ux_app_config` | 1 | `name` = "UIBM UIB Scoped", `landing_path` = `home`, `active` = true [TEST] |
| Create experience | `sys_ux_page_registry` | 1 | `title`, `path` = `uibm-uib-scoped`, `root_macroponent` = Workspace App Shell, `admin_panel` = the `sys_ux_app_config` row, `admin_panel_table` = `sys_ux_app_config`, `parent_app` = Unified Navigation app shell [TEST] |
| Create experience | `sys_security_acl` | 1 | `type` = `ux_route`, `operation` = read, `name` = `x.906694.uibm-uib-scoped.*` [TEST] |
| Create experience | `sys_security_acl_role` | 1 | `sys_user_role` = `canvas_user` [TEST] |
| First open | `sys_ux_page_property` | 2 | `name` = `chrome_header` and `chrome_footer`, `type` = `json`, `order` = 1000 [TEST] |
| Create page | `sys_ux_screen_type` | 1 | `name` = "Home" [TEST] |
| Create page | `sys_ux_app_route` | 1 | `name` = "Home", `route_type` = `home`, `order` = 0, `interoperable` = false [TEST] |
| Create page | `sys_ux_macroponent` | 1 | `name` = "Home default", `category` = `page`, `extends` = Page Template [TEST] |
| Create page | `sys_ux_screen` | 1 | `name` = "Home default", `order` = 0, `active` = true [TEST] |
| Create page | `sys_uib_screen_test_values` | 1 | `screen` = the new screen, no other value [TEST] |

Every row went to the "Default" update set of the selected application. [TEST]

The test wrote no `sys_ux_registry_m2m_category` row. The two UI Builder experiences have no category row on the instance today. [PDI]

### 2.1 JSON that UI Builder wrote on the first open

UI Builder wrote this value to `sys_ux_page_property.value` for `chrome_header`. [TEST]

```json
{
    "privatePage": {
        "userPrefsEnabled": false,
        "searchEnabled": false,
        "currentScreenLinkConfiguration": {},
        "globalTools": {
            "collapsingMenuId": 0,
            "primaryItems": [],
            "secondaryItems": []
        }
    },
    "publicPage": {
        "menuEnabled": false,
        "searchEnabled": false,
        "logoRoute": {},
        "actionButtons": []
    }
}
```

UI Builder wrote this value for `chrome_footer`. [TEST]

```json
{
    "public_page": {
        "enable_footer_topbar": false,
        "footer_topbar_options": {},
        "enable_footer_bar": false,
        "footer_bar_options": {}
    }
}
```

`sys_ux_page_property.unique_name` has the form `<source>.<registry sys_id>.root.global.<property name>`. `<source>` is `sys_scope.source`, which is the scope string for an `x_` app. [PDI] The scoped test gave `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header`. The Global test gave a name that starts with `global.`. [TEST]

### 2.2 JSON that UI Builder wrote for an empty page

The new page macroponent had these values. We built the page with the choice "Build responsive". [TEST]

| Field | Value |
|---|---|
| `sys_ux_macroponent.category` | `page` |
| `sys_ux_macroponent.extends` | `19be392623033300f4b4c50947bf65ba` (Page Template) |
| `sys_ux_macroponent.props` | `[]` |
| `sys_ux_macroponent.schema_version` | `1.0.0` |
| `sys_ux_macroponent.style_config` | `{}` |
| `sys_ux_macroponent.keyboard_shortcuts` | `{}` |
| `sys_ux_macroponent.required_translations` | `[]` |
| `sys_ux_macroponent.disable_auto_reflow` | false |

`sys_ux_macroponent.form_factors`: [TEST]

```json
{
    "custom_ff_1": {
        "max-width": 640,
        "reference": "macroponent"
    }
}
```

`sys_ux_macroponent.layout`: [TEST]

```json
{
    "default": {
        "children": null,
        "items": [],
        "root": null,
        "rules": null,
        "styles": { "flex-direction": "column" },
        "templateId": "5832fd4d53c31010e6bcddeeff7b12db",
        "type": "flex"
    },
    "queries": [
        {
            "layout": {
                "items": [],
                "styles": {
                    "flex-direction": "column",
                    "height": "auto",
                    "min-width": null
                },
                "type": "flex"
            },
            "queryId": "custom_ff_1"
        }
    ],
    "version": "3.1.0"
}
```

`sys_ux_screen.macroponent_config` for the new variant: [TEST]

```json
{
    "bare": { "type": "JSON_LITERAL", "value": true },
    "headerLevel": { "type": "JSON_LITERAL", "value": "1" },
    "headingOnlyVisibleToScreenReaders": { "type": "JSON_LITERAL", "value": false },
    "interceptNotifications": { "type": "JSON_LITERAL", "value": false },
    "label": { "type": "JSON_LITERAL", "value": "" },
    "propagateNotifications": { "type": "JSON_LITERAL", "value": false },
    "scrollable": { "type": "JSON_LITERAL", "value": "y" }
}
```

The new `sys_ux_screen` row also had `disable_auto_reflow` = true and `disable_interoperable` = false. Its `parent_macroponent` was the Workspace App Shell, the same as on the route. [TEST]

### 2.3 UI Builder is an experience too

UI Builder runs as an experience on the same tables. The registry row has `sys_ux_page_registry.path` = `builder/ui` and the app shell "UIB App Shell". [PDI] A second row has the path `build/ui`. It has no `root_macroponent`. Its field `sys_ux_page_registry.page` points to an older page record. [PDI]

Some counts in this chapter include our own test records. The PDI had 150 `sys_ux_page_registry` rows before the tests. It has 154 now. [PDI] [TEST]

The routes of the app configuration "UI Builder App Config" show the screens of the builder. These routes help to name the features in this chapter. [PDI]

| `sys_ux_app_route.route_type` | `name` | `fields` (required) | `optional_parameters` |
|---|---|---|---|
| `home` | UI Builder Home | (none) | `selectedTab,create` |
| `experience` | UI Builder Experience View | `experienceId` | `parentScreenId,parentElementId` |
| `experience-settings` | UI Builder Experience Settings | `experienceId` | (none) |
| `experience-assistant` | UI Builder Experience Assistant | `experienceId` | `parentScreenId,parentElementId` |
| `page-settings` | UI Builder Page/Variant Settings | `mode,experienceId,routeId` | `view,parentScreenId,parentElementId` |
| `edit` | Page editor | `mode,experienceId,routeId,screenId` | starts with `queryNoDomain,selectedElement,isHeadlessViewport,overrideVariantOpenedFrom,parentScreenId,parentElementId` |
| `pc` | UI Builder Extension Point View | `extensionpointId` | `parentScreenId,parentElementId` |
| `extensionpoint-settings` | UI Builder Extension Point Settings | `extensionpointId` | (none) |
| `pc-assistant` | UI Builder Extension Point Assistant | `extensionpointId` | `parentScreenId,parentElementId` |
| `component` | Component builder | `componentSysId` | (none) |
| `component-settings` | Component settings | `componentSysId` | (none) |
| `components` | UI Builder Components View (Legacy) | `macroponentId` | `parentScreenId,parentElementId` |
| `controller` | Controller builder | `controllerId` | (none) |
| `controller-settings` | Controller settings | `controllerId` | (none) |
| `preset` | Preset | `presetId` | (none) |
| `preset-settings` | Preset settings | `presetId` | (none) |
| `interaction` | UI interaction builder | `interactionSysId` | (none) |
| `interaction-settings` | UI interaction settings | `interactionSysId` | (none) |
| `redirect` | UI Builder Redirect | `mode` | `baseId,pageSysId,screenId,parentScreenId,parentElementId` |
| `error` | UI Builder Error Page | `mode,experienceId,message` | `status,additionalContent,parentScreenId,parentElementId` |
| `my-connections` | All connections | (none) | (none) |

The editor URL of a page variant has this form in UI Builder 30.1.12: `/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>`. [TEST] So `mode` is `experience`, and the three ids fill `experienceId`, `routeId` and `screenId`. The write tests of 2026-11-27 opened every test page by this form, for example in test UIBT-50. With the route **name** in the middle part (for example `.../<registry>/home/<screen>`), UI Builder 30.1.12 does not open the page: it goes to the experience overview, or stays on "Loading...". [TEST] Every one of the 13 answers of the prompt v1.1 reruns (2026-11-29) wrote the route name there, and every page opened with the `sys_ux_app_route` sys_id (`tests/prompt-v1.1/RESULTS.md`). The experience overview is at `/now/builder/ui/experience/<sys_ux_page_registry sys_id>`. The settings are at `/now/builder/ui/experience-settings/<sys_ux_page_registry sys_id>`. [TEST]

The app configuration has 21 routes. The full `optional_parameters` of the route `edit` is `queryNoDomain,selectedElement,isHeadlessViewport,overrideVariantOpenedFrom,parentScreenId,parentElementId,selectedDataResource,selectedClientState,selectedClientScript,selectedFormFactor,selectedAlert,selectedTab`. [PDI]

### 2.4 The same chain in a public repository

One public repository holds a scoped workspace app. Its author built it in UI Builder in 2024 and recorded the steps on video. The scope is `x_1183263_servic_0`. The creation times of the records show which rows one step wrote. [GH] [VID pP9Tv6lFKTY 1:39]

| Step of the author | Rows with one shared creation time | Evidence |
|---|---|---|
| Create the experience | `sys_ux_page_registry` and `sys_ux_app_config`, in the same second | [GH] |
| (side effect) | `sys_security_acl` with the name `x.1183263.cafteria-management-workspace.*` and one `sys_security_acl_role` for `canvas_user`. Both have `sys_created_by` = `system`. They follow 2 to 3 seconds later. | [GH] |
| (side effect) | `sys_ux_page_property` rows `chrome_header` and `chrome_footer`, 8 seconds after the experience | [GH] |
| Create a page from scratch | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen` and `sys_uib_screen_test_values`, within 2 seconds | [GH] [VID Eg39zYa-w9I 1:52] |
| Add a variant | `sys_ux_macroponent`, `sys_ux_screen` and `sys_uib_screen_test_values`, within 1 second. No new route. No new screen collection. | [GH] [VID ws0r7SJjJvg 1:20] |
| Delete a variant | Tombstones for the same three rows. The route and the screen collection stay. | [GH] [VID ws0r7SJjJvg 3:58] |
| Add an audience to a variant | One `sys_ux_applicability_m2m_screen` row | [GH] [VID ws0r7SJjJvg 7:28] |

The repository agrees with our test on every table of the chain. [GH] [TEST]

The empty page differs in three fields. The 2024 page has `sys_ux_macroponent.form_factors` = `{}`. Its `layout`, `composition`, `data` and `internal_event_mappings` are empty strings. Its screen has `sys_ux_screen.disable_auto_reflow` = false. [GH] Our page from "Build responsive" has a filled `form_factors`, a filled `layout` and `disable_auto_reflow` = true. [TEST] The responsive choice may explain the difference. A newer release may explain it too. [UNSURE]

The first save with content changed five fields of that page: `composition`, `data` (now `[]`), `layout`, `internal_event_mappings` (now `{}`) and `required_translations`. `sys_mod_count` went from 0 to 1. [GH] The saved `layout` has `version` = `3.0.0`. [GH] Our 2026 page has `version` = `3.1.0`. [TEST]

## 3. Builder home

![The UI Builder home with its tabs, the search box and the Create button](../images/01-uib-home.jpg)

![The open Create menu: Experience, Component, Page collection, Controller, Preset and UI interaction.](../images/req-ch17a-01.jpg)

The tabs of the home are pages of one page collection named "UIB Homepage". Each tab is a `sys_ux_app_route` row with `extension_point` = "UIB Homepage". [PDI]

| `route_type` | `name` | `order` | `icon` | Scope of the row |
|---|---|---|---|---|
| `home` | Home | 0 | `home-outline` | `sn_ui_builder` |
| `recents` | Recents | 10 | `change-outline` | `sn_ui_builder` |
| `experiences` | Experiences | 20 | `window-dialog-outline` | `sn_ui_builder` |
| `components` | Components | 30 | `component-bundle-outline` | `sn_cmpnt_builder` |
| `page-collections` | Page collections | 40 | `documents-outline` | `sn_ui_builder` |
| `controllers` | Controllers | 50 | `database-outline` | `sn_cntrl_builder` |
| `preset` | Presets | 60 | `magic-outline` | `sn_preset_builder` |
| `interactions` | UI interactions | 70 | `spokes-outline` | `sn_interaction_bui` |

The home tabs are a working example of a page collection in a tab bar. Other applications add a tab by adding a route. [PDI]

![The open More menu on the home tab bar. At this window width it holds one entry, UI interactions.](../images/req-ch17a-02.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-HOME-001 | Open UI Builder | Open **All > Now Experience Framework > UI Builder**. You need the role `ui_builder_admin`. | No record changes. The builder is the experience with `sys_ux_page_registry.path` = `builder/ui`. | Query `sys_ux_page_registry` with `path=builder/ui`. | [DOC] [PDI] |
| F-HOME-002 | Home tab | Open the tab **Home**. It shows **Favorites**, **Recently opened** and **Resources**. Resources holds four cards: UI Builder overview, UI Builder quick start, UI Builder tutorial, Experience tutorial. A badge says "Made with UI Builder". | No record changes. The tab is the route `home` of the page collection "UIB Homepage". | Query `sys_ux_app_route` with `extension_point.name=UIB Homepage`. | [PDI] |
| F-HOME-003 | Recently opened cards | Read the cards under **Recently opened**. Click **View more** to see the full list. One video says the home shows up to five cards. | The list is in `sys_user_preference` `uib.recents`, for the author (test UIBS-23). The value is a JSON array. Each entry has `id`, `label`, `name`, `scope`, `updated`, `type` (`page`, `experience` and so on), `fields` `{mode, experienceId, routeId, screenId}`, `route` and `isFavorite`; an experience entry also has `path`. The row had 36 entries at the read. The builder deletes and inserts the row at each change. | Open two experiences, then reload the home. | [TEST] UIBS-23 [PDI] [VID NXf4ynzcjXU 4:08] |
| F-HOME-004 | Recents tab | Open the tab **Recents**. | No record changes. The tab is the route `recents`, `order` 10. The recent items are in `sys_user_preference` `uib.recents` (test UIBS-23, row F-HOME-003). | Query the route as in F-HOME-002. | [TEST] UIBS-23 [PDI] |
| F-HOME-005 | Experiences tab | Open the tab **Experiences**. The list has the columns **Title**, **URL path**, **Application** and **Created**. You can sort and filter the columns. | No record changes. The list reads `sys_ux_page_registry.title`, `.path`, `.sys_scope` and `.sys_created_on`. | Compare the list with a query on `sys_ux_page_registry`. The PDI has 154 rows. Four of them are our test experiences. | [PDI] |
| F-HOME-006 | Search experiences | Type in **Search experiences** on the Experiences tab. | No record changes. | Type a known title. | [PDI] |
| F-HOME-007 | List view or card view | Click one of the two view buttons at the top right of the Experiences tab. | `sys_user_preference` `uib.homepage.mode` = `card` or `list` (test UIBS-23). | Switch the view and reload. | [TEST] UIBS-23 [PDI] |
| F-HOME-008 | Which experiences the list shows | Create a `sys_ux_page_registry` row by hand without an Admin panel. A Quebec video says UI Builder does not list it. Set `admin_panel` to a `sys_ux_app_config` row. UI Builder then lists it. | `sys_ux_page_registry.admin_panel` and `.admin_panel_table`. On the PDI 141 rows point to `sys_ux_app_config`, 1 row points to `sys_aw_master_config` and 12 rows are empty. | Whether the rule still holds today: not yet observed [UNSURE]. The screenshot of the list shows Agent Workspace, whose admin panel is `sys_aw_master_config`. | [VID Akpc0xarW6s 18:19] [PDI] |
| F-HOME-009 | Components tab | Open the tab **Components**. One video says the tab appears only after a system property turns on the component builder. The speaker does not name the property. | No record changes. The tab is the route `components`, `order` 30, in the scope `sn_cmpnt_builder`. | Query the route as in F-HOME-002. | [PDI] [VID NVLiXXY1BDc 29:50] |
| F-HOME-010 | Page collections tab | Open the tab **Page collections**. It lists the page collections. | No record changes. The list reads `sys_ux_extension_point`. The PDI has 41 rows. | Compare with a query on `sys_ux_extension_point`. | [PDI] [VID sWBpJKOoWrs 22:01] |
| F-HOME-011 | Controllers tab | Open the tab **Controllers**. A controller is a data resource that holds data and event logic for a page. | No record changes. The tab is the route `controllers`, `order` 50, in the scope `sn_cntrl_builder`. | Query the route as in F-HOME-002. | [PDI] [VID sYM2By6l5yw 2:26] |
| F-HOME-012 | Presets tab | Open the tab **Presets**. A preset is a stored configuration that connects a component to a controller. | No record changes. The tab is the route `preset`, `order` 60, in the scope `sn_preset_builder`. | Query the route as in F-HOME-002. | [PDI] [VID NXf4ynzcjXU 4:56] |
| F-HOME-013 | More menu | Click **More** at the end of the tab bar. | The page collection has an eighth route, `interactions` ("UI interactions"), that is not a visible tab on our screenshot. The overflow of the tab bar depends on the window width. [PDI] In one capture the More menu held "UI interactions". [PDI] In another capture it held "Presets" and "UI interactions". [PDI] Test UIBS-23: at a window width of 1512 px the tabs were Home, Recents, Experiences, Components, Page collections, Controllers, Presets and More; More held only "UI interactions". Other widths were not tried. [UNSURE] | Open the menu and compare it with the route list. | [TEST] UIBS-23 [PDI] |
| F-HOME-014 | Global search | Type in the **Search** box at the top of the home. One video says it finds experiences and page collections. | No record changes. The table `sys_uib_search_facet` has one row, "Categories", with 14 items in `sys_uib_search_facet_item`. If the home search uses them: not yet observed [UNSURE]. | Search for a page collection name. | [PDI] [VID m0IgJA-F8ew 12:40] |
| F-HOME-015 | Favourites | Click the star button on a file. The home text says: "Mark files as favorites using the star button, for easy access." The file then shows under **Favorites**. | `sys_user_preference` `uib.favorites`, a JSON array with the same entry form as `uib.recents`. The same click also rewrites `uib.recents` with `isFavorite` true. Unstar gives `[]` (test UIBS-23). | Star one experience and check the Favorites block. | [TEST] UIBS-23 [PDI] |
| F-HOME-016 | Create menu | Click **Create** at the top right. Pick a type. Videos name **Experience**, **Page collection**, **Controller** and **Preset**. The builder also has routes for a component builder and a UI interaction builder. | Depends on the type. See F-EXP-001 and F-PC-001. On dev435256 the menu offers Experience, Component, Page collection, Controller, Preset and UI interaction. [PDI] The route `home` has an optional parameter `create`. | Open the menu and list the entries. | [VID NXf4ynzcjXU 4:56] [VID sYM2By6l5yw 2:26] [PDI] |
| F-HOME-017 | Create: Controller | Click **Create > Controller**. Add data resources, client scripts, properties and outputs. One video places this in a Yokohama store release. | Test UIBS-25: Create writes 3 rows: `sys_ux_controller`, `sys_ux_macroponent` with `category` `controller`, and `sys_uib_screen_test_values`. Chapter 8, section 8.7.2, has the fields. | See Chapter 8. | [TEST] UIBS-25 [VID K1cJ5m9NsFg 15:18] [VID m8g-rq7ycQs 20:07] |
| F-HOME-018 | Create: Preset | Click **Create > Preset**. | Test UIBS-25: Create writes 1 row, `sys_ux_component_preset` with `component` and `controller`. The dialog asks for Name, Component, Controller and Description. Chapter 8, section 8.7.2. | See Chapter 8. | [TEST] UIBS-25 [VID _-SpcwCjVpU 45:12] |
| F-HOME-019 | Create: Component | Open the Components tab or the Create menu. Open a component and click **Edit in original scope**. Edit it like a page. Save. Then clear the UI Builder cache. | Records: see Chapter 7 and catalogue B. The builder route is `component` with the field `componentSysId`. A coded component does not come from this builder. A command-line tool deploys it. The tool is `snc ui-component`, which runs the npm package `@servicenow/cli`. See Chapter 12 and F-SCOPE-012. | See catalogue B. | [VID NVLiXXY1BDc 32:00] [PDI] [NPM] |
| F-HOME-020 | Create: UI interaction | Open the UI interaction builder inside UI Builder. Videos call UI interactions a new construct beside declarative actions. | Records: see catalogue C. The builder route is `interaction` with the field `interactionSysId`. On dev435256 the entry points are Create > UI interaction and the home page tab UI interactions. [PDI] The builder opens there, but its canvas stays empty (section 8.8.1). [PDI] The canvas is still empty after the update to UI Builder 30.1.12. So the old version is not the cause. [PDI] The cause is a missing record: the builder asks for the `sn_diagram_builder_instance` row `9e5cf921436352109d3da2e285b8f22c`, and the row is not on the instance (chapter 10, section 10.5.6). [PDI] Final state: not seen on dev435256; cause: missing Diagram Builder records of `sn_ui_int_modals`. An update of the four apps and a "Repair Application" did not load the 36 records. [PDI] | See catalogue C. | [VID OJsgx_6z1oU 26:20] [PDI] |
| F-HOME-021 | Application picker | Click the application name at the top right. Pick an application. The docs say a change in UI Builder also changes the platform scope, and the reverse. | New records get `sys_scope` and `sys_package` of the picked application. They go to the current update set of that application. | Create an experience, then read `sys_update_xml` for the new rows. | [PDI] [DOC] [TEST] |
| F-HOME-022 | Update notice | Read the banner: "Update to the latest version of UI Builder in the ServiceNow Store to see new features." Click **Update** or close the banner. | No record changes seen. What **Update** opens: not yet observed [UNSURE]. | Look at the top of the home. We updated UI Builder to 30.1.12 on 2026-11-27 with `POST /api/sn_cicd/app/batch/install`, not with this button. `sys_store_app.update_available` still showed `true` after the update (chapter 16, section 16.9.7). [PDI] | [PDI] |
| F-HOME-023 | What's new | Click the What's new button in the header. It lists the new builder features for each version. | No record changes. | Click the button. | [VID PdfKkQXckoU 19:10] [VID eB1Kr7kp1_4 32:07] |
| F-HOME-024 | Help | Click the help icon in the header. A Utah video shows a fixed list of documentation links. | No record changes. | Click the icon. | [VID jK1PO0mlar4 34:50] |
| F-HOME-025 | Light or dark builder | Click the light and dark toggle in the header. | `sys_user_preference` `glide.ui.udc.theme.variant` (test UIBS-23). Dark = the sys_id of the `sys_ux_style` variant "Dark" (`b628a1d278730210f8771243c40be6be`). Light = the row with an empty value. The dialog says: "Choose a display mode to personalize your interface across builders." | Toggle and reload. | [TEST] UIBS-23 [VID s9lgAOYkCvg 25:44] [VID NXf4ynzcjXU 4:08] |
| F-HOME-026 | Create an application from the home | Click **Create app**. Pick a declarative path or a code path in Studio. This is from a Quebec video. | A scoped application that stays selected in the picker. Records: not yet observed [UNSURE]. | Not checked on a current release. | [VID Akpc0xarW6s 17:26] |
| F-HOME-027 | Build an experience with AI | Click **Get started** on the banner "Build an experience now with AI". Give a prompt or click **Try an example**. Click **Generate preview**. Refine the table, chart type, title, group by and name. Click **Regenerate preview**, then **Save and edit experience**. | A tabbed experience with a landing page, a filtered list page and a simple record page. The pages carry an "AI" tag. Records: not yet observed [UNSURE]. | Not checked. The feature needs Now Assist. | [VID 5c1Jn3ZhxgI 5:50] [VID 0BHBzarHrT8 10:10] |
| F-HOME-028 | Open UI Builder from a platform record | Open a `sys_ux_app_config` record. Click the related link **Open in UI Builder**. | No record change by the link itself. See F-SET-018 for the side effect of opening an experience. | Open the SOW app configuration record. | [VID i6YusOVasao 6:34] [VID 6AXWj4RRiSs 4:49] |
| F-HOME-029 | Open UI Builder from a running page | Right-click in a workspace. Pick **ServiceNow tools > Edit page > Open in UI Builder**. One video also shows a Chrome extension that does this. | No record change by the link itself. The builder has a route `redirect` with the optional parameters `baseId`, `pageSysId` and `screenId`. If the link uses that route: not yet observed [UNSURE]. | Not checked. | [VID _-SpcwCjVpU 49:14] [VID m8g-rq7ycQs 20:07] [PDI] |
| F-HOME-030 | UI Builder inside App Engine Studio | Open an experience from the application home in App Engine Studio. Use the full-screen toggle. | The same records as in UI Builder. | Not checked. | [VID cGVDIlO0oco 1:38] |

## 4. Create and configure an experience

![The dialog Create an experience](../images/10-create-experience-dialog.jpg)

The dialog shows a **URL preview** above the fields. It shows the fields **Name**, **App shell UI**, **URL path**, **Landing path** and **Roles**. The first four are mandatory. **Landing path** starts with `home`. **Roles** starts with `canvas_user`. [PDI]

### 4.1 App shell choices

The docs list five app shells. Each is a `sys_ux_macroponent` row with `category` = `chrome`. Four of them extend the fifth, "UXR Base Experience Shell". [DOC] [PDI]

| App shell | `sys_ux_macroponent.sys_id` | Scope | What the docs say it gives |
|---|---|---|---|
| Breadcrumb App Shell | `e341e22cc32e2010ea04a5a1d840dd02` | `sn_app_shell_aw` | Header, breadcrumb navigation and a primary navigation bar. For focused flows without multi-tasking. |
| Header App Shell | `9d9670b0c30320109fe6a0f89d40dd97` | `sn_header_appshell` | Header and user menu. Minimal navigation. |
| Portal App Shell | `1e3d29d9ff9c321033b2ffffffffffa2` | `sn_app_shell_aw` | Header and footer for a portal. |
| UXR Base Experience Shell | `76a83a645b122010b913030a1d81c780` | `sn_canvas_blank` | Base functions only. No visual components. |
| Workspace App Shell | `c276387cc331101080d6d3658940ddd2` | `sn_app_shell_aw` | Headers and footers for a workspace. Configurable Workspace uses it. |

The PDI has 154 registry rows. 60 use UXR Base Experience Shell and 31 use Workspace App Shell. Four of those 31 are our test experiences. 19 use ACE Unified Nav App Shell and 4 use Breadcrumb App Shell. [PDI] The PDI has more than 30 macroponents with `category` = `chrome`. The dialog offers only some of them. [PDI] Videos also name older or other choices: "Agent Workspace app shell", "Workspace core" and "UXR Blank App Shell". [VID z27BOcWKqQM 0:51] [VID Akpc0xarW6s 8:33] [VID 7oKVhkdLDqE 2:08]

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-EXP-001 | Create an experience | Click **Create > Experience**. Fill the dialog. Click **Create**. | One row each in `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl` and `sys_security_acl_role`. See section 2. A hand-made update set with these four rows, the two page properties of F-SET-018 and one page imported with 0 preview problems. The experience ran and opened in UI Builder. See Chapter 18, section 18.2.1. | Query `sys_update_xml` for the newest rows of the current update set. | [TEST] [DOC] |
| F-EXP-002 | Name | Type a name. The docs say users see it on the browser tab. | `sys_ux_app_config.name` and `sys_ux_page_registry.title` both get the name. | Query both tables by the name. | [TEST] [DOC] |
| F-EXP-003 | URL path | Type a path, or keep the path that UI Builder derives from the name. | `sys_ux_page_registry.path` holds the path with no prefix. The test value was `uibm-uib-scoped`. One public repository shows the derived form. The name "Cafteria Management Workspace" gave the path `cafteria-management-workspace`. The path is the name in lower case with hyphens. | Query `sys_ux_page_registry` with `path=<path>`. | [TEST] [GH] [VID O9wzfnGujvY 8:05] |
| F-EXP-004 | URL prefix by scope | Pick the application before you create the experience. | No field holds the prefix. The platform serves a row in an `x_<vendor>_<app>` scope at `/x/<vendor>/<path>/`. It serves a row in Global at `/now/<path>/`. The test URLs were `/x/906694/uibm-uib-scoped/` and `/now/uibm-uib-global/`. | Open both URL forms. The wrong prefix gives "The page you are looking for could not be found." Test UIBT-03 confirms `/now/` for a named global app. Test UIBT-80 confirms `/x/906694/<path>/` for a Fluent page in an `x_` scope. | [TEST] UIBT-03, UIBT-80 |
| F-EXP-005 | URL path must be unique | Give a path that exists. One video shows the platform form reject it with "Invalid insert". | No new row. The UI Builder dialog shows at once: "Another experience is using this URL path. Use a different URL path to proceed." **Create** stays disabled (test UIBS-11). | Try a second experience with the same path. | [TEST] UIBS-11 [VID i6YusOVasao 5:40] |
| F-EXP-006 | App shell UI | Pick one app shell in **App shell UI**. | `sys_ux_page_registry.root_macroponent` = the sys_id of the shell. The test used the Workspace App Shell. The field cannot change after the insert when the admin panel is a `sys_ux_app_config` row. The rule "Prevent app shell ui update" answers HTTP 403 (test UIBT-63). | Query `sys_ux_page_registry` and show `root_macroponent`. | [TEST] UIBT-63 [DOC] |
| F-EXP-007 | App shell: Breadcrumb App Shell | Pick **Breadcrumb App Shell**. | The builder writes `root_macroponent` = `e341e22cc32e2010ea04a5a1d840dd02` and `parent_app` = `c86a62e2c7022010099a308dc7c26022` (test UIBS-11). Other rows: one `sys_ux_app_config` and the ACL `now.<path>.*`. Nothing else at Create. | Create one and read `sys_update_xml`. | [TEST] UIBS-11 [DOC] [PDI] |
| F-EXP-008 | App shell: Header App Shell | Pick **Header App Shell**. | The builder writes `root_macroponent` = `9d9670b0c30320109fe6a0f89d40dd97` and `parent_app` = `c4b650c2c702201072b211d4d8c260a4` (test UIBS-11). Other rows: one `sys_ux_app_config` and the ACL `now.<path>.*`. | As F-EXP-007. | [TEST] UIBS-11 [DOC] [PDI] |
| F-EXP-009 | App shell: Portal App Shell | Pick **Portal App Shell**. The experience opens outside the Unified Navigation frame, as one video says. | `root_macroponent` = `1e3d29d9ff9c321033b2ffffffffffa2`. Test UIBT-13 wrote this value. The experience renders and opens in UI Builder. Exported apps hold `b66bf1075b31101016fd7c1bf481c7a7`, "Portal App Shell (Deprecated)", in this field. "Portal App Shell (Deprecated)" also renders and opens in UI Builder. On a Table API insert the instance filled `parent_app` with "UXR Base Unified App" (`c4b650c2c702201072b211d4d8c260a4`) for both portal shells. The dialog writes the same two values: `root_macroponent` = `1e3d29d9ff9c321033b2ffffffffffa2` and `parent_app` = `c4b650c2c702201072b211d4d8c260a4` (test UIBS-11), plus one `sys_ux_app_config` and the ACL. | As F-EXP-007. Test UIBT-13 wrote the experience by Table API. Test UIBS-11 used the dialog of UI Builder. | [TEST] UIBT-13, UIBS-11 [DOC] [PDI] [VID rK7JuNJrLEw 49:55] |
| F-EXP-010 | App shell: UXR Base Experience Shell | Pick **UXR Base Experience Shell**. | `root_macroponent` = `76a83a645b122010b913030a1d81c780`. Test UIBT-13 wrote this value. The experience renders and opens in UI Builder. The dialog writes this value and `parent_app` = `c86a62e2c7022010099a308dc7c26022` (test UIBS-11), plus one `sys_ux_app_config` and the ACL. With that `parent_app` the user sees the platform header and below it only the page, with no tabs and no side menu (test PONDLIGHT; chapter 3, section 3.4). | As F-EXP-007. Test UIBT-13 wrote the experience by Table API. Test UIBS-11 used the dialog of UI Builder. | [TEST] UIBT-13, UIBS-11 [TEST PONDLIGHT] [DOC] [PDI] |
| F-EXP-011 | App shell: Workspace App Shell | Pick **Workspace App Shell**. The docs say the landing path then shows `home` by itself. | `root_macroponent` = `c276387cc331101080d6d3658940ddd2`. `parent_app` = `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell). | Query the registry row. | [TEST] [DOC] |
| F-EXP-012 | App shell cannot change later | Look for an app shell field on a saved experience. UI Builder 30.1.12 has none after Create (test B1-16). The Experience settings page has no such field. The overview shows "App shell: Workspace App Shell" as plain text. Two older videos say the field locks or the change does not take effect. | No change. The only other path is the platform form of `sys_ux_page_registry`, and the rule of F-EXP-006 refuses an update there. | Open the Experience settings and the overview. The platform form was not tried in test B1-16. | [TEST] B1-16 [VID Akpc0xarW6s 21:54] [VID k8ORDYeI7fQ 1:48] |
| F-EXP-013 | Landing path | Keep `home` or type another path. The docs say you must create a page with a matching path. | `sys_ux_app_config.landing_path`. The field is mandatory and its default is `home`. | Query `sys_ux_app_config` by name. | [TEST] [DOC] [PDI] |
| F-EXP-014 | Landing path with no matching page | Open the experience URL before a page with that path exists. Videos show "Page not found". | No record. | Open `/now/<path>/` for a new experience with no pages. Tests UIBT-01 and UIBT-03 confirm this on UI Builder 30.1.12. The browser goes to `/<landing_path>` and shows "Page not found". The page title is "Not found | <experience>". The text "No content available" belongs to an empty page (F-PAGE-014). | [TEST] UIBT-01, UIBT-03 [VID O9wzfnGujvY 23:25] [VID Y8gfGxmj-zM 12:12] |
| F-EXP-015 | Roles | Add or remove roles in **Roles**. The docs say an empty field opens the experience to all logged-in users. Test UIBT-09: an experience with no route ACL at all needs `canvas_user` or one of three App Engine Studio roles. A refusal shows "Access Denied" with HTTP 200. | One `sys_security_acl` row: `type` = `ux_route` (sys_id `b9eb8a1b873303002941b53046cb1234`), `operation` = read, `decision_type` = allow, `admin_overrides` = true, `advanced` = false, `active` = true. One `sys_security_acl_role` row for each role. One public repository has the same values, with `local_or_existing` = Local and `sys_created_by` = `system`. The create step wrote that ACL, not the author. A generator that writes the experience as rows must write the ACL and the role row too. | Query `sys_security_acl` with `type.name=ux_route^nameSTARTSWITH<prefix>.<path>`. Public repositories show the same pattern, such as `now.conference-notes.*`. Test B1-16 saw it again on UI Builder 30.1.12: Create wrote `now.uibm-s16.*` with `canvas_user`, by `system`, 9 seconds later. | [TEST] B1-16 [DOC] [GH] |
| F-EXP-016 | Name of the route ACL | Nothing to do. UI Builder names the ACL. | Scoped: `x.906694.uibm-uib-scoped.*`. Global: `now.uibm-uib-global.*`. The form is `<prefix>.<path>.*`, with dots in place of slashes. A business rule on `sys_ux_app_route` shows how the platform builds the prefix. It splits the scope name at `_`. A first part `x` gives `x.<second part>`. All other scope names give `now`. Exception: a second part `sn` or `snc` gives `now`. One repository fits the exception: scope `x_snc_bam_you_i_0` has `now.conference-notes.*`. One Share file does not fit: scope `x_snc_agentpad` has `x.snc.agent-scratchpad.*` [UNSURE]. A second scoped repository fits the main rule: `x.1183263.cafteria-management-workspace.*`. The full rule is in Chapter 18, section 18.7.8. This row is the main row for F-WSP-002. An import test confirms the scoped form for a hand-made ACL. The ACL `x.906694.uibm-it-1s.*` served the page at `/x/906694/uibm-it-1s/home`. The Global form `now.uibm-it-1.*` served `/now/uibm-it-1/home`. | Query `sys_security_acl.name`. Test before you generate for an `x_snc_` scope. Test UIBT-23-XML imported the Global form `now.uibm-t23x.*` in an update set. Test UIBT-80 installed the scoped form `x.906694.uibm-t80.*` with a Fluent `Acl()`. | [TEST] UIBT-23-XML, UIBT-80 [PDI] [GH] [SHARE] |
| F-EXP-017 | Empty roles | Remove all roles and create the experience. | UI Builder still writes the ACL `now.<path>.*`, with no `sys_security_acl_role` row (test UIBS-11). On the Portal App Shell experience the platform then made the ACL scripted, with an `isLoggedIn()` script. Test UIBT-200: a logged-in user with no role passed the route check on four such experiences. A guest went to the login page. So the experience is open to every logged-in user. | Create one with no roles and read `sys_update_xml`. Open it as a user with no role and as a guest. | [TEST] UIBS-11, UIBT-200 [DOC] |
| F-EXP-018 | Notice after create | Read the message after **Create**. One 2026 video shows a message that UI Builder created basic access controls. | The ACL rows of F-EXP-015. | Read the message. | [VID hQPiCLRBzz0 0:00] |
| F-EXP-019 | Application and update set | Pick the application before you click **Create**. | Scoped rows have `sys_scope` = `sys_package` = the application sys_id. Global rows have `sys_scope` = `sys_package` = `global`. All rows go to the "Default" update set of that application. | Read `sys_update_xml.update_set` for the new rows. | [TEST] |
| F-EXP-020 | Create directly in Global | Set the picker to **Global** and create an experience. UI Builder showed no warning. | The same tables as in a scope. | See F-EXP-019. | [TEST] |
| F-EXP-021 | Open the new experience | Click **Open experience** after the create. | On the first open UI Builder writes two `sys_ux_page_property` rows: `chrome_header` and `chrome_footer`. See section 2.1. | Query `sys_ux_page_property` with `page=<registry sys_id>`. | [TEST] [VID TyFm1DI_8qE 0:05] |
| F-EXP-022 | Parent application | Nothing to do. UI Builder sets it. In test UIBT-63 a portal shell experience with an empty value loaded with its theme and its logo, on UI Builder 30.1.12 on dev435256. The upgrade test of 2026-11-28 loaded it 51 times with a hard reload: 0 loads were blank. A copy with a parent app was blank on 0 of 51 loads too. Limits: `admin` only, a warm cache, one text component. One video says that old Portal App Shell experiences with an empty value show a blank page on refresh. Its fix is to set "UXR Base Unified App". A forum post relays the problem record PRB1625935 with the same fault, on about 2 loads in 10 [COMM] (Chapter 16, section 16.9.6). The video and the problem record may be out of date. | `sys_ux_page_registry.parent_app` points to a `sys_ux_app` row. Our test rows got "Unified Navigation app shell" (`c86a62e2c7022010099a308dc7c26022`). The PDI also has a `sys_ux_app` row named "UXR Base Unified App" (`c4b650c2c702201072b211d4d8c260a4`). | Query `sys_ux_page_registry.parent_app`. Test UIBT-13 sent no `parent_app` in a Table API insert. The instance filled "UXR Base Unified App" for both portal shells and for the UXR shell. Test UIBT-63 saw the same fill for the Workspace App Shell. The rule is "Enforce default parent app on creation". It runs before insert only, so a later PATCH to empty stays. With "UXR Base Unified App" the page had no frame and no styles. A Workspace App Shell experience with an empty `parent_app` was still served inside the Unified Navigation frame. | [TEST] UIBT-13, UIBT-63 [PDI] [COMM] [VID 2EV9klT590g 9:36] |
| F-EXP-023 | Create an experience by hand | Open **Now Experience Framework > Experiences** and click **New**. Fill **Title**, **App shell UI** and **URL path**. In **Admin panel** create a new UX App Configuration with **Name** and **Landing path**. Refresh UI Builder. | One `sys_ux_page_registry` row and one `sys_ux_app_config` row. The videos state no ACL and no page property. | Query both tables. Test UIBT-01 wrote the rows of a new experience by Table API. They equal the builder-made rows apart from names and ids. UI Builder opens the experience. | [TEST] UIBT-01 [VID 7oKVhkdLDqE 2:08] [VID Akpc0xarW6s 18:19] |
| F-EXP-024 | Public routes JSON | Fill the field **Auth Routes** on the experience record. Videos say it sends `/login` and `/logout` to pages. One speaker types the keys `login`, `logout` and a third key for a forgotten password. No video shows readable values. | `sys_ux_page_registry.auth_routes` (type json). The value is a flat map from a key to a route path. 13 rows on the PDI have a value. Samples: `{"custom404": "404", "custom403": "403"}` (Creator Studio), `{"custom404": "page-not-found"}` (Asset Workspace) and `{"login":"login"}` (Diagram Builder). One row holds the plain text `admin`. The key `logout` is not on the PDI [UNSURE]. Our two UI Builder experiences have the field empty. Test UIBT-142 set `custom404`, `custom403` and `login` to route names on a Workspace App Shell experience. No page was swapped: the standard "Page not found", "Access Denied" and login redirect stayed. Only the text "Log in" appeared on the public page. The field is not what makes a page public (chapter 15, section 15.10.3). [TEST] Test UIBT-207 set `{"custom404":"notfound","custom403":"denied","login":"signin"}` on a Portal App Shell experience. All three keys work there. An unknown URL shows the page of the route `notfound`. A refused route shows the page of the route `denied`. A guest lands on the route `signin`. Each value is a route name of the same experience. The Workspace App Shell ignores the field (chapter 15, section 15.10.2). [TEST] | Query `sys_ux_page_registry` with `auth_routesISNOTEMPTY`. | [PDI] [TEST] UIBT-142, UIBT-207 [VID V-wu7gaAzuc 7:34] [VID i6YusOVasao 4:00] |
| F-EXP-025 | Show the experience in the Workspaces menu | Open the experience record. In the related list **UX Application Category M2Ms** click **New**. Set **Experience category** = Workspace. Set **Order** if you want a position. Log out and in. | One `sys_ux_registry_m2m_category` row: `page_registry`, `experience_category` = `afb4e3e173322010f0ca1e666bf6a726` (Workspace), `order`. UI Builder does not write this row. The repository of the first video holds the row with `order` = 500. The author made it about 3 minutes after the experience. This row is the main row for F-WSP-013. | Query `sys_ux_registry_m2m_category` with `page_registry=<sys_id>`. Test UIBT-11 wrote the row by Table API with `order` = 500. The menu of the running session did not list the experience. A new session listed it. So the one row is enough, and the menu of a running session is stale. The menu also filters by route access. | [TEST] UIBT-11 [VID pP9Tv6lFKTY 2:32] [VID rYC-uvFaa_8 29:55] [PDI] [GH] |
| F-EXP-026 | Experience categories | Pick **Workspace** or **Portal** in the category row. | `sys_ux_experience_category` has two rows, Workspace (`afb4e3e173322010f0ca1e666bf6a726`) and Portal (`e1015c1e737a2010f0ca1e666bf6a78c`). Nine experiences on the PDI use Workspace. Two of the nine are test workspaces from our ServiceNow SDK tests. None uses Portal. | Query `sys_ux_experience_category`. | [PDI] |
| F-EXP-027 | Workspace from App Engine Studio | Add an experience of type **Workspace** in App Engine Studio. Give name, roles, primary table and secondary tables. | A landing page, a list page and record pages. Records: see catalogue C. Not yet observed [UNSURE]. | See catalogue C. | [VID cGVDIlO0oco 6:02] [DOC] |
| F-EXP-028 | Portal from App Engine Studio | Add an experience of type **Portal** in App Engine Studio. Give name, roles and description. | About ten wired pages, as one video says. Records: not yet observed [UNSURE]. | Not checked. | [VID cGVDIlO0oco 1:38] [VID U0ypBJ72syQ 16:07] |
| F-EXP-029 | Limit: service portals | Try to open a base system service portal, such as Employee Center. | The docs say UI Builder cannot build or configure these portals. | Not applicable. | [DOC] |
| F-EXP-030 | Other app shell rows | Read the list in **App shell UI**. On the platform form you can pick any `chrome` macroponent. | `root_macroponent` = the sys_id. Rows on the PDI: UXR Base Unified AppShell `aededa80c782201072b211d4d8c2604c`, UXR Base Experience Shell - Advanced `47bcb58553030110aab9ddeeff7b12c2` (Global), Unified Navigation App Shell `f51912f4c700201072b211d4d8c26010`, ACE Unified Nav App Shell `7045b717532d411033cdddeeff7b1275`, ACE Base App Shell `f159bde9eb64011090fa99602a5228cc`, UIB App Shell `eedc857bc3f8551047538b5b2840dd64`, UIB Blank AppShell `5d403590935531100e48ebde64891887`, Playbook App Shell `64f1d8fbc3ca201098c960bc0eba8fe3`, Portal App Shell (Deprecated) `b66bf1075b31101016fd7c1bf481c7a7`, UXR Blank AppShell (DEPRECATED) `fee17a0f5b130010b913cbd59b81c7c2`. The other `chrome` rows are shells of single products, such as Form Builder App Shell and Workflow Studio Appshell. The create dialog of UI Builder 30.1.12 lists exactly five shells: Breadcrumb App Shell, Header App Shell, Portal App Shell, UXR Base Experience Shell and Workspace App Shell (test UIBS-11). | Query `sys_ux_macroponent` with `category=chrome`. | [TEST] UIBS-11 [PDI] |

## 5. Experience overview and experience settings

![The experience overview with the pages and their variants](../images/03-experience-pages-variants.jpg)

The overview of an experience shows five facts at the top: **URL path**, **Application scope**, **App shell**, **Roles** and **Find and fix issues**. Below them is the list **Pages**. Each page row opens to show its variants. [PDI]

![The General section of the SOW experience settings. The settings are one long scrolling page. A banner says "Different application scope".](../images/req-ch17a-03.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-SET-001 | Experience overview | Click an experience on the Experiences tab. | No record change by the view itself. See F-SET-018 for one side effect. The builder route is `experience` with the field `experienceId`. | Open Service Operations Workspace. | [PDI] [VID jK1PO0mlar4 27:15] |
| F-SET-002 | URL path link | Click the link under **URL path**, such as `/now/sow/`. It opens the running experience. | No record changes. | Click the link. | [PDI] |
| F-SET-003 | Roles on the overview | Read the role chips under **Roles**. The SOW overview shows `sn_sow.sow_user`. | The chips come from `sys_security_acl_role` rows of the `ux_route` ACL `now.sow.*`. Right after our create the overview showed "No roles found". Test UIBT-F3 found the cause for a Global experience: the builder writes the ACL pair 8 to 11 seconds after the registry row, and the Roles field is read one time when the page opens. A reload shows the role. One video says UI Builder shows no roles for a new experience; this timing can explain it. No role field exists on `sys_ux_page_registry` or `sys_ux_app_config`. The ACL is the only place. The import tests show the same for scoped experiences. A hand-made experience in scope `x_906694_tt10` shows "No roles found", although its ACL and its `canvas_user` row exist. The builder-made scoped experience `uibm-uib-scoped` shows the same text. A hand-made Global experience shows its role `canvas_user`. Test UIBT-112 found the cause for scoped experiences: UI Builder looks up the ACL name `now.<path>.*` in every scope, and the working name there is `x.<company code>.<path>.*`. So the Roles label is wrong for `x_` scope pages in both directions [TEST]. | Query `sys_security_acl_role` with `sys_security_acl.name=now.sow.*`. Tests of 2026-11-27 on UI Builder 30.1.12 add three cases. An experience written by Table API with no ACL shows "No roles found". An ACL pair that came in by update set commit shows `canvas_user` (test UIBT-23-XML). A pair made by a Fluent `Acl()` in an `x_` scope shows "No roles found" (test UIBT-80). | [PDI] [TEST] UIBT-23-XML, UIBT-80, UIBT-F3 [GH] [VID ws0r7SJjJvg 1:01] |
| F-SET-004 | Scan all issues | Click **Scan all issues** under **Find and fix issues**. | Test UIBS-20: the page stays. One `POST /api/now/v1/batch` runs. The block then shows counts, "Errors: 1 / Warnings: 1", and a link **See more**. The button does not open the builder route `experience-assistant`. **See more** does: `/now/builder/ui/experience-assistant/<sys_ux_page_registry sys_id>`, a page named "Find and fix issues". The checks are diagnostic rules. See F-SET-035 to F-SET-037 and section 5.1. The scan result was not the same as the editor panel: it left out the Performance warning of a data resource, and it did not apply a dismissal made in the editor. Which rule rows the scan runs was not read [UNSURE]. | Click the button on a test experience. Then query `sys_ux_diagnostic_rule_dismiss` for new rows. | [TEST] UIBS-20 [PDI] [VID NXf4ynzcjXU 10:40] |
| F-SET-005 | Switch experience | Click the **Experience** drop-down beside the title. Pick another experience. | No record changes. | Use the drop-down. | [PDI] [VID cHo_uWPeoec 13:00] |
| F-SET-006 | Search and filter pages | Type in **Search** above the page list. Or click a type chip: **All**, **Dashboard**, **Knowledge base**, **Landing**, **List** or **Record**. | No record changes. | Click **Landing** in SOW. The page Home has the type Landing. | [PDI] |
| F-SET-007 | Page row | Read a page row: **Name** with the variant count, **URL path**, **Type** and **Modified**. A required parameter shows in braces, such as `/impacted-locations/{sysId}`. | `sys_ux_app_route.name`, `.route_type` and `.fields`. | Query `sys_ux_app_route` with `app_config=<sys_id>`. | [PDI] |
| F-SET-008 | Variant rows | Open a page row. Read **Variant**, **Order**, **Audiences**, **Conditions** and **Modified**. An inactive variant has the badge **Inactive**. | `sys_ux_screen.name`, `.order`, `.active`, `.screen_condition`. The audience count is the number of `sys_ux_applicability_m2m_screen` rows. SOW Home shows the orders 50, 100, 200, 1000 and 2000. | Query `sys_ux_screen` with `screen_type=<sys_id>^ORDERBYorder`. | [PDI] |
| F-SET-009 | Compare variants | Use the open page row to compare the order of all variants. | No record changes. | See F-SET-008. | [VID lOoVB0NFNCc 2:29] |
| F-SET-010 | Page collections on the overview | Scroll to the end of the overview. One video says the overview lists the page collections of the experience there. | No record changes. | Not seen on our screenshot. Test UIBS-16: the overview of one Workspace App Shell experience has the block "Pages" only, also after a page of it used a page collection. The video may be out of date [UNSURE]. | [TEST] UIBS-16 [VID jK1PO0mlar4 27:15] |
| F-SET-011 | Open experience settings | Click **Experience settings** on the overview. Older releases call it **View experience settings** or **Edit experience settings**. | No record changes. The builder route is `experience-settings`. | Click the button. | [PDI] [VID k8ORDYeI7fQ 6:38] |
| F-SET-012 | Editor and Settings toggle | In a page, click **Editor** or **Settings** in the header. The tooltip on Settings says "Open experience overview". | No record changes. The main row is F-EDT-001 in catalogue B. | See the screenshot in section 8. | [PDI] [VID PXdy7tXHAR8 1:40] |
| F-SET-013 | General: title | Change the title in **General**. | The builder writes `sys_ux_page_registry.title` only. `sys_ux_app_config.name` does not change (test UIBS-12). The Save bar is at the bottom of the settings page, out of view until you scroll. | Change it and query both tables. | [TEST] UIBS-12 [DOC] [VID RbqigIfpbPE 0:00] |
| F-SET-014 | General: description | Change the description in **General**. | The builder writes `sys_ux_app_config.description` (test UIBS-12). | Change it and read `sys_update_xml`. | [TEST] UIBS-12 [DOC] |
| F-SET-015 | General: URL path | Change the URL path in **General**. | The builder writes `sys_ux_page_registry.path` (test UIBS-12). In this test it did NOT rename the route ACL: `now.uibm-t1c-uxr.*` kept its name and `sys_mod_count` 0, 10 seconds and 6 minutes after the change to `uibm-t1c-uxr2`. The read of the rule "Update Ux Route ACLs" and test UIBT-104 show a rename for another case: a Table API `PATCH` of `sys_ux_app_route.route_type`, with a route-level ACL. The cause of the builder result is not proven [UNSURE]. Chapter 15, section 15.4.2, has both findings. Rename the ACL yourself after a path change. | Change it and query the ACL name. | [TEST] UIBS-12 [DOC] [VID jPsoEgePh_I 7:19] |
| F-SET-016 | Landing path | Pick an existing page in **Landing path** and save. | The control is a dropdown of the pages. The builder writes `sys_ux_app_config.landing_path` = the `route_type` of the picked page (test UIBS-12). A rename of the landing page in page settings does not update the field; the dropdown then shows empty. | Query `sys_ux_app_config.landing_path`. | [TEST] UIBS-12 [VID O9wzfnGujvY 23:56] [VID jPsoEgePh_I 7:19] |
| F-SET-017 | Roles and access controls | Change the roles in the settings. Click **Open access controls** to see the ACL. | In UI Builder 30.1.12 the settings page cannot change roles (test UIBS-12). It shows them as text ("No roles found" or a role pill) with the link **Open access controls**, which opens the ACL list. So the builder writes nothing here; change the `sys_security_acl_role` rows on the ACL. The videos show an older form and may be out of date. | Query `sys_security_acl_role` for the ACL. | [TEST] UIBS-12 [VID MM24xvPPTD8 0:50] [VID NXf4ynzcjXU 8:12] |
| F-SET-018 | Side effect of opening an experience | Open any experience that has no `chrome_header` or `chrome_footer` property. | UI Builder writes the missing default rows into the application that the picker shows. Opening SOW with the picker on TT10 Scoped Test wrote a `chrome_footer` row in the scope `x_906694_tt10` on the SOW registry row. | Query `sys_ux_page_property` with `page=<SOW registry sys_id>^name=chrome_footer`. Opening a generated experience that holds both rows wrote nothing. The write tests of 2026-11-27 checked this on more than 35 pages. | [TEST] UIBT-50 |
| F-SET-019 | Advanced settings | Click **Advanced settings** in **General**. It opens the platform record. | No record changes. The record is the `sys_ux_page_registry` row. It has the related lists **UX Page Properties** and **UX Application Category M2Ms**. | Click the link. | [DOC] [VID FPH6RTC0P7c 0:48] |
| F-SET-020 | Open app config | Click **Open app config** in the experience settings. | No record changes. The record is the `sys_ux_app_config` row. It has the related list **UX App Routes**. | Click the link. | [DOC] [VID sU6qnKndb0o 13:00] |
| F-SET-021 | Branding and theming | Open **Branding and theming**. Pick a theme or create one. The docs say the Polaris theme applies by default. | Theme records: see Chapter 11. Exported apps show the row for a theme. It is one `m2m_app_config_theme` row: `ux_app_configuration` = the `sys_ux_app_config` row, `theme` = the `sys_ux_theme` row and `order` = 0. `applicability` is empty for a workspace. Two samples have the audience "Public" there. One repository points `theme` at the platform row "Base Agent Workspace theme" (`c012213bc39b10101d590cf06e40dd32`). One Share file has 3 such rows. Two have a theme and one has an empty `theme` [GH] [SHARE]. Which click wrote these rows is not shown. One public repository has a `m2m_app_config_theme` row with `ux_app_configuration` set, `order` = 0 and an empty `theme`. So the row can exist with no theme. See F-SET-039. Test B1-16: a Save of the settings page deletes this row and inserts a new one when its `theme` is empty. Test UIBT-F1: a row that holds a theme is not touched by a Save. In UI Builder 30.1.12 the section has no theme picker (tests UIBS-12 and UIBT-F1). It shows the theme as grey read-only text ("Coral") with a button **Theme Builder**. The note says: "Changing the theme will impact all experiences that share the same app shell. Go to Theme Builder to make changes." This is the same on the Workspace App Shell and on the UXR Base Experience Shell. So the builder settings page writes no picked theme. Theme Builder was not opened in these tests. | Query `m2m_app_config_theme` with `ux_app_configuration=<sys_id>`. | [DOC] [GH] [SHARE] [TEST] B1-16, UIBS-12, UIBT-F1 [VID Akpc0xarW6s 26:41] |
| F-SET-022 | Side navigation | Open **Side navigation**. Click **Add**. Pick the page (**URL path**), an **Icon**, a **Label** and a **Group** (Top or Bottom). The docs allow up to seven pages. | One `sys_ux_page_property` row with `name` = `chrome_toolbar` and `type` = `json`. Test B1-16 observed the write on UI Builder 30.1.12. The Save that adds the first item creates the row. Each item has `id`, `label`, `icon`, `routeInfo.route`, `group`, `order` and four empty objects: `badge`, `presence`, `availability` and `viewportInfo`. The `id` is the route. The first item gets `order` = 100. `routeInfo.route` equals `sys_ux_app_route.route_type`. The platform fills `required_translations` with the labels. One public repository holds the same shape from 2024 for two items; section 5.2 shows that JSON. The SOW value is an array of the same shape. | Query `sys_ux_page_property` with `page=<sys_id>^name=chrome_toolbar`. | [TEST] B1-16 [DOC] [PDI] [GH] [VID gsV8oXPJ79U 6:49] [VID pZD_ClasOGc 1:31] |
| F-SET-023 | `chrome_toolbar` must have the type `json` | Check **Type** on the property record. The rule is safe: the type must be `json`. | `sys_ux_page_property.type` = `json`. UI Builder 30.1.12 writes `json`, and the side navigation showed at once (test B1-16). So the defect is not present in 30.1.12. A 2024 repository shows `json` too. Two old videos show a defect: UI Builder wrote the type `string`, and the navigation showed only after a change to `json`. Catalogue C states the same rule in F-WSP-025. | Check `type` after the first item. | [TEST] B1-16 [GH] [VID z27BOcWKqQM 6:31] [VID BU79zq1-L6g 21:11] |
| F-SET-024 | Advanced side navigation settings | Click **Advanced side navigation settings**. Edit the JSON on the platform record. | `sys_ux_page_property.value` of `chrome_toolbar`. | Open the property record. | [DOC] [VID FPH6RTC0P7c 1:46] |
| F-SET-025 | Notifications | Tick **Turn on notifications**. **Advanced settings** opens the `chrome_header` property row on the platform. | `chrome_header.privatePage.notificationsEnabled`. The first settings Save adds the key with the value `false`. The tick sets it to `true`. No other row changes, and no `chrome_notification_uiRoute` row is written (test B1-16). SOW has the key true and also the property `chrome_notification_uiRoute`. | Tick, save and read `chrome_header`. | [TEST] B1-16 [DOC] [PDI] [GH] |
| F-SET-026 | Global search | Tick **Show global search**. A picker **Search source** then shows; its default is "Service Portal Default Search Application". **Advanced settings** opens the `chrome_header` property row on the platform. | The tick sets `chrome_header.privatePage.searchEnabled` = true. It puts the sys_id of the search source, a `sys_search_context_config` row, into `globalSearchDataConfigId`. The `type` of that row is `string`. Before the tick the value is the four-letter text `null`; the first settings Save creates the row that way. No `global_search_configurations` row is written (test B1-16). SOW has both properties. | Tick, save and compare `chrome_header` and `globalSearchDataConfigId`. Test UIBT-10 wrote `privatePage.searchEnabled` = true by Table API; on the Portal App Shell (Deprecated) the search box showed. In test B1-16 the header of a Workspace App Shell experience showed the search icon. | [TEST] B1-16, UIBT-10 [DOC] [PDI] [GH] |
| F-SET-027 | Configure alerts | For each alert type set **Auto-dismiss** and **Timeout (seconds)**. The timeout field shows only for a ticked type; its default is 5. The docs say a setting on one event overrides this setting. | The first settings Save creates `alert_auto_dismiss_config`. Its `type` is `string`, but the value is JSON. The JSON has `alertTypes` with `enabled` and `timeout` for each type, and `showTimer`. The types are `critical`, `high`, `moderate`, `warning`, `info`, `positive` and `low`. A tick sets `enabled` = true for that type and `showTimer` = true. The same Save creates `auto_expand_now_alert_message` (boolean, `false`). SOW has the same shape (test B1-16). | Query `sys_ux_page_property` with `name=alert_auto_dismiss_config`. | [TEST] B1-16 [DOC] [PDI] [VID WLZoI1XLHSs 20:20] |
| F-SET-028 | Utilities tab | Open the tab **Utilities**. A San Diego video shows four tabs: General, Branding and theme, Side navigation and Utilities. Utilities holds notifications and global search. | See F-SET-025 and F-SET-026. | On dev435256 the settings are one scrolling page with no tabs. [PDI] The sections are General, Configure alerts, Branding and theming, Side navigation, Notifications and Global search (test B1-16). [PDI] [TEST] | [VID k8ORDYeI7fQ 6:38] [VID z27BOcWKqQM 4:55] |
| F-SET-029 | Add a page property by hand | Open the experience record. In **UX Page Properties** click **New**. Fill **Name**, **Type** and **Value**. One video adds `chrome_tab` this way, with **Type** `json`. | One `sys_ux_page_property` row: `page` (mandatory), `name`, `type` (default `string`), `value`, `order` (default 1000), `unique_name`. The table also has `choices`, `description`, `route`, `suffix` and `required_translations`. The types are `string`, `boolean`, `integer`, `choicelist`, `json` and `short_string`. One public repository holds two rows that the author made this way: `chrome_tab` (`json`) and `listConfigId` (`string`). Section 5.2 shows the `chrome_tab` value. The platform filled `required_translations` on insert from the labels inside the JSON. Both rows got the same `unique_name` pattern as the rows that UI Builder wrote. | Query `sys_ux_page_property` with `page=<sys_id>`. | [PDI] [DOC] [GH] [VID fDQNly4iVg0 9:45] [VID YKHqQ7Rm-Wo 1:11] |
| F-SET-030 | Page property for one route | Fill **Route** on a page property. One video uses a second `chrome_header` row to hide the search box on one page. | `sys_ux_page_property.route` points to a `sys_ux_app_route` row. 8 of 447 rows on the PDI use it. | Query `sys_ux_page_property` with `routeISNOTEMPTY`. | [PDI] [VID 3KDrbJK25FA 34:23] |
| F-SET-031 | Suffix on a page property | Fill the field shown as "suffix". Three videos fill it with the same text as the name. | `sys_ux_page_property.suffix` exists. One public repository has six properties. The four rows that UI Builder wrote have an empty `suffix`. The two rows that the author made on the form have `suffix` = `name`. All six have the same `unique_name` pattern, so the suffix did not change `unique_name`. Another repository has a builder row with `suffix` = `chrome_toolbar`. So both forms are valid. Its effect at run time: not yet observed [UNSURE]. | Query `sys_ux_page_property` and show `name`, `suffix` and `unique_name`. | [PDI] [GH] [VID vAF0j2it14U 5:41] [VID YKHqQ7Rm-Wo 6:01] |
| F-SET-032 | Settings are read-only in another scope | Open the settings while the picker shows a different application. | The docs say the settings are then read-only. | Open the SOW settings with another application selected. | [DOC] |
| F-SET-033 | Disable auto reflow for the experience | Open the app configuration record. Tick **Disable Auto Reflow**. Reflow stacks the layout at high zoom. | `sys_ux_app_config.disable_auto_reflow`. UI Builder wrote false at create. | Query `sys_ux_app_config.disable_auto_reflow`. | [DOC] [TEST] |
| F-SET-034 | Other app configuration fields | Open the app configuration record. | `sys_ux_app_config.icon`, `.custom_icon`, `.default_route_type`, `.prefetch_limits` and `.encode_query_string` exist. We know no UI Builder feature for them [UNSURE]. UI Builder wrote `encode_query_string` = false at create. Test UIBT-138: `default_route_type` and `prefetch_limits` are stored and sent to the client, and showed no effect. | Query the row. | [PDI] [TEST] |
| F-SET-035 | Diagnostic rules | We know no UI Builder screen that edits a rule. Open the table `sys_ux_macroponent_rule` on the platform to read the rules. | `sys_ux_diagnostic_rule`: `name`, `category`, `severity` (default `warning`), `builder_context`, `test_script`, `notification_text`, `description`, `order` (default 1000), `active`. The child table `sys_ux_macroponent_rule` adds `target_table`, `target_id`, `target_type`, `tests` and `run_once`. The PDI has 61 rules. All 61 are `sys_ux_macroponent_rule` rows. See section 5.1. | Query `sys_ux_diagnostic_rule` and show `name`, `category` and `severity`. | [PDI] |
| F-SET-036 | Dismiss an issue | Dismiss a warning that UI Builder shows for a component. In UI Builder 30.1.12 an issues badge sits next to Preview. The X on an issue card dismisses the issue. This counts as an edit and turns Save on. | One `sys_ux_diagnostic_rule_dismiss` row for each page: `table_name` = `sys_ux_macroponent`, `target_id` = the page sys_id, `dismiss_targets` (json). The JSON maps a rule sys_id to a list of dismissed elements. Each element has `queryId`, `dismissTimestamp` and `dismissedBy`. See section 5.1. The row is an application file, so it moves with the app. A generator does not need to write it. | Query `sys_ux_diagnostic_rule_dismiss`. The PDI has 21 rows. Test UIBS-20 read the row: `dismiss_targets` = `{"<rule sys_id>":[{"<elementId>":{"queryId":"","dismissTimestamp":"…","dismissedBy":"<sys_user sys_id>"}}]}`. The builder writes it at Save. | [TEST] UIBS-20 [TEST] UIBT batch B (editor 1) [GH] [PDI] |
| F-SET-037 | Diagnostic rule subscription | We know no UI Builder step for this. | `sys_ux_diagnostic_rule_m2m_document`: `diagnostic_rule`, `subscribed_table`, `subscribed_id`. The label is "UX Diagnostic Rule Subscription". The PDI has 0 rows. Its use: not yet observed [UNSURE]. | Query the table. | [PDI] |
| F-SET-038 | Auto reflow rules | We know no UI Builder screen for the rules. A rule gives one component other values below a width. | `sys_ux_auto_reflow_engine`: `name`, `default`, `description`, `active`. The PDI has 1 row, with `default` = true. `sys_ux_auto_reflow_rule`: `name`, `component`, `reflow_engine`, `max_width`, `type` (default `macroponent`), `property_values` (json), `css` (json), `description`, `active`. `component`, `reflow_engine` and `max_width` are mandatory. The PDI has 18 rules. One is "Default rule for Tabs" with `max_width` = 640. The switches in F-SET-033 and F-PAGE-026 turn these rules off. See Chapter 4, section 4.12.4. | Query `sys_ux_auto_reflow_rule` and show `name`, `component.name` and `max_width`. | [PDI] |
| F-SET-039 | Side effects of a settings save | Change any setting and save. Then save again. | Test B1-16 confirmed the link that one public repository suggested. The first settings Save writes, in one second: `globalSearchDataConfigId` with the text `null`, `alert_auto_dismiss_config`, `auto_expand_now_alert_message`, one `m2m_app_config_theme` row with an empty `theme`, and updates of `chrome_header` and `chrome_footer` (`sys_mod_count` 0 to 1). The updates add `privatePage.notificationsEnabled` = false and remove `publicPage.menuEnabled`, `enable_footer_bar` and `enable_footer_topbar`. `chrome_toolbar` comes only with the Save that adds the first side navigation item. Every later Save deletes the `m2m_app_config_theme` row and inserts a new one with an empty `theme`, but only while the row has no theme. A row that holds a theme is not touched (test UIBT-F1). Create > Experience itself writes no page property; `chrome_header` and `chrome_footer` come at the first open. | Save the settings twice. Then read `sys_update_xml` for the rows. | [TEST] B1-16 [GH] |

### 5.1 Diagnostic rules on the PDI

A diagnostic rule is one check with a script. The script is in `sys_ux_diagnostic_rule.test_script`. It is a function `test(api)`. In one sample it reads `api.input.macroponent.composition` and `api.ruleElement`. [PDI]

| `sys_ux_diagnostic_rule.category` | Rules |
|---|---|
| `accessibility_compliance` | 33 |
| `broken_item` | 12 |
| `optimizing_style_and_layout` | 6 |
| `builder_best_practices` | 5 |
| `improving_performance` | 5 |

52 rules have `severity` = `warning`. 9 rules have `severity` = `error`. 59 rules are active. [PDI]

`builder_context` names the builders that run a rule. 43 rules have `page_builder,component_builder,controller_builder`. 14 rules have `page_builder`. 4 rules have `page_builder,component_builder`. [PDI]

Sample rule names are "button event empty" (`broken_item`, `error`) and "select label empty" (`accessibility_compliance`, `warning`). [PDI] One rule has this `notification_text`: "Add a heading to your dialog. Configure it directly in the component or set it through an event." [PDI]

The rule "button event empty" fits the issue that videos show for the Builder Assistant. See F-SAVE-015. Test UIBS-20 saw the same text in both places on UI Builder 30.1.12: the editor panel and the scan show "Buttons need at least one event to work." as an error for a Button with no handler. [TEST] The name "Builder Assistant" is not on the screens of 30.1.12. The page is called "Find and fix issues", and its route is `experience-assistant`. Which rule rows the scan runs was not read. [UNSURE]

One public repository has a `sys_ux_diagnostic_rule_dismiss` row with this `dismiss_targets` value. [GH]

```json
{
  "cfe61cc9a313121096a7a462a51e6120": [
    { "presentational_list_1": {
        "queryId": "",
        "dismissTimestamp": "2025-12-03T16:02:44.913Z",
        "dismissedBy": "6816f79cc0a8016401c5a33be04be441" } }
  ],
  "945ff4359f3b1210763d485bf90a1ccb": [
    { "record_list_footer_container_1": {
        "queryId": "now_default",
        "dismissTimestamp": "2025-12-03T16:02:45.743Z",
        "dismissedBy": "6816f79cc0a8016401c5a33be04be441" } }
  ]
}
```

Each outer key is the sys_id of a rule. Each inner key is the `elementId` of a component on the page. `queryId` names a breakpoint. `now_default` is the default breakpoint. `dismissedBy` is a user sys_id. [GH]

### 5.2 Page property JSON from a public repository

UI Builder wrote this `chrome_toolbar` value for two side navigation items. [GH] [VID pZD_ClasOGc 1:31]

```json
[
  { "id": "home", "label": {"translatable": true, "message": "Home"}, "icon": "home-outline",
    "routeInfo": {"route": "home"}, "group": "top", "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} },
  { "id": "list", "label": {"translatable": true, "message": "List"}, "icon": "list-outline",
    "routeInfo": {"route": "list"}, "group": "top", "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} }
]
```

Both items have `order` = 100. [GH]

The author made the property `chrome_tab` by hand, as in F-SET-029. The stored value has two menu entries. This sample shows one of them. [GH] [VID YKHqQ7Rm-Wo 1:11]

```json
{
  "contextual": ["record"],
  "newTabMenu": [
    { "label": {"translatable": true, "message": "Order Food"},
      "routeInfo": { "route": "record",
                     "fields": {"table": "x_1183263_servic_0_order", "sysId": "-1"},
                     "multiInstField": "sysId" },
      "condition": { "tableDescription": {"table": "x_1183263_servic_0_order", "canCreate": true} } }
  ],
  "maxMainTabLimit": 10,
  "maxTotalSubTabLimit": 30
}
```

The platform wrote `required_translations` for that row as `[{"message":"Add New Dish","comment":""},{"message":"Order Food","comment":""}]`. The order is by alphabet, not the order in the JSON. [GH]

The same repository has this `chrome_header` after one settings save. It has the key `notificationsEnabled`. It has no key `publicPage.menuEnabled`. [GH] Our default value in section 2.1 has `menuEnabled` and no `notificationsEnabled`. [TEST]

```json
{
  "privatePage": { "userPrefsEnabled": false, "searchEnabled": false,
                   "currentScreenLinkConfiguration": {},
                   "globalTools": { "collapsingMenuId": 0, "primaryItems": [], "secondaryItems": [] },
                   "notificationsEnabled": false },
  "publicPage": { "searchEnabled": false, "logoRoute": {}, "actionButtons": [] }
}
```

## 6. Pages

![The template gallery of the create page wizard](../images/11-page-templates.jpg)

![The first wizard step after the template gallery, "Next, set up your page details". It asks for Name, URL path and Type.](../images/req-ch17a-04.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-PAGE-001 | Start a new page | Click **+** beside **Pages** on the overview. Pick the option to create a page. The other option adds a variant to a page. | Nothing yet. | Click **+**. | [PDI] [VID 3BPPa1GowNQ 0:00] |
| F-PAGE-002 | Template gallery | Read the screen "First, select a template". Type in **Search** to filter. Click a template to see its details. | Nothing yet. Each tile is a `sys_uib_template` row with `type` = `page`. The tile uses `label`, `description` and `image`. | Query `sys_uib_template`. The PDI has 24 rows. | [PDI] [VID UdicyG8LdyY 36:12] |
| F-PAGE-003 | Create from a template | Pick a template. Click **Use template**. Give **Name** and **URL path**. Click **Continue**. Check the parameters and click **Looks good**. Name the variant. Click **Create**. | A page with the content, the controllers and the URL parameters of the template. Test UIBS-17 read the rows for four modern templates. For Standard record: `sys_ux_screen_type`, `sys_ux_app_route` with the template parameters, one `sys_uib_search_facet_item_m2m_element`, 3 `sys_ux_client_script`, `sys_ux_screen`, `sys_uib_screen_test_values` and a new `sys_ux_macroponent`. The dialog asks no copy or reference question. Chapter 8, section 8.2.12, has all five pages. The template gives the parameters in `sys_uib_template.required_properties` and `.optional_properties`. | Create one and read `sys_update_xml`. | [TEST] UIBS-17 [VID gsV8oXPJ79U 1:15] [PDI] |
| F-PAGE-004 | Template parameters and test values | Nothing to do. The template fills them. | `sys_uib_template.required_properties` is a JSON array. Each item has `name`, `testValue` and `generator`. Standard record has `table` (test value `task`) and `sysId` (`generator` = `gr:task`). | Query `sys_uib_template` with `label=Standard record`. | [PDI] [VID 42ZmioVMfzA 30:10] |
| F-PAGE-005 | Template: reference or copy | For a legacy template pick **Use the original page (customization limited)** or **Copy contents of the page (fully customized)**. The docs say the first one updates on upgrade and the second one does not. Videos show other labels for the same choice: "Reference the page template and its data" and "Copy the contents of the template". One video says the referenced page is read-only. | The copy choice: see F-PAGE-030. The reference choice (test UIBS-17, legacy template "Knowledge View"): 5 rows only. `sys_ux_screen.macroponent` points at the shipped macroponent. No macroponent and no client script is made. The editor shows "Read-only. The page definition and page are in different application scopes." The two options exist only for legacy templates, as radio buttons in the page details step; "Use the original page" is the default. **Use template** on a modern template always makes a copy and asks nothing. | Create one of each and compare `sys_ux_screen.macroponent`. | [TEST] UIBS-17 [DOC] [VID Eg39zYa-w9I 3:22] [VID tsH0-pR1elo 0:48] |
| F-PAGE-006 | Legacy templates | Click **View legacy templates** in the gallery. | Nothing yet. | Click the link. | [DOC] [VID rYC-uvFaa_8 21:52] |
| F-PAGE-007 | Create from scratch | Click **Create from scratch instead**. Give the name. Check the parameters. Name the variant. Pick the responsive option. Click **Create**. | One row each in `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen` and `sys_uib_screen_test_values`. UI Builder writes them at **Create**, before any Save. See section 2. One public repository shows the same five rows within 2 seconds. See section 2.4. The `sys_uib_screen_test_values` row is not needed for an import. A hand-made page without it opened in the editor. The first Save then made the row (F-PRV-006). The dialog writes no ACL and has no access control step in UI Builder 30.1.12 (test UIBS-03). | Read `sys_update_xml` after **Create**. | [TEST] [GH] |
| F-PAGE-008 | Page name | Type the page name. | `sys_ux_screen_type.name` and `sys_ux_app_route.name`. The test value was "Home". | Query both tables by name and scope. | [TEST] |
| F-PAGE-009 | Page URL path | Keep the path that follows the name, or type one. The docs allow digits, letters and `- . _ ~`. Words are split by `/` or `-`. The path must be unique. | `sys_ux_app_route.route_type`. The test value was `home`. | Query `sys_ux_app_route` with `app_config=<sys_id>^route_type=<path>`. | [TEST] [DOC] |
| F-PAGE-010 | Page type | Pick **Type**: **None**, **Dashboard**, **Knowledge base**, **List** or **Record**. The dialog of UI Builder 30.1.12 has no value "Landing". The overview shows the badge "Landing" when the route equals `sys_ux_app_config.landing_path`. The docs say a landing page gets **Landing** by default. | One `sys_uib_search_facet_item_m2m_element` row: `element_table` = `sys_ux_app_route`, `target_id` = the route, `search_facet_item` = the type item. No field on the route, the screen or the macroponent holds the type. **None** writes no row. Nothing stores "Landing" (test UIBS-03, Type Record). The overview filters by the same types. | Query `sys_uib_search_facet_item_m2m_element` with `target_id=<route sys_id>`. Dashboard, Knowledge base and List were not tried. | [TEST] UIBS-03 [DOC] [PDI] |
| F-PAGE-011 | First variant | Name the first variant in the wizard. The docs say the first one is **Default**. The wizard also offers **Audiences** and **Conditions**. | `sys_ux_screen.name` and `sys_ux_macroponent.name` both get the variant name. The test value was "Home default". `sys_ux_screen.order` = 0. | Query `sys_ux_screen` with `screen_type=<sys_id>`. | [TEST] [DOC] |
| F-PAGE-012 | Build responsive | Pick **Build responsive** on the last step. It is the default. The docs say it works only for a new page from scratch. | `sys_ux_macroponent.form_factors` gets `custom_ff_1` with `max-width` 640. `sys_ux_macroponent.layout` gets a `queries` entry for `custom_ff_1`. `sys_ux_screen.disable_auto_reflow` = true. See section 2.2. | Query the macroponent and show `form_factors` and `layout`. | [TEST] [DOC] |
| F-PAGE-013 | Build without responsive | Pick **Build without responsive** on the last step. | Tests B1-11 and UIBS-03 observed the write. `sys_ux_macroponent.form_factors` = `{}`. `layout.version` = `3.0.0`, with no `queries` key. `sys_ux_screen.disable_auto_reflow` = `false`. A component style goes into the `layout.default.items[]` entry, and the node `styles` is null. The editor has no breakpoint menu on such a page. "Build responsive" writes `custom_ff_1` (640), `3.1.0`, one query and `disable_auto_reflow` = `true` (F-PAGE-012). An import test adds one fact: a hand-made page with empty `form_factors` and no `queries` also renders with `"version": "3.1.0"`. A layout with no `version` is blank at runtime. | Create one and compare with F-PAGE-012. | [TEST] B1-11, UIBS-03 [DOC] |
| F-PAGE-014 | Empty page at run time | Open the URL of a new page with no content. | The shell loads and the body says "No content available." | Open `/x/906694/uibm-uib-scoped/home`. Test UIBT-04 confirms this for a page written by Table API. The full text is "No content available. Contact your ServiceNow administrator for more information." | [TEST] UIBT-04 |
| F-PAGE-015 | Page settings: General | Open a page. Click **Settings**, then **General**. Change the name, the path or the URL parameters. The panel text says the settings cover "the page name, routes, as well as variants". | Test UIBS-15: a change of the page name, the URL path and a required parameter updates `sys_ux_app_route` only: `name`, `route_type` and `fields`. Three things do not follow. `sys_ux_screen_type.name` keeps the old page name. `sys_ux_app_config.landing_path` is not updated, so a renamed landing page leaves the experience with no valid landing page. `sys_ux_macroponent.props` of the variants stays as it was; the dialog "Page parameters will be synced" says each variant gets the parameter when it is opened and saved in the editor. The Type and an optional parameter were not changed in the test [UNSURE]. The Save bar is at the page bottom, out of view until you scroll. The builder route is `page-settings`. | Change one value and read `sys_update_xml`. | [TEST] UIBS-15 [PDI] [VID Akpc0xarW6s 25:55] |
| F-PAGE-016 | Delete a page | Use **Delete** in the page settings. | **One row only: `sys_ux_app_route`** (test UIBS-15, UI Builder 30.1.12). The confirm dialog says: "This will delete all of the variants associated with the page, too". They are not deleted. The `sys_ux_screen_type`, the `sys_ux_screen` and the `sys_ux_macroponent` still existed 9 minutes later, as orphans. The page is gone from the page list. A cleanup must delete all four rows itself. One public repository has a deleted `sys_ux_app_route` for a first page "Home". Its screen collection, screen, macroponent and test values row are still live. So that delete left four rows with no route. Our test shows that **Delete page** in UI Builder gives exactly this picture. | Delete a test page and read `sys_update_xml` for DELETE actions. Then query the four other tables for rows with no route. | [TEST] UIBS-15 [GH] [VID Akpc0xarW6s 25:55] |
| F-PAGE-017 | Landing page name | Name the first page `home`. Videos say a page with another path needs a change of the landing path. | `sys_ux_app_route.route_type` = `home` matches `sys_ux_app_config.landing_path`. | Compare both fields. | [VID eUfMmTq0StU 13:31] [VID lkPvRoFqmXs 13:25] [TEST] |
| F-PAGE-018 | Record page must use the path `record` | Create a page from **Standard record**. Name it `record`. Videos say list rows then open it with no extra wiring. | `sys_ux_app_route.route_type` = `record`, `fields` = `table,sysId`. One public repository has this route from the template, with `optional_parameters` = `query,extraParams,views,selectedTab`. | Compare with the SOW route `record`. | [VID Xzd9dt6Lu-w 1:35] [PDI] [GH] |
| F-PAGE-019 | Simple list page must use the path `simple-list` | Create a page from the simple list template at the path `simple-list`. One video says dashboard clicks then land on it. | Test UIBS-17: the dialog does not need the path `simple-list`. It proposes `simple-list-page-template` and takes any path. The template gives no URL parameters, so the route has empty `fields`. If a dashboard click finds the page only under `simple-list` was not tested [UNSURE]. The SOW route is `simplelist` with `fields` = `table`. Its `optional_parameters` is `listTitle,listView,disableInlineEditing,query,userPrefs`. | Not checked. | [TEST] UIBS-17 [VID D_1qP3bbP34 37:25] [PDI] |
| F-PAGE-020 | Platform Analytics pages | Create the Analytics pages from their templates with exact paths. One video gives `all-dashboards`, `dashboards` and `ac-kpi-details`. | Test UIBS-17 made one of them, from the template Dashboards: proposed path `dashboards`, Type Dashboard, 6 optional parameters (`sysId`, `tabSysId`, `filter`, `edit`, `element`, `unifiedFiltersParam`), 4 client scripts, a Dashboard controller and one new relay `sys_ux_event` row. Analytics center, KPI Details and Dashboard library exist as templates and were not created [UNSURE]. | See catalogue C. | [TEST] UIBS-17 [VID gsV8oXPJ79U 1:15] |
| F-PAGE-021 | Theming preview page | Create a page from the template **Theming preview**. It shows many components in the theme of the experience. | Test UIBS-17: 5 rows, a full copy of the template page: screen type, route, screen, test values (`{}`) and macroponent. No facet row and no client script. The template row exists. | Query `sys_uib_template` with `label=Theming preview`. | [TEST] UIBS-17 [PDI] [VID mxQ0GZDhIWA 7:22] |
| F-PAGE-022 | Shared page | Open the page definition record. Set **Associated types** to "Shared Page". One video says other experiences then offer the page as a page template. | `sys_ux_macroponent.associated_types` gets the `sys_ux_macroponent_type` row with `api_name` = `global.shared-page`. | Query `sys_ux_macroponent_type` with `name=shared-page`. | [VID SfudBJygD7g 23:16] [PDI] |
| F-PAGE-023 | Use a page across experiences | Open the route in the app configuration. Tick **Use across experiences**. The docs say you do this only on the platform. | `sys_ux_app_route.interoperable` = true. 33 routes on the PDI have it. | Query `sys_ux_app_route` with `interoperable=true`. | [DOC] [PDI] |
| F-PAGE-024 | Add a page from another experience | Click **+ > Advanced > Add a page from another experience**. Pick all variants or some. Set **Order of evaluation**, **Audiences** and **Conditions**. | One `sys_ux_interoperable_route` row: `source_route`, `target_experience`, `screens`, `interoperable_name`, `interoperable_order`, `interoperable_condition`, `advanced`, `interoperable_scripted_condition`, `alias_route`, `active`. Audiences go to `sys_ux_m2m_interoperable_route_applicability`. | Query `sys_ux_interoperable_route`. The PDI has 4 rows. | [DOC] [PDI] |
| F-PAGE-025 | Restrict a variant across experiences | Tick **Restrict use across experiences** on the screen record. | `sys_ux_screen.disable_interoperable`. UI Builder wrote false at create. | Query `sys_ux_screen.disable_interoperable`. | [PDI] [TEST] |
| F-PAGE-026 | Disable auto reflow for one page | Tick **Disable Auto Reflow** on the screen record. | `sys_ux_screen.disable_auto_reflow`. | Query the field. | [DOC] [PDI] |
| F-PAGE-027 | Performance settings | Open the menu and click **Manage performance settings**. In **Advanced performance settings** pick **Progressive loading** or **Full page loading** with a **Page loader threshold duration**. The **Priority** tab has **Make high priority** for each component. The **Cache and headers** tab has **Activate data policy** for each data resource. | Test UIBS-19: the loading mode, the threshold and lazy loading go to one `sys_ux_screen_attrs` row for the variant, field `advanced_performance_settings`, for example `{"lazyLoading":{"enabled":false},"fullPageLoader":{"enabled":true,"timeout":7}}`. **Make high priority** writes the node key `renderStrategy` = `"priority"`. **Activate data policy** writes `data[].cachePolicy`; **+ Add header** writes `data[].headers`. Defect: the same Save writes the text `org.mozilla.javascript.NativeArray@…` into `sys_ux_screen_attrs.required_translations`. Chapter 16, section 16.15.2. | Change a setting, then query `sys_ux_screen_attrs`. | [TEST] UIBS-19 [DOC] [PDI] |
| F-PAGE-028 | Update layout | Click **Update layout** on a page that uses an old layout. Compare the new version. Pick **Keep new** or **Use old**. | Not yet observed [UNSURE]. | Not checked. The PDI may have no such page. | [DOC] [VID 42ZmioVMfzA 48:40] |
| F-PAGE-029 | Page vanishes from the list | Fill **Parent Macroponent Composition Element ID** on the route of a page. One Utah video says the page then leaves the page list of the experience. | `sys_ux_app_route.parent_macroponent_composition_element_id`. | Not checked on a current release [UNSURE]. | [VID E9FhNpk0Mwk 9:51] |
| F-PAGE-030 | What "Copy contents of the page" writes | Create a page from a template with the copy choice. One video does this for the List template and for Standard record. | One public repository holds the result. The List copy gave these rows in 4 seconds: one `sys_ux_screen_type`, one `sys_ux_app_route`, one `sys_ux_macroponent` with the full content, 11 `sys_ux_client_script`, 5 `sys_ux_addon_event_mapping`, 2 nested `sys_ux_app_route`, one `sys_ux_screen` and one `sys_uib_screen_test_values`. The copy is a deep copy with new sys_ids. `sys_ux_macroponent.extends` stays Page Template. No field points back to the template. See section 6.2. Test UIBS-17 confirmed the deep copy for four modern templates on UI Builder 30.1.12. | Create one and count the rows by table in `sys_update_xml`. | [TEST] UIBS-17 [GH] [VID Eg39zYa-w9I 3:22] |
| F-PAGE-031 | Rows that a template copy brings from other apps | Nothing to do. The copy choice brings them. | The 5 copied `sys_ux_addon_event_mapping` rows have `parent_macroponent` = the copy. Their `source_da` still points to shipped declarative actions. The 2 nested routes have `parent_macroponent` = the copy and `parent_macroponent_composition_element_id` = `modalContainerViewport`. Their `screen_type` still points to shipped screen collections. One nested route kept `app_config` = Service Operations Workspace. The other has an empty `app_config`. | Query `sys_ux_app_route` with `parent_macroponent=<copy sys_id>`. | [GH] |

### 6.1 Page templates on the PDI

All 24 rows of `sys_uib_template` have `type` = `page`. [PDI]

| `label` | `required_properties` (names) | `optional_properties` (names) |
|---|---|---|
| Analytics center | (empty) | (empty) |
| Attachment page | `attachmentld`, `targetAttachmentld` (as stored) | (empty) |
| Builder Editor Page | `macroponentId` | (empty) |
| CAB meeting | `meetingId` | (empty) |
| Calendar | (empty) | (empty) |
| CI record | `table` (test value `cmdb_ci`), `sysId` (generator `gr:cmdb_ci`) | (empty) |
| Dashboard library | (empty) | (empty) |
| Dashboards | (empty) | starts with `sysId`, `tabSysId`, `filter`, `edit`, `element` |
| Data Visualization library | (empty) | (empty) |
| Error page | `[]` | `[]` |
| Guided Setup Task page Template | `setupId` | starts with `experience`, `selectedPlaybook`, `selectedStage`, `selectedActivity` |
| IA configuration - Blank Container | (empty) | (empty) |
| KPI Details | `uuid` | starts with `scoreDate`, `breakdowns`, `domain`, `aggregate`, `startDate` |
| List Page Template | (empty) | `listId` |
| Playbook: horizontal focused | `table` (`incident`), `sysId` (`-1`) | `experience`, `selectedPlaybook`, `selectedStage`, `selectedActivity` |
| Playbook: horizontal stacked | `table` (`incident`), `sysId` (`-1`) | the same four |
| Playbook: vertical focused | `table` (`incident`), `sysId` (`-1`) | the same four |
| Playbook: vertical stacked | `table` (`incident`), `sysId` (`-1`) | the same four |
| Record page 3 column layout | `table` (`task`), `sysId` (generator `gr:task`) | (empty) |
| Simple List Page Template | (empty) | (empty) |
| Standard record | `table` (`task`), `sysId` (generator `gr:task`) | `query`, `extraParams`, `views`, `selectedTab` |
| Theming preview | (empty) | (empty) |
| Unified map | (empty) | starts with `rootNode`, `selectedNodeSysid`, `selectedNodeClass`, `levels` |
| Visualization designer | `sysid` | (empty) |

The Standard record row stores this JSON in `sys_uib_template.required_properties`. [PDI]

```json
[
  { "name": "table", "testValue": "task", "generator": null },
  { "name": "sysId", "testValue": null, "generator": "gr:task" }
]
```

`sys_uib_template_category` has eight rows: `record_page`, `dashboard`, `search_results_page`, `process_driven_page`, `list_page`, `landing_page`, `error_page` and `other`. Most templates use `other`. [PDI] `sys_uib_template_type` has four rows: `workspace`, `layout`, `page` and `portal`. [PDI]

The sources disagree on upgrades of template pages. The gallery text says: "Templates are fully customizable and receive the latest improvements during system upgrades". [PDI] One video says a page from a template is a copy that you own and that does not change with the template. [VID UdicyG8LdyY 39:40] The docs describe the two choices only for legacy templates. [DOC] Test UIBS-17 read the records on UI Builder 30.1.12. [TEST] They agree with the video for modern templates: a deep copy with new sys_ids and no back reference. The gallery text has no record behind it for these copies. Only the legacy option "Use the original page" keeps a reference. No upgrade was run, so the upgrade result itself is not tested. [UNSURE]

### 6.2 A template copy in a public repository

One public repository holds two pages that UI Builder copied from templates in 2024. The author picked "Copy contents of the page". [GH] [VID Eg39zYa-w9I 3:22]

| Fact | List page copy | Record page copy |
|---|---|---|
| Template | List | Standard record |
| `sys_ux_macroponent.composition` | 66,996 characters, 4 nodes | 271,105 characters, 46 nodes |
| `sys_ux_macroponent.data` | 5 data resources | 2 data resources |
| `sys_ux_macroponent.props` | 5 entries | 10 entries |
| `sys_ux_client_script` rows | 11 | 1 |
| `sys_ux_addon_event_mapping` rows | 5 | 0 |
| Nested `sys_ux_app_route` rows | 2 | 0 |
| `sys_ux_macroponent.root_component_config` | `{"bare": true}` | `{"bare": true}` |

The copy points to its own new rows. The client script ids inside `composition` and `internal_event_mappings` are the new ids. [GH]

The copy keeps some links to the platform. `sys_ux_macroponent.handled_events` and `dispatched_events` name shipped `sys_ux_event` rows. The copy made no `sys_ux_event` row. [GH] Test UIBS-17 confirmed this for the templates Standard record, Simple list and Theming preview. [TEST] It does not hold for the template Dashboards: that copy made one relay event row, `NAV_ITEM_SELECTED_RELAY_<new macroponent sys_id>`. Two event names in the list page still hold a sys_id that is not the copy. That sys_id is probably the template page. [UNSURE]

The record page copy has `props` entries for all six parameters. `table` and `sysId` have `"mandatory": true`. `query`, `extraParams`, `views` and `selectedTab` have `"mandatory": false`. [GH]

The test values row of the record page has exactly the six parameter names as keys. [GH]

```json
{ "table": "task", "sysId": "56c940b6f8b6021008dd9cfea425acbd", "query": "", "extraParams": "", "views": "", "selectedTab": "" }
```

The value `task` matches `testValue` of the template row in section 6.1. The template gives a `generator` for `sysId`. UI Builder filled both values. Test UIBS-17 confirmed it: with the generator `gr:task`, the builder wrote the sys_id of a real `task` record into `sys_uib_screen_test_values.macroponent_config` at page creation. [TEST]

The export has no integrity check. The repository still holds a screen and a test values row whose page has no route. A test that only imports the XML does not find a missing route. [GH]

## 7. URL parameters

A page has required parameters and optional parameters. A required parameter is one fixed segment of the URL. An optional parameter is a name and value pair after the segment `params`. [DOC] [VID gvdBt-_rSbU 1:37]

The URL form that the videos give is `/now/<path>/<route>/<field values>/params/<name>/<value>`. [VID gvdBt-_rSbU 1:37] Our test proved the prefix `/x/<vendor>/` for a scoped experience. [TEST]

![The page settings of the SOW page Record, General section. Required parameters are `table` and `sysId`. A URL preview line follows.](../images/req-ch17a-05.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-PAR-001 | Required parameter | Add a required parameter in the wizard, or in **Settings > General**. Typical names are `table` and `sysId`. | `sys_ux_app_route.fields` holds the names as a comma list, in URL order. The SOW route `record` has `table,sysId`. | Query `sys_ux_app_route.fields`. Test UIBT-05 wrote `fields` = `table,sysId` and the `props` entries by hand. The values show on the page. | [TEST] UIBT-05 [PDI] [DOC] |
| F-PAR-002 | Required parameter becomes a page property | Nothing more to do. | `sys_ux_macroponent.props` gets one entry for the parameter. See the JSON below this table. The page reads it as `@context.props.<name>`. The SOW sample has `"mandatory": false`. A copy of Standard record in a public repository has `"mandatory": true` for `table` and `sysId`. So the flag differs between pages. Which value UI Builder writes for a new parameter: not yet observed [UNSURE]. | Query the SOW macroponent "Impacted locations SNC" and show `props`. | [PDI] [GH] [VID 4UxdWqlAuqw 2:19] |
| F-PAR-003 | Order of required parameters | Add two or more required parameters. Their order is the order in the URL. | The order of the names in `sys_ux_app_route.fields`. | Open `/record/<table>/<sys_id>` on SOW. | [PDI] [VID QjHOqdHRybk 39:34] |
| F-PAR-004 | Missing required parameter | Open the page URL without the value. Videos show a "not found" page. | No record. | Open `/now/sow/impacted-locations`. Test UIBT-05: a missing required parameter gives "Page not found". | [TEST] UIBT-05 [VID -OicoBuL4pY 9:08] [VID q3kf0-f7wsY 1:42] |
| F-PAR-005 | Changing required parameters later | Add or remove a required parameter on a live page. One speaker warns that every old link then breaks. | `sys_ux_app_route.fields`. | Not checked. | [VID QjHOqdHRybk 41:16] |
| F-PAR-006 | Optional parameter | Add an optional parameter in the wizard, or in **Settings > General**. | `sys_ux_app_route.optional_parameters` holds the names as a comma list. The SOW route `record` has `query,extraParams,views,selectedTabIndex,selectedTab`. A copy of Standard record in a public repository has a `props` entry for each optional parameter, with `"mandatory": false`. If UI Builder adds such an entry for a parameter that you add by hand: not yet observed [UNSURE]. | Query `sys_ux_app_route.optional_parameters`. Test UIBT-05 wrote `optional_parameters` = `extra` and a `props` entry by hand. The value shows on the page. The URL form is `/params/<name>/<value>`. | [TEST] UIBT-05 [PDI] [DOC] [GH] |
| F-PAR-007 | Parameter name rule | Type a name that is not camelCase. One video shows a validation text that asks for alphanumeric characters in camelCase. | No record. | Tests UIBS-14 and UIBS-15, in page settings: `my param` and `my_param` are both refused at Save, not while typing. The Save bar shows "The following fields are invalid: [Required parameters]" and Save is disabled. `myParam` is valid. The create-page wizard was not tried [UNSURE]. | [TEST] UIBS-14 [VID jPsoEgePh_I 16:14] |
| F-PAR-008 | Parameters apply to all variants | Change the parameters of a page that has two variants. UI Builder says: "Parameters will be synced". | Test UIBS-14: the settings Save writes `sys_ux_app_route.fields` only. `props` of the two variants stayed `[]`. The dialog says each variant gets the entry when it is opened and saved in the editor; that later Save was not run [UNSURE]. A variant made from a template afterwards did not get the new parameter in `props`. | Change one and compare `props` of both macroponents. | [TEST] UIBS-14 [VID -OicoBuL4pY 8:30] [VID fWcUhdM3sTk 5:01] |
| F-PAR-009 | Access controls step | Old releases showed access controls in the create page dialog. No video gives details. | Not yet observed [UNSURE]. The PDI has `ux_route` ACLs for single routes, such as `now.sow.home` and `now.sow.list`. | Query `sys_security_acl` with `type.name=ux_route^nameSTARTSWITHnow.sow`. | [VID qZfch57NrbY 7:31] [PDI] |
| F-PAR-010 | Parameters in variant conditions | Use a required parameter in a variant condition. See F-VAR-009. | `sys_ux_screen.screen_condition`. | See F-VAR-009. | [VID d12QpbiARCs 3:06] |
| F-PAR-011 | Template parameters cannot be added in the wizard | Create a page from a template. One video says the wizard does not let you add parameters there. | No record. | Not checked. | [VID rYC-uvFaa_8 22:25] |

The `props` entry of a required parameter on a shipped page: [PDI]

```json
[
  {
    "defaultValue": "",
    "description": null,
    "disabled": false,
    "fieldType": "string",
    "label": "sysId",
    "mandatory": false,
    "name": "sysId",
    "readOnly": true,
    "selectable": false,
    "typeMetadata": null,
    "valueType": "string"
  }
]
```

Its route has `sys_ux_app_route.fields` = `sysId`. The overview shows the page as `/impacted-locations/{sysId}`. [PDI]

## 8. Variants

![The variant settings of a page in another scope](../images/08-variant-settings.jpg)

A variant is one `sys_ux_screen` row plus one `sys_ux_macroponent` row. All variants of a page share one `sys_ux_screen_type` row and one `sys_ux_app_route` row. [VID PSeTXiMq84c 3:16] [PDI]

The settings panel of a variant shows **Application scope**, **Protection policy**, **Last modified** and **Actions**. The actions are **Open records**, **Duplicate** and **Delete**. Below are **Name**, **Availability** with the check box **Active**, **Order**, **Conditions** with **Manage conditions**, and **Audiences** with **Manage audiences**. [PDI]

![The variant settings with the "Open records" menu open. It holds App config, Variant collection, Variant record and Page definition.](../images/req-ch17a-06.jpg)

![How the runtime picks a variant, as our tests showed it (tests UIBT-07 and UIBT-109): drop inactive screens, drop audiences the user is not in, take the lowest order, then the lowest sys_ux_screen.sys_id.](../diagrams/ch17a-variant-choice.svg)

The figure shows the rule as the videos give it. Test UIBT-109 proved the order of the checks for audiences, `order` and ties. [TEST] The rule is: drop inactive screens, drop screens whose audience the user is not in, take the lowest `sys_ux_screen.order`, then the lowest `sys_ux_screen.sys_id`. Test UIBT-109 did not mix in the `screen_condition` string. Test UIBT-206 did. [TEST] It adds one step between the audience step and the order step: screens with a fitting `sys_ux_screen.screen_condition` come before all screens with no condition, and screens with a non-fitting condition are dropped. The figure does not show this step yet. Section 8.1 has the detail.

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-VAR-001 | Default variant | Create a page. UI Builder makes the first variant. | One `sys_ux_screen` row and one `sys_ux_macroponent` row. | See F-PAGE-007. | [TEST] [VID 5ZcP2cQ7uQw 0:49] |
| F-VAR-002 | Add a variant from scratch | Click **+** beside **Pages**. Pick **Add a variant to a page**, then **Add variant**. Pick **Create from scratch**. Give the name. Click **Add an audience** if needed. Add conditions if needed. Click **Create**. | One new `sys_ux_macroponent` row, one new `sys_ux_screen` row and one new `sys_uib_screen_test_values` row. One public repository shows the three rows within 1 second, twice. The new screen has the `screen_type` of the first variant. No new route and no new screen collection exist. Not yet observed by our tests. | Add one and read `sys_update_xml`. | [GH] [VID ws0r7SJjJvg 1:20] [VID 3BPPa1GowNQ 0:00] [VID PSeTXiMq84c 3:16] |
| F-VAR-003 | Add a variant from a template | As F-VAR-002, but pick a template. One video adds a Home variant from the template **Dashboards**. | Test UIBS-15, template "Standard record": one `sys_ux_screen`, one `sys_ux_macroponent` (a copy of the template), 3 `sys_ux_client_script` and one `sys_uib_screen_test_values`. The route is not changed: it does not get the template parameters `table` and `sysId`. | Add one and read `sys_update_xml`. | [TEST] UIBS-15 [VID fWcUhdM3sTk 4:13] [VID VEwmfs3HHwI 43:27] |
| F-VAR-004 | A variant inherits the page parameters | Add a variant to a page. You cannot give it other parameters. | All variants share `sys_ux_app_route.fields`. | See F-PAR-008. | [VID y03GPgfuNJA 29:00] |
| F-VAR-005 | Name | Change **Name** in the variant settings. One video says the macroponent name follows. | `sys_ux_screen.name` and `sys_ux_macroponent.name` both change in the same Save, to the same text. Nothing else changes (test UIBS-15). | Rename and query both rows. | [TEST] UIBS-15 [PDI] [VID P5yXGymOZPk 4:19] |
| F-VAR-006 | Active | Tick or clear **Active** under **Availability**. | `sys_ux_screen.active`. 68 of 1936 screens on the PDI are inactive. | Query `sys_ux_screen` with `active=false`. | [PDI] |
| F-VAR-007 | Order | Type a number in **Order**. Negative numbers work, as videos show. | `sys_ux_screen.order`. The default is 0. | Query `sys_ux_screen.order`. Test UIBT-06 wrote a second variant with `order` = -10. The platform accepted it. | [PDI] [TEST] UIBT-06 [VID UIpIx6n_uyg 41:29] |
| F-VAR-008 | Direction of the order | Give two matching variants the orders 0 and 100. The speakers say the platform checks the lowest number first and shows the first match. | No extra record. See the note on the order below this table. | Open the real URL of the page. Proven by our import tests for order and for conditions: see section 8.1. Tests UIBT-07, UIBT-109 and UIBT-115 proved it for audiences [TEST]. | [TEST] [VID VEwmfs3HHwI 42:50] [VID foQ2zFjDTQI 19:51] |
| F-VAR-009 | Conditions | Click **Manage conditions**. Build a condition on the required parameters. Videos give `type=item` and `table=incident`. The value is case sensitive. | `sys_ux_screen.screen_condition` holds an encoded query. SOW examples: `table=sys_email`, `table=sys_email_draft`, `table=sc_request`, `parent.table=incident^parent.sysId!=-1`. The operator is one `=` or `!=`. One video says `type==item` is wrong. | Query `sys_ux_screen` with `screen_conditionISNOTEMPTY`. 68 rows exist on the PDI. Test UIBT-06 wrote `screen_condition` = `table=incident`. The variant showed for an incident. The default variant showed for a problem. | [TEST] UIBT-06 [PDI] [VID d12QpbiARCs 5:39] |
| F-VAR-010 | Conditions need parameters | Open **Conditions** on a page with no required parameter. The panel says: "No conditions yet. Set parameters in general settings to begin". | No record. | Open the SOW Home variant settings. | [PDI] |
| F-VAR-011 | Visual condition builder | Use the condition builder, or switch to the encoded query text. Videos place this in a Xanadu store release. | `sys_ux_screen.screen_condition`. | Not checked. | [VID s9lgAOYkCvg 31:18] [VID WdDIT1QM7JM 18:37] |
| F-VAR-012 | Scripted condition | Follow the link to the scripted condition from the variant settings, or open the screen record. Tick **Scripted Condition** and write the script. | One `sys_ux_screen_condition` row: `screen`, `scripted_condition` = true, `script`, `screen_condition`, `conditions_params_mapping` (json), `is_result_memoizable` (default true), `active`. The script gets `inputProperties`. One SOW row has this `conditions_params_mapping`: `{"type":"MAP_CONTAINER","container":{"table":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["sowrecordctrl","inputs","inputTable"]}}}}`. | Query `sys_ux_screen_condition`. The PDI has 31 rows. Test UIBT-109: on a top-level page variant such a row does nothing. A script that returns false did not hide the variant. The Table API refuses the row through the business rule "Disallow scripted conditions for screens"; an update set commit lets it in. The rows are for variants inside a viewport. Test UIBT-206: inside a viewport the Table API accepts the rows. They changed nothing when the nested page was opened by URL: false did not hide the variant, and true gave no priority. A viewport loaded by a handler or by tabs was not tested [UNSURE]. | [PDI] [TEST] UIBT-109, UIBT-206 [VID 5QjZ4e9JHDY 16:21] |
| F-VAR-013 | Condition script for a whole page | Create a UX Screen Collection Condition Script on the platform. Use its keys in a variant condition as `__script_data__.<namespace>.<key>`. | One `sys_ux_screen_type_condition_script` row: `screen_type`, `namespace_key`, `object_keys`, `script`, `name`, `active`. The first five are mandatory. The default script is a function that takes `params`. Its comment says the params are the required parameters of the route. The SOW row has `namespace_key` = `record` and `object_keys` = `variantToLoad`. The SOW variant "Catalog Item Page SNC" uses `__script_data__.record.variantToLoad=CatalogItemPageSNC`. We know no UI Builder screen for it [UNSURE]. | Query `sys_ux_screen_type_condition_script`. The PDI has 3 rows. Test UIBT-109 settled the scripted `sys_ux_screen_condition` rows: on a top-level page variant they are blocked on insert and ignored at run time (see F-VAR-012). Test UIBT-206 saw no effect inside a viewport either, when the nested page was opened by URL. | [PDI] [TEST] UIBT-109, UIBT-206 |
| F-VAR-014 | Audiences | Click **Manage audiences**, then **Add audience**. Pick an audience and save. | One `sys_ux_applicability_m2m_screen` row: `screen`, `applicability`, `order` (default 0), `active`. One public repository has two such rows from this step. Both have `order` = 0 and `active` = true. | Query `sys_ux_applicability_m2m_screen` with `screen=<sys_id>`. | [PDI] [GH] [VID Eq1vCWp611g 6:20] [VID ws0r7SJjJvg 7:28] |
| F-VAR-015 | Audience order | Set **Order** on an audience of a variant. The docs say a lower number has a higher priority. | `sys_ux_applicability_m2m_screen.order`. | Query the field. Test UIBT-115: the field played no part in the variant choice. Two link rows with the values 5 and 10, then swapped, gave the same result. | [DOC] [PDI] [TEST] UIBT-115 |
| F-VAR-016 | Create an audience | Click **Open audience in platform** or open **Now Experience Framework > Audiences**. Click **New**. Give **Name** and roles. | One `sys_ux_applicability` row: `name`, `role_names`, `roles`, `active`, `api_name`, `description`. The help text says `role_names` wins over `roles`. In one public repository `roles` holds the sys_id of the role, not its name, and `role_names` is empty. `api_name` is `<scope>.<name>`. An audience with no roles can exist. | Query `sys_ux_applicability`. The PDI has 68 rows. Two of them come from our ServiceNow SDK tests. Test UIBT-115: `roles` alone works; `role_names` wins when both are filled; names match without regard to case; an audience with no role fits everyone; `active` = false on the audience still filters. | [PDI] [TEST] UIBT-115 [GH] [VID Eq1vCWp611g 6:20] [VID ws0r7SJjJvg 5:27] |
| F-VAR-017 | Audience by user criteria | Set the system property `glide.ux.user_criteria_enabled` to `true`. Save an audience. Add user criteria inclusions or exclusions. The docs name the targets Role, Group, User, Company, Department, Location and Script. | `sys_ux_criteria_m2m_inclusion` and `sys_ux_criteria_m2m_exclusion` rows. See Chapter 15. | Query both tables for the audience. | [DOC] [PDI] |
| F-VAR-018 | Public audience | Create an audience with the role `public`. Add it to a variant. One video says the page then renders for guests. | One `sys_ux_applicability` row. The PDI has an audience with `name` = "Public" and `api_name` = `global.Public`. Its `roles` holds the sys_id of the role `public`. Its `role_names` is empty. The video speaker found no such audience on his instance and made one by hand. One public repository has an audience "Public" whose `roles` holds the role `public`. | Checked in test UIBT-142. The public audience on the variant is needed, and it is not enough alone. The route also needs a `ux_route` ACL with the role `public`. With both rows the page showed in a logged-out browser (chapter 15, section 15.10.3). | [VID i6YusOVasao 21:07] [PDI] [GH] [TEST] UIBT-142 |
| F-VAR-019 | Variant with no audience | Leave the audiences empty. Videos say every user who can open the experience then matches. | No `sys_ux_applicability_m2m_screen` row. | Query for the screen. Test UIBT-109 confirms it: a screen with no audience row fits everyone. | [VID RwE9df5xj-A 1:50] [TEST] UIBT-109 |
| F-VAR-020 | Duplicate | Click **Duplicate** in the variant settings, or **Duplicate variant** in the page menu. Give a name. Set audiences and conditions. | One new `sys_ux_screen` row and one new `sys_ux_macroponent` row, as one video says. The copy keeps the order of the original, as videos show. Seen in two upgrade tests on UI Builder 30.1.12: the copy kept `order` 0. The step also made new `sys_ux_client_script` rows and one `sys_uib_screen_test_values` row. For a second page it made one `sys_ux_event` row and one `sys_ux_applicability_m2m_screen` row too, 15 rows in all (chapter 16, sections 16.9.14 and 16.9.15) [TEST]. Test UIBS-15 on an own Global variant: one `sys_ux_screen` (same `screen_type`, `order` 0), one `sys_ux_macroponent` with all content fields equal, and one `sys_uib_screen_test_values`. The dialog showed no warning. Test UIBT-202 on a variant with 3 add-on event mappings: 26 rows in Global, among them 3 `sys_ux_addon_event_mapping` copies. Each copy points to the copy page and keeps `source_da`, `target_event`, `source_element_id` and the payload mapping; it gets `sys_package` `global`. The source rows do not change (chapter 16, section 16.9.3). | Duplicate and read `sys_update_xml`. | [PDI] [TEST] UPGRADE-TEST, UPGRADE-TEST2, UIBS-15, UIBT-202 [VID TjUgm8Pu7F4 1:40] [VID QZaDPqlX6mw 37:31] |
| F-VAR-021 | Duplicate a shipped variant | Duplicate a read-only shipped variant. The copy is yours and you can edit it. Then give it a lower order. | The new rows are in your application. In our tests they went to the session scope, Global. "Duplicate" works on a page with `sys_policy` = `read`; the copy has an empty `sys_policy`. A later Store update changed the source (`composition` 478,715 to 406,793 characters, one client script deleted). The duplicate changed in no field and has no log row. So the copy can keep code that the vendor removed. | Check `sys_scope` of the new rows. After an update of the app, compare the copy with the source (chapter 16, section 16.9.15). | [VID UIpIx6n_uyg 38:59] [VID BbkUbv8BfAI 7:51] [TEST] UPGRADE-TEST2 |
| F-VAR-022 | Warning on duplicate | Duplicate the SOW record variant "SRP Record". The stored message says that duplicated variants do not get upgrades. We did not click **Duplicate** on that variant [UNSURE]. Two duplicates of other shipped variants showed no such notice (tests UPGRADE-TEST and UPGRADE-TEST2) [TEST]. | One `sys_uib_hook` row: `context_table_name` = `sys_ux_screen`, `context_table_document_id` = `ddd9404843fa2110f20fff53e9b8f2bf` (the screen "SRP Record"), `hook_type` = `NOW_MODAL#DUPLICATE_POPUP`, `order` = 100, `hook_payload` with `message`, `buttonText`, `url`, `learnMoreUrl`. The payload has `buttonText` = "Go to SOW Admin Center" and `url` = `now/sow-admin/sow-configurations`. `hook_type` has two choices: `NOW_ALERT#DUPLICATE_BANNER` (the default) and `NOW_MODAL#DUPLICATE_POPUP`. | Query `sys_uib_hook`. The PDI has 1 row. | [PDI] |
| F-VAR-023 | Duplicate lost content | A Tokyo video shows a duplicate that lost event mappings and doubled client scripts. | `sys_ux_screen.event_mappings` and the client script rows. | Compare the copy with the original. Test UIBS-15 on UI Builder 30.1.12: no loss on a page with 2 nodes; every content field was equal. Test UIBT-202: a page with 19 client scripts and 3 add-on event mappings got one copy of each script and of each mapping, with no loss and no double. A page with sub-pages was not tried [UNSURE]. The Tokyo video may be out of date. | [TEST] UIBS-15, UIBT-202 [VID NjvDtO5U8X0 5:48] |
| F-VAR-024 | Create a variant page from a source page | Pick "create a variant page" and choose a source page. The copy has the layout, components, presets and controllers. | Test UIBS-15: in UI Builder 30.1.12 this is the **Duplicate** button of the dialog "Add variant to an existing page". The dialog lists each variant with a Duplicate button, plus "+ Add variant". The rows are those of F-VAR-020. | See F-VAR-020. | [TEST] UIBS-15 [VID sWBpJKOoWrs 28:09] |
| F-VAR-025 | Delete | Click **Delete** in the variant settings. The button is disabled for a variant in another scope. | One public repository shows three delete records within 3 seconds: the `sys_ux_screen` row, its `sys_uib_screen_test_values` row and its `sys_ux_macroponent` row. The route and the screen collection stay. Not yet observed by our tests. | Delete a test variant and read `sys_update_xml`. | [PDI] [GH] [VID BU79zq1-L6g 16:07] |
| F-VAR-026 | Delete the default variant | Delete the default variant after you add others. One video says the others then serve the page. | The repository of that video holds the three delete records of F-VAR-025 for the default variant. The two other variants stay live on the same screen collection. What the page shows after the delete: not yet observed by us for a real delete [UNSURE]. Test UIBT-109 built the end state. With no default variant, a user in the audience of another variant gets that variant. A user in no audience gets "Access Denied". With no active screen at all the page shows "Page not found" [TEST]. | Test UIBT-109, routes `nodef` and `inact2`. The delete step itself did not run. | [GH] [VID ws0r7SJjJvg 3:58] |
| F-VAR-027 | Open records | Click **Open records** in the variant settings. Pick a record. One video says the registry record is not in the list. | No record changes. The entries on dev435256 are **App config**, **Variant collection**, **Variant record** and **Page definition**. [PDI] | Open the menu. | [PDI] [VID 2EV9klT590g 11:13] |
| F-VAR-028 | Developer menu | Videos show a **Developer** menu with **Open page definition**, **Variant record**, **View variant collection**, **Clear UI Builder cache** and **Duplicate variant**. On dev435256 the editor has no **Developer** menu. [PDI] The editor menu holds **Open related records** with **Open page definition**, **Open variant collection record** and **Open variant record**. [PDI] | No record changes. The page definition is the `sys_ux_macroponent` row. The variant record is the `sys_ux_screen` row. The variant collection is the `sys_ux_screen_type` row. | Open each link. | [VID P_y1r0GncR4 8:28] [VID sU6qnKndb0o 13:45] |
| F-VAR-029 | Which record "Open page definition" opens | Click **Open page definition**. Most speakers land on the macroponent. One speaker says it opens "the variant". | No record changes. | Click it and read the table name in the URL. | [VID QjHOqdHRybk 29:30] [VID ZIYIAdQ52uA 2:07] |
| F-VAR-030 | Scope, protection policy and last change | Read the top block of the variant settings. | `sys_ux_screen.sys_scope`, `.sys_policy` and `.sys_updated_on` are the likely sources. Test UIBS-15: the header showed Global, None and the time of the last update of the screen row; the time changed to the Save time after a rename. The macroponent has the same time, so the source row is not proven [UNSURE]. | Compare with the screen record. | [TEST] UIBS-15 [PDI] |
| F-VAR-031 | Repair a missing page definition | Open the `sys_ux_screen` record. Set **Page Definition** to the right `sys_ux_macroponent` row. | `sys_ux_screen.macroponent`. The field is mandatory. | Query the field. | [DOC] [PDI] |
| F-VAR-032 | Override in a domain | Open a variant from another domain. Click **Create Override**. The docs say it makes a deep copy of the page definition without conditions and audiences. | `sys_ux_screen.sys_overrides` and `.sys_domain` exist. `sys_overrides` is empty on all 1936 screens of the PDI. Not yet observed [UNSURE]. | Needs a domain-separated instance. | [DOC] [PDI] |
| F-VAR-033 | Device variant of a macroponent | We know no UI Builder step for this. A separate table maps a macroponent to a mobile or tablet version. | `sys_ux_macroponent_variant`: `default_macroponent`, `variant_macroponent`, `device_type` (`mobile` or `tablet`, default `mobile`), `name`. The PDI has 1 row. It maps "KB article view" to a mobile version. | Query `sys_ux_macroponent_variant`. | [PDI] |
| F-VAR-034 | Rollback screen | We know no UI Builder step for this. | `sys_ux_screen.rollback_screen` exists. It is empty on all screens of the PDI. Its use: not yet observed [UNSURE]. | Query the field. | [PDI] |
| F-VAR-035 | Rename an audience | Open the audience on the platform. Change **Name**. | `sys_ux_applicability.name` and `.api_name` both change. One public repository shows `api_name` = `<scope>.<new name>` after a rename. So `api_name` is not a stable key. Link rows by sys_id. | Rename a test audience and query `api_name`. | [GH] [VID ws0r7SJjJvg 9:24] |
| F-VAR-036 | Two variants with the same order and different audiences | Give each variant one audience. Leave both orders at 0. | One public repository has two live variants of one page. Both have `sys_ux_screen.order` = 0. Each has one `sys_ux_applicability_m2m_screen` row for a different role. Only the audience tells them apart. Which variant a user with both roles sees: the variant with the lower `sys_ux_screen.sys_id` (test UIBT-109) [TEST]. | Open the page as a user who has both roles. DONE in test UIBT-109, routes `aud` and `aud2`. | [GH] [TEST] UIBT-109 [VID ws0r7SJjJvg 2:42] |

### 8.1 Note on the variant order

Many speakers give the same rule. The platform checks variants from the lowest order to the highest. It shows the first variant whose audience and conditions match. [VID VEwmfs3HHwI 42:50] [VID 5ZcP2cQ7uQw 3:14] [VID foQ2zFjDTQI 19:51] Two variants with the same order give an unclear result. [VID foQ2zFjDTQI 19:51] [VID n5D6_2fdnP8 4:01]

Our import tests on dev435256 correct this rule for conditions. [TEST] The tests used two variants on one screen collection and no audiences.

1. A variant whose condition matches beats a variant with no condition. It wins even at a higher order: order 100 beat order 0.
2. Among variants whose conditions match, the lowest order wins.
3. Among variants with no condition, the lowest order wins.
4. A variant with no condition is the fallback when no condition matches.
5. With equal order and no condition, the variant with the lower `sys_ux_screen.sys_id` was shown. Test UIBT-109 proved it in 5 of 5 routes and for every user. [TEST]

Tests UIBT-109 and UIBT-115 tested audiences, inactive variants and a page with no default variant. [TEST] The complete rule is this.

1. Drop inactive screens.
2. Drop screens whose audience the user is not in. A screen with no audience fits everyone. If none is left, the user gets "Access Denied".
3. Screens whose `sys_ux_screen.screen_condition` fits the route parameters come first. Drop screens whose condition does not fit. Screens with no condition come after all fitting ones. If only non-fitting screens are left, the user gets "Page not found".
4. Inside the group, take the lowest `sys_ux_screen.order`.
5. In a tie, take the lowest `sys_ux_screen.sys_id`.

Test UIBT-206 added step 3 and tested the five steps together. [TEST] The server does the audience step: the HTML document of the page lists only the screens that are left for this user. [TEST] A user in the audience, with a non-fitting condition and no default variant, gets "Page not found". Scripted `sys_ux_screen_condition` rows in a viewport changed nothing when the nested page was opened by URL. [TEST]

An audience gives no priority. No fitting variant gives "Access Denied". No active screen gives "Page not found". Scripted `sys_ux_screen_condition` rows on a top-level variant do nothing. [TEST] For page properties and routes the higher sys_id wins, so the tie rule for screens is the opposite (test UIBT-103). [TEST] Chapter 2, section 2.11.4, has the table of cases. Chapter 15, section 15.6.8, has the audience tests.

Two digest notes on the videos flag that other guidance states the opposite direction. They give no source for it. Tests B1-12 and UIBT-06 show that the opposite direction is wrong on dev435256: the lowest order wins, and a matching condition ranks first. [TEST] B1-12, UIBT-06

Public repositories fit "lowest first". One workspace has record variants with a table condition at orders 80, 90 and 100. Its variant "Record Default" has no condition and order 1000. Its Home page has variants at -31, -30, -20, -10, 0 and 1. [GH]

A second repository gives a weaker hint. Its author gave the default variant the order 10 and left two role variants at 0. That fits "the default has a higher order". The author then deleted the default variant. [GH] [VID ws0r7SJjJvg 2:42] The rule "lowest first" covers only variants that both match. It does not say what happens with equal orders. See F-VAR-036.

The instance data fits "lowest first" in one place. SOW Home has the manager variant at order 50 and the broad variants at 1000 and 2000. [PDI] The data does not fit a simple rule in another place. The SOW screen collection "Record" has four variants. "Catalog Item Page SNC" has order 50 and a script data condition. "SRP Record" has order 90 and no condition. "Draft Email Page SNC" has order 200 and the condition `table=sys_email_draft`. "Preview Email Page SNC" has order 300 and the condition `table=sys_email`. "SRP Record" has no audience row and no `sys_ux_screen_condition` row. With "lowest first, first match wins" the two email variants would never show. [PDI] So do not state a full rule from the data alone. Write tests settled most of it. A matching condition ranks above `order` (tests B1-12 and UIBT-06). The rule for `order`, audiences and ties is tested too (test UIBT-109). [TEST] Test UIBT-206 mixed a condition, an audience and a tie in one collection. [TEST] The five-step rule above fits all its results. It also explains the SOW data: the two email variants have a fitting condition, so they come before "SRP Record".

The test case is simple. Create two variants with no audience and no condition at orders 0 and 10. Open the page. Then swap the orders and open it again.

## 9. Routes

A route is one `sys_ux_app_route` row. UI Builder creates it with the page. Most other route features are edits on the platform record. [TEST] [DOC]

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-ROUTE-001 | Route of a new page | Create a page. | `sys_ux_app_route`: `name`, `route_type`, `app_config`, `screen_type`, `parent_macroponent` = the app shell, `order` = 0, `interoperable` = false. `fields` and `optional_parameters` are empty with no parameters. | Query `sys_ux_app_route` with `app_config=<sys_id>`. | [TEST] |
| F-ROUTE-002 | See all routes | Click **Open app config**. Open the related list **UX App Routes**. | No record changes. | Open the list. | [DOC] [VID sU6qnKndb0o 13:00] |
| F-ROUTE-003 | Parent of a route | Nothing to do for a normal page. UI Builder sets the app shell as the parent. | `sys_ux_app_route.parent_macroponent`. The element id is empty for a top-level route. 33 SOW routes are top-level. | Query SOW routes with `parent_macroponent=c276387cc331101080d6d3658940ddd2`. Test UIBT-12: a nested page differs. The route parent is the page that holds the viewport. The parent of its `sys_ux_screen` is the shell. Store rows of Service Operations Workspace have the same form. | [TEST] UIBT-12 [PDI] |
| F-ROUTE-004 | Route inside another page | On the platform set **Parent Macroponent** to a page macroponent. Set **Parent Macroponent Composition Element ID** to the id of a viewport in that page. | `sys_ux_app_route.parent_macroponent` and `.parent_macroponent_composition_element_id`. SOW examples: `viewport_xio`, `viewport_glu`, `modal_viewport`. | Query SOW routes with `parent_macroponent_composition_element_idISNOTEMPTY`. Tests UIBT-12 and UIBT-64 wrote such routes by Table API. The child page shows in the viewport. | [TEST] UIBT-12, UIBT-64 [PDI] [DOC] [VID 3V8yWfdAf48 4:11] |
| F-ROUTE-005 | Show a page in the record page modal | Set **Parent Macroponent** to the record page definition. Set the element id to `modalContainerViewport`. | The two fields of F-ROUTE-004. | Query routes with `parent_macroponent_composition_element_id=modalContainerViewport`. The PDI has 63 such routes. | [DOC] [VID E9FhNpk0Mwk 8:12] [PDI] |
| F-ROUTE-006 | Same path under several parents | Create routes with the same path under different parents. | SOW has `sowformmodalv2` 11 times and `announcement` five times in one app configuration. | Query SOW routes with `route_type=announcement`. | [PDI] |
| F-ROUTE-007 | Route order | Set **Order** on the route. The help text says it orders routes in tab lists. A new route gets 0. | `sys_ux_app_route.order`. | Query the field. | [PDI] [VID cYv7lIzy14M 10:14] |
| F-ROUTE-008 | Route icon | Add the field **Icon** to the route form or list. Type an icon name such as `fire-outline`. Videos say UI Builder cannot set it. | `sys_ux_app_route.icon`. The home tab routes of UI Builder use it. | Query the routes of "UIB Homepage". Test UIBT-64: on a contextual sidebar route, `icon` gives the tab icon and `order` gives its place. | [TEST] UIBT-64 [PDI] [VID cYv7lIzy14M 14:28] |
| F-ROUTE-009 | Linked routes | Create a UX App linked route on the platform. The docs say you must name all linked pages of a shared page. | `sys_ux_dependent_route`: `route`, `dependent_route`, `dependent_route_table`. | Query `sys_ux_dependent_route`. The PDI has 11 rows. | [PDI] [DOC] |
| F-ROUTE-010 | Route to a page collection | Add a page to a page collection. See section 11. | `sys_ux_app_route.extension_point`. 137 routes on the PDI have it. | Query `sys_ux_app_route` with `extension_pointISNOTEMPTY`. | [PDI] |
| F-ROUTE-011 | Missing route | Add a side navigation item for a route that does not exist. One video shows "Not found" and no error. | No record. | Test UIBT-52: the item opens a tab "Not found" with the text "Page not found". | [TEST] UIBT-52 [VID BbkUbv8BfAI 29:17] |
| F-ROUTE-012 | Route ACL for one page | Create a `ux_route` ACL with the name `<prefix>.<path>.<route>`. | `sys_security_acl`. SOW has `now.sow.home`, `now.sow.list`, `now.sow.teams` and `now.sow.schedules`. `now.sow.teams` and `now.sow.schedules` have `advanced` = true and `admin_overrides` = false. Their script checks that the plugin `com.snc.on_call_rotation` is active. If UI Builder can create them: not yet observed [UNSURE]. Test UIBT-112: a route ACL `now.<path>.<route>` with a plain role works, and it decides alone for its route. The wide ACL `now.<path>.*` is then not read for that route. UI Builder does not show the route ACL in its Roles label. Test UIBT-207 tested the scripted form. The name rule is the same. The role row and the script are joined with AND. A script with no `answer =`, as on `now.sow.teams`, counts by the value of its last expression. A script-only ACL opened a page for a user without `canvas_user`. | Query `sys_security_acl` with `type.name=ux_route^nameSTARTSWITHnow.sow`. | [PDI] [TEST] UIBT-112, UIBT-207 |
| F-ROUTE-013 | Route permission rows | We know no UI Builder step for this. | `sys_ux_route_permission`: `route`, `type` (`read` or `write`), `users`, `groups`, `roles`, `active`. The label is "UX Dashboard Route Permission". The PDI has 1 row. `users`, `groups` and `roles` hold lists of sys_ids. One GitLab repository has two rows for one route. One has `type` = `write` and one user. One has `type` = `read` and no user, group or role. Test UIBT-207: an empty `read` row means no user [TEST]. Test UIBT-142: on a normal page route the rows have no effect at all, empty or filled. Only the `ux_route` ACL decided [TEST]. Test UIBT-207: the rows are the share list for route records under "Dashboard viewport". The record ACLs read them through `UxFrameworkScriptables.evaluateRoutePermission`. They do not decide page access. No row: the test users read the route row and cannot write it. A `read` row with a user or role: only they read. A `write` row: that user reads and writes [TEST]. See F-ROUTE-015. | Query the table. | [PDI] [GH] [TEST] UIBT-142, UIBT-207 |
| F-ROUTE-014 | Feature routes and dynamic routes | Edit the page properties `featureRoutes` and `routeConfigId` on the platform. | `sys_ux_page_property`, `sys_ux_dynamic_route_config` and `sys_ux_dynamic_route_mapping`. See Chapter 9 and catalogue C. | See catalogue C. | [PDI] [DOC] |
| F-ROUTE-015 | Route of a dashboard that a user made | We know no UI Builder step for this. Test UIBS-21 could not make such a route by clicks. A dashboard that a user creates today writes `par_dashboard*` rows only and no `sys_ux_app_route`. The route form belongs to the older component "Dashboard viewport", which the toolbox does not show and no page on dev435256 uses [UNSURE]. | One GitLab repository has such a `sys_ux_app_route`. `app_config` is empty. `parent_macroponent` is the shipped macroponent "Dashboard viewport" (`3119f143532510102b54ddeeff7b126e`). `parent_macroponent_composition_element_id` is a generated id. `route_type` is a generated id too, such as `cl39iuq7k0024396zn5k49gm7`. The two `sys_ux_route_permission` rows of F-ROUTE-013 point to it. Test UIBT-207 wrote six such route rows by Table API, and their share rows work for record access (F-ROUTE-013) [TEST]. The page side was not rendered through the "Dashboard viewport" component [UNSURE]. | Query `sys_ux_app_route` with `parent_macroponent=3119f143532510102b54ddeeff7b126e`. | [TEST] UIBS-21, UIBT-207 [GH] |
| F-ROUTE-016 | Nested route with an empty or foreign app configuration | Nothing to do. A template copy writes such routes. See F-PAGE-031. | `sys_ux_app_route.app_config` can be empty on a nested route. It can also point to another experience. One public repository has both cases under one copied list page. So do not use `app_config` alone to find the routes of an experience. Use `parent_macroponent` too. | Query `sys_ux_app_route` with `parent_macroponent=<page macroponent>`. | [GH] |

## 10. Sub-pages in viewports

A sub-page is a page that shows inside a viewport of another page. It has its own route and its own variants. [VID PwZLd2phUZQ 3:05] On the platform a sub-page is a route whose parent is a page macroponent, not the app shell. [PDI]

The PDI has 70 macroponents with `sys_ux_macroponent.category` = `sub_page` and 5 with `viewport`. [PDI] The component side of viewports is in catalogue B.

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-SUB-001 | Create a sub-page | Add a **Viewport** component. Click **Replace with viewport**, then **Edit content**. Create a page there. | Videos say the new screens show as "child screens" of the parent. The sub-page route is a `sys_ux_app_route` row. Its `parent_macroponent` is the page that holds the viewport. Its `parent_macroponent_composition_element_id` is the `elementId` of the viewport node. Share files hold 17 such routes. Examples: "Share Details" with parent "home v1.0" and `viewport_kpm`; "Preferences" with parent "Settings Page" and `tab_set_1`; "Notification tray" with parent "Workspace App Shell" and `wsSidepanel`. A top-level route has the shell as parent and an empty element id. In the Cafeteria copy of the List template the two nested routes have `modalContainerViewport`. One of them has an empty `app_config` [SHARE] [GH]. Test UIBT-12 wrote one by Table API. The route parent is the page. The parent of the child `sys_ux_screen` is the shell. Test B1-15 made two sub-pages in the editor. The builder writes one `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_ux_macroponent` (category `page`) and `sys_uib_screen_test_values` row per sub-page. `sys_ux_app_route.parent_macroponent` and `sys_ux_screen.parent_macroponent` are both the parent page. `parent_macroponent_composition_element_id` is the viewport id. `extension_point` is empty. The parent page row does not change. So the builder sets the screen parent to the page, not to the shell. | Create one and read `sys_update_xml`. | [TEST] B1-15, UIBT-12 [VID d7mRHjudA7w 2:24] [VID Y8gfGxmj-zM 229:07] [PDI] [SHARE] [GH] |
| F-SUB-002 | Open a sub-page in the editor | Click **Edit content** on the viewport. Confirm with **Save and continue**. | No record change by the step itself. The editor route has the optional parameters `parentScreenId` and `parentElementId`. | Open a sub-page of the SOW Home variant. | [VID 5p6KRg4zMdg 4:30] [PDI] |
| F-SUB-003 | Sub-page variants | Add variants to a sub-page as for a page. | `sys_ux_screen` rows whose `parent_macroponent` is the parent page. Test B1-15 confirmed this parent value for the first screen of a builder-made sub-page. A second variant of a sub-page was not made in the test. | Query `sys_ux_screen` with `parent_macroponent=<page macroponent>`. | [TEST] B1-15 [VID jFENqplU9bE 22:48] [PDI] |
| F-SUB-004 | Sub-page condition on the parent | Give a sub-page variant a condition on the parent parameters. | `sys_ux_screen.screen_condition` with the prefix `parent.`. SOW examples: `parent.table=incident^parent.sysId!=-1` and `parent.table=interaction`. | Query `sys_ux_screen` with `screen_conditionSTARTSWITHparent.`. | [PDI] |
| F-SUB-005 | Sub-page parameters | Add an optional parameter on the sub-page. Pass `params` in the handler that loads the viewport. | `sys_ux_app_route.optional_parameters` of the sub-page route. Test UIBT-117 wrote it by hand, and it works: the sub-page route had `optional_parameters` = `word` and one `props` entry `word`. All 17 nested Share routes have the field empty. The nested route "Share Details" has the required `fields` = `sysId,type` [SHARE]. | Test UIBT-117: `params` `{"word":"fromhandler"}` of the load handler reached the `props` binding. So did `/params/word/<value>` in the URL. | [TEST] UIBT-117 [VID PwZLd2phUZQ 19:23] [SHARE] |
| F-SUB-006 | Sub-page properties | Select the body of the sub-page. Open **Configure > Properties**. Add a property. Bind it in the parent context. | `sys_ux_screen.macroponent_config` of the sub-page screen holds the bindings. One PDI sample is `{ "view": "@context.props.detailsProps.view", ... }`. | Query `sys_ux_screen` with `macroponent_configLIKE@context.props`. | [VID 2EV9klT590g 32:43] [PDI] |
| F-SUB-007 | Load a sub-page | Map the event **Page ready** to the handler **UXF Macroponent Viewport Load Requested**. Give the viewport element id and the route. | Event mapping JSON on the parent page. See catalogue B. | Without the handler the viewport says "No content available". Test UIBT-12: this text shows only at the parent URL. The child URL, such as `/home/sub/child`, loads the child with no handler. With the handler, the child shows at the parent URL. | [TEST] UIBT-12 [VID 2EV9klT590g 28:32] [DOC] |
| F-SUB-008 | Hide a sub-page tab | Open the child screen on the platform. Clear **Active**, or set a screen condition. | `sys_ux_screen.active` and `.screen_condition`. | Query the child screens. | [VID ZIYIAdQ52uA 2:38] |
| F-SUB-009 | Inherited data resources | Open the data panel of a sub-page. Parent data resources are read-only there. | No record changes. | Open a sub-page of a record page. | [VID Y8gfGxmj-zM 248:42] |
| F-SUB-010 | Sub-page by records | Create a screen collection, a route and a screen by hand. Set the parent macroponent and the element id on the route and the screen. | `sys_ux_screen_type`, `sys_ux_app_route` and `sys_ux_screen`. For such screens you fill `macroponent_config` and `event_mappings` by hand. | Compare with a SOW route under "Record Page Tabs". | [VID PSeTXiMq84c 4:54] [VID 5QjZ4e9JHDY 6:21] [PDI] |
| F-SUB-011 | Nested sub-pages | Put a viewport inside a sub-page. One speaker advises against it. The SOW landing page uses several levels. | Routes whose parent is a sub-page macroponent. | Open the SOW Home variant and follow **Edit content**. | [VID RAT6Awh6QDY 49:21] [VID 5p6KRg4zMdg 4:30] |
| F-SUB-012 | Limit: one sub-route in a viewport modal | Add a viewport modal. The docs say it takes one sub-route only. | No record. | See catalogue B. | [DOC] |

## 11. Page collections

A page collection is a group of pages that other pages show in tabs, viewports or viewport modals. The record is a `sys_ux_extension_point` row. [DOC] [PDI] The docs say the platform sandboxes the pages. They cannot read the URL parameters or the data resources of the page that calls them. They can read only the controller that the collection names. [DOC]

![The first step of the page collection create form: Name, App shell UI, Component, Description and Next.](../images/req-ch17a-08.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-PC-001 | Create a page collection | Click **Create > Page collection**. Fill **Name**, **App shell UI**, **Component** and **Description**. Then pick a controller and give it a **Label** and an **Id**. | One `sys_ux_extension_point` row: `name`, `description`, `app_shell`, `component`, `controller`, `controller_dependencies`, `type`. One public repository has a row with `component` = Tabs and `controller` = `029f04e053610110ac9bddeeff7b1294`. Not yet observed by our tests [UNSURE]. | Create one and read `sys_update_xml`. | [DOC] [PDI] [GH] |
| F-PC-002 | Component of the collection | Pick the component that will host the pages. The docs say only Tab and Viewport work on the platform form. | `sys_ux_extension_point.component` points to a macroponent named "Tabs" (15 rows) or "Viewport Modal" (12 rows). The other 14 rows have `type` = `viewport` and no component. `viewport` is the only choice of `type`. The dictionary marks `component` as mandatory, but those 14 rows have it empty. | Query `sys_ux_extension_point` and show `component.name` and `type`. | [PDI] [DOC] |
| F-PC-003 | Controller of the collection | Pick one controller, or "no controller". | `sys_ux_extension_point.controller` points to a `sys_ux_controller` row. PDI examples: Form, List Controller, UI Controller Record Page. | Query `sys_ux_extension_point` and show `controller.name`. | [PDI] [VID ZWvozg3cmHw 16:26] |
| F-PC-004 | Several controllers | Pass controller dependencies as JSON on the platform form. | `sys_ux_extension_point.controller_dependencies` (json). The value is an array. Each item has `definition` with `id` and `name`, and `depKey`. See the JSON below this table. 14 rows on the PDI have a value. The sampled rows have `controller` empty. | Query rows with `controller_dependenciesISNOTEMPTY`. | [PDI] [DOC] |
| F-PC-005 | App shell of the collection | Pick **App shell UI**. | `sys_ux_extension_point.app_shell`. The default is `76a83a645b122010b913030a1d81c780` (UXR Base Experience Shell). 39 of 41 PDI rows use it. | Query the field. | [PDI] |
| F-PC-006 | Add a page to a collection | Open the collection. Create a page with **Name**, **Path**, audiences and conditions. You cannot add an existing page. | One `sys_ux_app_route` row with `extension_point` = the collection. Its `app_config` is often empty. We expect a screen and a macroponent too. In one public repository a `sub_page` macroponent points back with `sys_ux_macroponent.extension_point`. 203 screens on the PDI have no `app_config`. Not yet observed by our tests [UNSURE]. | Query `sys_ux_app_route` with `extension_point=<sys_id>`. | [DOC] [PDI] [GH] [VID ZWvozg3cmHw 17:16] |
| F-PC-007 | Warning in the editor | Open a page of a collection. UI Builder warns: "You're editing content in a page collection". | No record. | Open a collection page. | [VID ZWvozg3cmHw 17:16] |
| F-PC-008 | Tab label | Set **Label** in the page configuration. Videos say the tab label is the page name. | The tab label is `sys_ux_app_route.name` (test UIBS-16, runtime check: a rename of the route changed the tab after a reload). The page property **Label** writes `sys_ux_screen.macroponent_config.label` as a `TRANSLATION_LITERAL`; it does not change the tab. | Rename and check the tab. | [TEST] UIBS-16 [VID ZWvozg3cmHw 27:26] [VID T4s4rCz5iVw 26:20] |
| F-PC-009 | Tab position | Set **Order** on the route record. One video says the order that UI Builder shows on the page is not the one used. | `sys_ux_app_route.order`. | See the home tabs in section 3. | [VID cYv7lIzy14M 12:50] [PDI] |
| F-PC-010 | Tab icon | Set the icon by list edit on the platform. Videos say a sidebar tab with no icon does not show. | Sources disagree on the field. One video names the route. Another names an `icon` field on the UX extension point. The dictionary has `sys_ux_app_route.icon` and no icon field on `sys_ux_extension_point`. | Query `sys_ux_app_route.icon` for the collection. | [PDI] [VID cYv7lIzy14M 14:28] [VID gIePb4VuGaY 2:44] |
| F-PC-011 | Test values of a collection | Click **Test values** at the top right of the collection editor. Give values for the controller. | `sys_uib_screen_test_values.macroponent_config` holds a map with the controller sys_id as the key. See the JSON below this table. | Query `sys_uib_screen_test_values` with `macroponent_configLIKE029f04e053610110ac9bddeeff7b1294`. | [PDI] [VID ZWvozg3cmHw 27:26] |
| F-PC-012 | Where a collection is used | Open the collection settings. They say "This page collection is not included in any of the experiences" or name the experience. | No record changes. The builder route is `extensionpoint-settings`. | Open the settings of a SOW collection. | [VID ZWvozg3cmHw 27:26] [PDI] |
| F-PC-013 | Attach a collection | On a Tabs component click **Add tabs > Add page collection**. Or add it to a Viewport or a Viewport Modal. | Composition JSON of the host page. See catalogue B. | See catalogue B. | [VID ZWvozg3cmHw 30:50] [DOC] |
| F-PC-014 | Collection from an experience route | Give a route of an experience an extension point. The route then adds a page to that collection. | `sys_ux_app_route.extension_point` with `app_config` set. PDI example: the route `consumable-split` in the collection "Asset Workspace Modals". | Query routes with `extension_pointISNOTEMPTY^app_configISNOTEMPTY`. The PDI has 38 such routes. | [PDI] |
| F-PC-015 | Limit: no templates | Try to use a page template inside a collection. The docs say UI Builder does not support it. | No record. | Not applicable. | [DOC] |
| F-PC-016 | Limit: sandbox | Bind a collection page to a parent URL parameter. The docs say it cannot read it. To change the calling page, send an event that the calling page handles. | No record. | Not applicable. | [DOC] |
| F-PC-017 | Collections stay editable | Add a page to a collection of a read-only shipped page. Videos say this works without owning the page. | New rows in your application. | Check `sys_scope` of the new route. | [VID RAT6Awh6QDY 14:14] |

`sys_ux_extension_point.controller_dependencies` of the page collection "SOW - Record tabs middle": [PDI]

```json
[
    {
        "definition": {
            "id": "5c4bbb0f43687110cc25ff53e9b8f24e",
            "name": "SOW Record Ctrl"
        },
        "depKey": "sowrecordctrl"
    },
    {
        "definition": {
            "id": "029f04e053610110ac9bddeeff7b1294",
            "name": "Form Controller"
        },
        "depKey": "record"
    }
]
```

The scripted condition sample in F-VAR-012 reads the address `sowrecordctrl`, `inputs`, `inputTable`. Its first part equals the `depKey` above. [PDI] So the `depKey` is the name that bindings use for the controller. Test UIBT-123 proved it for a preset with `controller_dependencies`: the first part of the address is the `depKey`. [TEST] With one `controller`, the address has no controller part.

The test values of one page collection screen, as stored. The key `029f04e053610110ac9bddeeff7b1294` is the sys_id of the controller "Form". [PDI] One public repository has a mixed form. It holds the controller key and the plain keys `table` and `sysId` in one map. [GH]

```json
{
  "029f04e053610110ac9bddeeff7b1294": {
    "inputTable": null,
    "inputSysId": null,
    "inputQuery": null,
    "forcedViewName": null,
    "detailsContext": null,
    "activityLogs": null,
    "inputExtraParams": null,
    "screen": null,
    "fields": null,
    "userPrefs": null,
    "selectedTabIndex": null,
    "inputActionLayoutId": "",
    "shouldDisplayFormErrorsAsPageAlerts": false,
    "shouldSuppressGlobalEvents": false
  }
}
```

## 12. Preview and test values

A test value is a sample value for a URL parameter. UI Builder uses it to show the page in the editor. The docs say: "A UI Builder URL is not the same as the URL when you preview your page". [DOC]

![The editor header with the control "Test values (7)", the width control, undo and redo, Preview and Save.](../images/req-ch17a-07.jpg)

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-PRV-001 | Test values record | Create a page. UI Builder makes one test values row for the variant. | `sys_uib_screen_test_values.screen` = the new screen. `macroponent_config` is empty at first. The editor does not need the row. A hand-made page with no test values row opened in the editor. | Query `sys_uib_screen_test_values` with `screen=<sys_id>`. Test UIBT-04: the first Save inserts one more row with `macroponent` set and an empty `screen`. It does this even when a row with `screen` set exists. Test B1-14: with the row deleted, the editor opens with no error and creates no row. A page with a required URL parameter then shows "Missing test values for URL parameters", and Save and Preview are disabled. The next Save with a value inserts a new row. | [TEST] UIBT-04, B1-14 [PDI] |
| F-PRV-002 | Set test values for parameters | Click the parameters in the editor header. Type values. Click **Apply**. Videos say UI Builder saves the values with the page. | `sys_uib_screen_test_values.macroponent_config` holds a flat JSON map. PDI samples: `{ "table": "incident", "sysId": "ed92e8d173d023002728660c4cf6a7bc" }` and `{ "sysId": "-1", "table": "incident" }`. In one public repository the keys of the map are exactly the names in `sys_ux_app_route.fields` and `.optional_parameters`. Empty parameters hold `""`. See section 6.2. UI Builder writes it at Save, not at Apply (test B1-14). **Apply** only makes the page dirty. After Save the row with `screen` set held `{"word":"alpha"}`, a plain name and value. The test value for Hide component is not stored on the server; a reload loses it. | Query the row after **Apply** and again after **Save**. | [TEST] B1-14 [PDI] [GH] [VID jPsoEgePh_I 19:29] [VID qZfch57NrbY 8:21] |
| F-PRV-003 | Pick a record as test value | Use the record picker for a sys_id parameter. One video says that tabbing out of `table` fills a first sys_id. | As F-PRV-002. | Not checked by us. | [VID jFENqplU9bE 31:50] [VID Y8gfGxmj-zM 35:14] |
| F-PRV-004 | New record test value | Pick "use new record". It fills `-1` as `sysId`. | As F-PRV-002, with `"sysId": "-1"`. | See the second sample in F-PRV-002. | [VID ZWvozg3cmHw 9:11] [PDI] |
| F-PRV-005 | Test values from a template | Create a page from a template. UI Builder says it set some test values. | The source is `sys_uib_template.required_properties`, with `testValue` or `generator` for each parameter. See section 6.1. | Compare the template row with the new test values row. | [PDI] [VID 42ZmioVMfzA 30:10] |
| F-PRV-006 | Test values for a macroponent | Open an imported page that has no test values row and press **Save**. Some rows point to a macroponent and not to a screen. | `sys_uib_screen_test_values.macroponent` set, `screen` empty, `macroponent_config` = `{}`. One step that makes such a row is now known. We imported a hand-made page with no test values row and pressed Save in the editor. The first Save inserted one row of this form. Test B1-14: the first Save of every page makes this row, also for a builder-made page. It stayed `{}` on all 7 pages of the sweep. What it holds was not found. | Query with `macroponentISNOTEMPTY`. | [TEST] B1-14 [PDI] |
| F-PRV-007 | Preview | Click **Preview**. An overlay shows the current variant with the changes that you have not saved. It ignores audiences, conditions and order. | No record changes. | Edit a heading, do not save, click **Preview**. | [DOC] [VID PdfKkQXckoU 15:35] |
| F-PRV-008 | Open URL path | Click **Open URL path**. A new tab opens the saved page. The server checks the audience, the conditions and the order. Then it opens the variant that fits. | No record changes. | Compare with F-PRV-007 on a page with two variants. | [DOC] [VID jPsoEgePh_I 28:30] |
| F-PRV-009 | Open needs a test value | Click **Open** on a page with a required parameter and no test value. Old videos say Open then does not work. | No record. | Not checked on a current release [UNSURE]. | [VID qZfch57NrbY 9:08] [VID xEb6-E0Xk1w 34:57] |
| F-PRV-010 | Preview does not follow impersonation | Impersonate a user and preview. One video says the preview runs under your own session. | No record. | Not checked by us [UNSURE]. | [VID VL4xMBPMKRs 0:02] |
| F-PRV-011 | Test a variant as another user | Impersonate the user. Then use **Open URL path** or the real URL. The editor preview ignores audiences. | No record. | Open SOW Home as a manager and as an agent. | [VID yWdgAjxnxSc 2:26] [DOC] |
| F-PRV-012 | Preview limits | Try to preview an inactive variant or a sub-page of a page collection. The docs say UI Builder does not support this. | No record. | Not applicable. | [DOC] |
| F-PRV-013 | Preview width | Pick a width such as 1024. Tick **Fit** or **Fill**. This is from Utah videos. | No record changes. | Not checked on a current release. | [VID jK1PO0mlar4 30:55] [VID XnWAgdbmD6U 17:25] |
| F-PRV-014 | Breakpoints in the stage | On a responsive page pick a breakpoint in the stage. The docs allow up to three custom breakpoints. | `sys_ux_macroponent.form_factors` and `sys_ux_macroponent.layout.queries`. See section 2.2 and catalogue B. One GitLab repository from December 2025 has a page with two custom breakpoints: `"custom_ff_1": { "max-width": 640, "reference": "macroponent" }` and `"custom_ff_2": { "max-width": 320, "reference": "macroponent" }`. The keys are the `queryId` values in `layout.queries`. See Chapter 4 for the value type `CLIENT_RESPONSIVE_QUERY`. | Query the macroponent. Test UIBT-42 read the breakpoint menu of UI Builder 30.1.12: "Default (Primary) 1281px and up", "Medium (1280px)", "Custom (640px)" for `custom_ff_1`, "Small (500px)". The test page switched at 640 px. | [DOC] [TEST] UIBT-42 [GH] |
| F-PRV-015 | Empty variant at run time | Open a variant that has no content. | The body says "No content available." | See F-PAGE-014. Test UIBT-04 confirms this for a page with `composition` = `[]`. | [TEST] UIBT-04 |

## 13. Save, undo, redo and shared editing

UI Builder writes some records without Save. The create experience dialog and the create page wizard write their rows at **Create**. [TEST] Edits in the editor wait for **Save**. [VID mxQ0GZDhIWA 28:38]

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-SAVE-001 | Save | Click **Save**. | The page macroponent gets the pending changes. One speaker says saving updates the macroponent, which the framework reads to serve the page. The exact set of rows for each kind of edit is in catalogue B, row F-EDT-005. One public repository shows the first save of a page with one Stylized text component. Five fields changed: `composition`, `data`, `layout`, `internal_event_mappings` and `required_translations`. `sys_mod_count` went from 0 to 1. See section 2.4. Our import test shows the first Save of a hand-made page with one Heading. With nothing touched, Save is disabled. The Save sorted the keys of every object in `composition` by name. It added `"preset": null` to the node and `"align"` = `start` to `propertyValues`. Later tests show that this holds only for a node that was selected in the editor. An untouched node stays the same (tests UIBT-20 and UIBT-32). No `align` key was added in the saves of tests UIBT-40 and UIBT-41. It added `"code": ""` to each `required_translations` entry. It set `data`, `state_properties` and `bundles` to `[]` and `internal_event_mappings` to `{}`. `layout`, `form_factors` and `props` did not change. `align` came from selecting the component, not from the Save: in test UIBS-09 only the selected node got the default properties and the key `preset` [TEST]. A second Save with a new label changed only the `message` in `composition` and in `required_translations`. | Read `sys_ux_macroponent.sys_mod_count` before and after. Tests UIBT-20, UIBT-32, UIBT-40 and UIBT-41 saved pages on UI Builder 30.1.12. Save is disabled until the page has a change. Selecting a component turns it on. | [TEST] UIBT-20, UIBT-32, UIBT-40 [GH] [VID nJF6zyjL0M0 14:25] [VID ws0r7SJjJvg 11:23] |
| F-SAVE-002 | Save with the keyboard | Press Ctrl+S or Cmd+S. | As F-SAVE-001. | Press the keys. | [VID mxQ0GZDhIWA 41:44] [VID 9cmCOxE2gaY 18:30] |
| F-SAVE-003 | Save writes the screen event mappings | Add an event handler on a page and save. One video shows that the screen record then has its event mapping field filled. | `sys_ux_screen.event_mappings` (json). 1407 of 1936 screens on the PDI hold mappings. 235 more hold the empty array `[]`. The field was empty on our new test pages. On the first Save of an imported page with no handler, the field changed from empty to `[]`. | Query `sys_ux_screen.event_mappings` after a save. Tests UIBT-20 and UIBT-40 saw the same change to `[]` on UI Builder 30.1.12. | [TEST] UIBT-20, UIBT-40 [VID 5QjZ4e9JHDY 14:20] [PDI] |
| F-SAVE-004 | Update set capture | Save any change. | The rows go to the current update set of the selected application. Our test rows went to "Default". The first Save of an imported Global page wrote three rows to the Global "Default" set: the `sys_ux_macroponent` row, the `sys_ux_screen` row and a new `sys_uib_screen_test_values` row. | Query `sys_update_xml` with `update_set=<sys_id>`. | [TEST] |
| F-SAVE-005 | Undo | Click the undo arrow or press Ctrl+Z or Cmd+Z. The docs say: "You can undo the previous 20 actions". | No record changes until Save. | Make three edits and undo them. | [DOC] [VID PdfKkQXckoU 16:30] |
| F-SAVE-006 | Redo | Click the redo arrow or press Cmd+Y. | No record changes until Save. | Undo, then redo. | [DOC] [VID tIzhbxppOFU 21:46] |
| F-SAVE-007 | Undo limits | Change a data resource, then press undo. The docs say: "You cannot undo and redo changes made in the data shelf." | No record. | Try it. | [DOC] |
| F-SAVE-008 | Does undo cross a save | Save, then press undo. Two videos say undo works across saves. One video says it lasts for the session only. | No record. | Test UIBS-23: yes. After 4 Saves the undo list still held all 7 steps. Undo after a Save works and turns Save on. Defect: an undone performance setting was not written back at the next Save; the `sys_ux_screen_attrs` row kept the undone values. | [TEST] UIBS-23 [VID PdfKkQXckoU 16:30] [VID tIzhbxppOFU 21:46] |
| F-SAVE-009 | Undo list | Click the undo arrow. One video shows a list of steps. | No record. | Not checked. | [VID DRFW2SRc2c8 25:06] |
| F-SAVE-010 | Presence of other editors | Let a second user open the same variant and save. UI Builder shows the avatar of the other editor. | No record known. In our test the avatar "US" showed in the toolbar, left of Undo, after the other user saved. | Use two users in two browser sessions. | [TEST] (2026-11-28; section 16.10.2) [DOC] [VID _-SpcwCjVpU 48:26] |
| F-SAVE-011 | Reload banner and overwrite | Let the other user save first. UI Builder shows a red banner with a **Reload** button. On your save it opens the dialog "Overwrite with your changes?" with **Cancel** and **Overwrite and save**. | The last save wins on the macroponent row. In our test **Cancel** kept the save of the other user. A Table API write by another user gives no banner and no dialog. | Use two users in two browser sessions. | [TEST] (2026-11-28; section 16.10.2) [DOC] [VID 5c1Jn3ZhxgI 15:44] |
| F-SAVE-012 | One developer for one variant | The docs say: "One developer should work on any one variant at a time." | No record. | Not applicable. | [DOC] |
| F-SAVE-013 | Compare versions | Click **Compare versions** at the bottom of UI Builder. A drawer lists changes as Added, Modified, Moved and Deleted. One video says it cannot revert or merge yet. | No record changes. The macroponent record has a related list of versions. | Open the drawer after two saves. | [DOC] [VID _-SpcwCjVpU 46:49] [VID nJF6zyjL0M0 40:00] |
| F-SAVE-014 | Clear the UI Builder cache | Open the editor menu, then **Clear UI Builder cache**. [PDI] Videos show the item under **Developer**. Reload. Videos use it after a component edit and for a blank new page. | Test UIBS-23: a message only: "UI Builder cache has been cleared. Refresh your web browser for these changes to take effect." No REST call was seen and no row was written. If a server cache is flushed was not proven [UNSURE]. The editor keeps its cache in the browser IndexedDB database `UIB` (test UIBW-22; chapter 16, section 16.11.5). This row is the main row for F-WSP-418. | Click it. | [TEST] UIBS-23 [VID LJRnEvM7JFM 16:44] [VID q3kf0-f7wsY 12:41] |
| F-SAVE-015 | Builder Assistant on save | Save a page. Read the issue marker. Videos show issues such as a button with no event. | The check itself writes nothing (test UIBS-23). Only a dismissal writes a row, at Save. The PDI has a diagnostic rule named "button event empty" with `category` = `broken_item` and `severity` = `error`. It fits the issue in the videos. A dismissed issue goes to `sys_ux_diagnostic_rule_dismiss`. See F-SET-035, F-SET-036 and section 5.1. | Add a button with no handler and save. UI Builder 30.1.12 shows the issues behind a badge next to Preview. A Button with no event mapping gives the error "Buttons need at least one event to work." The error does not stop a Save. | [TEST] UIBT-26, UIBS-23 [PDI] [VID 0BHBzarHrT8 14:40] [VID 5c1Jn3ZhxgI 17:32] |
| F-SAVE-016 | Protected record notice | Try to change a record with a protection policy. The docs say UI Builder notifies you. | `sys_ux_macroponent.sys_policy`. On the PDI 561 macroponents have `read` and 2 have `protected`. | Query `sys_ux_macroponent` with `sys_policy=protected`. | [DOC] [PDI] |

## 14. Editing in another scope

One experience often holds records from many scopes. The SOW experience has routes and screens from more than ten applications. The links between them are reference fields, never the scope. [PDI]

| ID | Feature | What you do in UI Builder | Records and JSON that result (table.field) | How to verify | Evidence |
|---|---|---|---|---|---|
| F-SCOPE-001 | Scope banner | Open a variant whose scope differs from the picker. A banner says: "Different application scope. The Variant is in Service Operations Workspace ITSM Common." | No record changes. The banner for a page reads: "Different application scope. The page is in TT10 Scoped Test." We saw it on an imported page of scope `x_906694_tt10` while UI Builder was in Global. | Open the SOW Home variant "Service desk landing page PAR SNC" with another application selected. Test UIBT-80 saw the banner for a Fluent page: "Different application scope. The page is in UIBM T80 Fluent." Save was disabled. | [TEST] UIBT-80 [PDI] |
| F-SCOPE-002 | Edit in original scope | Click **Edit in original scope** on the banner. | UI Builder switches the application. The docs say the platform scope changes too. In test UIBT-83 the banner read "You are editing in the UIBM T80 Fluent application scope." The header picker still showed "Global". After the Save the current application of the session was `global`. That is one observation. | Read the picker after the click. | [PDI] [DOC] [TEST] UIBT-83 [VID XWp6TWkIf5w 0:56] |
| F-SCOPE-003 | Read-only settings in another scope | Read the variant settings without switching. **Name** and **Order** are greyed. **Manage conditions**, **Manage audiences** and **Delete** are disabled. **Duplicate** and **Open records** stay active. | No record changes. | See the screenshot in section 8. | [PDI] |
| F-SCOPE-004 | Scope of a new page | Set the picker before you create the page. The docs say you cannot change the scope of a page later. | `sys_scope` and `sys_package` of all rows of the page. | See F-EXP-019. | [DOC] [TEST] |
| F-SCOPE-005 | A page in one scope inside an experience of another scope | Open a shipped experience. Set the picker to your application. Create a page or duplicate a variant. | The new rows get your scope. They point to the shipped app configuration by `app_config`. | Query `sys_ux_screen` with `app_config=<SOW sys_id>` and group by `sys_scope`. | [PDI] [VID BbkUbv8BfAI 7:51] |
| F-SCOPE-006 | Shipped variants are read-only | Open a shipped variant such as "Record SNC". Videos say UI Builder locks it. Duplicate it to change it. | No record changes. | Open one in the editor. | [VID FQXrSCSOnLg 1:49] [VID lOoVB0NFNCc 1:39] |
| F-SCOPE-007 | Default page properties land in the picker scope | Open an experience while the picker shows another application. | See F-SET-018. A visit can write rows in the selected application. An imported experience that already held `chrome_header` and `chrome_footer` got no new row when we opened it. | See F-SET-018. | [TEST] |
| F-SCOPE-008 | Global, a named global application and an `x_` scope | Create the same experience in each case. | Global and a named application with the scope string `global` both serve at `/now/`. An `x_` scope serves at `/x/<vendor>/`. The named global application still stamps its own sys_id in `sys_scope`. Our tests with the ServiceNow SDK proved the named case. One GitLab repository from December 2025 is such a named application. All its 31 records have `sys_package` = Global and `sys_scope` = the application. Each record file also holds a `sys_claim` element with `claim_owner_scope` and `claim_timestamp`. When the platform writes `sys_claim`: not yet observed [UNSURE]. An import test confirms the `x_` case for hand-made rows: the page of scope `x_906694_tt10` rendered at `/x/906694/uibm-it-1s/home`. | See F-EXP-004 and Chapter 14. Test UIBT-03 wrote the named global case by Table API with `sysparm_transaction_scope`. UI Builder shows that app as its own scope. Test UIBT-80 installed the `x_` case with Fluent `Record()` rows. | [TEST] UIBT-03, UIBT-80 [GH] |
| F-SCOPE-009 | Domain of a variant | Open a variant from another domain. The docs say it is read-only. Switch the domain, edit it, or create an override. | `sys_ux_screen.sys_domain`. | Needs a domain-separated instance. | [DOC] [PDI] |
| F-SCOPE-010 | Delegated developers | Give a user development rights at the UI Builder level in ServiceNow Studio. | Not yet observed [UNSURE]. | Not checked. | [DOC] |
| F-SCOPE-011 | Roles for these features | Most tasks need `ui_builder_admin`. The docs ask for `admin` to add audiences and to create a page from a legacy template. | No record. | See Chapter 15. | [DOC] |
| F-SCOPE-012 | Limit: a component deploy with `--force` can delete pages | Do not run `snc ui-component deploy --force` for a scope that holds UI Builder pages. Keep coded components in their own scope. | The package source lists the tables that `--force` cleans. `sys_ux_macroponent` is one of them. The deploy deletes each row of those tables in the target scope that is not part of the build. A UI Builder page is a `sys_ux_macroponent` row. The command is in the npm package `@servicenow/cli`. We read version 24.0.1 as source. Version 30.2.0 names the same tables and more. A test with version 30.2.0 proved it: a forced deploy deleted two decoy rows of the scope, and a later one deleted a live page variant [TEST]. See Chapter 12. | Never test this in a scope with pages that you need. | [NPM] [TEST] |

## 15. Features seen only in videos, not yet verified

The rows below have video evidence only. A script made the list on 2026-11-28 from the tables of this chapter. A row is in the list by one rule. Its cell "Evidence" holds video tags, and the row holds none of the tags TEST, PDI, DOC, SDK, GH, NPM and SHARE. Each row needs a test before the transpiler relies on it.

| ID | Feature | Video evidence |
|---|---|---|
| F-HOME-023 | What's new | [VID PdfKkQXckoU 19:10] [VID eB1Kr7kp1_4 32:07] |
| F-HOME-024 | Help | [VID jK1PO0mlar4 34:50] |
| F-HOME-026 | Create an application from the home | [VID Akpc0xarW6s 17:26] |
| F-HOME-027 | Build an experience with AI | [VID 5c1Jn3ZhxgI 5:50] [VID 0BHBzarHrT8 10:10] |
| F-HOME-028 | Open UI Builder from a platform record | [VID i6YusOVasao 6:34] [VID 6AXWj4RRiSs 4:49] |
| F-HOME-030 | UI Builder inside App Engine Studio | [VID cGVDIlO0oco 1:38] |
| F-EXP-018 | Notice after create | [VID hQPiCLRBzz0 0:00] |
| F-EXP-028 | Portal from App Engine Studio | [VID cGVDIlO0oco 1:38] [VID U0ypBJ72syQ 16:07] |
| F-SET-009 | Compare variants | [VID lOoVB0NFNCc 2:29] |
| F-PAGE-029 | Page vanishes from the list | [VID E9FhNpk0Mwk 9:51] |
| F-PAR-005 | Changing required parameters later | [VID QjHOqdHRybk 41:16] |
| F-PAR-010 | Parameters in variant conditions | [VID d12QpbiARCs 3:06] |
| F-PAR-011 | Template parameters cannot be added in the wizard | [VID rYC-uvFaa_8 22:25] |
| F-VAR-004 | A variant inherits the page parameters | [VID y03GPgfuNJA 29:00] |
| F-VAR-011 | Visual condition builder | [VID s9lgAOYkCvg 31:18] [VID WdDIT1QM7JM 18:37] |
| F-VAR-029 | Which record "Open page definition" opens | [VID QjHOqdHRybk 29:30] [VID ZIYIAdQ52uA 2:07] |
| F-SUB-008 | Hide a sub-page tab | [VID ZIYIAdQ52uA 2:38] |
| F-SUB-009 | Inherited data resources | [VID Y8gfGxmj-zM 248:42] |
| F-SUB-011 | Nested sub-pages | [VID RAT6Awh6QDY 49:21] [VID 5p6KRg4zMdg 4:30] |
| F-PC-007 | Warning in the editor | [VID ZWvozg3cmHw 17:16] |
| F-PC-017 | Collections stay editable | [VID RAT6Awh6QDY 14:14] |
| F-PRV-003 | Pick a record as test value | [VID jFENqplU9bE 31:50] [VID Y8gfGxmj-zM 35:14] |
| F-PRV-009 | Open needs a test value | [VID qZfch57NrbY 9:08] [VID xEb6-E0Xk1w 34:57] |
| F-PRV-010 | Preview does not follow impersonation | [VID VL4xMBPMKRs 0:02] |
| F-PRV-013 | Preview width | [VID jK1PO0mlar4 30:55] [VID XnWAgdbmD6U 17:25] |
| F-SAVE-002 | Save with the keyboard | [VID mxQ0GZDhIWA 41:44] [VID 9cmCOxE2gaY 18:30] |
| F-SAVE-009 | Undo list | [VID DRFW2SRc2c8 25:06] |
| F-SCOPE-006 | Shipped variants are read-only | [VID FQXrSCSOnLg 1:49] [VID lOoVB0NFNCc 1:39] |

This catalogue has 265 feature rows. 28 rows have video evidence only. Two more rows have only video tags in the cell "Evidence", but another cell of the row holds the tag TEST or PDI: F-SET-028 and F-VAR-028. The list leaves them out.

Records in a public repository now back five items that were on this list. They are the rows of a new variant (F-VAR-002), the rows of a variant delete (F-VAR-025), the role `canvas_user` on a new experience (F-EXP-015), the `suffix` values (F-SET-031) and the `chrome_toolbar` JSON (F-SET-022). [GH] Those items left the list or changed below.

### 15.1 Single statements from videos

An older form of this section listed single statements, not rows. The table keeps each statement with its old wording. It names the rows that cite the same place in the same video, and the tags that those rows hold now. The tag names in the last column have no brackets. A tag on a row does not always cover the statement itself, so read the row. "none" means that no row cites the place. Such a statement still has video evidence only, unless its own text names a test.

| Statement from a video | Rows that cite the same video place | Tags of those rows now |
|---|---|---|
| The home shows at most five cards under **Recently opened**. [VID NXf4ynzcjXU 4:08] | F-HOME-003, F-HOME-025 | F-HOME-003: PDI, TEST, video; F-HOME-025: TEST, video |
| The Components tab appears only after a system property turns on the component builder. [VID NVLiXXY1BDc 29:50] | F-HOME-009 | F-HOME-009: PDI, video |
| The home search finds experiences and page collections. [VID m0IgJA-F8ew 12:40] | F-HOME-014 | F-HOME-014: PDI, UNSURE, video |
| **What's new**, the help list and the light and dark toggle of the builder. [VID PdfKkQXckoU 19:10] [VID jK1PO0mlar4 34:50] [VID s9lgAOYkCvg 25:44] | F-HOME-023, F-HOME-024, F-HOME-025 | F-HOME-023: video; F-HOME-024: video; F-HOME-025: TEST, video |
| **Create app** on the Quebec home. [VID Akpc0xarW6s 17:26] | F-HOME-026 | F-HOME-026: UNSURE, video |
| The banner "Build an experience now with AI" and its flow. [VID 5c1Jn3ZhxgI 5:50] | F-HOME-027 | F-HOME-027: UNSURE, video |
| The UI Builder AI agent in the Now Assist panel, which answers questions and edits the page. [VID gdUJabkvhUA 1:37] | none | no row cites this place |
| **ServiceNow tools > Edit page > Open in UI Builder** in a running workspace. [VID _-SpcwCjVpU 49:14] | F-HOME-029 | F-HOME-029: PDI, UNSURE, video |
| UI Builder embedded in App Engine Studio, and the App Engine Studio starters for a portal and a workspace. [VID cGVDIlO0oco 1:38] | F-HOME-030, F-EXP-028 | F-HOME-030: video; F-EXP-028: UNSURE, video |
| A registry row without an Admin panel does not show in UI Builder. [VID Akpc0xarW6s 18:19] | F-HOME-008, F-EXP-023 | F-HOME-008: PDI, UNSURE, video; F-EXP-023: TEST, video |
| The app shell field locks after the first save. [VID Akpc0xarW6s 21:54] Test B1-16 saw another form on UI Builder 30.1.12: no app shell field exists after Create (row F-EXP-012). [TEST] | F-EXP-012 | F-EXP-012: TEST, video |
| The message that UI Builder created basic access controls. [VID hQPiCLRBzz0 0:00] | F-EXP-018 | F-EXP-018: video |
| **Open access controls** in the experience settings. [VID MM24xvPPTD8 0:50] Test B1-16 saw the link on UI Builder 30.1.12. It opens the ACL list with the query `name=now.<path>.*`. [TEST] | F-SET-017 | F-SET-017: TEST, video |
| UI Builder writes `chrome_toolbar` with the type `string`. [VID z27BOcWKqQM 6:31] Test B1-16 saw `json` on UI Builder 30.1.12, and a 2024 repository shows `json` too. [TEST] This book follows the test (row F-SET-023). | F-SET-023 | F-SET-023: GH, TEST, video |
| The effect of the "suffix" field of a page property at run time. [VID vAF0j2it14U 5:41] | F-SET-031 | F-SET-031: GH, PDI, UNSURE, video |
| A blank page on refresh for old Portal App Shell experiences with an empty `parent_app`. [VID 2EV9klT590g 9:36] Our test did not reproduce it. Such a page loaded 51 of 51 times with a hard reload on UI Builder 30.1.12 on dev435256, with its theme and its logo (test UPGRADE-TEST, part 4). [TEST] The test ran as `admin` only, with a warm cache, on a page with one text component. A forum post relays the fault as PRB1625935, on about 2 loads in 10. [COMM] The video and the problem record may be out of date (row F-EXP-022). | F-EXP-022 | F-EXP-022: COMM, PDI, TEST, video |
| The names and the count of the tabs in the settings: General, Branding and theme, Side navigation, Utilities. [VID k8ORDYeI7fQ 6:38] | F-SET-011, F-SET-028 | F-SET-011: PDI, video; F-SET-028: PDI, TEST, video |
| The page collections list at the end of the experience overview. [VID jK1PO0mlar4 27:15] | F-SET-001, F-SET-010 | F-SET-001: PDI, video; F-SET-010: TEST, UNSURE, video |
| The wizard texts "Looks good", "Use template" and "Continue". [VID gsV8oXPJ79U 1:15] | F-PAGE-003, F-PAGE-020 | F-PAGE-003: PDI, TEST, video; F-PAGE-020: TEST, UNSURE, video |
| The camelCase validation of parameter names. [VID jPsoEgePh_I 16:14] | F-PAR-007 | F-PAR-007: TEST, UNSURE, video |
| The message "Parameters will be synced". [VID -OicoBuL4pY 8:30] | F-PAR-008 | F-PAR-008: TEST, UNSURE, video |
| A missing required parameter gives a "not found" page. [VID -OicoBuL4pY 9:08] | F-PAR-004 | F-PAR-004: TEST, video |
| The access controls step of the old create page dialog. [VID qZfch57NrbY 7:31] The dialog of UI Builder 30.1.12 has no such step and writes no ACL (test UIBS-03). [TEST] | F-PAR-009 | F-PAR-009: PDI, UNSURE, video |
| A page that uses the Standard record template must have the path `record`. [VID Xzd9dt6Lu-w 1:35] | F-PAGE-018 | F-PAGE-018: GH, PDI, video |
| A simple list page must have the path `simple-list`. [VID D_1qP3bbP34 37:25] | F-PAGE-019 | F-PAGE-019: PDI, TEST, UNSURE, video |
| A page leaves the page list when its route gets a composition element id. [VID E9FhNpk0Mwk 9:51] | F-PAGE-029 | F-PAGE-029: UNSURE, video |
| A duplicated variant keeps the order of the original. [VID QZaDPqlX6mw 38:19] | none | no row cites this place |
| The Tokyo duplicate lost event mappings and doubled client scripts. [VID NjvDtO5U8X0 5:48] | F-VAR-023 | F-VAR-023: TEST, UNSURE, video |
| "Create a variant page" from a source page. [VID sWBpJKOoWrs 28:09] | F-VAR-024 | F-VAR-024: TEST, video |
| Variant conditions are case sensitive and take one `=`. [VID d12QpbiARCs 5:39] | F-VAR-009 | F-VAR-009: PDI, TEST, video |
| The visual condition builder for variants. [VID s9lgAOYkCvg 31:18] | F-VAR-011 | F-VAR-011: video |
| The lowest order wins. See section 8.1. [VID VEwmfs3HHwI 42:50] | F-VAR-008 | F-VAR-008: TEST, video |
| UI Builder lists a new variant from "create a variant page" first, and it renders by default. [VID sWBpJKOoWrs 29:24] | none | no row cites this place |
| Deleting the default variant leaves the other variants in service. The records of the delete are known. The run-time result is open. [VID ws0r7SJjJvg 3:58] | F-VAR-026 | F-VAR-026: GH, TEST, UNSURE, video |
| A guest sees a page whose variant has an audience with the role `public`. [VID i6YusOVasao 21:07] | F-VAR-018 | F-VAR-018: GH, PDI, TEST, video |
| The entries of the Developer menu. [VID P_y1r0GncR4 8:28] On dev435256 the editor has no Developer menu; see F-VAR-028. [PDI] | F-VAR-028 | F-VAR-028: PDI, video |
| "Child screens" as a related list on the page definition record. [VID ZIYIAdQ52uA 2:22] | none | no row cites this place |
| **Edit content** and **Save and continue** for sub-pages. [VID 5p6KRg4zMdg 4:30] | F-SUB-002, F-SUB-011 | F-SUB-002: PDI, video; F-SUB-011: video |
| The warning "You're editing content in a page collection". [VID ZWvozg3cmHw 17:16] | F-PC-006, F-PC-007 | F-PC-006: DOC, GH, PDI, UNSURE, video; F-PC-007: video |
| A sidebar tab from a page collection needs an icon to show. [VID RAT6Awh6QDY 26:08] | none | no row cites this place |
| Opening a large page collection can hang UI Builder. [VID 4RE0EzG6bjk 14:10] | none | no row cites this place |
| The picker for a page collection lists several records for one collection. [VID ZWvozg3cmHw 30:50] | F-PC-013 | F-PC-013: DOC, video |
| UI Builder saves test values with the page, and they survive closing the window. [VID qZfch57NrbY 8:21] Test B1-14 confirmed it for URL parameter values after a Save. The Hide component test value is not stored. [TEST] | F-PRV-002 | F-PRV-002: GH, PDI, TEST, video |
| Tabbing out of `table` fills a first sys_id as test value. [VID Y8gfGxmj-zM 35:14] | F-PRV-003 | F-PRV-003: video |
| **Open** does not work without a test value for a required parameter. [VID qZfch57NrbY 9:08] | F-PRV-009 | F-PRV-009: UNSURE, video |
| The preview runs under your own session during impersonation. [VID VL4xMBPMKRs 0:02] | F-PRV-010 | F-PRV-010: UNSURE, video |
| Preview width, **Fit** and **Fill**. [VID jK1PO0mlar4 30:55] | F-PRV-013 | F-PRV-013: video |
| Undo works across saves, or for the session only. [VID PdfKkQXckoU 16:30] [VID tIzhbxppOFU 21:46] | F-SAVE-005, F-SAVE-006, F-SAVE-008 | F-SAVE-005: DOC, video; F-SAVE-006: DOC, video; F-SAVE-008: TEST, video |
| The step list on the undo arrow. [VID DRFW2SRc2c8 25:06] | F-SAVE-009 | F-SAVE-009: video |
| **Clear UI Builder cache** fixes a blank new page. [VID q3kf0-f7wsY 12:41] | F-SAVE-014 | F-SAVE-014: PDI, TEST, UNSURE, video |
| The Builder Assistant and its issue list. [VID 5c1Jn3ZhxgI 17:32] | F-SAVE-015 | F-SAVE-015: PDI, TEST, video |
| A code diff in compare versions. [VID m8g-rq7ycQs 20:07] | F-HOME-017, F-HOME-029 | F-HOME-017: TEST, video; F-HOME-029: PDI, UNSURE, video |
| The **Update layout** wizard marks a variant with a red dot, then an orange dot. [VID 42ZmioVMfzA 48:40] | F-PAGE-028 | F-PAGE-028: DOC, UNSURE, video |
| The Unified Navigation landing page takes variants like any page. [VID UIpIx6n_uyg 40:45] | none | no row cites this place |

## 16. Open tests for this catalogue

These tests would close the largest gaps. Each one is a write on the PDI followed by a read of `sys_update_xml`.

| Test | Closes |
|---|---|
| Create one experience for each of the other four app shells. PARTLY DONE [TEST]: test UIBT-13 wrote Portal App Shell and UXR Base Experience Shell experiences by Table API. The dialog of UI Builder was not used. | F-EXP-007 to F-EXP-010 |
| Create an experience with no roles. | F-EXP-017 |
| Change title, description, URL path, landing path and roles in the settings. | F-SET-013 to F-SET-017 |
| Add one side navigation item. Toggle notifications, global search and one alert setting. DONE [TEST]: test B1-16. | F-SET-022, F-SET-023, F-SET-025 to F-SET-027 |
| Create pages of each type, with and without "Build responsive". PARTLY DONE [TEST]: tests UIBS-03 and B1-11 made both responsive modes and the types None and Record. Dashboard, Knowledge base and List were not tried. | F-PAGE-010, F-PAGE-013 |
| Create a page from Standard record. Create one from a legacy template in both modes. | F-PAGE-003, F-PAGE-005 |
| Add one required and one optional parameter to a page with two variants. | F-PAR-002, F-PAR-006, F-PAR-008 |
| Add a variant from scratch. Duplicate it. Rename it. Delete it. | F-VAR-002, F-VAR-005, F-VAR-020, F-VAR-025 |
| Two variants with orders 0 and 10, then swapped. DONE [TEST]: see section 8.1. | F-VAR-008 |
| Add a viewport with one sub-page. DONE [TEST]: test B1-15 made two sub-pages in the editor. Test UIBT-12 wrote the rows by Table API. | F-SUB-001 |
| Create a page collection with one page. | F-PC-001, F-PC-006 |
| Set test values, check before and after Save. DONE [TEST]: test B1-14. | F-PRV-002 |
| Change one performance setting. | F-PAGE-027 |
| Star one experience. Switch the list view. Toggle dark mode. Then search `sys_user_preference` for new rows. | F-HOME-003, F-HOME-007, F-HOME-015, F-HOME-025 |
| Click **Scan all issues** on a test experience. Dismiss one issue. Then query `sys_ux_diagnostic_rule_dismiss`. | F-SET-004, F-SET-036, F-SAVE-015 |
| Save the experience settings once with one side navigation item. Read the five rows. DONE [TEST]: test B1-16. | F-SET-039, F-SET-025, F-SET-026 |
| Create a page from the List template with the copy choice. Count the rows by table. Then delete the page. | F-PAGE-030, F-PAGE-031, F-PAGE-016, F-ROUTE-016 |
| Two variants with the order 0 and one audience each. Open the page as a user with both roles. DONE [TEST] in test UIBT-109: the lower `sys_ux_screen.sys_id` wins. | F-VAR-036 |
| Rename an audience. | F-VAR-035 |
| Create an experience in a scope that starts with `x_snc_`, if the PDI allows such a scope. Read the ACL name. | F-EXP-016 |

Some of these tests need a second test user. Ask the owner of the PDI before you create one.

## 17. Evidence summary of this catalogue

This table counts the feature rows of catalogue A by their best evidence. A script made it on 2026-11-28 from the tables of this chapter. The script reads every cell of a row, not only the cell "Evidence". Each row is in one of the first four groups.

| Group | Rows |
|---|---|
| All feature rows | 265 |
| Rows with the tag TEST | 129 |
| Rows with the tag PDI and without TEST | 79 |
| Rows without TEST and PDI, with code or file evidence: the tags SDK, GH, NPM or SHARE | 4 |
| Rows with document, video or community evidence only: the tags DOC, VID or COMM | 53 |
| Of these: rows with video evidence only (the list in the section before) | 28 |
| Rows that hold one or more UNSURE tags, in any group | 45 |

The tag names in this table have no brackets, so a tag count does not count them. A TEST tag in a row does not prove every sentence of that row. Read the row to see which part the test covers.
