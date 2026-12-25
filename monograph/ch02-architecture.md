# Chapter 2. How a page reaches the screen

A user types a URL. The platform reads a chain of records and draws a page. This chapter follows that chain from the URL to the pixels. Chapter 3 gives every field of the experience tables. Chapter 4 gives every JSON key of `sys_ux_macroponent`.

Most facts here come from the instance dev435256. Others come from exported apps on GitHub and GitLab, from write tests, from the official documents and from videos. The UIBT write tests of 2026-11-27 ran on the same instance with UI Builder 30.1.12. The text names each one by its test id, for example "test UIBT-01". Each sentence or table row carries a tag for its evidence. The tag [GH] marks a GitHub or GitLab repository. The tag [NPM] marks the source of an npm package.

The row counts in this chapter come from one dump of dev435256. [PDI] The write tests added a few rows after that dump. [TEST] For example, `sys_ux_page_registry` had 150 rows in the dump and has 154 rows after the tests. [PDI] So a new count on the instance can be a little higher than a count in this chapter.

## 2.1 The terms in this chapter

| Term | Plain meaning | Record |
|---|---|---|
| Experience | A user interface that lives at one URL path. A workspace is one type of experience. | `sys_ux_page_registry` |
| UX Framework (UXF) | The platform part that reads these records and draws the page. | none |
| App shell | The frame that is the same on every page of one experience: header, menus, tabs. | `sys_ux_macroponent` with `category` = `chrome` |
| Parent app | An outer frame that wraps many experiences. Unified Navigation is the main one. | `sys_ux_app` |
| App configuration | The record that routes and screens point to. | `sys_ux_app_config` |
| Page property | A named setting of one experience. The app shell reads it. | `sys_ux_page_property` |
| Route | One URL segment after the experience path, with its parameters. | `sys_ux_app_route` |
| Screen collection | A named group of variants. UI Builder shows it as a "page". | `sys_ux_screen_type` |
| Screen | One variant of a page. It joins a route to a page macroponent. | `sys_ux_screen` |
| Audience | A rule on roles and user criteria that limits who gets a variant. | `sys_ux_applicability` |
| Macroponent | A record that describes a piece of user interface as JSON. | `sys_ux_macroponent` |
| Component | A building block on a page, for example a button or a list. | `sys_ux_macroponent`, other `category` values |
| Data resource | A named source of data on a page. It runs a data broker. | JSON in `sys_ux_macroponent.data` |
| Data broker | The definition record behind a data resource. | `sys_ux_data_broker_*` tables |
| Event | A named signal that a component or page sends. | `sys_ux_event` |
| Viewport | A place on a page where another page renders. | a node in `sys_ux_macroponent.composition` |

The official glossary defines an app shell as "the static elements of a web experience (for example, the header, footer, and menu navigation)". [DOC] It defines a variant as "The version of a UI Builder page with access controlled by role or condition". [DOC] It defines a macroponent as "A core data structure that drives UI Builder pages. Its fields contain JSON data that builds the page." [DOC]

A ServiceNow speaker gives the same picture in other words. An experience is "the user interface of a particular part or workflow of an application". [VID QjHOqdHRybk 24:24] The user goes to a page, and the variant is the user interface that the user sees. [VID QjHOqdHRybk 37:52] Another speaker says "page = route, variant = content". [VID E9FhNpk0Mwk 2:27]

The instance has no table named `sys_ux_macroponent_category`, `sys_ux_app_category` or `sys_ux_composition`. [PDI] The composition is a JSON field, `sys_ux_macroponent.composition`. [PDI] The category is a choice field, `sys_ux_macroponent.category`. [PDI] A variant is a `sys_ux_screen` row. [PDI] An audience is a `sys_ux_applicability` row. [PDI] One video reports that an AI tool queried a table named `sys_ux_experience`, and the instance did not have that table. [VID TU81XYF3TEs 0:50]

## 2.2 The chain of records

The chain has eight links. Each link is a reference field or a value inside JSON.

| Step | From | Field or JSON key | To |
|---|---|---|---|
| 1 | URL segment after the prefix | matches `sys_ux_page_registry.path` | the experience row |
| 2 | `sys_ux_page_registry` | `parent_app` | `sys_ux_app` (the outer frame) |
| 3 | `sys_ux_page_registry` | `root_macroponent` | `sys_ux_macroponent` (the app shell) |
| 4 | `sys_ux_page_registry` | `admin_panel_table` + `admin_panel` | `sys_ux_app_config` |
| 5 | `sys_ux_page_property` | `page` | `sys_ux_page_registry` (settings for the shell) |
| 6 | `sys_ux_app_route` | `app_config`, `route_type`, `screen_type` | `sys_ux_app_config` and `sys_ux_screen_type` |
| 7 | `sys_ux_screen` | `screen_type`, `app_config`, `macroponent` | the collection, the app configuration, the page |
| 8 | `sys_ux_macroponent` (page) | `composition`, `data`, event mappings | components, data brokers, client scripts, events |

Nothing in `sys_ux_app_config` points to the experience. [GH] The link runs from `sys_ux_page_registry.admin_panel` to `sys_ux_app_config`. [GH] Routes and screens point to the app configuration. [GH] A support engineer calls the app configuration "the main configurable item; everything else points to it". [VID gvdBt-_rSbU 1:37]

![Record relationships from the experience to the page](../diagrams/ch02-record-graph.svg)

The request follows the same chain at run time.

![Request flow from the URL to the rendered page](../diagrams/ch02-request-flow.svg)

The flow diagram shows a logical order. Tests UIBT-106 and UIBT-112 show one fact about the real order. [TEST] The access check does not stop the load. For a refused user the shell, the shell calls and the data call of the page all answer HTTP 200, with data. The refusal is drawn in the content area afterwards. Test UIBT-200 found where the decision is carried. [TEST] It is in the HTML document of `GET /now/<path>/<route>`, not in an API call. In that document, `uxGlobals.experienceConfigs[...].appRouteConfiguration.forwardedRoutes` maps the refused route to `custom403`. The browser then loads the page macroponent "custom403". The same document holds an early data request for the real page (`forOffDocumentEvaluation`). That is why the page data still runs. Chapter 15, section 15.4.11, has the detail.
So a refused page still runs its data resources. The route ACL protects the view, not the data (chapter 15, section 15.4.11). [TEST]

## 2.3 URL forms

### 2.3.1 The general shape

A support engineer gives this shape for an experience URL. [VID gvdBt-_rSbU 1:37]

```
/now/<path>/<route>/<field values...>/params/<key>/<value>/...
```

| URL part | Stored in | Rule |
|---|---|---|
| `/now/` | not stored on the experience row | prefix for experiences whose scope string is `global` or a ServiceNow store scope [TEST] [PDI] |
| `<path>` | `sys_ux_page_registry.path` | may hold a slash, for example `nav/ui` [PDI] |
| `<route>` | `sys_ux_app_route.route_type` | the segment right after the path [VID gvdBt-_rSbU 1:37] |
| `<field values>` | names in `sys_ux_app_route.fields` | required; the order matters [VID QjHOqdHRybk 39:34] |
| `params/<key>/<value>` | names in `sys_ux_app_route.optional_parameters` | optional; pairs in any order [VID QjHOqdHRybk 39:34] |

The instance stores only `path`, `route_type`, `fields` and `optional_parameters`. [PDI] The instance does not store the full URL shape on any record. [PDI]

Required parameters come first, and their order matters. [VID QjHOqdHRybk 39:34] Optional parameters come after the segment `params` as name and value pairs. [VID QjHOqdHRybk 39:34] One video shows the example `.../home/blue/params/shape/square`. [VID 4UxdWqlAuqw 1:33] A missing required parameter gives a "not found" page. [VID QjHOqdHRybk 39:34] [VID -OicoBuL4pY 9:08] [TEST]

Test UIBT-05 proved these rules on dev435256. Its route has `sys_ux_app_route.fields` = `table,sysId` and `sys_ux_app_route.optional_parameters` = `extra`. [TEST]

| URL after `/now/uibm-t05` | Result |
|---|---|
| `/record/problem/abc123` | The page shows `table=problem`, `sysId=abc123` and an empty `extra`. |
| `/record/problem/abc123/params/extra/hello` | The page shows `extra=hello` too. |
| `/record/problem` (no `sysId`) | "Page not found" |
| `/record` (no parameter) | "Page not found" |

All rows: [TEST]. The browser title of the last two rows is "Not found | UIBM T05 URL Params | ServiceNow". [TEST]

Real URLs from the sources:

| URL | What it opens | Evidence |
|---|---|---|
| `/now/nav/ui/home` | Next Experience home | [VID _l_HTDZ9Hc0 5:39] |
| `/now/app-manager/home/plugin/id/com.glide.hub.action_step.jsonparser/details` | a page of the Application Manager experience | [PDI] |
| `.../record/kb_knowledge/-1` | a new knowledge record in Service Operations Workspace | [VID BbkUbv8BfAI 42:32] |
| `/now/uibm-globalapp/home` | a test workspace in a named app in global scope | [TEST] |
| `/x/906694/uibm-uib-scoped/home` | a test experience in scope `x_906694_tt10` | [TEST] |
| `/x/759224/menu-builder/home` | the Menu Builder experience, from `sys_app_module.query` | [GH] |
| `/now/builder/ui/experience/<sys_ux_page_registry.sys_id>` | UI Builder, open on one experience | [GH] |

### 2.3.2 The `/now/` and `/x/<vendor>/` prefixes

The prefix comes from the scope of the `sys_ux_page_registry` row. [TEST] No field on the row holds the prefix. [TEST] `sys_ux_page_registry.path` never holds the prefix. [TEST]

| Scope of the experience row | URL | Evidence |
|---|---|---|
| Global (`sys_scope` = `global`) | `/now/<path>/` | [TEST] |
| A named application whose scope string is `global` | `/now/<path>/` | [TEST] |
| A customer scope `x_<vendor>_<app>` | `/x/<vendor>/<path>/` | [TEST] |
| A ServiceNow store scope such as `sn_sow` | `/now/<path>/` | [PDI] |

The write tests proved the first three rows on dev435256. [TEST] The fourth row comes from shipped experiences such as Service Operations Workspace at `/now/sow/`. [PDI] A workspace in scope `x_906694_uibm_a` has `path` = `uibm-scoped`. [TEST] The URL `/now/uibm-scoped/home` answers "The page you are looking for could not be found." [TEST] The URL `/x/906694/uibm-scoped/home` works. [TEST]

Two later tests confirm the table. Test UIBT-03 wrote an experience into a named application whose scope string is `global`. Its URL is `/now/uibm-t03`. [TEST] Test UIBT-80 installed an experience in the scope `x_906694_uibm_tf` from Fluent source. Its page runs at `/x/906694/uibm-t80/home`. The URL `/now/uibm-t80/home` gives "The page you are looking for could not be found". [TEST]

Only the vendor code goes into the URL. [TEST] The app part of the scope name, such as `uibm_a` or `tt10`, does not go into the URL. [TEST] So two apps of the same vendor share one URL name space. [TEST]

The Fluent SDK documents give `/now/<path>` as the example URL. [SDK] That form is wrong for an `x_` scope on this instance. [TEST] Many videos also show `<instance>/now/<url path>` as the address of an experience. [VID Y8gfGxmj-zM 2:25] [VID 2gp_fgKEWcc 2:00] Those videos do not say which scope the experience is in.

The rule for vendor prefixes other than `x_` and `sn_` is not confirmed. [UNSURE]

Exported apps show one more detail. Two apps have route ACL names that start with a number that is not in the scope name. [GH] One example is `x.447499.911workspace.*` in scope `x_snc_911_operat_0`. [GH] The note writer reads that number as the code of the instance that created the record. [UNSURE] A Share project shows the other case: scope `x_snc_agentpad` gives the ACL name `x.snc.agent-scratchpad.*`. [SHARE]

The Cafeteria Management app fits the tested rule. [GH] Its scope is `x_1183263_servic_0`, and its `path` is `cafteria-management-workspace`. [GH] Its route ACL has the name `x.1183263.cafteria-management-workspace.*`. [GH] The spelling "cafteria" is the spelling of the author. Chapter 18 gives the full rule for the ACL name and its exceptions.

### 2.3.3 Classic pages inside the Next Experience frame

A classic page, such as a list or a form of the older user interface, also has an experience URL. The official documents give this script line. [DOC]

```js
top.window.location.href = "/now/nav/ui/classic/params/target/" + encodeURIComponent(currentPath)
```

The URL has the same parts as any other experience URL. [PDI]

| URL part | Record on dev435256 |
|---|---|
| `nav/ui` | `sys_ux_page_registry.path` of the experience "Unified Navigation App" |
| `classic` | `sys_ux_app_route.route_type` of route `a239f71a070c20105fca5d1aead300d6` |
| `params/target/<value>` | `sys_ux_app_route.optional_parameters` = `target`; the route has no `fields` |

The route points to the screen collection "Classic". [PDI] The collection has one screen, "Classic Default", with `order` 0. [PDI] The screen has `macroponent_config` = `{ "target" : "home.do", "bare" : true }`. [PDI] So the default target is `home.do`. [PDI]

The page macroponent "Classic" has one prop, `target`. [PDI] Its composition has one element, `legacy_screen_1`. [PDI] That element uses the component `sn-legacy-screen`. [PDI] The component has a prop `src` with the description "The url of the classic screen to load". [PDI] Read-only case UIBT-135 read the code of the app shell. The code is in `sys_ux_lib_asset.content` of the asset `polaris-app-shell/index`. [PDI] The code defines `sn-legacy-screen` with `view:()=>null`. So the component draws nothing. [PDI] The app shell itself makes the frame: `<iframe id="gsft_main">`, with the target as its `src` and the slot `core-ui`. [PDI] So a record does say that an iframe is used. Nobody opened the DOM, so the place of the iframe on the page is not seen. [UNSURE]

A video shows the same thing from the browser side. On a classic page inside the frame, only the top part is Next Experience. [VID LQ55UUudd24 9:09] The content area is the classic user interface. [VID LQ55UUudd24 9:09]

Section 2.13 walks this chain as a third small example.

### 2.3.4 Other URL forms in the sources

| Form | Meaning | Evidence |
|---|---|---|
| `/now/workspace/<workspace name>` | the older Agent Workspace name space | [VID 3SOiAN_1acE 11:50] |
| `sys_ux_page_registry.path` = `workspace/agent` | the Agent Workspace row; `active` = false on dev435256 | [PDI] |
| `sys_ux_page_registry.path` = `build/ui` and `builder/ui` | two UI Builder rows; see section 2.12 | [PDI] |
| `/nav_to.do?uri=/sys_ux_app_config.do?sys_id=<sys_id>` | the "Configure workspace" link stored in `chrome_header` | [PDI] [GH] |

The system property `glide.uxf.framebuster_enabled_paths` holds `/now/nav/ui,/now/demo/baseaw,/now/app-manager`. [PDI] This value confirms the full path form `/now/<path>`. [PDI]

## 2.4 Step 1: the experience, `sys_ux_page_registry`

The table label is "UX Application". [DOC] [PDI] dev435256 had 150 rows in the dump and has 154 rows after the write tests. [PDI] Each row is one experience. A speaker says the table is under the Now Experience Framework menu. [VID QjHOqdHRybk 25:14]

![The UI Builder list of experiences](../images/02-uib-experiences-list.jpg)

The fields that drive the page load are few.

| Field | Type | What it holds | Example (Service Operations Workspace) |
|---|---|---|---|
| `sys_ux_page_registry.path` | string | the URL path of the experience | `sow` [PDI] |
| `sys_ux_page_registry.title` | translated_field | the name of the experience | Service Operations Workspace [PDI] |
| `sys_ux_page_registry.active` | boolean | on or off | true [PDI] |
| `sys_ux_page_registry.root_macroponent` | reference to `sys_ux_macroponent`; label "App Shell UI" | the app shell | `c276387cc331101080d6d3658940ddd2` Workspace App Shell [PDI] |
| `sys_ux_page_registry.parent_app` | reference to `sys_ux_app`; label "Parent App" | the outer frame | `c86a62e2c7022010099a308dc7c26022` Unified Navigation app shell [PDI] |
| `sys_ux_page_registry.admin_panel_table` | table name | the table of the configuration record | `sys_ux_app_config` [PDI] |
| `sys_ux_page_registry.admin_panel` | document id | the configuration record | `4d69d0ed73c4301045216238edf6a7ea` [PDI] |
| `sys_ux_page_registry.page` | reference to `sys_ux_page` | the legacy shell; see section 2.12 | empty [PDI] |
| `sys_ux_page_registry.auth_routes` | JSON | routes for login and logout on a public experience | empty [PDI] |

One exported portal experience has `auth_routes` = `{"login":"login","logout": "login"}`. [GH] The values are `sys_ux_app_route.route_type` values of that portal. [GH] That portal row has an empty `parent_app`. [GH] A video says that a UI Builder portal opens outside the Unified Navigation frame. [VID rK7JuNJrLEw 49:55]

The experience `nav/ui` on dev435256 has `auth_routes` = `{ "custom404":"custom404", "custom403":"custom403" }`. [PDI] So the JSON can also name routes for error pages. [PDI] Test UIBT-207 proved the three keys `custom404`, `custom403` and `login` on the Portal App Shell. [TEST] Each value is a route name of the same experience. The Workspace App Shell ignores the registry field (chapter 15, section 15.10.2).

One video says the app configuration holds an "Auth route" JSON. [VID 6AXWj4RRiSs 3:15] The dictionary on dev435256 has `auth_routes` on `sys_ux_page_registry` and no such field on `sys_ux_app_config`. [PDI] This chapter follows the dictionary.

In the dump, 81 of the 150 rows have `parent_app` = "Unified Navigation app shell". [PDI] These experiences render inside the Unified Navigation frame. [PDI] After the write tests, the count is 85 of 154 rows. [PDI] In both counts, 34 rows have an empty `parent_app`. [PDI]

One GitHub note calls `parent_app` a reference to `sys_ux_page_registry`. The dictionary on dev435256 shows a reference to `sys_ux_app`. [PDI] This chapter follows the dictionary.

A category row can tag the experience. `sys_ux_registry_m2m_category` links the row to `sys_ux_experience_category` "Workspace". [PDI] The link fields are `sys_ux_registry_m2m_category.page_registry` and `sys_ux_registry_m2m_category.experience_category`. [PDI] Seven shipped experiences on dev435256 have a category row. [PDI] Two test workspaces from the Fluent SDK have one too. [TEST] The category does not take part in the page load. The experience of test UIBT-01 and the other generated experiences load with no category row. [TEST] UIBT-01 The one row is enough to list the experience in the Workspaces menu. A new session shows the entry; a running session keeps its old menu (test UIBT-11, section 9.11). [TEST]

The Create experience dialog in UI Builder fills these fields. The dialog asks for Name, App Shell UI, URL path, Landing path and Roles. [DOC]

![The Create experience dialog](../images/10-create-experience-dialog.jpg)

## 2.5 The access check: the route ACL

An access control list (ACL) rule guards the experience. UI Builder writes it when a user creates an experience. [TEST]

| Record | Field | Value for a Global experience | Value for an `x_` experience |
|---|---|---|---|
| `sys_security_acl` | `name` | `now.uibm-uib-global.*` | `x.906694.uibm-uib-scoped.*` |
| `sys_security_acl` | `type` | `ux_route` (`b9eb8a1b873303002941b53046cb1234`) | the same |
| `sys_security_acl` | `operation` | read | read |
| `sys_security_acl_role` | `sys_user_role` | canvas_user | canvas_user |

All rows in this table are [TEST]. The test chose the role canvas_user in the Roles field. [TEST] The ACL name copies the URL, with dots in place of slashes. [TEST] Exported apps show the same pattern, for example `now.conference-notes.*`. [GH]

The official text for the Roles field says: "If you leave this field empty, the experience is open to all logged-in users by default." [DOC] Test UIBT-09 does not support this for an experience with no route ACL of its own. [TEST] Test UIBS-11 ran the dialog with an empty Roles field. [TEST] The dialog still made the ACL `now.<path>.*`, with no role row. So an empty field does not mean "no ACL". Test UIBT-200 then opened four such experiences with real logins. [TEST] The ACL has the script `isLoggedIn()`. A logged-in user with no role passed the route check. A guest went to the login page. So the official text is right for an experience that Create made with an empty Roles field: every logged-in user gets in. Chapter 15, section 15.3.1, has the detail.

**The security rule in one place.** Tests UIBT-106, UIBT-112, UIBT-200 and UIBT-207 give it. [TEST]

- The route ACL protects the view. Table ACLs, field ACLs and data broker ACLs must protect the data.
- A refused page still sends its data requests. Every call is HTTP 200.
- A user with no table access gets no rows.
- A refused user cannot run a transform data broker whose `execute` ACL needs a role that the user lacks. The answer is 403.
- The route ACL gives the data no protection of its own. A refused user who holds the data broker role ran the data broker.
- A data broker `execute` ACL with no role is open to every logged-in user, also to a refused one. A guest gets 403.

Chapter 15 covers the UX ACL types.

**Who gets in: the test with non-admin users.** Test UIBT-09 ran on 2026-11-28 on dev435256. [TEST] It opened pages as users with and without roles (section 15.4.9). The results are these. [TEST]

- A page with no route ACL of its own is NOT open to every logged-in user. Two `ux_route` ACLs with the name `*` decide. One asks for `canvas_user`. The other asks for `delegated_developer`, `sn_app_eng_studio.admin` or `sn_app_eng_studio.user`.
- A specific ACL `now.<path>.*` wins over `*`. A user with only `canvas_user` did not get a page whose ACL asks for another role.
- No base role is needed for the shell. A user with no role still gets the Polaris header.
- A refusal is HTTP 200. The title is "Access Denied | (experience name) | ServiceNow". The content area shows "Security constraints prevent access to requested page". A page in the Portal App Shell shows another text (chapter 15, section 15.4.9).
- The HTML of a refused page still holds the sys_id of the page macroponent.
- `admin` opens every page.

**One rule for every scope case.** Tests UIBT-106 and UIBT-112 repeated the test with real logins, in Global, in a named app in the global scope and in two `x_` scopes. [TEST]

- The user needs a role of the experience's own route ACL. With no own route ACL, the `*` ACL decides, and the user needs `canvas_user`.
- The most specific ACL name decides alone: `now.<path>.<route>` beats `now.<path>.*`, and that beats `*`. The ACLs do not combine.
- A page in an `x_` scope needs `x.<company code>.<path>.*`. A `now.<path>.*` ACL there is ignored at run time.
- UI Builder looks up `now.<path>.*` in every scope. So its Roles label is wrong for `x_` scope pages in both directions.
- A refused page still runs its data resources. The answer of `POST /api/now/uxf/databroker/exec/macroponent` held incident rows for a refused user who has `itil`. Table ACLs, field ACLs and data broker ACLs must protect the data.

Chapter 15, section 15.4.11, has the tables.

## 2.6 The outer frame: the parent app, `sys_ux_app`

Most experiences render inside an outer frame. The frame is a parent app. A speaker says the parent app shell wraps many experiences and came with Unified Navigation in the San Diego release. [VID QjHOqdHRybk 27:46] Inside it, the parent takes over search, help, the user profile, Now Assist and theming. [VID QjHOqdHRybk 27:46]

The table label of `sys_ux_app` is "UX Parent Application". [PDI] On dev435256 the row is `sys_ux_app` `c86a62e2c7022010099a308dc7c26022`, "Unified Navigation app shell", in scope `polaris_app_shell`. [PDI]

| Field | Value | Meaning |
|---|---|---|
| `sys_ux_app.shell_root` | `f51912f4c700201072b211d4d8c26010` "Unified Navigation App Shell" | the frame macroponent, `category` = `chrome` [PDI] |
| `sys_ux_app.primary_experience` | `a84adaf4c700201072b211d4d8c260b7` "Unified Navigation App" | the experience with `path` = `nav/ui` [PDI] |
| `sys_ux_app.multiple_experiences` | true | the frame hosts many experiences [PDI] |
| `sys_ux_app.theme` | Polaris (`31bf91ae07203010e03948f78ad30095`) | the theme of the frame [PDI] |
| `sys_ux_app.user_preference_namespace` | `glide.ui.polaris` | the prefix for user preferences [PDI] |
| `sys_ux_app.shell_root_config` | `{ "globalNavigationConfig": { "type":"APP_PROPERTY", "id":"globalNavigationConfig" } }` | feeds a prop of the frame from `sys_ux_app_property` [PDI] |

The frame macroponent is small. Its whole composition is 4 KB. [PDI] The composition has an element `snCanvasAppshellLayout` and, inside it, an element `polarisLayout`. [PDI] The element `polarisLayout` has this property binding. [PDI]

```
headerConfig: "@elements.snCanvasAppshellLayout.activeExperienceChromeSettings"
```

So the header of the frame reads the chrome settings of the active experience. [PDI] The `chrome_header` page property of the experience drives the Polaris header. [PDI]

dev435256 has 22 `sys_ux_app` rows. [PDI] Other frames include "Unified Developer App Shell", "ServiceNow Studio Base App", "ACE Base App", "IAR Base App" and "Builder App Shell". [PDI] Chapter 11 covers the Next Experience frame in detail.

## 2.7 The app configuration, `sys_ux_app_config`

The table label is "UX App Configuration". dev435256 has 140 rows. [PDI]

| Field | What it holds | Example (Service Operations Workspace) |
|---|---|---|
| `sys_ux_app_config.name` | the name | Service Operations Workspace [PDI] |
| `sys_ux_app_config.landing_path` | the `route_type` to open when the URL names no route | `home` [PDI] |
| `sys_ux_app_config.active` | on or off | true [PDI] |
| `sys_ux_app_config.icon` | a reference to `st_sys_design_system_icon` | stored value `workflow_outline`; display name `workflow-outline` [PDI] |
| `sys_ux_app_config.disable_auto_reflow` | a layout switch | false [PDI] |
| `sys_ux_app_config.encode_query_string` | a URL switch | false [PDI] |
| `sys_ux_app_config.default_route_type` | a string with the label "Default Route Type" | empty [PDI] |
| `sys_ux_app_config.prefetch_limits` | JSON with the label "Prefetch Limits" | empty [PDI] |

Test UIBT-138 wrote both fields. The instance stored them and sent them to the client in the page HTML. No effect showed in five cases. [TEST] So what `default_route_type` and `prefetch_limits` do is still not known. [UNSURE]

The official text says the landing path is "the prefix that people use to reach your experience homepage". [DOC] It adds: "To designate a page as the homepage, you must create a page that has a matching path." [DOC] For a Configurable Workspace the landing path "appears automatically as `home`". [DOC]

Videos show what happens when the landing path matches no page. The user sees "Page not found". [VID O9wzfnGujvY 23:25] [VID Y8gfGxmj-zM 12:12] A landing page with an empty variant shows "No contents available". [VID O9wzfnGujvY 23:25] The write test saw "No content available." on a new empty page. [TEST]

The UIBT tests give the exact runtime results on dev435256. [TEST]

- **An experience with no page.** The URL `/now/uibm-t01` loads the shell. The shell then redirects to the landing path, `/now/uibm-t01/home`. No route `home` exists, so the page shows "Page not found". The browser title is "Not found | UIBM T01 Empty | ServiceNow" (test UIBT-01). [TEST] Test UIBT-03 gave the same result in a named application. [TEST]
- **An empty page.** The route resolves, and the browser title names the page. The body shows "No content available. Contact your ServiceNow administrator for more information." (test UIBT-04). [TEST] The text is the same when `sys_ux_macroponent.composition` is empty and when it holds `[]`. [TEST]

So the two texts mean different things. "Page not found" means that no route matches the URL. "No content available" means that the route and the page exist, but the page has no content. Section 2.10.4 lists all cases.

`landing_path` values in exported apps are `home`, `911-home`, `landing`, `scratchpad` and `editor`. [GH] [SHARE] One Share project of 2023 stores the full path `now/kanban-board-project/home` in `landing_path`. [SHARE]

**`landing_path` must hold the route only.** Test UIBT-138 wrote a full path, `now/uibm-t138/page2`. The URL `/now/uibm-t138` then went to `/now/uibm-t138/now/uibm-t138/page2` and showed "Page not found". The platform appends the value to the experience path as a route. [TEST] An empty `landing_path` gives a blank page. [TEST] The Share page of 2023 was committed on this instance unchanged, and it rendered at its full URL `/now/kanban-board-project/home`. The import notes do not say that its bare URL was opened. [TEST] So the full-path form may have worked on the release of 2023, and it does not work for a new experience today. We cannot test the old release. [UNSURE] Chapter 3, section 3.5, has the detail.

## 2.8 The app shell macroponent

### 2.8.1 What an app shell is

`sys_ux_page_registry.root_macroponent` names the app shell. The app shell is a `sys_ux_macroponent` row with `category` = `chrome`. [PDI] The choice label of `chrome` is "App Shell UI". [PDI]

A speaker describes it as "the chrome around it ... your overall page template". [VID V-wu7gaAzuc 6:43] The app shell loads on the first load, and the framework loads the rest later. [VID V-wu7gaAzuc 6:43] The header and the footer are not page content. They belong to the app shell. [VID Akpc0xarW6s 32:21] The app shell also owns the loader, the login and logout screens, help and the search configuration. [VID QjHOqdHRybk 26:05]

A user picks the app shell when the user creates the experience. [VID QjHOqdHRybk 26:05] One speaker says the app shell is "really like an experience type". [VID UIpIx6n_uyg 8:54]

The workspace app shell is the same record for all workspaces. [VID nJF6zyjL0M0 15:10] Differences such as menus come from page properties. [VID nJF6zyjL0M0 15:10]

### 2.8.2 Experience kinds by app shell

The app shell sorts the experiences into kinds. A query on dev435256 after the write tests returns 154 experience rows. [PDI] Of these, 139 rows have `root_macroponent` set, and 15 rows do not. [PDI] In the dump, the numbers were 135 and 15 of 150. [PDI]

| Kind of experience (`sys_ux_macroponent.name` of the app shell) | Rows now | Rows in the dump | In the Create experience dialog | Notes |
|---|---|---|---|---|
| UXR Base Experience Shell (`76a83a645b122010b913030a1d81c780`) | 60 | 60 | yes | no visual components; routing, screen loading and caching; `nav/ui` uses it [PDI] [DOC] |
| Workspace App Shell (`c276387cc331101080d6d3658940ddd2`) | 31 | 27 | yes | used for Configurable Workspace; the four new rows are the test experiences [PDI] [TEST] [DOC] |
| ACE Unified Nav App Shell (`7045b717532d411033cdddeeff7b1275`) | 19 | 19 | no | "ACE" is "Admin Center Experience"; example `sow-admin` [PDI] [VID K9jJ3SybEoA 13:11] |
| Legacy `sys_ux_page` tree; `root_macroponent` is empty | 15 | 15 | no | the legacy page generation; see section 2.12 [PDI] |
| Breadcrumb App Shell (`e341e22cc32e2010ea04a5a1d840dd02`) | 4 | 4 | yes | paths `cmdb`, `product-console`, `product-hub` and `sgw` [PDI] |
| Portal App Shell (Deprecated) (`b66bf1075b31101016fd7c1bf481c7a7`) | 2 | 2 | see the text below | paths `cbinternal` and `documents`; exported apps show this sys_id as "Portal App Shell" [PDI] [GH] [SHARE] |
| 21 shells that one product uses | 23 | 23 | no | see the next table [PDI] |
| Header App Shell (`9d9670b0c30320109fe6a0f89d40dd97`) | 0 | 0 | yes | scope `sn_header_appshell`; no experience on dev435256 uses it [PDI] [DOC] |
| Portal App Shell (`1e3d29d9ff9c321033b2ffffffffffa2`) | 0 | 0 | see the text below | a newer record with the old name; scope `sn_app_shell_aw` [PDI] |
| Total | 154 | 150 | | |

The 23 rows in the row "21 shells that one product uses" split like this. [PDI]

| App shell | Rows | `sys_ux_page_registry.path` |
|---|---|---|
| Form Builder App Shell | 2 | `build/form`, `preview/form` |
| UIB Blank AppShell | 2 | `builder/ui-internal`, `email_client` |
| ACE Base App Shell | 1 | `ace-base` |
| AES - Blank App Shell | 1 | `appenginestudio` |
| CI Settings App Shell | 1 | `conversation/v1settings` |
| Creator Studio Workspace App Shell | 1 | `creator-studio-workspace` |
| Decision Builder AppShell | 1 | `decisiondesigner` |
| Diagram - Blank App Shell | 1 | `build/diagram` |
| IntegrationHub Designer App Shell | 1 | `integrationhub` |
| Notification Builder App Shell | 1 | `notification_builder` |
| Playbook App Shell | 1 | `playbook` |
| Role Builder App Shell | 1 | `role_builder` |
| ServiceNow Studio Appshell | 1 | `servicenow-studio` |
| Spoke Builder - Blank App Shell | 1 | `sn-spoke-builder` |
| UIB App Shell | 1 | `builder/ui` |
| Usage Insights Application Shell | 1 | `uxa` |
| UXR Base Experience Shell - Advanced | 1 | `advanced_dashboards` |
| UXR Blank AppShell (DEPRECATED) | 1 | `aes/catalogbuilder` |
| Visual Board Demo App Shell | 1 | `uxf/vtb` |
| WDF Unified Hub App Shell | 1 | `wdf-home` |
| Workflow Studio Appshell | 1 | `workflow-studio` |

All rows in this table are [PDI]. These shells belong to builder tools and to single products. A transpiler does not write experiences on them.

The Create experience dialog offers five app shells. They are the Breadcrumb app shell, the Header app shell, the Portal app shell, the UXR Base Experience Shell and the Workspace app shell. [DOC] [VID sYM2By6l5yw 6:25] The write tests picked "Workspace App Shell" in the dialog. [TEST] The tests did not record the full list of the dialog on dev435256. So the list rests on the documents and on videos. dev435256 has two records for the Portal app shell. The notes do not show which of the two the dialog writes today. [UNSURE] One video also shows "UXR Blank App Shell" in the dialog. [VID 7oKVhkdLDqE 2:08] dev435256 has a macroponent named "UXR Blank AppShell (DEPRECATED)". [PDI]

Exported apps use the same few shells. The community repositories show five display values of `root_macroponent`. [GH] They are Workspace App Shell, Portal App Shell, UXR Base Experience Shell, Agent Workspace App Shell and Breadcrumb App Shell. [GH] No exported customer app uses a shell from the second table. [GH]

dev435256 has 32 macroponents with `category` = `chrome`. [PDI] Their `extends` values fall into four groups. [PDI]

| `sys_ux_macroponent.extends` | Shells | Examples |
|---|---|---|
| UXR Base Experience Shell | 12 | Workspace App Shell, Breadcrumb App Shell, Header App Shell, both Portal App Shell records, ACE Unified Nav App Shell |
| UXR Blank AppShell (DEPRECATED) | 5 | UIB App Shell, Form Builder App Shell, Decision Builder AppShell |
| UXR Base Unified AppShell | 3 | Unified Navigation App Shell, CI Settings App Shell, Diagram - Blank App Shell |
| empty | 12 | UXR Base Experience Shell, UXR Base Unified AppShell, UIB Blank AppShell, Unified Developer App Shell |

All rows in this table are [PDI]. So four of the five dialog shells extend the fifth, "UXR Base Experience Shell". [PDI]

The sys_id `c276387cc331101080d6d3658940ddd2` shows as "Agent Workspace App Shell" in export files from 2022. [SHARE] It shows as "Workspace App Shell" in files from 2023 and later. [SHARE] So ServiceNow renamed the record, and the sys_id stayed the same. [SHARE]

### 2.8.3 Inside the Workspace App Shell

The Workspace App Shell extends "UXR Base Experience Shell". [PDI] Its scope has the name "Workspace App Shell" and the scope string `sn_app_shell_aw`. [PDI] Its composition is 124 KB of JSON. [PDI] It has one prop.

```json
[{"fieldType":"string", "label":"Application Id", "name":"appId", "valueType":"string"}]
```

The prop `appId` holds the sys_id of the `sys_ux_page_registry` row. [PDI] The shell is the same for every workspace, so `appId` tells it which experience to draw. [PDI]

The shell has four data resources. [PDI]

| Data resource id | Broker | What it does |
|---|---|---|
| `uxr_app_shell_data_source_1` | "UXR App Shell Data Source" (`sys_ux_data_broker_composite`, scope `sn_canvas_core`) | takes input `uxPageRegistrySysId` from prop `appId`; returns all page properties |
| `uxr_chrome_state_manager_1` | "Chrome State For App Shell UI" (`sys_ux_data_broker_proxy`, type CLIENT_STATE) | holds the state of the toolbar, tabs and notifications |
| `save_user_preference_1` | "Save User Preference" (GRAPHQL broker) | saves a user preference |
| `look_up_user_preferences_1` | "Look Up User Preferences" (COMPOSITE) | reads user preferences |

The main elements of the composition are these. [PDI]

| `elementId` | Label | Component | Role |
|---|---|---|---|
| `wsLayout` | Workspace App Shell Layout | sn-canvas-layout | the root; gets `experienceChromeSettings`, `experienceId`, `userId` |
| `wsTabsData` | Chrome Session Tab Data Provider | sn-canvas-tabsdata | gets `tabConfig` from `chrome_tab` |
| `wsToolbar` | Workspace App Shell Toolbar for L1 | sn-canvas-toolbar | the left icon bar; gets `toolbarButtons` |
| `wsTabs` | Chrome Session Tab | sn-canvas-tabs | the tab bar |
| `wsInboxSidebar` | none in the notes | a viewport (definition type `MACROPONENT_VIEWPORT`) | hosts the route `inbox-sidebar` |
| `wsUtilityPanel` | none in the notes | sn-canvas-appshell-utility-panel | the left panel for hoisted content |
| `wsSubTabs` | none in the notes | sn-canvas-tabs | the sub-tab bar |
| `wsContent` | Workspace App Shell Content | sn-canvas-main | the main content area; gets `mainConfig` from `chrome_main` |

The elements nest in this order. [PDI]

```
wsLayout                              sn-canvas-layout
  wsTabsData                          sn-canvas-tabsdata
    wsToolbar                         sn-canvas-toolbar
    wsTabs                            sn-canvas-tabs
    wsSidebarContentContainer         Container
      wsConditionalSidebar            definition type CONDITIONAL
        wsSidebarContent
          wsInboxSidebar              MACROPONENT_VIEWPORT, route inbox-sidebar
          wsOngoingSidebar
    wsResizablePanes                  Resizable panes
      slot left:  wsUtilityPanel      sn-canvas-appshell-utility-panel
      slot right: rightContainer
                    wsSubTabs         sn-canvas-tabs
                    wsContent         sn-canvas-main
```

The element `wsConditionalSidebar` shows its content when the state property `preloadInbox` or `preloadOngoing` is true. [PDI] The element `wsInboxSidebar` has `isNonDestructive` = true. [PDI] The element `wsUtilityPanel` has this `hoistedContent` value. [PDI]

```json
{"id": "utilityPanel", "position": "left", "type": "INJECTION_POINT_TARGET"}
```

So a page can lift content into the left panel of the shell. Chapter 9 explains hoisted content.

A route renders in the main content element when its `parent_macroponent` is the shell and its element id is empty. [PDI] The notification tray route names the element `wsSidepanel`. [PDI] The input `notificationConfiguration` of `uxr_chrome_state_manager_1` holds the same pair. [PDI]

```json
{"viewportConfiguration": {"screenRoute": "notificationtray", "viewportElementId": "wsSidepanel"}}
```

A state property is a named client value of a macroponent. The shell has 11 state properties in `sys_ux_macroponent.state_properties`. [PDI]

| `name` | `valueType` | Start value |
|---|---|---|
| `preloadInbox` | boolean | false |
| `preloadOngoing` | boolean | false |
| `resizePaneConfig` | json | `{"defaultDisplayedPane":"right","defaultDividerPosition":0,"displayDividerButton":false,"dividerStyles":{"z-index":21}}` |
| `leftPaneConstraints` | json | `{"minPixels":400}` |
| `rightPaneConstraints` | json | `{"minRatio":20}` |
| `dividerPosition` | number | 0 |
| `savedDividerPosition` | number | 0 |
| `route` | string | empty string |
| `enableResizeChatShellContainer` | boolean | false |
| `enableNonResizeChatShellContainer` | boolean | false |
| `userPrefKey` | string | empty string |

All rows in this table are [PDI]. Each start value sits in a `JSON_LITERAL` wrapper. [PDI] The data resource `look_up_user_preferences_1` reads `userPrefKey` through a `STATE_BINDING`. [PDI]

The other shell fields are short. [PDI]

| Field | Value on the Workspace App Shell |
|---|---|
| `sys_ux_macroponent.root_component_definition` | `{"hasUtilityPanel": true}` |
| `sys_ux_macroponent.layout` | `{}` |
| `sys_ux_macroponent.handled_events` | one `sys_ux_event` sys_id, `6959ff3b43341210db435014cfb8f288` |
| `sys_ux_macroponent.internal_event_mappings` | one key, `sn_app_shell_aw.CHAT_SCREEN_ACTION_TO_APP_SHELL` |

The one internal event mapping runs a client script. [PDI]

```json
{"sn_app_shell_aw.CHAT_SCREEN_ACTION_TO_APP_SHELL": [
  {"type": "CLIENT_SCRIPT",
   "clientScript": {"sysId": "2875ffb743341210db435014cfb8f2dd",
                    "payload": {"type": "JSON_LITERAL", "value": {}}},
   "targetId": "clxpeeddlzcaabbwgddbiieeirzsciffhh",
   "broker": null, "conditional": null, "declarativeAction": null,
   "event": null, "operation": null}]}
```

A transpiler does not write the shell. It reads these names to place routes and to know which page properties the shell uses.

Chapter 9 covers the shell and its chrome in full.

![Service Operations Workspace at run time, with the shell around the home page](../images/09-runtime-sow-home.jpg)

**The run-time DOM of a workspace list page, from one report.** A Stack Overflow question of 2026 shows the element chain of a workspace list page. [COMM] ([Stack Overflow question 80003099](https://stackoverflow.com/questions/80003099)) It is one user's read of one instance. It is not our test.

Each element sits inside the shadow root of the element before it.

```text
macroponent-<n>
  sn-canvas-appshell-main
    macroponent-<n>
      sn-canvas-main
        sn-canvas-screen
          screen-action-transformer-<id>
            macroponent-<n>
              macroponent-<n>  component-id="<id>-list_controller"  style="display: none"
```

- The tags `sn-canvas-main` and the app shell agree with the table above. [PDI]
- The last line is the new point. A controller renders as a hidden `macroponent-<n>` element. Its `component-id` ends with the `elementId` of the data resource.
- So CSS or script that walks this chain depends on internal names. Chapter 16, section 16.9.4, says why such code breaks at an upgrade.
- Test UIBW-21 read the chain on UI Builder 30.1.12 and confirms the report, with two additions. [TEST] Each `CONTROLLER` entry of `data` is a child `macroponent-<sys_id>` element of the page. Its `component-id` is `<page id>-<elementId>`. The list controller has `style="display: none"`. The record controller has no such style; it has the size 0 x 0. A `CLIENT_STATE` data entry showed with its own tag, `sn-list-navigation-client`, and the same suffix rule. The full chain has more elements than the report shows. Chapter 16, section 16.14.7, has it.

## 2.9 Page properties feed the shell

A page property is a `sys_ux_page_property` row. Its `page` field points to the experience. [PDI] It has a `name`, a `type` and a `value`. [PDI] dev435256 has 426 rows. [PDI]

A video explains the naming. "Chrome refers to the [app] shell", so properties whose names start with `chrome_` set up the shell. [VID YKHqQ7Rm-Wo 1:11]

### 2.9.1 How a value reaches the shell

The path has three steps. [PDI]

1. The shell data resource `uxr_app_shell_data_source_1` takes the experience sys_id from prop `appId`.
2. Its output `uxPropertiesAndAuthRoutes.<property name>` holds each page property.
3. A shell element binds one of its properties to that output.

This binding feeds the `chrome_tab` property to the element `wsTabsData`. [PDI]

```json
{
  "type": "DATA_OUTPUT_BINDING",
  "binding": {
    "address": ["uxr_app_shell_data_source_1", "uxPropertiesAndAuthRoutes", "chrome_tab", "global"]
  }
}
```

The notes give the address list. The wrapping keys follow the `DATA_OUTPUT_BINDING` form in chapter 4. [PDI]

| Page property | Shell target | Evidence |
|---|---|---|
| `chrome_header` | `wsLayout.experienceChromeSettings.chrome_header`; then the frame header | [PDI] |
| `chrome_toolbar` | input `toolbarButtonsConfig` of `uxr_chrome_state_manager_1`; then `wsToolbar.toolbarButtons` | [PDI] |
| `chrome_tab` | `wsTabsData.tabConfig`; `maxMainTabLimit` also feeds `wsInboxSidebar` | [PDI] |
| `chrome_main` | `wsContent.mainConfig` | [PDI] |
| `chrome_notification_uiRoute` | `notificationConfiguration.uiRoute` and `notifications_config.notificationUiRoute` | [PDI] |
| `global_search_configurations` | `wsLayout.experienceChromeSettings.search_config` | [PDI] |

An older video shows the same design on the portal shell. The shell exposes data output bindings named chrome header, chrome menu and chrome footer. [VID V-wu7gaAzuc 14:50] Page properties with those names fill them. [VID V-wu7gaAzuc 14:50]

### 2.9.2 How a value reaches a page

A page can read a page property too. A binding with `category` = `app` reads a page property by name. [PDI] The "Service desk manager landing page SNC" page has this state property. [PDI]

```json
{"type":"CONTEXT_BINDING", "binding":{"address":["tier1DefaultDashboard"], "category":"app"}}
```

It reads the page property `tier1DefaultDashboard` of the experience. [PDI]

| `category` in a `CONTEXT_BINDING` | What it reads | Evidence |
|---|---|---|
| `props` | the props of the macroponent itself | [PDI] |
| `app` | a `sys_ux_page_property` of the experience, by name; `appId` is the experience sys_id | [PDI] [GH] |
| `session` | the user session, for example `["user","sys_id"]` | [PDI] |

A speaker says the shell gives some data to every page: the user name, roles, time zone and preferences. [VID QjHOqdHRybk 48:48]

### 2.9.3 Route-level properties

`sys_ux_page_property.route` can point to a `sys_ux_app_route`. [GH] Such a row overrides the property for one route. [GH] One exported app has a `chrome_header` row for one route with the value `{"privatePage":{"searchEnabled":false}}`. [GH] None of the 32 properties of Service Operations Workspace has `route` set. [PDI]

Chapter 3 lists the fields of `sys_ux_page_property`. Chapter 9 decodes each `chrome_*` value.

## 2.10 Routes, `sys_ux_app_route`

A route joins a URL segment to a screen collection. dev435256 has 1,985 routes. [PDI]

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_app_route.route_type` | the URL segment; also the route id in navigation payloads | `record` [PDI] |
| `sys_ux_app_route.name` | a label | Record [PDI] |
| `sys_ux_app_route.app_config` | the owner `sys_ux_app_config` | Service Operations Workspace [PDI] |
| `sys_ux_app_route.fields` | required parameters, in order, as a comma list | `table,sysId` [PDI] |
| `sys_ux_app_route.optional_parameters` | optional parameters, as a comma list | `query,extraParams,views,selectedTabIndex,selectedTab` [PDI] |
| `sys_ux_app_route.screen_type` | the screen collection that the route serves | Record [PDI] |
| `sys_ux_app_route.parent_macroponent` | the macroponent that owns the viewport for this route | Workspace App Shell [PDI] |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | the `elementId` of the viewport in the parent | empty, or `wsSidepanel` [PDI] |
| `sys_ux_app_route.order` | the order among sibling routes, for example tabs. It breaks no tie between two routes with one `route_type` (test UIBT-103). [TEST] | 0 [PDI] |
| `sys_ux_app_route.extension_point` | a page collection that the route joins | empty [PDI] |
| `sys_ux_app_route.interoperable` | label "Use across experiences"; other experiences can use the route | true on the `record` route; true on 33 of 1,985 routes [PDI] |
| `sys_ux_app_route.icon` | a string with the label "Icon" | not in the notes [PDI] |
| `sys_ux_app_route.description` | a translated text | not in the notes [PDI] |

![The `sys_ux_app_route` form of the route `record`. The labels are Route, Screen Collection, Parent Macroponent, Fields and Optional Parameters.](../images/req-ch02-03.jpg)

### 2.10.1 Parameters become props

The names in `fields` and `optional_parameters` are also prop names of the page macroponent. [GH] The "List" page has props `tinyId` and `listId`. [PDI] The `list` route has optional parameters `listId`, `configId` and `tinyId`. [PDI] A component reads a parameter as `@context.props.<name>`. [VID 4UxdWqlAuqw 2:19]

### 2.10.2 Top-level routes and nested routes

A top-level route has the app shell as `parent_macroponent`. [PDI] Service Operations Workspace has 85 routes, and 33 of them are top-level. [PDI] A new route from UI Builder also has the app shell as `parent_macroponent`. [TEST] Of all 1,985 routes, 1,949 have `parent_macroponent` set. [PDI]

On a normal page route, `sys_ux_app_route.parent_macroponent` holds the app shell macroponent. The instance and the write test show this. [PDI] [TEST] One video says the same: the field defaults to the workspace app shell macroponent. [VID E9FhNpk0Mwk 6:35] Another video says a normal page route has no parent macroponent. It may describe an older version or a slip. [VID PSeTXiMq84c 6:32]

A nested route has a page macroponent as `parent_macroponent`. [PDI] Its `parent_macroponent_composition_element_id` names a viewport element in that page. [PDI] The nested page renders inside that viewport. [VID E9FhNpk0Mwk 6:35] [VID 3V8yWfdAf48 4:11]

| Nested route (`route_type`) | `parent_macroponent` | Element id | Evidence |
|---|---|---|---|
| `announcement` | Service desk landing page PAR SNC | `viewport_xio` | [PDI] |
| `quick-link` | Service desk landing page PAR SNC | `viewport_dbh` | [PDI] |
| `incident-overview` | Record Page Tabs | `ckiiwfdnffoaaaabbbbddghhdamgvmbbbba` | [PDI] |
| `caller-records` | Record Information | `viewport_1` | [PDI] |
| `rec_tas_activity` | Record Page(task), in an exported portal | `tab_set_1` | [GH] |

The same `route_type` can exist many times in one app configuration, under different parents. [PDI] In Service Operations Workspace, `sowformmodalv2` has 11 rows and `announcement` has 5. [PDI] The notes counted 9 rows for `sowformmodalv2`. A query on dev435256 returns 11. [PDI]

A nested route does not always belong to the app configuration of its experience. The Cafeteria Management app on GitHub shows this. [GH] Its list page is a copy of a platform page template. [GH] UI Builder copied two nested routes with the page. [GH] Both routes name the copy as `parent_macroponent` and `modalContainerViewport` as the element id. [GH] One route has an empty `sys_ux_app_route.app_config`. [GH] The other route kept the `app_config` of Service Operations Workspace, `4d69d0ed73c4301045216238edf6a7ea`. [GH] So the parent macroponent ties a nested route to its page, and `app_config` can be empty or foreign. [GH]

A GitLab export shows one more kind of route. [GH] The route has an empty `app_config`, and its `parent_macroponent` is the platform macroponent "Dashboard viewport". [GH] Its `route_type` is the generated id `cl39iuq7k0024396zn5k49gm7` and not a readable name. [GH] Two `sys_ux_route_permission` rows point to this route. [GH] One row has `type` = `write` and one user. The other row has `type` = `read` and no users, groups or roles. [GH] The note writer reads this as a dashboard that a user made, with its share list. Test UIBT-207 confirms the share list part. [TEST] The rows decide who can read or write the route record. An empty `read` row means nobody. The rows do not decide who can open a page (chapter 15, section 15.8.1). Chapter 3 gives the fields of `sys_ux_route_permission`.

An older text here said that some routes have an empty `parent_macroponent` and a set element id. It named `collaborate` and `requestor-info` with the element `contextual_sidebar`. That was not exact. [PDI]
These two Service Operations Workspace routes do name a parent. Their rows and their screens store the sys_id `fc319b36537030102d05ddeeff7b12bd`. No `sys_ux_macroponent` row on dev435256 has that sys_id. [PDI]
The notes read such rows as app-level additions to a named viewport. Test UIBT-117 disproved that reading. [TEST] Two test routes named the viewport `contextual_sidebar` of a record page. One had an empty parent, and one had a parent sys_id that no row has. Neither added a tab. The route of test UIBT-64 names the page, and it adds a tab.
So there is no app-level rule. A nested route must name its parent page. [TEST] The same holds for the viewport `modalContainerViewport`: a route into it must name the page that holds the viewport (test UIBT-205). [TEST]

**The `/sub/` URL is not a viewport load.** The URL `/<parent route>/sub/<child route>` opens the child as its own full-size screen, a sub-tab of the shell. The shell hides the parent. An older reading of test UIBT-12 said that this URL loads the child into the viewport of the parent. Test UIBT-117 proved that reading wrong. [TEST] A child shows inside a viewport only after a load handler (chapter 7, section 7.12.1).
For a sub-page, `sys_ux_screen.parent_macroponent` can hold the parent page or the app shell. Both work. The route decides (test UIBT-117). [TEST]

A viewport is "basically a page within a page", and it also uses audiences and variants. [VID svsT5rco43Q 44:39] A ServiceNow speaker does not believe that the platform renders a viewport as an iframe. [VID jFENqplU9bE 21:58] The tabs of the contextual sidebar on a record page are viewports. [VID 7TOdfHdpLUg 1:42] The platform stores each sub page as a child screen of the parent variant. [VID 7TOdfHdpLUg 1:42] [VID Y8gfGxmj-zM 228:19]

A page belongs to one experience. [VID V-wu7gaAzuc 9:35] A user cannot share a page from one workspace into another workspace. [VID rYC-uvFaa_8 16:10] A page collection is the way to reuse pages. [VID RAT6Awh6QDY 13:14] Chapter 7 covers viewports. Chapter 8 covers page collections and `sys_ux_extension_point`.

### 2.10.3 Route helpers

Four more tables change how routes work. Chapter 3 gives their fields.

| Table | Role | Example on dev435256 |
|---|---|---|
| `sys_ux_dependent_route` | linked routes | route Record links to Knowledge View, Map and Simple List [PDI] |
| `sys_ux_dynamic_route_config` and `sys_ux_dynamic_route_mapping` | map a table and a source component to a route | table `kb_knowledge` from `workspace_global_search` goes to route `kb_view` [PDI] |
| `sys_ux_interoperable_route` | share a route into another experience | Knowledge Center route "Create new article" is shared into Service Operations Workspace [PDI] |
| page property `featureRoutes` | map a feature name such as `record` or `list` to a route | `record._default.routeInfo.route` = `record` [PDI] |

### 2.10.4 A missing route

A route that does not exist gives a "Not found" page and not an error. [VID BbkUbv8BfAI 29:17] [TEST]

The UIBT tests show four cases on dev435256. [TEST]

| Case | What the user sees | Test |
|---|---|---|
| The experience has no page. The URL names no route. | The shell loads and redirects to the landing path. Then it shows "Page not found". | UIBT-01, UIBT-03 |
| The URL names a route that does not exist. | "Page not found". A toolbar item with an unknown route opens a tab "Not found" with the same text. | UIBT-52 |
| The route exists, but the URL lacks a required parameter. | "Page not found" | UIBT-05 |
| The route and the page exist, but the page is empty. | "No content available. Contact your ServiceNow administrator for more information." | UIBT-04 |

All rows: [TEST]. In the first three cases the browser title starts with "Not found". [TEST] In the last case the title names the page. [TEST]

One more case is in section 2.11.4. A route can exist while no screen fits the URL. Then the page title is also "Not found". [TEST]

A viewport on a page can show "No content available" too. That happens when no nested page is loaded into it (test UIBT-12). [TEST] Chapter 7 covers that case.

## 2.11 Screen collections and screens

### 2.11.1 The screen collection, `sys_ux_screen_type`

The table label is "UX Screen Collection". [PDI] The record has only `name` and `description`. [PDI] A route points to it, and screens point to it. [PDI] Many routes can share one collection. [PDI] Service Operations Workspace has 53 collections for 85 routes. [PDI]

UI Builder shows a collection as a page and each screen under it as a variant. [GH] The editor menu names the layers: "Page definition", "Variant record" and "View variant collection". [VID P_y1r0GncR4 8:28]

![Pages and their variants in UI Builder](../images/03-experience-pages-variants.jpg)

### 2.11.2 The screen, `sys_ux_screen`

The official text says: "Pages in UI Builder are backed by a screen record (`sys_ux_screen`) that references a page definition". [DOC] dev435256 has 1,926 screens. [PDI]

| Field | What it holds | Example |
|---|---|---|
| `sys_ux_screen.name` | the variant name | SRP Record [PDI] |
| `sys_ux_screen.screen_type` | the collection | Record [PDI] |
| `sys_ux_screen.app_config` | the app configuration | Service Operations Workspace [PDI] |
| `sys_ux_screen.macroponent` | the page macroponent; form label "Page Definition" | `c5d9c00443fa2110f20fff53e9b8f2d0` [PDI] [DOC] |
| `sys_ux_screen.parent_macroponent` | the same parent as the route | Workspace App Shell [PDI] |
| `sys_ux_screen.order` | the evaluation order of the variant | 90 [PDI] |
| `sys_ux_screen.active` | on or off | true [PDI] |
| `sys_ux_screen.screen_condition` | an encoded query on the route parameters | `table=sys_email_draft` [PDI] |
| `sys_ux_screen.macroponent_config` | JSON values for props of the page | see 2.11.5 [PDI] |
| `sys_ux_screen.event_mappings` | JSON that sends page events to the shell | see 2.17 [PDI] |
| `sys_ux_screen.disable_interoperable` | boolean; label "Restrict use across experiences" | not in the notes [PDI] |
| `sys_ux_screen.rollback_screen` | reference to `sys_ux_screen`; label "Rollback screen" | empty on all 65 screens of Service Operations Workspace [PDI] |
| `sys_ux_screen.disable_auto_reflow` | boolean; label "Disable Auto Reflow" | not in the notes [PDI] [DOC] |
| `sys_ux_screen.required_translations` | translations JSON | not in the notes [PDI] |
| `sys_ux_screen.description` | a translated text | not in the notes [PDI] |

### 2.11.3 What limits a variant

Three things decide whether a variant fits a request.

**Order.** `sys_ux_screen.order` is a number. [PDI]

**Condition.** `sys_ux_screen.screen_condition` is an encoded query on the route parameters. [PDI] Examples on dev435256 are `table=sc_request` and `parent.table=incident^parent.sysId!=-1`. [PDI] A condition can also read a value that a server script made. [PDI] The script lives in `sys_ux_screen_type_condition_script`, and the condition reads it under `__script_data__`. [PDI] A full scripted condition lives in `sys_ux_screen_condition`. [PDI] Only 68 of the 1,926 screens have a `screen_condition`. [PDI] dev435256 has 31 `sys_ux_screen_condition` rows and 3 `sys_ux_screen_type_condition_script` rows. [PDI]

**Audience.** `sys_ux_applicability_m2m_screen` links a screen to a `sys_ux_applicability` row. [PDI] The audience holds role names. [PDI] Test UIBT-07 proved that `sys_ux_applicability.role_names` alone is enough (section 15.6.7). [TEST] User criteria can add users through `sys_ux_criteria_m2m_inclusion`. [PDI] User criteria can remove users through `sys_ux_criteria_m2m_exclusion`. [PDI] The m2m row has its own `order` and `active` fields. [GH] [PDI] The `order` of the m2m row plays no part in the choice. An inactive m2m row removes the restriction (test UIBT-115). [TEST]

A user must pass the audience and the condition. [VID jPsoEgePh_I 8:56] A variant with no audience and no condition fits every user. [VID 6g1_HkNGSUo 1:41] One user gets only one variant of a page. [VID sOQzachwvCc 38:09]

![Variant settings in UI Builder](../images/08-variant-settings.jpg)

### 2.11.4 Which variant wins

The sources agree on most points and disagree on one.

| Source | Statement |
|---|---|
| Official documents | Each audience has an Order: "The lower the number the higher the priority". [DOC] |
| Official documents | **Open URL path** "checks the audience, conditions, and condition order, and then opens the appropriate variant". [DOC] |
| A Service Operations Workspace engineering manager | The engine evaluates the lowest order first. It checks the audience. With no match, it moves to the next order. [VID VEwmfs3HHwI 42:50] |
| A Dev Program video | The engine evaluates variants in ascending order. The engine shows the first variant that the user fits. Two variants with the same order give an undefined result. [VID foQ2zFjDTQI 19:51] |
| A community video | The shipped Analytics Center variant has order 0. A new variant with a negative order loads first. [VID fWcUhdM3sTk 6:20] |
| A community video | Among the variants that fit, the lowest order wins. [VID 6g1_HkNGSUo 1:41] |
| Community videos | A copy with order 0 or 99 wins over a shipped variant with order 100. [VID Q2WfNusHfm4 4:25] [VID lOoVB0NFNCc 3:18] |
| One digest writer | The writer doubted "lower wins" and recalled a rule that the higher value wins. Tests B1-12 and UIBT-06 show that this is wrong on dev435256: the lowest `sys_ux_screen.order` wins, and a matching condition ranks first. [TEST] B1-12, UIBT-06 |

So the weight of the sources is: lowest order first, first fit wins. Our own test on dev435256 corrects this rule for conditions. The test result follows the data below.

The data on dev435256 fits that rule for the Home collection. The most narrow audience has the lowest order, 50. [PDI] The wide defaults have the highest orders, 1000 and 2000. [PDI] The collection "Caller Records" fits the rule too. [PDI] Its variant with the condition `table=sc_request` has order 50. [PDI] "Caller Records Default" has order 100. [PDI]

Two sets of data do not fit a simple reading of the rule.

- In the Service Operations Workspace collection "Record", the variant "SRP Record" has order 90 and no condition. [PDI] The variants for email have orders 200 and 300 and conditions on `table`. [PDI]
- In the Conference Notes collection "Record", "Record Default" has order 0 and no condition. [GH] "Contact Record Page" has order 100 and the condition `table=x_snc_bam_you_i_0_contact`. [GH]

With "lowest order first, first fit wins", the variant with no condition would always win in both sets. So either a condition ranks above order, or another rule applies. Our test settles this: a matching condition ranks above order. [TEST] A check on dev435256 found no audience and no `sys_ux_screen_condition` row on the four "Record" screens of Service Operations Workspace. [PDI] So a hidden audience or scripted condition on "SRP Record" does not explain the data. [PDI] The 911 app shows the other layout: three conditioned variants at 80, 90 and 100, and "Record Default" at 1000. [GH]

The Cafeteria Management app adds one more case. [GH] Its Home collection has two live variants, "Managers View" and "Admin View". [GH] Both have `sys_ux_screen.order` = 0. [GH] Each has one audience with one role. [GH] So only the audience tells the two variants apart. [GH] The export cannot show which variant a user with both roles gets. Test UIBT-109 built this case: such a user gets the variant with the lower `sys_ux_screen.sys_id` (see "The complete rule" below). [TEST]

**The test on dev435256.** We imported eight small experiences. [TEST] Each had one route and one screen collection with two screens, A and B. Each screen had its own page with a heading that names the variant. For a condition, the route had the required field `kind`, and the condition was `kind=x` in `sys_ux_screen.screen_condition`. No screen had an audience. We opened the real URL and read which heading showed.

| A: order, condition | B: order, condition | URL | Shown |
|---|---|---|---|
| 0, none | 10, none | `/home` | A |
| 10, none | 0, none | `/home` | B |
| 0, none | 100, `kind=x` | `/home/x` | B |
| 0, none | 100, `kind=x` | `/home/y` | A |
| 100, none | 0, `kind=x` | `/home/x` | B |
| 100, none | 0, `kind=x` | `/home/y` | A |
| 0, `kind=x` | 10, `kind=x` | `/home/x` | A |
| 10, `kind=x` | 0, `kind=x` | `/home/x` | B |
| 0, `kind=x` | 10, `kind=x` | `/home/y` | the page title "Not found", no heading |
| 0, none | 0, none | `/home` | the screen with the lower `sys_ux_screen.sys_id` (two samples) |

All rows: [TEST]. The test proves five things on this instance.

1. A screen whose condition matches wins over a screen with no condition. It wins even when its order is higher: order 100 beat order 0. So a condition ranks above `order`. [TEST]
2. Among screens whose conditions match, the lowest `order` wins. [TEST]
3. Among screens with no condition, the lowest `order` wins. [TEST]
4. A screen with no condition is the fallback when no condition matches. [TEST]
5. With equal order and no condition, the screen with the lower `sys_ux_screen.sys_id` was shown. Row order in the file, the name and the page sys_id do not explain both samples. This rested on two samples. Test UIBT-109 proved it: the lower sys_id won in 5 of 5 routes and for every user. [TEST]

This explains the two data sets above. "SRP Record" at order 90 has no condition, so it is the fallback. The email variants at 200 and 300 win when their conditions match.

A later test adds one more fact. [TEST] A forced component deploy deleted the page of the variant with the lowest order, -10. [TEST] The `sys_ux_screen` row stayed active, with an empty `macroponent` field. [TEST] The engine skipped that screen and showed the next variant, at order 0. [TEST] The page showed no error. [TEST] So a screen with no macroponent does not win. Chapter 12, section 12.7.16, gives the test.

That test did not use audiences or inactive screens, and it did not delete the default variant. Test UIBT-109 covered all three (see "The complete rule" below). [TEST]

**The audience test.** Test UIBT-07 added the audience case on 2026-11-28. [TEST] One page had two variants with no condition. The variant with `order` -10 had an audience with `role_names` = `uibm_t07_role`. The default variant had `order` 0 and no audience. A user with the role got the audience variant. A user outside the audience fell through to the default variant. `admin` got the audience variant without the role. So for audiences the rule "lowest order first, first fit wins" holds.

**The complete rule.** Tests UIBT-109 and UIBT-115 ran on 2026-11-28 with real logins of four test users. [TEST] Test UIBT-109 used 20 routes. One rule fits all 60 results.

1. Drop inactive screens.
2. Drop screens whose audience the user is not in. A screen with no audience row fits everyone. If none is left, the user gets "Access Denied".
3. Screens whose `sys_ux_screen.screen_condition` fits the route parameters come first. Drop screens whose condition does not fit. Screens with no condition come after all fitting ones. If only non-fitting screens are left, the user gets "Page not found".
4. Inside the group, take the lowest `sys_ux_screen.order`.
5. In a tie, take the lowest `sys_ux_screen.sys_id`.

Test UIBT-206 added step 3 and tested the five steps together, in 10 routes that mix conditions, audiences and ties. [TEST] The server does the audience step: the HTML document lists only the screens that are left for this user. [TEST]

- An audience gives no priority. A user in the audience of a variant with `order` 10 still gets the default variant with `order` 0. [TEST]
- A user in two audiences of two variants with one `order` gets the variant with the lower sys_id. [TEST]
- The name, the creation order and the sys_id of the macroponent do not matter. [TEST]
- Note the contrast. For page properties and routes the HIGHER sys_id wins (test UIBT-103). For screens the LOWER sys_id wins. [TEST]
- No fitting variant gives "Access Denied". This happens when every active screen has an audience and the user is in none. [TEST]
- No active screen at all gives "Page not found". [TEST]
- Scripted `sys_ux_screen_condition` rows on a top-level variant do nothing. A script that returns false did not hide the variant. The Table API refuses such rows through the business rule "Disallow scripted conditions for screens". An update set commit lets them in, and the run time ignores them. [TEST]

The earlier test showed how `sys_ux_screen.screen_condition` fits in: a matching condition ranks above `order`. Test UIBT-109 did not mix the two. Test UIBT-206 mixed them. [TEST] A fitting condition ranks above `order`, and above an audience variant with a lower order. The audience filter still comes first. A user in the audience, with a condition that does not fit and no default variant, gets "Page not found". Scripted `sys_ux_screen_condition` rows inside a viewport changed nothing when the nested page was opened by URL. [TEST] Chapter 15, section 15.6.8, has the result tables.

A transpiler should give each variant of one collection a different order. It should not rely on the rule for equal orders. It should give the fallback variant no condition and no audience. The order of the fallback then does not matter against conditioned variants. [TEST] Against audience variants the order does matter: give the fallback the highest order (test UIBT-109, route `highaud`). [TEST]

The word "order" does not mean the same thing on every table. The next table puts the rules side by side.

| Field | Rule | Evidence |
|---|---|---|
| `sys_ux_screen.order` (variants) | a matching condition comes first; inside each group the lowest number wins; in a tie the LOWER `sys_ux_screen.sys_id` wins | this section [TEST] |
| the Order of an audience | the lowest number has the highest priority. In our test `sys_ux_applicability_m2m_screen.order` played no part (test UIBT-115). | [DOC] [TEST] |
| `m2m_theme_style.order` (theme styles) | the highest number wins | chapter 11 [DOC] |
| `sys_ux_page_property.order` (two rows with one `name` on one experience) | `order` breaks no tie; the row with the higher sys_id wins (9 of 9 cases) | test UIBT-103 [TEST] |
| `sys_ux_app_route.order` (two routes with one `route_type` on one app configuration) | `order` breaks no tie; the route with the higher sys_id wins (4 of 4 cases) | test UIBT-103 [TEST] |

Chapter 11 and chapter 18 cover the theme rule. Chapter 3, sections 3.8 and 3.15, cover the two rules of test UIBT-103. A transpiler must never write two page properties with one name, or two routes with one `route_type`. If two exist, `order` does not help.

### 2.11.5 The screen hands values to the page

`sys_ux_screen.macroponent_config` sets props of the page macroponent. [PDI] A new screen from UI Builder has this value. [TEST]

```json
{
  "bare": {"type": "JSON_LITERAL", "value": true},
  "headerLevel": {"type": "JSON_LITERAL", "value": "1"},
  "headingOnlyVisibleToScreenReaders": {"type": "JSON_LITERAL", "value": false},
  "interceptNotifications": {"type": "JSON_LITERAL", "value": false},
  "label": {"type": "JSON_LITERAL", "value": ""},
  "propagateNotifications": {"type": "JSON_LITERAL", "value": false},
  "scrollable": {"type": "JSON_LITERAL", "value": "y"}
}
```

Older screens store plain values with no `type` wrapper. [PDI] [GH]

```json
{"tinyId":"","label":"","bare":true,"scrollable":"y","headerLevel":"1","interceptNotifications":false,"propagateNotifications":false}
```

The page gets its props from two places: the URL parameters and `macroponent_config`. [GH]

## 2.12 Two generations of experience

`sys_ux_page_registry` holds two kinds of row. [PDI]

| | Macroponent generation | Legacy page generation |
|---|---|---|
| Rows on dev435256 | 135 of 150 | 15 of 150 |
| `sys_ux_page_registry.root_macroponent` | set | empty |
| `sys_ux_page_registry.page` | empty on most rows; set on 8 rows | a `sys_ux_page` row |
| The shell is | a `sys_ux_macroponent` with `category` = `chrome` | a tree of `sys_ux_page_element` rows |
| `admin_panel_table` | `sys_ux_app_config` | `sys_aw_master_config` for `workspace/agent`; `sys_ux_app_config` for `appcollaboration` and `tablebuilder`; empty for the other 12 |
| Pages come from | routes, screens and page macroponents | the tables below |
| UI Builder edits it | yes | no |

All values in this table are [PDI]. The counts come from the dump. After the write tests, the first column has 139 of 154 rows, and the second column still has 15. [PDI] Section 2.8.2 splits the macroponent generation by app shell.

Eight rows have both `root_macroponent` and `page` set. [PDI] Their paths are `role_builder`, `creatorstudio`, `sn-spoke-builder`, `workflow-studio`, `wdf-home`, `servicenow-studio`, `appenginestudio` and `notification_builder`. [PDI] Test UIBT-138 answered which field the platform uses. [TEST] A test experience had `root_macroponent` = Workspace App Shell and `page` = "Workspace Core". At run time the Workspace App Shell rendered with the routed page. So `root_macroponent` wins over `page`. This chapter counts the eight rows in the macroponent generation because `root_macroponent` is set.

### 2.12.1 The legacy chain

`sys_ux_page` has the label "UX App Shell UI". [PDI] A row has a title and a `root_element`. [PDI] dev435256 has 21 rows. [PDI]

`sys_ux_page_element` builds a tree. [PDI] Its fields include `parent`, `parent_slot`, `component`, `order`, `is_root` and `tree_root`. [PDI] `component` points to `sys_ux_lib_component`. [PDI] dev435256 has 54 rows. [PDI]

The Agent Workspace row shows the whole chain. [PDI]

```
sys_ux_page_registry  path = workspace/agent, active = false
  .page -> sys_ux_page "Workspace Core"
     .root_element -> sys_ux_page_element "Workspace Page Root"
        .component = sn-workspace-layout
  .admin_panel_table = sys_aw_master_config
```

Related tables in the legacy family are these. [PDI]

| Table | Rows | Role |
|---|---|---|
| `sys_ux_content_picker` | 2 | a subclass of the page element |
| `sys_ux_content_placeholder_elem` | 6 | a place where custom content can go |
| `sys_ux_custom_content_root_elem` | 12 | custom content for a placeholder |
| `sys_ux_page_action` | 27 | actions (events) of the legacy page |
| `sys_ux_page_action_binding` | 15 | bindings of those actions |
| `sys_ux_children`, `sys_ux_children_slot`, `sys_ux_children_layout` | 10, 28, 8 | slots and layouts |

A 2020 community app shows a customer experience of this generation. [GH] Its row has `path` = `workspace/simple_todo` and `page` = "Workspace Core". [GH] Its `admin_panel_table` is `sys_aw_master_config`. [GH] It places content with `sys_ux_custom_content_root_elem`. [GH]

A 2019 app on GitLab, "Configuration Verification", has the same shape. [GH] Its `sys_ux_page_registry` row points to the page "Workspace Core". [GH] Its `sys_aw_master_config` row holds the settings that page properties hold today. [GH]

| Field of `sys_aw_master_config` | Value in the 2019 app |
|---|---|
| `workspace_url` | `configuration_veri` |
| `compiled_page` | `b70867ad…` (Workspace Core) |
| `compiled_page_registry` | a reference to `sys_ux_page_registry` |
| `navigation_type` | `tab` |
| `global_search`, `global_search_data`, `search_enabled` | search settings |
| `notifications_enabled`, `user_preference_controls_enabled` | switches |

All rows in this table are [GH]. The app also has `sys_aw_module`, `sys_aw_renderer`, `sys_aw_list`, `sys_aw_list_category` and `sys_aw_new_menu_item` rows. [GH] Chapter 9 gives their fields.

The legacy rows on dev435256 are builder tools and the old Agent Workspace. [PDI] Ten rows are `build/ui`, `build/pc`, `build/workspaces`, `workspace/agent`, `mobile-app-builder`, `flow-diagram`, `flow-template`, `fd-now-assist`, `appcollaboration` and `tablebuilder`. [PDI] The other five rows have paths that start with `mobile_card_builder/`. [PDI] Two of those rows share the path `mobile_card_builder/patterns`. One is active and one is not. [PDI]

UI Builder itself has a row in each generation. [PDI]

| `path` | `title` | Shell |
|---|---|---|
| `build/ui` | UI Builder | `page` = `sys_ux_page` "UI Builder" |
| `builder/ui` | UI Builder | `root_macroponent` = "UIB App Shell" |

UI Builder pages do not use the legacy family. [PDI] A transpiler must write the macroponent generation only. It should know the legacy tables so that it can recognise them and leave them alone. Chapter 9 covers the `sys_aw_*` tables of Agent Workspace.

## 2.13 Worked example 1: a classic page

This small chain shows every link with one variant and one component. All facts are [PDI].

| Step | Record | Key values |
|---|---|---|
| URL | | `/now/nav/ui/classic/params/target/incident_list.do` |
| Experience | `sys_ux_page_registry` `a84adaf4c700201072b211d4d8c260b7` | `path` = `nav/ui`; `root_macroponent` = UXR Base Experience Shell |
| App configuration | "Unified Navigation App Config" | `landing_path` = `home` |
| Route | `sys_ux_app_route` `a239f71a070c20105fca5d1aead300d6` | `route_type` = `classic`; `optional_parameters` = `target` |
| Screen collection | `sys_ux_screen_type` `1a39fbd6070c20105fca5d1aead300f8` | `name` = `Classic` |
| Screen | `sys_ux_screen` `6239f71a070c20105fca5d1aead300a8` | `name` = `Classic Default`; `order` 0; `macroponent_config` = `{ "target" : "home.do", "bare" : true }` |
| Page | `sys_ux_macroponent` `1239fbd6070c20105fca5d1aead300ff` | `name` = `Classic`; `category` = `page`; extends "Page Template"; one prop `target` |
| Component | `sys_ux_macroponent` `9928b8e08a055e1e590e0bca7c5456b0` | `name` = `sn-legacy-screen`; props `src` and `userSettings` |

The target value `incident_list.do` in the URL row is an example. The documents show that the value is URL-encoded. [DOC]

![The Incidents list as a classic page inside the Unified Navigation frame. The URL was `/now/nav/ui/classic/params/target/incident_list.do`.](../images/req-ch02-04.jpg)

The experience `nav/ui` has more routes in several scopes. [PDI] They include `home`, `classic`, `search`, `notifications`, `custom403`, `custom404`, `record` and `simplelist`. [PDI] The home page of the Next Experience frame is itself a UI Builder page with variants. [VID UIpIx6n_uyg 40:45] Service Operations Workspace ships a variant of that page. The variant sends the user to the workspace. [VID UIpIx6n_uyg 40:45] UI Builder lists the experience as "Unified Navigation App". [VID 5fvAfQ3E8dg 48:29]

## 2.14 Worked example 2: Service Operations Workspace

Service Operations Workspace (SOW) is a large shipped workspace. All facts in this section are [PDI] unless a tag says otherwise.

### 2.14.1 From the URL to the shell

The user opens `/now/sow/`.

| Step | Record | Key values |
|---|---|---|
| 1 | `sys_ux_page_registry` `aa881cad73c4301045216238edf6a716` | `path` = `sow`; scope `sn_sow` |
| 2 | `sys_ux_app` `c86a62e2c7022010099a308dc7c26022` | "Unified Navigation app shell"; `shell_root` = "Unified Navigation App Shell" |
| 3 | `sys_ux_macroponent` `c276387cc331101080d6d3658940ddd2` | "Workspace App Shell"; prop `appId` = the registry sys_id |
| 4 | `sys_ux_app_config` `4d69d0ed73c4301045216238edf6a7ea` | `landing_path` = `home` |
| 5 | 32 `sys_ux_page_property` rows | `chrome_header`, `chrome_toolbar`, `chrome_tab`, `chrome_main` and 28 more |

![The `sys_ux_page_registry` form of Service Operations Workspace. It shows App Shell UI, Parent App, Admin panel and the UX Page Properties list.](../images/req-ch02-02.jpg)

The notes name thirteen scopes and packages that add records to this one experience. They include `sn_sow`, `sn_sow_itsm_common`, `sn_sow_inc`, `sn_sow_record`, `sn_sow_req`, `sn_sow_interaction` and `sn_sow_collab`. The app shell is in the scope "Workspace App Shell". The "List" page is in the scope "Common Page Templates". The outer frame is in `polaris_app_shell`. The link between these records is always a reference field and never the scope.

### 2.14.2 The toolbar names routes

The `chrome_toolbar` page property is an array of buttons. Each button has `routeInfo.route`. That value equals a `sys_ux_app_route.route_type`.

| Button `id` | `routeInfo.route` | `order` | `availability.roles` |
|---|---|---|---|
| `home` | `home` | 100 | `["itil,sn_sow.sow_home,sn_sow_srm.srm_responder"]` |
| `list` | `list` | 200 | `["itil,sn_sow.sow_list"]` |
| `teams` | `teams` | 300 | `[]` |
| `schedules` | `schedules` | 400 | a list of seven roles in one string |
| `it-agent-dashboard` | `dashboard` | 500 | `["itil,sn_sow.it_agent_dashboard_user"]` |

The roles array holds one string with commas. That is how the instance stores it.

### 2.14.3 The route `home` and its five variants

No route is in the URL, so the shell uses `landing_path` = `home`. The route `home` has no `fields`. It points to the screen collection "Home". The collection has five screens.

| `order` | `active` | Screen | Page macroponent | Audiences |
|---|---|---|---|---|
| 50 | true | Service desk manager landing page SNC | `83a322289cd37ad0f877a29a1627c841` | Service desk managers |
| 100 | false | Service desk landing page SNC | Service desk landing page | four audiences |
| 200 | false | Tier2/3 specialist landing page SNC | SOW Tier 2/3 specialist landing page SNC | two audiences |
| 1000 | true | Service desk landing page PAR SNC | `0d0e3be8470c5210632ef855516d43b9` | SOW Common Audience, Service desk agents and two more |
| 2000 | true | Tier2/3 specialist landing page PAR SNC | Tier2/3 specialist landing page PAR SNC | two audiences |

The audiences hold role names.

| Audience (`sys_ux_applicability`) | `role_names` | User criteria |
|---|---|---|
| Service desk managers | `sn_sow_itsm_common.sn_service_desk_manager` | none |
| Service desk agents | `sn_service_desk_agent` | none |
| SOW Common Audience | `admin,sn_sow_admin.sn_sow_admin` | none |
| SOW Service Desk Landing Page Audience | `itil` | inclusion "Service Desk Group Inclusion" |
| SOW Tier 2/3 landing page Audience | `itil` | none |

A user with the role `sn_sow_itsm_common.sn_service_desk_manager` fits the variant at order 50. Under the rule "lowest order first", that user gets the manager landing page. A speaker describes the SOW chain as: redirection, then role, then audience. [VID gIw06ID_1KY 13:47]

### 2.14.4 The manager landing page

The page macroponent "Service desk manager landing page SNC" extends "Page Template". Its `props` field is `[]`. Its composition is 35 KB.

| Part | Content |
|---|---|
| `composition` | `body_main` (Container), with `viewport_1` (a viewport) and `dashboard` (Dashboard component) inside |
| `data` | `dashboard_controller` (type CONTROLLER), `ai_specialist_enabled` (TRANSFORM), `get_base_dashboard` (COMPOSITE, "Look up a single record") |
| `layout` | type `flex`, one item `body_main`, version 3.0.0 |
| `state_properties` | `visibleDashboard`, `hideAISpecialist`, `baseDashboard` |
| `internal_event_mappings` | `{}` |

The data resource `dashboard_controller` takes `experienceId` from a `CONTEXT_BINDING` with address `["appId"]` and category `app`. The state property `visibleDashboard` starts from the page property `tier1DefaultDashboard`. So the page reads values of the experience without knowing which experience hosts it.

The other active default, "Service desk landing page PAR SNC", has three viewports. They are `viewport_xio`, `viewport_dbh` and `viewport_usi`. The nested routes `announcement`, `quick-link` and `upcoming-task` render in them. Videos show the same nesting from the editor: the content of the SOW landing page lives in sub pages. [VID lOoVB0NFNCc 3:36] [VID 5p6KRg4zMdg 4:30]

### 2.14.5 The route `record` and its four variants

The user opens `/now/sow/record/incident/<sys_id>`. The route `record` has `fields` = `table,sysId`. So `table` = `incident` and `sysId` = the last segment. The route points to the collection "Record".

![The record page of Service Operations Workspace for INC0000002. It shows the frame header, the side toolbar, the tabs and the content.](../images/req-ch02-01.jpg)

| `order` | Screen | Page macroponent | `screen_condition` |
|---|---|---|---|
| 50 | Catalog Item Page SNC | Catalog Item Page | `__script_data__.record.variantToLoad=CatalogItemPageSNC` |
| 90 | SRP Record | SRP Record (`c5d9c00443fa2110f20fff53e9b8f2d0`) | none |
| 200 | Draft Email Page SNC | Compose Email | `table=sys_email_draft` |
| 300 | Preview Email Page SNC | Preview Email | `table=sys_email` |

The first condition reads a value from a server script. The row is `sys_ux_screen_type_condition_script` "Scripted routed conditions for SOW Record". It has `namespace_key` = `record` and `object_keys` = `variantToLoad`.

```js
/*
 *  @param {params} params are limited to the required parameters of the route
 */
(function scriptedRouteConditionFunction(params) {
    return new sn_sow_record.SOWRecordTabUtil().getPageVariantForRecordTable(params);
})(inputProperties);
```

For an incident, "SRP Record" is the page. Its composition is 458 KB and its `data` field is 53 KB. Its first data resource is a controller, `029f04e053610110ac9bddeeff7b1294`, the "Form" controller. Its screen has this `macroponent_config`, shortened.

```json
{
  "__hasChatOnPage": {"type": "JSON_LITERAL", "value": true},
  "__hasUtilityPanel": {"type": "JSON_LITERAL", "value": true},
  "bare": {"type": "JSON_LITERAL", "value": true},
  "headerLevel": {"type": "JSON_LITERAL", "value": "1"},
  "label": {"type": "TRANSLATION_LITERAL", "value": {"code": null, "comment": "", "message": ""}},
  "scrollable": {"type": "JSON_LITERAL", "value": "y"}
}
```

Section 2.11.4 gives the rule for these four variants: a matching condition ranks above `order`. "SRP Record" is the fallback.

### 2.14.6 Tabs and sidebars on the record page

The record page hosts more pages. A route joins a page collection when it sets `sys_ux_app_route.extension_point`. Scope `sn_sow_record` has the collections "SOW - Record tabs left/middle/right", "SOW - Sidebar tabs top" and "SOW Record page modals".

The route `incident-overview` is a tab. Its `parent_macroponent` is "Record Page Tabs". Its screen has the condition `parent.table=incident^parent.sysId!=-1`. So the tab shows only for a saved incident.

A scripted condition can also read data of the parent page. The screen "Playbook SNC" has this `sys_ux_screen_condition` script.

```js
(function showPlaybookTab(params) {
    return new sn_sow.SOWDefaultRecordRouteUtil().hasPlaybook(params.data.table, params.data.sysId);
})(inputProperties);
```

The row has `scripted_condition` = true. Its `conditions_params_mapping` field feeds `params.data`. The field holds a `MAP_CONTAINER` with two `DATA_OUTPUT_BINDING` values.

```json
{
  "type": "MAP_CONTAINER",
  "container": {
    "table": {"type": "DATA_OUTPUT_BINDING", "binding": {"address": ["sowrecordctrl", "inputs", "inputTable"]}},
    "sysId": {"type": "DATA_OUTPUT_BINDING", "binding": {"address": ["sowrecordctrl", "inputs", "inputSysId"]}}
  }
}
```

The address names the data resource `sowrecordctrl` of the parent page. The screen "Playbook SNC" has a second `sys_ux_screen_condition` row. That row has no mapping and `is_result_memoizable` = true. Its script checks two plugins with `GlidePluginManager.isActive`. The notes do not show how the platform joins two condition rows of one screen. [UNSURE] Test UIBT-109 confirms the shape of such rows (`script`, `scripted_condition`, `is_result_memoizable`). [TEST] On a top-level screen two rows, like one row, have no effect. Test UIBT-206 wrote such rows inside a viewport, where the business rule allows them. [TEST] One row and two rows both had no effect when the nested page was opened by URL. So the join is still not known. A viewport that is loaded by a handler or by tabs was not tested. [UNSURE]

### 2.14.7 Tabs in the shell

The `chrome_tab` property has the key `contextual`. Its value is `["record","kb_view","group-list","overall-experience","application"]`. These are the `route_type` values that open as tabs. The key `newTabMenu` builds the "+" menu. One entry opens the route `record` with `fields` `{table:"incident", sysId:"-1"}`. The value `-1` for `sysId` means a new record. [GH]

## 2.15 Worked example 3: the Conference Notes app

The Conference Notes app is a small workspace from the ServiceNow Dev Program repository `UI-Builder-Conference-Notes-App`. All facts in this section are [GH]. The app is in scope `x_snc_bam_you_i_0`.

### 2.15.1 The records

| Table | Count | Notes |
|---|---|---|
| `sys_ux_page_registry` | 1 | `title` = `U&I Conference notes`; `path` = `conference-notes` |
| `sys_ux_app_config` | 1 | `name` = `U&I Conference notes App Config`; `landing_path` = `home` |
| `sys_ux_page_property` | 16 | `chrome_header`, `chrome_toolbar`, `chrome_tab`, `chrome_main`, `chrome_footer`, `chrome_preferences` and 10 more |
| `sys_ux_app_route` | 15 | |
| `sys_ux_screen_type` | 15 | |
| `sys_ux_screen` | 23, plus 1 in `author_elective_update/` | |
| `sys_ux_macroponent` | 13, plus 1 | all `category` = `page` |
| `sys_ux_client_script` | 14, plus 11 | |
| `sys_ux_event` | 12 | |
| `sys_uib_screen_test_values` | 10, plus 1 | |
| `sys_security_acl` | 16 | one is the route ACL `now.conference-notes.*` |

The experience uses the shipped Workspace App Shell, `c276387cc331101080d6d3658940ddd2`. Its `parent_app` is `c86a62e2c7022010099a308dc7c26022`. The export holds neither record. An exported UI Builder app holds its pages, routes, screens, scripts, events and properties. It never holds the component definitions or the shells.

The ACL name is `now.conference-notes.*`, although the scope starts with `x_`. Section 2.3.2 gives other cases where the ACL prefix and the scope name differ.

### 2.15.2 The routes

| `route_type` | `fields` | `optional_parameters` | Page of the screen |
|---|---|---|---|
| `home` | none | `rootNode,levels,sysId,edit` | Home (in the export) |
| `list` | none | `listId,configId,tinyId` | List `2c08111d…` (platform) |
| `simplelist` | `table` | `listTitle,query,disableInlineEditing` | Simple List (platform) |
| `record` | `table,sysId` | `query,extraParams,views,selectedTabIndex` | Record Default (a copy in the export) |
| `search` | `globalSearchViewConfigId` | `searchTerm` | Search results (platform) |
| `kb_view` | `table,sysId` | none | Knowledge View (platform) |
| `contact-entry` | `table,sysId` | `query,views,activityLogs,extraParams,fields,screen,selectedTabIndex,userPrefs` | Default (in the export) |
| `notificationtray` | five fields | none | Workspace notification; element id `wsSidepanel` |

The workspace also has routes for dashboards and analytics: `dashboards`, `dashboard-library`, `analytics-center`, `ac_kpi_details` and `visualization-designer`. Most screens point to platform pages. The app only needs its own page macroponent where it changes the page.

### 2.15.3 The variants

| Collection | Screen | `order` | `screen_condition` |
|---|---|---|---|
| Home | isaac-vicentini | -10 | none |
| Home | Home default | 0 | none |
| Home | amoore-coder | 0 | none |
| Home | phr-nk | 0 | none |
| Home | sheikhafsarzap | 0 | none |
| Home | zdn-workspace | 0 | none |
| Record | Record Default | 0 | none |
| Record | Contact Record Page | 100 | `table=x_snc_bam_you_i_0_contact` |
| Contact entry | Default | 0 | none |
| Contact entry | amoore-coder Contact entry | 0 | none |

Contributors each added a Home variant. The export has no `sys_ux_applicability_m2m_screen` row, so no variant has an audience. Five Home variants share order 0. One video says that equal orders give an undefined result. [VID foQ2zFjDTQI 19:51] Only the variant at order -10 has a clear place under the rule "lowest order first".

### 2.15.4 The toolbar

The `chrome_toolbar` property has five buttons. Their `routeInfo.route` values are `home`, `list`, `contact-entry`, `analytics-center` and `isaac-vicentini-contact-entry`. The last button also passes fields.

```json
{"route":"isaac-vicentini-contact-entry","fields":{"table":"x_snc_bam_you_i_0_contact","sysId":"-1"}}
```

### 2.15.5 The Home page macroponent

The page "Home" (`034dbba3d60f42107487b2169cc93fee`) is a complete small page.

| Field | Value |
|---|---|
| `category` | `page` |
| `extends` | `19be392623033300f4b4c50947bf65ba` (Page Template) |
| `props` | two props: `sysId` and `edit` |
| `data` | `[]` |
| `state_properties` | `[]` |
| `internal_event_mappings` | `{}` |
| `layout` | type `grid`, one item `dashboard`, version 3.0.0 |
| `composition` | one node: `elementId` = `dashboard`, a Dashboard component |
| `dispatched_events` | one `sys_ux_event`: `NAV_ITEM_SELECTED_RELAY_034dbba3…` |

The props `sysId` and `edit` match two optional parameters of the route `home`. The Dashboard component reads three kinds of context.

```json
{
  "dashboardSysId": {"binding": {"address": ["sysId"], "category": "props"}, "type": "CONTEXT_BINDING"},
  "experienceId":   {"binding": {"address": ["appId"], "category": "app"}, "type": "CONTEXT_BINDING"},
  "userInfo":       {"binding": {"address": ["user"], "category": "session"}, "type": "CONTEXT_BINDING"}
}
```

### 2.15.6 The trace

The user opens the record route for a new contact. This chapter infers the `/now/` prefix from the ACL name. [UNSURE]

```
/now/conference-notes/record/x_snc_bam_you_i_0_contact/-1
```

1. The path `conference-notes` matches `sys_ux_page_registry.path`. The row gives the Workspace App Shell.
2. The platform checks the ACL `now.conference-notes.*` (type `ux_route`, operation read) against the roles of the user.
3. `admin_panel` gives the `sys_ux_app_config` row `074dfba3440f42107ea67b33b7086b10`. A URL with no route would use `landing_path` = `home`.
4. The segment `record` matches the `sys_ux_app_route` with that `app_config` and `route_type` = `record`.
5. `fields` = `table,sysId` takes the next two segments. So `table` = `x_snc_bam_you_i_0_contact` and `sysId` = `-1`.
6. The route `screen_type` gives the collection "Record". Its two screens are the candidates.
7. The engine picks one screen by `active`, `order`, `screen_condition` and audience.
8. The screen `macroponent` gives the page. `macroponent_config` and the URL parameters fill the page props.
9. The page data resources start. The `record` controller takes `inputTable` and `inputSysId` from props.
10. The controller also reads `actionConfigId`, `ribbonConfigId` and `viewRuleConfigId` from page properties, through the `app` context.
11. The `layout` and `composition` render.
12. A component event runs its targets: a client script, a data operation or another event.

## 2.16 Inside the page: components, data and events

This section gives the short form. Chapter 4 gives every key.

### 2.16.1 The page is a macroponent

Each variant of a page is one `sys_ux_macroponent` row. [VID eUfMmTq0StU 14:21] [VID BU79zq1-L6g 14:19] Components live in the same table. [VID 3KDrbJK25FA 9:23]

A ServiceNow speaker explains the idea. "Instead of writing a [Seismic] component in JavaScript, you declaratively define your component's composition, data and business logic and the system generates the Seismic component at runtime." [VID QZaDPqlX6mw 30:55]

The table label of `sys_ux_macroponent` is "UX Macroponent Definition". [PDI] `sys_ux_macroponent.category` tells the kinds apart. The choice list has 14 values. [PDI] dev435256 has 3,732 rows. [PDI]

| `category` | Rows | Meaning |
|---|---|---|
| `component` | 1,762 | a component |
| `page` | 1,535 | a page variant |
| `primitives` | 143 | choice label "Primitive" |
| `sub_page` | 70 | a sub page |
| `controller` | 41 | a controller |
| `ui_controller` | 35 | a controller for user interface state |
| `chrome` | 32 | choice label "App Shell UI" |
| `macroponent` | 25 | not in the choice list |

All rows in this table are [PDI]. Smaller groups exist: `bundle` has 11 rows, `modal` has 7 and `viewport` has 5. [PDI] The choice list also has `modeless_dialog`, `modeless_dialog_bundle`, `popover` and `client_state_data_broker`. [PDI] The label of `client_state_data_broker` is "Data Broker Proxy". [PDI]

Most pages extend one record. 1,550 macroponents have `extends` = "Page Template" (`19be392623033300f4b4c50947bf65ba`). [PDI] A new page from UI Builder has this value too. [TEST]

Pages and components share this one table. That fact carries a risk. A custom component is a component that a developer writes in code. The developer deploys it with the command `snc ui-component deploy`. [NPM] The command runs the npm package `@servicenow/cli`, which is the `now-cli` code. [NPM] The deploy writes a `sys_ux_macroponent` row for the component through the Table API. [NPM] The deploy computes the sys_id of each row as an md5 hash, so a second deploy updates the same rows. [NPM] With the option `--force`, the deploy deletes rows in the target scope that are not part of the build. [NPM] `sys_ux_macroponent` is one of the tables in that delete list. [NPM] So a forced deploy into a scope that holds UI Builder pages would delete those pages. [NPM] The rule is to keep custom components in a scope of their own. A test on dev435256 confirmed the delete, first with a decoy page row and then with a live page variant. [TEST] Chapter 12 covers the deploy in full.

### 2.16.2 The fields that build the page

| Field | What it holds | Short example |
|---|---|---|
| `sys_ux_macroponent.props` | the inputs of the page; URL parameters and screen values fill them | `[{"name":"sysId", ...}]` [GH] |
| `sys_ux_macroponent.composition` | the tree of components, as JSON | one node with `elementId` = `dashboard` [GH] |
| `sys_ux_macroponent.layout` | where the top elements go | `{"default":{"type":"flex", ...},"version":"3.1.0"}` [TEST] |
| `sys_ux_macroponent.data` | the data resources of the page | `dashboard_controller`, type CONTROLLER [PDI] |
| `sys_ux_macroponent.state_properties` | the client state parameters | `visibleDashboard` [PDI] |
| `sys_ux_macroponent.internal_event_mappings` | handlers for page events | key `MACROPONENT_READY` [PDI] |
| `sys_ux_macroponent.dispatched_events` | a comma list of `sys_ux_event` sys_ids that the page sends | one sys_id [GH] |
| `sys_ux_macroponent.handled_events` | a comma list of `sys_ux_event` sys_ids that the page handles | 4 sys_ids [PDI] |
| `sys_ux_macroponent.form_factors` | named width limits for responsive values; `{}` on most pages | `{"custom_ff_1": {"max-width": 640, "reference": "macroponent"}}` [GH] |

A new empty page does not hold JSON in every field. In the Cafeteria Management app, three new pages have empty strings in `composition`, `data`, `layout` and `internal_event_mappings`. [GH] Their `props` field is `[]` and their `form_factors` field is `{}`. [GH] The first save with content turns the empty strings into JSON. [GH]

The keys of `form_factors` come back in other fields of the same row. `layout.queries[].queryId` names one key. [GH] A property value of type `CLIENT_RESPONSIVE_QUERY` holds one value per key. [GH] Chapter 4 and chapter 7 give both shapes.

A video says the Composition field is the JSON of the content tree in UI Builder. [VID T4s4rCz5iVw 18:35]

![The UI Builder editor with the content tree, the stage and the configuration panel](../images/04-editor-overview.jpg)

### 2.16.3 Components

Each composition node names a definition. [PDI]

```json
{"definition": {"id": "f552e6a932780394b6f06c14071aa115", "type": "MACROPONENT"},
 "elementId": "dashboard", "elementLabel": "Dashboard"}
```

`definition.id` is the sys_id of another `sys_ux_macroponent`. [GH] The `definition.type` values in the notes are `MACROPONENT`, `MACROPONENT_VIEWPORT`, `MACROPONENT_VIEWPORT_HEADLESS` and `CONDITIONAL`. [PDI]

A node gets its settings in `propertyValues`. [PDI] Each value is a literal or a binding. [PDI] The node keys seen in the shell are `elementId`, `elementLabel`, `definition`, `propertyValues`, `eventMappings`, `slot`, `isHidden`, `isNonDestructive`, `overrides`, `conditionals`, `hoistedContent`, `preset` and `styles`. [PDI]

At run time each component is a custom HTML element with a shadow root. [VID 6MbgVMrB8vo 36:50] The button is `<now-button>`. [VID QjHOqdHRybk 10:09] Styles do not pass in or out of the shadow root. [VID QjHOqdHRybk 10:09]

The design rule is "props down, events up". [VID QjHOqdHRybk 16:52] A parent passes properties to a child. A child sends events to its parent.

### 2.16.4 Data resources

The page fetches data, and the components use it. A video states the principle: components "are no longer responsible for fetching their own data". [VID 82wQ_-4-6oQ 0:00]

Each item in `sys_ux_macroponent.data` is one data resource. [PDI] Its keys are `definition`, `dependencies`, `elementId`, `elementLabel`, `eventMappings`, `inputValues` and `readEvaluationMode`. [PDI] The `definition.type` values in the notes are `COMPOSITE`, `TRANSFORM`, `REST`, `GRAPHQL`, `CLIENT_STATE` and `CONTROLLER`. [PDI]

A component reads the result through a `DATA_OUTPUT_BINDING`, or through the short form `@data.<id>.output...`. [PDI]

![A data resource in the UI Builder data panel](../images/06-data-resource-controller.jpg)

Chapter 5 covers data resources and data brokers.

### 2.16.5 Events

An event mapping joins a source event to one or more targets. [PDI] The `targets[].type` values in the notes are `CLIENT_SCRIPT` and `EVENT`. [PDI] A target can also hold `operation`, `broker`, `declarativeAction` and `conditional` keys. [PDI]

Event mappings live in three places.

| Place | Scope of the mapping |
|---|---|
| `composition[].eventMappings` in `sys_ux_macroponent` | events of one component [PDI] |
| `sys_ux_macroponent.internal_event_mappings` | events of the page itself, such as `MACROPONENT_READY` and `MACROPONENT_PROPERTY_CHANGED` [PDI] |
| `sys_ux_screen.event_mappings` | events that the page sends to its parent [PDI] |

Data resources have event mappings too, for events such as `sn_uxf.DATA_FETCH_SUCCEEDED`. [PDI]

![Event mappings of a page in UI Builder](../images/07-page-event-mappings.jpg)

A video gives the loop in six steps. [VID D_1qP3bbP34 25:34]

1. Data resources fetch data.
2. Bindings pass the data to components.
3. A component shows the data.
4. The component sends events.
5. Scripts change state.
6. Data resources refresh.

Chapter 6 covers client scripts and events.

## 2.17 How navigation closes the loop

A page cannot change the route by itself. The app shell does navigation and opens modals. [VID QjHOqdHRybk 33:44] A page reaches the shell through relay events. [VID QjHOqdHRybk 33:44] A relay event passes an event from the page macroponent to its parent. [VID QjHOqdHRybk 33:44]

The Conference Notes "Home" page shows the three steps. [GH]

**Step 1. The component event names a page event.** The Dashboard component maps its event `sn_dashboard.DASHBOARD_DESIGNER#REDIRECT_DASHBOARDS_OVERVIEW` to a page event. The target is this event, with a payload that names the route `home`. [GH]

```
x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee
```

The suffix is the sys_id of the page macroponent. [GH] The event is a `sys_ux_event` row in the app. [GH] The page lists it in `sys_ux_macroponent.dispatched_events`. [GH]

**Step 2. The screen maps the page event to a shell event.** `sys_ux_screen.event_mappings` of "Home default" has one entry, shortened here. [GH]

```json
[{"sourceEventApiName": "x_snc_bam_you_i_0.NAV_ITEM_SELECTED_RELAY_034dbba3d60f42107487b2169cc93fee",
  "targets": [{"type": "EVENT",
     "event": {"apiName": "sn_canvas_core.NAV_ITEM_SELECTED",
               "sysId": "8b82bf18e5276c8e423b6e4e0889b463",
               "payload": {"type": "MAP_CONTAINER", "container": {
                  "route": {"type": "EVENT_PAYLOAD_BINDING", "binding": {"address": ["route"]}}}}}}]}]
```

The full payload copies nine keys with `EVENT_PAYLOAD_BINDING`: `route`, `fields`, `params`, `redirect`, `passiveNavigation`, `title`, `multiInstField`, `targetRoute` and `external`. [GH]

**Step 3. The shell matches the route again.** The shell handles `sn_canvas_core.NAV_ITEM_SELECTED`. It matches `route` against `sys_ux_app_route.route_type`. [GH] The chain of section 2.2 then runs again from the route step.

The shell target events seen in screen mappings are these. [GH] [PDI]

| Shell event | Relay name family on the page |
|---|---|
| `sn_canvas_core.NAV_ITEM_SELECTED` | `NAV_ITEM_SELECTED_RELAY_<page sys_id>` |
| `sn_canvas_core.CONTENT_UPDATED` | `CONTENT_UPDATED_RELAY_<page sys_id>` |
| `sn_canvas_core.MODAL_SELECTED` | `MODAL_SELECTED_RELAY_<page sys_id>` |

A fourth relay family, `CONTENT_ITEMS_SELECTED_RELAY_<page sys_id>`, also exists. [GH] The notes do not name its shell event.

On dev435256, 1,407 screens have event mappings. [PDI] This count leaves out screens whose `event_mappings` value is the empty list `[]`. [PDI] A video shows that UI Builder fills the screen field after a page save with handlers. [VID 5QjZ4e9JHDY 14:20]

One exported app does not follow the three steps. In the Cafeteria Management app, all five screens have an empty `sys_ux_screen.event_mappings` field. [GH] Its list page is a copy of the platform "List" page. [GH] The copy still sends `sn_uib_base_aw.NAV_ITEM_SELECTED_RELAY_2c08111d0fc21010036a83fa68767ef6`. [GH] The suffix is the sys_id of the platform page and not the sys_id of the copy. [GH] The copy made no `sys_ux_event` row. [GH] The page also maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED` in its `internal_event_mappings`. [GH] The videos of that app show that navigation works. The relay event has no screen mapping there. The page does not need one: its own mapping to `sn_canvas_core.NAV_ITEM_SELECTED` is enough. Test UIBT-34 proved this form on a test page: a mapping in `internal_event_mappings` to that shell event opened the target page with an empty `sys_ux_screen.event_mappings`. [TEST] UIBT-34

A transpiler must write all three parts for any navigation: the `sys_ux_event` row, the mapping in the page and the mapping in the screen. That form is what UI Builder writes on dev435256. [PDI] [VID 5QjZ4e9JHDY 14:20] Chapter 6 gives the details.

## 2.18 What UI Builder writes for the smallest chain

The write test made one experience and one empty page in UI Builder. [TEST] The test read `sys_update_xml` afterwards. [TEST] The same tables appear in a scoped app and in Global. [TEST]

| When | Records written |
|---|---|
| Create experience | `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl` (type `ux_route`), `sys_security_acl_role` |
| First open of the experience in UI Builder | two `sys_ux_page_property` rows: `chrome_header` and `chrome_footer` |
| Create page | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` |

So eleven records make the smallest chain that UI Builder writes. [TEST] A video names four records for a new page: the macroponent, the screen collection, the screen and the route. [VID PSeTXiMq84c 0:01] A new variant adds only one screen and one macroponent. [VID PSeTXiMq84c 3:16]

The Cafeteria Management app on GitHub confirms these groups from a second instance. [GH] The time stamps of its records show which builder step wrote which rows. [GH]

| Builder step | Records with one shared time stamp or the next seconds |
|---|---|
| Create experience | `sys_ux_page_registry` and `sys_ux_app_config` in the same second; then the `ux_route` ACL and its `sys_security_acl_role` row for `canvas_user`, created by user `system`; then `chrome_header` and `chrome_footer` |
| Create page from scratch | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` |
| Create variant | `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` |
| Delete variant | a delete record for each of the same three rows |
| Add an audience to a variant | one `sys_ux_applicability_m2m_screen` row |
| Add the category "Workspace" on the classic form of the experience | one `sys_ux_registry_m2m_category` row with `order` = 500 |

All rows in this table are [GH]. The last step is not a UI Builder step. The author did it on the classic form. [VID pP9Tv6lFKTY 2:32] So a new variant writes three records, not two. [GH] The video above leaves out the `sys_uib_screen_test_values` row. A page that UI Builder copies from a page template brings more rows. [GH] The copy gets new sys_ids for the macroponent and for each client script. [GH] UI Builder also copies the nested routes and the `sys_ux_addon_event_mapping` rows of the template. [GH] Chapter 8 covers page templates.

The Fluent SDK path writes a different set. The two test workspaces from the Fluent SDK on dev435256 have no `ux_route` ACL. [TEST] [PDI] A query for ACL names with `uibm` returns only the two ACLs that UI Builder wrote. [PDI] So a transpiler that writes the experience row itself must also write the ACL and its role row. [GH] A Fluent source can do this with an `Acl()` call. Test UIBT-80 installed the ACL `x.906694.uibm-t80.*` with the role `canvas_user` this way. [TEST] Chapter 13 and chapter 18 cover this.

Key values of the test chain "UIBM UIB Scoped" are these. [TEST]

| Record | Field | Value |
|---|---|---|
| `sys_ux_page_registry` | `path` | `uibm-uib-scoped` |
| `sys_ux_page_registry` | `root_macroponent` | `c276387cc331101080d6d3658940ddd2` (Workspace App Shell) |
| `sys_ux_page_registry` | `parent_app` | `c86a62e2c7022010099a308dc7c26022` |
| `sys_ux_page_registry` | `admin_panel_table` / `admin_panel` | `sys_ux_app_config` / `96e1f47183f01310d6401665eeaad33f` |
| `sys_ux_app_config` | `landing_path` | `home` |
| `sys_ux_app_route` | `route_type` / `order` | `home` / 0 |
| `sys_ux_app_route` | `parent_macroponent` | `c276387cc331101080d6d3658940ddd2` |
| `sys_ux_screen` | `order` / `active` | 0 / true |
| `sys_ux_screen` | `parent_macroponent` | `c276387cc331101080d6d3658940ddd2` |
| `sys_ux_macroponent` | `category` / `extends` | `page` / `19be392623033300f4b4c50947bf65ba` |

The test found one side effect. Opening an existing experience in UI Builder can write page properties. [TEST] UI Builder wrote a `chrome_footer` row on the SOW experience, in the scope that the app picker had selected. [TEST] So a visit to the builder is not always read-only. [TEST]

Chapter 3 gives the full record dumps. Chapter 14 compares the scopes.

## 2.19 Notes on the run-time engine

These facts come from videos. They explain behaviour and do not change the record model.

- The framework is a single-page application. The app shell loads once, and the rest loads on demand. [VID V-wu7gaAzuc 6:43]
- A page load uses GraphQL calls. One speaker counted four for one load. [VID sOQzachwvCc 22:42]
- The first load of a workspace is slow. Caching makes later loads faster. [VID UIpIx6n_uyg 34:08]
- One user interaction makes many server transactions. In the classic user interface, one interaction made one transaction. [VID gvdBt-_rSbU 0:00]
- The shell macroponent has its own load event. The event splits the time before load from the time after load. [VID gvdBt-_rSbU 4:51]
- A change of state makes a component render again. [VID g5T_0XJZo2U 3:37]
- The framework has an event queue and a network queue. [VID gvdBt-_rSbU 4:51]
- The log records the sys_id of the variant as "Variant ID" for each interaction. [VID gvdBt-_rSbU 7:14]
- User Experience Analytics counts each route of a newer workspace as a page. [VID LZAadFOPJyI 10:35]
- Data flows in one direction. Components send actions up to one central store. The store changes the state, and properties flow down again. [VID Akpc0xarW6s 34:48]
- Handler scripts and binding scripts run in the browser. [VID V-wu7gaAzuc 88:08]
- The browser sends the body of a Create Record call in base64 form. [VID V-wu7gaAzuc 102:38]
- The check for other users on the same record is a long poll every 30 seconds. It runs outside rendering. [VID gvdBt-_rSbU 15:26]
- Shell elements in the browser include `sn-polaris-header` and `sn-canvas-router`. [VID LQ55UUudd24 9:09]
- A UI Builder page renders only in a UX Framework experience. It cannot be a Service Portal widget. [VID rK7JuNJrLEw 46:11]

One table lists the server addresses that the framework calls. The table is `sys_ux_libuxf_endpoint`, with the label "Embeddables Endpoint". [PDI] Its fields are `endpoint_name`, `http_method`, `path` and `type`. [PDI] dev435256 has 38 rows, all in Global. [PDI] The `type` field has two values: `rest` on 22 rows and `processor` on 16 rows. [PDI]

| `endpoint_name` | `http_method` | `path` | `type` |
|---|---|---|---|
| UXF graphql service | POST | `/api/now/graphql` | rest |
| UXF batch service | POST | `/api/now/v1/batch` | rest |
| DataBroker Rest Service | POST | `/api/now/uxf/databroker/exec` | rest |
| Macroponent REST Service | GET | `/api/now/uxframework/macroponents/shared` | rest |
| PageFragment REST Service | POST | `/api/now/uxframework/macroponent_drivers` | rest |
| UX Page Fragment Service | GET | `/uxpf/*` | rest |
| Applicability REST Service | GET | `/api/now/uxframework/applicabilities/*` | rest |
| Scripted conditions Rest Service | POST | `/api/now/uxframework/scripted_conditions` | rest |
| Scripted route conditions Rest Service | POST | `/api/now/uxframework/scripted_route_conditions` | rest |
| ClientScript REST Service | POST | `/api/now/uxframework/client_scripts/*` | rest |
| EventHandlers REST Service | GET | `/api/now/uxframework/event_handlers/*` | rest |
| Declarative Actions Rest Service | GET | `/api/now/uxframework/declarative_actions` | rest |
| UXPageTheme RESTService | GET | `/api/now/uxframework/theme/*` | rest |
| Embeddable Macroponent Provider | POST | `/api/now/uxframework/embeddable_macroponents` | rest |
| UxEmbeddables Processor | GET | `/uxembeddables.do` | processor |
| UX Asset Provider | GET | `/uxasset/externals/*` | processor |
| Ux Asset Bundle Provider Path | GET | `/uxab/*` | processor |
| UX Theme Asset Provider | GET | `/uxta/*` | processor |
| Asynchronous Message Bus (AMB) | GET and POST | `/amb` | processor |

All rows in this table are [PDI]. The table shows 19 of the 38 rows. The names match steps of this chapter. One row serves audiences, two rows serve scripted conditions and one row runs data brokers. Test UIBT-27 saw the transform data brokers of a page run through the longer path `/api/now/uxf/databroker/exec/macroponent`. The app shell called the plain `/exec` path for the page properties (section 15.4.10). [TEST] The table label says that the rows serve "embeddables". The notes do not show whether the framework uses the same list for a normal page load. [UNSURE] Chapter 16 covers the network calls of a page load.

**The first change of page can write a 500 in the console.** [TEST AD2027] After a fresh load of one page, the first press on a link to another page of the experience wrote `Data broker execution for click through failed` and `Request failed with status code 500`. The new page still loaded its data. The failing call is a POST to `/api/now/uxf/page/hydrate`. Its answer is `class com.glide.rest.domain.ServiceException cannot be cast to class com.glide.rest.domain.ServiceResult`. The same call by hand gave the same 500 for four stock experiences, with `excludeEarlyEval` true and false. So it is no proof of a fault in your page. It was seen two times, on one instance and one version. When the shell decides to make the call is not known. [UNSURE]

The `chrome_main` page property of SOW holds `{"maxCachedPageCount":5,"maxActivePageCount":3,"timeLeftWarning":15}`. [PDI] Test UIBT-137 found the meaning of the first number. `maxCachedPageCount` is the number of pages that are not shown and are kept alive in the DOM. The value reaches the prop `mainConfig` of the element `sn-canvas-main`. [TEST] The other two numbers were not tested. [UNSURE]

Chapter 16 covers performance and debugging.

## 2.20 Open questions

| Question | What the sources show |
|---|---|
| Does a `screen_condition` rank above `order`? | ANSWERED [TEST]: yes. A matching condition at order 100 beat an unconditioned screen at order 0. See 2.11.4. |
| What happens when two variants share one order? | One video says the result is undefined. Conference Notes has five Home variants at order 0. ANSWERED [TEST] by test UIBT-109: the lower `sys_ux_screen.sys_id` is shown, in 5 of 5 routes and for every user. See 2.11.4. |
| What is the URL prefix for a vendor scope that is not `x_` or `sn_`? | Not tested. [UNSURE] |
| Why do some ACL names carry a number that is not in the scope name? | The note writer reads it as the code of the creating instance. [UNSURE] |
| How does a route with an empty `parent_macroponent` and a set element id resolve? | ANSWERED [TEST] for `contextual_sidebar`: it does not resolve. Such a route shows nothing, and so does a route whose parent sys_id has no row (test UIBT-117, 2.10.2). `modalContainerViewport` is not tested. [UNSURE] |
| Does `sn-legacy-screen` use an iframe? | PARTLY ANSWERED [PDI] (UIBT-135): the component draws nothing; the app shell code makes `<iframe id="gsft_main">`. See 2.3.3. The place of the iframe in the DOM is not seen. [UNSURE] |
| Does a full path in `sys_ux_app_config.landing_path` work? | One Share project of 2023 stores `now/kanban-board-project/home`. ANSWERED [TEST] for UI Builder 30.1.12: no. The bare URL lands on "Page not found" (test UIBT-138, section 2.7). Whether it worked in 2023 is not known. [UNSURE] |
| In what order does the platform check the route ACL and load the frames? | PARTLY ANSWERED [TEST] by tests UIBT-106 and UIBT-112: the check does not stop the load. The shell and the page data call answer 200 with data for a refused user. The call that holds the decision was not found. See 2.2. [UNSURE] |
| Which shell does the platform use when a row has both `root_macroponent` and `page`? | Eight rows on dev435256 have both. ANSWERED [TEST]: `root_macroponent` wins (test UIBT-138, section 2.12). |
| How does the platform join two `sys_ux_screen_condition` rows of one screen? | "Playbook SNC" has two rows. See 2.14.6. PARTLY ANSWERED [TEST] by test UIBT-109: the shape is confirmed. On a top-level screen two rows, like one row, have no effect. Test UIBT-206: inside a viewport the rows are accepted, and one row or two rows had no effect when the nested page was opened by URL. The join is still not known. [UNSURE] |
| What do `sys_ux_app_config.default_route_type` and `sys_ux_app_config.prefetch_limits` do? | Both are empty on the Service Operations Workspace row. Both are stored and sent to the client, and showed no effect (test UIBT-138). [TEST] [UNSURE] |
| Which variant wins when two variants share one order and differ only by audience? | The Cafeteria Management app has two Home variants at order 0. ANSWERED [TEST] by test UIBT-109: the audience of the user decides first. A user in both audiences gets the lower `sys_ux_screen.sys_id`. See 2.11.4. |
| How does a relay event reach the shell when `sys_ux_screen.event_mappings` is empty? | All five Cafeteria screens have an empty field. See 2.17. ANSWERED by test UIBT-34: the relay is not needed. A mapping in `internal_event_mappings` to `sn_canvas_core.NAV_ITEM_SELECTED` reaches the shell with an empty field. [TEST] UIBT-34 |
| Which Portal app shell record does the Create experience dialog write today? | dev435256 has two records. See 2.8.2. [UNSURE] |
| Does an empty `read` row in `sys_ux_route_permission` mean every user or no user? | One GitLab export has such a row. See 2.10.2. ANSWERED [TEST] by tests UIBT-142 and UIBT-207: no user. On a normal page route the rows have no effect, empty or filled. On a route under "Dashboard viewport" the rows decide who can read or write the route record, and an empty `read` row closes it for everyone. See chapter 15, section 15.8.1. |
| Does a forced component deploy really delete pages in the same scope? | ANSWERED [TEST]: yes. A forced deploy with version 30.2.0 deleted a decoy `sys_ux_macroponent` row of category `page`, and later a live page variant. See 2.16.1 and Chapter 12. |
| Does the framework use `sys_ux_libuxf_endpoint` for a normal page load? | The label names "embeddables" only. See 2.19. [UNSURE] |

The import test on dev435256 answered the first question and gave two samples for the second (section 2.11.4). [TEST] Test UIBT-07 used an audience, but its two variants had different orders (section 2.11.4). Test UIBT-109 answered the variant question from the Cafeteria app, and it ran the cases with an inactive screen and with no default variant (section 2.11.4). [TEST]
