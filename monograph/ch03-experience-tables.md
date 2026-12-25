# Chapter 3. Record model 1: the experience skeleton tables

## 3.1 Scope of this chapter

An experience is one web application with its own URL path. UI Builder stores an experience as rows in a small set of tables. This chapter calls that set the experience skeleton.

The skeleton holds no page content. Page content lives in `sys_ux_macroponent`, which Chapter 4 describes. A macroponent is the record that stores one page, one app shell or one component as JSON.

The chapter covers these tables:

| Group | Tables |
|---|---|
| Experience | `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app`, `sys_ux_app_property` |
| Category | `sys_ux_experience_category`, `sys_ux_registry_m2m_category` |
| Routes | `sys_ux_app_route`, `sys_ux_dependent_route`, `sys_ux_interoperable_route`, `sys_ux_m2m_interoperable_route_applicability`, `sys_ux_route_permission` |
| Pages and variants | `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_screen_attrs`, `sys_uib_screen_test_values` |
| Conditions | `sys_ux_screen_condition`, `sys_ux_screen_type_condition_script` |
| Audiences | `sys_ux_applicability`, `sys_ux_applicability_m2m_screen`, `sys_ux_applicability_m2m_list`, `sys_ux_applicability_m2m_layout`, `sys_ux_criteria_m2m_inclusion`, `sys_ux_criteria_m2m_exclusion` |
| Settings | `sys_ux_page_property`; the schema rows for `chrome_header` in `sys_ux_type` and `sys_ux_interface` |
| Dynamic routes | `sys_ux_dynamic_route_config`, `sys_ux_dynamic_route_mapping` |
| Legacy | `sys_ux_page`, `sys_ux_page_element`, the three tables that extend it, the slot, picker and event tables, and the `sys_aw_*` tables of old exports |

All row counts come from the instance dev435256 on 2026-11-26. [PDI] The counts were taken before our write tests. Our tests added a few rows after that.

The UI Builder words map to tables as follows.

| UI Builder word | Table | Evidence |
|---|---|---|
| Experience | `sys_ux_page_registry` plus `sys_ux_app_config` | [PDI] [TEST] |
| Page | `sys_ux_app_route` plus `sys_ux_screen_type` | [TEST] |
| Variant | `sys_ux_screen` | [PDI] [TEST] |
| Audience | `sys_ux_applicability` | [PDI] |
| Page parameter (required) | `sys_ux_app_route.fields` | [PDI] [GH] |
| Page parameter (optional) | `sys_ux_app_route.optional_parameters` | [PDI] [GH] |
| Experience setting | `sys_ux_page_property` | [PDI] [TEST] |

The instance has no table named `sys_ux_macroponent_category`, `sys_ux_app_category` or `sys_ux_composition`. [PDI] A "variant" is a `sys_ux_screen` row. An "app category" is a `sys_ux_experience_category` row joined by `sys_ux_registry_m2m_category`. [PDI]

**A table count from outside.** A blog of a practitioner lists 117 tables with the prefix `sys_ux_`, with their labels, "as of Washington DC". [COMM] ([The tables behind UI Builder](https://reecepoulsen.hashnode.dev/the-tables-behind-ui-builder), 2024-08-21) It is a report, not our read.

- Our own count is wider and newer. dev435256 on Brazil has 157 tables whose names start with `sys_ux_`, `sys_uib_` or `sys_declarative_` (chapter 16, section 16.2.1). [PDI] Appendix A lists 226 tables in all.
- The web notes name 23 tables of the blog list as worth a check: `sys_ux_auto_reflow_engine`, `sys_ux_auto_reflow_rule`, `sys_ux_children`, `sys_ux_children_layout`, `sys_ux_children_slot`, `sys_ux_content_picker`, `sys_ux_content_placeholder_elem`, `sys_ux_custom_content_root_elem`, `sys_ux_diagnostic_rule`, `sys_ux_dynamic_route_config`, `sys_ux_dynamic_route_mapping`, `sys_ux_interface`, `sys_ux_lib_presource`, `sys_ux_macroponent_rule`, `sys_ux_macroponent_type`, `sys_ux_managed_service_worker`, `sys_ux_route_permission`, `sys_ux_seo_sitemap_config`, `sys_ux_sitemap_definition`, `sys_ux_template_type`, `sys_ux_type`, `sys_ux_unified_cache_version` and `sys_ux_view_rules_configuration`.
- All 23 names stand in Appendix A. [PDI] So the blog list names no table of these 23 that our dictionary read lacks. We did not compare the other 94 names. [UNSURE]

## 3.2 The skeleton in one picture

![Reference fields between the experience skeleton tables](../diagrams/ch03-skeleton-tables.svg)

The arrows show which field holds which sys_id. A sys_id is the 32-character key of a row.

| From | Field | To | Meaning |
|---|---|---|---|
| `sys_ux_page_registry` | `root_macroponent` | `sys_ux_macroponent` | The app shell of the experience |
| `sys_ux_page_registry` | `parent_app` | `sys_ux_app` | The outer frame that hosts the experience |
| `sys_ux_page_registry` | `admin_panel` + `admin_panel_table` | `sys_ux_app_config` | The settings record of the experience |
| `sys_ux_page_registry` | `page` | `sys_ux_page` | Legacy shell only |
| `sys_ux_page_property` | `page` | `sys_ux_page_registry` | The experience that owns the setting |
| `sys_ux_page_property` | `route` | `sys_ux_app_route` | Optional: the setting applies to one route |
| `sys_ux_registry_m2m_category` | `page_registry` | `sys_ux_page_registry` | The experience to tag |
| `sys_ux_registry_m2m_category` | `experience_category` | `sys_ux_experience_category` | The tag (Workspace or Portal) |
| `sys_ux_app_route` | `app_config` | `sys_ux_app_config` | The experience that owns the route |
| `sys_ux_app_route` | `screen_type` | `sys_ux_screen_type` | The screen collection the route serves |
| `sys_ux_app_route` | `parent_macroponent` | `sys_ux_macroponent` | The shell or page that shows the route |
| `sys_ux_app_route` | `extension_point` | `sys_ux_extension_point` | The page collection the route joins |
| `sys_ux_screen` | `screen_type` | `sys_ux_screen_type` | The collection the variant belongs to |
| `sys_ux_screen` | `app_config` | `sys_ux_app_config` | The experience that owns the variant |
| `sys_ux_screen` | `macroponent` | `sys_ux_macroponent` | The page that the variant shows |
| `sys_ux_screen` | `parent_macroponent` | `sys_ux_macroponent` | Same parent as the route |
| `sys_ux_screen_condition` | `screen` | `sys_ux_screen` | The variant that the script gates |
| `sys_ux_screen_type_condition_script` | `screen_type` | `sys_ux_screen_type` | The collection that the script serves |
| `sys_ux_applicability_m2m_screen` | `screen`, `applicability` | `sys_ux_screen`, `sys_ux_applicability` | An audience on a variant |
| `sys_uib_screen_test_values` | `screen` | `sys_ux_screen` | Preview values for a variant |

Nothing in `sys_ux_app_config` points to the registry row. The link goes one way, from `sys_ux_page_registry.admin_panel` to the app configuration. [GH] [PDI]

No row links by scope. One experience can hold routes and screens from many scopes. The Service Operations Workspace (SOW) experience has rows from more than ten scopes. The link is always a reference field such as `app_config`, `screen_type` or `parent_macroponent`. [PDI]

## 3.3 Columns that every table shares

Almost every table in this chapter extends `sys_metadata`. The table `sys_metadata` is the parent of all application files. [PDI] The tables inherit the columns below. The field tables in this chapter do not repeat them.

| Field | What it holds | Sample from our test |
|---|---|---|
| `sys_id` | Key of the row | `2ae1f47183f01310d6401665eeaad345` |
| `sys_class_name` | Table name of the row | `sys_ux_page_registry` |
| `sys_scope` | Application scope (reference to `sys_scope`) | `8d3077db83e41310d6401665eeaad336` or `global` |
| `sys_package` | Package that owns the row | Same as `sys_scope` in our tests |
| `sys_policy` | Protection policy; empty, `read` or `protected`. On `sys_ux_macroponent`, `read` makes the page read-only: the Table API refuses a write also for `admin`, and UI Builder shows "Read-only. The page definition has a protection policy." (test UPGRADE-TEST2, chapter 16, section 16.9.15) [TEST] Test UIBW-03 proved that the field alone is the cause: a Global test row that got `read` by an update set commit is refused in the same way. The classic form says "This item is read-only based on its protection policy." The Table API cannot set or clear the field; a commit can set it. A second commit with an empty `sys_policy` does not clear `read` (test UIBT-201). A custom Global page with `read` shows NO read-only banner in UI Builder (test UIBT-201). A generator must never write `sys_policy` (chapter 16, section 16.8.3). [TEST] | empty |
| `sys_name` | Display name copy | `UIBM UIB Scoped` |
| `sys_update_name` | `<table>_<sys_id>`; key of the update set entry | `sys_ux_page_registry_2ae1f47183f01310d6401665eeaad345` |
| `sys_created_on`, `sys_created_by` | Create time and user. The instance stores the time in UTC. | `2026-11-27 06:17:59`, `admin` |
| `sys_updated_on`, `sys_updated_by` | Last change time and user | `2026-11-27 06:17:59`, `admin` |
| `sys_mod_count` | Number of changes | `0` |

Five skeleton tables also have domain fields: `sys_ux_screen`, `sys_ux_page_property`, `sys_ux_applicability` and the two dynamic route tables. [PDI] The legacy table `sys_ux_custom_content_root_elem` has them too. [PDI] The domain fields are `sys_domain` and `sys_domain_path`. Tables `sys_ux_screen` and `sys_ux_applicability` also have `sys_overrides`. Field `sys_overrides` is empty on all 1926 screens of the instance. [PDI]

The documentation describes how domain separation uses these fields. A variant in another domain is read only. The action **Create Override** makes a deep copy of the page definition for the current domain. The copy does not take the screen conditions and the audiences. [DOC] We did not test an override, so the exact rows that it writes are not confirmed. [UNSURE]

The update XML of a table with a domain field has one extra attribute. The root element reads `<record_update sys_domain="global" table="sys_ux_screen">`. [TEST] [SHARE] Section 3.19 shows the full XML.

## 3.4 `sys_ux_page_registry` (UX Application)

### Purpose

One row is one experience. The row binds a URL path to three things: an app shell, a parent application and a settings record. [PDI] An app shell is a macroponent with category `chrome` that draws the frame around the pages.

The classic menu path is Now Experience Framework > Experiences. [VID QjHOqdHRybk 25:14] The list title is "UX Application". [VID i6YusOVasao 1:38]

![The `sys_ux_page_registry` form of "UIBM UIB Global". The related list tabs are UX Page Properties (2) and UX Application Category M2Ms.](../images/req-ch03-01.jpg)

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 150, in 84 scopes. The largest groups are `global` 24, `sn_sns` 6, `sn_mobile_card_bui` 5, `sn_ui_builder` 5 and `sn_vsc` 5. [PDI]
- Linked from: `sys_ux_page_property.page`, `sys_ux_registry_m2m_category.page_registry`, `sys_ux_app.primary_experience`, `sys_ux_custom_content_root_elem.applicable_page`. [PDI]

### Fields

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_page_registry.title` | Title | translated_field (255) | | | | Name of the experience | `Service Operations Workspace` [PDI] |
| `sys_ux_page_registry.path` | URL path | string (255) | | yes | | URL segment of the experience, without a prefix | `sow`, `uibm-uib-scoped`, `workspace/agent` [PDI] [TEST] |
| `sys_ux_page_registry.active` | Active | boolean | | | `true` | Turns the experience on or off | `true` [TEST] |
| `sys_ux_page_registry.root_macroponent` | App Shell UI | reference | `sys_ux_macroponent` | | | The app shell macroponent | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) [TEST] |
| `sys_ux_page_registry.parent_app` | Parent App | reference | `sys_ux_app` | | | The outer frame that hosts the experience | `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell) [TEST] |
| `sys_ux_page_registry.admin_panel` | Admin panel | document_id | table named in `admin_panel_table` | | | sys_id of the settings record | `96e1f47183f01310d6401665eeaad33f` [TEST] |
| `sys_ux_page_registry.admin_panel_table` | Admin panel table | table_list | | | | Table of the settings record | `sys_ux_app_config` [TEST] |
| `sys_ux_page_registry.auth_routes` | Auth Routes | json (8000) | | | | Public routes for login and logout | `{"login":"login","logout": "login"}` [GH] |
| `sys_ux_page_registry.page` | Page | reference | `sys_ux_page` | | | Legacy shell; used only when `root_macroponent` is empty | `b70867ad0f603300bb57f4a1ff767e15` (Workspace Core) [PDI] |

### Notes on each field

**`path`.** The field holds only the path. It never holds the URL prefix. [TEST] The prefix comes from the scope string of the row:

| Scope string of the row | URL | Evidence |
|---|---|---|
| `global` | `/now/<path>/` | [TEST] |
| A named application whose scope string is `global` | `/now/<path>/` | [TEST] |
| `x_<vendor>_<app>` | `/x/<vendor>/<path>/` | [TEST] |
| `sn_...` store scope, for example `sn_sow` | `/now/<path>/` | [PDI] |

The app part of the scope name is not in the URL. Only the vendor code is. Two apps of one vendor share one URL name space. [TEST] Whether other vendor prefixes follow the same rule is not confirmed. [UNSURE]

A path can hold a slash. Examples are `nav/ui`, `builder/ui` and `workspace/agent`. [PDI] The path must be unique. A second row with the same path fails with "Invalid insert: a record with the same URL path". [VID i6YusOVasao 5:40] That check is a business rule. An update set commit and a Fluent install do not run it (chapter 14, section 14.7). [TEST] At run time the path is unique per URL root only. The prompt v1.0 tests of 2026-11-29 put the same `path`, for example `uibm-p10`, on a Global registry and on an `x_906694_` registry. `/now/uibm-p10/home` served the Global experience and `/x/906694/uibm-p10/home` served the scoped one, with no clash at import, install, run time or in UI Builder (`tests/prompt-v1/T10/C/result.md`). [TEST] One pair of rows on the instance shares `mobile_card_builder/patterns`; one row is active and one is not. [PDI]

**`root_macroponent`.** The field is set on 135 of 150 rows. [PDI] The most used shells are:

| App shell | sys_id | Rows |
|---|---|---|
| UXR Base Experience Shell | `76a83a645b122010b913030a1d81c780` | 60 |
| Workspace App Shell | `c276387cc331101080d6d3658940ddd2` | 27 |
| ACE Unified Nav App Shell | not recorded | 19 |
| Breadcrumb App Shell | not recorded | 4 |
| Portal App Shell (Deprecated) | `b66bf1075b31101016fd7c1bf481c7a7` | 2; [GH] and [SHARE] files show this sys_id as "Portal App Shell" |
| Portal App Shell | `1e3d29d9ff9c321033b2ffffffffffa2` | 0 before our tests; scope `sn_app_shell_aw`; it works (test UIBT-13) [TEST] |

The instance has two Portal app shell records. [PDI] Exported apps use `b66bf1075b31101016fd7c1bf481c7a7`. [GH] [SHARE] The create dialog of UI Builder 30.1.12 writes `1e3d29d9ff9c321033b2ffffffffffa2` for "Portal App Shell", with `parent_app` = `c4b650c2c702201072b211d4d8c260a4` (test UIBS-11). [TEST] The table "The four other shells" below gives all five shells.

Test UIBT-13 proved that three more shells work. We wrote one experience for each shell with the Table API, on UI Builder 30.1.12. [TEST]

| `root_macroponent` | sys_id | At runtime | In UI Builder |
|---|---|---|---|
| Portal App Shell | `1e3d29d9ff9c321033b2ffffffffffa2` | The page shows with no Unified Navigation frame | Opens; App shell shows "Portal App Shell" |
| UXR Base Experience Shell | `76a83a645b122010b913030a1d81c780` | A bare page with no frame | Opens; App shell shows "UXR Base Experience Shell" |
| Portal App Shell (Deprecated) | `b66bf1075b31101016fd7c1bf481c7a7` | The page shows with no Unified Navigation frame | Opens; App shell shows "Portal App Shell (Deprecated)" |

In each case the route and the screen had `parent_macroponent` = the same shell. The URL prefix was `/now/` for all three. [TEST] So a writer can use the Portal App Shell sys_id `1e3d29d9ff9c321033b2ffffffffffa2`. Only the user `admin` opened these pages.

**One page under the platform header, with no tabs and no side menu.** [TEST PONDLIGHT] In the table above the UXR Base Experience Shell had no frame. Test UIBT-13 sent no `parent_app`, and that is the likely cause. With the Unified Navigation app shell as the parent, the user sees the platform header and below it only the page. This is the pair:

```json
{"root_macroponent": "76a83a645b122010b913030a1d81c780", "parent_app": "c86a62e2c7022010099a308dc7c26022"}
```

- Write no `chrome_toolbar` and no `chrome_tab`. They belong to the Workspace App Shell.
- This shell does not read `chrome_header`. [PDI] With `searchEnabled` = `false` the search was still in the header. [TEST PONDLIGHT]
- The header is 52 px high. For a page that fills the rest, set `height` `100%`, `padding` `0` and `overflow` `hidden` in the styles of the page layout. Use `100%`, not `100vh`. In a sum with `100vh`, take the 52 px away. [TEST PONDLIGHT]
- The screen had `scrollable` = `none` in `macroponent_config`. The row stores it. [TEST PONDLIGHT] What `none` does was only read in the code. [PDI] A part that is too big is cut off, so test a small window.

The sys_id `c276387cc331101080d6d3658940ddd2` shows as "Agent Workspace App Shell" in files from 2022. It shows as "Workspace App Shell" in later files. The record was renamed and the sys_id stayed the same. [SHARE]

UI Builder 30.1.12 has no app shell field after Create. Test B1-16 checked the Experience settings page and the experience overview. [TEST] The settings page has no such field. The overview shows "App shell: Workspace App Shell" as plain text. Two older videos say that the field locks or that a change "did not take". [VID Akpc0xarW6s 21:54] [VID k8ORDYeI7fQ 1:48] Treat the field as fixed after create.

The documentation lists five app shells for the create dialog: Breadcrumb app shell, Header app shell, Portal app shell, UXR Base Experience app shell and Workspace app shell. It says: "An app shell is required for UI Builder." [DOC] The dictionary does not make `root_macroponent` mandatory. [PDI] The Horizon Design System site documents only three of them for the Brazil release: the Workspace, Breadcrumb and Header app shells. [DOC] ([Horizon](https://horizon.servicenow.com/workspace/app-shells)) It has no page for the Portal app shell or the UXR Base Experience app shell.

The shell cannot change after the insert. The business rule "Prevent app shell ui update" refuses an update of `root_macroponent` when `admin_panel_table` is `sys_ux_app_config`. Test UIBT-63 tried a Table API PATCH and got HTTP 403. [TEST] The message was: `Cannot update field "App Shell UI" when "Admin panel" contains a UX App Configuration`. The row did not change. So a writer must choose the shell before the insert.

**`parent_app`.** The dictionary says that the field points to `sys_ux_app`. [PDI] One GitHub note guessed `sys_ux_page_registry` from the display value. The dictionary is the better source. The field is empty on the portal experiences in the repositories. [GH] [SHARE] A portal shell experience with an empty value loads every time in our test. Test UIBT-63 emptied `parent_app` on a Portal App Shell (Deprecated) experience, on UI Builder 30.1.12 on dev435256. The page then loaded with its theme and its logo. [TEST] The upgrade test of 2026-11-28 loaded that page 51 times with a hard reload. 0 of 51 loads were blank. A copy of the experience with a parent app was blank on 0 of 51 loads too. [TEST] With "UXR Base Unified App" as the parent, the page had no styles. [TEST] One speaker says that an empty value gives a blank page on browser refresh, and that "UXR Base Unified App" fixes it. [VID 2EV9klT590g 9:36] A forum post reports the same fault as the problem PRB1625935. [COMM] ([thread](https://www.servicenow.com/community/developer-forum/getting-blank-page-or-page-defination-fails-to-load-in-ui/td-p/2831470)) The post says that a portal shell experience needs a parent app, but the platform does not enforce it. The fault in the post comes and goes: about 2 loads in 10 were blank, on Vancouver. The fix in the post is a `sys_ux_app` row with a link to the portal theme, set in `parent_app`. Our test result is the fact for dev435256: an empty `parent_app` gives no blank page. The test has limits. It ran as `admin` only, with a warm server cache, on a page with one text component, on Brazil patch 1. The problem record PRB1625935 and the video report otherwise. They may be out of date. A heavier page, another release or a cold node may still show the fault (chapter 16, sections 16.9.6 and 16.9.14). A parent app has a cost in our tests: the page then has no theme and no logo. [TEST] The same speaker says that a scoped app can hold its own copy of that parent app row. [VID 2EV9klT590g 9:36] UI Builder set `parent_app` to "Unified Navigation app shell" in both of our tests. [TEST] The Fluent `Workspace()` function writes the same sys_id. [SDK]

The instance fills an empty `parent_app` on insert for a portal shell. Tests UIBT-13 and UIBT-10 sent no `parent_app` with the Table API. The stored value was `c4b650c2c702201072b211d4d8c260a4` (UXR Base Unified App). This happened for Portal App Shell and for Portal App Shell (Deprecated). [TEST] So the fill is not only for the UXR Base Experience Shell. Experience settings then show this text: "The parent application, UXR Base Unified App, sets the theme for this experience." [TEST] The empty values in the repositories are export data. We did not test an update set commit with an empty `parent_app`. Chapter 18, section 18.8, describes the rule.

Test UIBT-63 named the rule and added three facts. [TEST]

- The business rule is "Enforce default parent app on creation" (`350a519277231110c9d933c1fa5a9988`). It runs before insert. It fills `parent_app` when the field is empty and the root macroponent extends "UXR Base Experience Shell UI" (`76a83a645b122010b913030a1d81c780`).
- The fill also happened for the Workspace App Shell (`c276387cc331101080d6d3658940ddd2`). So an insert with no `parent_app` gets "UXR Base Unified App" for every shell that we tested.
- The rule runs on insert only. A later PATCH of `parent_app` to an empty value stays empty.

The value of `parent_app` decides the frame and the theme of the page. Test UIBT-63 compared three values on two shells. [TEST]

| `parent_app` | Workspace App Shell | Portal App Shell (Deprecated) |
|---|---|---|
| Unified Navigation app shell | Inside the Unified Navigation frame, with the shell theme (the usual workspace) | not tested |
| UXR Base Unified App | Outside the frame, with no styles at all | Outside the frame, with no styles at all |
| empty | Still inside the Unified Navigation frame, with the shell theme | The page alone, with the theme of its `m2m_app_config_theme` row and its logo |

The stock experience "PA New Model Experience" also has the Workspace App Shell and an empty `parent_app`. It is served inside the frame too. [PDI] The theme follows `parent_app` because the theme request names the parent app. Chapter 11, section 11.13.13, shows the request. Earlier tests always sent `parent_app` = the Unified Navigation app shell for a workspace, so they did not see these cases.

**`admin_panel` and `admin_panel_table`.** The pair works like one reference with a free table. 137 rows use `sys_ux_app_config`. One row uses `sys_aw_master_config`; that row is the legacy Agent Workspace. 12 rows are empty. [PDI] Without an admin panel the experience does not show in the UI Builder list. [VID Akpc0xarW6s 18:19] After a create on the classic form, UI Builder needs a browser refresh before it lists the new experience. [VID xEb6-E0Xk1w 16:23] [VID D_zDqGQEJLY 1:30] A business rule named "Disallow >1 page registries per UX App" exists on the table. By its name, it stops a second `sys_ux_page_registry` row for one app configuration. [PDI] Test UIBT-138 proved it. [TEST]

**Guard rules on `sys_ux_page_registry`, tested (test UIBT-138).** [TEST]

| Rule | What was sent by Table API | Answer |
|---|---|---|
| "Disallow >1 page registries per UX App" | a second registry row with the `admin_panel` of an existing experience | HTTP 403: "Operation against file 'sys_ux_page_registry' was aborted by Business Rule 'Disallow >1 page registries per UX App'". Nothing is stored. |
| "Check base url path depth" | registry rows with `path` of 2, 3, 4, 5 and 6 parts | 2 parts (`uibm-t138d/a`): 201. 3 parts and more: HTTP 403. |
| (no rule) | a row with both `root_macroponent` (Workspace App Shell) and `page` ("Workspace Core") | Stored. At run time the Workspace App Shell renders. So `root_macroponent` wins over `page`. |

- One app configuration takes one registry row. The message for the user is: "A record with the same UX App Configuration already exists. Please create a new UX App Configuration."
- The `path` has at most 2 parts.
- Each refused insert leaves an error message in the session of the user.
- An update set commit runs neither rule (test UIBT-201). [TEST] A second registry row with the same `admin_panel` is stored. Both paths then open the same app config, each with its own title. A `path` of 3 parts (`uibm-t201b/x/y`) is stored too. The experience then gives "Page not found" on every URL. So a generator must check both rules itself. [TEST]

**`auth_routes`.** The field is empty on the sampled rows of the instance. [PDI] One portal in a repository stores `{"login":"login","logout": "login"}`. The keys are `login` and `logout`. Each value is a `sys_ux_app_route.route_type` of the same experience. [GH] The portal header reads the value with a binding of type `AUTH_ROUTE_BINDING`:

```json
{"type":"AUTH_ROUTE_BINDING","binding":{"address":["logout"],"params":{"reload":true},"default":"/logout.do"}}
```

Test UIBT-207 proved three more keys on the Portal App Shell. [TEST] `custom404` names the route for an unknown URL. `custom403` names the route for a refused route. `login` names the route where a guest lands. Each value is a route name of the same experience. The Workspace App Shell ignores the field (section 15.10.2).

One video types a third key for "forgot password"; the captions do not show the exact key. [VID i6YusOVasao 4:00] [UNSURE] One video places an "Auth route" field on the app configuration form. [VID 7oKVhkdLDqE 2:08] The dictionary has the field only on `sys_ux_page_registry`. [PDI]

**`page`.** Two generations of experience share this table. A row with `root_macroponent` uses the macroponent model. A row without it uses `page`, which points to a legacy `sys_ux_page` row. 15 rows are of the legacy kind. Examples are `build/ui`, `workspace/agent` and `mobile-app-builder`. [PDI] Section 3.18 describes the legacy tables.

### Sample row

The SOW row, sys_id `aa881cad73c4301045216238edf6a716`: [PDI]

| Field | Value |
|---|---|
| `path` | `sow` |
| `title` | Service Operations Workspace |
| `active` | `true` |
| `root_macroponent` | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `parent_app` | `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell) |
| `admin_panel_table` | `sys_ux_app_config` |
| `admin_panel` | `4d69d0ed73c4301045216238edf6a7ea` (Service Operations Workspace) |
| `page`, `auth_routes` | empty |
| `sys_scope` | `sn_sow` (Service Operations Workspace Core) |

### What the create dialog writes

![The Create an experience dialog in UI Builder](../images/10-create-experience-dialog.jpg)

The dialog has five inputs: Name, App shell UI, URL path, Landing path and Roles. [PDI] The table below maps each input to a field.

| Dialog input | Field written | Evidence |
|---|---|---|
| Name | `sys_ux_page_registry.title` and `sys_ux_app_config.name` | [TEST] |
| URL path | `sys_ux_page_registry.path` | [TEST] |
| App shell UI | `sys_ux_page_registry.root_macroponent` | [TEST] |
| Landing path | `sys_ux_app_config.landing_path` | [TEST] |
| Roles | One `sys_security_acl` of type `ux_route` plus one `sys_security_acl_role` per role | [TEST] |

The dialog also sets `parent_app`, `admin_panel` and `admin_panel_table` without asking. [TEST] The Roles input shows `canvas_user` by default. [VID TyFm1DI_8qE 0:05] Chapter 15 describes the ACL rows. An ACL is an access control list record in `sys_security_acl`.

More facts about the dialog:

- UI Builder fills URL path from the name. The user can change it. [VID NXf4ynzcjXU 7:15] [VID jPsoEgePh_I 4:52]
- Landing path shows `home` by default. [VID z27BOcWKqQM 0:40] The documentation calls it "the prefix that people use to reach your experience homepage". It adds: "To designate a page as the homepage, you must create a page that has a matching path." [DOC]
- The documentation says about Roles: "If you leave this field empty, the experience is open to all logged-in users by default." [DOC] Test UIBT-09 does not support this for an experience with no route ACL at all. Two `ux_route` ACLs with the name `*` then decide, and the user needs `canvas_user` or one of three App Engine Studio roles (section 15.4.9). [TEST] Test UIBS-11 created three experiences with an empty Roles field. [TEST] The dialog still made the ACL `now.<path>.*` each time, with no `sys_security_acl_role` row. So an empty Roles field does not mean "no ACL". On one of the three (Portal App Shell) the platform then set `advanced` = `true` on the ACL, with a script that tests for a logged-in session. On the two others it did not, also 6 minutes later. Why only one changed is not known. [UNSURE] Test UIBT-200 opened four such experiences with real logins. [TEST] A logged-in user with no role passed the route check. The scripted `isLoggedIn()` ACL lets every logged-in user in. A guest went to the login page. So the documentation is right for an experience that Create made with an empty Roles field (section 15.3.1).
- The user `system` creates the ACL row and its role row some seconds after the registry row. The tests saw 1 to 11 seconds. The user who works in UI Builder creates all other rows. [TEST]
- UI Builder lets a user create an experience directly in Global. It shows no warning. [TEST]
- Right after the create, the experience overview showed "Roles: No roles found". [TEST] Test UIBT-F3 found the cause for a Global experience: timing. [TEST] The builder writes the app configuration and the registry row first. It then shows "Your experience has been created" with the button **Open experience**. It writes the route ACL and its role row 8 to 11 seconds later, in a later request. The experience page reads the roles one time, when it opens. A click on **Open experience** 0.26 seconds after the button showed gave "No roles found". The text stayed for the 25 seconds that we watched. A reload showed `canvas_user`. A click about 16 seconds after Create showed `canvas_user` at once. So the earlier sentence "the ACL role row existed at that time" was probably a read that came some seconds after the page. For a scoped experience the text stays wrong, and test UIBT-112 found the cause. UI Builder 30.1.12 looks up the ACL name `now.<path>.*` in every scope. The working name in an `x_` scope is `x.<company code>.<path>.*`. So the Roles label is wrong for `x_` scope pages in both directions (chapter 15, section 15.4.11). [TEST]
- Experience settings in UI Builder 30.1.12 can later change the title, the description, the landing path and the URL path (test UIBS-12). [TEST] Roles and theme are not editable there. The page shows the roles as text with the link **Open access controls**. Older videos show a Roles input in the settings. [VID -pQM1DT5sV8 1:49] [VID JX8QJmrCX6A 6:20] These videos may be out of date.
- A used URL path shows this message at once: "Another experience is using this URL path. Use a different URL path to proceed." **Create** stays disabled and no row is written (test UIBS-11). [TEST]
- The dialog text "Your initial access controls have been created for you" shows before the ACL row exists (test UIBT-F3). [TEST] An "Advanced settings" link there opens the `sys_ux_page_registry` row on the classic form. [VID RbqigIfpbPE 0:00]

Test B1-16 repeated the create in UI Builder 30.1.12, in Global, with the path `uibm-s16`. [TEST] The **Create** button wrote four rows:

| Row | Values |
|---|---|
| `sys_ux_app_config` | `landing_path` = `home` |
| `sys_ux_page_registry` | `root_macroponent` = `c276387cc331101080d6d3658940ddd2`, `parent_app` = `c86a62e2c7022010099a308dc7c26022`, `admin_panel_table` = `sys_ux_app_config` |
| `sys_security_acl` | `name` = `now.uibm-s16.*`, `type` = `ux_route`, `operation` = `read`; created by `system` 9 seconds later |
| `sys_security_acl_role` | the role `canvas_user` |

So the ACL name in Global is `now.<path>.*`. The dialog wrote no `sys_ux_page_property` row, no route and no screen. The two `chrome_*` rows came about 60 seconds later, at the first open of the experience (section 3.15). The Roles field stayed `canvas_user`, as the dialog offered it.

**The four other shells (test UIBS-11).** [TEST] Sweep T1 ran Create > Experience in Global for the four other entries of the list **App shell UI**. The list of UI Builder 30.1.12 holds exactly five shells. Each Create wrote one `sys_ux_app_config` row (`landing_path` = `home`), one `sys_ux_page_registry` row (`admin_panel_table` = `sys_ux_app_config`) and one ACL `now.<path>.*`. It wrote no route, no page and no page property. The table gives the two shell fields that the builder writes on `sys_ux_page_registry`.

| Shell in the dialog | `sys_ux_page_registry.root_macroponent` | `sys_ux_page_registry.parent_app` | Test |
|---|---|---|---|
| Workspace App Shell | `c276387cc331101080d6d3658940ddd2` | `c86a62e2c7022010099a308dc7c26022` | B1-16 |
| Breadcrumb App Shell | `e341e22cc32e2010ea04a5a1d840dd02` | `c86a62e2c7022010099a308dc7c26022` | UIBS-11 |
| Header App Shell | `9d9670b0c30320109fe6a0f89d40dd97` | `c4b650c2c702201072b211d4d8c260a4` | UIBS-11 |
| Portal App Shell | `1e3d29d9ff9c321033b2ffffffffffa2` | `c4b650c2c702201072b211d4d8c260a4` | UIBS-11 |
| UXR Base Experience Shell | `76a83a645b122010b913030a1d81c780` | `c86a62e2c7022010099a308dc7c26022` | UIBS-11 |

The sweep read the rows only. It opened no page of these four experiences at run time. The ACL came 4 to 9 seconds after the registry row, written by `system`. No `ecc_queue_authorization_policy` row came with these Global runs.

One exported app confirms the same record set on another instance. The app is the Cafeteria Management workspace from a video series. [GH] [VID pP9Tv6lFKTY 1:39]

| Row | Created (raw value in the file) | Created by |
|---|---|---|
| `sys_ux_page_registry` and `sys_ux_app_config` | `2024-10-28 10:18:04`, the same second | the author |
| `sys_security_acl` `x.1183263.cafteria-management-workspace.*`, type `ux_route`, operation `read` | `10:18:06` | `system` |
| `sys_security_acl_role` for `canvas_user` | `10:18:07` | `system` |
| `sys_ux_page_property` `chrome_header` and `chrome_footer` | `10:18:12` | the author |

The author typed the name "Cafteria Management Workspace". The stored path is `cafteria-management-workspace`. So UI Builder builds the path from the name in lower case with hyphens. [GH] The registry row has the same `root_macroponent` and `parent_app` sys_ids as our test rows. [GH] [TEST]

## 3.5 `sys_ux_app_config` (UX App Configuration)

### Purpose

One row is the settings record of one experience. Routes, screens, themes and cross-experience routes point at it. The registry row points at it through `admin_panel`. [PDI]

The experience form shows this record as "Admin panel". [VID IWpuwOT2IMk 0:03] The form of the record has a related link "Open in UI Builder". [VID i6YusOVasao 6:34]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 140. The largest groups are `global` 23, `sn_sns` 6 and `sn_vsc` 5. [PDI]
- Linked from: `sys_ux_page_registry.admin_panel`, `sys_ux_app_route.app_config`, `sys_ux_screen.app_config`, `sys_ux_interoperable_route.target_experience`, `m2m_app_config_theme.ux_app_configuration`. [PDI] [GH]

### Fields

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_app_config.name` | Name | translated_field (255) | | yes | | Name of the configuration | `UIBM UIB Scoped` [TEST] |
| `sys_ux_app_config.landing_path` | Landing Path | string (255) | | yes | `home` | The `route_type` that opens when the URL names no route | `home` [TEST] |
| `sys_ux_app_config.active` | Active | boolean | | | `true` | On or off | `true` [TEST] |
| `sys_ux_app_config.description` | Description | translated_text (4000) | | | | Free text | "Service Operations Workspace encompassing the common config for ITSM and ITOM WEP UI experience" [PDI] |
| `sys_ux_app_config.icon` | Icon | reference | `st_sys_design_system_icon` | | | Icon of the experience | `workflow_outline` on SOW [PDI] |
| `sys_ux_app_config.custom_icon` | Custom Icon | user_image | | | | Uploaded icon | empty on all rows read [PDI] |
| `sys_ux_app_config.default_route_type` | Default Route Type | string (255) | | | | Stored and sent to the client. No effect seen in test UIBT-138. Empty on every stock row. | empty [TEST] [UNSURE] |
| `sys_ux_app_config.disable_auto_reflow` | Disable Auto Reflow | boolean | | | `false` | Turns auto reflow off for the whole experience [DOC] | `false` [TEST] |
| `sys_ux_app_config.encode_query_string` | Encode Query String | boolean | | | `false` | Not confirmed from data | `false` [TEST] |
| `sys_ux_app_config.prefetch_limits` | Prefetch Limits | json (8000) | | | | Stored and sent to the client. No effect seen in test UIBT-138. Empty on every stock row. | empty [TEST] [UNSURE] |

### Notes

**`landing_path`.** The dictionary help says: "Landing path is the path of the landing page of the Portal that must be launched on load of the portal". [PDI] Values in exported apps are `home`, `911-home`, `landing`, `scratchpad` and `editor`. Each one is a `route_type`. [GH] [SHARE] One Share project of 2023 stores a full path, `now/kanban-board-project/home`. [SHARE]

**`landing_path` must hold the route only (test UIBT-138).** [TEST]

- The test wrote `landing_path` = `now/uibm-t138/page2`. The URL `/now/uibm-t138` then went to `/now/uibm-t138/now/uibm-t138/page2` and showed "Page not found". The platform appends the value to the experience path as a route. So a full path does not work for a new experience on UI Builder 30.1.12.
- An empty `landing_path` gives a blank page with an empty body. No redirect happens.
- `default_route_type` = `page2` with `landing_path` = `home` lands on `home`. So `default_route_type` showed no effect. `prefetch_limits` = `{"default":1,"home":2}` is stored as sent and showed no effect. The whole app config row, with both fields, is in the page HTML. [TEST]

**The Share page of 2023 is a different observation.** The Kanban experience was committed on dev435256 on 2026-11-28 with `landing_path` = `now/kanban-board-project/home`, unchanged. The page was opened at the full URL `/now/kanban-board-project/home`, and it rendered. [TEST] The import notes do not say that the bare URL `/now/kanban-board-project` was opened. So that import does not prove that the full-path form lands. Test UIBT-138 opened the bare URL, and the full-path form failed there. The form may have worked on the release of 2023. That is a change over time, and we cannot test the old release. [UNSURE] A reader must accept the old value. A writer must write the `route_type` only.

UI Builder changes the value from Experience settings > Landing path. The user picks one of the existing pages. [VID Ps2r2KlCA-U 13:00]

**`name`.** The name differs by how the experience was made. UI Builder used the experience name with no suffix in our tests. [TEST] Older exports use "<title> App Config" or "<title> Config". [GH]

**`disable_auto_reflow`.** Auto reflow is a stacked layout for a narrow or zoomed window. The documentation gives 400% zoom and a width of 320 CSS pixels. Three switches turn it off: the system property `glide.ux.autoreflow.disable` for the instance, `sys_ux_app_config.disable_auto_reflow` for one experience, and `sys_ux_screen.disable_auto_reflow` for one page. [DOC] The system property is `false` on the instance. [PDI] Two more tables belong to this feature: `sys_ux_auto_reflow_engine` and `sys_ux_auto_reflow_rule`. They are not skeleton tables. Appendix A lists their fields.

**Theme.** One older video shows a Theme field on this form. [VID V-wu7gaAzuc 26:14] The table has no theme field on the instance. [PDI] Themes link through the table `m2m_app_config_theme`, which Chapter 11 describes. [GH]

**Page collections.** A page collection can have its own app configuration. [VID cYv7lIzy14M 5:12] 150 routes and 203 screens on the instance have no `app_config` at all. [PDI]

### Sample row

SOW, sys_id `4d69d0ed73c4301045216238edf6a7ea`: `name` Service Operations Workspace; `landing_path` `home`; `icon` `workflow_outline`; `active` `true`; `disable_auto_reflow` `false`; `encode_query_string` `false`; `default_route_type`, `prefetch_limits` and `custom_icon` empty; scope `sn_sow`. [PDI]

## 3.6 `sys_ux_app` (UX Parent Application) and `sys_ux_app_property`

### Purpose

One `sys_ux_app` row is an outer frame that hosts experiences. The row "Unified Navigation app shell" is the Next Experience frame. Chapter 11 covers the frame in full. This section lists the fields because `sys_ux_page_registry.parent_app` points here.

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 22. Scopes include `sn_udc` 3, `sn_playbook_exp` 2, `polaris_app_shell` 1 and `global` 1. [PDI]

### Fields of `sys_ux_app`

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_app.name` | Name | translated_field | | yes | | Name of the parent application | `Unified Navigation app shell` [PDI] |
| `sys_ux_app.active` | Active | boolean | | | `true` | On or off | `true` [PDI] |
| `sys_ux_app.shell_root` | App Shell Root UI | reference | `sys_ux_macroponent` | | | The outer shell macroponent | `f51912f4c700201072b211d4d8c26010` (Unified Navigation App Shell) [PDI] |
| `sys_ux_app.shell_root_config` | App Shell Root Config | json | | | | Values for the props of the shell | see below [PDI] |
| `sys_ux_app.primary_experience` | Primary Experience | reference | `sys_ux_page_registry` | | | The main experience of the frame | `a84adaf4c700201072b211d4d8c260b7` (Unified Navigation App, path `nav/ui`) [PDI] |
| `sys_ux_app.multiple_experiences` | Multiple Experiences | boolean | | | `false` | The frame can host more than one experience | `true` on the Unified Navigation row [PDI] |
| `sys_ux_app.theme` | Base theme | reference | `sys_ux_theme` | | | The base theme | `31bf91ae07203010e03948f78ad30095` (Polaris) [PDI] |
| `sys_ux_app.user_preference_namespace` | UX App namespace | string | | | | Prefix for user preferences and system properties | `glide.ui.polaris` [PDI] |

The help text of `theme` says that the system property `[namespace].theme.custom` can override the theme. [PDI]

The value of `shell_root_config` on the Unified Navigation row is:

```json
{ "globalNavigationConfig": { "type": "APP_PROPERTY", "id": "globalNavigationConfig" } }
```

The value type `APP_PROPERTY` reads a `sys_ux_app_property` row by name. [PDI]

Other rows show other frames: "Unified Developer App Shell" (`glide.ui.udc`), "ServiceNow Studio Base App", "ACE Base App", "IAR Base App" (`glide.ui.iar`), "Builder App Shell" (`glide.ui.builder`) and "UXR Base Unified App". [PDI]

### Fields of `sys_ux_app_property`

The table holds one row on the instance, in scope `polaris_app_shell`. [PDI]

| Field | Label | Type | Reference | Mandatory | What it holds | Example |
|---|---|---|---|---|---|---|
| `sys_ux_app_property.name` | Name | translated_field | | yes | Property name | `globalNavigationConfig` |
| `sys_ux_app_property.parent_app` | Parent App | reference | `sys_ux_app` | yes | The owner | `c86a62e2c7022010099a308dc7c26022` |
| `sys_ux_app_property.value` | Value | string | | | The value, here JSON | see below |

```json
{"features": {"record": {"_default": {"experiencePriorityList": []}},
              "list": {"_default": {"experiencePriorityList": [
                  {"name":"Polaris App","sysId":"a84adaf4c700201072b211d4d8c260b7"}]}},
              "search": "..."}}
```

The notes shorten the `search` key. [PDI]

## 3.7 `sys_ux_experience_category` and `sys_ux_registry_m2m_category`

### Purpose

These two tables tag an experience as a workspace or a portal. The tag puts the experience in the Workspaces menu of Unified Navigation. [VID rYC-uvFaa_8 29:55] Unified Navigation is the header and menu of Next Experience.

### `sys_ux_experience_category` (Experience Category)

- Parent table: `sys_metadata`. Package: UX Framework (`com.glide.uxbuilder`). [PDI]
- Rows: 2, both in `global`: Workspace and Portal. [PDI]

| Field | Label | Type | Mandatory | What it holds | Example |
|---|---|---|---|---|---|
| `sys_ux_experience_category.name` | Name | translated_field | yes | Category name | `Workspace` |
| `sys_ux_experience_category.description` | Description | translated_text | | Free text | `Default category for Workspace experiences.` |

The Workspace row has sys_id `afb4e3e173322010f0ca1e666bf6a726`. The same sys_id appears in exported apps, so it is stable across instances. [PDI] [GH] [SHARE]

### `sys_ux_registry_m2m_category` (UX Application Category M2M)

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 7. Each row is in the scope of its experience. [PDI]

| Field | Label | Type | Reference | What it holds | Example |
|---|---|---|---|---|---|
| `sys_ux_registry_m2m_category.page_registry` | UX Application | reference | `sys_ux_page_registry` | The experience | `aa881cad73c4301045216238edf6a716` (Service Operations Workspace) |
| `sys_ux_registry_m2m_category.experience_category` | Experience Category | reference | `sys_ux_experience_category` | The category | `afb4e3e173322010f0ca1e666bf6a726` (Workspace) |
| `sys_ux_registry_m2m_category.order` | Order | decimal (15) | | Position in the menu | empty on SOW; `5` in a Fluent fixture [PDI] [GH] |

Seven experiences carry the Workspace category: Knowledge Center, Service Operations Workspace, Process Mining Workspace, Asset Workspace, ITOM Infra Services Workspace, CMDB Workspace and Request App Workspace. No row uses Portal. [PDI]

### Behaviour

- UI Builder does not write this row when it creates an experience. Our test wrote no such row. [TEST]
- Without a row with category Workspace, the experience is not in the Workspaces menu. [VID O9wzfnGujvY 21:29]
- `order` sets the position in the menu. One speaker uses 500. [VID pP9Tv6lFKTY 2:32] The exported app of that video holds the row: `experience_category` = `afb4e3e173322010f0ca1e666bf6a726`, `order` = `500`. [GH] With no order the entry lands "randomly / alphabetically". [VID lkPvRoFqmXs 17:01]
- The documentation ties the order to a system property. An administrator creates `glide.ui.next_experience.workspace_sorting` with the value `Order`. Then the menu sorts by `order`, lowest first. [DOC] The instance has no such property row. [PDI]
- The menu change always shows in a new session. In a running session, a reload was enough in two tests (UIBT-143 and PV110-T7) and not in two others (UIBT-11, and PV110-T7 in round 2). The cause is not known. [UNSURE] In test UIBT-11 time alone did not help within 6 hours. [TEST] In test UIBT-143 a new row showed after one page reload, about 15 seconds after the insert, twice. [TEST] Two videos say that time, a cache flush, or a logout and login helps. [VID pP9Tv6lFKTY 5:05] [VID rYC-uvFaa_8 32:43] A cache flush is not tested. [UNSURE]
- Test UIBT-11 wrote one row with the Table API. The row was stored. The Workspaces menu of the running `admin` session did not list the experience, also 6 hours later. A recheck on 2026-11-28 showed that the menu of that running session was stale. A new session shows the entry: the impersonated user `uibm.roletest` saw "UIBM T04 One Variant" in the menu. No row was changed. So the one `sys_ux_registry_m2m_category` row is enough. [TEST] Later on the same day the running `admin` session listed that entry too, and two new rows showed after one reload each (test UIBT-143). [TEST] Why the menu was stale before is not known. [UNSURE]
- The menu also filters by route access. `uibm.roletest` did not see Asset Workspace, CMDB Workspace, Request App Workspace and Service Operations Workspace. [TEST]
- A cache flush as a way to refresh a running session is not tested. [UNSURE]
- The Fluent `Workspace()` function writes this row. Its `order` option has the default `1000`. [SDK] One test fixture sets `order = 5`. [GH] Our two Fluent test apps each got one row. [TEST]

## 3.8 `sys_ux_app_route` (UX App Route)

### Purpose

One row is one route. A route is one URL segment of an experience, with its parameters. The route maps the segment to a screen collection. It also says which shell or page shows the result. [PDI]

In UI Builder a page is one route plus one screen collection. Creating a page writes one row in each table. [TEST]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 1985 in more than 100 scopes. The largest groups are `sn_cmdb_ws` 183, `sn_vsc` 173, `global` 166 and `sn_oe_sfs` 138. [PDI]
- Linked from: `sys_ux_dependent_route.route`, `sys_ux_dependent_route.dependent_route`, `sys_ux_interoperable_route.source_route`, `sys_ux_page_property.route`, `sys_ux_route_permission.route`. [PDI]

### Fields

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_app_route.name` | Name | translated_field (255) | | yes | | Label of the route; also the tab label for a tab route | `Home` [TEST] |
| `sys_ux_app_route.route_type` | Route | string (255) | | yes | | The URL segment and the route id in navigation payloads | `home`, `record`, `contact-entry` [TEST] [GH] |
| `sys_ux_app_route.app_config` | App Configuration | reference | `sys_ux_app_config` | | | The experience that owns the route | `96e1f47183f01310d6401665eeaad33f` [TEST] |
| `sys_ux_app_route.screen_type` | Screen Collection | reference | `sys_ux_screen_type` | | | The collection whose screens the route shows | `4142f0b183f01310d6401665eeaad31c` (Home) [TEST] |
| `sys_ux_app_route.fields` | Fields | string (4000) | | | | Required parameters, comma list, in order | `table,sysId` [PDI] |
| `sys_ux_app_route.optional_parameters` | Optional Parameters | string (4000) | | | | Optional parameters, comma list | `query,extraParams,views,selectedTabIndex,selectedTab` [PDI] |
| `sys_ux_app_route.parent_macroponent` | Parent Macroponent | reference | `sys_ux_macroponent` | | | The shell or page that shows the route | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) [TEST] |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | Parent Macroponent Composition Element ID | string (64) | | | | `elementId` of the viewport node in the parent | `wsSidepanel`, `tab_set_1`, `modalContainerViewport` [PDI] [GH] |
| `sys_ux_app_route.order` | Order | integer | | | `0` | Order of routes in a tab list | `0`, `100`, `1000` [PDI] |
| `sys_ux_app_route.extension_point` | Extension Point | reference | `sys_ux_extension_point` | | | The page collection that the route joins | set on 136 rows [PDI] |
| `sys_ux_app_route.interoperable` | Use across experiences | boolean | | | | Other experiences may show the page | `false` [TEST] |
| `sys_ux_app_route.icon` | Icon | string (255) | | | | Icon name for a tab | `pencil-page-outline` [SHARE] |
| `sys_ux_app_route.description` | Description | translated_text (4000) | | | | Free text | empty [TEST] |

Dictionary help texts: [PDI]

- `app_config`: "App to use this router configuration".
- `extension_point`: "Extension point to use this router configuration".
- `parent_macroponent`: "Macroponent to use this router configuration".
- `parent_macroponent_composition_element_id`: "The element ID of the composition node in the parent element that will render this route".
- `order`: "Order of routes when used in navigational constructs such as tab lists".
- `interoperable`: "Allow other experiences to display the page content for users who have access and meet usage conditions. The variant audiences and conditions for this page will still apply when used in other experiences."

### `route_type`

The value is the URL segment that selects the route. Navigation payloads use the same value, as in `"route":"contact-entry"`. [GH]

The documentation gives the rule for the URL path of a page. The path must be unique. It may hold digits, letters and the characters `-`, `.`, `_` and `~`. A `/` or a `-` separates words. [DOC] The create page dialog also has a Type input with the values None, Dashboard, Knowledge base, List and Record. A landing page gets Landing. [DOC]

Test UIBS-03 found where the Type goes. [TEST] No field on the route, the screen or the macroponent holds it. The builder writes one row in the link table `sys_uib_search_facet_item_m2m_element`. The row has `element_table` = `sys_ux_app_route`, `target_id` = the route sys_id and `search_facet_item` = the type item. The type items are four `sys_uib_search_facet_item` rows of the facet `2ad14165fff662108437ffffffffffb0`:

| Type | `sys_uib_search_facet_item.sys_id` | `api_name` |
|---|---|---|
| Record | `e3e779baffb2e2108437fffffffffff9` | `record` |
| List | `92087dbaffb2e2108437ffffffffffd5` | `List` |
| Knowledge base | `a20812b2ff76e2108437ffffffffff83` | `knowledge_base` |
| Dashboard | `cae7dabeff36e2108437ffffffffffd3` | `dashboard` |

The Type None writes no link row. The test wrote the Type Record only; the other three item ids come from a read of the facet. The dialog of UI Builder 30.1.12 has no "Landing" value. The overview shows the badge "Landing" when `route_type` equals `sys_ux_app_config.landing_path`. Nothing stores the badge. [TEST]

Values made by hand use a hyphen or an underscore freely: `domain-list-viewer`, `rec_req_activity`, `notificationtray`. [SHARE] UI Builder gives some tab routes a generated id, such as `cketv4fts00003g8yxah9e3hs`. [GH] [SHARE]

One app configuration can hold the same `route_type` several times under different parents. SOW has 9 rows for `sowformmodalv2`, 5 for `announcement` and 5 for `quick-link`. [PDI] So the value is unique only per app configuration, parent macroponent and element id. [PDI]

### `fields` and `optional_parameters`

The two fields are the page parameters of UI Builder. `fields` holds the required parameters. `optional_parameters` holds the optional ones. Both are plain comma lists with no spaces. [PDI] [GH]

![The page settings of the SOW page Record in UI Builder. Required parameters are `table` and `sysId`. Five optional parameters follow.](../images/req-ch03-05.jpg)

**A parameter name must be one word (tests UIBS-14 and UIBS-15).** [TEST] The page settings of UI Builder 30.1.12 accept `myParam`. They refuse `my param` and `my_param`. The field takes the text while you type. The Save bar then shows "The following fields are invalid: [Required parameters]", and **Save** is disabled. The underscore case was seen one time. The create-page wizard was not tried.

A Save with a new parameter shows the dialog "Page parameters will be synced". After **Continue** the builder writes `sys_ux_app_route.fields` only. `sys_ux_macroponent.props` of the variants does not change at that Save. The dialog says that each variant gets the parameter when you open it in the editor and save it. That later Save was not run. [UNSURE]

The URL carries the values like this. [SHARE] [DOC]

```text
/now/<path>/<route_type>/<value of field 1>/<value of field 2>/params/<name>/<value>/<name>/<value>
```

- Required fields are path segments, in the order of `fields`. Example: `/now/sow/record/<table>/<sysId>`. [SHARE] [TEST]
- Optional parameters follow `/params/` as name and value pairs. [SHARE] [DOC] [TEST]
- The URL writes an optional name in kebab case. The parameter `sysId` becomes `sys-id` in `/params/table/<t>/sys-id/<id>`. [SHARE] The documentation of `helpers.navigate.setRouteParams` agrees: the key `selectedTabIndex` becomes `selected-tab-index` in the URL. [DOC]
- Another page of the documentation gives `/record/incident/12345/params/selectedTabIndex/4`. That example keeps the camelCase name. [DOC] So the documentation shows both forms. The platform accepts both. In test UIBT-121, `/params/selectedTabIndex/4`, `/params/selected-tab-index/4` and `/params/SelectedTabIndex/6` all filled the parameter `selectedTabIndex`. The address bar keeps the form that was typed. [TEST]
- The documentation says that optional parameters "work no matter what order that they are provided in". [DOC]
- `helpers.navigate.setRouteParams` accepts only keys that the route declares as optional parameters. The values must be flat and primitive. [DOC]
- A sub-navigation adds `/sub/` and a second route: `/record/incident/123/sub/record/problem/567`. [DOC] The second route opens as a sub-tab: its own full-size screen, with the first one hidden. Test UIBT-117 proved this. [TEST] An older reading of test UIBT-12 said that `/now/uibm-t12/home/sub/child` loaded the nested page into the viewport of the parent. That reading was wrong. A navigation payload with `targetRoute` = `"current"` or with `multiInstField` makes the same URL form (test UIBT-121). [TEST]
- The instance stores only `path`, `route_type`, `fields` and `optional_parameters`. No field stores the full URL pattern. [PDI] The generic pattern above started as our reading of the examples. Test UIBT-05 confirmed it for two required parameters and one optional parameter. [TEST]

The parameter names are also the names of page props. They appear in `sys_ux_macroponent.props[].name`. A binding of type `CONTEXT_BINDING` with `"category":"props"` reads them. [GH] [SHARE] [TEST]

Test UIBT-05 wrote such a page by hand with the Table API. [TEST] The route had `route_type` = `record`, `fields` = `table,sysId` and `optional_parameters` = `extra`. The page had one `props` entry for each of the three names. The entry for `table` was:

```json
{"defaultValue":"","description":"","disabled":false,"fieldType":"string",
 "label":"Table","mandatory":false,"name":"table","readOnly":true,
 "selectable":false,"typeMetadata":null,"valueType":"string"}
```

The shape has 11 keys. It comes from a store page. The heading of the page read the values with this binding:

Test UIBS-03 made the same kind of page in the create page dialog of UI Builder 30.1.12. [TEST] The dialog step "Review URL parameters" has two lists: **Required parameters** and **Optional parameters**. The page had the required parameter `reqParam` and the optional parameter `optParam`. The builder wrote:

- `sys_ux_app_route.fields` = `reqParam`;
- `sys_ux_app_route.optional_parameters` = `optParam`;
- two entries in `sys_ux_macroponent.props`, one per parameter, both of the same shape.

```json
{"name":"reqParam","label":"reqParam","fieldType":"string","valueType":"string",
 "defaultValue":"","description":null,"mandatory":false,"readOnly":true,
 "disabled":false,"selectable":false,"typeMetadata":null}
```

Both entries have `readOnly` = `true` and `mandatory` = `false`. So the required parameter is also not mandatory in `props`. Only the route field tells a required parameter from an optional one. The builder uses the parameter name as the label and writes `description` = `null`.

A second builder step writes the two route fields: the configuration dialog of a bundle (test B1-06). [TEST] In UI Builder 30.1.12 three toolbox bundles opened a dialog "Select configuration for ...". They are Form, Playbook Stacked Vertical and Activity stream compose with modeless dialog. With the preselected option and **Done**, the builder wrote:

- `sys_ux_app_route.fields` = `table,sysId`;
- `sys_ux_app_route.optional_parameters` = `query,views,activityLogs,extraParams,fields,screen,selectedTabIndex,userPrefs,sysparmView`;
- 11 entries in `sys_ux_macroponent.props` of the page.

It also filled the test values. On one page the tester closed the dialog with Escape. Then the builder added the bundle and wrote no URL parameter. [TEST] So adding a component can change the route row. Chapter 7, section 7.3.5 has the bundle part.

```json
{"type":"CONTEXT_BINDING","binding":{"address":["table"],"category":"props"}}
```

The results were: [TEST]

| URL | Result |
|---|---|
| `/now/uibm-t05/record/problem/abc123` | The heading shows `table=problem sysId=abc123 extra=` |
| `/now/uibm-t05/record/problem/abc123/params/extra/hello` | The heading shows `extra=hello` |
| `/now/uibm-t05/record/problem` (no `sysId`) | "Page not found" |
| `/now/uibm-t05/record` | "Page not found" |

So a missing required parameter gives "Page not found". The page title is then "Not found | <experience>". An optional parameter goes after the required parts as `/params/<name>/<value>`. UI Builder showed the URL path of this page as `/record/{table}/{sysId}`. [TEST] The test used a name of one word. So it does not settle the question of kebab case and camelCase.

Rules that speakers state:

- A page can have any number of required parameters. [VID xEb6-E0Xk1w 18:55]
- UI Builder asks for names in "alphanumeric characters in camelCase". The text is a validation error. [VID 9cmCOxE2gaY 17:08]
- All variants of a page share the parameters. UI Builder says that a change "is going to be synced onto both variants". [VID fWcUhdM3sTk 5:01] The data agrees: the parameters live on the route, not on the screen. [PDI]
- Adding or removing a required parameter later breaks every existing link to the page. [VID QjHOqdHRybk 41:16]
- A page with a required parameter needs a test value before the Open button works. [VID qZfch57NrbY 8:21]
- A new variant takes the parameters of its page. A page with no record parameters cannot get them through a new variant. [VID y03GPgfuNJA 29:00]
- The documentation defines a required parameter as "a piece of data that your page requires, such as a sys_id, table, or query". [DOC]

Values of `fields` in exported apps: `table,sysId`, `sysId,type`, `sysId`, `tableId,tableName`, `url`, `uuid`, `searchContextConfigId`, `sysId,table,approvalId`. The field is empty on 35 of 52 Share rows. [SHARE]

### Top-level routes

A top-level route has `parent_macroponent` set to the app shell. Its element id is empty. The shell shows such a route in its main content area. [PDI] [GH]

SOW has 85 routes. 33 are top-level routes under Workspace App Shell. [PDI] A sample:

| `route_type` | `name` | `fields` | `optional_parameters` | Scope |
|---|---|---|---|---|
| `home` | Home | | | `sn_sow` |
| `record` | Record | `table,sysId` | `query,extraParams,views,selectedTabIndex,selectedTab` | `sn_sow` |
| `list` | List | | `listId,configId,tinyId` | `sn_sow` |
| `simplelist` | Simple List | `table` | `listTitle,listView,disableInlineEditing,query,userPrefs` | `sn_sow` |
| `search` | Search results | `globalSearchViewConfigId` | `searchTerm` | `sn_sow` |
| `kb_view` | Knowledge View | `table,sysId` | `mode` | `sn_sow` |
| `timer` | Timer | `time` | `isIncremental,useCase,timerCss` | `sn_sow` |
| `dashboard` | IT Agent Dashboard | | `sysId,tabSysId,filter,edit,element` | `sn_sow_inc` |
| `kpi-details` | KPI Details | `dataSource,dataSourceId` | `aggregate,breakdowns,scoreDate,domain,startDate,endDate` | `sn_sow_inc` |
| `unifiedmap` | Map | `rootNode` | `selectedNodeSysid,selectedNodeClass,selectedConnectionId,levels,presetId,perfLogging,debugger` | `sn_sow_itsm_common` |
| `notificationtray` | Notification tray | `notificationTrayDisplayed,notificationQueue,notificationTrayIsLoading,notificationUIRoute,toastItem` | | `sn_sow`; element id `wsSidepanel` |

The standard routes of a generated workspace are close to this set. [GH]

| `route_type` | `fields` | `optional_parameters` | Page shown |
|---|---|---|---|
| `home` | | `rootNode,levels,sysId,edit` | Home (page in the app) |
| `list` | | `listId,configId,tinyId` | List `2c08111d0fc21010036a83fa68767ef6` (platform page) |
| `simplelist` | `table` | `listTitle,query,disableInlineEditing` | Simple List `8515f3e853031010ffa5ddeeff7b1297` |
| `record` | `table,sysId` | `query,extraParams,views,selectedTabIndex` | Record Default (copy in the app) |
| `search` | `globalSearchViewConfigId` | `searchTerm` | Search results `72e447ee0b621010a8b1c96237673a7e` |
| `kb_view` | `table,sysId` | | Knowledge View |
| `dashboards` | | `sysId,edit,tabSysId,filter,element` | Dashboards `163a913b532c0110aab9ddeeff7b1241` |
| `dashboard-library` or `all-dashboards` | | `filter` | Dashboard overview |
| `analytics-center` | | `tab,filter` | Analytics center |
| `ac_kpi_details` | `uuid` | `scoreDate,breakdowns,domain,aggregate,startDate,endDate` | KPI Details |
| `visualization-designer` | `sysid` | | Visualization designer |
| `notificationtray` | `notificationTrayDisplayed,notificationQueue,notificationTrayIsLoading,notificationUIRoute,toastItem` | | Workspace notification `2683731bb7fa5010fddc6c91de11a93c`; element id `wsSidepanel` |

The Fluent `Workspace()` function builds four routes: `home`, `list`, `simplelist` and `record`. [SDK] [GH] The table shows its defaults. [SDK]

| `route_type` | `name` | `fields` | `optional_parameters` | `sys_ux_screen.macroponent` |
|---|---|---|---|---|
| `record` | Record Default | `table,sysId` | `query,extraParams,views,selectedTab` | a new page macroponent per workspace |
| `list` | List Page | | `listId` | `2c08111d0fc21010036a83fa68767ef6` |
| `home` | Dashboards Default | | `sysId,edit,tabSysId,filter,element` | `163a913b532c0110aab9ddeeff7b1241` |
| `simplelist` | Simple List | `table` | `listTitle,query,disableInlineEditing` | `8515f3e853031010ffa5ddeeff7b1297` |

All four routes and screens have `parent_macroponent` = `c276387cc331101080d6d3658940ddd2` and `order` = `0`. [SDK]

### Nested routes in viewports

A viewport is a composition node that shows another page inside a page. A nested route names the page that owns the viewport, and the viewport node inside it. [PDI]

- `parent_macroponent` is the page macroponent that holds the viewport.
- `parent_macroponent_composition_element_id` is the `elementId` of the viewport node in `sys_ux_macroponent.composition` of that page.

![Top-level and nested routes](../diagrams/ch03-nested-routes.svg)

52 of the 85 SOW routes are nested. [PDI] Examples:

| Parent macroponent | Element id | Routes | `order` |
|---|---|---|---|
| Service desk landing page PAR SNC | `viewport_xio` | `announcement` | |
| Service desk landing page PAR SNC | `viewport_dbh` | `quick-link` | |
| Service desk landing page PAR SNC | `viewport_usi` | `upcoming-task` | |
| Record Page Tabs | `ckiiwfdnffoaaaabbbbddghhdamgvmbbbba` | `incident-overview`, `sow-playbook` | 0, 1000 |
| Record Information | `viewport_glu` | `caller-contact` | 900 |
| Record Information | `viewport_1` | `caller-records` | 100 |
| Record Information | `modal_viewport` | `sowformmodal`, `sowformmodalv2`, `additional-collaborators` | |
| Workspace App Shell | `wsSidepanel` | `notificationtray` | |
| Record Page(task) (portal, [GH]) | `tab_set_1` | `rec_tas_activity`, `rec_tasks`, `rec_task_additional`, `rec_task_attachment` | 0, 100, 200, 300 |
| home v1.0 ([SHARE]) | `viewport_kpm` | "Share Details", "share" | |

![The `sys_ux_app_route` form of the SOW route "Overview". Parent Macroponent is "Record Page Tabs". The Composition Element ID field is filled.](../images/req-ch03-02.jpg)

In the portal example `tab_set_1` is the `elementId` of a node with definition type `MACROPONENT_VIEWPORT` and label "Tab Set 1". [GH]

The same screen collection can serve several nested routes. SOW reuses the collections Announcement, Quick link and Upcoming Task under four other landing page macroponents. Each one uses another element id, such as `viewport_jlu`, `viewport_jtr` or `viewport_zph`. [PDI]

Some SOW routes seemed to have an element id and no parent macroponent. Examples: `collaborate` (order 500) and `requestor-info` (order 102) with element `contextual_sidebar`; `interceptor`, `kb_template_selector_modal` and `sowformmodalv2` with element `modalContainerViewport`. [PDI]
A later read corrects this for `collaborate` and `requestor-info`. They name a parent sys_id, `fc319b36537030102d05ddeeff7b12bd`, and no `sys_ux_macroponent` row has it. [PDI]
The older text said that these rows seem to feed a named viewport that any page may have. Test UIBT-117 disproved it for `contextual_sidebar`. [TEST] A route with an empty parent added no tab. A route with a parent sys_id that no row has added no tab. So a route must name the page that holds the viewport. Test UIBT-205 found the same rule for `modalContainerViewport`. [TEST] A route with an empty parent, or with a parent sys_id that no row has, does not open in the modal. Such a route with an empty parent is also no top-level URL ("Not found").

How speakers use the two fields:

- The parent macroponent "defaults to the workspace app shell". To show a modal on the record page, set it to the macroponent of the record page. [VID E9FhNpk0Mwk 6:35]
- The standard modal viewport of the record page has the id `modalContainerViewport`. [VID E9FhNpk0Mwk 8:12] The documentation gives the same two values for a page variant in the modal of the record page. [DOC]
- A route edit can hide the page in UI Builder. Forum users report this for Vancouver and Washington DC. They set `sys_ux_app_route.parent_macroponent_composition_element_id` to `modalContainerViewport` on the route that UI Builder had made. The page then left the page list of UI Builder. One user says that Xanadu did not show the fault. [COMM] ([thread](https://www.servicenow.com/community/developer-forum/ui-builder-page-disappears-after-adding-parent-macroponent/td-p/2941234); a [blog post](https://jessems.com/posts/2023-03-24-opening-modal-from-a-record-in-configurable-workspaces/) of 2023 describes the same recipe and two editor faults)
- The threads give two ways round it. Leave the first route as it is and add a second route for the modal. Or keep two routes that differ only in this field. [COMM]
- Test UIBW-10 confirmed the report and the fix on UI Builder 30.1.12. [TEST] The experience "UIBM TW10" had one page with one route. With `parent_macroponent_composition_element_id` = `modalContainerViewport` on that route, the experience page of UI Builder said "There are no pages in this experience yet". The runtime URL still rendered the page in the main content, not in a modal. Then the first route got an empty field again, and a second route was added that differs only in this field. The page was back in the list, one time. So the platform accepts two routes with the same `route_type` in one app configuration. The user's note that Xanadu "was fine" does not hold for 30.1.12.
- **Rule for a generator:** a page that must open in the modal viewport needs a plain route too. Without it UI Builder cannot list the page. [TEST]
- Test UIBT-205 tested which route the runtime uses. [TEST] Two routes had one `route_type` and two different screen collections. The modal open used the route that names the page and the element id. The URL `/now/<path>/<route_type>` used the plain route. So the modal and the URL can show two different pages. A nested route that names its page is also a top-level URL.
- How the test opened the modal: it set three properties of the node `modalContainerViewport` on a copy of the shipped Record page. They were `bare` = true, `displayOptions` = `{size:'md'}` and `contents` = `{route, fields:{}, params:{}}`. These are the values that the shipped script "Record Modal" writes into client state. A `route` that no route row has opens nothing and logs no error. [TEST]
- UI Builder can open the route record: page settings > Open page definition > related list UX App Routes. [VID cYv7lIzy14M 11:04]
- For a tab on the record page, the parent macroponent is "Record page tabs". Copy the element id from an existing out-of-box route. [VID PSeTXiMq84c 6:32] [VID 3V8yWfdAf48 4:11]
- One speaker says that App configuration can stay empty for a nested tab route. [VID 3V8yWfdAf48 4:11]
- On one release, a page left the page list of UI Builder after the element id was filled. [VID E9FhNpk0Mwk 9:51]

Test UIBT-12 wrote a nested page by hand with the Table API. [TEST] The two parent fields did not hold the same value:

| Row | Field | Value |
|---|---|---|
| Child `sys_ux_app_route` | `parent_macroponent` | The parent page macroponent |
| Child `sys_ux_app_route` | `parent_macroponent_composition_element_id` | `viewport_1` |
| Child `sys_ux_app_route` | `app_config` | The experience |
| Child `sys_ux_screen` | `parent_macroponent` | Workspace App Shell |

The nested screens of SOW have the same form. [PDI] The child page showed at `/now/uibm-t12/home/sub/child`. That URL opens the child as its own full-size screen and hides the parent. It does not fill the viewport (test UIBT-117). [TEST] UI Builder showed the child inside the viewport of the parent page. [TEST] Chapter 7, section 7.12, has the viewport node and the load handler.

Test B1-15 made two sub-pages in UI Builder 30.1.12 and read the rows. [TEST] The builder writes the route as the table above shows. It writes the child screen in another way: `sys_ux_screen.parent_macroponent` names the parent page, not the app shell. `sys_ux_screen.app_config` is the experience. `sys_ux_app_route.extension_point` is empty. The child macroponent has `sys_ux_macroponent.category` = `page`. The test did not run the sub-pages. So both forms of the child screen are on the instance: the shell form of test UIBT-12 and of SOW, and the parent page form of the builder.

**Both forms work.** Test UIBT-117 ran both forms, in hand-made pages and in the sub-pages that UI Builder made. [TEST] Each loads into the viewport with the same handler. `sys_ux_screen.parent_macroponent` made no difference at runtime. The route decides: it must name the parent page and the viewport.

A Share project adds a sidebar tab to a store workspace with records only. It ships a route, a screen collection and a screen. The route sets `app_config` to the store workspace, `parent_macroponent` to the platform record page, element id `contextual_sidebar`, `icon` `pencil-page-outline` and `order` 120. [SHARE]

### Nested routes that a template copy makes

A new page from a template can use the option "Copy contents of the page". UI Builder then copies the nested routes of the template page too. [GH] One exported app shows the result for the List template. [GH]

| `route_type` | `fields` | `app_config` | `parent_macroponent` | Element id | `screen_type` |
|---|---|---|---|---|---|
| `kb_template_selector_modal` | `table` | empty | the new list page of the app | `modalContainerViewport` | `1df7d1fc475a511052aee522736d430e`, a platform row |
| `interceptor` | `table,sysId,pageTitle,pageSubTitle,useDomain` | `4d69d0ed73c4301045216238edf6a7ea` (Service Operations Workspace) | the new list page of the app | `modalContainerViewport` | `9f5b1c8b0b8330106237818393673a6c`, a platform row |

Three facts follow. [GH]

- The copy points `parent_macroponent` at the new page.
- The copy keeps the `screen_type` of the platform. The app owns the route and not the screens.
- `app_config` on a nested route can be empty. It can also name another experience. Here it names SOW, in an app that is not SOW.

So a reader of an export must not use `app_config` alone to find the routes of an experience. The safe key for a nested route is `parent_macroponent`.

### Routes of user dashboards

One export holds a route with a generated `route_type`, an empty `app_config` and the parent macroponent "Dashboard viewport" (`3119f143532510102b54ddeeff7b126e`). [GH] Two `sys_ux_route_permission` rows share that route. Section 3.10 describes them.

A dashboard that a user makes today does not write such a route (test UIBS-21). [TEST] "Create new dashboard" with the in-line editor wrote `par_dashboard`, `par_dashboard_tab`, two `par_dashboard_canvas` rows, `par_dashboard_permission`, `par_dashboard_visibility` and `par_dashboard_user_metadata`. It wrote no `sys_ux_app_route`, no `sys_ux_route_permission`, no screen and no macroponent. On dev435256 no route has the parent "Dashboard viewport", no page uses that component, and the toolbox does not show it. So the route form of the export belongs to an older dashboard component. We could not make it by clicks. Chapter 9, section 9.10, has the dashboard rows.

### `order` and `icon` on tab routes

`order` decides the position of a tab inside a page collection. [VID cYv7lIzy14M 10:14] It does not decide between two routes with the same `route_type`. Test UIBT-103 made two `home` routes on one `sys_ux_app_config`, each with its own page. The route with the higher sys_id won in 4 of 4 cases, whatever its `order`. [TEST] So `order` breaks no tie. Never write two routes with one `route_type`. A new route gets `0` and shows first. The out-of-box SOW sidebar routes use values from about 0 to 900. [VID cYv7lIzy14M 10:14] In Share files 44 of 52 routes have `0`; tab routes use `100`, `200`, `300`, `120` and `500`. [SHARE]

`icon` is not on the form or the list by default. The value is a Now icon name in lower case with hyphens, such as `fire-outline`. [VID cYv7lIzy14M 14:28]

### `extension_point`

A route joins a page collection by setting `extension_point`. A page collection is a named tab set, modal set or viewport that other apps can extend. Table `sys_ux_extension_point` stores it. Chapter 8 describes that table. 136 routes on the instance set the field. The most used targets are "List page modals" 14, "SOW - Sidebar tabs top" 13 and "Asset Workspace Modals" 12. [PDI]

This route field is what the runtime needs. Test UIBT-117 ran four collection pages. A page loads when `sys_ux_app_route.extension_point` is set. `sys_ux_macroponent.extension_point` alone does not load the page. [TEST] Chapter 4, section 4.14.4, has the table.

Test B1-15 made a page collection and one page in it with UI Builder 30.1.12. [TEST] The builder writes these rows.

| Record | Field | Value |
|---|---|---|
| `sys_ux_extension_point` | `name` | The name of the collection, here "UIBM S10 Collection" |
| `sys_ux_extension_point` | `type` | `viewport` |
| `sys_ux_extension_point` | `app_shell` | The app shell of the collection, here UXR Base Experience Shell |
| `sys_ux_extension_point` | `component`, `controller` | empty |
| `sys_ux_extension_point` | `controller_dependencies` | `[{"definition":{"id","name"},"depKey"}]` |
| `sys_ux_app_route` of the page | `extension_point` | The `sys_ux_extension_point` sys_id |
| `sys_ux_app_route` of the page | `app_config` | empty |
| `sys_ux_app_route` of the page | `parent_macroponent` | The app shell of the collection |
| `sys_ux_screen` of the page | `app_config` | empty |
| `sys_ux_screen` of the page | `parent_macroponent` | The app shell of the collection |
| `sys_ux_macroponent` of the page | `category` | `sub_page` |
| `sys_ux_macroponent` of the page | `extension_point` | The `sys_ux_extension_point` sys_id |

So the builder sets `extension_point` in two places: on `sys_ux_app_route` and on `sys_ux_macroponent`. It does so only for a page of a page collection. A sub-page of a viewport has an empty `extension_point` on both rows, and its macroponent has the category `page`. The value `sub_page` of `sys_ux_macroponent.category` marks a page of a page collection. The host page links to the collection from the other side, in the node key `extensionPoints` of its viewport. Chapter 7, section 7.12.6, and Chapter 8, section 8.3, have the details.

### `interoperable`

The field is `true` on 33 of 1985 routes. [PDI] UI Builder wrote `false` in our tests. [TEST] Section 3.10 describes the table that uses it.

### Counts across the instance

1949 of 1985 routes have `parent_macroponent`. 150 have no `app_config`. [PDI]

## 3.9 `sys_ux_dependent_route` (UX App linked routes)

### Purpose

One row links a primary route to another route that the primary route opens. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 11. Scopes: `sn_sow_inc` 4, `sn_sow` 3, `sn_ne_menu_editor` 3, `sn_itsm_ra` 1. [PDI]

### Fields

| Field | Label | Type | Reference | Mandatory | What it holds | Example |
|---|---|---|---|---|---|---|
| `sys_ux_dependent_route.route` | Route | reference | `sys_ux_app_route` | yes | The primary route | `a4f4c1ca7300301045216238edf6a7cc` (Record) |
| `sys_ux_dependent_route.dependent_route` | Linked route | document_id | table named in `dependent_route_table` | yes | The linked route | `518e5a48f8d56a10f8775f2783e9b748` (Map) |
| `sys_ux_dependent_route.dependent_route_table` | Linked route table | table_list | | | Table of the linked route | `sys_ux_app_route` on all 11 rows |

Dictionary help: `route` is the "Primary UX App route that includes or references other linked routes". `dependent_route` is the "Route record from the selected table that is linked to the primary route". [PDI]

### Rows on the instance

| Primary route | Linked routes |
|---|---|
| SOW Record | Knowledge View, Recommended Actions ITSM Expanded Search, Map, Simple List, SOW Password Reset Main SNC, Impacted locations |
| Simple List | Record |
| Recommended Actions ITSM Expanded Search | Record |

Three rows in scope `sn_ne_menu_editor` link a route to itself. [PDI] The same three routes are the source routes of three cross-experience routes in section 3.10. [PDI]

The documentation on shared pages gives one use. When an experience shares a page, "you must specify all the linked pages associated with it". [DOC] So a linked route names a page that the primary page opens and that must travel with it. What else the runtime does with a linked route is not stated in our sources. Test UIBT-150 tried one case. [TEST] It shared a route `t143` into a target workspace and linked a second route `t150linked` to it with one `sys_ux_dependent_route` row. The URL `/now/uibm-t137/t150linked` gave "Not found". So a `sys_ux_dependent_route` row alone does not make the linked page reachable in the target experience. Test UIBT-205 tested the navigation from the shared page to the linked page in the target workspace. [TEST] The click gave no visible navigation: the URL and the tab stayed. The linked page loaded into a hidden second `sn-canvas-screen` (`display: none`). After the `sys_ux_dependent_route` row was deleted, the click gave exactly the same result. In the source experience the same click navigated as normal. So the row had no effect that the test could see. A linked page needs its own `sys_ux_interoperable_route` row to be usable in the target.

## 3.10 Cross-experience routes and route permissions

### `sys_ux_interoperable_route` (UX Cross-experience route)

One row lets a target experience show screens of a route that another experience owns. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. Rows: 4. [PDI]

| Field | Label | Type | Reference | Mandatory | Default | Help text from the dictionary | Example |
|---|---|---|---|---|---|---|---|
| `source_route` | Source route | reference | `sys_ux_app_route` | yes | | "Shared source route to be applied. Only routes enabled to use across experiences are applicable." | `c9687e872f2122102a76b001a03f9b85` (Create new article) |
| `target_experience` | Target experience | reference | `sys_ux_app_config` | yes | | "Target experience to render the shared page" | `4d69d0ed73c4301045216238edf6a7ea` (Service Operations Workspace) |
| `interoperable_name` | Name | string | | | | "Unique name to identify this shared page configuration" | `KB interceptor for SOW workspace` |
| `description` | Description | translated_text | | | | "A brief summary or purpose of using this shared page" | `interoperable KB interceptor for SOW workspace` |
| `screens` | Screens | glide_list | `sys_ux_screen` | | | "List of applicable screens from the shared route to be consumed in the target experience. Leave empty if all screens are to be considered." | `81687e872f2122102a76b001a03f9b9b` (Default) |
| `alias_route` | Alias route | string | | | | "Optional alias name to refer the shared source route in target experience" | empty |
| `interoperable_order` | Evaluation order | integer | | | `0` | "Order of evaluation when multiple shared pages match" | `0` |
| `interoperable_condition` | Evaluation condition | string | | | | "Condition under which this shared route is applicable" | empty |
| `advanced` | Use scripted evaluation condition | boolean | | | `false` | "Use an advanced scripted condition to determine when to render this shared route" | `false` |
| `interoperable_scripted_condition` | Script | script | | | | "Scripted condition under which this shared route is applicable" | empty |
| `active` | Active | boolean | | | `true` | "Indicates whether this route is currently active" | `true` |

All field names in the table carry the prefix `sys_ux_interoperable_route.`.

Rows on the instance: the Knowledge Center route "Create new article" is shared into Service Operations Workspace. Three `sn_ne_menu_editor` routes (Record, Editor, Create) are shared into "Platform Editing SNS". [PDI]

Three fields work together:

1. `sys_ux_app_route.interoperable` allows a route to be shared.
2. `sys_ux_interoperable_route` shares it into one target experience.
3. `sys_ux_screen.disable_interoperable` keeps one variant out of the sharing.

The documentation describes the same steps from the user side. The owner turns on **Use across experiences** on the route in the UX App Configuration. The other experience adds the page in UI Builder with **+ > Advanced > Add a page from another experience**. The user picks all variants or some variants. The user then sets **Order of evaluation**, **Audiences** and **Conditions**. [DOC] These inputs match the fields `screens`, `interoperable_order` and `interoperable_condition`, and the audience table below. [PDI] The documentation also notes that shared pages are configured only in the platform. [DOC] Our notes do not show how that limit fits with the UI Builder step. Test UIBT-150 wrote the rows by Table API. [TEST]

- The source route got `interoperable` = `true`. One `sys_ux_interoperable_route` row had `target_experience` = the app config of the target, `screens` = the screen, and `alias_route` = `t150alias`.
- `/now/uibm-t137/t150alias` opened the shared page inside the target workspace.
- `/now/uibm-t137/t143`, the `route_type` of the source, gave "Not found". So with an `alias_route` the shared page is reached by the alias only.
- The UI Builder dialog was not opened. [UNSURE]
- Test UIBT-205 wrote a row with an empty `alias_route`. [TEST] The shared page then opened in the target under the `route_type` of the source route (`/now/uibm-t50/share2`). A button with a `NAV_ITEM_SELECTED` target to that route also navigated there.

### `sys_ux_m2m_interoperable_route_applicability`

The table attaches an audience to a cross-experience route. It has 0 rows on the instance. [PDI]

| Field | Type | Reference | What it holds |
|---|---|---|---|
| `sys_ux_m2m_interoperable_route_applicability.interoperable_route` | reference | `sys_ux_interoperable_route` | The shared route |
| `sys_ux_m2m_interoperable_route_applicability.audience` | reference | `sys_ux_applicability` | The audience |

### `sys_ux_route_permission` (UX Dashboard Route Permission)

#### Purpose

One row gives users, groups or roles one kind of access to one route. The kind is read or write. [PDI] The label of the table names dashboards. The data fits that label: the rows that we found belong to dashboard routes. [GH]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 1. [PDI]
- The table cannot be extended (`sys_db_object.is_extendable` is `false`). [PDI]
- No business rule (`sys_script`) runs on the table. [PDI]
- 13 access control rows in `sys_security_acl` name the table. One of them is a field rule on `sys_ux_route_permission.roles`. [PDI]

#### Fields

We read the dictionary (`sys_dictionary`) and the choices (`sys_choice`) again on 2026-11-27. [PDI]

| Field | Label | Type | Reference | Mandatory | Default | Choices | What it holds | Example |
|---|---|---|---|---|---|---|---|---|
| `sys_ux_route_permission.route` | Route | reference (32) | `sys_ux_app_route` | | | | The route that the row shares | `ab96c83377403010dd0359033f5a99ef` [PDI] |
| `sys_ux_route_permission.type` | Type | choice (40) | | | `read` | `read` = Read; `write` = Write | The kind of access | `write` [PDI] |
| `sys_ux_route_permission.users` | Users | glide_list (1024) | `sys_user` | | | | Comma list of user sys_ids | two user sys_ids [PDI] |
| `sys_ux_route_permission.groups` | Groups | glide_list (1024) | `sys_user_group` | | | | Comma list of group sys_ids | empty [PDI] |
| `sys_ux_route_permission.roles` | Roles | glide_list (1024) | `sys_user_role` | | | | Comma list of role sys_ids | empty [PDI] |
| `sys_ux_route_permission.active` | Active | boolean | | | `true` | | On or off | `true` [PDI] |

No field is mandatory. No field is read only. [PDI] Only `type` has a hint: "Type of Permission". [PDI]

#### The row on the instance

| Field | Value |
|---|---|
| `sys_id` | `6f960c3377403010dd0359033f5a9924` |
| `route` | `ab96c83377403010dd0359033f5a99ef` |
| `type` | `write` |
| `users` | `a8f98bb0eb32010045e1a5115206fe3a,62826bf03710200044e0bfc8bcbe5df1` |
| `groups`, `roles` | empty |
| `active` | `true` |
| `sys_created_on`, `sys_created_by` | `2021-05-17 15:38:03`, `abraham.lincoln` |
| `sys_mod_count` | `1` |
| `sys_scope`, `sys_package`, `sys_update_name`, `sys_name` | empty |

The two users are the demo users `abel.tuter` and `abraham.lincoln`. [PDI] No `sys_ux_app_route` row on the instance has the sys_id in `route`. [PDI] So the row points at a route that does not exist. The row is most likely old demo data. [UNSURE]

#### Rows in an exported app

One GitLab repository holds two rows. Both name the same route. [GH]

| Row | `type` | `users` | `groups`, `roles` | `active` |
|---|---|---|---|---|
| `b43b3cc92feb45107cd2d0e62799b63a` | `write` | `6816f79cc0a8016401c5a33be04be441` | empty | `true` |
| `bc3b3cc92feb45107cd2d0e62799b637` | `read` | empty | empty | `true` |

The file of the first row reads: [GH]

```xml
<sys_ux_route_permission action="INSERT_OR_UPDATE">
    <active>true</active>
    <groups/>
    <roles/>
    <route display_value="INCATech Help Desk">783b3cc92feb45107cd2d0e62799b635</route>
    <type>write</type>
    <users>6816f79cc0a8016401c5a33be04be441</users>
</sys_ux_route_permission>
```

The route of these rows is not a normal page route. [GH]

| Field of the route | Value |
|---|---|
| `sys_ux_app_route.name` | `INCATech Help Desk` |
| `sys_ux_app_route.route_type` | `cl39iuq7k0024396zn5k49gm7` (a generated id) |
| `sys_ux_app_route.app_config` | empty |
| `sys_ux_app_route.parent_macroponent` | `3119f143532510102b54ddeeff7b126e` (Dashboard viewport) |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | `PGx19X02X1991xXimVEbm9pPYokBTAyq5` |
| `sys_ux_app_route.screen_type` | `743b30892feb45107cd2d0e62799b654` (INCATech Help Desk) |

Our reading is this. A user made a dashboard in the workspace. The platform saved the dashboard as a route under the platform macroponent "Dashboard viewport". The two permission rows are the share list of that dashboard. The owner has the `write` row. [GH] [UNSURE] Test UIBS-21 narrowed this reading. [TEST] It does not hold for the current Platform Analytics dashboards: their share list is `par_dashboard_permission`, and a share writes no `sys_ux_route_permission` row. The reading stayed open for the older component "Dashboard viewport" only. Test UIBT-207 then confirmed it for routes under that component (below). [TEST]

The data does not show what a `read` row with no user, group or role means. Test UIBT-207 shows it: the row means no one. [TEST]
Test UIBT-142 wrote four rows for normal page routes: an empty `read` row, a `read` row with one user, a `write` row with one user and a `read` row with one role. [TEST] The Table API insert as `admin` answered 201. The rows changed nothing. They did not open a route and did not close one. Only the `ux_route` ACL decided. So route permission rows do nothing on a normal page route.

**The rows are the share list for route records (test UIBT-207).** [TEST] The test wrote six `sys_ux_app_route` rows under "Dashboard viewport", with an empty `sys_ux_app_route.app_config`. Then three test users read and wrote the route rows through the Table API.

- The record ACLs of `sys_ux_app_route` and `sys_ux_route_permission` read the rows. They call `UxFrameworkScriptables.evaluateRoutePermission(<route>, <parent_macroponent>, "read")`, or the same with `"write"`.
- The rows do not decide who can open a page.

| Case for a route under "Dashboard viewport" | Result |
|---|---|
| No permission row | The test users can read the route row. They cannot write it (403). |
| A `read` row with a user or a role | Only that user, or users with that role, can read the route row (others get 404). |
| A `write` row with a user | That user can read and write the route row. |
| A `read` row with all fields empty | Nobody can read the route row. The row hides a route that was readable with no row. |

The test users all had `canvas_user`. A user with no role was not tried. No page was rendered through the "Dashboard viewport" component. [UNSURE] Chapter 15, section 15.8.1, has the same result.

#### Rules for a writer

- A normal page needs no row in this table. UI Builder wrote none in our tests. [TEST]
- A row belongs to a route with an empty `app_config` and the parent "Dashboard viewport" in the one export that we have. [GH]
- The list fields hold sys_ids, not names. [PDI] [GH] A user sys_id from one instance may not exist on another instance.
- Chapter 15 covers the `ux_route` access rule of an experience. This table is a different thing: it works per route and per user.

## 3.11 `sys_ux_screen_type` (UX Screen Collection)

### Purpose

One row is one screen collection. A screen collection is a named group of variants that one route can show. The row has a name and a description, and no other content. [PDI] One speaker calls it "a placeholder that wires other things together". [VID PSeTXiMq84c 4:54]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 1724. The largest groups are `sn_vsc` 168, `global` 166, `sn_oe_sfs` 137 and `sn_cmdb_ws` 100. [PDI]
- Linked from: `sys_ux_app_route.screen_type`, `sys_ux_screen.screen_type`, `sys_ux_screen_type_condition_script.screen_type`. [PDI]

### Fields

| Field | Label | Type | Mandatory | What it holds | Example |
|---|---|---|---|---|---|
| `sys_ux_screen_type.name` | Name | translated_field (255) | yes | Name of the collection | `Home` [TEST] |
| `sys_ux_screen_type.description` | Description | translated_text (4000) | | Free text | empty [TEST] |

### How rows link

One route points to one collection. Many screens point to the same collection. [PDI]

Several routes may share one collection. SOW has 85 routes and 53 collections. [PDI] UI Builder gave the collection the page name in our test. [TEST]

The form of a collection has the related lists UX Screens and UX App Routes. [VID 3V8yWfdAf48 3:22]

## 3.12 `sys_ux_screen` (UX Screen)

### Purpose

One row is one variant of a page. The row points to the page macroponent. It also carries the order, the condition, the values for the page props and the event mappings to the parent. [PDI]

![Pages and their variants in the experience overview](../images/03-experience-pages-variants.jpg)

The experience overview lists each page with its variants, the order, the number of audiences and the conditions. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 1926. The largest groups are `global` 179, `sn_vsc` 158, `sn_oe_sfs` 141 and `sn_cmdb_ws` 102. [PDI]
- Linked from: `sys_ux_applicability_m2m_screen.screen`, `sys_ux_screen_condition.screen`, `sys_uib_screen_test_values.screen`, `sys_ux_screen_attrs.screen`, `sys_ux_interoperable_route.screens`, `sys_uib_hook.context_table_document_id`. [PDI]

### Fields

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_screen.name` | Screen Name | translated_field (255) | | yes | | Name of the variant | `Home default` [TEST] |
| `sys_ux_screen.screen_type` | Screen Collection | reference | `sys_ux_screen_type` | | | The collection (the page) | `4142f0b183f01310d6401665eeaad31c` (Home) [TEST] |
| `sys_ux_screen.app_config` | App Configuration | reference | `sys_ux_app_config` | | | The experience | `96e1f47183f01310d6401665eeaad33f` [TEST] |
| `sys_ux_screen.macroponent` | Page Definition | reference | `sys_ux_macroponent` | yes | | The page macroponent that the variant shows | `8942f0b183f01310d6401665eeaad34d` (Home default) [TEST] |
| `sys_ux_screen.parent_macroponent` | Parent Macroponent | reference | `sys_ux_macroponent` | | | The shell or page that hosts the variant | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) [TEST] |
| `sys_ux_screen.order` | Order | integer | | | `0` | Evaluation order of the variant | `0`, `50`, `1000` [TEST] [PDI] |
| `sys_ux_screen.active` | Active | boolean | | | `true` | On or off | `true` [TEST] |
| `sys_ux_screen.screen_condition` | Screen Condition | string (512) | | | | Encoded-query condition on route parameters | `table=sys_email` [PDI] |
| `sys_ux_screen.macroponent_config` | Macroponent Configuration | json (8000) | | | | Values for the props of the page | see below [TEST] |
| `sys_ux_screen.event_mappings` | Event Mappings | json (8000) | | | | Maps page events to events of the parent | see below; empty in our test [TEST] |
| `sys_ux_screen.disable_auto_reflow` | Disable Auto Reflow | boolean | | | `false` | Turns auto reflow off for this page [DOC] | `true` [TEST] |
| `sys_ux_screen.disable_interoperable` | Restrict use across experiences | boolean | | | | Blocks use of the variant in other experiences | `false` [TEST] |
| `sys_ux_screen.required_translations` | Required translations | json_translations (8000), read only | | | | Translations that the screen needs | `[ ]` [TEST] |
| `sys_ux_screen.rollback_screen` | Rollback screen | reference | `sys_ux_screen` | | | "Screen for rollback" | empty on all 1926 rows [PDI] |
| `sys_ux_screen.description` | Description | translated_text (4000) | | | | Free text | empty [TEST] |
| `sys_ux_screen.sys_domain` | Domain | domain_id, read only | | | `global` | Domain | `global` [TEST] |
| `sys_ux_screen.sys_domain_path` | Domain Path | domain_path | | | `/` | Domain path | `/` [TEST] |
| `sys_ux_screen.sys_overrides` | Override | reference | `sys_ux_screen` | | | Domain override | empty on all 1926 rows [PDI] |

Dictionary help texts: [PDI]

- `app_config`: "App to use this router configuration".
- `parent_macroponent`: "Macroponent that contains this screen".
- `disable_interoperable`: "Disable usage of this screen in other experiences."
- `required_translations`: "JSON Array, holding the translations required by this screen".

The table has no field `parent_screen`. One video digest guessed that name for the label "parent screen". [VID 47FcXL8MEJw 0:02] The dictionary has only `parent_macroponent`. [PDI]

### `parent_macroponent` and `app_config`

For a top-level page, both fields repeat the values of the route. [SHARE] [TEST] For a nested page, `parent_macroponent` can differ. In test UIBT-12 the route named the parent page and the screen named the Workspace App Shell. The page worked. The nested screens of SOW have the same form. [TEST] [PDI] The test wrote only this form. Test UIBT-117 ran both forms, and both work. [TEST] Test B1-15: UI Builder 30.1.12 writes the parent page in `sys_ux_screen.parent_macroponent` of a viewport sub-page. [TEST] For a page of a page collection it writes the app shell of the collection and an empty `app_config`. The classic form of a page macroponent has a related list "Child screens". Each row there is a screen whose parent is that page. [VID ZIYIAdQ52uA 2:22] [VID d7mRHjudA7w 7:17]

All 65 SOW screens have `parent_macroponent` and `macroponent_config`. [PDI] 203 screens on the instance have no `app_config`. [PDI]

One macroponent can serve several screens. A Share project uses one page for 3 screens. [SHARE] A screen can also point at a platform page that the app does not own. One Share project has 10 such screens. [SHARE]

**One page under two parents did not work (test OPS-1).** [TEST] One macroponent had two `sys_ux_screen` rows with two different values of `parent_macroponent`. Under the second parent the viewport showed "No content available.", with no error. The fix was one macroponent, one screen and one route for each parent. The cause is in server code that we could not read. Chapter 4, section 4.14.1, has the detail.

### What a new variant and a deleted variant write

One exported app pairs each step of a video with its rows. [GH] [VID ws0r7SJjJvg 1:20]

| Step in UI Builder | Rows | Evidence |
|---|---|---|
| Create a variant of a page | One `sys_ux_macroponent`, one `sys_ux_screen`, one `sys_uib_screen_test_values`. No new route. No new screen collection. | [GH] |
| Delete a variant | Delete records for the same three rows. The route and the screen collection stay. | [GH] |
| Add an audience to a variant | One `sys_ux_applicability_m2m_screen` row | [GH] [TEST] UIBS-15 |

The new screen points to the same `screen_type` as the first variant. [GH] The three rows of a new variant have create times within one second. [GH]

The same export holds four rows with no route. A first page "home" was made. Its route was deleted four minutes later. The screen collection, the screen, the page macroponent and the test values row are still in the app. [GH] The files do not show where the author deleted the route. Test UIBS-15 found the likely place: **Delete page** in UI Builder. [TEST]

**"Delete page" removes only the route (test UIBS-15).** [TEST] In UI Builder 30.1.12, page settings > General > **Delete page** shows this confirm text: "This will delete all of the variants associated with the page, too". That text is wrong for the records. The builder deleted one row: `sys_ux_app_route` (one `sys_metadata_delete` row). The `sys_ux_screen_type` row, the `sys_ux_screen` row and the `sys_ux_macroponent` row still existed 9 minutes later. The page was gone from the page list of the builder. So each deleted page leaves three orphan rows, plus its `sys_uib_screen_test_values` row when it has one. A cleanup must delete all four records itself: route, screen collection, screen and macroponent. An export has no check for this.

The same sweep read what the other page settings clicks write in UI Builder 30.1.12. [TEST] No runtime check ran.

| Click in page settings | Rows the builder writes |
|---|---|
| Variant **Name** changed, Save | UPDATE `sys_ux_screen.name` and `sys_ux_macroponent.name`, the same text. Nothing else. |
| Variant > **Duplicate** > Create | INSERT one `sys_ux_screen` (same `screen_type`, same `order`), one `sys_ux_macroponent` (all content fields equal), one `sys_uib_screen_test_values`. No route, no screen collection. |
| Manage audiences > add an audience | INSERT one `sys_ux_applicability_m2m_screen` (`order` 0, `active` true) |
| Manage audiences > pick another audience | UPDATE of the same link row. No second row. |
| General: Page name, URL path, a required parameter, Save | UPDATE `sys_ux_app_route` only: `name`, `route_type`, `fields` |
| Create variant > Add variant > template "Standard record" | INSERT one `sys_ux_screen`, one `sys_ux_macroponent` (a copy of the template), three `sys_ux_client_script`, one `sys_uib_screen_test_values`. The route does not change: it does not get the template parameters `table` and `sysId`. |
| Variant > **Delete** | DELETE `sys_ux_screen`, then `sys_ux_macroponent`; two `sys_metadata_delete` rows |
| General > **Delete page** | DELETE `sys_ux_app_route` only |

Three limits of a page rename follow from row 5. The `sys_ux_screen_type.name` keeps the old page name. `sys_ux_app_config.landing_path` is not followed: when the landing page gets a new URL path, the experience has no valid landing page, and the Landing path picker of the settings shows empty. The variants do not get a new parameter in `props` at that Save.

**No warning for the default variant.** The builder deleted the first variant of a page (`order` 0, no audience) with no refusal and no extra warning. [TEST]

### `disable_auto_reflow`

The field turns auto reflow off for one page. Section 3.5 describes auto reflow. [DOC]

UI Builder wrote `true` on the screen and `false` on the page macroponent and on the app configuration. [TEST] The test chose "Build responsive" in the create page dialog. The documentation says that this choice exists for a new page from scratch as of Xanadu Store Release 1. [DOC] The Fluent `Workspace()` function writes `false` on its screens. [SDK] In Share files the field exists on 8 of 57 screens; 7 hold `true`. [SHARE]

Test UIBS-03 proved the cause. [TEST] It made two pages in the same dialog of UI Builder 30.1.12. The page with **Build responsive** got `sys_ux_screen.disable_auto_reflow` = `true`. The page with **Build without responsive** got `false`. The page macroponent had `disable_auto_reflow` = `false` in both cases. So the screen field stores the answer to the responsive question. Two more values go with it:

| Choice | `sys_ux_screen.disable_auto_reflow` | `sys_ux_macroponent.form_factors` | `layout.version` | `layout.queries` |
|---|---|---|---|---|
| Build responsive | `true` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` | `3.1.0` | one entry for `custom_ff_1` |
| Build without responsive | `false` | `{}` | `3.0.0` | no key |

The same test added one Heading to the responsive page. The element went into `layout.default.items` only. The list `layout.queries[0].layout.items` stayed `[]`. Chapter 4 shows the JSON.

**The screen flag does not reach the rows inside a window.** [TEST AD2027] At 390 px a page had `true` on the screen and `false` on the macroponent. The rows of the page stayed rows. In a Custom modal of the same page they became one column. `true` on `sys_ux_macroponent` too stopped that (chapter 7, section 7.6.8).

The documentation gives one repair that uses this table. When a page has lost its page definition, set `sys_ux_screen.macroponent` (Page Definition) to the right `sys_ux_macroponent` row. [DOC]

### `macroponent_config`

The field is a JSON map. Each key is a prop name of the page. Each value is the value or binding for that prop. [PDI]

The form that UI Builder writes today wraps every value in a typed object. [TEST]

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

These seven keys are the most common default. 11 Share screens have exactly these keys. [SHARE] Tests B1-07 and B1-11 saw the first Save of a page write these seven keys. [TEST] Every later Save also updates the `sys_ux_screen` row: its `sys_mod_count` rises with each Save.

| Key | Value type seen | Values seen | Source |
|---|---|---|---|
| `bare` | `JSON_LITERAL` | `true` | [TEST] |
| `headerLevel` | `JSON_LITERAL` | `"1"` | [TEST] |
| `headingOnlyVisibleToScreenReaders` | `JSON_LITERAL` | `false` | [TEST] |
| `interceptNotifications` | `JSON_LITERAL` | `false` | [TEST] |
| `propagateNotifications` | `JSON_LITERAL` | `false` | [TEST] |
| `scrollable` | `JSON_LITERAL` | `"y"`, `"none"` | [TEST] [SHARE] |
| `label` | `JSON_LITERAL` or `TRANSLATION_LITERAL` | `""` or `{"code":null,"comment":"","message":""}` | [TEST] [PDI] |
| `__hasChatOnPage`, `__hasUtilityPanel` | `JSON_LITERAL` | `true` | SOW "SRP Record" [PDI]. The builder writes `__hasUtilityPanel` when the author adds content to the Utility panel root (test B1-09) [TEST] |
| `selectedTabIndex`, `views` | `JSON_LITERAL` | `0`, `""` | [GH] |
| `sysId`, `table` | `CONTEXT_BINDING` | `{"address":["sysId"],"category":"props"}` | [SHARE] |
| any prop of a page on an extension point | `DATA_OUTPUT_BINDING` | `{"address":["record","sysId"]}` | [INST2] |

The keys `bare`, `scrollable`, `headerLevel`, `label`, `interceptNotifications`, `propagateNotifications` and `headingOnlyVisibleToScreenReaders` are props of the root of the page template. The other keys are props of the page itself. [GH]

A screen can pass a route parameter to a page prop with a binding: [SHARE]

```json
{ "sysId": {"type":"CONTEXT_BINDING","binding":{"address":["sysId"],"category":"props"}},
  "table": {"type":"CONTEXT_BINDING","binding":{"address":["table"],"category":"props"}} }
```

A screen of a page on an extension point can pass data of a controller to a page prop. [INST2] The first item of `address` is the `depKey` of the controller in `sys_ux_extension_point.controller_dependencies`. The rest is the path inside the output of that controller. These three keys come from the side panel proof of chapter 9, section 9.6.10. The vendor screens on the same extension point use the same form.

```json
{ "recordSysId": {"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","sysId"]}},
  "recordTable": {"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","table"]}},
  "userSysId": {"type":"DATA_OUTPUT_BINDING","binding":{"address":["record","form","fields","caller_id","value"]}} }
```

Here `record` is the Form controller of the SOW record page. `["record","form","fields","<field>","value"]` is the stored value of a field of the open record. The proof read `caller_id` and `opened_for`, which are on the forms of their tables. A field that is not on the form was not tried. [UNSURE] Without these keys the props of the page stay empty: the page then showed its labels with no values. [INST2]

Older screens store plain values with no type wrapper: [PDI] [GH]

```json
{"tinyId":"","label":"","bare":true,"scrollable":"y","headerLevel":"1","interceptNotifications":false,"propagateNotifications":false}
```

A third form uses the string shorthand: `{ "view" : "@context.props.detailsProps.view", "sysId" : "@context.pro...` (the sample is cut in the notes). [PDI]

One Share screen has an empty `macroponent_config`. [SHARE] All five screens of one exported workspace have an empty `macroponent_config` and an empty `event_mappings`. Two of them show pages that came from the List and the Standard record templates. [GH] So an empty value is a valid stored form.

### `event_mappings`

The field is a JSON array. Each entry maps one event that the page dispatches to a target in the parent. UI Builder left the field empty on a new, empty page. [TEST] A Save in UI Builder 30.1.12 then writes `[]` to the field (tests UIBT-04, UIBT-20 and UIBT-40). [TEST] A Table API insert or update stores the JSON again with sorted keys and an indent of four. The content stays the same. [TEST]

A count on 2026-11-27 found 1936 screens. 294 have an empty field. 542 hold only an empty array, `[]` or `[ ]`. 1100 hold at least one entry. 962 of these use the key `sourceEventApiName`. [PDI]

The documentation says that UI Builder creates these mappings "automatically on a page save". This happens when the author maps a component event to a handler of the user session, such as "Link to destination". [DOC]

A real entry from an exported app: [GH]

```json
[{"eventMappingId":"ckhffjjisfyaaaabboddhhhmwraaxeeaft",
  "isConfiguration":false,"offRowStorageId":null,
  "sourceEventApiName":"x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee",
  "sourceEventCorrelationId":null,
  "sourceEventDefinition":{"apiName":"x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee","id":null,"type":"UXEVENT"},
  "sourceEventSysId":null,
  "targets":[{"broker":null,"clientScript":null,"conditional":null,"declarativeAction":null,
     "event":{"apiName":"sn_canvas_core.NAV_ITEM_SELECTED",
              "payload":{"type":"MAP_CONTAINER","container":{
                 "route":{"type":"EVENT_PAYLOAD_BINDING","binding":{"address":["route"]}},
                 "fields":{...},"params":{...},"redirect":{...},"passiveNavigation":{...},
                 "title":{...},"multiInstField":{...},"targetRoute":{...},"external":{...}}},
              "sysId":"8b82bf18e5276c8e423b6e4e0889b463"},
     "operation":null,"targetId":"ckhffjjisfyaaaabbnddhhhmsoffggkjjsjj","type":"EVENT"}]}]
```

The `{...}` parts are cut in the notes. Each one is an `EVENT_PAYLOAD_BINDING` like the `route` key. [GH]

| Key | What it holds |
|---|---|
| `eventMappingId` | Generated id of the mapping |
| `sourceEventApiName` | API name of the event that the page dispatches |
| `sourceEventDefinition` | `{apiName, id, type:"UXEVENT"}` |
| `sourceEventSysId`, `sourceEventCorrelationId`, `offRowStorageId` | `null` in the samples |
| `isConfiguration` | `false` in the samples |
| `targets[]` | List of targets |
| `targets[].type` | `EVENT` or `CLIENT_SCRIPT` |
| `targets[].event` | `{apiName, payload, sysId}`; `sysId` points to `sys_ux_event` |
| `targets[].clientScript`, `broker`, `operation`, `declarativeAction`, `conditional` | `null` when not used |
| `targets[].targetId` | Generated id of the target |

The page dispatches its own relay event. The name is `<scope>.<EVENT>_RELAY_<page macroponent sys_id>`. The screen maps it to an event of the shell. [GH] [PDI]

| Relay event family | Shell event | `sys_ux_event` sys_id |
|---|---|---|
| `NAV_ITEM_SELECTED_RELAY_<mp>` | `sn_canvas_core.NAV_ITEM_SELECTED` | `8b82bf18e5276c8e423b6e4e0889b463` |
| `CONTENT_UPDATED_RELAY_<mp>` | `sn_canvas_core.CONTENT_UPDATED` | starts `75f3815f` |
| `MODAL_SELECTED_RELAY_<mp>` | `sn_canvas_core.MODAL_SELECTED` | starts `882eed40` |
| `CONTENT_ITEMS_SELECTED_RELAY_<mp>` | not recorded | |

Older rows lack the keys `isConfiguration`, `offRowStorageId`, `sourceEventDefinition`, `sourceEventCorrelationId` and `conditional`. [GH] Share files show one more target key, `clientTransformScriptUxValue`, on 23 of 88 targets. [SHARE] Chapter 6 describes events in full.

A screen does not always carry the mapping. One exported list page dispatches `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. Its screen has an empty `event_mappings`. The page maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED` in its own `internal_event_mappings`. [GH] The relay event is not needed in that case. Test UIBT-34 proved on a test page that a mapping in `internal_event_mappings` to `sn_canvas_core.NAV_ITEM_SELECTED` reaches the shell with an empty `sys_ux_screen.event_mappings`. [TEST] UIBT-34 The relay name there holds the sys_id of the platform List page, not the sys_id of the copy. [GH]

For a sub page under "Record page tabs", one speaker sets `macroponent_config` and `event_mappings` by hand. [VID 5QjZ4e9JHDY 6:21]

### `order`: which variant wins

![Settings of one variant: name, active, order, conditions and audiences](../images/08-variant-settings.jpg)

A variant has three gates: `active`, the audiences and the conditions. Among the variants that pass, `order` decides.

Every video source states the same direction: the lowest order is evaluated first.

- "The order evaluates from the lower number to the higher number." [VID 5ZcP2cQ7uQw 3:14]
- The most specific variant gets the lowest order; the most general gets the highest. [VID QjHOqdHRybk 38:45]
- Evaluation works like if and else-if. Order 0 is checked first. If the user matches the audience, that variant shows. [VID n5D6_2fdnP8 4:01]
- "The lower the order, the higher the priority." [VID QZaDPqlX6mw 38:19]
- Negative values work. Speakers use -10, -200 and -1000 to put a copy first. [VID UIpIx6n_uyg 41:29] [VID FQXrSCSOnLg 11:10] [VID foQ2zFjDTQI 19:51] Test UIBT-06 stored `order` = `-10` and the variant worked. [TEST]

Exported apps fit this rule. One app puts contributor variants at -31, -30, -20 and -10 before "Home default" at 0. Another puts conditioned variants at 80, 90 and 100 before "Record Default" at 1000. [GH]

The SOW Home collection also fits. The manager variant has order 50. The broad variants have 1000 and 2000. [PDI]

| `order` | `active` | Screen | Audiences |
|---|---|---|---|
| 50 | true | Service desk manager landing page SNC | Service desk managers |
| 100 | false | Service desk landing page SNC | 4 audiences |
| 200 | false | Tier2/3 specialist landing page SNC | 2 audiences |
| 1000 | true | Service desk landing page PAR SNC | 4 audiences |
| 2000 | true | Tier2/3 specialist landing page PAR SNC | 2 audiences |

One data set does not fit a simple reading. The SOW Record collection has an unconditioned variant at order 90. It has two conditioned variants after it, at 200 and 300. [PDI]

| `order` | Screen | `screen_condition` |
|---|---|---|
| 50 | Catalog Item Page SNC | `__script_data__.record.variantToLoad=CatalogItemPageSNC` |
| 90 | SRP Record | (none) |
| 200 | Draft Email Page SNC | `table=sys_email_draft` |
| 300 | Preview Email Page SNC | `table=sys_email` |

With "lowest first, first match wins", the email variants would never show. Either a condition outranks the order, or another part handles those tables. The data alone does not settle it. [PDI] Our import test settles it: a condition outranks the order. [TEST]

We checked two more tables for this collection. None of the four screens has a `sys_ux_screen_condition` row. None has a `sys_ux_applicability_m2m_screen` row. [PDI] So no scripted condition and no audience explains the order.

**The rule from our test.** We imported eight experiences on dev435256. Each had two screens on one screen collection and no audience. [TEST] Chapter 2, section 2.11.4, has the table of cases. The results are:

1. A screen whose `screen_condition` matches wins over a screen with no condition. It wins even at a higher `order`: order 100 beat order 0. [TEST]
2. Among screens whose conditions match, the lowest `order` wins. [TEST]
3. Among screens with no condition, the lowest `order` wins. [TEST]
4. A screen with no condition is the fallback when no condition matches. [TEST]
5. When every screen has a condition and none matches, the page title is "Not found". [TEST]
6. With equal order and no condition, the screen with the lower `sys_ux_screen.sys_id` was shown. Test UIBT-109 proved it: the lower sys_id won in 5 of 5 routes and for every user. The creation order, the name and the macroponent sys_id were varied. [TEST]

Test UIBT-06 repeated the case on UI Builder 30.1.12 with rows from the Table API. [TEST] A second `sys_ux_screen` had `screen_condition` = `table=incident` and `order` = `-10`. The default variant had `order` = `0` and no condition. The URL `/now/uibm-t05/record/incident/abc123` showed the second variant. The URL `/now/uibm-t05/record/problem/abc123` showed the default variant. The second variant needed one more `sys_ux_macroponent`, one more `sys_ux_screen` and one `sys_uib_screen_test_values` row. It needed no new route and no new screen collection. UI Builder listed the page as "UIBM T05 Record (2)". Only one user ran the test.

So "SRP Record" at order 90 is the fallback of that collection. The email variants win when the table matches. The test used the plain field `sys_ux_screen.screen_condition` only. It did not use audiences, `sys_ux_screen_condition` rows or inactive screens. Tests UIBT-109 and UIBT-115 covered these three. [TEST]

**The complete variant rule (tests UIBT-109 and UIBT-115).** [TEST] The tests used real logins of four test users and 20 routes. One rule fits all 60 results.

1. Drop screens with `sys_ux_screen.active` = false.
2. Drop screens whose audience the user is not in. A screen with no `sys_ux_applicability_m2m_screen` row fits everyone.
3. Take the lowest `sys_ux_screen.order`.
4. In a tie, take the lowest `sys_ux_screen.sys_id`.

- An audience gives no priority. An audience variant with `order` 10 loses to a default variant with `order` 0, also for a user in the audience.
- Note the contrast with `sys_ux_page_property` and `sys_ux_app_route`. There the row with the HIGHER sys_id wins (test UIBT-103, sections 3.8 and 3.15). For `sys_ux_screen` the LOWER sys_id wins.
- No fitting variant gives "Access Denied". No active screen gives "Page not found".
- A scripted `sys_ux_screen_condition` row on a top-level variant does nothing (section 3.13).
- The test did not mix in `sys_ux_screen.screen_condition`. For that field the rule of the list above holds: a matching condition ranks above `order`.

Chapter 15, section 15.6.8, has the result table.

The documentation names the inputs of the choice and not the rule. "Open URL path" in UI Builder "checks the audience, conditions, and condition order, and then opens the appropriate variant". [DOC]

Facts about `order` from the builder:

- The default variant of a new page gets order 0. [TEST] [VID 6g1_HkNGSUo 0:52]
- A duplicate keeps the order of the original. [VID NjvDtO5U8X0 5:48] [VID QZaDPqlX6mw 38:19]
- Two variants with the same order "can create a problem". [VID n5D6_2fdnP8 6:28] One Share collection has two unconditioned screens at order 0. [SHARE] In our tests of this case the screen with the lower `sys_ux_screen.sys_id` was shown, in every sample (test UIBT-109). [TEST]
- One exported app has two live variants of one page, both at order 0. Each has one audience with a different role. Only the audience tells them apart. [GH] The data does not show which variant a user with both roles gets. Test UIBT-109 built the case: that user gets the variant with the lower `sys_ux_screen.sys_id`. [TEST]
- In the same app, the first variant had order 10 before the author deleted it. The two audience variants got order 0 at create. [GH]
- A variant with no audience shows to every user who can open the experience. [VID RwE9df5xj-A 1:50]
- A forgotten duplicate with no audience and order 0 showed in place of the edited variant. The fix was a higher order or a delete. [VID BU79zq1-L6g 16:07]
- Speakers report order 100 on shipped SOW variants. They set a copy to 99 or 0. [VID TjUgm8Pu7F4 4:16] [VID 5p6KRg4zMdg 3:33]
- Sub pages can have variants too. [VID jFENqplU9bE 22:48]
- The first variant of a page has the name Default in the dialog. [DOC]
- The documentation says: "One developer should work on any one variant at a time." [DOC]
- The order of a shipped variant is read only in UI Builder. [VID Q2WfNusHfm4 4:25]

A safe pattern for a writer of records: give each audience or condition variant a low order. Give the catch-all variant the highest order. [VID 6g1_HkNGSUo 0:52] Give the catch-all variant no condition. Its order then does not matter against variants with a condition. [TEST] Give every screen of one collection a different order.

### Locked variants and the duplicate hook

Shipped variants are read only in UI Builder. Examples are "Record SNC" in SOW and the home variants of the Unified Navigation App. [VID FQXrSCSOnLg 1:49] [VID 5fvAfQ3E8dg 48:29] The usual way to change one is to duplicate it and give the copy a lower order. [VID 5FiBPnuB-Vc 18:14]

Table `sys_uib_hook` can attach a message to a screen. The one row on the instance has `context_table_name` `sys_ux_screen`, `hook_type` `NOW_MODAL#DUPLICATE_POPUP` and a payload that starts "Duplicated variants will not automatically receive upgra...". [PDI]

### `sys_ux_screen_attrs` (UX Screen Attributes)

The table holds advanced performance settings per screen. It had 0 rows on the instance before test UIBS-19. [PDI] The builder writes one row for a variant when a user changes the loading settings: editor menu > **Manage performance settings** > tab **Loading** > Apply > Save (test UIBS-19). [TEST] The row goes into the update set (`sys_update_xml` name `sys_ux_screen_attrs_<sys_id>`). With no row, the page uses progressive loading.

The value that the builder wrote for "Full page loading", threshold 7 seconds and lazy loading off:

```json
{"lazyLoading":{"enabled":false},"fullPageLoader":{"enabled":true,"timeout":7}}
```

**Defect.** The same write puts the text `org.mozilla.javascript.NativeArray@5edfb346` into `sys_ux_screen_attrs.required_translations`. This is the text form of a server-side array object, not a JSON array. [TEST] A generator must write `[]` there, or leave the field empty.

**Second defect.** An undo of the loading change, then a new Save, did not change the row (test UIBS-23). `sys_mod_count` stayed 0. So the row kept the undone values. [TEST]

| Field | Type | Reference | Mandatory | What it holds |
|---|---|---|---|---|
| `sys_ux_screen_attrs.screen` | reference | `sys_ux_screen` | yes | The screen |
| `sys_ux_screen_attrs.advanced_performance_settings` | json | | | Loading mode, page loader threshold in seconds, and lazy loading (test UIBS-19; shape above) [TEST] |
| `sys_ux_screen_attrs.required_translations` | json_translations | | | "JSON Array, holding the translations required by this screen". The builder wrote the text `org.mozilla.javascript.NativeArray@…` here (defect, test UIBS-19) [TEST] |

### An empty `macroponent` or an empty `screen_type` (tests UIBW-15 and UIBW-16)

The Table API accepts a `PATCH` that empties `sys_ux_screen.macroponent` or `sys_ux_screen.screen_type`. No rule stops it. [TEST] The table shows the result on UI Builder 30.1.12, as `admin`.

| Where | `macroponent` empty | `screen_type` empty |
|---|---|---|
| Runtime URL | Browser title "Not found". The shell renders. The content area shows "Page not found". | The same |
| Experience page of UI Builder | The page is still listed, with "(1)" variant | The page is listed with zero variants: "(0)". The experience is not blank. |
| Editor | The stage stays on "Loading...". The content tree is empty. The right panel says "Can't edit. There is an unknown issue." Nothing is written. | Not opened |

Repair: set the reference again with a `PATCH`. The next load of the runtime URL rendered the page at once, with no cache flush. A forum report says an empty `screen_type` gives a blank experience. [COMM] We did not see that on 30.1.12; the report may be out of date. Chapter 16, section 16.9.6, has the detail.

## 3.13 Screen conditions

A variant can carry three kinds of condition:

1. A plain condition in `sys_ux_screen.screen_condition`.
2. A scripted condition in a `sys_ux_screen_condition` row. It works only for a variant inside a viewport. On a top-level variant such a row does nothing: a script that returns false did not hide the variant (test UIBT-109). [TEST] The Table API refuses the row there. The global business rule "Disallow scripted conditions for screens" answers: "Scripted conditions are supported only for viewports and not for top level screen variants". An update set commit lets the row in, and the run time ignores it. [TEST]
3. A collection script in `sys_ux_screen_type_condition_script`, whose result the plain condition reads.

### The plain condition: `sys_ux_screen.screen_condition`

The value is a string in encoded-query style. An encoded query is the ServiceNow text form of a filter, such as `active=true^priority=1`. 68 of 1926 screens have a value. [PDI]

| Form | Example | Meaning | Source |
|---|---|---|---|
| Route field | `table=sys_email` | The required parameter `table` equals `sys_email` | [PDI] |
| Route field, custom table | `table=x_snc_911_operat_0_emergency` | Same, for a custom table | [GH] |
| Custom parameter | `type=report`, `type!=item` | A custom required parameter | [SHARE] [VID d12QpbiARCs 5:39] |
| Parent field | `parent.table=incident^parent.sysId!=-1` | A parameter of the parent page; two terms joined by `^` | [PDI] |
| Parent field, negative | `parent.table!=sn_cmdb_ws_group_query_metadata` | The parent is not this table | [PDI] |
| Script data | `__script_data__.record.variantToLoad=CatalogItemPageSNC` | A key that a collection script returns | [PDI] |

Rules that the sources state:

- A condition can use only the required parameters of the page. UI Builder shows the text "Conditions can only include required parameters". [VID Y8gfGxmj-zM 270:32] A page with no required parameter cannot have a condition. [VID d12QpbiARCs 3:06]
- The operator is a single `=`. The form `type==item` is wrong. [VID d12QpbiARCs 5:39]
- The value match is case sensitive. [VID d12QpbiARCs 12:13]
- The value `-1` in `sysId` means a new record. A condition can test for it. [VID 5ZcP2cQ7uQw 2:26] [PDI]
- A nested screen with no condition shows on every record page of the workspace. [VID 3V8yWfdAf48 7:30]
- Newer releases add a visual condition builder with a switch to the encoded query text. [VID WdDIT1QM7JM 13:44] The record model is the same string field.

The `parent.` prefix appears only on nested screens in our data. Examples are the Incident Overview tab and the Requester Information sidebar tab (`parent.table=interaction`). [PDI]

### `sys_ux_screen_condition` (UX Screen Condition)

One row holds a server-side script for one screen. The script decides whether the variant applies. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 31. Scopes: `sn_sow` 12, `sn_sow_collab` 3, `global` 2 and others. All 31 rows have `scripted_condition=true`. [PDI]

| Field | Label | Type | Reference | Default | What it holds | Example |
|---|---|---|---|---|---|---|
| `sys_ux_screen_condition.screen` | Screen | reference | `sys_ux_screen` | | The variant | `79e06382c3172010e6bfd8ce7640dd6c` (Business Findings - Incident) |
| `sys_ux_screen_condition.scripted_condition` | Scripted Condition | boolean | | `false` | The row uses the script | `true` |
| `sys_ux_screen_condition.script` | Script | script (8000) | | | Server script that returns true or false | see below |
| `sys_ux_screen_condition.conditions_params_mapping` | Parameter Mapping | json (8000) | | | Maps controller outputs to script inputs | see below |
| `sys_ux_screen_condition.is_result_memoizable` | Cache Result | boolean | | `true` | The platform may cache the result | `false` |
| `sys_ux_screen_condition.screen_condition` | Screen Condition | string (512) | | | Not seen with a value | empty on all 31 rows [PDI] |
| `sys_ux_screen_condition.active` | Active | boolean | | `true` | On or off | `false` |

Dictionary help texts: [PDI]

- `conditions_params_mapping`: "Define mappings from controller output to script input object for scripted conditions".
- `is_result_memoizable`: "Set to false if script needs to re-evaluate on screen loads or changes".

The script receives `inputProperties`. A simple script reads the route parameters from it. [PDI]

```js
return gs.getProperty("glide.ui.show_template_bar." + params.table, true) == "true";
```

With a parameter mapping, the mapped values arrive under `params.data`. [PDI]

```js
(function showPlaybookTab(params) {
    return new sn_sow.SOWDefaultRecordRouteUtil().hasPlaybook(params.data.table, params.data.sysId);
})(inputProperties);
```

The mapping of that row reads the outputs of a controller. A controller is a shared data resource of a page; Chapter 8 describes it. [PDI]

```json
{"type":"MAP_CONTAINER","container":{
  "table":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["sowrecordctrl","inputs","inputTable"]}},
  "sysId":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["sowrecordctrl","inputs","inputSysId"]}}}}
```

A short form also exists: `{"table": "@data.table"}`. [PDI]

An exported app holds a row of the same shape: `scripted_condition = true`, `is_result_memoizable = false`, `active = true`, and a script that ends with `})(inputProperties);`. [GH]

On the `sys_ux_screen` form, "UX Screen Conditions" is a related list, not a form section. [PDI] A video shows it with a tick box "Scripted conditions". The result is cached for a short time. [VID 5QjZ4e9JHDY 16:21] The field `is_result_memoizable` (Cache Result) has the default `true`, which fits that report. [PDI]

![The `sys_ux_screen_condition` form for the screen "Playbook SNC". Scripted Condition is ticked. The form shows the script and Parameter Mapping.](../images/req-ch03-03.jpg)

Two rows in `global` come from the package `com.snc.agent_workspace.declarative_actions`. Their scripts use `GlideTreePickerConfigEvaluator`. [PDI]

### `sys_ux_screen_type_condition_script` (UX Screen Collection Condition Script)

One row holds a server script for a whole screen collection. The script returns an object. The plain condition of each screen can read the keys of that object as `__script_data__.<namespace_key>.<key>`. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 3. Scopes: `sn_km_center` 2, `sn_sow_record` 1. [PDI]

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_screen_type_condition_script.name` | Name | translated_field | | yes | | Name | `Scripted routed conditions for SOW Record` |
| `sys_ux_screen_type_condition_script.description` | Description | translated_text | | | | Free text | `Scripted routed conditions for SOW Record page collection` |
| `sys_ux_screen_type_condition_script.screen_type` | Screen Collection | reference | `sys_ux_screen_type` | yes | | "The top level route associated to the script" | `10f4c1ca7300301045216238edf6a7c3` (Record) |
| `sys_ux_screen_type_condition_script.namespace_key` | Namespace Key | string | | yes | | "The namespace separation of the object keys" | `record` |
| `sys_ux_screen_type_condition_script.object_keys` | Object Keys | string | | yes | | "The keys used in the condition building" | `variantToLoad` |
| `sys_ux_screen_type_condition_script.script` | Script | script | | yes | template below | The server script | see below |
| `sys_ux_screen_type_condition_script.active` | Active | boolean | | | `true` | On or off | `true` |

The default value of `script` is this template: [PDI]

```js
/*
 *  @param {params} params are limited to the required parameters of the route
 */
(function scriptedRouteConditionFunction(params) {
    //route parameters available in the params object i.e: 'params.table' or 'params.sysId'
    //Your script below
})(inputProperties);
```

The SOW row calls a script include: [PDI]

```js
(function scriptedRouteConditionFunction(params) {
    return new sn_sow_record.SOWRecordTabUtil().getPageVariantForRecordTable(params);
})(inputProperties);
```

The chain for the SOW Record collection is:

1. The route `record` has the required parameters `table,sysId`.
2. The collection script runs with those parameters. It returns an object with the key `variantToLoad`.
3. The screen "Catalog Item Page SNC" has the condition `__script_data__.record.variantToLoad=CatalogItemPageSNC`.
4. The condition is true when the script returned that value. [PDI]

## 3.14 Audiences

An audience is a named set of roles. It can also hold user criteria. An audience gates variants, lists, action layouts and shared routes. [PDI] User criteria are the `user_criteria` records that the service catalog also uses.

### `sys_ux_applicability` (Audience)

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 66. The largest groups are `sn_sow_itsm_common` 8, `sn_cmdb_ws` 8, `sn_km_center` 5, `sn_sow` 5 and `global` 3. [PDI]
- Menu path: Now Experience Framework > Building blocks > Audiences. [VID n5D6_2fdnP8 2:23] [VID i6YusOVasao 21:07]

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_applicability.name` | Name | string (255) | | yes | | Name of the audience | `SOW Common Audience` |
| `sys_ux_applicability.api_name` | API Name | string (300), read only, calculated (`sys_dictionary.virtual` = `true`) | | | | `<scope>.<name>` | `sn_sow.SOW Common Audience` |
| `sys_ux_applicability.description` | Description | string (4000) | | | | Free text | `CMDB Workspace User` |
| `sys_ux_applicability.role_names` | Role names | user_roles (255) | | | | Comma list of role names | `admin,sn_sow_admin.sn_sow_admin` |
| `sys_ux_applicability.roles` | Roles | glide_list (1024) | `sys_user_role` | | | Comma list of role sys_ids | `2831a114c611228501d4ea6c309d626d,e09d16f2c0a8016501281264b989e1db` |
| `sys_ux_applicability.active` | Active | boolean | | | `true` | On or off | `true` |
| `sys_ux_applicability.sys_domain` | Domain | domain_id, read only | | | `global` | Domain | `global` |
| `sys_ux_applicability.sys_overrides` | Override | reference | `sys_ux_applicability` | | | Domain override | empty |

**`role_names` and `roles`.** The help text of `roles` says: "Recommend do not use. This field uses role sys IDs to determine access. If "Role names" field is populated, this field does not take effect." [PDI] A speaker reads the same text from the form. [VID BXSbZBA_5yo 41:17] A writer of records should fill `role_names`. Test UIBT-07 wrote an audience with `role_names` only, and the audience chose the variant (section 15.6.7). [TEST]

The Fluent function `Applicability({ roles: [...], roleNames: '...' })` writes both fields in a test fixture. [GH]

Not every export follows that advice. One exported app has two audiences that an author made on the audience form. Each has one role sys_id in `roles` and an empty `role_names`. [GH] [VID ws0r7SJjJvg 5:27] So `roles` alone is a stored form that occurs. Test UIBT-115 tested the fields. [TEST]

| Case | Result (test UIBT-115) |
|---|---|
| `roles` filled, `role_names` empty | Works. `roles` alone is enough. |
| Both filled, with different roles | `role_names` wins. `roles` is not read. |
| `role_names` in upper case | Works. Names match without regard to case. |
| A role name sent in `roles` through the Table API | The Table API stores the sys_id. Works. |
| No role in both fields | The audience fits everyone. |
| `sys_ux_applicability.active` = false | The audience STILL filters. The field does not switch it off. |

A raw role name in `roles`, as an update set can write it, is stored as written (test UIBT-201). [TEST] The values `itil` and `uibm_no_such_role,itil` stayed text after the commit, and `role_names` stayed empty. The preview showed no problem, also for a name that no role has. Whether the runtime matches such an audience for a user without `admin` is not tested: `admin` passes every audience. [UNSURE] A Fluent build was not tested here. [UNSURE]

**`api_name`.** The value is `<scope>.<name>`. It follows a rename. The same export shows it: the author changed `name`, and `api_name` changed with it. [GH] So `api_name` is not a stable key. Use the sys_id to link to an audience. On a Table API insert the instance filled `api_name` itself: `global.UIBM T07 Audience` (test UIBT-07). [TEST] `sys_ux_applicability.api_name` is a calculated field: `sys_dictionary.virtual` is `true`, and the calculation is `scope + "." + name` (test UIBT-226). [TEST] A read always shows `<scope>.<name>`. The stored column can be empty. After an update set commit and after a Fluent install it is empty: the query `api_name=<value>` finds no row, and `api_nameISEMPTY` finds the row. Only a Table API insert stored the value. Correction (prompt v1.3 test T10, 2026-11-30): this is for rows where nothing wrote `api_name`. A Fluent install of an audience whose source writes `api_name` stored the value exactly as written (`x_906694_uibm_w10.UIBM W10 Agents`). Prompt v1.2 test T10 saw the same. [TEST] The dictionary also says `unique` = `true`. Two rows with an empty stored column still showed one `api_name`. [TEST] `sys_ux_client_script_include.api_name` is a calculated field of the same kind (Chapter 6, section 6.7.2). Whether a page finds an audience by a computed name is not tested. [UNSURE]

An audience with no role can exist. The same export holds a deleted audience with an empty `roles` field. [GH]

Sample audiences from SOW: [PDI]

| Audience | `role_names` | User criteria |
|---|---|---|
| Service desk managers | `sn_sow_itsm_common.sn_service_desk_manager` | |
| Service desk agents | `sn_service_desk_agent` | |
| SOW Common Audience | `admin,sn_sow_admin.sn_sow_admin` | |
| SOW Service Desk Landing Page Audience | `itil` | inclusion "Service Desk Group Inclusion" |
| SOW Service Desk Landing Page Audience Granular | `sn_sow.sow_home` | the same inclusion |
| SOW Tier 2/3 landing page Audience | `itil` | |
| SOW Service desk Incident Overview | `itil,sn_incident_write` | exclusions "Service desk agent role" and "Service Desk Group Inclusion" |
| KC Contributor Audience | empty | decided by user criteria, says the description |

Other facts:

- A portal app ships an audience named "Public" for its login variant. [GH] One speaker made a `public` audience by hand, with the `public` role. [VID i6YusOVasao 21:07] The instance has an audience `global.Public`. [PDI]
- The same table gates theme rows and list rows. [VID BXSbZBA_5yo 40:27] [PDI]
- The page property `wbApplicabilityConfigId` holds the sys_id of an audience for the whole workspace. [GH]

### `sys_ux_applicability_m2m_screen` (Screen Applicability)

One row attaches one audience to one variant.

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 132. The largest groups are `sn_cmdb_ws` 33, `sn_async_dashboard` 11 and `sn_sow_itsm_common` 10. [PDI]

| Field | Label | Type | Reference | Default | What it holds | Example |
|---|---|---|---|---|---|---|
| `sys_ux_applicability_m2m_screen.screen` | Screen | reference | `sys_ux_screen` | | The variant | `1b01c99b73031010e12d1e3014f6a782` (Catalog item templates Default) |
| `sys_ux_applicability_m2m_screen.applicability` | Applicability | reference | `sys_ux_applicability` | | The audience | `eb58c1df73031010e12d1e3014f6a77f` |
| `sys_ux_applicability_m2m_screen.order` | Order | integer | | `0` | Order of the audience on the variant | `0`, `100`, `200`, `300` |
| `sys_ux_applicability_m2m_screen.active` | Active | boolean | | `true` | On or off | `true` |

One variant can have several rows. The inactive SOW variant "Service desk landing page SNC" has four audiences with the orders 100, 0, 200 and 300. The active PAR variant has the same four audiences, all at order 0. [PDI]

The documentation says that each audience on a variant has an **Order** and an **Active** switch. It says about Order: "The lower the number the higher the priority". [DOC] The audience row itself, `sys_ux_applicability`, has `active` and no `order`. This link table has both. [PDI] So `order` here is most likely that Order. The documentation does not name the field. Test UIBT-115 tested the effect: the field plays no part in the variant choice. [TEST] Two screens had link rows with `order` 10 and 5, and then 5 and 10. The lower screen sys_id won in both runs.

A row from an exported portal: `applicability` = "Public", `screen` = "Login Default", `order = 0`, `active = true`. [GH] UI Builder wrote the same defaults in an exported workspace: two rows, each with `order = 0` and `active = true`. [GH]

UI Builder wrote no row in this table for a variant with no audience. [TEST]

Test UIBT-07 wrote one row by Table API, with `order` = `0` and `active` = `true`. [TEST] The variant had `sys_ux_screen.order` = `-10`, and the default variant had `0`. A user with the role of the audience got the audience variant. A user outside the audience fell through to the default variant. `admin` got the audience variant without the role. So the lowest `sys_ux_screen.order` is tried first. Test UIBT-115 confirmed this for four users. [TEST] It adds three facts about the link row. [TEST]

- `sys_ux_applicability_m2m_screen.order` plays no part in the choice.
- Several link rows on one screen: the user needs one of the audiences.
- `sys_ux_applicability_m2m_screen.active` = false removes the restriction. The variant then fits everyone.

### `sys_ux_applicability_m2m_list` (List Applicability)

One row attaches an audience to a workspace list (`sys_ux_list`). Chapter 9 describes lists.

- Parent table: `sys_metadata`. Package: UX List Configurations. Rows: 102. [PDI]

| Field | Label | Type | Reference | Default | Example |
|---|---|---|---|---|---|
| `sys_ux_applicability_m2m_list.list` | List | reference | `sys_ux_list` | | `d8b6bcf8b7f0301094bb21208e11a9e1` (Services) |
| `sys_ux_applicability_m2m_list.applicability` | Applicability | reference | `sys_ux_applicability` | | `3982f5f08f462010960c53ac37bdee33` (CMDB User) |
| `sys_ux_applicability_m2m_list.order` | Order [DO NOT USE] | integer | | `0` | `0` |
| `sys_ux_applicability_m2m_list.active` | Active | boolean | | `true` | `true` |

The label of `order` is "Order [DO NOT USE]". [PDI]

A list with no row in this table is hidden from users without the role `admin` (test UIBT-115). [TEST] A user with `itil` saw only the list whose audience holds `itil`. Two lists with no link row did not show. `admin` sees a list with no link row (test UIBT-51). So write one row for every list. Chapter 9, section 9.5.6, has the detail.

### `sys_ux_applicability_m2m_layout` (Layout Applicability)

One row attaches an audience to a form action layout (`sys_ux_form_action_layout`). The table has 0 rows on the instance. Package: UX Actions. [PDI]

| Field | Type | Reference | Default |
|---|---|---|---|
| `sys_ux_applicability_m2m_layout.action_layout` | reference | `sys_ux_form_action_layout` | |
| `sys_ux_applicability_m2m_layout.applicability` | reference | `sys_ux_applicability` | |
| `sys_ux_applicability_m2m_layout.order` | integer | | `0` |
| `sys_ux_applicability_m2m_layout.active` | boolean | | `true` |

### `sys_ux_criteria_m2m_inclusion` and `sys_ux_criteria_m2m_exclusion`

These tables attach user criteria to an audience. Package: UX Framework User Criteria. [PDI]

| Table | Rows | Field | Label | Reference | Example |
|---|---|---|---|---|---|
| `sys_ux_criteria_m2m_inclusion` | 3 | `applicability` | Audience | `sys_ux_applicability` | `f8d78039c7003010202818b1c7c260ef` (SOW Service Desk Landing Page Audience) |
| | | `user_criteria` | Can Read | `user_criteria` | `14a02db5c7c13010d7e818b1c7c2601c` (Service Desk Group Inclusion) |
| | | `active` | Active | | `true` |
| `sys_ux_criteria_m2m_exclusion` | 2 | `applicability` | Audience | `sys_ux_applicability` | `a009146deb06c2108493f07fbad0cde7` (SOW Service desk Incident Overview) |
| | | `user_criteria` | Cannot Read | `user_criteria` | `14a02db5c7c13010d7e818b1c7c2601c` |
| | | `active` | Active | | `true` |

The related lists for user criteria show on the audience form only when a system property is on. [VID ws0r7SJjJvg 5:27] [VID Ps2r2KlCA-U 3:26] The property is `glide.ux.user_criteria_enabled`. It must be `true`. [DOC] Its value on the instance is `false`. [PDI] One speaker adds a second rule: the lists show only when the audience has no role. [VID ws0r7SJjJvg 5:27]

![The Audience form of "SOW Service Desk Landing Page Audience". Role names is `itil`. An info message names the property `glide.ux.user_criteria_enabled`.](../images/req-ch03-04.jpg)

With the property on, an audience can target by Role, Group, User, Company, Department, Location or Script. [DOC] One speaker says that the audience picker inside UI Builder does not show in that case. [VID VEwmfs3HHwI 42:20] Chapter 15 covers the security side.

## 3.15 `sys_ux_page_property` (UX Page Property)

### Purpose

One row is one named setting of one experience. The app shell and the pages read these settings at run time. [PDI] A speaker compares them to system properties. [VID rYC-uvFaa_8 35:37]

A binding with `"category":"app"` reads a page property by name. The string form is `@context.app.<name>`. [PDI] [GH] UI Builder offers all page property values in its data binding picker. [VID 1Hcr4odti6A 21:31]

The shell reads the chrome properties through a data resource. Its output is `uxPropertiesAndAuthRoutes.<property name>`. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 426. The largest groups are `global` 47, `sn_sow` 31, `sn_vsc` 21, `sn_ui_builder` 20 and `sn_cmdb_ws` 20. [PDI]

### Fields

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_page_property.page` | Page | reference | `sys_ux_page_registry` | yes | | The experience | `2ae1f47183f01310d6401665eeaad345` [TEST] |
| `sys_ux_page_property.name` | Name | string (100) | | | | Property name | `chrome_header` [TEST] |
| `sys_ux_page_property.type` | Type | string (40) | | | `string` | Value type | `json` [TEST] |
| `sys_ux_page_property.value` | Value | string (8000) | | | | The value as text | JSON text [TEST] |
| `sys_ux_page_property.route` | Route | reference | `sys_ux_app_route` | | | Limits the value to one route | set on 8 of 426 rows [PDI] |
| `sys_ux_page_property.order` | Order | integer | | | `1000` | "Determines evaluation order. Lower values are processed first". It breaks no tie between two rows of one name: see "Two rows with one name" below. [TEST] | `1000` [TEST] |
| `sys_ux_page_property.unique_name` | Unique name | string (255) | | | | Generated key | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header` [TEST] |
| `sys_ux_page_property.suffix` | Suffix | string (100) | | | | Often the same text as `name` | `chrome_toolbar`; empty in our UI Builder test [PDI] [TEST] |
| `sys_ux_page_property.description` | Description | translated_text (512) | | | | Free text | `Show/Hide search component in workspace header` [PDI] |
| `sys_ux_page_property.choices` | Choices | string (512) | | | | "Choices if type is choice list" | `tab` [PDI] |
| `sys_ux_page_property.required_translations` | Required Translations | json_translations (8000), read only | | | | Translations that the value needs | `[ ]` [TEST] |
| `sys_ux_page_property.sys_domain` | Domain | domain_id | | | `global` | Domain | `global` [TEST] |
| `sys_ux_page_property.sys_domain_path` | Domain Path | domain_path | | | `global` | Domain path | `global` [TEST]; `/` on some Share rows [SHARE] |

### `type`

| Value | Label | Rows seen with it |
|---|---|---|
| `string` | string | `actionConfigId`, `listConfigId`, `view` |
| `boolean` | true \| false | `hideListOnLandingPage`, `isATF` |
| `integer` | integer | `uxr_session_ping` |
| `choicelist` | choice list | `ws_navigation_mode` |
| `json` | json | all `chrome_*` properties, `featureRoutes` |
| `short_string` | short string (40 characters or less) | none recorded |

The choice list is from the instance. [PDI]

The type matters, but the rule is per property name. `chrome_toolbar` must have the type `json`. UI Builder 30.1.12 writes it with `json`, and the side navigation showed at once (test B1-16). [TEST] Two older videos show UI Builder writing `chrome_toolbar` with type `string`, and no side navigation until the type was `json`. [VID z27BOcWKqQM 6:31] [VID k8ORDYeI7fQ 11:39] `alert_auto_dismiss_config` is the opposite case. The builder itself writes it with the type `string` and a JSON text as value. [TEST] Not every row is consistent: `view_full_screen` has type `string` on some experiences and `boolean` on one, with the value `true` in both cases. [PDI]

The field `choices` has two choice rows in `sys_choice`: `breadcrumb` = Single Page and `tab` = Session Tabs. The property `ws_navigation_mode` of the legacy Agent Workspace uses them: type `choicelist`, `choices` `tab`, `value` `tab`. [PDI]

### `unique_name`

The value is a generated key. Several forms occur.

| Case | `unique_name` | Source |
|---|---|---|
| Scoped app, UI Builder, our test | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header` | [TEST] |
| Global, UI Builder, our test | `global.aea27cf183f01310d6401665eeaad3a8.root.global.chrome_header` | [TEST] |
| Scoped, 2023 file | `x_104095_dashboa_0.28cf74962f8121101dc093acf699b623.root.chrome_header` | [SHARE] |
| Named app in global scope, 2024 file | `290619ac8348d21065c89470ceaad30b.30a1bdf88300561065c89470ceaad368.root.global.chrome_footer` | [SHARE] |
| Route-level row | `sn_itam_workspace.e8e2fc35530130106b86ddeeff7b126f.route.actionConfigId.d29f0e39530130108125ddeeff7b122d` | [PDI] |
| Legacy Agent Workspace | `com.agent_workspace.ws_active_search` | [PDI] |
| Written by Fluent `Workspace()` in our test | empty | [PDI] |

The patterns are:

```text
experience level: <scope string or app sys_id>.<sys_ux_page_registry sys_id>.root[.global].<name>
route level:      <scope string>.<sys_ux_page_registry sys_id>.route.<name>.<sys_ux_app_route sys_id>
```

The `.global` part is in newer rows and not in older ones. [SHARE] It is the `sys_domain` value of the row. [PDI] The first part is `sys_scope.source`. [PDI] Chapter 18, section 18.7.5, gives the business rule. For a named app in global scope, the first part was the `sys_app` sys_id in one Share file. [SHARE]

A business rule named "UxPage Property Unique Name" fills the field. The rule did not run when we installed the Fluent test apps. All 8 page properties of each app have an empty `unique_name`. The workspaces still open. [TEST] The rule did not act on an update set commit either. Two imported rows kept an empty `unique_name`. The page rendered, and UI Builder opened the experience and added no rows. [TEST] The rule does run on a Table API insert. Test UIBT-50 got the value `global.<sys_ux_page_registry sys_id>.root.global.<name>`. [TEST]

Test UIBT-103 adds three facts. [TEST]

- Rows with an empty `unique_name` take full effect. The page showed the header menu, the search box and the footer of such rows.
- UI Builder finds the rows by `page` and `name`, not by `unique_name`. It used the rows with the empty value and added no second row.
- `unique_name` is not unique. The business rule gave the same value to two rows with one `name` on one experience. The instance accepted both rows.

Not tested: a route-level property with an empty `unique_name`, and a later Save of the settings page. [UNSURE]

### Two rows with one name

**`order` breaks no tie.** Test UIBT-103 wrote two `chrome_header` rows on one experience, in 9 cases. [TEST] The cases changed the `order`, the scope and the creation time of the rows. In all 9 cases the row with the higher sys_id won.

| Case | Winner |
|---|---|
| `order` 100 against `order` 2000 | The row with the higher sys_id |
| The row with the lower sys_id patched to `order` 3000 | Still the row with the higher sys_id |
| Lower sys_id with `order` 2000, higher sys_id with `order` 100 | The row with the higher sys_id |
| A Global row against a row in scope `x_906694_tt10`, same `order` | The row with the higher sys_id, Global or scoped |
| First-made row against second-made row | The row with the higher sys_id |

[TEST] So the help text of `order` ("Lower values are processed first") does not decide the winner. The scope does not decide it. The likely cause is a read in sys_id order, where the last row replaces the earlier one. The test does not show the cause. [UNSURE]

The rule for a writer is simple. Never write two page property rows with one `name` on one experience. If two exist, the row with the higher sys_id is live. The same holds for two routes with one `route_type` (section 3.8). [TEST]

### Rows that UI Builder adds by itself

An experience with no page property row runs and opens in UI Builder (test UIBT-103). [TEST] The first visit in UI Builder then wrote two rows: `chrome_header` and `chrome_footer`. They have the default values, `order` = `1000` and a filled `unique_name`. [TEST] The builder did not add rows when rows with an empty `unique_name` were there. [TEST]

### `suffix`

Some rows hold the property name again in `suffix`. Examples: `chrome_toolbar` on SOW, `chrome_header` on one workspace, `app_config` on one console. [PDI] Several speakers fill "suffix" with the same text as the name when they make a row by hand. [VID vAF0j2it14U 5:41] [VID YKHqQ7Rm-Wo 6:01] UI Builder left `suffix` empty in our test. [TEST] The Fluent `Workspace()` function sets `suffix` to the same text as `name`. [SDK] [PDI] What the platform does with the field is not known. [UNSURE]

One exported app shows both cases side by side. Its four rows from UI Builder have an empty `suffix`. Its two rows from the classic form have `suffix` = `name`. [GH] All six rows have the same `unique_name` pattern. So `suffix` did not change `unique_name` there. [GH]

### `required_translations`

The platform fills this field on insert. It reads every object of the form `{"translatable": true, "message": "..."}` inside a JSON value. [GH] [TEST] A `chrome_tab` row with the labels "Order Food" and "Add New Dish" got this value: [GH]

```json
[ {"message":"Add New Dish","comment":""}, {"message":"Order Food","comment":""} ]
```

The entries are in alphabetical order, not in the order of the JSON. The author made that row on the classic form, so the fill does not depend on UI Builder. [GH] An update set commit does not fill the field (test UIBT-104). [TEST] With the element left out, the field is empty after the commit. With `[ ]` written, it stays `[ ]` (test UIBT-103). [TEST] The page still rendered for an English user. A writer of update sets must write the full list.

Test UIBT-10 confirmed the fill for a Table API insert. [TEST] We sent a `chrome_header` row with `required_translations` = `[ ]`. The value had three labels. The stored field then held the three messages in alphabetical order. Each entry also has the key `code`:

```json
[{"message":"Logout","code":"","comment":""},
 {"message":"UIBM T10 Home","code":"","comment":""},
 {"message":"UIBM T10 Menu","code":"","comment":""}]
```

### Route-level properties

A row with `route` set applies to one route only. The instance has 8 such rows. [PDI]

| Experience (`path`) | Route (`route_type`) | `name` | `type` | `value` |
|---|---|---|---|---|
| `assetworkspace` | `record` | `actionConfigId` | string | `e612fdb0732130102d1d2f163cf6a782` |
| `assetworkspace` | `operations` | `listConfigId` | string | `d3f7cc71535230105a50ddeeff7b1275` |
| `platform-analytics-workspace` | `filter-library` | `listConfigId` | string | `f1ec283cc3212110997a985cb140dd2d` |
| `nav/ui` | `search` | `globalSearchDataConfigId` | string | `c861cea2c7022010099a308dc7c26041` |
| `nav/ui` | `search` | `global_search_configurations` | json | `{"globalSearchViewConfigId": "0f8b85d0c7922010099a308dc7c2606a", "globalSearchRoute": "search"}` |
| `aisearch` | `main` | `globalSearchDataConfigId` | string | `c861cea2c7022010099a308dc7c26041` |
| `aisearch` | `main` | `global_search_configurations` | json | same shape |
| `search` | `unified-developer-search-page` | `global_search_configurations` | json | same shape |

An exported portal has a route-level `chrome_header` with the value `{"privatePage":{"searchEnabled":false}}`. [GH] It turns off the header search on one page. A speaker gives the same use: the landing page has its own search, so the header search is off there. [VID 3KDrbJK25FA 34:23] The route-level value holds only the keys that differ.

### What UI Builder writes, and when

- Create experience writes no page property. [TEST]
- The first open of the experience in UI Builder writes two rows: `chrome_header` and `chrome_footer`, both of type `json`. [TEST]
- Opening an existing experience also writes these rows when the experience lacks them. The rows go to the application that the picker shows at that time. A visit with the scoped test app selected wrote a `chrome_footer` row in scope `x_906694_tt10` on the SOW registry. [TEST]

So a visit to UI Builder can write records. A writer of update sets should ship both rows, so that the builder does not add them later in another scope. Our import test confirms this. The imported sets held both rows, and UI Builder wrote nothing when it opened them. [TEST] The UIBT tests on UI Builder 30.1.12 agree. We opened more than 35 generated pages, and UI Builder wrote no row. [TEST] This includes the three shells with no workspace frame.

The values of `chrome_header` and `chrome_footer` act on portal shells only. Test UIBT-10 wrote the same changed values on two experiences. On Portal App Shell (Deprecated) the search box, the user menu and the footer showed. Under Workspace App Shell nothing was visible. [TEST]

Test B1-16 followed every Save of the Experience settings page in UI Builder 30.1.12. [TEST] The page has one **Save** button. Nothing is written before Save.

| Save | Rows written |
|---|---|
| First settings Save (any change) | Three new `sys_ux_page_property` rows: `alert_auto_dismiss_config` (`type` = `string`, JSON text), `auto_expand_now_alert_message` (`type` = `boolean`, value `false`) and `globalSearchDataConfigId` (`type` = `string`, the text `null`). `chrome_header` gets `privatePage.notificationsEnabled` = `false` and loses `publicPage.menuEnabled`. `chrome_footer` loses `enable_footer_bar` and `enable_footer_topbar`. One `m2m_app_config_theme` row with an empty `theme` and `order` = 0. |
| Save that adds the first side navigation item | New row `chrome_toolbar`, `type` = `json` (JSON shape below). |
| Tick **Turn on notifications** | `chrome_header.privatePage.notificationsEnabled` = `true`. No other property row. |
| Tick **Show global search** | `chrome_header.privatePage.searchEnabled` = `true`. `globalSearchDataConfigId` = the sys_id of the chosen `sys_search_context_config` row. The `type` stays `string`. |
| Every settings Save, when the `m2m_app_config_theme` row has an empty `theme` | The builder deletes the `m2m_app_config_theme` row of the experience. It then inserts a new row with an empty `theme`. |
| Every settings Save, when the `m2m_app_config_theme` row holds a theme | The builder does not touch the row (test UIBT-F1). |

**Correction (test UIBT-F1): a settings Save does not remove a theme.** The delete and the new insert happen only for a row with an empty `theme`. In test B1-16 the row had no theme. Four Saves gave four inserts and three deletes of `m2m_app_config_theme`. This also happened for a Save that changed one alert option. Test UIBT-F1 then put a theme on the row of the experience "UIBM TW10" and saved the settings twice. [TEST] The row kept its sys_id and its `theme`. Its `sys_mod_count` stayed 0. `sys_update_xml` has no DELETE for it. So a theme that this link row gives to the experience is safe. The limits of the test: one experience, the Workspace App Shell, two Saves. The field that links the row to the experience is `m2m_app_config_theme.ux_app_configuration`. Section 11.13 describes the theme link.

The tick **Show global search** shows a field **Search source**. Its default is "Service Portal Default Search Application", sys_id `00731b9d5b231010d9a5ce1a8581c7dd`. The settings Save wrote no `chrome_notification_uiRoute` row and no `global_search_configurations` row. [TEST]

One exported app shows the same pattern on another instance. In that app, the author added two side navigation items. Five rows carry the same second as that save. [GH] [VID pZD_ClasOGc 1:31]

| Row | Change at that second |
|---|---|
| `sys_ux_page_property` `chrome_toolbar` | created, type `json` |
| `sys_ux_page_property` `globalSearchDataConfigId` | created, type `string`, value is the four-letter text `null` |
| `m2m_app_config_theme` | created, with an empty `theme` |
| `sys_ux_page_property` `chrome_header` | updated; `sys_mod_count` went from 0 to 1 |
| `sys_ux_page_property` `chrome_footer` | updated; `sys_mod_count` went from 0 to 1 |

In the export, only the shared time links the save and the five rows. Test B1-16 now confirms the link. [TEST] In the test, `chrome_toolbar` came with the Save that added the first item, which was the second Save. Two facts are safe. A `globalSearchDataConfigId` row can hold the text `null` and no sys_id. A `m2m_app_config_theme` row can exist with no theme. [GH]

### Catalogue of property names

Counts are across all 426 rows of the instance. [PDI]

| `name` | Count | `type` | What the value is |
|---|---|---|---|
| `chrome_header` | 113 | json | Header configuration; see below |
| `chrome_footer` | 105 | json | Footer configuration; see below |
| `globalSearchDataConfigId` | 24 | string | sys_id of a `sys_search_context_config` row |
| `chrome_toolbar` | 21 | json | Side navigation buttons; see below |
| `ace_application_id` | 21 | string | "ACE Record id for this Experience" |
| `chrome_tab` | 14 | json | Tab configuration; see below |
| `actionConfigId` | 12 | string | sys_id of a `sys_ux_action_config` row |
| `view_full_screen` | 10 | string or boolean | "Full screen toggle for this Experience"; `true` |
| `featureRoutes` | 9 | json | Maps a feature to a route; see below |
| `chrome_main` | 9 | json | Main area configuration; see below |
| `chrome_preferences` | 8 | json | Array of user preference names |
| `view` | 7 | string | Name of a form and list view (`sys_ui_view.name`) |
| `studio_shell_header` | 6 | json | Header of a studio shell; see below |
| `viewRuleConfigId` | 6 | string | sys_id of a `sys_ux_view_rules_configuration` row |
| `listConfigId` | 6 | string | sys_id of a `sys_ux_list_menu_config` row |
| `use_legacy_module_item` | 5 | boolean | "Set 'tab' component to use top navigation instead of the 'button' component" |
| `global_search_configurations` | 5 | json | `{"globalSearchViewConfigId": "...", "globalSearchRoute": "search"}` |
| `routeConfigId` | 4 | string | sys_id of a `sys_ux_dynamic_route_config` row |
| `headerConfigId` | 3 | string | sys_id of a `sys_ux_header_config` row |
| `highlightedValueConfigId` | 3 | string | sys_id of a `sys_ux_highlighted_value_config` row |
| `alert_auto_dismiss_config` | 3 | string | JSON text; see below |
| `auto_expand_now_alert_message` | 3 | boolean | `true` |
| `side_nav_page_reload` | 2 | boolean | `false` |
| `ribbonConfigId` | 2 | string | sys_id of a `sys_ux_ribbon_config` row |
| `routeParentTables` | 2 | string | `task,kb_knowledge` |

Names that occur once on the instance: `app_config`, `ws_active_search`, `enableMenu`, `isATF`, `ws_active_notification`, `ws_active_user_pref`, `ws_navigation_mode`, `uxr_session_ping`, `logo_url`, `workflow_studio`, and the SOW-only names in the next table. [PDI]

Names seen only in exported apps: `ribbonLocation` (`sidebar`, "Location to display the ribbon"), `chrome_menu`, `chrome_menu_actions` and `enable_login_modal` (`{"enabled":false}`). The last three are portal properties. [GH]

The name `wbApplicabilityConfigId` is in exported apps and in the rows of the Fluent `Workspace()` function. [GH] [SDK] The section on pointers below describes its value.

The documentation adds one rule for `featureRoutes`: a link to a record from a notification needs this page property. [DOC]

No source gives a full official list. A speaker says: no full list is documented; copy from shipped workspaces. [VID rYC-uvFaa_8 35:37] You can also create your own property and bind to it. [VID rYC-uvFaa_8 35:37]

### The 32 properties of Service Operations Workspace

All rows are in scope `sn_sow`, except `hasRecommendationActionsEnabled` in `sn_sow_record`. No row has `route` set. [PDI]

| `name` | `type` | `value` |
|---|---|---|
| `actionConfigId` | string | `f03cde97534130108b91ddeeff7b12f5` (`sys_ux_action_config` "SOW Actions") |
| `activityStreamProps` | json | `{"tags":[{"color":"","icon":"","label":"","tables":[]}]}` |
| `alert_auto_dismiss_config` | string | JSON text; see below |
| `announcementsConfig` | json | Per table: `transforms` with `query` and `propValues` |
| `auto_expand_now_alert_message` | boolean | `true` |
| `chrome_header` | json | see below |
| `chrome_main` | json | `{"maxCachedPageCount":5,"maxActivePageCount":3,"timeLeftWarning":15}` |
| `chrome_notification_uiRoute` | string | `cb1af195872023002941b53046cb0b4e` (`ui_notification_route` "Agent Workspace") |
| `chrome_preferences` | json | Array of 18 user preference names |
| `chrome_tab` | json | see below |
| `chrome_toolbar` | json | see below |
| `customRedirectionTables` | string | `on_call_escalation,cmn_rota` |
| `enableExpandableActivityStreamTiles` | boolean | `false` |
| `featureRoutes` | json | see below |
| `fuzzyCount` | json | `{"default":-1}` |
| `globalSearchDataConfigId` | string | `f1633693c3733010965e070e9140dd13` (`sys_search_context_config` "Service Operations Workspace Search Config") |
| `global_search_configurations` | json | `{"globalSearchViewConfigId":"e3147e93c3733010965e070e9140dd2e","globalSearchRoute":"search"}` |
| `hasFormPrefetchEnabled` | boolean | `true` |
| `hasRecommendationActionsEnabled` | boolean | `false` |
| `headerConfigId` | string | `62167e1c535130108e4dddeeff7b12d6` (`sys_ux_header_config` "SOW Header Config") |
| `hideContextualSidebar` | json | `[{"table":"sys_user_group","tab":"id=cllanqdxq01av3b7srbf5i3t3^route=team-schedule"}]` |
| `hideListOnLandingPage` | boolean | `true` |
| `highlightedValueConfigId` | string | `8db6365c535130108e4dddeeff7b1296` (`sys_ux_highlighted_value_config` "SOW Highlighted Value Config") |
| `listConfigId` | string | `48c6565ec3013010965e070e9140dd39` (`sys_ux_list_menu_config` "Default - SOW") |
| `oneExtendConfig` | string | `sow` |
| `ref_search_on_click` | boolean | `false` |
| `ribbonConfigId` | string | `36177a5c535130108e4dddeeff7b1296` (`sys_ux_ribbon_config` "SOW Ribbon Config") |
| `routeConfigId` | string | `fd55321c535130108e4dddeeff7b1220` (`sys_ux_dynamic_route_config` "SOW Route Config") |
| `routeParentTables` | string | `task,kb_knowledge` |
| `tier1DefaultDashboard` | string | `f671f450477bca5096bc6095d36d43d7` (`par_dashboard` "Overview") |
| `view` | string | `sow` |
| `viewRuleConfigId` | string | `31b5b61c535130108e4dddeeff7b12bf` (`sys_ux_view_rules_configuration` "SOW View Rules Config") |

We resolved each sys_id on the instance by a read of the target table. [PDI]

### The `*ConfigId` properties and other pointers

| `name` | Target table | Covered in |
|---|---|---|
| `actionConfigId` | `sys_ux_action_config` (UX Actions Configuration) | Chapter 10 |
| `listConfigId` | `sys_ux_list_menu_config` (UX List Menu Configuration) | Chapter 9 |
| `ribbonConfigId` | `sys_ux_ribbon_config` (UX Ribbon Configuration) | Chapter 9 |
| `headerConfigId` | `sys_ux_header_config` (UX Header Configuration) | Chapter 9 |
| `highlightedValueConfigId` | `sys_ux_highlighted_value_config` (UX Highlighted Value Configuration) | Chapter 9 |
| `viewRuleConfigId` | `sys_ux_view_rules_configuration` (UX View Rules Configuration) | Chapter 10 |
| `routeConfigId` | `sys_ux_dynamic_route_config` (Route Configuration) | Section 3.17 |
| `globalSearchDataConfigId` | `sys_search_context_config` | Chapter 9 |
| `global_search_configurations.globalSearchViewConfigId` | `sys_aw_global_search_config` | Chapter 9 |
| `chrome_notification_uiRoute` | `ui_notification_route` | Chapter 9 |
| `wbApplicabilityConfigId` | `sys_ux_applicability` [GH] or `sys_ux_app_config` [SDK]; see below | Section 3.14 |
| `tier1DefaultDashboard` | `par_dashboard` | Chapter 9 |
| `view` | not a sys_id: a `sys_ui_view.name` | Chapter 9 |

All targets come from reads on the instance, except `wbApplicabilityConfigId`. [PDI]

Two exported workspaces hold the same `actionConfigId` value, `df28e3db0f1210107d20409dc4767ee0`, and the same `routeConfigId` value, `76a302f10b131010a8b1c96237673a61`. So these two point to platform default records. [GH]

The sources differ on the target of `wbApplicabilityConfigId`.

- One exported app holds the value `085d3fa3830f42107d786970ceaad318`. Its description says "sys_ux_applicability sys_id for Workspace audience". [GH]
- The Fluent `Workspace()` function writes `view = workspace-<app_config sys_id>` and `wbApplicabilityConfigId = <app_config sys_id>`. [SDK] [GH]
- Our two Fluent test apps confirm the second form. The value of each row equals the sys_id of the `sys_ux_app_config` row of the same workspace: `3e2b5a674b144faa9aa19c4637a94021` and `46c8e2e59a9f42fbb676a9639260b321`. No `sys_ux_applicability` row has either sys_id. [PDI] [TEST]

So the Fluent SDK stores an app configuration sys_id under a name that points to an audience. What the platform does with the value is not known. [UNSURE]

### JSON shape: `chrome_header`

The minimal value that UI Builder writes: [TEST]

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

Exported apps made in the builder hold the same value. [SHARE] [GH]

The value changes a little after a save of Experience settings. One exported app holds this form after one update: [GH]

```json
{ "privatePage": { "userPrefsEnabled": false, "searchEnabled": false, "currentScreenLinkConfiguration": {},
                   "globalTools": { "collapsingMenuId": 0, "primaryItems": [], "secondaryItems": [] },
                   "notificationsEnabled": false },
  "publicPage": { "searchEnabled": false, "logoRoute": {}, "actionButtons": [] } }
```

The save added `notificationsEnabled` and dropped `publicPage.menuEnabled`. [GH]

The full value of a workspace has more keys. The SOW value, shortened: [PDI]

```json
{"privatePage": {
   "notificationsEnabled": true,
   "searchEnabled": true,
   "userPrefsEnabled": true,
   "currentScreenLinkConfiguration": {"_roles": ["workspace_admin"], "enabled": true, "position": 150},
   "globalTools": {
     "collapsingMenuId": 0,
     "primaryItems": [
       {"label": {"translatable": true, "message": "UserMenu"}, "icon": "user", "type": "menu", "primaryDisplay": "icon",
        "value": {"children": [
          {"_roles": ["ui_builder_admin"], "label": "Configure workspace", "type": "navigation", "position": 100, "primaryDisplay": "none",
           "value": {"type": "external", "opensWindow": "true",
                     "value": {"href": "/nav_to.do?uri=/sys_ux_app_config.do?sys_id=4d69d0ed73c4301045216238edf6a7ea"}}},
          {"label": "Settings", "type": "menu", "position": 50, "value": {"children": [
             {"label": "Show ribbon", "type": "toggle",
              "value": {"_meta": {"_type": "userPreferences", "_path": "userPrefName",
                                  "_value": {"userPrefName": "workspace.showRibbon"},
                                  "_default": {"userPrefName": "true"}}}}
          ]}},
          {"label": "Logout", "type": "navigation", "position": 200,
           "value": {"type": "external", "value": {"href": "/logout.do"}}}
        ]}}
     ],
     "secondaryItems": []}},
 "publicPage": {"actionButtons": []}}
```

The labels are shortened here; the stored form of a label is `{"message": "...", "translatable": true}`. [GH] The SOW Settings menu holds five toggles. [PDI]

| Toggle label | User preference | Default |
|---|---|---|
| Show ribbon | `workspace.showRibbon` | `true` |
| Show sidebar | `workspace.showAgentAssist` | `true` |
| Wrap list text | `workspace.wrapListText` | `false` |
| Show Banners | `workspace.notifications.showPopups` | `true` |
| Show Badge Count | `workspace.notifications.showBadgeCount` | `true` |

Keys of `chrome_header`:

| Key | Values | Meaning | Source |
|---|---|---|---|
| `privatePage` | object | Settings for a logged-in user | [PDI] [GH] |
| `publicPage` | object | Settings for a public page | [PDI] [GH] |
| `privatePage.notificationsEnabled` | boolean | Turns the notification icon on | [PDI] |
| `privatePage.searchEnabled` | boolean | Turns the header search on. Proven in the portal shell (test UIBT-137). No effect under Unified Navigation with the UXR Base Experience Shell (test PONDLIGHT). | [PDI] [TEST] [TEST PONDLIGHT] |
| `privatePage.userPrefsEnabled` | boolean | Turns the user menu on. With `false` the avatar menu is gone (test UIBT-137, portal shell). | [PDI] [TEST] |
| `privatePage.currentScreenLinkConfiguration` | `{_roles, enabled, position}` or `{}` | The link to the current screen in UI Builder | [PDI] |
| `privatePage.contextualConfigurationItems` | `{_roles, enabled, position}` | Same place in one exported workspace | [GH] |
| `privatePage.globalTools.collapsingMenuId` | `0` | The place of one item in the list `primaryItems`, counted from 0. The bar does not draw that item (test AD2027). A change from 0 to 1 removed the second item from the bar (test UIBT-137). | [TEST] [TEST AD2027] |
| `privatePage.globalTools.primaryItems[]` | items | Header items | [PDI] |
| `privatePage.globalTools.secondaryItems[]` | items | Empty in all samples | [PDI] |
| item `type` | `menu`, `navigation`, `toggle`, `divider` | Kind of item | [PDI] [GH] |
| item `_roles` | array of role names | Gates the item by role | [PDI] |
| item `condition.roles` | array of role names | Same purpose in a portal header | [GH] |
| item `position`, `primaryDisplay`, `icon` | number, `icon`, `none` or `both`, icon name | Layout of the item. `both` shows icon and label (test UIBT-137). | [PDI] [TEST] |
| item `alert` | `{table, filter}` | Shows the record count of the filter as a red badge on the item (test UIBT-137) | [TEST] |
| navigation `value.type` | `external`, `route`, `AUTH_ROUTE_BINDING`, `email`, `phone`, `modal` | Target kind. The last three are proven by test UIBT-137, `route` by test AD2027. | [GH] [TEST] [TEST AD2027] |
| navigation `value.value.href`, `value.opensWindow` | URL, `"true"` | External link | [PDI] |
| toggle `value._meta` | `{_type:"userPreferences", _path, _value, _default}` | Binds a toggle to a user preference | [PDI] |
| `publicPage.menuEnabled`, `publicPage.searchEnabled` | boolean | Public header parts | [TEST] |
| `publicPage.logoRoute` | `{}` or `{"type":"route","value":{"route":"landing","fields":{}}}` | Route behind the logo | [TEST] [GH] |
| `publicPage.actionButtons` | array | Empty in all samples | [TEST] |

The Meaning column gives our reading of the key names for the boolean keys and for `currentScreenLinkConfiguration`. No source defines them. Test UIBT-137 confirmed `searchEnabled` and `userPrefsEnabled` in the Portal App Shell. [TEST] `notificationsEnabled` showed no element of its own in either state there. `currentScreenLinkConfiguration` and `contextualConfigurationItems` with `{_roles:["admin"], enabled:true, position:150}` showed nothing visible. [TEST] So these three keys had no seen effect in the portal shell. [UNSURE]

The "Configure workspace" link stores the sys_id of the app configuration inside the JSON. A copy of the property to another experience must change that sys_id. [PDI] [GH]

The role on the "Configure workspace" item is `ui_builder_admin` on SOW and `workspace_admin` in one exported workspace. [PDI] [GH]

The header of the Next Experience frame reads this property. The Polaris layout binds its `headerConfig` to the chrome settings of the active experience. [PDI]

### The schema record for `chrome_header`

The instance holds a JSON Schema for this property. JSON Schema is a standard way to describe the allowed shape of a JSON value. Two rows carry it. [PDI]

| Table | Row | `api_name` | sys_id | Scope |
|---|---|---|---|---|
| `sys_ux_type` (UX Type) | Chrome Header Schema | `sn_canvas_chrome.chromeHeaderSchema` | `8826737653221010fd91ddeeff7b1212` | `sn_canvas_chrome` |
| `sys_ux_interface` (UX Interface) | Chrome Header | `sn_canvas_chrome.chromeHeader` | `2476377653221010fd91ddeeff7b12ed` | `sn_canvas_chrome` |

The field `sys_ux_interface.from_type` of the second row points to the first row. [PDI] The schema text is in `sys_ux_type.schema`. Its title is `chrome_header`. Its description is "Chrome Header Page Property Schema". The row dates from 2020-08-14 and has `schema_version` `1.0.0`. [PDI]

No other page property has a `sys_ux_type` row. The table has four rows. The other three describe the simple types `sys-id`, `query` and `table`. [PDI]

The schema defines these objects. Every object except `itemValue` sets `additionalProperties` to `false`. [PDI]

| Object | Keys and types | Required keys |
|---|---|---|
| root | `privatePage`, `publicPage` | both |
| `privatePage` | `notificationsEnabled`, `searchEnabled`, `userPrefsEnabled` (boolean); `globalTools`; `contextualConfigurationItems` | all five |
| `publicPage` | `actionButtons` (array of `publicPageActionButton`) | `actionButtons` |
| `contextualConfigurationItems` | `_roles` (array of string), `enabled` (boolean), `position` (integer) | none |
| `globalTools` | `collapsingMenuId` (integer), `primaryItems` (array of `primaryItem`), `secondaryItems` (array of `secondaryItem`) | none |
| `primaryItem` and `secondaryItem` | `_roles` (array of string), `label` (string), `icon` (string), `type` (string), `position` (integer), `primaryDisplay`, `alert`, `value` (`itemValue`) | none |
| `primaryDisplay` | one of `both`, `none`, `icon` | |
| `alert` | object or null, with `table` (string) and `filter` (string) | |
| `itemValue` | any of: `{nav_item}`, `{children: [navItem]}`, `{action, payload}` | none |
| `navItem` | `label`, `leftIcon`, `rightIcon`, `target` (string); `type`; `value` (string, `routePayload` or `modalPayload`) | none |
| `navItem.type` | one of `external`, `email`, `phone`, `modal`, `route` | |
| `routePayload` | `route`, `fields`, `params` (all typed string) | `route`, `fields` |
| `modalPayload` | `modalId` (string), `showModal` (boolean), `displayOptions` (object) | all three |
| `publicPageActionButton` | `label` (string), `bare` (boolean), `primary` (boolean), `value` (`actionButtonValue`) | all four |
| `actionButtonValue` | `_meta` (object with `_path`, `_value`, `_default`), `showModal` (boolean), `displayOptions` (object) | none |

The stored values do not follow the schema in full. [PDI] [TEST]

| Point | Schema | Stored values |
|---|---|---|
| Link to the current screen | `contextualConfigurationItems`, required | UI Builder and SOW write `currentScreenLinkConfiguration`. The schema does not have that key. One exported workspace uses the schema key. |
| `notificationsEnabled` | required | The first value from UI Builder has no such key. |
| `publicPage` keys | only `actionButtons` | UI Builder also writes `menuEnabled`, `searchEnabled` and `logoRoute`. |
| Item `label` | string | Stored labels are objects: `{"translatable": true, "message": "..."}`. |
| Child item keys | `label`, `leftIcon`, `rightIcon`, `target`, `type`, `value` | SOW children also have `_roles`, `position` and `primaryDisplay`. |
| Child item `type` | one of five values | SOW children use `navigation`, `menu` and `toggle`, which are not in the list. |

So the platform does not enforce this schema on save. Treat the schema as a list of key names and types from 2020. Copy the real shape from a value that UI Builder wrote. Whether any tool checks a value against the schema is not known. [UNSURE]

The schema names three things that our samples do not show. [PDI]

- The `alert` key on an item.
- The value `both` for `primaryDisplay`.
- The nav item types `email`, `phone` and `modal`.

Test UIBT-137 wrote all five in a `chrome_header` value of a Portal App Shell experience. All five work. [TEST]

| Key or value | Shape written | What the portal shell showed |
|---|---|---|
| child item `value.type` = `email` | `value: {type:"email", value:"<address>"}` | a link `<a href="mailto:...">` |
| child item `value.type` = `phone` | `value: {type:"phone", value:"<number>"}` | a link `<a href="tel:...">` |
| child item `value.type` = `modal` | `value: {type:"modal", value:{modalId, showModal, displayOptions}}` | a button. A click dispatches `MODAL_SELECTED` with exactly that object as payload. |
| item `primaryDisplay` = `both` | | icon and label both show in the bar |
| item `alert` | `alert: {table:"incident", filter:"active=true"}` | a red badge with the record count of the filter (135) |

The test ran in the Portal App Shell only. Inside Unified Navigation the header values show nothing (test UIBT-10, chapter 9). [TEST]

**Links in the header to your own pages.** [TEST AD2027] The game uses the Portal App Shell. A press on such a link opens the page with no new load. The value of the property, shortened:

```json
{"privatePage": {"userPrefsEnabled": false, "searchEnabled": false, "globalTools": {
  "collapsingMenuId": 0, "secondaryItems": [],
  "primaryItems": [
    {"label": {"translatable": true, "message": "User menu"}, "icon": "user-group-outline", "type": "menu",
     "primaryDisplay": "both", "position": 0, "value": {"children": []}},
    {"label": {"translatable": true, "message": "AI files"}, "icon": "address-card-outline", "type": "navigation",
     "primaryDisplay": "both", "position": 20,
     "value": {"type": "route", "value": {"route": "files", "fields": {}}}}
  ]}}}
```

- The bar does not draw the item whose place in the list is `collapsingMenuId`. So the first item is a menu that only fills that place. In the game it has one child, "Log out".
- **The header is wider than a phone.** The place of the search has `min-width: 17.5rem` (280 px), also when `searchEnabled` is `false`. With the logo of the game it took 414 px. In a frame of 390 px, with two links, the page scrolled to the side, to 582 px. The body of the page kept to 390 px. So give the page its own links too. A real phone was not tried.
- **With no links and a small logo the header fits a phone.** The header needs 48 px at its sides, 280 px for the search and the width of the logo. Each link adds its own width (77 and 91 px here) and does not shrink. With a logo of 30 by 32 px and no links, the page did not slide to the side at an inner width of 375 and of 360 px. The theme hook `--now-canvas-header-logo--tall--height` sets the height of the logo; `2rem` gave 32 px. This was measured in frames of these widths, not on a real phone.

### JSON shape: `chrome_footer`

The value that UI Builder writes: [TEST]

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

A portal uses more keys: [GH]

```json
{"public_page":{
  "enable_footer_topbar":false,
  "footer_topbar_options":{"enable_logo":false,"enable_address":false,"enable_linkset_group":false,"max_linkset_count":0},
  "enable_footer_bar":true,
  "footer_bar_options":{"enable_links":true,"max_links_count":5,"enable_social_links":false,
                        "max_social_links_count":7,"social_links":[],
                        "enable_copyright_text":true,"copyright_text":"© 2020 Company Inc. All rights reserved."}}}
```

Note the key style. `chrome_footer` uses `public_page` with an underscore. `chrome_header` uses `publicPage` in camelCase. [TEST]

A shorter form also occurs. One exported app holds this value after a save of Experience settings: [GH]

```json
{"public_page":{"footer_topbar_options":{},"footer_bar_options":{}}}
```

The two `enable_` keys are gone in that form. [GH]

### JSON shape: `chrome_toolbar`

The value is a JSON array. Each entry is one button of the left icon bar of a workspace. [PDI] The form of the row calls this the "L1 Configuration". [GH] [VID FPH6RTC0P7c 1:36]

```json
[{"id":"home","label":{"translatable":true,"message":"Home"},"icon":"home-outline",
  "routeInfo":{"route":"home"},
  "group":"top","order":0,"badge":{},"presence":{},"availability":{},"viewportInfo":{}},
 {"id":"isaac-vicentini","label":{"translatable":true,"message":"Contact Entry"},"icon":"circle-user-outline",
  "routeInfo":{"route":"isaac-vicentini-contact-entry","fields":{"table":"x_snc_bam_you_i_0_contact","sysId":"-1"}},
  "group":"top","order":400,"badge":{},"presence":{},"availability":{},"viewportInfo":{}}]
```

The sample comes from an exported workspace. [GH]

| Key | Values | Meaning | Source |
|---|---|---|---|
| `id` | string | Id of the button | [PDI] |
| `label` | `{translatable, message}` | Label | [PDI] |
| `icon` | Now icon name | Icon | [PDI] |
| `routeInfo.route` | a `sys_ux_app_route.route_type` | Route that the button opens | [PDI] |
| `routeInfo.fields` | object | Values for the required parameters; `"sysId":"-1"` means a new record | [GH] |
| `routeInfo.optionalParams` | object | Values for optional parameters, for example `{"configId": "..."}` | [SHARE] |
| `viewportInfo` | `{}` or `{route, fields, viewportElementId}` | Opens a route in a named viewport of the shell | [PDI] |
| `group` | `top`, `bottom` | Group of the button. `bottom` puts the icon at the bottom end of the side bar (test UIBT-137). | [PDI] [TEST] |
| `order` | number | Position | [PDI] |
| `badge` | `{}` or `{count: N}` | Badge. `{count: 7}` shows "7" on the icon (test UIBT-137). | [PDI] [TEST] |
| `presence` | `{}` or `{status: "available"}` | Presence marker. The value shows a presence dot (test UIBT-137). | [PDI] [TEST] |
| `show` | `false` | Hides the button; seen on the SOW inbox button. Proven by test UIBT-137. | [PDI] [TEST] |
| `availability` | `{}` or `{roles: [...], plugin: "..."}` | By its name, shows the button only with a role or a plugin. Do not rely on it: in test OPS-1 the shell drew the icon for a user without the role. | [PDI] [TEST] |

The meanings of `group`, `badge`, `presence` and `show` began as our reading of the key names. Test UIBT-137 confirmed all four in a Workspace App Shell experience. [TEST] One new fact: a hidden item (`show` = `false`) still gives its label and its icon to the tab of its route. [TEST]

**The list also decides which tab a page opens in (tests OPS-1, PV110-T13 and PV110-T14).** [TEST] A route that the list names opens in the first tab of the workspace shell and stays mounted there. Any other route opens a new tab, and the tabs pile up. An item with `"show": false` has no icon, but its route still opens in the first tab. The item must name the route and its required `fields` in `routeInfo`. The tab strip itself cannot be hidden this way.

The two small games PV110-T13 and PV110-T14 each list their two pages. Both pages stayed in the first tab. A button with a navigation target found the open page again, and the game went on. This also works in an experience that is not in the Workspaces menu. The items of test PV110-T13 have this form:

```json
[{"id":"game","label":{"translatable":true,"message":"Game"},"icon":"home-fill",
  "routeInfo":{"route":"game"},"group":"top","order":100,
  "badge":{},"presence":{},"availability":{},"viewportInfo":{}}]
```

A page with a required parameter needs one item for each value. The game of test OPS-1 lists its page `shift` twice, with `"fields": {"mode": "runbook"}` and `"fields": {"mode": "live_queue"}`, and `"show": false` on both. [TEST]

**An icon is not protection.** Test OPS-1 set the role `lead` in `availability` of its item "Shift desk". The shell still drew the icon for a user with only the role `player`. [TEST] The app then hid the icon with `"show": false`. The page itself is closed by its own route ACL (chapter 15, section 15.4.14).

The SOW buttons: [PDI]

| `id` | `icon` | `routeInfo.route` | `order` | `availability` |
|---|---|---|---|---|
| `home` | `home-outline` | `home` | 100 | roles `["itil,sn_sow.sow_home,sn_sow_srm.srm_responder"]` |
| `inbox` | `inbox-outline` | `inbox` | 150 | roles `["awa_agent"]`, plugin `com.glide.awa` |
| `list` | `list-outline` | `list` | 200 | roles `["itil,sn_sow.sow_list"]` |
| `teams` | `user-group-outline` | `teams` | 300 | roles `[]`, plugin `com.snc.on_call_rotation` |
| `schedules` | `calendar-clock-outline` | `schedules` | 400 | roles in one string, plugin `com.snc.on_call_rotation` |
| `it-agent-dashboard` | `activity-outline` | `dashboard` | 500 | roles `["itil,sn_sow.it_agent_dashboard_user"]` |

The `roles` array holds one string with commas inside it. That is the stored form. [PDI]

The inbox button has `viewportInfo` `{"route":"inbox-sidebar","fields":{"opened":false},"viewportElementId":"wsInboxSidebar"}`. [PDI] No route with `route_type` `inbox` or `inbox-sidebar` exists under SOW on the instance. [PDI]

The labels are also in `required_translations`. [GH] UI Builder writes this property from the experience settings for side navigation. [VID rYC-uvFaa_8 29:39]

One exported app holds the value that this editor wrote for two items, Home and List. [GH] [VID pZD_ClasOGc 1:31]

```json
[ { "id": "home", "label": {"translatable": true, "message": "Home"}, "icon": "home-outline",
    "routeInfo": {"route": "home"}, "group": "top", "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} },
  { "id": "list", "label": {"translatable": true, "message": "List"}, "icon": "list-outline",
    "routeInfo": {"route": "list"}, "group": "top", "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {} } ]
```

Both items have `order` 100. So the editor does not need a different order per item. The row has type `json` and an empty `suffix`. [GH]

Test B1-16 added one item in the Side navigation section of UI Builder 30.1.12. [TEST] The builder wrote one `chrome_toolbar` row with `type` = `json` and this value:

```json
[{"id":"home","label":{"translatable":true,"message":"UIBM S16 Nav Home"},
  "icon":"home-outline","routeInfo":{"route":"home"},"group":"top","order":100,
  "badge":{},"presence":{},"availability":{},"viewportInfo":{}}]
```

The `id` is the route of the page. The first item gets `order` = 100. `required_translations` held `[{"message":"UIBM S16 Nav Home","code":"","comment":""}]`. At run time the side navigation showed the home icon at once.

### JSON shape: `chrome_tab`

The value turns on the tab bar of a workspace. [VID f9LgeUoMEE0 8:58]

```json
{"contextual":["record"],
 "newTabMenu":[{"label":{"translatable":true,"message":"New Contact"},
                "routeInfo":{"route":"record","fields":{"table":"x_snc_bam_you_i_0_contact","sysId":"-1"},"multiInstField":"sysId"},
                "condition":{"tableDescription":{"table":"x_snc_bam_you_i_0_contact","canCreate":true}}}],
 "maxMainTabLimit":10,"maxTotalSubTabLimit":30}
```

The sample comes from an exported workspace. [GH]

| Key | Values | Meaning | Source |
|---|---|---|---|
| `contextual` | array of `route_type` values | Routes that open as tabs | [PDI] [GH] |
| `newTabMenu[]` | entries | The "+" menu | [PDI] |
| `newTabMenu` = `[]` | empty array | The tab bar shows no "+" button, and there is no error (prompt v1.3 test T7, 2026-11-30, `tests/prompt-v1.3/T7/A/result.md`). `Workspace()` with `tables: []` writes this value, and it installs with no error (test PV110-T7). | [TEST] |
| `newTabMenu[].label` | `{translatable, message}` | Menu label | [GH] |
| `newTabMenu[].routeInfo` | `{route, fields, multiInstField}` | Route and field values to open | [PDI] |
| `newTabMenu[].routeInfo.multiInstField` | `sysId` or `""` | The field that makes a tab instance unique | [GH] |
| `newTabMenu[].routeInfo.params` | object, for example `{query, listTitle}` | Values for the optional parameters of the route. They become the optional URL parts, as in `/params/list-title/<title>/query/<query>` (test UIBT-137). | [TEST] |
| `newTabMenu[].condition.tableDescription` | `{table, canCreate: true}` | Shows the entry only if the user can create on the table | [PDI] |
| `newTabMenu[].condition.roles` | array of role names | Role gate | [PDI] |
| `newTabMenu[].condition.plugin` | plugin id | Plugin gate | [PDI] |
| `maxMainTabLimit` | `10` | Limit of main tabs | [PDI] |
| `maxTotalSubTabLimit` | `30` | Limit of sub tabs | [PDI] |

SOW has `contextual` = `["record","kb_view","group-list","overall-experience","application"]`. Its "+" menu has four entries: New Interaction, New Incident, New Change Request and New Problem. [PDI]

The Fluent `Workspace()` option `tables: ['incident', ...]` turns into `newTabMenu` entries with the label "New incident". [GH]

In the video that we paired, the author made the row on the classic form: Name `chrome_tab`, Type `json`. The stored value matches the JSON of the video key for key. [GH] [VID YKHqQ7Rm-Wo 1:11]

### JSON shape: `chrome_main`

```json
{"maxCachedPageCount":5,"maxActivePageCount":3,"timeLeftWarning":15}
```

The same value is on SOW and in exported workspaces. [PDI] [GH] The shell binds it to the prop `mainConfig` of its main content element. [PDI] That element is `sn-canvas-main` (test UIBT-137). [TEST]

| Key | Meaning | Source |
|---|---|---|
| `maxCachedPageCount` | The number of pages that are not shown and are kept alive in the DOM. With 1, only one hidden page is kept. | [TEST] test UIBT-137 |
| `maxActivePageCount` | Not tested | [UNSURE] |
| `timeLeftWarning` | Not tested | [UNSURE] |

### JSON shape: `chrome_preferences`

The value is an array of user preference names that the shell loads. [PDI] [GH]

```json
["workspace.notifications.inbox.desktop","workspace.notifications.inbox.audio",
 "workspace.notifications.chat.desktop","workspace.notifications.chat.audio",
 "workspace.showRibbon","workspace.showAgentAssist","workspace.wrapListText",
 "workspace.notifications.showPopups","workspace.notifications.showBadgeCount",
 "rowcount","ts.match","glide.ui.accessibility","glide.ui.report.accessibility.patterns",
 "glide.ui.date_format","list_export.deliveryType","list_export.orientationType",
 "list_export.fileType","list_export.email"]
```

### JSON shape: `featureRoutes`

The value maps an abstract feature to a route. Generic components use it to navigate. [PDI] The SOW value has three features.

| Path in the JSON | Value |
|---|---|
| `record._default.routeInfo` | route `record`; fields `table` and `sysId` mapped from addresses `table` and `sysId`; params `selectedTabIndex`, `query` |
| `record.conditionalMappings[0]` | `matchingCriteria.table` in a list of five knowledge tables gives route `kb_view` with fields `table`, `sysId` |
| `list._default.routeInfo` | route `list`; params `listId`, `tinyId` |
| `inbox._default` | `type` VIEWPORT; `routeInfo.route` `inbox`; `viewportInfo.route` `inbox-sidebar` with field `opened` |

The five knowledge tables are `kb_knowledge`, `kb_template_faq`, `kb_template_how_to`, `kb_template_kcs_article` and `kb_template_what_is`. [PDI] The stored `type` value of the inbox entry has backticks around the word VIEWPORT. [PDI]

A fragment from an exported app shows the parameter form: [GH]

```json
{"list":{"_default":{"routeInfo":{"route":"list","fields":[],
   "params":[{"name":"listId","mapping":{"address":"listId"}}]}}}}
```

The fragment is cut in the notes after the first parameter. [GH] The `nav/ui` experience uses `featureRoutes` to send lists to its route `classic` with the parameter `target`. [PDI]

### JSON shape: `global_search_configurations`

```json
{"globalSearchViewConfigId":"e3147e93c3733010965e070e9140dd2e","globalSearchRoute":"search"}
```

`globalSearchRoute` is the `route_type` of the search page. [PDI] A portal uses another key: `{"globalSearchContextConfigId":"00731b9d5b231010d9a5ce1a8581c7dd"}`. [GH]

The Experience settings page of UI Builder 30.1.12 does not write this property. The tick **Show global search** writes `globalSearchDataConfigId` and `chrome_header.privatePage.searchEnabled` (test B1-16). [TEST]

### JSON shape: `alert_auto_dismiss_config`

Test UIBT-137 proved that this property acts at run time. [TEST] The value had `info` = `{enabled:true, timeout:3}` and `showTimer` = true. An info alert then got `autoDismissConfig` = `{enableAutoDismiss:true, duration:3000, showTimer:true}`. It went away in under 5.5 seconds. A positive alert, whose status was not enabled, stayed. So `duration` is `timeout` times 1000.

The property has type `string` and holds JSON text. [PDI] The keys are:

- `alertTypes.critical`, `high`, `moderate`, `warning`: `{enabled: false, timeout: 5}`
- `alertTypes.info`, `positive`, `low`: `{enabled: true, timeout: 3}`
- `showTimer`: `false`

Those values are from SOW. UI Builder 30.1.12 creates the same property at the first settings Save of a new experience (test B1-16). [TEST] The row has `type` = `string`. All seven alert types start with `enabled` = `false` and `timeout` = 5. A tick on **Auto-dismiss** for one type sets `enabled` = `true` for that type and `showTimer` = `true`:

```json
{"alertTypes":{"critical":{"enabled":false,"timeout":5},
  "info":{"enabled":true,"timeout":5}},
 "showTimer":true}
```

The block shows two of the seven types. The others are `high`, `low`, `moderate`, `positive` and `warning`. The same Save creates `auto_expand_now_alert_message` with `type` = `boolean` and the value `false`.

### JSON shape: `announcementsConfig`

The value has one entry per table: `sys_ux_banner_announcement`, `incident` and `cmdb_ci_outage`. Each entry has `transforms` with a `query` and `propValues`. One prop value is a highlighted value lookup: [PDI]

```json
{"$":"sys_highlighted_value","table":"incident","sysId":"${sys_id}","field":"major_incident_state"}
```

### JSON shape: `studio_shell_header`

Six studio experiences use this property. A sample from the Guided Setup builder: [PDI]

```json
{
  "menuItems": [],
  "studioShellLogo": "la_jolla_sp_logo.png",
  "studioBasePath": "/now/adoptionservices/",
  "homeRoute": "home",
  "builderRoute": "builder",
  "headerControls": { "enableSearch": false, "enableHelp": false, "enableNowAssist": false },
  "studioAppName": "Guided Setup Builder",
  "studioAppNamespace": "sn_ads_setup"
}
```

Other rows add keys such as `enableIntegratedTabs`, `hasUXFRouting`, `enableExperienceSwitcher`, `enableThemeVariantSwitcher`, `enableAssetCreation`, `maxTabsLimit` and `virtualTabGroups`. [PDI] UI Builder experiences with a workspace or portal shell do not use this property.

### JSON shape: `chrome_menu` and `chrome_menu_actions` (portal)

A portal stores its header menu in `chrome_menu`. Each node has this shape: [GH]

```json
{"value": {"label": {"translatable": true, "message": "Menu 1"}},
 "children": {
   "action": {"label": {"translatable": true, "message": "Report Issue"}, "type": "route", "rightIcon": "chevron-right-fill",
              "value": {"route": "catalog", "reload": true, "fields": {"sysId": "3f1dd0320a0a0b99000a53f7604a2ef9"}}},
   "items": [ ...more nodes... ]}}
```

A leaf has `type` `route` or `external`. An external leaf holds `{"href": "www.servicenow.com"}`. [GH]

`chrome_menu_actions` holds one action: [GH]

```json
{"label":{"translatable":true,"message":"Report issue"},
 "value":{"route":"catalog","reload":true,"fields":{"sysId":"3f1dd0320a0a0b99000a53f7604a2ef9"}}}
```

The authors of that repository say that they did not fully work out how nesting depth changes the menu. [GH]

### Other small properties

| `name` | `type` | `value` | Description on the row | Source |
|---|---|---|---|---|
| `enableMenu` | json | `{"enableMenu" :"true"}` | | [PDI] |
| `isATF` | boolean | `true` | | [PDI] |
| `uxr_session_ping` | integer | `60` | "Controls how often mouse and keyboard interactions will make server calls to keep the session alive. Valid values are from 30 - 1800 seconds, and 0 to turn it off." | [PDI] |
| `ws_navigation_mode` | choicelist | `tab` | "workspace level navigation mode" | [PDI] |
| `ws_active_search` | boolean | `true` | "Show/Hide search component in workspace header" | [PDI] |
| `app_config` | json | `{"app_enabled": true, "dormant_category_enabled": true}` | "The Application config data for Machine Identity console application" | [PDI] |
| `fuzzyCount` | json | `{"default":-1}` | | [PDI] |
| `hideContextualSidebar` | json | array of `{table, tab}` | | [PDI] |

The `ws_*` properties and `uxr_session_ping` belong to the legacy Agent Workspace experience `workspace/agent`. [PDI]

## 3.16 `sys_uib_screen_test_values` (UIB Test Values)

### Purpose

One row holds the test values of one variant. UI Builder uses test values to preview a page that needs parameters. [PDI] The user sets a test value by a click on the parameter in the URL bar of the editor. UI Builder saves the value with the page. [VID qZfch57NrbY 8:21]

- Parent table: `sys_metadata`. Package: UX Framework. [PDI]
- Rows: 704. The largest groups are `sn_vsc` 115, `global` 87 and `sn_po` 76. [PDI]

### Fields

| Field | Label | Type | Reference | What it holds | Example |
|---|---|---|---|---|---|
| `sys_uib_screen_test_values.screen` | Screen | reference | `sys_ux_screen` | The variant. Empty on the row that the first Save made for an imported page. [TEST] The row with `screen` set holds the URL parameter test values (test B1-14). [TEST] | `5142f0b183f01310d6401665eeaad38d` (Home default) [TEST] |
| `sys_uib_screen_test_values.macroponent` | Macroponent | reference | `sys_ux_macroponent` | Empty in the rows that the create page step wrote. The page, on the row that the first Save made for an imported page. [TEST] The row with `macroponent` set held `{}` on all 7 pages of the sweep (test B1-14). [TEST] | empty [TEST]; `77cc63b27eecfb49f0bb4d8a9b84690b` [TEST] |
| `sys_uib_screen_test_values.macroponent_config` | Test Value Configuration | json (4000) | | Test values as plain JSON | empty [TEST]; `{ }` [PDI]; `{}` [TEST]; `{"word":"alpha"}` [TEST] |

### Value shapes

The JSON uses plain values, with no type wrapper. [SHARE]

| Shape | Example | Source |
|---|---|---|
| Empty field | (empty) | [TEST] |
| Empty object | `{ }` | [PDI] [SHARE] |
| Parameter values | `{"table": "x_snc_bam_you_i_0_contact", "sysId": "a53f7b67830f42107d786970ceaad3e4"}` | [GH] |
| Parameter values | `{"scope":"e6d6122ac3d666900c8e9d777d013165"}` | [SHARE] |
| Controller inputs under the controller sys_id | see below | [GH] |

The fourth shape nests the test inputs of a controller under the sys_id of the controller definition: [GH]

```json
{"029f04e053610110ac9bddeeff7b1294": {"inputTable": null, "inputSysId": null, "inputQuery": null,
     "view": "workspace-uampi-conference-notes-0", "forcedViewName": null},
 "table": "contact (x_snc_bam_you_i_0_contact)", "sysId": "-1"}
```

The notes cut more keys from the controller object. [GH]

A record page from the Standard record template got one key per page parameter. The keys are the names in `sys_ux_app_route.fields` and `optional_parameters` of the route. [GH]

```json
{ "table": "task", "sysId": "56c940b6f8b6021008dd9cfea425acbd", "query": "", "extraParams": "", "views": "", "selectedTab": "" }
```

### Behaviour

- UI Builder writes one row when it creates a page, even when the page has no parameters. The row has an empty `macroponent_config`. [TEST]
- The row has an empty `sys_name`. Its update set entry shows an empty target name. [TEST]
- Share files have 0 to 2 rows per screen: 18 rows for 14 screens. [SHARE]
- One exported workspace has exactly one row per screen. A new variant got its own row. A delete of the variant deleted the row. [GH]
- A test value can hold a sys_id from the source instance. That record may not exist on another instance. The row is harmless there. [SHARE]

A writer of update sets can ship this row with an empty value, as UI Builder does. A page also works in UI Builder without the row. [TEST] We imported a hand-made page with no test values row. The editor opened it. The first Save then inserted one row: `macroponent` = the page, `screen` empty, `macroponent_config` = `{}`. [TEST] So this row is keyed by `macroponent` and not by `screen`. A writer can leave the row out. Test B1-14 adds one limit: a page with a required URL parameter needs a screen row with a value before the stage renders it. [TEST]

A row with `screen` set does not stop this insert. Test UIBT-04 shipped a test values row with `screen` = the variant and an empty `macroponent`. The first Save in UI Builder 30.1.12 still inserted its own row with `macroponent` set. The page then had two rows. [TEST] Tests UIBT-20, UIBT-32, UIBT-40 and UIBT-41 saw the same insert. [TEST]

### What the editor writes (test B1-14)

Test B1-14 ran on UI Builder 30.1.12 on 2026-11-28. [TEST] The page had one required URL parameter, `word`. The tester set test values in the editor and read the rows after each Save.

A page has two rows in `sys_uib_screen_test_values`.

| Row | `screen` | `macroponent` | `macroponent_config` | Who writes it |
|---|---|---|---|---|
| The screen row | the variant | empty | The URL parameter test values, such as `{"word":"alpha"}` | The create page step writes it empty. A Save after **Apply** fills it |
| The macroponent row | empty | the page | `{}` | The first Save of every page |

Facts from the test:

- The screen row holds a flat JSON object. Each key is a URL parameter name. Each value is plain, with no typed wrapper.
- **Apply** in the test values dialog writes nothing. It is an edit: it enables Save. The Save writes the row.
- The macroponent row stayed `{}` in every test of the sweep, on 7 pages. What it can hold was not found.
- The screen row holds required parameters only. A Form bundle page showed "Test values (11)" in the header. Its row held only `{"table":"task","sysId":"<a record>"}`. The builder wrote these two values itself when the tester added the bundle.
- The test value of **Hide component** is not stored. The tester picked "True (component is hidden)" and saved. No `sys_uib_screen_test_values` row changed. No `sys_user_preference` row was written. The node kept `isHidden` = `{"type":"JSON_LITERAL","value":null}`. After a reload the choice was back on "None". So this test value lives only in the open editor session.

When the screen row is deleted, the editor still opens. The test deleted the row with the Table API. The editor showed no error and no repair prompt. Opening the page did not create a row. A page with a required parameter then shows "Missing test values for URL parameters" and the button "Edit test values". The header chip "Test values (1)" has a warning icon. Save and Preview are disabled. After **Edit test values**, a value and **Apply**, the next Save inserts a new screen row with the value.

So a page with a required parameter and no test value shows an empty state in the editor, not the page. A writer who wants the stage to render at once ships the screen row with a value for each required parameter.

Not tested: a test value for an optional parameter, and test values of client state parameters and data resources.

## 3.17 Dynamic route tables

### Purpose

A dynamic route maps a table and a source component to a route payload. A generic component, such as a list or the global search, asks where to go when a user opens a record. The mapping gives the answer. [PDI]

The chain is: page property `routeConfigId` > `sys_ux_dynamic_route_config` > many `sys_ux_dynamic_route_mapping` rows. [PDI]

### `sys_ux_dynamic_route_config` (Route Configuration)

- Parent table: `sys_metadata`. Package: UX Framework Dynamic Route. [PDI]
- Rows: 4, one each in `sn_itam_workspace`, `sn_km_center`, `sn_interaction_bui` and `sn_sow`. [PDI]

| Field | Label | Type | Default | Example |
|---|---|---|---|---|
| `sys_ux_dynamic_route_config.name` | Name | string | | `SOW Route Config` |
| `sys_ux_dynamic_route_config.description` | Description | string | | `SOW Route Config` |
| `sys_ux_dynamic_route_config.sys_domain` | Domain | domain_id | `global` | `global` |

### `sys_ux_dynamic_route_mapping` (Route Mapping)

- Parent table: `sys_metadata`. Package: UX Framework Dynamic Route. [PDI]
- Rows: 133. Scopes: `sn_itam_workspace` 68, `sn_km_center` 32, `sn_sow` 32, `sn_interaction_bui` 1. [PDI]

| Field | Label | Type | Reference | Default | What it holds | Example |
|---|---|---|---|---|---|---|
| `sys_ux_dynamic_route_mapping.route_config` | Route configuration | reference | `sys_ux_dynamic_route_config` | | The header row | `2973e7990b11301021fd092db4673aaf` (Asset Route Config) |
| `sys_ux_dynamic_route_mapping.table` | Table | table_name | | | The table of the record to open | `kb_knowledge`, `fm_expense_line` |
| `sys_ux_dynamic_route_mapping.source_component` | Source component | string | | | "Component ID defined in UI Builder" | `list`, `root`, `workspace_global_search`, `agent_assist_1` |
| `sys_ux_dynamic_route_mapping.param_payload` | Parameter payload | json | | template below | "Route Payload Object" | see below |
| `sys_ux_dynamic_route_mapping.sys_domain` | Domain | domain_id | | `global` | Domain | `global` |

The default value of `param_payload`: [PDI]

```json
{ "route" : "record", "targetRoute": "", "fields": {"table":"{{table}}","sysId":"{{sys_id}}"},
  "params":"", "redirect" : true, "passiveNavigation" : "", "title" : "", "multiInstField" : "", "external": "" }
```

A SOW row for table `kb_knowledge` and source component `agent_assist_1`: [PDI]

```json
{
    "route":"kb_view",
    "targetRoute":"current",
    "fields": {"table":"{{table}}","sysId":"{{sys_id}}"},
    "params": {"sysparm_parent_sys_id": "{{sysparm_parent_sys_id}}","sysparm_parent_table": "{{sysparm_parent_table}}"},
    "redirect":"",
    "passiveNavigation":"",
    "title":"",
    "multiInstField":"",
    "external":""
}
```

| Key | Values seen | Meaning |
|---|---|---|
| `route` | `record`, `kb_view`, `""` | The `route_type` to open |
| `targetRoute` | `""`, `current` | In `helpers.navigate.to`, `'current'` makes a sub-navigation [DOC] |
| `fields` | object with `{{...}}` tokens | Values for the required parameters |
| `params` | `""` or an object | Values for optional parameters |
| `redirect` | `""`, `true` | In `helpers.navigate.to`, `true` replaces the last history entry [DOC] |
| `passiveNavigation` | `""` | In `helpers.navigate.to`, `true` loads the page in the background, in a tab that is not active [DOC] |
| `title`, `multiInstField`, `external` | `""` | Same keys as the navigation event payload |

The [DOC] meanings come from the client script function `helpers.navigate.to(route, fields, params, redirect, passiveNavigation, targetRoute)`. The function has the same argument names as the payload keys. The documentation does not describe `param_payload` itself, so the match began as our reading. Test UIBT-150 proved the mechanism. [TEST] The same page says that `route` must exist in `sys_ux_app_route`. [DOC]

**How a dynamic route mapping works (test UIBT-150).** [TEST] The chain is: page property `routeConfigId` > `sys_ux_dynamic_route_config` > `sys_ux_dynamic_route_mapping`.

1. The stock pages List and Simple List read the mappings through a data resource. Its input `routeConfigId` is bound to `@context.app.routeConfigId`.
2. The click script calls `routeMapping()` of the client script include `global.recordRoutesMapping`. It emits `NAV_ITEM_SELECTED` with the result.
3. **Match rule.** The include picks the mapping whose `source_component` is contained in the elementId of the event source (`elementId.includes(source_component)`). On the Simple List page the key `list` matched. The keys `simple_list`, `simplelist` and `dynamic_routing_simplelist` did not match.
4. **Token rule.** Each `{{token}}` in the payload text is replaced by the same key of the event payload, of its `fields` or of its `params`. Then the text is parsed as JSON. The result is the payload of `NAV_ITEM_SELECTED`.
5. **A payload with no token at all breaks the click.** The include calls `matches.forEach` on a null match. The row click then does nothing. So a `param_payload` must hold at least one `{{token}}`.

- `route` and `fields` act. With `route` = `page2`, a row click on a cost center opened the tab "Page 2".
- The payload `title` did not set the tab label. `params` did not show in the URL in the first run. [TEST]

The tokens take values from the record. Both `{{sysId}}` and `{{sys_id}}` occur for the sys_id. [PDI]

The keys match the payload of the shell event `sn_canvas_core.NAV_ITEM_SELECTED`: `route`, `fields`, `params`, `redirect`, `passiveNavigation`, `title`, `multiInstField`, `targetRoute`, `external`. [GH]

UI Builder did not write these tables in our tests. [TEST] A generated workspace points `routeConfigId` at a platform default row. [GH]

## 3.18 Legacy tables

The first generation of Now Experience pages used a tree of page elements. Agent Workspace and several builder tools still use it. UI Builder pages do not use it. [PDI] A writer of UI Builder records should know these tables only to avoid them. A reader of old exports must know them to skip them.

A legacy experience has `sys_ux_page_registry.root_macroponent` empty. Its field `page` points to a `sys_ux_page` row. [PDI]

![Reference fields between the legacy page tables](../diagrams/ch03-legacy-tables.svg)

The first table below gives an overview. Field tables follow.

| Table | Label | Rows | Purpose | Key fields |
|---|---|---|---|---|
| `sys_ux_page` | UX App Shell UI | 21 | A legacy page | `title`, `root_element` > `sys_ux_page_element` |
| `sys_ux_page_element` | UX Page Element | 54 | One node of the page tree | `name`, `page`, `parent`, `parent_slot`, `component`, `order`, `is_root`, `tree_root`, `children`, `layout`, `macroponent`, `macroponent_config`, `attrs`, `picker`, `picker_condition` |
| `sys_ux_content_picker` | UX Content Picker | 2 | Element that picks content by a slot | `content_slot` |
| `sys_ux_content_placeholder_elem` | UX Content Placeholder | 6 | Place where extensions plug in | `limit` |
| `sys_ux_custom_content_root_elem` | UX Custom Content Extension | 12 | Root of an extension | `placeholder`, `applicability`, `applicable_page`, `active` |
| `sys_ux_page_element_m2m_role` | UX Page Element Permissions | 1 | Limits an element to a role or group | `element`, `role`, `group` |
| `sys_ux_children` | UX Children Definition | 10 | Set of slots of a component | `name`, `description` |
| `sys_ux_children_slot` | Children Slot | 28 | One named slot | `host`, `name`, `description` |
| `sys_ux_children_layout` | UX Children Layout | 8 | Layout model | `host`, `name`, `type`, `model` |
| `sys_ux_page_action` | UX Page Action Registry | 27 | An event of a legacy page | `name`, `page`, `publishers` |
| `sys_ux_page_action_binding` | Action Binding | 15 | Links an event to a subscriber | `action`, `publisher`, `subscriber`, `target_prop` |
| `sys_ux_lib_content_picker_slot` | UX Content Picker Slot | 2 | Picker slot of a component | `component`, `name`, `limit` |
| `sys_ux_lib_picker_slot_var` | Picker Slot Variable | 3 | Variable model of a picker slot | `model` |

All counts are from the instance. [PDI]

Choices: `sys_ux_custom_content_root_elem.applicability` has `any` = Any Page and `single` = Specific Page. `sys_ux_children_layout.type` has `rowColumn`, `predefined` and `rule`. [PDI]

An example chain: the experience `workspace/agent` points to the `sys_ux_page` "Workspace Core". Its root element is "Workspace Page Root". That element has `component` = `sn-workspace-layout`. The `admin_panel_table` of this experience is `sys_aw_master_config`. [PDI]

An app from 2020 shows the old way to add content. Its registry row has `page` = Workspace Core, `path` = `workspace/simple_todo` and `admin_panel_table` = `sys_aw_master_config`. Its content is a `sys_ux_custom_content_root_elem` row. Its page properties are `ws_navigation_mode`, `ws_active_search`, `ws_active_notification` and `ws_active_user_pref`. [GH]

A GitLab app from 2019 has the same form. Its registry row points to Workspace Core. It has one `sys_aw_master_config` row, 4 page properties and 7 `sys_ux_custom_content_root_elem` rows. [GH]

### `sys_ux_page` (UX App Shell UI)

One row is one legacy page. The row has a title and a root element. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. Rows: 21. [PDI]
- Scopes: `global` 2, `sn_ui_builder` 2, `sn_mobile_card_bui` 2, and one row each in many builder scopes. [PDI]

| Field | Label | Type | Reference | What it holds | Example |
|---|---|---|---|---|---|
| `sys_ux_page.title` | Title | string | | Name of the page | `Workspace Core` |
| `sys_ux_page.root_element` | Root element | reference | `sys_ux_page_element` | The top node of the tree | `12311797c33103000dc6914522d3ae5d` (Workspace Page Root) |

The 21 rows include Workspace Core, UI Builder, App Engine Studio, Table Builder, Workflow Studio, ServiceNow Studio and Mobile App Builder. [PDI] The names show that many builder tools have a legacy page.

### `sys_ux_page_element` (UX Page Element)

One row is one node of the page tree. [PDI]

- Parent table: `sys_metadata`. Package: UX Framework. Rows: 54. [PDI]
- Scopes: `sn_workspace_core` 16, `sn_agent_workspace` 15, and 1 or 2 rows in other scopes. [PDI]

| Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|
| `sys_ux_page_element.name` | Name | string | | yes | | Name of the node | `Workspace Page Root` |
| `sys_ux_page_element.page` | Page | reference | `sys_ux_page` | | | The page of the node | `b70867ad0f603300bb57f4a1ff767e15` (Workspace Core) |
| `sys_ux_page_element.parent` | Parent element | reference | `sys_ux_page_element` | | | The node above | `12311797c33103000dc6914522d3ae5d` |
| `sys_ux_page_element.parent_slot` | Slot | reference | `sys_ux_children_slot` | | | "Component placement within parent element's Slot configuration" | `22698ad267a0330075e8ebc172415aae` (header) |
| `sys_ux_page_element.component` | Component | reference | `sys_ux_lib_component` | | | The component that the node shows | `d61e4fa975a43a7c37a7d1799639ba89` (`sn-workspace-layout`) |
| `sys_ux_page_element.order` | Order | integer | | | `0` | "Order of placement within Parent Element or Placeholder. Lower order values are displayed first." | `0` |
| `sys_ux_page_element.is_root` | Is a root element | boolean | | | `false` | Marks the top node | `true` |
| `sys_ux_page_element.tree_root` | Tree root | reference | `sys_ux_page_element` | | a script | The top node of the tree of this node | `12311797c33103000dc6914522d3ae5d` |
| `sys_ux_page_element.children` | Available Child Slots | reference | `sys_ux_children` | | | "Defines the set of possible slot names that can be used child elements" | `0a594ad267a0330075e8ebc172415a02` (`children-sn-workspace-layout`) |
| `sys_ux_page_element.layout` | Layout | reference | `sys_ux_children_layout` | | | Layout of the child nodes | empty in the sample |
| `sys_ux_page_element.macroponent` | Macroponent | reference | `sys_ux_macroponent` | | | A macroponent in place of a component | empty in the sample |
| `sys_ux_page_element.macroponent_config` | Macroponent Config | string | | | | Values for that macroponent | empty in the sample |
| `sys_ux_page_element.attrs` | Attributes | glide_var | `sys_ux_lib_component_attr` | | | Attribute values of the component | not sampled |
| `sys_ux_page_element.picker` | Picker | reference | `sys_ux_content_picker` | | a script | The picker above the node | empty in the sample |
| `sys_ux_page_element.picker_condition` | Picker Condition | glide_var | `sys_ux_lib_picker_slot_var` | | | Condition values for the picker | not sampled |

All rows of this table come from the dictionary and from the oldest rows on the instance. [PDI] The default of `tree_root` and of `picker` is a script that starts `javascript:(new UxPageElementInvariants(`. Our notes cut the rest. [PDI] The meaning of `macroponent`, `macroponent_config`, `attrs` and `picker_condition` is our reading of the names. [UNSURE]

### Three tables that extend `sys_ux_page_element`

Each of these tables has `sys_ux_page_element` as its parent table. A row has all fields of a page element plus the fields below. [PDI]

| Table | Rows | Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|---|---|
| `sys_ux_content_picker` (UX Content Picker) | 2 | `content_slot` | Content Slot | reference | `sys_ux_lib_content_picker_slot` | | | The picker slot that it fills | `95c7e8060f603300bb57f4a1ff767eea` (`primary-content-area`) |
| `sys_ux_content_placeholder_elem` (UX Content Placeholder) | 6 | `limit` | Limit | integer | | | | "The maximum number of Custom Content Extensions that will be used in this placeholder" | `7` |
| `sys_ux_custom_content_root_elem` (UX Custom Content Extension) | 12 | `placeholder` | Placeholder | reference | `sys_ux_content_placeholder_elem` | yes | | The placeholder that the extension joins | `1232bfb5730c330075e8f358caf6a7ca` (Workspace Toolbar Buttons) |
| | | `applicability` | Applicability | string | | yes | `any` | `any` = Any Page; `single` = Specific Page | `single` |
| | | `applicable_page` | Applicable Page Registry | reference | `sys_ux_page_registry` | | | "This Content Extension will only be used by the given Page" | `09d6f2c28727030084aca571d5cb0b5b` (Agent Workspace) |
| | | `active` | Active | boolean | | | `true` | On or off | `true` |
| | | `sys_domain` | Domain | domain_id | | | `global` | "Domain to which this Content Extension belongs" | `global` |
| | | `sys_overrides` | Overrides | reference | `sys_ux_custom_content_root_elem` | | | Domain override | empty |

Scopes: both content pickers are in `sn_workspace_core`. The placeholders are in `sn_workspace_core` 4, `sn_agent_workspace` 1 and `sn-itsm-new-record` 1. The extensions are in `sn_agent_workspace` 10, `sn-itsm-new-record` 1 and `sn_itsm_landing` 1. [PDI]

### `sys_ux_page_element_m2m_role` (UX Page Element Permissions)

One row limits one page element to a role or a group. Parent table: `sys_metadata`. Rows: 1, in scope `sn_itsm_landing`. [PDI]

| Field | Label | Type | Reference | Example |
|---|---|---|---|---|
| `sys_ux_page_element_m2m_role.element` | Element | reference | `sys_ux_page_element` | `d287f749232000100e4bc50947bf6596` |
| `sys_ux_page_element_m2m_role.role` | Role | reference | `sys_user_role` | `20803f15870033000e56d61e36cb0b7d` (`sn_incident_read`) |
| `sys_ux_page_element_m2m_role.group` | Group | reference | `sys_user_group` | empty |

### Slot and layout tables

These three tables describe the slots that a legacy component offers. All rows are in scope `sn_workspace_core`. Parent table of each: `sys_metadata`. [PDI]

| Table | Rows | Field | Label | Type | Reference | Mandatory | Default | What it holds | Example |
|---|---|---|---|---|---|---|---|---|---|
| `sys_ux_children` (UX Children Definition) | 10 | `name` | Name | string | | | | Name of the slot set | `children-sn-workspace-header` |
| | | `description` | Description | string | | | | Free text | empty |
| `sys_ux_children_slot` (Children Slot) | 28 | `host` | Host | reference | `sys_ux_children` | yes | | "Configuration which hosts this Slot" | `4f280e9267a0330075e8ebc172415aec` (`children-sn-workspace-header`) |
| | | `name` | Slot name | string | | yes | | Name of the slot | `global-search` |
| | | `description` | Description | translated_text | | | | Free text | `Search box component can go here` |
| `sys_ux_children_layout` (UX Children Layout) | 8 | `host` | Host | reference | `sys_ux_children` | | | The slot set | `ed8d0ad667a0330075e8ebc172415adc` (Container - 2 Up) |
| | | `name` | Name | string | | yes | | Name of the layout | `2 Up - 10/2` |
| | | `type` | Type | choice | | | `rowColumn` | `rowColumn` = Row Column; `predefined` = Predefined; `rule` = Rule | `rowColumn` |
| | | `model` | Model | string | | | | The layout as JSON text | starts `{ "default": { "type": "rowColumn", "root": { "type": "row", "columns"` |
| | | `description` | Description | translated_text | | | | Free text | empty |

Our notes cut the `model` sample after the first keys. [PDI]

### Picker slot tables

| Table | Parent table | Rows | Field | Label | Type | Reference | Mandatory | Default | Example |
|---|---|---|---|---|---|---|---|---|---|
| `sys_ux_lib_content_picker_slot` (UX Content Picker Slot) | `sys_metadata` | 2 | `component` | Component | reference | `sys_ux_lib_component` | yes | | `650e94ce7320330075e8f358caf6a785` (`sn-workspace-content`) |
| | | | `name` | Content Picker Slot | string | | yes | | `content-area` |
| | | | `limit` | Limit | integer | | | `1` | `1` |
| `sys_ux_lib_picker_slot_var` (Picker Slot Variable) | `var_dictionary` | 3 | `model` | Model | reference | `sys_ux_lib_content_picker_slot` | | | `2047a4c27360330075e8f358caf6a7b7` (`content-area`) |

Both picker slots are in scope `sn_workspace_core`. The variables are in `sn_workspace_core` 2 and `sn_agent_workspace` 1. [PDI]

### Legacy event tables

A legacy page has its own event model. An action is a named event of a page. A binding sends the action from one element to another element. [PDI] Chapter 6 covers the events of UI Builder pages, which use other tables.

| Table | Rows | Field | Label | Type | Reference | Mandatory | What it holds | Example |
|---|---|---|---|---|---|---|---|---|
| `sys_ux_page_action` (UX Page Action Registry) | 27 | `name` | Action name | string | | yes | Name of the event | `TAB_SELECTED` |
| | | `page` | Page | reference | `sys_ux_page` | yes | The page that owns the event | not sampled |
| | | `publishers` | Publishers | glide_list | `sys_ux_page_element` | | Elements that send the event | `def5d3d7c33103000dc6914522d3aed0` |
| `sys_ux_page_action_binding` (Action Binding) | 15 | `action` | Action | reference | `sys_ux_page_action` | yes | The event | `2752e5e37331230075e8f358caf6a7a9` (`WORKSPACE_NAV_SELECTED`) |
| | | `publisher` | Action source | reference | `sys_ux_page_element` | | "(Optional) If specified, the Subscriber will only listen for the indicated Action from this source, otherwise will accept the Action from any source" | empty in the sample |
| | | `subscriber` | Subscriber | reference | `sys_ux_page_element` | yes | The element that gets the event | `413ec075c30203000dc6914522d3ae6f` |
| | | `target_prop` | Payload target | reference | `sys_ux_lib_component_prop` | | "(Optional) Action payload will be injected into this Component Property, if specified" | `20cdcb57c33103000dc6914522d3aeef` (`toolbar`) |

Scopes: actions are in `sn_agent_workspace` 25 and `sn_workspace_core` 2. Bindings are in `sn_agent_workspace` 13 and `sn_workspace_core` 2. Parent table of both: `sys_metadata`. [PDI]

### Agent Workspace tables in old exports

A legacy Agent Workspace also has rows in `sys_aw_*` tables. One GitLab app from 2019 shows their fields. [GH] One registry row on the instance names `sys_aw_master_config` in `admin_panel_table`. [PDI]

| Table | Fields seen in the export | Sample values |
|---|---|---|
| `sys_aw_master_config` | `name`, `workspace_url`, `compiled_page`, `compiled_page_registry`, `navigation_type`, `global_search`, `global_search_data`, `search_enabled`, `notifications_enabled`, `user_preference_controls_enabled` | `workspace_url` = `configuration_veri`; `compiled_page` = Workspace Core (`sys_ux_page`); `compiled_page_registry` points to `sys_ux_page_registry`; `navigation_type` = `tab` |
| `sys_aw_module` | `id`, `label`, `icon`, `order`, `type`, `content`, `content_component`, `detail`, `detail_component`, `toolbar_button`, `workspace_config`, `roles`, `hide_until_ready` | `id` = `home`; `icon` = `home-outline`; `type` = `full`; `content` points to a `sys_ux_custom_content_root_elem` row; `content_component` = `sn-workspace-home` |
| `sys_aw_renderer` | `table`, `renderer_type`, `custom_renderer`, `custom_renderer_tag`, `module_flag`, `workspace_config`, `workspace_module` | `table` = `kb_knowledge`; `renderer_type` = `record`; `custom_renderer_tag` = `sn-component-kb-discussion-wrapper` |
| `sys_aw_list_category` | `title`, `order`, `workspace` | |
| `sys_aw_new_menu_item` | `table`, `order`, `workspace_config` | |

The field list comes from the XML files of that app and not from a dictionary. So it may not be complete. [GH] [UNSURE]

The UI Builder model replaced these tables. `sys_ux_list_menu_config`, `sys_ux_list_category` and `sys_ux_list` took the place of the list tables. The record page took the place of the renderer. [GH] A tool that reads an export should see these tables and skip them.

## 3.19 Worked example: the minimal experience

### What we did

We made one experience in UI Builder on the instance dev435256, twice. The first run had the application picker on TT10 Scoped Test (`x_906694_tt10`). The second run had the picker on Global. [TEST]

The steps were:

1. Create > Experience. App shell UI = Workspace App Shell. Roles = `canvas_user`. Landing path = `home`.
2. Open experience.
3. Create new page > Create from scratch instead. Name "Home". No URL parameters. Variant "Home default". No audience. Build responsive. Create.

We added nothing to the page. We never pressed Save. Then we read `sys_update_xml`. [TEST]

### What UI Builder wrote

![Order of the records that UI Builder wrote, and what two later clicks write or delete](../diagrams/ch03-minimal-write-order.svg)

| Step | # | Table | Row | Time (scoped run) |
|---|---|---|---|---|
| Create experience | 1 | `sys_ux_app_config` | UIBM UIB Scoped | 2026-11-27 06:17:59 |
| | 2 | `sys_ux_page_registry` | UIBM UIB Scoped | 06:17:59 |
| | 3 | `sys_security_acl` | `x.906694.uibm-uib-scoped.*` | 06:18:06 |
| | 4 | `sys_security_acl_role` | `canvas_user` | 06:18:07 |
| First open | 5 | `sys_ux_page_property` | `chrome_header` | 06:18:24 |
| | 6 | `sys_ux_page_property` | `chrome_footer` | 06:18:25 |
| Create page | 7 | `sys_ux_screen_type` | Home | 06:19:32 |
| | 8 | `sys_ux_app_route` | Home | 06:19:32 |
| | 9 | `sys_ux_macroponent` | Home default | 06:19:32 |
| | 10 | `sys_ux_screen` | Home default | 06:19:33 |
| | 11 | `sys_uib_screen_test_values` | (no name) | 06:19:33 |

The times are the `sys_created_on` values of the rows. The instance stores them in UTC. 06:17:59 UTC on 2026-11-27 is 23:17:59 on 2026-11-26 in Denver. [TEST] The Global run wrote the same 11 rows in the same tables. [TEST]

UI Builder wrote no row in `sys_ux_registry_m2m_category`, `sys_ux_applicability_m2m_screen`, `sys_ux_screen_condition` or any dynamic route table. [TEST]

All 11 rows went to the "Default" update set of the selected application. [TEST]

The scoped run left one more update set entry. Its table is `ecc_queue_authorization_policy`. The user `system` created the row at 06:18:06, in the same second as the ACL. The row is in scope `global`. Its fields name the scope `sn_uibtk_api` and a `sysevent_script_action` as the initiator. [TEST] The Global run has no such entry. [TEST] The row seems to be a one-time platform side effect of the script that creates the ACL. It is not part of the experience. [UNSURE]

The ACL row and its role row have `sys_created_by` = `system` in both runs. All other rows have `admin`, the user in UI Builder. [TEST]

### Full field values, scoped run

All values below are from the update XML. [TEST] The sys_metadata columns `sys_scope` and `sys_package` hold `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) on every row. The tables leave them out.

**1. `sys_ux_app_config`** `96e1f47183f01310d6401665eeaad33f`

| Field | Value |
|---|---|
| `name` | `UIBM UIB Scoped` |
| `landing_path` | `home` |
| `active` | `true` |
| `disable_auto_reflow` | `false` |
| `encode_query_string` | `false` |
| `custom_icon`, `default_route_type`, `description`, `icon`, `prefetch_limits` | empty |
| `sys_name` | `UIBM UIB Scoped` |
| `sys_update_name` | `sys_ux_app_config_96e1f47183f01310d6401665eeaad33f` |

**2. `sys_ux_page_registry`** `2ae1f47183f01310d6401665eeaad345`

| Field | Value |
|---|---|
| `title` | `UIBM UIB Scoped` |
| `path` | `uibm-uib-scoped` |
| `active` | `true` |
| `root_macroponent` | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `parent_app` | `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell) |
| `admin_panel` | `96e1f47183f01310d6401665eeaad33f` |
| `admin_panel_table` | `sys_ux_app_config` |
| `auth_routes`, `page` | empty |
| `sys_name` | `UIBM UIB Scoped` |
| `sys_update_name` | `sys_ux_page_registry_2ae1f47183f01310d6401665eeaad345` |

**3. `sys_security_acl`** `ccf1f47183f01310d6401665eeaad3f5`

| Field | Value |
|---|---|
| `name` | `x.906694.uibm-uib-scoped.*` |
| `type` | `b9eb8a1b873303002941b53046cb1234` (`ux_route`) |
| `operation` | `read` |
| `active` | `true` |
| `admin_overrides` | `true` |
| `advanced` | `false` |
| `decision_type` | `allow` |
| `local_or_existing` | `Existing` |

**4. `sys_security_acl_role`** `14f1387183f01310d6401665eeaad33a`

| Field | Value |
|---|---|
| `sys_security_acl` | `ccf1f47183f01310d6401665eeaad3f5` (`x.906694.uibm-uib-scoped.*`) |
| `sys_user_role` | `8536f54bc713330072b211d4d8c26080` (`canvas_user`) |
| `sys_name` | `x.906694.uibm-uib-scoped.*.canvas_user` |

**5. `sys_ux_page_property`** `a802b87183f01310d6401665eeaad350`

| Field | Value |
|---|---|
| `name` | `chrome_header` |
| `type` | `json` |
| `page` | `2ae1f47183f01310d6401665eeaad345` (UIBM UIB Scoped) |
| `order` | `1000` |
| `unique_name` | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header` |
| `required_translations` | `[ ]` |
| `sys_domain` | `global` |
| `sys_domain_path` | `global` |
| `choices`, `description`, `route`, `suffix` | empty |
| `value` | the minimal `chrome_header` JSON in section 3.15 |

**6. `sys_ux_page_property`** `7402b87183f01310d6401665eeaad355`

Same as row 5, with `name` = `chrome_footer`, `unique_name` = `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_footer` and `value` = the `chrome_footer` JSON in section 3.15.

**7. `sys_ux_screen_type`** `4142f0b183f01310d6401665eeaad31c`

| Field | Value |
|---|---|
| `name` | `Home` |
| `description` | empty |

**8. `sys_ux_app_route`** `0d42f0b183f01310d6401665eeaad321`

| Field | Value |
|---|---|
| `name` | `Home` |
| `route_type` | `home` |
| `app_config` | `96e1f47183f01310d6401665eeaad33f` (UIBM UIB Scoped) |
| `screen_type` | `4142f0b183f01310d6401665eeaad31c` (Home) |
| `parent_macroponent` | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `order` | `0` |
| `interoperable` | `false` |
| `description`, `extension_point`, `fields`, `icon`, `optional_parameters`, `parent_macroponent_composition_element_id` | empty |

**9. `sys_ux_macroponent`** `8942f0b183f01310d6401665eeaad34d`

| Field | Value |
|---|---|
| `name` | `Home default` |
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` (Page Template) |
| `schema_version` | `1.0.0` |
| `disable_auto_reflow` | `false` |
| `props` | `[]` |
| `required_translations` | `[]` |
| `style_config` | `{}` |
| `keyboard_shortcuts` | `{}` |
| `form_factors` | `{"custom_ff_1": {"max-width": 640, "reference": "macroponent"}}` |
| `layout` | see below |

```json
{
    "default": {
        "children": null, "items": [], "root": null, "rules": null,
        "styles": { "flex-direction": "column" },
        "templateId": "5832fd4d53c31010e6bcddeeff7b12db",
        "type": "flex"
    },
    "queries": [
        { "layout": { "items": [],
                      "styles": { "flex-direction": "column", "height": "auto", "min-width": null },
                      "type": "flex" },
          "queryId": "custom_ff_1" }
    ],
    "version": "3.1.0"
}
```

Chapter 4 explains these fields. The dump lists no `composition`, `data` or `state_properties` value for this row. [TEST]

**10. `sys_ux_screen`** `5142f0b183f01310d6401665eeaad38d`

| Field | Value |
|---|---|
| `name` | `Home default` |
| `screen_type` | `4142f0b183f01310d6401665eeaad31c` (Home) |
| `app_config` | `96e1f47183f01310d6401665eeaad33f` (UIBM UIB Scoped) |
| `macroponent` | `8942f0b183f01310d6401665eeaad34d` (Home default) |
| `parent_macroponent` | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `order` | `0` |
| `active` | `true` |
| `disable_auto_reflow` | `true` |
| `disable_interoperable` | `false` |
| `required_translations` | `[ ]` |
| `sys_domain` | `global` |
| `sys_domain_path` | `/` |
| `description`, `event_mappings`, `rollback_screen`, `screen_condition`, `sys_overrides` | empty |
| `macroponent_config` | the seven-key JSON in section 3.12 |

**11. `sys_uib_screen_test_values`** `9142f0b183f01310d6401665eeaad396`

| Field | Value |
|---|---|
| `screen` | `5142f0b183f01310d6401665eeaad38d` (Home default) |
| `macroponent`, `macroponent_config`, `sys_name` | empty |

### Differences in the Global run

| Item | Scoped run | Global run |
|---|---|---|
| `sys_scope` and `sys_package` | `8d3077db83e41310d6401665eeaad336` | `global` |
| `sys_ux_page_registry.path` | `uibm-uib-scoped` | `uibm-uib-global` |
| URL | `/x/906694/uibm-uib-scoped/` | `/now/uibm-uib-global/` |
| `sys_security_acl.name` | `x.906694.uibm-uib-scoped.*` | `now.uibm-uib-global.*` |
| `sys_ux_page_property.unique_name` | starts `x_906694_tt10.` | starts `global.` |
| Record sys_ids | as above | registry `aea27cf183f01310d6401665eeaad3a8`, app config `e2a27cf183f01310d6401665eeaad3a4`, route `62d2b43583f01310d6401665eeaad353`, collection `aad2b43583f01310d6401665eeaad303`, screen `7ad2b43583f01310d6401665eeaad36e`, macroponent `32d2b43583f01310d6401665eeaad358` |

All other field values are the same. [TEST] In the Global run, `sys_package` is the Global row itself and not a plugin. [TEST] Chapter 14 covers scopes.

The scoped experience opened at `/x/906694/uibm-uib-scoped/home`. The shell loaded and the body said "No content available." [TEST]

This text belongs to an empty page. Test UIBT-04 saw it for a page with no content, before and after a Save. The full text is "No content available. Contact your ServiceNow administrator for more information." [TEST] An experience with no page at all behaves in another way. It redirects to the landing path and shows "Page not found" (tests UIBT-01 and UIBT-03). [TEST] Tests UIBT-01 and UIBT-04 also compared hand-made rows with the rows of this section. All fields were equal apart from names and ids. [TEST]

### The update XML form

The payloads below are the real `sys_update_xml.payload` values of the Global run. [TEST] Line breaks between elements are added here for reading. The stored payload has no line breaks between elements.

Each payload has the same wrapper:

- Root element `record_update` with the attribute `table`.
- For a table with a domain field, the root also has `sys_domain="global"`.
- One child with the table name and `action="INSERT_OR_UPDATE"`.
- Fields in alphabetical order. An empty field is a self-closing element.
- A reference field holds the sys_id as text and the name in the attribute `display_value`.
- Some tables add a second child, `sys_translated_text` with `action="delete_multiple"`.

Files in a source control repository differ in one point. An app that an instance wrote to a repository in late 2025 has one more child per file, `sys_claim`. [GH] Its fields are `claim_owner_scope`, `claim_timestamp`, `metadata_update_name`, `previous_claim_app_version`, `previous_claim_name` and `previous_claim_scope`. [GH] Our update set payloads from the instance have no such child. [TEST] The release that added it is not stated in the files. [UNSURE] Chapter 16 covers export forms.

A source control export has no check of references. One exported app holds a screen and a test values row whose collection has no route. It also holds a route whose `app_config` names another experience. [GH] So an import test must check the references itself.

**`sys_ux_page_registry`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update table="sys_ux_page_registry">
<sys_ux_page_registry action="INSERT_OR_UPDATE">
<active>true</active>
<admin_panel>e2a27cf183f01310d6401665eeaad3a4</admin_panel>
<admin_panel_table>sys_ux_app_config</admin_panel_table>
<auth_routes/>
<page/>
<parent_app display_value="Unified Navigation app shell">c86a62e2c7022010099a308dc7c26022</parent_app>
<path>uibm-uib-global</path>
<root_macroponent display_value="Workspace App Shell">c276387cc331101080d6d3658940ddd2</root_macroponent>
<sys_class_name>sys_ux_page_registry</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:21:16</sys_created_on>
<sys_id>aea27cf183f01310d6401665eeaad3a8</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>UIBM UIB Global</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_page_registry_aea27cf183f01310d6401665eeaad3a8</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:21:16</sys_updated_on>
<title>UIBM UIB Global</title>
</sys_ux_page_registry>
</record_update>
```

This payload has no `sys_translated_text` child. [TEST]

**`sys_ux_app_config`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update table="sys_ux_app_config">
<sys_ux_app_config action="INSERT_OR_UPDATE">
<active>true</active>
<custom_icon/>
<default_route_type/>
<description/>
<disable_auto_reflow>false</disable_auto_reflow>
<encode_query_string>false</encode_query_string>
<icon/>
<landing_path>home</landing_path>
<name>UIBM UIB Global</name>
<prefetch_limits/>
<sys_class_name>sys_ux_app_config</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:21:16</sys_created_on>
<sys_id>e2a27cf183f01310d6401665eeaad3a4</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>UIBM UIB Global</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_app_config_e2a27cf183f01310d6401665eeaad3a4</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:21:16</sys_updated_on>
</sys_ux_app_config>
<sys_translated_text action="delete_multiple" query="documentkey=e2a27cf183f01310d6401665eeaad3a4"/>
</record_update>
```

**`sys_ux_page_property`** (`chrome_header`)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update sys_domain="global" table="sys_ux_page_property">
<sys_ux_page_property action="INSERT_OR_UPDATE">
<choices/>
<description/>
<name>chrome_header</name>
<order>1000</order>
<page display_value="UIBM UIB Global">aea27cf183f01310d6401665eeaad3a8</page>
<required_translations>[ ]</required_translations>
<route/>
<suffix/>
<sys_class_name>sys_ux_page_property</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:21:28</sys_created_on>
<sys_domain>global</sys_domain>
<sys_domain_path>global</sys_domain_path>
<sys_id>d9b2703583f01310d6401665eeaad329</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>chrome_header</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_page_property_d9b2703583f01310d6401665eeaad329</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:21:28</sys_updated_on>
<type>json</type>
<unique_name>global.aea27cf183f01310d6401665eeaad3a8.root.global.chrome_header</unique_name>
<value>{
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
}</value>
</sys_ux_page_property>
<sys_translated_text action="delete_multiple" query="documentkey=d9b2703583f01310d6401665eeaad329"/>
</record_update>
```

The JSON sits in the element as plain text, with its own line breaks and four-space indents. [TEST]

**`sys_ux_screen_type`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update table="sys_ux_screen_type">
<sys_ux_screen_type action="INSERT_OR_UPDATE">
<description/>
<name>Home</name>
<sys_class_name>sys_ux_screen_type</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:22:06</sys_created_on>
<sys_id>aad2b43583f01310d6401665eeaad303</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>Home</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_screen_type_aad2b43583f01310d6401665eeaad303</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:22:06</sys_updated_on>
</sys_ux_screen_type>
<sys_translated_text action="delete_multiple" query="documentkey=aad2b43583f01310d6401665eeaad303"/>
</record_update>
```

**`sys_ux_app_route`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update table="sys_ux_app_route">
<sys_ux_app_route action="INSERT_OR_UPDATE">
<app_config display_value="UIBM UIB Global">e2a27cf183f01310d6401665eeaad3a4</app_config>
<description/>
<extension_point/>
<fields/>
<icon/>
<interoperable>false</interoperable>
<name>Home</name>
<optional_parameters/>
<order>0</order>
<parent_macroponent display_value="Workspace App Shell">c276387cc331101080d6d3658940ddd2</parent_macroponent>
<parent_macroponent_composition_element_id/>
<route_type>home</route_type>
<screen_type display_value="Home">aad2b43583f01310d6401665eeaad303</screen_type>
<sys_class_name>sys_ux_app_route</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:22:06</sys_created_on>
<sys_id>62d2b43583f01310d6401665eeaad353</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>Home</sys_name>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_app_route_62d2b43583f01310d6401665eeaad353</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:22:06</sys_updated_on>
</sys_ux_app_route>
<sys_translated_text action="delete_multiple" query="documentkey=62d2b43583f01310d6401665eeaad353"/>
</record_update>
```

**`sys_ux_screen`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update sys_domain="global" table="sys_ux_screen">
<sys_ux_screen action="INSERT_OR_UPDATE">
<active>true</active>
<app_config display_value="UIBM UIB Global">e2a27cf183f01310d6401665eeaad3a4</app_config>
<description/>
<disable_auto_reflow>true</disable_auto_reflow>
<disable_interoperable>false</disable_interoperable>
<event_mappings/>
<macroponent display_value="Home default">32d2b43583f01310d6401665eeaad358</macroponent>
<macroponent_config>{
    "bare": {
        "type": "JSON_LITERAL",
        "value": true
    },
    "headerLevel": {
        "type": "JSON_LITERAL",
        "value": "1"
    },
    "headingOnlyVisibleToScreenReaders": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "interceptNotifications": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "label": {
        "type": "JSON_LITERAL",
        "value": ""
    },
    "propagateNotifications": {
        "type": "JSON_LITERAL",
        "value": false
    },
    "scrollable": {
        "type": "JSON_LITERAL",
        "value": "y"
    }
}</macroponent_config>
<name>Home default</name>
<order>0</order>
<parent_macroponent display_value="Workspace App Shell">c276387cc331101080d6d3658940ddd2</parent_macroponent>
<required_translations>[ ]</required_translations>
<rollback_screen/>
<screen_condition/>
<screen_type display_value="Home">aad2b43583f01310d6401665eeaad303</screen_type>
<sys_class_name>sys_ux_screen</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:22:06</sys_created_on>
<sys_domain>global</sys_domain>
<sys_domain_path>/</sys_domain_path>
<sys_id>7ad2b43583f01310d6401665eeaad36e</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name>Home default</sys_name>
<sys_overrides/>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_ux_screen_7ad2b43583f01310d6401665eeaad36e</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:22:06</sys_updated_on>
</sys_ux_screen>
<sys_translated_text action="delete_multiple" query="documentkey=7ad2b43583f01310d6401665eeaad36e"/>
</record_update>
```

**`sys_uib_screen_test_values`**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<record_update table="sys_uib_screen_test_values">
<sys_uib_screen_test_values action="INSERT_OR_UPDATE">
<macroponent/>
<macroponent_config/>
<screen display_value="Home default">7ad2b43583f01310d6401665eeaad36e</screen>
<sys_class_name>sys_uib_screen_test_values</sys_class_name>
<sys_created_by>admin</sys_created_by>
<sys_created_on>2026-11-27 06:22:06</sys_created_on>
<sys_id>3ad2b43583f01310d6401665eeaad374</sys_id>
<sys_mod_count>0</sys_mod_count>
<sys_name/>
<sys_package display_value="Global" source="global">global</sys_package>
<sys_policy/>
<sys_scope display_value="Global">global</sys_scope>
<sys_update_name>sys_uib_screen_test_values_3ad2b43583f01310d6401665eeaad374</sys_update_name>
<sys_updated_by>admin</sys_updated_by>
<sys_updated_on>2026-11-27 06:22:06</sys_updated_on>
</sys_uib_screen_test_values>
</record_update>
```

This payload has no `sys_translated_text` child. [TEST]

### Which payloads carry the `sys_translated_text` child

| Table | `sys_domain` attribute on the root | `sys_translated_text` child | Source |
|---|---|---|---|
| `sys_ux_page_registry` | no | no | [TEST] |
| `sys_ux_app_config` | no | yes | [TEST] |
| `sys_ux_page_property` | yes | yes | [TEST] |
| `sys_ux_screen_type` | no | yes | [TEST] |
| `sys_ux_app_route` | no | yes | [TEST] |
| `sys_ux_screen` | yes | yes | [TEST] |
| `sys_uib_screen_test_values` | no | no | [TEST] |
| `sys_ux_macroponent` | no | yes | [TEST] |
| `sys_security_acl` | no | no | [TEST] |
| `sys_security_acl_role` | no | no | [TEST] |
| `sys_ux_applicability` | yes | no (2 of 2 payloads that the platform wrote; UIBT-130) | [SHARE] [PDI] |

Share files agree: the child follows every `sys_ux_screen`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_page_property` and `sys_ux_app_config` payload. [SHARE] An earlier text said: the tables with the child are the ones with a translated field. That was too wide. Read-only case UIBT-130 found the rule. [PDI]

The case read all 3,351 `sys_update_xml` rows of dev435256. It counted only payloads that the platform wrote. The rule is the field type:

- The child is there when the table has a field of type `translated_text` or `translated_html`.
- A field of an ancestor table counts too. `sys_ux_data_broker_transform` gets the child from `sys_ux_data_broker.description`.
- A field of type `translated_field` alone does not add the child. `sys_ux_page_registry.title` is `translated_field`. So 0 of 48 registry payloads have the child.
- The content of the record does not matter. The child is there with an empty `description`, and on `DELETE` rows too.

Counts: 154 of 154 `sys_ux_macroponent` payloads have the child, and 151 of 151 `sys_ux_screen` payloads. [PDI] One table does not fit: `sn_sow_cfg_stg`. It has a `translated_text` field, and its 2 payloads have no child. An upgrade wrote both rows. [PDI] The full count table is in section 16.4.5.

In the `sys_update_xml` row, `name` equals `sys_update_name`, `action` is `INSERT_OR_UPDATE`, and `type` is the table label, such as "UX Application" or "UX App Route". [TEST]

## 3.20 Rules for a writer of these records

This section turns the evidence into rules for a tool that writes update set XML. Each rule names its evidence.

### The smallest set that works

The 11 rows of section 3.19 give an experience that opens with an empty page. [TEST] The 7 skeleton rows are: one `sys_ux_app_config`, one `sys_ux_page_registry`, two `sys_ux_page_property`, one `sys_ux_screen_type`, one `sys_ux_app_route` and one `sys_ux_screen`. The other rows are one page macroponent, one ACL with its role row, and one test values row.

A smaller set works. We imported 10 hand-made rows: the 11 rows without the test values row. The experience ran and opened in UI Builder. [TEST] Chapter 18, section 18.2.1, lists the rows. The experience also opens without the page properties (test UIBT-103). [TEST] It ran and opened in UI Builder on the Workspace App Shell and on the Portal App Shell. So the smallest set is 6 rows: the 7 skeleton rows without the two page properties, plus the page macroponent. The first visit in UI Builder then adds the two default rows by itself. [TEST] Two Share projects ship no page property at all. [SHARE]

An update set commit applies no dictionary default (test UIBT-104). [TEST] A writer of update set XML must write every field. Without `sys_ux_page_registry.active`, `sys_ux_app_config.active` and `sys_ux_screen.active` the fields read `false`, and the experience shows "Page not found". Chapter 18, section 18.8.1 has the table.

### Per page

Each extra page needs one `sys_ux_app_route`, one `sys_ux_screen_type`, one `sys_ux_screen` and one page macroponent. [TEST] [SHARE] Each extra variant of a page needs one more `sys_ux_screen` and one more page macroponent. A screen can also reuse a platform page. [SHARE]

### Record set per builder step

The table lists what UI Builder wrote for each step. A writer of records can use it as the expected output of that step.

| Step | Rows | Evidence |
|---|---|---|
| Create an experience | `sys_ux_app_config`, `sys_ux_page_registry`; then one `sys_security_acl` of type `ux_route` (in Global: `now.<path>.*`) and one `sys_security_acl_role`, both by `system`. No page property row. | [TEST] [GH] |
| First open of the experience | `sys_ux_page_property` `chrome_header` and `chrome_footer` | [TEST] |
| Create a page from scratch | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values`; one `sys_uib_search_facet_item_m2m_element` row when the Type is not None; no ACL (test UIBS-03) | [TEST] [GH] |
| Create a page from a template with "Copy contents of the page" | The five rows above, plus the client scripts, the add-on event mappings and the nested routes of the template | [GH] |
| Create a variant | `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` | [GH] |
| Duplicate a variant | `sys_ux_screen`, `sys_ux_macroponent`, `sys_uib_screen_test_values`; the copy keeps the `order` (test UIBS-15) | [TEST] |
| Rename a variant | UPDATE `sys_ux_screen.name` and `sys_ux_macroponent.name` (test UIBS-15) | [TEST] |
| Delete a variant | Delete records for `sys_ux_screen` and `sys_ux_macroponent` (test UIBS-15). One export also shows the test values row. | [TEST] [GH] |
| Rename a page, change its URL path or add a parameter | UPDATE `sys_ux_app_route` only: `name`, `route_type`, `fields` (test UIBS-15) | [TEST] |
| Delete a page | DELETE `sys_ux_app_route` only. The screen collection, the screen and the macroponent stay as orphans (test UIBS-15). | [TEST] |
| Add an audience to a variant | `sys_ux_applicability_m2m_screen`; a change of the audience updates the same row (test UIBS-15) | [TEST] [GH] |
| Experience settings: Title, Description, Landing path, URL path | `sys_ux_page_registry.title`; `sys_ux_app_config.description`; `sys_ux_app_config.landing_path` = the `route_type` of the picked page; `sys_ux_page_registry.path` (test UIBS-12) | [TEST] |
| Manage performance settings > Loading | one `sys_ux_screen_attrs` row for the variant (test UIBS-19) | [TEST] |
| First Save of Experience settings | `sys_ux_page_property` `alert_auto_dismiss_config`, `auto_expand_now_alert_message`, `globalSearchDataConfigId`; updates of `chrome_header` and `chrome_footer` (test B1-16) | [TEST] |
| Save the first side navigation item in Experience settings | `sys_ux_page_property` `chrome_toolbar`, `type` = `json` (test B1-16) | [TEST] [GH] |
| Every Save of Experience settings | Only when the `m2m_app_config_theme` row has an empty `theme`: delete of the row and insert of a new row with an empty `theme` (test B1-16). A row that holds a theme stays as it is (test UIBT-F1). | [TEST] |
| Add the experience to the Workspaces menu (classic form) | `sys_ux_registry_m2m_category` | [GH] |

Chapters 5 and 6 describe the client script and event mapping rows of the template copy.

### A warning about the component deploy tool

The command line tool for custom components can delete page rows. Its `deploy` command has the option `--force`. With that option, the tool deletes every `sys_ux_macroponent` row in the target scope that is not part of the component build. [NPM] A page is a `sys_ux_macroponent` row. So a forced deploy into a scope with UI Builder pages deletes the pages. A test on dev435256 proved the delete with a live page variant. [TEST] The `sys_ux_screen` row stays, and its `sys_ux_screen.macroponent` field is then empty. [TEST] The row keeps `active` = true and its `order`. [TEST] The runtime skips such a screen and shows the next variant, with no error. [TEST] The tool does not write any table of this chapter. [NPM] Keep components and experiences in different scopes. Chapter 12 describes the tool.

### Reference rules

1. `sys_ux_page_registry.admin_panel` = the app configuration sys_id. `admin_panel_table` = `sys_ux_app_config`. [TEST]
2. `sys_ux_app_route.app_config` and `sys_ux_screen.app_config` = the same app configuration. [TEST]
3. `sys_ux_app_route.screen_type` and `sys_ux_screen.screen_type` = the same screen collection. [TEST]
4. For a top-level page, `sys_ux_app_route.parent_macroponent` and `sys_ux_screen.parent_macroponent` = the same macroponent. It equals `sys_ux_page_registry.root_macroponent`. [TEST] A nested page is the exception. There the route names the parent page. The screen can name the parent page or the app shell: both work (tests UIBT-12 and UIBT-117). Write the parent page, as UI Builder does. [TEST]
5. `sys_ux_app_config.landing_path` = the `route_type` of one route of the experience. [TEST] [GH]
6. Every `route` value inside `chrome_toolbar`, `chrome_tab` and `featureRoutes` = a `route_type` of the experience. [PDI] [GH]
7. Every name in `sys_ux_app_route.fields` and `optional_parameters` = a prop name of the page macroponent. [GH] [SHARE]
8. Every key in `sys_ux_screen.screen_condition` = a name in `sys_ux_app_route.fields`, or `parent.<name>`, or `__script_data__.<namespace>.<key>`. [PDI]
9. Always send `sys_ux_page_registry.parent_app` on an insert. For a workspace it is `c86a62e2c7022010099a308dc7c26022`. An insert with no value stores "UXR Base Unified App", and the page then has no frame and no styles (test UIBT-63). [TEST]
10. To get an empty `parent_app` through the Table API, insert the row and then PATCH the field to empty. The rule "Enforce default parent app on creation" runs on insert only (test UIBT-63). [TEST]
11. Choose `sys_ux_page_registry.root_macroponent` before the insert. An update is refused with HTTP 403 when `admin_panel_table` is `sys_ux_app_config` (test UIBT-63). [TEST]
12. Write one `sys_ux_page_registry` row for each `sys_ux_app_config` row. The rule "Disallow >1 page registries per UX App" stops a second row on a Table API insert with HTTP 403 (test UIBT-138). [TEST] Keep `path` at 2 parts or fewer. The rule "Check base url path depth" refuses 3 parts (test UIBT-138). [TEST] An update set commit runs neither rule, so the generator must check both itself (test UIBT-201). [TEST] Write only the `route_type` in `landing_path`. A full path lands on "Page not found" (test UIBT-138). [TEST]

### Stable platform sys_ids

These sys_ids are the same on our instance and in exported apps from other instances. [PDI] [GH] [SHARE]

| Record | Table | sys_id |
|---|---|---|
| Workspace App Shell | `sys_ux_macroponent` | `c276387cc331101080d6d3658940ddd2` |
| UXR Base Experience Shell | `sys_ux_macroponent` | `76a83a645b122010b913030a1d81c780` |
| Portal App Shell (Deprecated); exported apps show it as "Portal App Shell" | `sys_ux_macroponent` | `b66bf1075b31101016fd7c1bf481c7a7` |
| Portal App Shell, scope `sn_app_shell_aw`; seen on our instance only [PDI] | `sys_ux_macroponent` | `1e3d29d9ff9c321033b2ffffffffffa2` |
| Page Template | `sys_ux_macroponent` | `19be392623033300f4b4c50947bf65ba` |
| Unified Navigation app shell | `sys_ux_app` | `c86a62e2c7022010099a308dc7c26022` |
| Workspace | `sys_ux_experience_category` | `afb4e3e173322010f0ca1e666bf6a726` |
| `ux_route` | `sys_security_type` (the record behind `sys_security_acl.type`) [PDI] | `b9eb8a1b873303002941b53046cb1234` |
| `sn_canvas_core.NAV_ITEM_SELECTED` | `sys_ux_event` | `8b82bf18e5276c8e423b6e4e0889b463` |

The table of the `ux_route` record is `sys_security_type`. [PDI] The field `sys_security_acl.type` is a reference to that table (read-only case UIBT-135). The row has `sys_name` = `ux_route` and is in Global. The script include `sn_uibtk_api.BuilderToolkitConstants` holds the same sys_id as `UX_ROUTE_ACL_TYPE_ID`. [PDI]

### Scope rules

- The URL prefix follows the scope string. A writer must compute the ACL name from it: `now.<path>.*` for global, `x.<vendor>.<path>.*` for an `x_` scope. [TEST] [SHARE] A second exported app fits: scope `x_1183263_servic_0` has the ACL `x.1183263.cafteria-management-workspace.*`. [GH]
- The rule has one exception. A scope that starts `x_sn_` or `x_snc_` gets `now` by the business rule on the instance. One Share file does not fit that exception. [PDI] [SHARE] [UNSURE] Chapter 18, section 18.7.8, gives the full rule in four steps.
- An `sn_` store scope gets `now.<path>.*`. [PDI]
- `sys_ux_page_property.unique_name` starts with the scope string. [TEST]
- A named app in global scope uses `/now/` and has its own `sys_scope` sys_id. [TEST]
- An experience in an `x_` scope does not open under `/now/`. The URL `/now/uibm-scoped/home` gave "The page you are looking for could not be found." The URL `/x/906694/uibm-scoped/home` worked. [TEST]
- The Fluent `Workspace()` function creates no ACL. [TEST] UI Builder creates one `ux_route` ACL per experience. [TEST] Chapter 15 covers the effect.
- An experience with no route ACL of its own is not open to every logged-in user. The two `ux_route` ACLs named `*` decide, so the user needs `canvas_user` or one of three App Engine Studio roles. A specific ACL `now.<path>.*` wins over `*`. A refusal is HTTP 200 with the title "Access Denied" (test UIBT-09, section 15.4.9). [TEST]

### Test cases that this chapter supports

| Case | Records to write | How to check |
|---|---|---|
| Empty experience with one page | The 11 rows of 3.19 | Open the URL; the shell loads |
| Page with required parameters | Route with `fields`; page props with the same names | URL with the values as path segments opens the page |
| Page with optional parameters | Route with `optional_parameters` | URL with `/params/<name>/<value>` passes the value |
| Variant by condition | Second screen with `screen_condition` and a lower `order` | The matching URL shows the second variant |
| Variant by audience | Second screen, one `sys_ux_applicability`, one `sys_ux_applicability_m2m_screen` | A user with the role sees the second variant. Tested in UIBT-07: PASS. |
| Scripted variant condition | One `sys_ux_screen_condition` with `scripted_condition=true` | The script result decides |
| Collection script | One `sys_ux_screen_type_condition_script`; a screen condition on `__script_data__` | The returned key selects the variant |
| Nested route in a viewport | Route with `parent_macroponent` = a page and the element id of its viewport; screen with `parent_macroponent` = the parent page or the app shell (tests UIBT-12 and UIBT-117) | The sub page shows inside the parent, after a load handler |
| Tab order | Several nested routes with different `order` | Tabs show in that order |
| Workspace menu entry | One `sys_ux_registry_m2m_category` row | The experience shows in the Workspaces menu after a new login |
| Side navigation | `chrome_toolbar` of type `json` | Buttons show and open their routes |
| Tabs | `chrome_tab` of type `json` | The tab bar and the "+" menu show |
| Route-level property | Second `chrome_header` row with `route` set | The header differs on that page |
| Dynamic route | `routeConfigId`, one config row, one mapping row | A click on a record of the table opens the mapped route |
| Shared route | Route with `interoperable=true`; one `sys_ux_interoperable_route` | The page opens inside the target experience |
| New variant | One more `sys_ux_screen`, page macroponent and `sys_uib_screen_test_values` on the same `screen_type` | UI Builder lists two variants of one page |
| Two variants, one role each | Two screens at order 0, two `sys_ux_applicability`, two `sys_ux_applicability_m2m_screen` | Each role sees its own variant |
| Deleted variant | Delete records for the screen, its macroponent and its test values row | The route and the collection stay; the page still opens |
| Reference check of an export | Any set of files | Every `screen_type` has a route; every `app_config` is the app configuration of the experience or empty on a nested route |

The exported Cafeteria Management app gives real expected values for ten such cases, from "create a workspace" to "delete a variant". [GH] The note `notes/github/cafeteria-app.md` lists them with the ids CAF-01 to CAF-10.

## 3.21 Open questions

| # | Question | Why it is open |
|---|---|---|
| 1 | How do `order`, audiences and conditions combine when several variants match? | PARTLY ANSWERED [TEST]: a matching condition ranks above `order`, and the lowest order wins inside each group. See section 3.12. Audiences are not tested. [UNSURE] |
| 2 | Is `sys_ux_applicability_m2m_screen.order` the audience Order of the documentation? | [DOC] says "The lower the number the higher the priority" and names no field. |
| 3 | What do `sys_ux_app_config.default_route_type`, `prefetch_limits` and `encode_query_string` do? | Empty or `false` on every row read. PARTLY ANSWERED [TEST]: `default_route_type` and `prefetch_limits` are stored and sent to the client, and showed no effect in five cases (test UIBT-138). [UNSURE] |
| 4 | What does `sys_ux_page_property.suffix` do? | Speakers fill it; UI Builder leaves it empty. |
| 5 | Does `sys_ux_page_property.unique_name` need a value? | Rows from the Fluent SDK have none and work. Imported rows with none work too. [TEST] PARTLY ANSWERED [TEST]: rows with an empty value gave the menu, the search box and the footer, and UI Builder used them (test UIBT-103). The field is also not unique. Route-level properties are not tested. [UNSURE] |
| 6 | What does the `.global` part of `unique_name` mean? | Closed. It is the `sys_domain` value. The business rule script shows it. [PDI] See Chapter 18, section 18.7.5. |
| 7 | How does the platform resolve a route with an element id and no parent macroponent? | ANSWERED [TEST] for `contextual_sidebar`: it does not. Such a route shows nothing (test UIBT-117). The two SOW routes name a parent sys_id that no row has. For `modalContainerViewport`, test UIBW-10 showed one thing: a page whose only route has this element id still renders in the main content, and UI Builder hides it from the page list. ANSWERED [TEST] for a modal open by test UIBT-205: a route with an empty or dangling parent does not open in the modal. The route must name the page that holds the viewport (section 3.8). |
| 8 | What does the runtime do with `sys_ux_dependent_route`? | ANSWERED [TEST] as far as a test can see: nothing. A row alone does not make the linked page reachable in the target experience (test UIBT-150). A click from the shared page to the linked page gave no visible navigation, with and without the row (test UIBT-205, section 3.9). |
| 9 | Why did UI Builder write `disable_auto_reflow` = `true` on the new screen? | ANSWERED [TEST]: "Build responsive" writes `true`, and "Build without responsive" writes `false` (test UIBS-03). See section 3.12. |
| 10 | What decides the `sys_translated_text` child in the update XML? | ANSWERED [PDI] (UIBT-130): a field of type `translated_text` or `translated_html` on the table or an ancestor. `sys_ux_page_registry.title` is `translated_field`, which does not count. See section 3.19. |
| 11 | Does a URL accept an optional parameter name in both kebab case and camelCase? | [DOC] shows both forms; [SHARE] shows kebab case. Test UIBT-05 used a name of one word, so it does not answer this. ANSWERED [TEST] by test UIBT-121: yes, both forms work (section 3.8). |
| 12 | What does the platform do with `wbApplicabilityConfigId`? | [GH] holds an audience sys_id; the Fluent SDK writes an app configuration sys_id. |
| 13 | What do the numbers in `chrome_main` mean? | Key names only. |
| 14 | Does the experience open without `chrome_header`, `chrome_footer` or the test values row? | ANSWERED [TEST]: it opens without the test values row. It also opens without the two page properties, on both shells (test UIBT-103). UI Builder adds the two default rows on the first visit. |
| 15 | Which field stores the page Type from the create page dialog? | ANSWERED [TEST]: no field. One `sys_uib_search_facet_item_m2m_element` row links the route to the type item (test UIBS-03). See section 3.8. |
| 16 | Why did the scoped test run also write an `ecc_queue_authorization_policy` row? | Seen once; the Global run has none. |
| 17 | Which rows does a domain override (Create Override) write? | [DOC] describes the action; not tested. |
| 18 | What does a `sys_ux_route_permission` row of type `read` with no user, group or role mean? | One export has such a row. [GH] ANSWERED [TEST] by tests UIBT-142 and UIBT-207: it means no user. On a normal page route the rows have no effect, empty or filled. On a route under "Dashboard viewport" an empty `read` row closes the route row for everyone (section 3.10). Test UIBS-21: a current dashboard writes no such row; its share list is `par_dashboard_permission`. [TEST] |
| 19 | Which builder step writes `sys_ux_route_permission`? | Our reading is "share a user dashboard". Test UIBT-207 confirms what the rows do: they share the route record of a route under "Dashboard viewport". [TEST] The builder step that writes them was not seen. The one row on the instance points at a route that does not exist. [PDI] [UNSURE] |
| 20 | Which variant wins when two variants have the same `order` and a user is in both audiences? | One export has this set-up. [GH] ANSWERED [TEST] by test UIBT-109: the variant with the lower `sys_ux_screen.sys_id` (section 3.12). |
| 21 | Does the runtime read `sys_ux_applicability.roles` when `role_names` is empty? | The help text warns against `roles`. One export has only `roles`. [PDI] [GH] ANSWERED [TEST] by test UIBT-115: yes. When both are filled, `role_names` wins (section 3.14). |
| 22 | How does a relay event reach the shell when `sys_ux_screen.event_mappings` is empty? | One exported list page has this form. [GH] PARTLY ANSWERED [TEST]: a page reaches the shell with an empty field when a target names `sn_canvas_core.NAV_ITEM_SELECTED` directly (test UIBT-34). The `api.emit` path of the platform List page is still open. |
| 23 | Does anything check a `chrome_header` value against the Chrome Header Schema in `sys_ux_type`? | Stored values break the schema and still work. [PDI] [TEST] |
| 24 | Does an update set commit fill `sys_ux_page_property.required_translations`? | The platform fills it on a form insert [GH] and on a Table API insert (test UIBT-10). [TEST] ANSWERED [TEST]: a commit does not fill it (test UIBT-104). Write the full list. |
| 25 | Which step deleted the route that left four rows behind in one export? | The files show only the times. [GH] |
| 26 | Why is a Workspace App Shell experience with an empty `parent_app` still served inside the Unified Navigation frame? | Test UIBT-63 saw it, and one stock experience shows the same. No record gives the reason. [UNSURE] |
| 27 | Does the rule "Disallow >1 page registries per UX App" stop a Table API insert or an update set commit? | ANSWERED [TEST]: a Table API insert gets HTTP 403 (test UIBT-138). An update set commit does not run the rule, nor "Check base url path depth" (test UIBT-201, section 3.4). |
