# Appendix C. Glossary

This appendix lists the terms of art, product names, table families, initialisms and UI labels that the chapters use.
The entries are in alphabetical order. The sort ignores code marks and capital letters.
Each meaning comes from the chapters. The evidence for each fact is in the chapter that the last column names.
Where chapters word a term in different ways, the entry says so.
The appendix has 442 entries.

## How to read the columns

| Column | What it holds |
|---|---|
| Term | The exact name. Code style marks a table, a field, a JSON key or a stored value. |
| Plain meaning | One or two short sentences. |
| Main table or place | The table, the field or the tool where you meet the term. Fields are written as table.field. |
| Chapter | The chapters that explain the term. Appendix A lists every field of every UX table. |

## Terms that chapters word differently

The chapters agree on the records. They sometimes differ in the plain wording. These entries carry a note: audience, bundle, controller, data resource, experience, Fluent, parent macroponent, route, simple list, Theme Builder, theme hook, typed value, variant and viewport.
Two entries note a disagreement between sources on a first release: Agent Workspace and Configurable Workspace.

## A

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| ACE | Short for Admin Center Experience. The app shell "ACE Unified Nav App Shell" carries the name. | `sys_ux_macroponent` with `category` = `chrome`; scope `sn_ace` | 2, 14, 17a |
| ACL | Access control list rule. It is a record that allows or denies one operation. | `sys_security_acl`, `sys_security_acl_role` | 5, 13, 14, 15, 16 |
| `Acl()` | The Fluent function that writes an ACL. Its `type` property takes values such as `ux_route`, `ux_page` and `ux_data_broker`. | `sys_security_acl` | 5, 9, 13, 15, 17c |
| action assignment | The name today for a declarative action record. The older name stays in the table name. | `sys_declarative_action_assignment` | 1, 10, 17c |
| action bar | The row of buttons at the top of a workspace form. The page element that renders it has the element id `ui_action_bar`. | Record page; `sys_ux_form_action_layout` | 10, 17c |
| Action Exclusion | A record that removes one action from one table. | `sys_workspace_declarative_action_exclusion` | 9, 10, 17c |
| action model | The kind of place where a declarative action shows. Examples are "Row Action", "Related Records" and "Record Page Tabs". | `sys_declarative_action_model_definition`, `sys_declarative_action_model_field` | 4, 10, 18 |
| add-on event mapping | A record that sends the event of a declarative action to a handled event of a page. It stores the page as "Parent macroponent" and one handled event as "Target event". | `sys_ux_addon_event_mapping` | 6, 10, 16, 17c |
| admin panel | The app configuration that an experience points at. A Quebec video says that UI Builder does not list an experience without one. | `sys_ux_page_registry.admin_panel`, `sys_ux_page_registry.admin_panel_table` | 3, 9, 17a |
| AES | Short for App Engine Studio. | See App Engine Studio | 1 |
| Agent Workspace | The first workspace product. Records drive it, not UI Builder pages. Other names are "legacy workspace" and "classic Workspace". The sources disagree on its first release: Madrid or New York. | `sys_aw_*` tables; `sys_aw_master_config`; path `workspace/agent` | 1, 2, 9 |
| AIUX | The URL prefix (`/aiux/`) and package prefix of Lux. Three ACL types start with `aiux_`. | `sys_security_type` rows `aiux_page`, `aiux_widget`, `aiux_experience` | 1, 15 |
| AIX | A name of Lux in records. Labels such as "AIX Page" and "AIX Widget" carry it. | Table prefix `sys_aix_`; see AIUX and Lux | 1, 10 |
| All menu | The menu in Unified Navigation that shows the classic application navigator. | `sys_app_application`, `sys_app_module` | 11, 17c |
| alternate color palette | A colour set that an admin makes for a theme. The older word was theme "variant". Today "variant" means types such as dark. | Theme Builder; `sys_ux_style` | 1, 11 |
| AMB | Asynchronous Message Bus. It pushes record changes from the server to the browser. | URL `/amb`; data resource "AMB Watcher" | 2, 5, 16 |
| API name | A unique text name of a record. Its form is `<scope string>.<name>`. A page names a component event this way, for example `sn_button.NOW_BUTTON#CLICKED`. | `api_name` fields, for example on `sys_ux_event` and `sys_ux_data_broker` | 5, 6, 7, 12, 14, 18 |
| `api` object | The object that a UI Builder client script gets for the page. Its members include `api.context`, `api.state`, `api.setState`, `api.emit`, `api.data`, `api.item`, `api.elements` and `api.viewports`. | `sys_ux_client_script.script` | 6, 18 |
| app configuration | The settings record of one experience. Routes, screens, themes and cross-experience routes point at it. The registry row points at it through `admin_panel`. | `sys_ux_app_config` (label "UX App Configuration") | 2, 3, 13 |
| App Engine Studio | A guided tool for building applications. It embeds UI Builder. Short form: AES. | Menu **All** > **App Engine** > **App Engine Studio** | 1 |
| app shell | The frame around the pages of an experience: header, menus, tabs. The official glossary calls it "the static elements of a web experience". In records it is a macroponent with `category` = `chrome`. Chapter 1 notes that the record "Unified Navigation app shell" is a `sys_ux_app` row, not a macroponent. | `sys_ux_page_registry.root_macroponent` (label "App Shell UI") | 1, 2, 8, 17a |
| `APP_PROPERTY` | A value type that reads a `sys_ux_app_property` row by name. | `sys_ux_app_property` | 2, 3, 11 |
| `Applicability()` | The Fluent function that writes one audience row. Use `roles` or `roleNames`, not both. | `sys_ux_applicability` | 13, 15 |
| application file | A row in a table that extends `sys_metadata`. The platform tracks it as part of an application. | `sys_metadata` | 4, 10, 14, 16 |
| application menu | A menu of the classic application navigator. The menu for UX records has the name "Now Experience Framework". | `sys_app_application` | 1, 11 |
| application namespace | In a GraphQL data broker, the scope name in camel case with no underscores. A binding names it before the schema namespace. | Output address of a GraphQL data broker | 5 |
| application scope | See scope. | `sys_scope` | 14 |
| asset | A built JavaScript file of a component. `sys_ux_lib_asset` is the newer store. `sys_ux_lib_source_script` is the older store. A theme asset is a different thing: one font or one image of a theme. | `sys_ux_lib_asset` (label "UX Asset"), `sys_ux_lib_component_m2m_asset`; `sys_ux_theme_asset` | 7, 11, 12, 13, 16 |
| ATF | Automated Test Framework. It is the test tool of the platform. Components offer test functions to it. | `sys_ux_atf_action`, `atf_input_variable` | 16, 17c |
| ATF page inspector | A panel of the Automated Test Framework (ATF). It lists the components of a page that a test can use. A user preference turns it on. The page then loads inside the wrapper page `$atf_page_inspector.do`. | `sys_user_preference` rows `glide.atf_inspector.enabled` and `glide.atf_inspector.switch.on` | 16 |
| attachment API | The standard REST interface for files, under `/api/now/attachment`. The component deploy uses it. | `snc ui-component deploy` | 12, 13, 16, 18 |
| attachments panel | The drop zone for files in a configurable workspace. The whole page is not a drop zone. | Side panel action `attachments`; `sys_declarative_action_assignment` | 9, 17c |
| audience | A rule that limits a variant, a list or a layout to some users. Chapters word it in three ways: a rule on roles and user criteria (chapter 2), a row that names roles (chapter 9), and a named set of users (chapter 15). The older word is "applicability". | `sys_ux_applicability` (label "Audience"), `sys_ux_applicability_m2m_screen`, `sys_ux_applicability_m2m_list`, `sys_ux_applicability_m2m_layout` | 1, 2, 3, 8, 9, 15 |
| auto reflow | A stacked layout for a narrow or zoomed window. It is the other answer to **Build responsive** in the create page dialog. Three switches turn it off: the system property `glide.ux.autoreflow.disable`, the flag "Disable Auto Reflow" on an experience, and the same flag on one page. For the rows inside a modal the flag of the macroponent counts too. | `sys_ux_app_config.disable_auto_reflow`, `sys_ux_screen.disable_auto_reflow`, `sys_ux_macroponent.disable_auto_reflow`; rules in `sys_ux_auto_reflow_rule` | 3, 4, 7, 16, 17a |
| auto reflow rule | A row that gives one component new values below a screen width. ServiceNow ships the rows. The 18 rows on the PDI point to one engine row. | `sys_ux_auto_reflow_rule`, `sys_ux_auto_reflow_engine` | 4, 7, 16 |
| AWA | Advanced Work Assignment. It is the product that sends work items to an agent inbox. | Workspace inbox | 9 |

## B

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| banner announcement | A message bar above the header. | `sys_ux_banner_announcement`, `sys_ux_banner_announcement_config`, `sys_ux_m2m_banner_announcement` | 9, 11, 17c |
| base version (of UI Builder) | The UI Builder version that ships with a family release. Its number has the form `<family>.0.x`, for example 26.0.35 for Xanadu. The Store releases follow it. | `sys_store_app.version` | 1, 16 |
| batch (update set) | A parent update set with child update sets. | `sys_update_set` | 16 |
| behavior | In a custom component, a reusable object with `name`, `properties`, `actionHandlers` and `eventHandlers`. | Component source code | 12 |
| `BINARY` | A typed value for a comparison or a calculation. It has `left`, `operator` and `right`. | JSON in `sys_ux_macroponent` fields | 4, 5, 7, 17b |
| binding | A link from a property to a value that can change, such as the output of a data resource. | Typed values in `sys_ux_macroponent` JSON | 4, 5, 17b |
| Body | The top element of the content tree in UI Builder. The root nodes of the composition are its children. | `sys_ux_macroponent.composition`, `sys_ux_macroponent.layout` | 6, 7, 17b |
| branding | The logo, the favicon, the colours and the login page. | Theme and asset records; system properties | 11 |
| Breadcrumb App Shell | A shipped app shell with a header, breadcrumb navigation and a primary navigation bar. | `sys_ux_macroponent` `e341e22cc32e2010ea04a5a1d840dd02`, scope `sn_app_shell_aw` | 2, 17a |
| breakpoint | A page width at which the layout changes. A builder can add up to three custom breakpoints. A custom breakpoint applies at its width and below. The breakpoint menu of the editor in UI Builder 30.1.12 has four kinds of entry. They are Default (1281 px and up), Medium (1280 px), Small (500 px) and each custom breakpoint, such as Custom (640 px). [TEST] | `sys_ux_macroponent.form_factors`; `layout.queries`; `styles.queries`; `CLIENT_RESPONSIVE_QUERY` | 4, 7, 16, 17a, 17b, 18 |
| `BROKER_INTERNAL_INPUT_BINDING`, `BROKER_INTERNAL_STATE_BINDING` | Two value types that only composite data brokers use. They live in broker records, not in macroponent records. | `sys_ux_data_broker_composite` | 4, 5 |
| Build responsive | A choice in the create page dialog for a new page from scratch. The page then has a breakpoint selector above the stage. The other answer is auto reflow. Our test page had `disable_auto_reflow` = `true`. | Create page dialog; `sys_ux_screen.disable_auto_reflow` | 3, 4, 7, 16, 17a, 17b, 18 |
| Builder Assistant | The part of UI Builder that lists the issues of a page, such as accessibility issues. Diagnostic rules hold its checks. A developer can dismiss a warning. UI Builder 30.1.12 shows the issues behind an issues badge next to Preview. [TEST] | `sys_ux_diagnostic_rule`, `sys_ux_diagnostic_rule_dismiss` | 16, 17a, 17b |
| Builder Component | The table label of a toolbox entry. See toolbox. | `sys_uib_toolbox_component` | 7, 12, 13 |
| `.builderrc` | A YAML file in a custom component project. It lists archetypes. | Component project | 12 |
| bundle | A packaged set of a controller, member components and event targets. UI Builder adds the set to a page as one unit. Chapter 8 words it as a toolbox entry that adds several parts at once. A modeless dialog comes in as a bundle. | `sys_ux_macroponent` with `category` = `bundle`; `sys_ux_macroponent.bundles`; `sys_uib_bundle_extension` | 4, 7, 8, 17b |
| `bundleLink` | A key on a composition node. It marks the node as a member of a bundle instance. The builder writes `{bundleInstanceId, elementType, originalElementId}`. A data entry and an event target carry the list form `bundleLinks`. [TEST] | `sys_ux_macroponent.composition`; `sys_ux_macroponent.data[].bundleLinks` | 4, 7, 8 |
| business rule | A server script that runs when a record changes. | `sys_script` | 3, 5, 10, 14, 15, 16, 18 |
| BYOUI | A short form in the artifact name "BYOUI Files". The notes read it as "bring your own UI". No source spells it out. Such an artifact links the build output of a UI Page that uses React. | `sn_glider_source_artifact`, `sys_ux_lib_asset` | 1, 13 |

## C

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| cache buster | A value that controls the browser cache of component code. Update sets do not record it. | `sys_ux_asset_cache_buster`, `sys_ux_unified_cache_version` | 7, 16 |
| `cachePolicy` | A key of a data resource instance. It holds a cache rule such as `{"active":true,"policy":"CACHE_ONLY","ttl":60}`. `CACHE_ONLY` is the only `policy` value seen. The builder writes the key for **Activate data policy** in the performance settings. The unit of `ttl` was not measured. [TEST] | `sys_ux_macroponent.data` | 4, 16 |
| Cafeteria app | A small scoped workspace app in a public repository. Its application name is "Cafeteria Management". The book reads its records for comparison and never imports them. | GitHub repository | 2, 3, 4, 5, 8, 9, 10, 14, 16, 17b, 18 |
| Canvas | A word related to the app shell. It is in the names of Store applications such as `sn_canvas_core`, `sn_canvas_chrome` and `sn_canvas_blank`. | Scopes `sn_canvas_*`; event `sn_canvas_core.SCREEN_STATUS_CHANGED` | 1, 6, 15 |
| `canvas_user` | The most common role on `ux_route` ACLs. The role `ui_builder_admin` contains it. It is the role of one of the two `ux_route` ACLs named `*`. So it opens every experience that has no route ACL of its own (test UIBT-09). | `sys_user_role`, scope `sn_canvas_core` | 2, 15 |
| chrome | The frame parts around a page, such as the header and the footer. It is engineer language, not an official term. It stays in record values. | `sys_ux_macroponent.category` = `chrome`; page properties `chrome_header`, `chrome_footer`, `chrome_toolbar`, `chrome_tab`, `chrome_main` | 1, 2, 3, 11, 18 |
| `chrome_preferences` | A page property with an array of user preference names. The app shell loads these user preferences. | `sys_ux_page_property` | 3, 9 |
| `chrome_tab` | A page property of the Workspace App Shell for its tabs. It names the `record` route. | `sys_ux_page_property` | 9, 18 |
| `chrome_toolbar` | A page property that holds an array of buttons for the left icon bar of a workspace. Each button has `routeInfo.route`, which equals a route type. The record form calls it the "L1 Configuration". | `sys_ux_page_property` | 2, 3, 9, 18 |
| classic environment | The documentation term for lists and forms that are not in a workspace. | Classic pages such as `incident_list.do` | 1, 11 |
| `classic` route | The route of the shell experience that wraps a UI16 page in the Next Experience frame. | `sys_ux_app_route` of the Unified Navigation App | 2, 11 |
| classic theme | A UI16 colour theme as variable text. "Polaris Base" is the bridge from classic pages to theme hooks. | `sys_ui_theme`, `sys_ui_base_theme`, `sys_page_theme` | 1, 11, 17c |
| CLI | Command line interface. It is a program that a developer runs by typing commands. | `now-cli`, `snc`, `now-sdk` | 1, 12, 13 |
| client script | A piece of browser JavaScript that a page event runs. It is not inside the page record. | `sys_ux_client_script` | 4, 6, 16, 17b |
| client script include | A reusable block of client code that a client script imports. It is not a server Script Include. Its field "Accessible from" has the default `package_private`. | `sys_ux_client_script_include` | 6, 13, 14, 15 |
| client state parameter | A named value that lives in the browser while the page is open. It belongs to one page. Events and scripts change it. Speakers also say "client state variable" and "scratch pad of the page". | `sys_ux_macroponent.state_properties` | 1, 4, 5, 6, 17b |
| `CLIENT_RESPONSIVE_QUERY` | A typed value that holds one value for each breakpoint. It has `value.default` and `value.queries[]`. Each query names a breakpoint with `queryId`. | JSON in `sys_ux_macroponent` fields | 2, 4, 5, 7, 16, 17a, 17b, 18 |
| `CLIENT_SCRIPT` (target type) | An event handler target that runs a client script. `clientScript.sysId` holds the sys_id of the script. | `targets[].type` in event mappings | 4, 6, 17b |
| `CLIENT_STATE` (data resource type) | The `definition.type` of a data resource whose record is a proxied data broker. | `sys_ux_data_broker_proxy` | 4, 5, 8 |
| `CLIENT_TRANSFORM` | A typed value for a formula function. It has an `operator` and a list of `operands`. | JSON in `sys_ux_macroponent` fields | 4, 5, 17b |
| `CLIENT_TRANSFORM_SCRIPT` | A typed value for a script that returns the value. Two forms occur. | JSON in `sys_ux_macroponent` fields; `sys_ux_client_script` with `type=transform` | 4, 5, 6, 17b |
| collection row | The `sys_dictionary` row that describes a table itself. | `sys_dictionary` | 16 |
| [COMM] | An evidence tag. It marks a post in the ServiceNow Community, a forum or a blog. It is a report by one person, not our test. | The tag table of chapter 0 | 0, 16 |
| component | A building block on a page, for example a button or a list. At run time each component is a custom HTML element with a shadow root. | `sys_ux_macroponent`; `sys_ux_lib_component` | 2, 7, 12 |
| component action | An action that a component publishes. Older custom component sets ship one row per event. | `sys_ux_lib_component_action` | 6, 7, 12 |
| component attribute | One property of a component as a dictionary-style row. Its `name` is `var__m_sys_ux_lib_component_attr_<component sys_id>`. | `sys_ux_lib_component_attr` (label "Component Attribute") | 7, 12, 17c |
| Component Builder | A part of UI Builder that builds components. | UI Builder | 1, 7, 8 |
| Component ID and Component label | The names that UI Builder shows for the stored keys `elementId` and `elementLabel`. The id must be unique in the page. | `sys_ux_macroponent.composition` | 4, 5 |
| composite data broker | A data broker that joins several inner steps. Each inner step is named a driver. Private data brokers are its parts. | `sys_ux_data_broker_composite`; `data_drivers`, `output_properties` | 5, 15, 16, 18 |
| composition | The JSON field that holds the content tree of a page. Each item is a node. A node is one element on the page. | `sys_ux_macroponent.composition` | 2, 4, 7 |
| Concourse | A word inside UI16 records, such as the user preference `use.concourse`. | `sys_user_preference` | 1 |
| conditional renderer | A node that draws content only when a condition is true. Its definition type is `CONDITIONAL`. It has no macroponent row and no toolbox row. | `composition[].definition.type`; key `conditionals` | 4, 7, 17b |
| Conference Notes app | A small workspace from the ServiceNow Dev Program repository `UI-Builder-Conference-Notes-App`. Its scope is `x_snc_bam_you_i_0`. | GitHub repository | 2, 16, 18 |
| Configurable Workspace | A workspace that you can edit in UI Builder. The sources disagree on its first release: Quebec, Rome or San Diego. | `sys_ux_page_registry` with the Workspace App Shell | 1, 9, 17c |
| configuration panel | The right area of the UI Builder editor. It shows the settings of the selected component. | UI Builder editor | 7, 17b |
| content tree | The left area of the UI Builder editor. The Composition field is the JSON of this tree. | UI Builder editor; `sys_ux_macroponent.composition` | 2, 4, 7, 17b |
| `CONTEXT_BINDING` | A typed value that reads the context of the page. The `category` picks the source: `props`, `app` or `session`. | JSON in `sys_ux_macroponent` fields | 3, 4, 6, 8, 17b |
| contextual side panel | The panel on the right of the record page. It has tabs. | Record page | 9, 17c |
| controller | A macroponent with no user interface that holds data and logic for a page (chapter 4). Chapters 5 and 9 call it a data resource that holds data and event logic and manages a group of components. It makes component presets work. | `sys_ux_controller`; `sys_ux_controller.controller_macroponent`; macroponent `category` = `controller` | 4, 5, 8, 9, 17b |
| Coral | The newer default theme. The documents say that Polaris and Coral are fixed base themes. | `sys_ux_theme` | 1, 11 |
| Core UI | The name today for UI16, the older main user interface. | Classic pages | 1 |
| Create Override | The action that makes a deep copy of a page definition for the current domain. | `sys_ux_screen.sys_overrides` | 3, 15, 16 |
| `createCustomElement` | The framework function that defines a custom component. The first argument is the tag name. The second is a config object. | Component source code | 12 |
| Creator Studio | A no-code tool for request-based applications. | Store application | 1 |
| cross-experience route | A route that one experience shares into another experience. | `sys_ux_interoperable_route` (label "UX Cross-experience route"), `sys_ux_m2m_interoperable_route_applicability` | 2, 3, 15, 17a |
| cross-scope privilege | One declared access from one scope to another. | `sys_scope_privilege` | 14, 16, 18 |
| CSS | Cascading Style Sheets. It is the style language of web pages. | Styles on nodes; theme hooks | 4, 7, 11 |
| custom component | A user interface element that a developer writes in code. The developer deploys it with a command-line tool. It then shows in the UI Builder toolbox. | `sys_ux_lib_component`, `sys_ux_macroponent`, `sys_uib_toolbox_component` | 12, 17c |
| Customizations Unchanged | A related list on the form of an upgrade history row. It holds skipped records whose vendor file did not change. Such a row has `changed` false and an empty `resolution_status`. Nothing must be merged. The documents write "Customization Unchanged". [TEST] | `sys_upgrade_history` form; `sys_upgrade_history_log` with `disposition` = 4; counter `skipped_and_not_different` | 16 |
| CVD Red Green | A shipped variant style for accessibility. The Coral theme links it and a dark form of it. The chapters do not spell out CVD. | `sys_ux_style` with `type` = `variant`; `m2m_theme_style` | 11, 17c |

## D

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `da_relay_models` | A list of action models. The macroponent relays client actions of these models as its own dispatched events. | `sys_ux_macroponent.da_relay_models` | 4, 10 |
| `Dashboard()` | The Fluent function that writes a Platform Analytics dashboard row and its child rows. | `par_dashboard` | 9, 13 |
| data broker | The record that defines a data resource. The builder says "data resource". The tables say "data broker". | `sys_ux_data_broker` and its child tables | 1, 2, 5, 13, 15, 16 |
| Data Broker Proxy | The choice label of the macroponent category `client_state_data_broker`. | `sys_ux_macroponent.category` | 4, 5 |
| data resource | The name that UI Builder shows for a source of data on a page. It runs a data broker. Chapter 15 words it more loosely, as a record that brings data to a page. | JSON in `sys_ux_macroponent.data`; `sys_ux_data_broker_*` | 1, 2, 4, 5, 15, 17b |
| data resource instance | One use of a data broker on one page. It is one entry in the `data` array. | `sys_ux_macroponent.data` | 4, 5 |
| `DATA_OUTPUT_BINDING` | A typed value that reads an output of a data resource. The first address part is the `elementId` of the data resource. The rest is a path. | JSON in `sys_ux_macroponent` fields | 4, 5, 7, 8 |
| `DATABROKER_OP` | An event handler target that calls an operation of a data resource or a controller, such as `REFRESH` or `EXECUTE`. | `targets[].type` in event mappings | 4, 5, 6 |
| declarative action | An action that a record defines without page code. The platform renders it as a button in an action bar, as a list action or as a field decorator. The name today is "action assignment". | `sys_declarative_action_assignment` | 1, 5, 8, 10, 17c |
| `definition` (node key) | An object with `id` and `type`. On a component node the `id` is the sys_id of another macroponent. | `composition[].definition`; `data[].definition` | 2, 4, 7 |
| delegated developer | A user who can develop in one application only. | Roles | 15 |
| `dependencies` | A key of a data resource instance. Each key is a name that the controller expects. Each value is the `elementId` of another data entry on the page, for example `{"gform":"record"}`. | `sys_ux_macroponent.data` | 4, 5 |
| `deploy --force` | A deploy option of the component tool. It overwrites existing component records. It also deletes every `sys_ux_macroponent` row of the scope that is not in the build. So pages in that scope are lost. | `snc ui-component deploy` | 8, 12, 13, 14, 15, 16, 18 |
| design system | A set of rules, parts and files for a consistent look. | See Horizon Design System | 1 |
| design token | A named CSS variable for one design value. | Horizon Design System; `sys_ui_style.themed_style` | 13 |
| Developer menu | A menu of the UI Builder editor in the videos. Its items are **Open page definition**, **Variant record**, **View variant collection**, **Duplicate variant** and **Clear UI Builder cache**. On dev435256 the editor has no **Developer** menu. [PDI] Its menu holds **Open related records** with **Open page definition**, **Open variant collection record** and **Open variant record**. [PDI] | UI Builder editor | 16, 17a, 17b |
| diagnostic rule | One check that UI Builder runs on a page. Its script is a function `test(api)`. ServiceNow ships the rows. A separate table stores dismissed warnings. | `sys_ux_diagnostic_rule`, `sys_ux_macroponent_rule`, `sys_ux_diagnostic_rule_dismiss`; scope `sn_uibtk_api` | 4, 16, 17a, 17b, 18 |
| dispatched event | An event that a macroponent sends to its parent. The field is a plain comma list of sys_ids, not JSON. | `sys_ux_macroponent.dispatched_events` (type `glide_list`) | 2, 4, 6, 17b |
| disposition | The field that says what an upgrade or update did with one file. 4 means Skipped: the record was not changed, to keep a customization. 9 means Skipped Error. 10 means Skipped Manual Merge. | `sys_upgrade_history_log.disposition` | 16 |
| dist-tag | A name on npm that points at one version of a package. The package `@servicenow/cli` has one for each family up to Vancouver. | npm | 12 |
| domain separation | A platform feature that uses domain fields on records. Some UX tables carry these fields. A variant in another domain is read only. | `sys_domain`, `sys_domain_path`, `sys_overrides` | 3, 11, 15, 16 |
| dot-walk | A field name that reaches a field of a referenced record with a dot, such as `caller_id.name`. | Field lists and mappings | 5, 13, 14, 17b |
| driver | One inner step of a composite data broker. | `sys_ux_data_broker_composite.data_drivers` | 5 |
| dynamic route | A rule that maps a table and a source component to a route. The page property `routeConfigId` points to it. | `sys_ux_dynamic_route_config` (label "Route Configuration"), `sys_ux_dynamic_route_mapping` (label "Route Mapping") | 2, 3, 9, 16 |

## E

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `EAGER` | The stored value for the read mode "Immediately". The data resource runs on page load, on refresh and when a bound input changes. | `readEvaluationMode` in `sys_ux_macroponent.data` | 4, 5, 16 |
| Edit in original scope | A UI Builder choice that opens a shipped page or component in its own scope. It does not duplicate the page. After the click the banner reads "You are editing in the ... application scope." (test UIBT-83). | UI Builder editor | 14, 17a, 17b |
| `ELEMENT_BINDING` | A typed value that reads a property of another element. App shells use it often. Pages made in UI Builder almost never use it. | JSON in `sys_ux_macroponent` fields | 4, 5, 6, 17b |
| `elementId` | The stored key for the id of a node or of a data resource instance. UI Builder shows it as the "Component ID". | `sys_ux_macroponent.composition`, `sys_ux_macroponent.data` | 4, 5, 7 |
| embeddable | A UX page that another web site shows. | `sys_ux_libuxf_endpoint` (label "Embeddables Endpoint") | 2, 16 |
| encoded query | The ServiceNow text form of a filter, such as `active=true^priority=1`. | Condition fields; `sys_ux_screen.screen_condition` | 3, 5, 10 |
| ES module | A JavaScript file that uses `import` and `export` statements. | Component and UI page builds | 12 |
| EVAM | Entity View Action Mapper. It turns rows from many tables into cards of one shape. A speaker says it was built for mobile first. | `sys_ux_composite_data` (label "EVAM Definition"), `sys_ux_composite_datasource`, `sys_ux_composite_data_template`, `sys_ux_composite_data_template_predicate` | 1, 5, 10, 18 |
| event | A named signal that a component or a page sends. | `sys_ux_event` (label "UX Event") | 2, 4, 6, 7, 17b |
| `EVENT` (target type) | An event handler target that fires another event. Most standard handlers are `EVENT` targets on a platform event. | `targets[].type` in event mappings | 4, 6 |
| event mapping | JSON that links a source event to one or more targets. Each target is one handler. | `eventMappings` on nodes and data entries; `sys_ux_screen.event_mappings`; `sys_ux_macroponent.internal_event_mappings` | 3, 4, 6, 17b |
| `EVENT_PAYLOAD_BINDING` | A typed value that reads a path in the payload of the event that started the handler. It is valid in event targets only. | JSON in event mappings | 4, 6, 10 |
| experience | A set of pages at one URL path. Other chapters say: one web application with its own URL path. A workspace is one type of experience. | `sys_ux_page_registry` (label "UX Application") | 1, 2, 3, 11, 13, 15, 17a |
| experience category | A tag on an experience, for example "Workspace". | `sys_ux_experience_category`, `sys_ux_registry_m2m_category` | 2, 3, 9, 11 |
| experience skeleton | The name in this book for the small set of tables that store an experience. | `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and related tables | 3 |
| `EXPLICIT` | The stored value for the read mode "Only when invoked". The data resource runs only when a handler or a script calls it. | `readEvaluationMode` in `sys_ux_macroponent.data` | 4, 5, 16, 18 |
| `ext_controller_dep` | A JSON array of controllers that a macroponent needs from its host. Controllers and bundles fill it. | `sys_ux_macroponent.ext_controller_dep` | 4, 8 |
| `extends` | The field that names the parent of a macroponent. Most pages extend the record "Page Template". | `sys_ux_macroponent.extends` | 4, 8, 18 |
| extension (ServiceNow CLI) | An add-on that gives `snc` more commands. The extension `ui-component` is the tool for custom components. | `snc extension add --name ui-component` | 1, 12 |
| extension point | The record behind a page collection. Other apps add pages to it. It is a designed cross-scope link. | `sys_ux_extension_point`; `sys_ux_macroponent.extension_point` | 1, 4, 7, 8, 14, 17a |
| `extensionPoints` | A node key. On a viewport node it lists the page collections that the viewport shows. On other nodes it is `[]`. | `sys_ux_macroponent.composition` | 4, 7, 8, 17b, 18 |

## F

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `-fa` | The short form of the option `--fetch-assets-from-instance`, as the package source reads. The help of `snc ui-component` writes it `--fa` (test UIBT-155). The build then takes assets of optional dependency packages from the instance. The commands `develop`, `deploy` and `generate-update-set` have it in version 30.2.0. | `snc ui-component` | 12 |
| family release | A named platform release, such as Washington or Xanadu. | none | 16 |
| Favorites and History | Two lists in Unified Navigation. | `sys_ui_bookmark`, `sys_ui_bookmark_group`, `sys_ui_navigator_history` | 11, 17c |
| `featureRoutes` | A page property that holds JSON as a string. It maps a feature, such as `record`, `list` or `inbox`, to a route. | `sys_ux_page_property` | 2, 3, 9, 11, 17a, 17c |
| field decorator | A small icon beside a field. It is one type of declarative action. | `sys_declarative_action_assignment` | 10, 17c |
| flexbox and CSS grid | The two CSS layout systems of UI Builder. Flexbox places items in one row or one column. Grid places items in rows and columns. | `sys_ux_macroponent.layout`; Styles tab | 7, 16 |
| Fluent | The code language of the ServiceNow SDK. Chapters call it the code format (chapter 5), the TypeScript language (chapter 9) and the language that defines records as code (chapter 16). | `@servicenow/sdk`; `now-sdk` | 5, 9, 13, 16, 18 |
| form factors | The documents name three: Desktop, Tablet and Mobile. A builder cannot edit them. The JSON field `form_factors` of a macroponent names the custom breakpoints of the page. Its keys look like `custom_ff_1`. Its default is `{}`. | `sys_ux_macroponent.form_factors` | 4, 7, 16, 17a, 17b, 18 |
| formatter | A non-field element on a classic form. | `sys_ui_formatter` | 9 |
| formula | A function in the binding dialog, such as `CONCAT` or `IF`. It needs no script. The stored form is a `CLIENT_TRANSFORM`, `BINARY` or `UNARY` value. | Typed values in `sys_ux_macroponent` JSON | 4, 5, 17b |
| framework | A base layer of code that other code builds on. | See Next Experience UI Framework | 1 |

## G

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `g_aw` | The client object of the legacy Agent Workspace. One example is `g_aw.openRecord(...)`. | `sys_ui_action.client_script_v2` | 9, 10, 17c |
| `g_modal` | The modal object of a workspace. A UI action script can call `g_modal.showFrame`. | `sys_ui_action` workspace script | 10 |
| `generate-update-set` | A command of the component tool since version 24.0.0. It builds the component and writes an update set file. It does not deploy. You import the file as a retrieved update set. | `snc ui-component generate-update-set`; file `sys_remote_update_set_<32 hex characters>.xml` in folder `.now-cli` | 1, 12, 13, 16, 17c, 18 |
| GlideAjax | The classic way for a client script to call a script include. UI Builder client scripts cannot use it. | none | 5 |
| Global | One `sys_scope` row. Its `sys_id` is the literal text `global`. It is not a `sys_app` row and not a `sys_store_app` row. | `sys_scope` | 13, 14, 18 |
| GraphQL data broker | A data broker that runs a GraphQL query. GraphQL is a query language for web requests. The field `type` stays `query` when the text is a mutation. | `sys_ux_data_broker_graphql` | 5, 16, 18 |

## H

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| handled event | An event that a page can receive. A declarative action or an add-on event mapping can send it to the page. | `sys_ux_macroponent.handled_events` | 4, 6, 10, 17b |
| handler | One target of an event mapping. One mapping can hold several targets. | `targets[]` in event mappings | 4, 6, 17b |
| Header App Shell | A shipped app shell with a header and a user menu. | `sys_ux_macroponent` `9d9670b0c30320109fe6a0f89d40dd97`, scope `sn_header_appshell` | 2, 17a |
| `helpers` object | The second object that a page script gets. Its members include `helpers.navigate`, `helpers.modal`, `helpers.screen`, `helpers.snHttp`, `helpers.timing` and `helpers.translate`. The docs say only page scripts get it. | `sys_ux_client_script.script` | 6 |
| Hide component | The property that controls component visibility. The node stores the value in `isHidden`, which is a typed value. | `composition[].isHidden` | 4, 5, 7, 17b |
| highlighted value | A workspace feature for lists. The page property `highlightedValueConfigId` points to its configuration. One list can turn it off. | `sys_ux_highlighted_value_config`; `sys_ux_list.hide_highlighted_values` | 3, 9, 17c |
| hoisted content | Content that a page gives and the app shell shows in its utility panel or its dock. Test B1-09 confirmed how the builder writes it. Each is a root Container in `composition` with the node key `hoistedContent`. The value is `{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}` for the utility panel and `{"id":"zoneThreeHoistTarget","position":"windowManager","type":"INJECTION_POINT_SOURCE"}` for the dock. The node is not in the page layout items. For a utility panel the builder also writes `__hasUtilityPanel` in `sys_ux_screen.macroponent_config`. A second type, `INJECTION_POINT_TARGET`, exists; the builder did not write it in the test. The test ran no runtime check. | `composition[].hoistedContent` | 4, 7 |
| `home` route | The route of a landing page. In all samples the landing path is `home`. | `sys_ux_app_config.landing_path`; `sys_ux_app_route.route_type` | 9, 11, 13, 18 |
| Horizon Design System | The design system of ServiceNow today and its public website, `horizon.servicenow.com`. | Website | 1 |
| hot reload | The page updates when the developer saves a file. The local server of `develop` does this. | `snc ui-component develop` | 12 |

## I

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| IDE | Integrated development environment. | ServiceNow IDE | 1 |
| impersonation | The platform feature that lets an admin act as another user. | none | 15 |
| Implemented as | The field that says how a declarative action runs. Values include `server_script`, `uxf_client_action` and UI interaction. | `sys_declarative_action_assignment.declarative_action_type` | 10, 17c |
| inbox | A workspace page for work that Advanced Work Assignment (AWA) sends to an agent. | Route `inbox`; shell element `wsInboxSidebar` | 2, 9, 17c |
| `INSERT_OR_UPDATE` | The value of the `action` attribute on the record element in update XML. | `sys_update_xml.payload`; SDK build files | 3, 13, 16, 18 |
| `internal_event_mappings` | The field that holds the page event mappings. Each key is an event name, such as `MACROPONENT_READY`. Each value is an array of targets with no mapping wrapper. | `sys_ux_macroponent.internal_event_mappings` | 4, 6, 17b |
| `isDark` | A key in the JSON of a style. Dark mode is a variant with `"isDark": "true"`. The value is a string, not a boolean. | `sys_ux_style` | 11, 17c, 18 |
| `isHidden` | See Hide component. | `composition[].isHidden` | 4, 7 |
| `isNonDestructive` | A boolean node key. It is `true` on eight nodes of the Workspace App Shell: four viewport nodes and four `MACROPONENT` nodes. Its effect is not known. | `sys_ux_macroponent.composition` | 2, 4, 7, 9, 16, 17b, 18 |
| issues badge | A badge next to Preview in the editor of UI Builder 30.1.12. It opens a list of errors and warnings for the page, such as "Buttons need at least one event to work." An issue does not stop a Save. Dismissing an issue card counts as an edit. [TEST] | UI Builder editor; `sys_ux_diagnostic_rule` | 16, 17a, 17b |

## J

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| Jelly | The older server template language of the platform. | `sys_ui_page`, `sys_ui_macro` | 13 |
| JSON | JavaScript Object Notation. It is a text format for objects, arrays and values. | Fields of `sys_ux_macroponent` and other UX tables | 4, 5 |
| `JSON_LITERAL` | A typed value for a fixed value. The value can be a string, number, boolean, `null`, object or array. It is the most used type. | JSON in `sys_ux_macroponent` fields | 4, 7, 17b |
| JSX | A syntax that lets a developer write HTML-like tags inside JavaScript. | Component source code | 12 |

## K

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| keyboard shortcut | A key combination that starts an action. A node can list one as a trigger of type `SHORTCUT`. | `sys_ux_keyboard_shortcut*` tables; `composition[].triggers` | 4, 11 |
| `keys.ts` | A generated file of a Fluent project. It holds the sys_ids of the generated records. | Folder `generated` of a Fluent project | 13 |

## L

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| L1 | An informal name for the icons in the side navigation of a workspace. The record form says "L1 Configuration". | Page property `chrome_toolbar` | 1, 2, 3 |
| landing page | The page at the landing path of an experience. It is an ordinary route with one or more variants. | `sys_ux_app_config.landing_path` | 2, 9, 11, 17c |
| layout | A JSON object with the keys `default` and `version`. The page layout is in one field. The layout of a container is in `overrides.layout` of its node. | `sys_ux_macroponent.layout`; `composition[].overrides.layout` | 4, 7, 17b |
| layout item | One button or one group in an action bar layout. On a Table API insert of a form action or of a UI action with the workspace flags, the platform makes the layout item. A declarative form action also needs a link row to a layout. [TEST] | `sys_ux_form_action_layout_item`, `sys_ux_m2m_action_layout_item` | 10, 17c, 18 |
| Legacy Studio | The older tabbed development tool. Its old name is "Studio". | Platform tool | 1 |
| legacy template | An informal name for a page template on the older layout system. | `sys_uib_template` | 1, 8 |
| legacy UX page | The older form of an app shell: a tree of page element rows instead of a macroponent with `category` = `chrome`. | `sys_ux_page`, `sys_ux_page_element`, `sys_ux_custom_content_root_elem` | 1, 2, 3 |
| linked route | A link from one route to other routes. For example the Record route links to Knowledge View, Map and Simple List. | `sys_ux_dependent_route` (label "UX App linked routes") | 2, 3, 17a |
| list menu | A tree of lists for a workspace. The top row is a list menu configuration. Its children are categories. Each category has lists. | `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list` | 9, 13, 17c |
| `LIST_CONTAINER` | A typed value for an array. Each item is a typed value. | JSON in `sys_ux_macroponent` fields | 4, 5, 17b |
| Lit | The open-source library that the Lux documentation names as its base. | `sys_polaris_utility_menu_config.lit_widget` | 1 |
| Lux | A newer framework for widget-based experiences. It is a different framework from the Next Experience UI Framework. No source says that it replaces that framework. | URL prefix `/aiux/` | 1 |

## M

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| macroponent | The record that holds a page or a component as JSON. The official glossary calls it a core data structure of UI Builder. | `sys_ux_macroponent` (label "UX Macroponent Definition") | 1, 2, 4, 10, 12, 15, 16 |
| macroponent category | The choice field that tells the kinds of macroponent apart. Values include `component`, `page`, `primitives`, `sub_page`, `controller`, `ui_controller`, `chrome`, `bundle`, `modal`, `viewport` and `popover`. Some rows hold values that are not in the choice list. | `sys_ux_macroponent.category` | 2, 4, 8 |
| macroponent type | A tag on a macroponent, such as `global.core` or `global.landing-page`. A template type uses these tags to allow or block components in a kind of page. | `sys_ux_macroponent_type`; `sys_ux_macroponent.associated_types`; `sys_ux_template_type` | 4, 7, 8, 12 |
| macroponent variant | A row that maps a macroponent to a second macroponent for a device type (`mobile` or `tablet`). It is not a page variant. | `sys_ux_macroponent_variant` | 7, 14, 17a |
| `macroponent_config` | A JSON map on a screen. Each key is a prop name of the page. Each value is the value or binding for that prop. | `sys_ux_screen.macroponent_config` | 3, 13, 17a |
| `MACROPONENT_READY` | The stored name of a page event. Handlers for it sit in the page event mappings. See Page ready. | `sys_ux_macroponent.internal_event_mappings` | 2, 4, 6 |
| manifest | A file that describes what a package holds. For a component project the manifest is `now-ui.json`. | Component project | 12 |
| `MAP_CONTAINER` | A typed value for an object. Each member is a typed value. | JSON in `sys_ux_macroponent` fields | 4, 8, 10 |
| md5 rule | The rule by which the component tool computes each `sys_id`. Each id is the md5 hash of a fixed text that starts with `tectonic-mvp:`. So a deploy gives the same ids on every instance. | `snc ui-component deploy` | 1, 12, 16 |
| MFA | Multi-factor authentication. A profile of `snc` can use Basic, OAuth, or OAuth + MFA. | `snc configure profile set` | 12 |
| Mobile App Builder | A neighbour product on the Now Experience framework. Its configuration is in `sys_sg_*` tables, not in `sys_ux_*` tables. | `sys_sg_*` | 1 |
| modal | An overlay that takes the focus. On a page it is a root node that the page layout does not list. A new modal gets the label "Custom 1" and the id `custom_<n>`. | `sys_ux_macroponent.composition`; macroponent `category` = `modal` | 4, 6, 7, 17b |
| modeless dialog | A window that floats over the page. The user can still work with the page behind it. It comes in as a bundle. | Macroponent `category` = `modeless_dialog`, `modeless_dialog_bundle` | 4, 7, 17b |
| MRA | Multi-record associator. It is the component behind the **Add** button of a related list. It opens a picker for many records. | Declarative action records of Service Operations Workspace | 10, 17c |
| `mutates_server_data` | A flag that marks a data broker that writes. A data broker should either read or write, not both. | `sys_ux_data_broker_simple.mutates_server_data`, `sys_ux_data_broker_transform.mutates_server_data` | 5, 6, 13, 15, 17b, 18 |
| My lists | A personal list that a user saves in a workspace. Its rows are not application files. | `sys_ux_my_list` | 9, 14, 17c |

## N

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| named application in global scope | An application record with its own `sys_id` that uses the global name space. `sys_app.scope` holds the text `global`. This book calls it case B. | `sys_app` | 13, 14, 16, 18 |
| NED tools | An informal name for Next Experience Developer Tools. | Browser extension | 1 |
| nested route | A route that names the page that owns a viewport, and the viewport node inside it. | `sys_ux_app_route.parent_macroponent`, `sys_ux_app_route.parent_macroponent_composition_element_id` | 3, 4, 7 |
| Next Experience | The name of the whole technology family: framework, components, UI Builder, workspaces and the new UI. Chapter 11 uses it for the current user interface of the platform. | none | 1, 11 |
| Next Experience Components | The release notes name for the component library. The older name is "Now Experience components". | Component library | 1 |
| Next Experience Developer Tools | A Chrome extension from ServiceNow for debugging. It is active only on Next Experience pages. | Browser DevTools | 1, 16 |
| Next Experience UI | The main user interface that came with the San Diego release. It is one product inside the Next Experience family. | Property `glide.ui.polaris.experience` | 1, 11 |
| Next Experience UI Framework | The name today for the JavaScript framework that draws components. | none | 1, 12 |
| Next UI Inspector, Next UI Profiler | The two tabs that Next Experience Developer Tools add to the browser developer tools. | Chrome extension | 16, 17c |
| node | One element on the page, as one item of the composition array. | `sys_ux_macroponent.composition` | 4, 7 |
| Now CLI, `now-cli` | The first command form of the tool for custom components. It uses the file `now-cli.json`. The command `now-cli login` worked up to version 24.0.1. In version 30.2.0 it only prints a message. It is the same npm package as `snc ui-component`. | npm package `@servicenow/cli` | 1, 12, 13, 16 |
| Now Experience | The first name for the new UI technology. Today it is Next Experience. | Menu label "Now Experience Framework" | 1 |
| Now Experience UI Framework | The first public name of the framework. A ServiceNow blog says it came in the Orlando release. | none | 1, 12 |
| `now-sdk` | The command of the ServiceNow SDK. Its commands include `init`, `auth`, `build`, `install` and `transform`. An install is an application install and makes no update set in our test. | `@servicenow/sdk` | 13, 14, 16 |
| `now-ui.json` | The manifest of a custom component project. It declares the components, their properties and their events. | Component project | 7, 12 |
| `now.config.json` | The settings file at the root of a Fluent project. It has two required keys: `scope` and `scopeId`. | Fluent project | 13 |
| `now_default`, `now_small`, `now_medium` | Built-in values of `queryId`. `now_default` is the default case with no breakpoint, 1281px and up. `now_medium` is Medium, 1280px and below. `now_small` is Small, 500px and below (test B1-11). The two built-in ids are not keys of `form_factors`. A custom breakpoint has an id of the form `custom_ff_<n>` and is a key of `form_factors`. A page made with "Build responsive" starts with `custom_ff_1` (640). A page made with "Build without responsive" has `form_factors` = `{}` and no breakpoint menu. | `layout.queries`, `styles.queries`, `CLIENT_RESPONSIVE_QUERY` values | 4, 5, 7, 16, 17b, 18 |
| NXUI | Now Experience User Interface. The short form is in the description of one system property. | `glide.uxf.nxui_engine_version` | 1, 9, 11, 16 |

## O

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| OOB | Out of the box. It means shipped by ServiceNow. | none | 16 |
| Open URL path | A UI Builder action that checks the audience, the conditions and the order, and then opens the right variant. | UI Builder | 15, 17a, 17b |
| operation | A named call of a data resource or a controller, such as `REFRESH`, `EXECUTE` or `SAVE`. | `DATABROKER_OP` targets; `sys_ux_data_broker_proxy.operations` | 4, 5, 6 |
| overlay | A modal, a modeless dialog or a popover. Overlays are root nodes of the composition. | `sys_ux_macroponent.composition` | 4, 7, 17b |
| `overrides` | A node key that holds the children of the node and their layout. It is `null` on a node with no children. | `composition[].overrides` | 4, 7 |

## P

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| package | The product that delivered a row: a plugin, a store app or a custom app. | `sys_metadata.sys_package` | 14, 16 |
| page | In UI Builder, one route plus one screen collection. Its content is one macroponent for each variant. | `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_macroponent` | 2, 3, 4, 17a |
| page collection | A set of pages that other apps can add to. The older name is extension point. In Tokyo it had the name "viewport extensibility". | `sys_ux_extension_point` | 1, 2, 4, 7, 8, 17a |
| page layout template | A layout-only page of an app. It has a layout and no composition. A template row points to it. | `sys_uib_template`; `sys_ux_macroponent.layout` | 4 |
| page parameter | A URL parameter of a page. Required ones are in one field and optional ones in another. The names are also the names of page props. The older word for a required parameter is "Page Field". | `sys_ux_app_route.fields`, `sys_ux_app_route.optional_parameters` | 1, 2, 3, 6, 17a |
| page property | A named setting of one experience. The app shell and the pages read it at run time. A speaker compares it to a system property. | `sys_ux_page_property` (label "UX Page Property") | 2, 3, 9, 11, 13, 17c |
| Page ready | The page lifecycle event for scripts that set up the page. | `sys_ux_macroponent.internal_event_mappings` | 6, 7, 17b |
| page template | A gallery entry that UI Builder shows as a card when you create a page. The row points to a page macroponent. | `sys_uib_template`, `sys_uib_template_category` | 4, 8, 17a |
| Page Template (record) | The macroponent that most pages extend. Its sys_id is `19be392623033300f4b4c50947bf65ba`. | `sys_ux_macroponent` | 4, 18 |
| parent app | An outer frame that wraps many experiences. Unified Navigation is the main one. It takes over search, help, the user profile and Now Assist. | `sys_ux_app` (label "UX Parent Application"); `sys_ux_page_registry.parent_app` | 2, 3, 9, 11, 13 |
| parent macroponent | The macroponent that owns the viewport for a route. A top-level route has the app shell here. Two videos disagree on the default; the instance and the write tests show the app shell. | `sys_ux_app_route.parent_macroponent`, `sys_ux_screen.parent_macroponent` | 2, 3, 7, 10 |
| payload definition | The record of a client action and of the shape of its payload. Each field row is one leaf key of the payload. | `sys_declarative_action_payload_definition`, `sys_declarative_action_payload_field`, `sys_declarative_action_payload_mapping` | 10, 17c, 18 |
| PDI | Personal Developer Instance. In this book it is dev435256. | none | 1, 16 |
| performance settings | Page settings in UI Builder: **Progressive loading** or **Full page loading**, component priority, and cache and headers. The chapters did not see a stored value. The field `sys_ux_screen_attrs.advanced_performance_settings` exists and was empty. | UI Builder menu **Manage performance settings**; `sys_ux_screen_attrs` | 3, 16, 17a |
| `persistTo` | A key of one state persistence entry. It names the place that keeps the state value. `URL` is the only value seen. With `URL`, each change of the parameter rewrites the address. See `__state__` and state persistence. [TEST] | `sys_ux_macroponent.state_persistence_config[].persistTo` | 4, 6 |
| Platform Analytics | The Next Experience replacement for Performance Analytics and Reporting dashboards. A workspace shows only the dashboards that have a visibility row for it. | `par_dashboard`, `par_dashboard_visibility` | 1, 9, 13, 17c |
| playbook | A guided process with stages and activities. A workspace shows each activity as a card on a record page. | `sys_pd_process_definition`; component `now-playbook-experience` | 9, 10, 13 |
| playbook experience | A named set of display rules and card actions for playbooks. It is not an experience in the sense of `sys_ux_page_registry`. | `sys_playbook_experience` | 9, 10, 16, 17c |
| Polaris | A name with three meanings: the code name of Next Experience UI, the name of its first default theme, and a word in identifiers. | `glide.ui.polaris.*`, `sys_polaris_*`, scope `polaris_app_shell`, `sys_ux_theme` "Polaris" | 1, 11, 13 |
| popover | A panel that floats next to the element that opened it. It closes when the user clicks outside. | Macroponent `category` = `popover`; tag `now-popover` | 4, 7, 17b |
| Portal App Shell | A shipped app shell with a header and a footer for a portal. | `sys_ux_macroponent` `1e3d29d9ff9c321033b2ffffffffffa2`. Exported apps use the older record `b66bf1075b31101016fd7c1bf481c7a7`, now named "Portal App Shell (Deprecated)". | 2, 3, 17a, 18 |
| presentational component | A component that holds no data. It gets data through properties and sends events. | Custom component projects | 8, 12 |
| preset | A saved set of property values and event handlers for one component that works with one controller. The documents give three types: Generic, Form and List. | `sys_ux_component_preset`, `sys_ux_controller_preset`; node key `preset` | 4, 7, 8, 17b |
| primitive | A macroponent that wraps a base component such as `now-button`. Custom components from `now-ui.json` also use this category. The stored value is `primitives`; a few rows hold `primitive` or `PRIMITIVE`, which are not in the choice list. | `sys_ux_macroponent.category` | 4, 7, 12 |
| private (data broker flag) | A flag that hides a data broker from selection menus. Private data brokers are parts of composite data brokers. | `sys_ux_data_broker.private` | 5, 15 |
| profile | In the ServiceNow CLI (`snc`), a saved connection to one instance. `snc` passes the host and the login of the profile to the component tool. | `snc configure profile set` | 12 |
| `propertyValues` | The node key that holds every property value of a component. The key is the property name. The value is a typed value. | `composition[].propertyValues` | 4, 7, 17b |
| props | The input properties of a macroponent. For a page these are the URL parameters of the route. The design rule is "props down, events up". | `sys_ux_macroponent.props` | 2, 3, 4, 6 |
| protection policy | A value that limits reading or editing of a shipped row. It is empty, `read` or `protected`. | `sys_metadata.sys_policy` | 4, 14, 15, 16 |
| proxied data broker | A data broker that passes operations to events of a macroponent. Every entry seen has the type `DELEGATE`. | `sys_ux_data_broker_proxy` (label "Proxied Data Broker") | 2, 4, 5 |
| public page | A page that a user can open without logging in. | Audience "Public"; route ACL | 15 |

## Q

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| query ACL | An ACL that decides if a user may filter or sort on a field. Its operation is `query_match` or `query_range`. With no query ACL on a field, read access to the field decides. | `sys_security_acl` | 12, 15 |
| `query_match` | The ACL operation for filters with operators such as EQUALS, IN and ISEMPTY. | `sys_security_acl.operation` | 12, 15 |
| `query_range` | The ACL operation for filters with operators such as STARTSWITH, CONTAINS and `>=`, and for sorting. | `sys_security_acl.operation` | 15 |
| `queryId` | The key that names a breakpoint in a stored value. It is a key of `form_factors` or a built-in id such as `now_default`. | `layout.queries`, `styles.queries`, `CLIENT_RESPONSIVE_QUERY` values; client script names `<elementId>/<queryId>/<property>` | 4, 5, 6, 7, 16, 17b, 18 |

## R

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `readEvaluationMode` | The key that says when a data resource runs: `EAGER` or `EXPLICIT`. | `sys_ux_macroponent.data` | 4, 5, 16 |
| record page | The workspace page that shows one record with its form, tabs and side panel. See Standard record page. | Route `record` | 8, 9, 17c |
| Record Page Tabs | The tab viewport of the record page. A tab route names it as parent macroponent. | `sys_ux_app_route.parent_macroponent`; node `record_page_tabs` | 2, 4, 8 |
| `Record()` | The generic Fluent function that writes a row of any table. It accepts raw `sys_ux_*` rows. | Fluent source | 5, 13, 18 |
| `record_update` | The root element of a record file in update XML. | `sys_update_xml.payload` | 13, 16, 18 |
| related item | A tab on the record page that renders a UI component. A Form action with `form_position` = `related_item` makes one. | `sys_declarative_action_assignment` | 10, 17c |
| relay event | An event that passes from the page macroponent to its parent. A page cannot change the route by itself. The name is `<scope>.<EVENT>_RELAY_<page macroponent sys_id>`. | `sys_ux_event`; `sys_ux_macroponent.dispatched_events`; `sys_ux_screen.event_mappings` | 2, 3, 4, 6 |
| render mode | How a playbook or guidance action renders. | `sys_declarative_action_render_mode` | 10, 17c |
| `renderStrategy` | A key on a composition node. The builder writes `"renderStrategy": "priority"` for **Make high priority** in the performance settings. The key is optional. No runtime effect was measured. [TEST] | `sys_ux_macroponent.composition` | 4, 16 |
| repeater | A component that draws its content once for each item of an array. It has no macroponent row and no toolbox row. | `composition[].definition.type` = `REPEATER` | 4, 5, 7, 8, 17b |
| `REPEATER_ITEM_BINDING` | A typed value that reads the current item of a repeater. Category `value` reads the item. Category `index` reads its position. | JSON in `sys_ux_macroponent` fields | 4, 5, 6, 7 |
| `required_translations` | A JSON array of the texts of a page that need translation. Each entry is `{"message": ..., "comment": ...}`. A Table API insert builds the list again and adds `"code": ""` to each entry. An update set commit and a Fluent install do not. [TEST] | `sys_ux_macroponent.required_translations` | 3, 4, 7 |
| REST data broker | A data broker that calls a REST endpoint. REST means Representational State Transfer. | `sys_ux_data_broker_rest` | 5, 16 |
| retrieved update set | An update set loaded from a file or another instance. | `sys_remote_update_set` | 16, 18 |
| Revert to Base System | A button on the form of a skipped upgrade row and on the "Resolve Conflicts" form. It applies the vendor state of the NEW version to the record. For a file that the vendor deleted, it deletes the record. The log row gets `disposition` 5 and the resolution "Reviewed and Reverted". "Reapply Changes" then takes its place. That button applies the vendor file again and does not bring the customer version back (test UIBT-202). [TEST] | `sys_upgrade_history_log`; `merge_form_upgrade.do` | 16, 18 |
| ribbon | A row of cards above the form or in the side panel. Three Agent Workspace tables store it. A configurable workspace links to them through a ribbon configuration. | `sys_ux_ribbon_config`, `sys_ux_ribbon_config_setting`, `sys_aw_ribbon_setting` | 3, 9, 17c |
| role | A record that the instance gives to a user. A role can contain other roles. | `sys_user_role`, `sys_user_role_contains` | 15 |
| Rollup | A tool that joins JavaScript files into bundles. The ServiceNow SDK uses it in its build. | `@servicenow/sdk` | 13 |
| `root_component` | The field that points a macroponent to the web component that a browser can load. | `sys_ux_macroponent.root_component` | 4, 7, 12 |
| route | One URL segment of an experience, with its parameters. The route maps the segment to a screen collection. Chapters 11 and 15 say more simply that it maps a URL part to one page. | `sys_ux_app_route` (label "UX App Route") | 2, 3, 4, 8, 11, 15, 17a |
| route ACL | An ACL of type `ux_route`. It controls who can open an experience or one route of it. The name is the URL with dots: `now.<path>.*` or `x.<vendor>.<path>.*`. The Table API refuses the insert of the ACL for `admin` with no elevated role. An update set commit and a Fluent `Acl()` install write it. The most specific name decides alone: the route name, then the name with `.*`, then `*`. It protects the view, not the data: a refused page still runs its data resources. [TEST] | `sys_security_acl`, `sys_security_acl_role` | 2, 14, 15, 16 |
| route permission | A record that gives users, groups or roles a `read` or `write` right on one route. Its label is "UX Dashboard Route Permission". The meaning of an empty `read` row is not known. On a normal page route the rows have no effect (test UIBT-142). [TEST] | `sys_ux_route_permission` | 2, 3, 9, 15, 16, 17a, 17c, 18 |
| route type | The URL segment value that selects a route. Navigation payloads use the same value. It is the contract between the shell and the pages. | `sys_ux_app_route.route_type` | 2, 3, 8, 9, 18 |

## S

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| scope | The name space of an application plus a set of access rules for records and scripts. The scope string has at most 18 characters. | `sys_scope`; `sys_metadata.sys_scope` | 13, 14, 16, 18 |
| `scratchPad` | A node key that holds editor memory of UI Builder. Do not confuse it with the speakers' name "scratch pad" for client state. | `composition[].scratchPad` | 4 |
| screen | One variant of a page. It joins a route to a page macroponent. | `sys_ux_screen` (label "UX Screen") | 1, 2, 3, 15, 16 |
| screen attributes | A table of extra settings for one screen. Its fields include `advanced_performance_settings` and `required_translations`. | `sys_ux_screen_attrs` (label "UX Screen Attributes") | 3, 16, 17a |
| screen collection | A named group of variants. UI Builder shows it as a "page". | `sys_ux_screen_type` (label "UX Screen Collection") | 2, 3, 13, 15 |
| screen condition | A second filter on a variant. It looks at the page data and not at the user. | `sys_ux_screen.screen_condition`, `sys_ux_screen_condition`, `sys_ux_screen_type_condition_script` | 2, 3, 15, 17a |
| scripted property value | See `CLIENT_TRANSFORM_SCRIPT`. | Typed values | 5 |
| scriptlet data broker | A data broker class with the type `SCRIPTLET`. | `sys_ux_data_broker_scriptlet` (label "Data Broker Scriptlet") | 4, 5, 13 |
| SCSS | A CSS dialect with variables and nesting. | Component source code | 12 |
| search configuration | The records that set up workspace global search. A page property holds the id. | `sys_search_context_config`, `sys_aw_global_search_config`; page property `globalSearchDataConfigId` | 3, 9, 11, 17c |
| security attribute | A named, reusable condition on an ACL. | `sys_security_acl.security_attribute` | 15 |
| Seismic | The internal name of the component framework. | Compiled code and some product labels | 1, 16 |
| Service Operations Workspace | The configurable workspace for ITSM. Short form: SOW. This book uses it as the main shipped example. | Path `/now/sow/`; scopes `sn_sow*` | 1, 2, 9, 10, 17c |
| Service Portal | A separate, older technology on AngularJS. Its page building block is the widget. | `sp_widget` | 1, 12 |
| service worker | A script that the browser runs in the background for one web site. The instance lists the service workers of the UX framework in records. ServiceNow ships them. | `sys_ux_managed_service_worker` (label "UX Managed Service Worker") | 16 |
| ServiceNow AI Platform | The platform name in the documentation text. It replaces "Now Platform". | none | 1 |
| ServiceNow IDE | A code tool that uses VS Code for direct metadata editing. | Platform tool | 1 |
| ServiceNow Studio | The newer single development tool for platform developers. | Platform tool | 1 |
| shadow DOM | A private part of the page tree that belongs to one element. Outside styles do not reach into it. | Web components | 2, 12 |
| shell experience | The experience row of Unified Navigation itself. Its path is `nav/ui`. | `sys_ux_page_registry` `a84adaf4c700201072b211d4d8c260b7`, scope `polaris_app_shell` | 11, 17c |
| `SHORTCUT` | The only trigger type seen in `triggers[]` of a node. It is a keyboard shortcut trigger. | `composition[].triggers[].type` | 4, 8, 11, 17b |
| Sidebar | A chat tool on the framework. It replaces Connect Chat, which works only in UI16. | none | 1 |
| simple data broker | A middle layer table. It adds two fields to the transform, GraphQL, REST, external REST and scriptlet tables. | `sys_ux_data_broker_simple` | 5, 14, 18 |
| simple list | A list page for display and click-through only. Dashboard drill-down needs it. The sources differ in spelling: path `simple-list`, stored route type `simplelist`. | Route of a workspace | 9, 13 |
| Skip remote update | An action in the list "Update Set Preview Problems". It leaves one row of the update set out of the commit. For a `table_not_found` error it is the only action offered; "Accept remote update" is not offered. [TEST] | Update set preview; `sys_update_preview_problem` | 12, 16, 18 |
| Skipped Changes to Review | A related list on the form of an upgrade history row. It holds skipped records that the vendor also changed or deleted. Such a row has `changed` true and `resolution_status` = `not_reviewed`. A person must merge, keep or revert each one. Rows with `disposition` 10 (Skipped Manual Merge) stand there too. [TEST] | `sys_upgrade_history` form; `sys_upgrade_history_log`; counter `skipped_and_different` | 16, 18 |
| skipped record | A shipped record that an upgrade or a Store update did not change, because the customer had changed it. A person must review it only when the vendor also changed the record. Then it is under "Skipped Changes to Review". If not, it is under "Customizations Unchanged". A duplicated variant is never a skipped record. [TEST] | `sys_upgrade_history_log` with `disposition` = 4; Upgrade Center, "Skipped Changes to Review" and "Customizations Unchanged" | 16, 18 |
| skipped record rule | A rule of Upgrade Center that answers a skipped record with no person. No shipped rule covers a `sys_ux_*` table. | `sys_upgrade_skipped_record_rule` | 16 |
| slot | A named place inside a parent component where child content goes. | `composition[].slot`; `sys_ux_lib_component_slot` | 4, 7, 12 |
| `sn_diagram_builder_instance` | A table of the Diagram Builder. Its label is "Diagram Instances". The UI interaction builder asks at start for one fixed row, `9e5cf921436352109d3da2e285b8f22c`. That row is not on dev435256. So the canvas of the builder stays empty and shows no error. The row is a file of the app `sn_ui_int_modals`. An update and a "Repair Application" did not load it. [PDI] | `sn_diagram_builder_instance`; scope `sn_diagram_builder` | 8, 10 |
| `sn_uibtk_api` | A store app scope. It owns UI Builder tables such as `sys_uib_hook` and `sys_ux_diagnostic_rule`. | `sys_scope` | 3, 4, 5, 7, 14, 15, 16 |
| snabbdom | A small library that turns the tags of a component view into page elements. | Component source code | 12 |
| `snc` | The ServiceNow CLI, a program apart from the component tool. It adds connection profiles and runs extensions such as `ui-component`. | `snc extension add`, `snc configure profile set` | 1, 12, 13, 16, 18 |
| SNC (suffix) | A suffix that speakers use for a read-only base page or script that ServiceNow ships. | Page names such as "Record SNC" | 1, 4 |
| `snc ui-component` | The command form of today for custom components. It is the npm package `@servicenow/cli`, which the program `snc` installs and runs as an extension. So it is the same tool as `now-cli`. | ServiceNow CLI (`snc`); `snc extension add --name ui-component` | 1, 12, 13, 16, 18 |
| SOW | Short for Service Operations Workspace. | See Service Operations Workspace | 1, 2, 9 |
| `specificity` | An integer on an action assignment that ranks rows. A business rule sets it. The platform also sets it on a Table API insert. A new `incident` action with a domain got 21. A new `incident` layout got 30. [TEST] | `sys_declarative_action_assignment.specificity` | 9, 10, 17c, 18 |
| SRP | The internal short form of Standard Record Page. | See Standard record page | 1 |
| stage | The centre area of the UI Builder editor. It shows the page. | UI Builder editor | 7, 17b |
| Standard record page | The record page template that fits a form controller and its presets together. The Fluent SDK holds a copy of it and writes a new one for each workspace. | `sys_ux_macroponent` `cb098aac5b9e0110d78e9e7fb681c728` | 1, 8, 13, 17c |
| `__state__` | A URL parameter that holds persisted client state. The address becomes `/now/<path>/<route>/params/__state__/b64~<base64>`. The base64 text is JSON, keyed by the `sys_id` of the `sys_ux_screen` row. A load of that URL restores the listed parameters. A plain URL parameter does not set the state. [TEST] | Page URL; `sys_ux_macroponent.state_persistence_config` | 4, 6 |
| state persistence | A JSON array on a macroponent. Each entry names a state value and a `persistTo` target. `URL` is the only target value seen. | `sys_ux_macroponent.state_persistence_config` | 4, 6 |
| state property | A named client value of a macroponent. See client state parameter. | `sys_ux_macroponent.state_properties` | 2, 7 |
| `STATE_BINDING` | A typed value that reads a client state parameter of this macroponent. | JSON in `sys_ux_macroponent` fields | 4, 5, 7 |
| store app | An application delivered through the ServiceNow Store. | `sys_store_app` | 14, 16 |
| Store release | A version of UI Builder that comes through the ServiceNow Store, between two family releases. Each family has a base version and two or more Store releases. ServiceNow uses names such as "Xanadu Store Release 1" (XSR1). | `sys_store_app` (`version`, `latest_version`); Application Manager | 1, 16 |
| style | A record that holds one JSON document of theme hooks. A join table links styles to a theme. | `sys_ux_style` (label "UX Style"), `m2m_theme_style` | 11, 16, 17c |
| `styleClass` | A node key. It is a typed value that returns a class name, so a binding can switch the class. | `composition[].styleClass` | 4, 7 |
| sub page | A page that a viewport shows inside another page. It cannot bind to the data resources of the parent page directly. | `sys_ux_macroponent` with `category` = `sub_page` | 4, 5, 7, 17a, 17b |
| `sys_claim` | A sibling element of a record in newer repository files. It names the scope that owns the record in `claim_owner_scope`. The PDI has a table of this name with the label "Application File Claims". A transpiler does not write it. | Application repository files; table `sys_claim` | 3, 14, 15, 16, 17a, 18 |
| `sys_client_interaction` | The table of the Client Interactions log. It records page loads in the UX framework, with UI time, URL and server calls. The label is "Client Interaction". It has no parent table. The platform keeps the data up to seven days. | `sys_client_interaction.type`; menu **All** > **System Logs** > **Client Interactions** | 16 |
| `sys_es_latest_script` | A table that stores the ECMAScript mode switch of a script field. A form save of a script record makes the row. Its fields are `id`, `table` and `use_es_latest`. An update set payload carries a copy of the row as a second child element when the row exists. [PDI] | `sys_es_latest_script.id`, `sys_es_latest_script.table`, `sys_es_latest_script.use_es_latest` | 5, 16 |
| `sys_id` | The 32-character key of a row. | Every table | 3, 5, 6, 16 |
| `sys_metadata` | The parent table of all application files. It gives each row `sys_scope`, `sys_package`, `sys_policy`, `sys_update_name` and `sys_name`. | `sys_metadata` | 3, 4, 14, 16 |
| `sys_metadata_delete` | The row that marks an application file as deleted. In a repository it is a child of a tombstone file. A reader of a repository skips every file that has this child. | `sys_metadata_delete`; repository folder `author_elective_update/` | 16 |
| `sys_metadata_link` | A table with the label "Metadata Snapshot". One row wraps one data row of a table that is not an application file. So the data row ships with the app. The field `payload` holds the wrapped row as a full `record_update` document. | `sys_metadata_link.tablename`, `sys_metadata_link.documentkey`, `sys_metadata_link.payload` | 16, 18 |
| `sys_security_type` | The table that holds the ACL types. The field `sys_security_acl.type` is a reference to it. Six rows relate to UX: `ux_route`, `ux_page`, `ux_data_broker` and three `aiux_` types. The Fluent SDK and the Share update sets use the same `sys_id` values. See UX ACL types. | `sys_security_type.name`; `sys_security_acl.type` | 3, 15 |
| `sys_store_app` | The table that holds one row for each Store app, with its installed and newest version. | `sys_store_app.version`, `sys_store_app.latest_version`, `sys_store_app.update_available` | 16 |
| `sys_uib_hook` | The table of the UI Builder Hook records. See UI Builder Hook. Its one row on the instance tells an author that a duplicated variant gets no upgrades. | `sys_uib_hook.hook_type`, `sys_uib_hook.hook_payload`; scope `sn_uibtk_api` | 16 |
| `sys_update_name` | The update name of an application file. For a macroponent it is `sys_ux_macroponent_<sys_id>`. | `sys_metadata.sys_update_name` | 3, 4, 16, 18 |
| `sys_update_xml` | The table that holds one recorded change. Each row holds the full record as XML in `payload`. | `sys_update_xml` | 13, 14, 16, 17a |
| `sys_upgrade_history` | The table with one row for each load: an upgrade, an app install or update, a plugin activation or an update set commit. Label "System Upgrades". | `sys_upgrade_history.history_type`, `sys_upgrade_history.to_version` | 16 |
| `sys_upgrade_history_log` | The table with one row for each file of one load. Label "Upgrade Details". It is the place to find what an upgrade changed, skipped or flagged. | `sys_upgrade_history_log.disposition`, `.plugin`, `.resolution_status`, `.changed`, `.file_name` | 16 |
| `sys_ux_screen_attrs` | The table of screen attributes. The builder writes one row for a variant when a user changes the loading settings. The field `advanced_performance_settings` holds the loading mode, the page loader threshold and lazy loading. With no row, the page uses progressive loading. Defect: the same Save writes the text `org.mozilla.javascript.NativeArray@…` into `required_translations`. A generator must write `[]` there. [TEST] | `sys_ux_screen_attrs.screen`, `sys_ux_screen_attrs.advanced_performance_settings`, `sys_ux_screen_attrs.required_translations` | 3, 4, 16 |
| system property | A named setting of the instance. | `sys_properties` | 11, 17c |

## T

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| Table API | The standard REST interface for records, under `/api/now/table`. It answers 403 for `sys_package` and `sys_store_app` on the PDI. An insert runs the business rules. It stores the JSON fields of `sys_ux_macroponent` again with sorted keys and an indent of four. A `POST` with a `sys_id` that exists answers 403. [TEST] | `/api/now/table` | 12, 13, 14, 16, 18 |
| `table_not_found` | The `disposition` of an update set preview row for a table that the instance lacks. The preview gives one error for each such row: "Could not find a table … this update requires". The only answer is "Skip remote update". After the skips the other rows commit. [TEST] | `sys_update_preview_xml.disposition`; list "Update Set Preview Problems" | 12, 16, 18 |
| Tabs | A viewport component. A tab viewport has a list `items`. Each item is one tab. | `composition[]` with `definition.type` = `MACROPONENT_VIEWPORT` | 4, 7, 17b |
| target | See handler. | `targets[]` in event mappings | 4, 6 |
| Tectonic | The internal name of the tool that builds custom components, as the npm package shows. No ServiceNow text states it. The word stays in built bundles, in names such as `__TECTONIC__`, and in the text `tectonic-mvp:` of the md5 rule. | npm package `@servicenow/cli`; built component bundles | 1, 12 |
| test value | A sample value for a URL parameter. UI Builder uses it to show the page in the editor. | `sys_uib_screen_test_values` (label "UIB Test Values") | 3, 16, 17a, 18 |
| theme | A named set of style values: colours, shapes and fonts. The rule is one theme per experience per user. In one write test, a theme set for one experience had no visible effect inside the Unified Navigation shell. The shell theme won. [TEST] The cause is the parent app: a page takes the theme of `sys_ux_page_registry.parent_app`. A theme for one experience shows only when that field is empty and the page is served alone (tests UIBT-62 and UIBT-63). [TEST] | `sys_ux_theme` (label "UX Theme"); `m2m_app_theme`, `m2m_app_config_theme` | 1, 11, 17c |
| Theme Builder | The tool that makes themes. It is a store app in scope `sn_theme_builder`. Videos say it is for `admin` only; the documents and the route ACL name `ui_builder_admin`. | Store application | 1, 11, 15 |
| theme customization and theme property | Two more theme tables. The theme property table lists theme hooks with display names. It holds data about hooks, not the values of a theme. | `sys_ux_theme_customization`, `sys_ux_theme_property`, `sys_ux_theme_property_schema` | 11, 16, 17c |
| theme hook | A CSS custom property that a theme sets and a component reads, such as `--now-color--primary-1`. Chapter 12 calls it a named design value of the Now Design System. | `sys_ux_style`; catalogue in `sys_ux_theme_property` | 7, 11, 12, 13 |
| tombstone | A file in a repository that marks a deleted record. It holds the record with action `DELETE`, a `sys_update_version` row and a `sys_metadata_delete` row. The safe test for a tombstone is the `sys_metadata_delete` child. | Application repository, folder `author_elective_update/` | 16, 17b |
| toolbox | The list of components that an author can add to a page. | `sys_uib_toolbox_component` (label "Builder Component"), `sys_uib_toolbox_group` | 7, 12, 13 |
| transform data broker | A data resource definition with a server script. The script is a function named `transform` that takes the inputs and returns the output. | `sys_ux_data_broker_transform` (label "Data Broker Server Script") | 5, 15, 16, 18 |
| transform script | A client script with `type=transform`. A scripted property value points to it. | `sys_ux_client_script` | 6 |
| `TRANSLATION_LITERAL` | A typed value for a text that the platform can translate. Every such message is also listed in `required_translations` of the page. | JSON in `sys_ux_macroponent` fields | 4, 7, 17b |
| transpiler | In this book, a prompt that makes a model write UI Builder records as update set XML. | none | 12, 18 |
| `TRIGGER_ACTION` | The generic action of the Action bar component. Its payload names the action, as in `{"actionName":"sysverb_ws_save"}`. | Keyboard shortcut definitions; `action_key` | 6, 11 |
| `triggers` | A node key for keyboard shortcut triggers. `SHORTCUT` is the only trigger type seen. | `composition[].triggers` | 4 |
| typed value | A JSON object with a `type` key that gives a value or a way to get it. Chapter 4 lists every type. Chapter 7 points to chapter 5 for the same language. | JSON in `sys_ux_macroponent` and `sys_ux_screen` fields | 4, 5, 7, 17b |

## U

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| UI action | A button, link or menu item on a classic form or list. Some fields on the same row place it on a workspace form. | `sys_ui_action` | 9, 10, 13 |
| UI Builder | The tool that builds and edits pages. Short form: UIB. A speaker calls it "just a page configuration tool". | Menu **All** > **Now Experience Framework** > **UI Builder**; scope `sn_ui_builder` | 1, 4, 12, 17a, 17b |
| UI Builder agent | An AI helper inside UI Builder. | UI Builder | 1 |
| UI Builder Hook | A record that can attach a message to a screen. The one row on the instance warns about duplicated variants. | `sys_uib_hook` | 3, 8, 17a |
| UI interaction | A reusable flow of user interface steps and logic. A component event, a page event or a declarative action starts it. The UI interaction builder is the tool for it. Its canvas is empty on dev435256, also after the update to UI Builder 30.1.12, and also in a browser with no extensions as another user. The cause: the builder asks at start for the `sn_diagram_builder_instance` row `9e5cf921436352109d3da2e285b8f22c`, and the row is not on the instance (chapter 10, section 10.5.6). The row and 35 more Diagram Builder records are files of the app `sn_ui_int_modals`. An update of four store apps and a "Repair Application" did not load them. So the builder was not seen on dev435256. [PDI] [TEST] | `sys_ui_interaction`, `sys_ui_interaction_type`, `sys_ui_interaction_step_definition` | 1, 8, 10, 15 |
| UI macro | A reusable piece of Jelly. It is not part of UI Builder. | `sys_ui_macro` | 13 |
| UI Page | A classic page record. The SDK puts a bundled JavaScript application into it. | `sys_ui_page` | 12, 13 |
| UI11, UI15 | Older classic user interfaces before UI16. Speakers list UI11, UI15 and then UI16. | Package names such as "UI11 - Navpage layout with multiple panes (DEPRECATED)" | 1, 11 |
| UI16 | The main user interface that came before Next Experience UI. The name today is Core UI. This book calls its pages classic pages. | Classic pages such as `incident_list.do` | 1, 11 |
| `ui_builder_admin` | The role that the documents name for almost every UI Builder task. It contains `canvas_user`, `workspace_admin` and `ui_interaction_admin`. | `sys_user_role` | 3, 15 |
| `ui_notification_route` | A table that extends `notification_route`. It has 2 rows: "Agent Workspace" and "Next Experience Route". The page property `chrome_notification_uiRoute` of a workspace points at the first one. [PDI] | `ui_notification_route`; `sys_ux_page_property` with `name` = `chrome_notification_uiRoute` | 3, 9 |
| `UIB` (browser database) | An IndexedDB database in the browser. It is the cache of the UI Builder editor. It has 35 stores, each named `<NAME>_CACHED`. The store `COMPONENT_LIST_ALL_CACHED` holds the component list of the toolbox. The editor menu has **Clear UI Builder cache**. [TEST] | Browser IndexedDB, database `UIB` (version 1) | 12, 16 |
| `uib.*` user preferences | User preferences that the builder home writes for the author. `uib.recents` holds the recently opened files as a JSON array. `uib.favorites` holds the starred files. `uib.homepage.mode` is `card` or `list`. Every page open rewrites `uib.recents`. So a comparison test must ignore these rows. [TEST] | `sys_user_preference.name` | 16, 17a |
| UIBM | The prefix in the names of the test records of this book, such as "UIBM UIB Scoped". | Test records on the PDI | 2, 3, 9, 12, 13, 14, 16, 18 |
| UIBT | The prefix of the transpiler test ids in chapter 18, such as UIBT-04. | Test list | 13, 17b, 18 |
| `uiBuilder` block | A block in an entry of `now-ui.json`. A component shows in UI Builder only when its entry has this block. Its keys include `label`, `icon` and `category`. | `now-ui.json` | 7, 12, 17b |
| `UNARY` | A typed value for a formula with one operand. The operators seen are `NOT` and `NEGATE`. | JSON in `sys_ux_macroponent` fields | 4, 5, 7 |
| Unified Navigation | The header of Next Experience UI. It holds the logo, the menus, the search box and the user menu. | `sys_ux_app` "Unified Navigation app shell"; `sys_polaris_menu_config`, `sys_polaris_configurable_menu_item`, `sys_polaris_utility_menu_config` | 1, 9, 11, 17c |
| `unique_name` (page property) | A generated key of a page property. One form is `<scope string>.<registry sys_id>.root.global.<property name>`. A Table API insert fills it. An update set commit and a Fluent install leave it as written. [TEST] | `sys_ux_page_property` | 3, 13, 16 |
| `update_guid_history` | A field of an update set row. It lists pairs `<update_guid>:<payload_hash>`, newest first. A second import of a changed row needs the earlier `update_guid` in this list. Without it the preview reports "Found a local update that is newer than this one". [TEST] | `sys_update_xml.update_guid_history` | 16, 18 |
| update set | A named group of recorded changes that moves between instances. | `sys_update_set`, `sys_update_xml` | 4, 5, 12, 13, 14, 16 |
| Upgrade Center | The platform tool for upgrades. It lists the skipped records of an upgrade and takes the review answers. | Upgrade History; `sys_upgrade_history`, `sys_upgrade_history_log` | 16 |
| user criteria | Records that describe users by group, company and similar fields. Two tables add them to an audience. | `user_criteria`; `sys_ux_criteria_m2m_inclusion`, `sys_ux_criteria_m2m_exclusion` | 3, 15 |
| user preference | A stored setting of one user. | `sys_user_preference` | 11, 17c |
| UX ACL types | The ACL types `ux_route`, `ux_page` and `ux_data_broker`. A UX ACL finds its target by the text in its name. | `sys_security_type`; `sys_security_acl.type` | 13, 15, 16, 18 |
| UX Actions Configuration | A named anchor for actions. It holds no logic. Links to declarative actions and form action layouts hang on it. | `sys_ux_action_config`, `sys_ux_m2m_action_assignment_action_config` | 9, 10, 17c |
| UX form action | A wrapper that points to one UI action or to one declarative action. A layout item can only pick a wrapper. | `sys_ux_form_action` | 10, 13, 17c |
| UX form action layout | The action bar for one table in one action configuration. | `sys_ux_form_action_layout`, `sys_ux_form_action_layout_group` | 3, 10, 18 |
| UX Framework, UXF | The name of the framework in records. "UXF" means user experience framework. Chapter 2 uses it for the platform part that reads the records and draws the page. | Plugin, property and table names | 1, 2 |
| UX Interface and UX Type | JSON schemas for properties. A custom configuration input is the editor for any property that implements a given interface. | `sys_ux_interface`, `sys_ux_type`, `sys_uib_config_component` | 4, 7 |
| UX record, UX row | A row in a `sys_ux_*`, `sys_uib_*` or `sys_declarative_*` table. | Those tables | 14, 16 |
| `ux_data_broker` ACL | The ACL type that controls who can run a data resource. In practice the `execute` operation is the gate for transform data brokers. | `sys_security_acl` | 5, 13, 15 |
| `ux_page` ACL | One of the three UX ACL types. Rows seen on the instance are `now.build.ui` and `now.workspace.agent`. | `sys_security_acl` | 15 |
| `UXEVENT` | The value of `sourceEventDefinition.type`. It marks the source event of a mapping. | Event mappings | 3, 4, 6 |
| UXF client action | A declarative action with the value `uxf_client_action` in "Implemented as". It uses the fields `client_action` and `payload_map`. The platform "New" button of a list is one. | `sys_declarative_action_assignment.client_action` | 1, 10, 17c |
| `UxListMenuConfig()` | The Fluent function that writes a list menu configuration with its categories, lists and list audiences. | `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability_m2m_list` | 9, 13 |
| UXR Base Experience Shell | The base app shell. It gives base functions only and has no visual components. Four other shipped shells extend it. | `sys_ux_macroponent` `76a83a645b122010b913030a1d81c780`, scope `sn_canvas_blank` | 2, 17a |

## V

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| variant | One version of a page for one audience or condition. Chapters place it differently: one `sys_ux_screen` row (chapters 8, 15, 16), one macroponent per variant (chapter 4), or one screen row plus one macroponent row (chapter 17a). In theming, "variant" means a style layer such as dark. | `sys_ux_screen`; `sys_ux_macroponent`; for themes `sys_ux_style` with `type` = `variant` | 1, 2, 4, 8, 11, 15, 16, 17a |
| Vega | The shipped theme "Default Vega theme for Builders". It extends Polaris. | `sys_ux_theme`, scope `sn_ui_builder` | 1, 11 |
| vendor code | The company code of an instance. It is in the scope name and in the tag of a custom component. Only the vendor code goes into the URL of a scoped experience. | Scope names such as `x_906694_uibm_a`; URL `/x/<vendor>/` | 2, 12, 14 |
| view | A named layout for a list or a form. | `sys_ui_view` | 9, 13, 17c |
| view rule | A rule that chooses the view for a record in a workspace. The page property `viewRuleConfigId` points to its configuration. | `sys_ux_view_rules_configuration` | 3, 9, 17c |
| viewport | A place on a page where another page renders. The other page is a full macroponent of its own. Chapter 16 also uses the word once for the visible part of the browser window. | `composition[]` with `definition.type` = `MACROPONENT_VIEWPORT` or `MACROPONENT_VIEWPORT_HEADLESS` | 2, 3, 4, 7, 8, 9, 17b |

## W

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| WCAG | Web Content Accessibility Guidelines. The contrast checker of Theme Builder uses WCAG 2.1. | Theme Builder; component guidelines | 11, 12, 13 |
| web component | A custom HTML tag that a browser can run without an extra library. ServiceNow tags start with `now-` or `sn-`. | `sys_ux_lib_component` (label "UX Component Definition") | 1, 7, 12 |
| webpack | A tool that joins JavaScript modules into one file. A built component bundle is one webpack file. | Built component bundles | 12 |
| WEP | Web Experience Platform. One community article says it is also known as UI Builder. | none | 1 |
| workspace | One screen where an agent does a whole job. In records it is one type of experience. | `sys_ux_page_registry` | 1, 2, 9 |
| Workspace App Shell | The app shell for configurable workspaces. It is the same record for all workspaces. Page properties make the differences. Export files from 2022 show it as "Agent Workspace App Shell". | `sys_ux_macroponent` `c276387cc331101080d6d3658940ddd2`, scope `sn_app_shell_aw` | 2, 9, 17a |
| Workspace Builder | A simpler tool that creates a workspace from App Engine Studio or ServiceNow Studio. It does the first setup. UI Builder is the full tool for the pages. | Store application | 1, 9, 17c |
| `Workspace()` | The Fluent function that creates a workspace from one call. Its page keys are `home`, `list`, `record` and `simple-list`. | `sys_ux_page_registry` and the other skeleton tables | 9, 13, 18 |
| `workspace_admin` | A builder role. The documents name it on page template and component setup pages. | `sys_user_role` | 3, 15 |
| wrapper application | An older pattern: a scoped application that holds only the workspace. The workspace works on the tables of another application. | none | 14 |
| WYSIWYG | "What you see is what you get". | UI Builder editor | 1 |

## X

| Term | Plain meaning | Main table or place | Chapter |
|---|---|---|---|
| `x_` application scope | A normal scoped application. Its scope string starts with `x_` and the vendor code. This book calls it one of the three scope cases. | `sys_app`, `sys_scope` | 13, 14, 18 |
| `x_sn_` and `x_snc_` scopes | Scope strings that start with `x_sn_` or `x_snc_`. A business rule may give their route ACL the prefix `now.`, not `x.<vendor>.`. The sources disagree, so test first. | `sys_scope`; `sys_security_acl.name` | 3, 9, 14, 15, 18 |
