# Chapter 1. Names and history

## 1.1 Why this chapter exists

ServiceNow has renamed its user interface (UI) technology several times.
The old names did not go away.
They stay in table names, system properties, plugin identifiers, menu labels and URLs.
A person who reads records on an instance meets the old names every day.
A person who reads the documentation meets the new names.

This chapter lists every name and says what each name means.
It also says what ServiceNow calls each thing today, and where the old name still shows.

The instance used for checks is a Personal Developer Instance (PDI) named dev435256.
Its Store application versions are in the 30.x line. [PDI]
Until 2026-11-27 it had UI Builder (`sn_ui_builder`) 30.0.31. [PDI]
A Store update on that day brought UI Builder to 30.1.12 and the toolkit applications (`sn_uibtk*`) to 30.1.3. [PDI]
All UIBT write tests ran on 30.1.12. [TEST]
No single record on the PDI states the release family name. [UNSURE]

The write tests of this project added four experiences to the PDI on 2026-11-26. [PDI]
Their titles are "UIBM UIB Scoped", "UIBM UIB Global", "UIBM Scoped WS" and "UIBM GlobalApp WS". [PDI]
Record counts in this chapter include these four test experiences.
Where a count was different before the tests, the text gives both numbers.

### Evidence tags in this chapter

| Tag | Meaning |
|---|---|
| [PDI] | Seen in a record on the instance dev435256. |
| [DOC] | Stated in the official ServiceNow documentation. |
| [VID id m:ss] | Said in a video. The id is the YouTube video id. |
| [GH] | Seen in a GitHub or GitLab repository. |
| [SHARE] | Seen in an update set from ServiceNow Share. |
| [COMM] | Stated in a ServiceNow Community post. Chapter 0 defines this tag. Most of the posts that this chapter cites are by ServiceNow employees. |
| [NPM] | Seen inside a package that ServiceNow published on the npm registry. This chapter adds this tag. |
| [SDK] | Seen in the ServiceNow SDK (Fluent), version 4.14.3. |
| [UNSURE] | Not confirmed. |

The official documentation exists in one branch per release.
The branches used here are Zurich, Australia and Brazil.
Brazil is the newest branch in the notes for this book. [DOC]

## 1.2 The short answer

The table below gives one line per name.
Later sections give the detail and the evidence.

| Name | What it is | What ServiceNow calls it today |
|---|---|---|
| Now Experience | First name for the new UI technology. | Next Experience |
| Now Experience UI Framework | The JavaScript framework that draws components. | Next Experience UI Framework |
| Next Experience UI Framework | The same framework, with the new name. | Next Experience UI Framework |
| Seismic | Internal name of the same framework. | Still used inside ServiceNow and in some product labels. |
| Tectonic | Internal name of the tool that builds custom components. | Still in the tool package and in component bundles. |
| Now CLI | The first command line tool for custom components. Command `now-cli`. | The `ui-component` extension of ServiceNow CLI |
| ServiceNow CLI | The newer command line tool. Command `snc`. | ServiceNow CLI |
| UXF, UX Framework | The name of the same framework in records. "UXF" means "user experience framework". | Still used in plugin, property and table names. |
| Next Experience | The whole technology family: framework, components, UI Builder, workspaces, the new UI. | Next Experience |
| Next Experience UI | The main user interface that came with the San Diego release. | Next Experience UI |
| Polaris | (1) Code name of Next Experience UI. (2) Name of its first default theme. | Still in identifiers. Still the name of a theme. |
| Unified Navigation | The header and menus of Next Experience UI. | Unified Navigation |
| UI16 | The older main user interface. | Core UI |
| Core UI | The same older user interface, with the new name. | Core UI |
| Classic environment | Lists and forms that are not in a workspace. | Classic environment |
| Agent Workspace | The first workspace product. | A legacy product. Also "legacy workspace" or "classic Workspace". |
| Configurable Workspace | A workspace that you can edit in UI Builder. | Configurable Workspace |
| UI Builder | The tool that builds and edits pages. Short form: UIB. | UI Builder |
| Workspace Builder | A simpler tool that creates a workspace from App Engine Studio or ServiceNow Studio. | Workspace Builder |
| App Engine Studio | A guided tool for building applications. Short form: AES. | App Engine Studio |
| ServiceNow Studio | The newer single development tool for platform developers. | ServiceNow Studio |
| Studio | The older tabbed development tool. | Legacy Studio |
| Horizon Design System | The design system and its public website. | Horizon Design System |
| macroponent | The record that holds a page or a component as JSON. | macroponent |
| experience | A set of pages at one URL path. | experience (the table label says "UX Application") |
| app shell | The frame around the pages of an experience. | app shell |
| chrome | The same frame, in engineer language. | Not an official term. It stays in record values. |
| Lux, AIUX | A newer and separate framework with its own `sys_aix_*` tables. | Lux |

![Map of the old and new names](../diagrams/ch01-name-map.svg)

## 1.3 The framework and its four names

A framework is a base layer of code that other code builds on.
ServiceNow owns one JavaScript framework for its newer user interfaces.
That framework has four names in the sources.

### 1.3.1 Now Experience UI Framework

This is the first public name.
A ServiceNow developer blog says: "The Now Experience UI Framework was introduced in the Orlando release". [COMM]
The same post calls it "a ServiceNow JavaScript framework built on web components standards". [COMM]
A web component is a custom HTML tag that a browser can run without an extra library.

In the Orlando and Paris releases, customers could use the framework only for Agent Workspace. [COMM]
The blog says: "In the Orlando and Paris releases the UI Framework is limited to customizing Workspace." [COMM]
In Orlando, custom components went on landing pages, the ribbon and related lists of Agent Workspace. [VID 57kbG-dRxJ4 64:39]

A 2020 ServiceNow presentation named three parts of "Now Experience". [VID CdFnaYehZPQ 8:47]

| Part | What it does |
|---|---|
| Now CLI | Creates a component project, runs a local server, deploys to the instance. |
| Now Experience UI Framework | Gives the building blocks for components. |
| Now Experience UI Builder | Lets you drag components on a page. At that time it edited landing pages only. |

CLI means command line interface.
The example repository on GitHub uses the old name in its title: "Component built using Now Experience UI Framework". [GH]
That repository installs the tool with `npm install --global @servicenow/cli`. [GH]
It uses the file `now-cli.json` and the command `now-cli login`. [GH]
A 2026 video uses a later command form: `snc ui-component`. [VID ih39JwwYzdM 0:49]
Section 1.3.6 explains how the two command forms relate.
Chapter 12 covers both command line tools in detail.

A community repository on GitLab keeps a component exercise from 2020. [GH]
Its components depend on `@servicenow/ui-core` at the version tag `orlando`. [GH]
They also depend on `@servicenow/cli-component-archetype` 17.0.3. [GH]
So the first public packages took their version tags from the release family.

One video gives an earlier start date.
The speaker says ServiceNow introduced the framework in 2017 to power Agent Workspace. [VID 4DcI7rAA3ls 0:05] [UNSURE]
No other source confirms the year 2017.

ServiceNow speakers give reasons for the new framework.
Service Portal uses AngularJS, and AngularJS reached its end. [VID qVzkxmm22x0 21:45]
With its own framework, ServiceNow "owns the tech stack". [VID 57kbG-dRxJ4 61:23]
ServiceNow can change the rendering layer under the framework without breaking customer components. [VID 57kbG-dRxJ4 61:23]
The default renderer is snabbdom, an open-source virtual DOM library. [VID qVzkxmm22x0 14:23]
The example repository depends on `@servicenow/ui-core` and `@servicenow/ui-renderer-snabbdom`. [GH]
Speakers say the framework is "React-like but not React". [VID LoPLYSLVquM 6:33]

### 1.3.2 Next Experience UI Framework

This is the name today.
A community glossary by a ServiceNow employee says: "Next Experience UI Framework: Formally known as Now Experience UI Framework". [COMM]
A second post says "the Next Experience UI Framework (previously called Now Experience UI Framework)". [COMM]
A ServiceNow speaker says both names mean the same thing. [VID svsT5rco43Q 6:30]

No official announcement of the rename is in the sources. [UNSURE]
The earliest post with the new name is dated 2022-02-01. [COMM]
That date is close to the San Diego release.
A forum thread from February 2022 shows that users did not agree on the meaning of the names. [COMM]
One answer in that thread says: "Next Experience is the new name for Now Experience." [COMM]
Other people in the thread said the two names were different things. [COMM]

The official documentation is not fully updated.
The UI Builder glossary still says "Now Experience UI Framework components". [DOC]
The UI Builder overview page on the same site says "Next Experience Components". [DOC]

### 1.3.3 Seismic

Seismic is the internal name of the framework.
A ServiceNow employee writes that the framework is "internally referred to as 'seismic.'" [COMM]
Several ServiceNow speakers say the same thing. [VID QjHOqdHRybk 3:22] [VID nJF6zyjL0M0 6:05]

Engineers use the word in several ways.

| Phrase | Meaning | Evidence |
|---|---|---|
| "Seismic component" | A component that the framework builds at run time from a macroponent record. | [VID QZaDPqlX6mw 30:55] |
| "Seismic lists and forms", "Seismic experiences" | Workspace lists and forms, as opposed to Core UI lists and forms. | [VID t24x-oH_-j0 23:49] |
| "Seismic pages" | Pages built on the framework. | [VID OJsgx_6z1oU 27:10] |
| "the Seismic framework" | The framework itself. | [VID _-SpcwCjVpU 35:25] |

The word also shows in the product.

| Where | Exact text | Evidence |
|---|---|---|
| User menu > Preferences > Debugging | "Seismic Developer Tool" in the documentation. On dev435256 the label reads "Next Experience Developer Tools". [PDI] | [DOC] [PDI] |
| `sys_properties.name` | `glide.ui.next_experience.seismic_developer_tool_user_pref_enabled` (value `true`) | [PDI] [DOC] |
| `sys_properties.name` | `glide.ui.next_experience.seismic_developer_tool_chrome_webstore_url` | [PDI] |
| Package name of `next_experience.dashboard.tab.timeout` | "Glide PAR Seismic Dashboards" | [PDI] |
| `sys_properties.name` | `sn_flow_diagram.render_within_seismic_enabled` (value `true`) | [PDI] |
| `sys_properties.name` | `com.glide.embedded_help.seismic_content_version`. Its description starts "Stores the current version of Seismic help content on the instance." | [PDI] |
| Name of a generator inside the command line tool package | `generator-seismic-component` | [NPM] |
| Variable in the project template of `@servicenow/generator-ui` 24.0.1 | `seismicVersion` (the version of `@servicenow/ui-core` for a new project) | [NPM] |
| Keyword in the internal project template of `@servicenow/cli` 30.2.0 | "Seismic Component" | [NPM] |
| Documentation file name (Field Service) | `enable-or-disable-seismic-appointment-booking-calendar.md` | [DOC] |

The documentation describes the preference in these words: "The Seismic Dev Tools (SDT) Chrome Extension is a tool that helps Seismic developers effectively identify, diagnose, and resolve defects and performance issues." [DOC]
An admin removes the preference with `glide.ui.next_experience.seismic_developer_tool_user_pref_enabled` = `false`. [DOC]

The command line tool shows the rename in its own code.
The internal project template has the keyword "Seismic Component". [NPM]
For a customer project, the tool changes that keyword to "Next Experience UI Component". [NPM]
So ServiceNow maps the internal name to the public name in one line of code. [NPM]

The property `glide.ui.next_experience.seismic_developer_tool_chrome_webstore_url` holds a Chrome Web Store URL.
The URL path contains `next-experience-developer`. [PDI]
So the property for the "Seismic Developer Tool" setting links to an extension with "Next Experience Developer" in its address. [PDI]
On dev435256 the Debugging panel shows "Next Experience Developer Tools", "Script Debugger" and "Automated Test Framework Page Inspector". [PDI]
The label "Seismic Developer Tool" does not appear in that panel. [PDI]
The release notes use the names "Next Experience Developer Tools" and "Next Experience Developer (NED) Tools". [DOC]
A ServiceNow speaker says the extension was first listed as "DEX Developer Tools". [VID LQ55UUudd24 4:10] [UNSURE]
The same speaker says ServiceNow was renaming it to "Next Experience Developer Tools". [VID LQ55UUudd24 4:10]
ServiceNow speakers shorten that name to "NED tools". [VID m0IgJA-F8ew 11:02] [VID sOQzachwvCc 21:08]

![The Debugging panel in Preferences on dev435256. It shows "Script Debugger", "Next Experience Developer Tools" and "Automated Test Framework Page Inspector".](../images/req-ch01-01.jpg)

One speaker says a search for "seismic email client" finds a property for the classic email client. [VID _-SpcwCjVpU 30:34]
The speaker does not give the exact property name. [UNSURE]

### 1.3.4 UXF and UX Framework

UXF is the name of the framework in records.
A ServiceNow speaker says: "UXF stands for user experience framework." [VID PwZLd2phUZQ 9:31]
He adds that UXF is "also known as the Now Experience Framework". [VID dWV5Exji6QU 3:53]
A ServiceNow slide lists the names as equal: Next Experience UI Framework, Seismic, Now Experience UI Framework and UXF. [VID LoPLYSLVquM 6:33]
The official documentation uses "UXF" but does not spell it out. [DOC]
An example from the release notes is "Declarative Actions using UXF Client Actions". [DOC]

"UX Framework" is the plugin package name on the instance.
Many records in this book have `sys_package` = "UX Framework". [PDI]

| Where you see UXF or UX Framework | Example | Evidence |
|---|---|---|
| Package name | "UX Framework" (owner of `sys_ux_page_registry`, `sys_ux_page_property`, `sys_ux_lib_asset`) | [PDI] |
| Property prefix `glide.uxf.` | `glide.uxf.nxui_engine_version`, `glide.uxf.framebuster_enabled_paths`, `glide.uxf.lib.priority_rendering_enabled` | [PDI] |
| Property prefix `glide.ux.` | `glide.ux.user_criteria_enabled`, `glide.ux.autoreflow.disable` | [PDI] |
| Property prefix `glide.uxr.` | `glide.uxr.prefetch.limit.default` | [PDI] |
| Table prefix `sys_ux_` | `sys_ux_macroponent`, `sys_ux_page_registry`, `sys_ux_app_route` | [PDI] |
| Role names | `uxframework_designer`, `uxframework_user` | [PDI] |
| Store application | `sn_uxf_assets`, name "@devsnc/library-uxf", plugin "library-uxf (UXF Assets)" | [PDI] |
| Store application | `sn_uxf_page`, name "@servicenow/now-uxf-page" | [PDI] |
| Product terms | "UXF Client Action", "UXF Demo" plugin | [DOC] [VID IWpuwOT2IMk 3:10] |

The description of `glide.uxf.nxui_engine_version` adds one more short form.
It says: "Now Experience User Interface (NXUI) engine version". [PDI]
The value on the PDI is `18`. [PDI]

One more old tool name stays in a property.
The description of `glide.uxbuilder.tracking.enabled` says "Ux Builder based apps (agent workspace)". [PDI]
"UXR" also shows in names such as "UXR Base Experience Shell". [PDI]
No source spells out "UXR". [UNSURE]

### 1.3.5 Tectonic

Tectonic is a fifth word that shows in compiled component code.
The notes on the npm package `@servicenow/cli` read Tectonic as the internal name of the build tool. [NPM]
That package is the command line tool that builds and deploys custom components.
The evidence in the package is:

| Where in `@servicenow/cli` | Exact text | Evidence |
|---|---|---|
| Package author (version 30.2.0) | "Tectonic Team" | [NPM] |
| Command aliases (versions 23.0.0 and 24.0.1) | `t` and `tectonic` | [NPM] |
| Environment variables | names that start with `TECTONIC_` | [NPM] |
| Records that the tool writes | `sys_created_by` = `tectonic` in the payload of 24.0.1. A test deploy with 30.2.0 left `admin`, the login user, on the instance. | [NPM] [TEST] |
| Internal template file | `@tectonic/cli`, script `tectonic develop` | [NPM] |
| Usage metrics code (version 30.2.0) | The tool reports its own name as `snc ui-component` when it runs as Now CLI. In the other case it reports `tectonic`. | [NPM] |
| Rule for the sys_id of each record (version 24.0.1) | `md5("tectonic-mvp:" + parts)` | [NPM] |

No ServiceNow document or speaker states this meaning in words. [UNSURE]

Component bundles in Share update sets start with `var __TECTONIC__<name>=function(e){...`. [SHARE]
The field `sys_ux_lib_asset.content_meta` can hold `"tectonicVersion":"27.4.1"`. [SHARE]
A community GitHub repository shows `"tectonicVersion":"26.4.0"`. [GH]
One image record has `category = tectonic`. [SHARE]
The word once showed in a run-time error when a custom component did not load. [VID 6MbgVMrB8vo 34:57]
A 2020 community article mentions "the react library ServiceNow already provided through Tectonic". [COMM]
So Tectonic names the build tool, and the word stays in the bundles that the tool makes. [NPM] [SHARE]
The tool computes each sys_id from a text that starts with `tectonic-mvp:`. [NPM]
So the same component tag gets the same sys_id on every instance. [NPM]
Chapter 12 describes the bundle format and the sys_id rule.

### 1.3.6 Now CLI, ServiceNow CLI and the ui-component extension

Three names exist for the command line tool that builds custom components.
They name two programs.

| Name | Command | What it is | Evidence |
|---|---|---|---|
| Now CLI | `now-cli` | The npm package `@servicenow/cli`. It creates, builds and deploys a component project. | [NPM] [GH] |
| ServiceNow CLI | `snc` | A separate program from the ServiceNow Store. It holds connection profiles and runs extensions. | [GH] [DOC] |
| UI Component CLI extension | `snc ui-component` | The same `@servicenow/cli` package, installed and started by `snc` as an extension with the name `ui-component`. | [NPM] [DOC] |

`snc ui-component` is not a second tool.
It is the Now CLI code, started by `snc`. [NPM]
The evidence is in the package itself.

- The package `@servicenow/cli` 24.0.1 provides the command `now-cli`. Its README calls the package the "UI-component CLI extension". [NPM]
- A community comment reports that `snc extension add --name ui-component` failed with "request to https://registry.npmjs.org/@servicenow%2fcli failed." [COMM] So the extension comes from the npm registry.
- The version number of the extension is the version number of the npm package. Forum users name "ui-component v26.5.0" and "ui-component v27.4.1". Both are published versions of `@servicenow/cli`. [COMM] [NPM]
- The release notes use the name "UI Component CLI extension". [DOC]

Later the direction turned around.
Version 30.2.0 of `@servicenow/cli` expects `snc`. [NPM]
Its `login` command only prints this message: "The login command is deprecated. Use profiles (recommended)". [NPM]
A profile is a saved connection to one instance in `snc`. [DOC]
If the tool cannot find `snc`, it prints "SNC is not found, please install SNC from store." [NPM]
So `now-cli login` is an old command form, and `snc ui-component` with a profile is the form today. [NPM]

The package is still alive under its first name.
The newest version on the npm registry is 30.2.0, from October 2026. [NPM]
The package has one version tag for each release family from Orlando to Vancouver. [NPM]

| Tag | Version | Tag | Version |
|---|---|---|---|
| `orlando` | 17.0.3 | `sandiego` | 21.0.7 |
| `paris` | 18.0.0 | `tokyo` | 22.0.0 |
| `quebec` | 19.0.0 | `utah` | 23.0.0 |
| `rome` | 20.0.0 | `vancouver` | 24.0.1 |

From version 26, the notes found only the tag `latest`. [NPM]
Up to version 24, each major version number matches one release family. [NPM]
The UI Builder Store versions follow a similar pattern (section 1.7.3).

The old name stays in three places inside the tool.
The file `now-cli.json` still holds the project settings in version 30.2.0. [NPM]
The command `generate-update-set` writes its file to a folder named `.now-cli`. [NPM]
Versions up to 24.0.1 keep the password in the operating system keychain under the service name "Now CLI". [NPM]

ServiceNow publishes no source code for `snc`.
The GitHub repository `ServiceNow/servicenow-cli` holds only a README file and the download files. [GH]
Its first release, v1.1.0, has the date 2022-01-19. Its newest release, v1.1.3, has the date 2025-11-20. [GH]
The notes did not open the `snc` program, so the exact hand-over from `snc` to the Node.js code is not confirmed. [UNSURE]

One more tool has a similar name.
The ServiceNow SDK is the npm package `@servicenow/sdk` with the command `now-sdk`. [NPM]
Its language for application files has the name Fluent. [SDK]
It is a different tool from Now CLI. It does not build components for the framework. [NPM]
Chapter 13 covers the ServiceNow SDK.

## 1.4 Next Experience, Next Experience UI and Polaris

### 1.4.1 Next Experience: the family name

"Next Experience" is the name of the whole family.
A ServiceNow speaker calls it an umbrella term. [VID svsT5rco43Q 6:30]
It covers the framework, the components, UI Builder and the Next Experience UI. [VID svsT5rco43Q 6:30]
A later talk lists Unified Navigation, the theming engine, configurable workspaces, UI Builder and the component tools. [VID UdicyG8LdyY 5:40]
The release notes use "Next Experience" as a product name. [DOC]

A ServiceNow speaker names three parts of Next Experience. [VID PkMGTBdAsSo 5:41]

| Part | Since |
|---|---|
| The UI framework, with UI Builder | New York, as the speaker says |
| The modern visual design | San Diego |
| One app shell for the whole UI | San Diego |

### 1.4.2 Next Experience UI: the main user interface

"Next Experience UI" is one product inside the family.
A community glossary defines it this way: [COMM]

> "The specific user interface launched in the San Diego release that utilizes Landing Pages and Unified Navigation."

A second community article gives a shorter definition.
It calls Next Experience UI "the new app shell that allows users to work out of both configurable workspaces and the Classic Environment". [COMM]
The official documentation says: "Next Experience unifies the apps in your instance." [DOC]

Before San Diego, a configurable workspace opened in its own browser tab. [COMM]
From San Diego, workspaces and classic lists and forms open in one browser tab. [VID GfCCcR7gVoI 1:55]

![Next Experience UI at run time. The dark header is Unified Navigation. The page under it is a configurable workspace.](../images/09-runtime-sow-home.jpg)

### 1.4.3 Polaris, meaning 1: the code name

Polaris was the name of Next Experience UI before the release.
A ServiceNow speaker says: external name Next Experience UI, internal code name Polaris. [VID QjHOqdHRybk 27:46]
Another ServiceNow speaker says Polaris was the internal code name before the San Diego release. [VID 5fvAfQ3E8dg 41:15]
A community glossary calls Polaris "the previous name for Next Experience UI." [COMM]
The official documentation does not use the words "code name". [DOC]

The name was public before the release.
A ServiceNow webinar in October 2021 named "Polaris" as the coming new user experience. [VID MLkK8OM-DIA 27:26]
Many people outside ServiceNow still say "Polaris" for the Next Experience UI. [VID bkxFMvectoU 1:01]

### 1.4.4 Polaris, meaning 2: the theme

Polaris is also a theme.
A theme is a set of colours, shapes and fonts for the UI.
A community article says: "Next Experience ships with the Polaris theme as the default." [COMM]
The documentation calls it "the default Polaris theme, which is read-only". [DOC]
It adds: "Polaris and Coral are fixed, base themes and cannot be copied or edited." [DOC]
The Polaris theme is purple. Core UI is green. [VID UIpIx6n_uyg 3:14]
The Polaris theme has a light variant and a dark variant. [VID enjB3abGMjs 15:30]
A speaker says the theme record arrived in San Diego. [VID sWBpJKOoWrs 42:54]

The PDI holds three records with the name Polaris in three theme tables.

| Table | Record | What it is | Evidence |
|---|---|---|---|
| `sys_ux_theme` | `name` = `Polaris`, sys_id `31bf91ae07203010e03948f78ad30095`, scope `sn_themes` | The Next Experience theme. | [PDI] [SHARE] |
| `sys_ui_theme` | `name` = `Polaris`, `device` = `doctype`, `base_theme` = `Polaris Base` | A classic theme row. Its `css` field holds only the comment `# Just a placeholder - Place all color variables in Polaris Base`. | [PDI] |
| `sys_ui_base_theme` | `name` = `Polaris Base` | Classic colour variables that point at the Next Experience theme hooks. | [PDI] |

Coral is the newer default theme.
The documentation says: "New customers launching on Zurich will have the Next Experience Coral theme enabled by default". [DOC]
Upgraded customers keep "the Next Experience Polaris theme or a theme created in Theme Builder". [DOC]
A video also says the Coral theme is new in Zurich. [VID Dcwiwnf_Gc4 0:10]
The notes did not check older release notes for Coral, so the first release is not certain. [UNSURE]
On the PDI, the table `m2m_app_theme` (label "UX Parent App Theme") links two themes to the Unified Navigation app shell. [PDI]
Coral has `m2m_app_theme.order` 0 and Polaris has `m2m_app_theme.order` 1. [PDI]
The field `sys_ux_app.theme` of the Unified Navigation app shell still shows Polaris. [PDI]
A third theme named Sand exists on the PDI in Global scope. [PDI]
A 2026 video calls Sand "the new AI UX style theme". [VID ih39JwwYzdM 4:49]

### 1.4.5 Polaris, meaning 3: a word in identifiers

The code name is part of many technical names.
ServiceNow did not rename these identifiers.
The labels next to them often say "Unified Navigation" or "Next Experience".

System properties (`sys_properties.name`) on the PDI:

| Property | Value on the PDI | Description on the record |
|---|---|---|
| `glide.ui.polaris.experience` | `true` | "Enables Unified Navigation experience on platform" [PDI] |
| `glide.ui.polaris.menus` | `true` | "Toggle the Unified Navigation menus in the header." [PDI] |
| `glide.ui.polaris.global_search` | `true` | "Toggle the Unified Navigation search functionality in the header." [PDI] |
| `glide.ui.polaris.dark_themes_enabled` | `true` | "Show dark theme variants in the Unified Navigation theme preferences." [PDI] |
| `glide.ui.polaris.history.recording` | `ALL` | How the shell records history for experiences. [PDI] |
| `glide.ui.polaris.history.url.param_blocklist` | `[]` | URL parameters that the history check ignores. [PDI] |
| `glide.ui.polaris.nav_filter_accuracy_score` | `75` | How strict the menu filter is. [PDI] |
| `glide.ui.polaris.login.show_illustrations` | `true` | Pictures on the login page. [PDI] |
| `glide.ui.polaris.list_style.enable_highlighted_value_style` | `true` | Highlighted value style on list cells. [PDI] |
| `glide.ui.polaris.style.hide_empty_list_image` | `false` | "Hides the image on an empty list in Classic Environment." [PDI] |
| `glide.ui.polaris.style.list_sticky_group_header` | `true` | Sticky group headers in lists. [PDI] |
| `glide.ui.polaris.style.list_v3` | `true` | "This uses the new Polaris stylesheet for List v3." [PDI] |
| `glide.ui.polaris.ais_ready` | `false` | AI Search switch "for Polaris experiences". [PDI] |
| `glide.ui.polaris.core.notification_preference.enabled` | `false` | Newer notification preferences UI. [PDI] |
| `glide.polaris.utility_menu.config.enabled` | `true` | Use the table `sys_polaris_utility_menu_config` for the utility menu. [PDI] |
| `glide.polaris.disabled.menus` | four sys_ids | No description. [PDI] |
| `glide.polaris.follow.table_denylist` | `vtb_board` | No description. [PDI] |
| `glide.sp.polaris.theme.portal_id` | one sys_id | "Service Portal Polaris Light Theme sys_id" [PDI] |
| `glide.sp.polaris.theme.allowed.portals` | four sys_ids | Portals that can use the Polaris Light theme. [PDI] |

![The `sys_properties` list with the filter `nameSTARTSWITHglide.ui.polaris`. It has 14 rows. Four descriptions show "Unified Navigation".](../images/req-ch01-03.jpg)

The documentation names the first property as the main switch.
It says: "Set the value of the **glide.ui.polaris.experience** property to **false** to disable Next Experience." [DOC]

Newer properties use the prefix `glide.ui.next_experience.` or `glide.next_experience.`.

| Property | Evidence |
|---|---|
| `glide.ui.next_experience.opt_out` (create it with value `true` before an upgrade) | [DOC] |
| `glide.ui.next_experience.workspace_sorting` | [DOC] |
| `glide.ui.next_experience.navigate_without_reload_supported` | [PDI] |
| `glide.ui.next_experience.disable_batch_api_list` | [PDI] |
| `glide.next_experience.user_selected_landing_page_enabled` | [PDI] |
| `next_experience.dashboard.tab.timeout` | [PDI] |

So both prefixes are in use at the same time. [PDI]

User preferences (`sys_user_preference.name`):

| Preference | What it holds | Evidence |
|---|---|---|
| `glide.ui.polaris.use` | `true` or `false` for one user, or a system default. The default row says "Enable the polaris experience for all users by default". | [PDI] [SHARE] |
| `glide.ui.polaris.landing_page_header_collapsed` | `false` as the system default. | [PDI] |
| `glide.ui.polaris.theme.variant` | The sys_id of the `sys_ux_style` record that the user chose. | [SHARE] |

A Share update set also ships the property `glide.ui.polaris.theme.custom`. [SHARE]
Its description is "Override the default UI theme". [SHARE]
Its value is the sys_id of a custom `sys_ux_theme` record. [SHARE]
The PDI has no row with that name. [PDI]
The PDI has no `glide.ui.polaris.theme.variant` row either. [PDI]
A video names one more property, `glide.ui.polaris.on_off_user_pref_enabled`. [VID zQUWYJa0NIk 0:50]
The PDI has no property with that name. [PDI]
The field hints on `sys_ux_app` explain the pattern.
The hint on `sys_ux_app.user_preference_namespace` says to use the value as a prefix, "for example [namespace].theme.variant". [PDI]
The Unified Navigation app shell has the namespace `glide.ui.polaris`. [PDI]

Tables, scopes, plugins and components:

| Kind | Identifier | Label or name next to it | Evidence |
|---|---|---|---|
| Table | `sys_polaris_menu_config` | "Unified Navigation Menu" | [PDI] |
| Table | `sys_polaris_configurable_menu_item` | "Unified Navigation Configurable Menu Item" | [PDI] |
| Table | `sys_polaris_utility_menu_config` | "Utility Menu Configuration" | [PDI] |
| Table | `polaris_app_shell_app_counts` | "App Status Counts" | [PDI] |
| Table | `sys_page_theme` | "Page theme support" (classic pages and plugins that take the new styling) | [PDI] [DOC] |
| Application scope | `polaris_app_shell` | Store application "Polaris app shell" | [PDI] |
| Plugin | `com.polaris_app_shell` | "Unified navigation app shell scoped application" | [PDI] |
| Plugin | `com.glide.polaris.admin.configuration` | "Unified Navigation Admin Configuration" | [PDI] |
| Plugin | `com.glide.polaris.admin.ui_overview` | "Unified Navigation UI overview help screens" | [PDI] |
| Package | "Polaris Menu Provider" | Owner of the menu tables | [PDI] |
| Application scope | `sn_sppolaris_theme` | Store application "Portal Next Experience Theme" | [PDI] |
| Component | `sn-polaris-layout` | The header layout inside the shell | [PDI] |
| Data resources in the shell | `polaris_user_settings_access_query`, `polaris_page_properties_query`, `polaris_app_shell_menu_headers` | Read by the shell macroponent | [PDI] |
| Choice value | `sys_ui_navigator_history.ui_type` = `polaris` | Marks a history row for an experience page | [PDI] |
| Choice value | `sys_ui_bookmark.ui_type` = `polaris` (label "Polaris") | Marks a favourite for the new UI | [PDI] |
| Asset name | `@devsnc/unav-utils/29.0.1-polaris.19/index` | A library version string | [PDI] |

Scripting names:

| Name | What the documentation says | Evidence |
|---|---|---|
| `sn_ui.PolarisUI` | "The PolarisUI API provides methods for enabling Next Experience on direct UI pages" | [DOC] |
| `canUsePolarisCSS()`, `isEnabled()` | Methods of that API. | [DOC] |
| `sysparm_use_polaris` | URL parameter named with that API. | [DOC] |
| `NOW.isUsingPolaris` | "Returns true if Next Experience is applied to the current page" | [DOC] |
| `NOW.isPolarisWrapper` | "Returns true if the page is running in the Next Experience Unified Navigation" | [DOC] |

Share update sets by the community use the same word.
One update set queues an event named `mention.polaris.notification`. [SHARE]
Its notification record has the name "Mentioned in Polaris". [SHARE]
Another names a custom action "Toggle Polaris User ...". [SHARE]

### 1.4.6 Unified Navigation

Unified Navigation is the header of Next Experience UI.
The documentation lists its parts: **All menus**, **Contextual app pill**, **Global Search**, **Notifications**, **Help** and **User menu**. [DOC]
In UI16, the All, Favorites and History lists were in the left navigator. [VID jL5DJecagyQ 4:50]
In Next Experience UI they are menus in the top header. [VID jL5DJecagyQ 4:50]
Users can pin a menu to the side. [VID W93-ZsbNcPk 4:54]

On the instance, Unified Navigation is itself an experience.

| Record | Value | Evidence |
|---|---|---|
| `sys_ux_page_registry.title` | `Unified Navigation App` | [PDI] |
| `sys_ux_page_registry.path` | `nav/ui` (so the URL starts with `/now/nav/ui`) | [PDI] |
| `sys_ux_page_registry.sys_scope` | `polaris_app_shell` | [PDI] |
| `sys_ux_page_registry.root_macroponent` | "UXR Base Experience Shell" | [PDI] |
| `sys_ux_page_registry.parent_app` | "Unified Navigation app shell" (a `sys_ux_app` record; the table label is "UX Parent Application") | [PDI] |
| `sys_ux_app.shell_root` | macroponent "Unified Navigation App Shell", `sys_ux_macroponent.category` = `chrome` | [PDI] |
| `sys_ux_app.user_preference_namespace` | `glide.ui.polaris` | [PDI] |

The same name shows in Theme Builder and in User Experience Analytics as "Unified Navigation App". [VID BXSbZBA_5yo 17:30] [VID LZAadFOPJyI 15:06]
The PDI has 154 experiences, and 85 of them have this parent app. [PDI]
Before the write tests the numbers were 150 and 81. [PDI]
Those experiences open inside the Unified Navigation header. [PDI]

The header menus are rows in `sys_polaris_menu_config`. [PDI]
The PDI has five rows: All, Favorites, History, Workspaces and Admin. [PDI]
The role `next_experience_admin` can read and create these rows. [PDI]
Its description is "Admin role for everything related to Next Experience". [PDI]

Classic pages open inside the shell through one route.
The route has `sys_ux_app_route.route_type` = `classic`. [PDI]
The documentation gives the URL form `"/now/nav/ui/classic/params/target/" + encodeURIComponent(currentPath)`. [DOC]
The component that shows the classic page has the name `sn-legacy-screen`. [PDI]
Chapter 11 describes the shell record by record.

Later names in the same area:

| Name | What it is | Evidence |
|---|---|---|
| "Next Experience All Menu Editing" | A Store application, scope `sn_ne_menu_editor`. Speakers also call the feature "Build Anywhere". | [PDI] [VID OJsgx_6z1oU 3:11] |
| "Next Experience modules" and "classic modules" | Two kinds of navigator module in the Australia time frame. | [VID t24x-oH_-j0 27:03] |
| `sys_app_module.karuna_route` | A field whose hint speaks of a "Karuna replacement experience". No source explains Karuna. | [PDI] [UNSURE] |

## 1.5 UI16, Core UI and the classic environment

### 1.5.1 UI16 and Core UI

UI16 is the main user interface that came before Next Experience UI.
ServiceNow now calls it Core UI.
The documentation says the classic environment without Next Experience "is referred to as Core UI (formerly known as UI16)". [DOC]
It also says: "The Core UI predates the Next Experience UI." [DOC]
A ServiceNow speaker says ServiceNow renamed UI16 to separate it from Next Experience UI and workspaces. [VID 5fvAfQ3E8dg 6:37]
Other words for the same thing are "platform UI" and "classic UI". [VID 5fvAfQ3E8dg 6:37]

Core UI pages use Apache Jelly, an XML template language. [VID QjHOqdHRybk 8:24]
Core UI loads a new page for each click, and Next Experience is a single-page application. [VID gvdBt-_rSbU 0:00]

The sources do not state when the documentation changed from "UI16" to "Core UI". [UNSURE]
The sources do not give an official first release for UI16. [UNSURE]
One speaker recalls that UI16 arrived with the Geneva release in 2015. [VID LIOyt2rbQHo 2:00] [UNSURE]

The old name stays in these places:

| Where | Old name | Evidence |
|---|---|---|
| Plugin id | `com.glide.ui.ui16` (the "Core UI plugin"). On the PDI the plugin name is still "UI16". | [DOC] [PDI] |
| Documentation file names | `c_UI16`, `t_ActivateUI16` (page titles "Core UI", "Activate Core UI") | [DOC] |
| User preference | `glide.css.theme.ui16` (system default `system`) | [PDI] |
| Package name on `sys_ui_theme` rows | "UI16" (13 of 22 rows) | [PDI] |
| Theme style name | "UI16 Dashboard Visualization Compatibility" (two `sys_ux_style` rows in scope `sn_themes`; the Coral and Polaris themes use one each) | [PDI] |
| Speech | Many speakers still say "UI16". | [VID 096isardYLw 41:04] |

### 1.5.2 Concourse and older UI numbers

"Concourse" is a word inside UI16 records.
The choice field `sys_ui_theme.device` has the values `browser`, `doctype` and `concourse`. [PDI]
The 13 UI16 theme rows have `device` = `concourse`. [PDI]
The system user preference `use.concourse` is `true`. [PDI]
The header utility item `concourse-pickers` has the label "Concourse Pickers". [PDI]
Two properties start with `glide.ui.concourse.`. [PDI]
No source defines the word. [UNSURE]

Older numbers exist too.
A ServiceNow speaker lists UI11, then UI15, then UI16. [VID DRFW2SRc2c8 1:50]
A trainer lists UI13, UI14, UI15 and UI16, then Polaris. [VID AFYdrWNdE30 0:03]
The PDI has a plugin named "CSS Theme support - UI 14". [PDI]
The favourites table `sys_ui_bookmark` belongs to a package named "UI11 - Navpage layout with multiple panes (DEPRECATED)". [PDI]

From the Australia release, UI11 and UI15 are officially deprecated. [DOC] ([Deprecation information for all Australia features and products](https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-deprecated-info.html))
The page calls them the legacy user interfaces "commonly referred to as UI11 and UI15". [DOC]
They get no enhancements and no fixes, and ServiceNow no longer supports them. [DOC]
Some features can still show through a legacy rendering path. The page gives printer-friendly views as an example. [DOC]
The page tells the reader to use Next Experience. It does not name UI16 or Core UI as deprecated. [DOC]
We read this page in a browser on 2026-11-28.

### 1.5.3 Classic environment

"Classic environment" is not a product.
It is the documentation term for lists and forms outside a workspace.
The documentation defines it as "working in lists of records and on record forms directly, not in the Configurable Workspace interface". [DOC]
You can use the classic environment with Next Experience on or off. [DOC]
With Next Experience on, classic lists and forms get the new styling. [VID nJF6zyjL0M0 7:20]

![The incident INC0000002 as a classic form inside the Next Experience frame.](../images/req-ch01-04.jpg)

The documentation asks developers to tell four names apart: [DOC]

| Name | Meaning |
|---|---|
| Next Experience UI | The newer main UI with Unified Navigation. |
| Workspace UI | Configurable workspaces. |
| Classic Environment | Lists and forms outside a workspace. |
| Core UI | The older main UI, when Next Experience is off. |

One documentation page still says "Core UI is the default user interface for new instances." [DOC]
Another page says new customers get Next Experience by default. [DOC]
The two pages disagree. The first sentence may be older text. [UNSURE]

### 1.5.4 The future of Core UI

A community article from 2022 says: "There is no plan to deprecate Core UI." [COMM]
ServiceNow speakers repeat that no end date exists for Core UI. [VID GfCCcR7gVoI 16:50] [VID rYC-uvFaa_8 16:41]
They also say Core UI gets fewer new features. [VID GfCCcR7gVoI 16:50]
A ServiceNow employee wrote the same in April 2026. The post sums up a session with the product manager for UI Builder. [COMM] ([Platform Academy: UI Builder Ask the Experts](https://www.servicenow.com/community/servicenow-ai-platform-blog/platform-academy-ui-builder-ask-the-experts-your-top-questions/ba-p/3518577))
The answer to the question about a Core UI deprecation is "Not anytime soon". [COMM]
The post adds that new features go first to workspaces, AI features most of all. [COMM]
It tells users of the older Agent Workspace to move to a configurable workspace. It gives no date. [COMM]

## 1.6 Agent Workspace and Configurable Workspace

### 1.6.1 Agent Workspace

Agent Workspace is the first workspace product.
A workspace is one screen where an agent does a whole job. [DOC]
Agent Workspace was the first product on the framework. [VID QjHOqdHRybk 16:04]
It opens records as tabs inside one page. [VID myeqbeuCjAE 2:50]
Speakers describe it as not very configurable. [VID nJF6zyjL0M0 6:25]

The sources disagree on its first release.

| Claim | Evidence |
|---|---|
| Madrid | [COMM] [VID nJF6zyjL0M0 6:25] [VID 3SOiAN_1acE 4:45] [VID LoPLYSLVquM 6:33] |
| New York | [VID PkMGTBdAsSo 2:28] [VID PdfKkQXckoU 3:20] |
| "Madrid or New York" | [VID rYC-uvFaa_8 4:44] |
| "around London/Madrid" | [VID 5fvAfQ3E8dg 7:26] |

This chapter does not choose one release. [UNSURE]

Other names for Agent Workspace in the sources:

| Name | Where | Evidence |
|---|---|---|
| "legacy workspace" | Speech by ServiceNow staff; documentation page names | [VID xEb6-E0Xk1w 16:30] [DOC] |
| "classic Workspace" | Documentation on moving to Next Experience | [DOC] |
| "Agent Workspace (Legacy)" | Title of a community article | [COMM] |
| "ITSM Agent Workspace", "AW" | Documentation on the move to Service Operations Workspace | [DOC] |

ITSM means IT Service Management.

Agent Workspace is at its end.

- ServiceNow teams "will no longer create enhancements for agent workspace." [COMM]
- From Quebec, nobody can create a new workspace on the Agent Workspace base. [COMM]
- No tool moves an Agent Workspace to a configurable workspace. [COMM] [VID rYC-uvFaa_8 13:38]
- The Utah release notes say ITSM Agent Workspace "is being prepared for future deprecation and it will be hidden." [VID lImkkFLWV8k 0:04]
- A ServiceNow video says ITSM Agent Workspace reached end of support with Washington DC in March 2024. [VID 3YT1cdGrmP0 0:00]
- We found no official page that confirms this date. The deprecation pages for [Zurich](https://www.servicenow.com/docs/r/zurich/release-notes/rn-summary-deprecated-info.html) and [Australia](https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-deprecated-info.html) have no entry for Agent Workspace. [DOC] The employee post of April 2026 gives no date. [COMM] So the video is the only source for an end date. [UNSURE]
- A speaker says the legacy HR agent workspace ends support with Xanadu. [VID QZaDPqlX6mw 9:43]
- The Utah release notes also say: "Agent Workspace for Configuration Management Database is being deprecated". [VID lImkkFLWV8k 0:04]
- A ServiceNow speaker said in October 2024 that nobody can install Agent Workspace on a new instance. [VID VEwmfs3HHwI 49:10]
- A ServiceNow speaker says most Agent Workspace products end "between Washington and Xanadu". [VID RAT6Awh6QDY 5:19]

The notes hold no official documentation page with one end date for all Agent Workspace products. [UNSURE]

With Next Experience on, a legacy workspace opens in a separate browser tab. [VID jK1PO0mlar4 43:35]
It keeps the classic theme. [VID qv9yxmuJeQQ 0:41]
You can see the difference: Agent Workspace is green with square corners. [VID UIpIx6n_uyg 4:03]

Agent Workspace names still on the PDI:

| Where | Name | Evidence |
|---|---|---|
| Application scope | `sn_agent_workspace`, Store application "Agent Workspace" | [PDI] |
| Properties | `sn_agent_workspace.max_tabs`, `sn_agent_workspace.max_active_tabs`, `sn_agent_workspace.email_client.version` | [PDI] |
| Role | `agent_workspace_user` | [PDI] |
| Module | "Agent Workspace Home ➚" with URL `/workspace/agent`, in the menu "Workspace Experience" (inactive) | [PDI] |
| Module | "Agent Workspace Home ➚" with URL `/workspace`, in the menu "Agent Workspace" (active) | [PDI] |
| Module | "Agent Workspace Guided Setup", in the menu "Workspace Experience" (inactive) | [PDI] |
| Experience | `sys_ux_page_registry.title` = "Agent Workspace", `path` = `workspace/agent`, `admin_panel_table` = `sys_aw_master_config`, empty `root_macroponent` | [PDI] |
| Table prefix | `sys_aw_` (for example `sys_aw_master_config`, `sys_aw_form_header`) | [PDI] |
| Plugin | `com.snc.agent_workspace.ribbon` | [PDI] |
| Package names | "Agent Workspace - Main Configuration", "Agent Workspace - List", "Agent Workspace - Form" | [PDI] |

Some of these names also serve configurable workspaces.
The documentation names `sys_aw_global_search_config` as a search configuration table for workspace page properties. [DOC]
Chapter 9 covers the `sys_aw_` tables.

A community repository on GitLab shows a legacy Agent Workspace from 2019 as records. [GH]
The record `sys_aw_master_config` holds the workspace. [GH]
Its field `sys_aw_master_config.compiled_page_registry` points at a `sys_ux_page_registry` row. [GH]
Its field `sys_aw_master_config.compiled_page` points at a page with the name "Workspace Core". [GH]
So a legacy Agent Workspace also has an experience record, but UI Builder did not make its pages. [GH]

| Table in the 2019 export | What it holds | Evidence |
|---|---|---|
| `sys_aw_master_config` | The workspace: `name`, `workspace_url`, `navigation_type`, search and notification switches. | [GH] |
| `sys_aw_module` | One entry of the workspace navigation, for example `id` = `home` with `content_component` = `sn-workspace-home`. | [GH] |
| `sys_aw_renderer` | The component that shows a record of one table, for example `custom_renderer_tag`. | [GH] |
| `sys_aw_list`, `sys_aw_list_category` | The lists of the workspace and their groups. | [GH] |
| `sys_aw_new_menu_item` | One table in the menu for a new record. | [GH] |
| `sys_ux_custom_content_root_elem` | Content of a module or of a toolbar button. | [GH] |

Configurable workspaces replaced this model.
The tables `sys_ux_list_menu_config`, `sys_ux_list_category` and `sys_ux_list` now hold the lists. [GH] [PDI]
A reader who finds `sys_aw_module` or `sys_aw_renderer` rows in an export looks at a legacy workspace.

### 1.6.2 Configurable Workspace

A configurable workspace is a workspace that you can edit in UI Builder.
The documentation says: "Configurable Workspace is a workspace app shell provided by the ServiceNow AI Platform." [DOC]
It also says admins use UI Builder to create one or to change a prebuilt one. [DOC]
A ServiceNow speaker says: "A configurable workspace is a workspace created in Quebec or newer". [VID Pp3uUdTHtQ0 13:51]
The first one was for Customer Service Management (CSM), in Quebec. [VID GfCCcR7gVoI 1:55] [VID 5fvAfQ3E8dg 8:14]
Each product team then built its own. [VID nJF6zyjL0M0 6:25]
The first two were for CSM and for Human Resources (HR), as another speaker says. [VID 3SOiAN_1acE 19:27]

ServiceNow speakers gave these counts of configurable workspaces over time.

| Point in time | Stated count | Evidence |
|---|---|---|
| Tokyo | "more than 10 to 15" | [VID 42ZmioVMfzA 6:06] |
| Utah | "more than 20"; "between 20 and 25" | [VID jK1PO0mlar4 40:35] [VID UIpIx6n_uyg 15:32] |
| Utah or Vancouver | "more than 40" | [VID nJF6zyjL0M0 13:45] |
| Vancouver | 51 | [VID PdfKkQXckoU 4:45] |
| 2025 | "70 plus" | [VID m8g-rq7ycQs 5:58] |

No source gives one full list of them. [VID PdfKkQXckoU 4:45]

Other names for a configurable workspace:

| Name | Where | Evidence |
|---|---|---|
| "workspace UI" | ServiceNow slide and documentation | [VID LoPLYSLVquM 6:33] [DOC] |
| "WEP Workspace" | Community articles from 2022 | [COMM] |
| "workspace experience" | UI Builder documentation | [DOC] |
| "workspaces" (no adjective) | Speech by ServiceNow staff after Quebec | [VID xEb6-E0Xk1w 16:30] |

WEP means "Web Experience Platform, also known as UI Builder", as one community article says. [COMM]
Only community posts use WEP. The documentation does not. [COMM]
One record on the PDI still uses it.
The description of the Service Operations Workspace app configuration ends with "ITSM and ITOM WEP UI experience". [PDI]

The product name in the release notes changed.
The Yokohama and Zurich release notes have a "Workspace" product. [DOC]
The Australia and Brazil release notes have a "Configurable Workspace" product. [DOC]

### 1.6.3 Where the two names cross

The two names are not kept apart everywhere.

| Trap | Detail | Evidence |
|---|---|---|
| A glossary joins the names. | The Configurable Workspace glossary entry "workspace" says "Also known as: CSM workspace, Agent workspace, Configurable workspace". | [DOC] |
| A product keeps the old name. | "Agent Workspace for HR Case Management" is a configurable workspace. It is a Store application from March 2022. The legacy product is the plugin "HR Service Delivery Agent Workspace". | [VID rYC-uvFaa_8 12:26] [VID 3yi5f4xDngw 0:00] [VID QZaDPqlX6mw 5:43] |
| Speakers shorten the product name. | "HR Agent Workspace" also means the configurable workspace. In 2022 a speaker called it "HR Configurable Workspace". | [VID m8g-rq7ycQs 5:37] [VID PkMGTBdAsSo 16:53] |
| The documentation tags pages. | Pages have the tag "Legacy" for Agent Workspace and "Configurable" for the newer kind. | [VID rYC-uvFaa_8 12:26] |
| The app shell plugin keeps the old name. | Store application "Workspace App Shell" has scope `sn_app_shell_aw`. Its plugin `com.snc.app_shell_aw` has the name "Agent Workspace App Shell". | [PDI] |
| The app shell record changed its name. | The macroponent with sys_id `c276387cc331101080d6d3658940ddd2` has the name "Workspace App Shell" on the PDI. Application exports from 2022 show the same sys_id with the name "Agent Workspace App Shell". An export from December 2025 shows "Workspace App Shell". | [PDI] [GH] |
| The page template application keeps the old name. | Store application "Common Page Templates" has scope `sn_uib_base_aw`. Its plugin `com.snc.uib.base_agent_workspace` has the name "Base Agent Workspace". | [PDI] |
| A theme keeps the old name. | The theme "Base Agent Workspace theme" is the parent of configurable workspace themes such as "Asset Workspace Theme". | [PDI] |
| A demo path keeps the old name. | The property `glide.uxf.framebuster_enabled_paths` lists `/now/demo/baseaw`. | [PDI] |
| A documentation file keeps the old name. | The page "Exploring Configurable Workspace" has the file name `learn-about-agent-workspace`. | [DOC] |
| The menu keeps an old label. | The application menu "Workspace Experience" holds both "All Workspaces" (`sys_aw_master_config`) and "Configurable Workspace Guided Setup". | [PDI] |

So "aw" or "agent workspace" in an identifier does not prove that a record is legacy.
The display name "Agent Workspace App Shell" in an old export does not prove it either.
Compare the sys_id of the app shell, not its name. [GH] [PDI]
The sources do not state the release of this rename. [UNSURE]
Check the app shell of the experience.
On the PDI, 31 experiences use "Workspace App Shell" as `sys_ux_page_registry.root_macroponent`. [PDI]
Four of the 31 are the test experiences of this project. [PDI]
One experience has `sys_ux_page_registry.admin_panel_table` = `sys_aw_master_config`. That one is Agent Workspace. [PDI]
Its `sys_ux_page_registry.path` is `workspace/agent` and its `root_macroponent` is empty. [PDI]
Of the other experiences, 141 have `admin_panel_table` = `sys_ux_app_config` and 12 have an empty value. [PDI]

### 1.6.4 Service Operations Workspace

Service Operations Workspace (SOW) is the configurable workspace for ITSM.
It first shipped in the San Diego time frame. [VID KnnESkgOeac 11:42]
ServiceNow calls it "the replacement for ITSM Agent Workspace". [VID KnnESkgOeac 12:33]
A ServiceNow speaker says ServiceNow renamed the ITSM workspace to Service Operations Workspace. [VID PkMGTBdAsSo 16:53]
It joins three older products: ITSM Agent Workspace, Operator Workspace and Site Reliability Operations workspace. [VID JHm-BDJECC0 5:55]
On the PDI its experience has `sys_ux_page_registry.path` = `sow` and scope `sn_sow`. [PDI]

## 1.7 UI Builder

### 1.7.1 The name

UI Builder is the tool that builds and edits pages.
The short form is UIB.
The glossary calls it "A WYSIWYG web user interface builder." [DOC]
WYSIWYG means "what you see is what you get".
The Zurich overview says: [DOC]

> "UI Builder is a web user interface builder. Use UI Builder to build pages for App Engine Studio generated workspaces or custom web experiences using Next Experience Components and custom web components."

An early article title used a longer name: "Introduction to the New Now Experience UI Builder". [COMM]
The tool is "just a page configuration tool", as a ServiceNow speaker says. [VID BGqsCO4YC9M 8:23]
Workspaces add other records, such as lists and actions, that UI Builder does not own. [VID BGqsCO4YC9M 8:23]

![The UI Builder home page on the PDI](../images/01-uib-home.jpg)

### 1.7.2 Two generations

Two different tools have had the name UI Builder.

| Generation | Release | What it edits | Evidence |
|---|---|---|---|
| "Legacy UI Builder" | Orlando | Landing pages of Agent Workspace only. It had one page type and six components. | [COMM] [VID DRFW2SRc2c8 5:44] |
| UI Builder | Quebec | Any page of a configurable workspace, a portal experience or a custom experience. | [COMM] [VID DRFW2SRc2c8 5:44] |

A ServiceNow speaker says the Quebec tool is "almost completely different, not even the same thing". [VID xEb6-E0Xk1w 10:38]
The Quebec UI Builder cannot edit an Agent Workspace. [COMM]
A community article says: "Users of Agent/legacy Workspaces will be taken to the legacy UI Builder if they choose to edit their Landing Pages." [COMM]
The PDI still has a Store application `sn_lp_editor` with the name "sn-lp-editor". [PDI]
The notes read that name as "Landing Page Editor". [UNSURE]

The PDI holds several experiences with the name UI Builder.

| `sys_ux_page_registry.title` | `path` | Note | Evidence |
|---|---|---|---|
| UI Builder | `builder/ui` | The tool today. The module opens `/now/builder/ui/home`. | [PDI] |
| UI Builder (internal) | `builder/ui-internal` | Same scope, another app shell. | [PDI] |
| UI Builder | `build/ui` | Older row. It has a `page` reference to `sys_ux_page`. | [PDI] |
| UI Builder - Page collection | `build/pc` | Older row. It has a `page` reference to `sys_ux_page`. | [PDI] |

All four rows are in scope `sn_ui_builder`. [PDI]

### 1.7.3 UI Builder as a Store application

Before Washington DC, UI Builder shipped only with a platform release. [VID 42ZmioVMfzA 50:50]
From Washington DC, UI Builder is a ServiceNow Store application. [DOC]
The release notes say: "Receive more frequent updates to UI Builder now that it's available in the ServiceNow Store." [DOC]
They also say: "UI Builder is active by default." [DOC]

The Store version numbers follow the release family.

| Store version line | Family label in the Store history | First and last entry in the notes |
|---|---|---|
| 25.x | Washington DC | "Version 25.1.24 - February 2024" to "25.2.12 - January 2025 (Washington DC)" [DOC] |
| 26.x | Xanadu | "26.1.66 - August 2024 (Xanadu)" to "26.2.81 - July 2025 (Xanadu)" [DOC] |
| 27.x | Yokohama | "27.1.57 - February 2025 (Yokohama)" to "27.2.60 - April 2026 (Yokohama)" [DOC] |
| 28.x | Zurich | "28.1.57 - August 2025 (Zurich)" to "28.2.90 - September 2026 (Zurich)" [DOC] |
| 29.x | Australia | "29.1.52 - March 2026 (Australia)" to "29.6.13 - November 2026 (Australia)" [DOC] |
| 30.x | Brazil | "30.0.37 - September 2026 (Brazil)", "30.1.12 - November 2026 (Brazil)" [DOC] |

The mapping comes from the family labels in the Store history. [DOC]
Some entries have no family label. [DOC]
ServiceNow does not state the mapping as a rule in one sentence. But the Store listing of UI Builder comes close. [DOC] It offers versions by platform release. For Brazil it offers 30.1.12 and 30.0.37. ([Store listing "UI Builder"](https://store.servicenow.com/store/app/a7f8ef2e1be06a50a85b16db234bcba3), read on 2026-11-28)

The Store history does not show the first version of a family. Xanadu did not start at 26.1.66.

- Each family gives three UI Builder versions: the base version that ships with the family, and two Store releases. [COMM] Two articles of a ServiceNow employee say this. ([What's New in Xanadu for UI Builder and Workspaces](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-and-workspaces/ta-p/3017665), [What's New in Xanadu for UI Builder Store Release 2](https://www.servicenow.com/community/next-experience-articles/what-s-new-in-xanadu-for-ui-builder-store-release-2/ta-p/3123454))
- The articles name four versions. The last Washington DC version is 25.2.6. The first Xanadu version is 26.0.35. Xanadu Store Release 1 is 26.1.66. Xanadu Store Release 2 is 26.2.70. [COMM]
- ServiceNow uses short names such as "XSR1" and "XSR2" for the Store releases. [COMM]
- So the base version has the form `<family>.0.x`. It comes with the family upgrade, not from the Store. This is why the Store history starts at 26.1.66. The pattern is our reading. It fits 30.0.37 and 30.1.12 on Brazil. [UNSURE]
- The base version of Brazil does show on the Store listing (30.0.37). So the rule "x.0.y is never in the Store" does not hold for every family. [DOC]

Chapter 16, section 16.9.10, point 12, has the table by release and what each release changed.

### 1.7.4 Names inside the menu

The navigator menu for UI Builder still has the first name.
The application menu is "Now Experience Framework". [PDI]
The documentation path is "**All** > **Now Experience Framework** > **UI Builder**". [DOC]
A ServiceNow speaker says the menu label means Next Experience Framework. [VID 5fvAfQ3E8dg 50:53]

![The All menu with the filter "Now Experience Framework". The modules include Experiences, App Shell UIs, UI Builder and Themes.](../images/req-ch01-02.jpg)

Modules under "Now Experience Framework" on the PDI (`sys_app_module`):

| Module title (`sys_app_module.title`) | Opens | Evidence |
|---|---|---|
| UI Builder ➚ | URL `/now/builder/ui/home` | [PDI] |
| Theme Builder ➚ | URL `now/theme-builder/home` | [PDI] |
| Experiences | list of `sys_ux_page_registry` | [PDI] |
| App Shell UIs | list of `sys_ux_macroponent` with the filter `category=chrome` | [PDI] |
| UX Page Definitions | list of `sys_ux_macroponent` with the filter `category=page` | [PDI] |
| UX Component Definitions | list of `sys_ux_macroponent` with the filter `category=component^ORcategory=` | [PDI] |
| Page Collections | list of `sys_ux_extension_point` | [PDI] |
| Composite Data Brokers | list of `sys_ux_data_broker_composite` | [PDI] |
| Themes | list of `sys_ux_theme` | [PDI] |
| Unified Navigation Menus | list of `sys_polaris_menu_config` | [PDI] |
| Configurable Menu Items | list of `sys_polaris_configurable_menu_item` | [PDI] |
| Audiences | list of `sys_ux_applicability` | [PDI] |

The arrow "➚" is part of the title of a module that opens a URL. [PDI]
The menu has more modules than this table shows. Chapter 11 lists them.
This one menu shows three generations of names: "Now Experience", "UX" and "polaris". [PDI]

## 1.8 The builder tools around UI Builder

Several other tools create or edit experiences.
Their names also changed.

| Name today | What it is | Older or other name | Evidence |
|---|---|---|---|
| App Engine | A suite of products and a licence. | none | [DOC] |
| App Engine Studio (AES) | "a development tool for creators of varying skill levels". It embeds UI Builder. | none | [DOC] [COMM] |
| Workspace Builder | "Workspace Builder for App Engine is a streamlined, no-code environment that enables you to create a custom workspace". | Store name "AES Workspace Builder" | [DOC] |
| ServiceNow Studio | "a unified development environment where platform developers create, modify, and deploy apps". | none | [DOC] |
| Legacy Studio | The older tabbed tool. | "Studio" | [DOC] [VID JRdZj6OLnWA 7:32] |
| Creator Studio | A no-code tool for request-based applications. | Replaces Service Creator through a migration page. | [DOC] |
| ServiceNow IDE | A code tool "using VS Code for direct metadata editing". | none | [DOC] |
| Theme Builder | The tool that makes themes. | Planned name in 2022: "Branding Manager", as the notes infer. | [DOC] [VID svsT5rco43Q 23:31] [UNSURE] |
| Component Builder | A part of UI Builder that builds components. | none | [DOC] |
| Workflow Studio | The home of flows and playbooks. | "Process Automation Designer" for playbooks | [VID JRdZj6OLnWA 7:32] |
| Build Agent | An AI tool that builds applications. | none | [DOC] |

IDE means integrated development environment.

Facts on each tool:

- **App Engine Studio.** A community article says the Quebec release introduced it. [COMM] No official first-release statement is in the notes. [UNSURE] The short form also shows in records. One community export has `sys_app.ide_created` = `AES`. The notes read this value as "made in App Engine Studio". [GH]
- **Workspace Builder.** The oldest Store entry is "Version 22.1.3 - November 2022". [DOC] A speaker names it as a new tool at Utah time. [VID jK1PO0mlar4 39:35] You reach it from "**All** > **App Engine** > **App Engine Studio**" or from ServiceNow Studio. [DOC]
- **Workspace Builder and UI Builder.** Workspace Builder does the first setup of a workspace. [VID jFENqplU9bE 11:55] UI Builder is the full tool for the pages. [VID cdXXnohwDyY 3:42]
- **ServiceNow Studio.** The oldest Store entry is "Version 26.2.4 - November 2024". [DOC] From version 27.1.2, it is "available on the ServiceNow AI Platform by default." [DOC] The documentation URL has the part `servicenow-studio-classic`. [DOC] That page is about the new ServiceNow Studio, not about Legacy Studio. [DOC]
- **Legacy Studio.** The release notes say: "Starting with the Zurich release, Legacy Studio is being prepared for future deprecation." [DOC] They add that it "will be hidden and no longer installed on new instances". [DOC] ServiceNow still supports it. [DOC]
- **Creator Studio.** The oldest Store entry is "Version 25.1.2 - May 2024". [DOC]
- **Theme Builder.** It became available as a Store application in February 2023, for Utah and later. [VID enjB3abGMjs 22:20]

The documentation sorts three tools by skill level. [DOC]

| Tool | Level |
|---|---|
| Creator Studio | No-code |
| ServiceNow Studio | Platform developer |
| ServiceNow IDE | Pro-code |

ServiceNow speakers place UI Builder near the pro-code end.
One says: "UI Builder is not a low code tool". [VID UdicyG8LdyY 30:40]

## 1.9 The design system and the component library

A design system is a set of rules, parts and files for a consistent look.

### 1.9.1 Horizon Design System

Horizon is the design system today.
Its website is `horizon.servicenow.com`. [VID QjHOqdHRybk 11:50]
The site gives usage guidelines, API information and Figma files for components. [COMM] [VID QjHOqdHRybk 11:50]
API means application programming interface.
A ServiceNow product manager says the site launched in May 2024. [VID gm77cGN2qHQ 4:01]
He calls it "a centralized single source of design truth". [VID gm77cGN2qHQ 4:01]
Horizon covers four UI families: workspace, Service Portal, native mobile and Core UI. [VID gm77cGN2qHQ 4:01]
The release notes send readers to Horizon for the component API reference. [DOC]

One ServiceNow speaker uses "Horizon Design System" as another name for the framework. [VID m8g-rq7ycQs 2:01]
That use is loose. In the other sources Horizon is the design system and its site.

### 1.9.2 Older design system names

| Name | Where | Evidence |
|---|---|---|
| Now Design System | Named by ServiceNow speakers in 2020. Short form NDS. | [VID qVzkxmm22x0 21:45] [VID enjB3abGMjs 22:20] |
| Now Experience Design System | Used by a ServiceNow speaker for theming. | [VID enjB3abGMjs 3:10] |
| Next Experience Design System | Used in the theming documentation. | [DOC] |

The documentation sentence is: "Theming is the ability to customize the Next Experience Design System to reflect your product or brand." [DOC]
No source states that these names became Horizon in one line of renames. [UNSURE]
The short form NDS stays in a Store application on the PDI: scope `sn_nds_megabundle`, name "nds-megabundle". [PDI]

### 1.9.3 Next Experience Components

"Next Experience Components" is the release notes name for the component library. [DOC]
The older name is "Now Experience components". [VID 9cmCOxE2gaY 7:50]
UI Builder calls the parts "components". Service Portal calls its parts "widgets". [VID 6V12VjlKQB4 8:45]
The stated component counts grew over time, and the sources do not agree with each other.

| Point in time | Stated count | Evidence |
|---|---|---|
| Quebec | about 96 marked "Available in UIB" on the developer site | [VID xEb6-E0Xk1w 24:58] |
| Quebec | "over 100"; "about 130" in another talk | [VID 3SOiAN_1acE 18:20] [VID 5fvAfQ3E8dg 8:14] |
| Middle of 2022 | over 150 | [VID svsT5rco43Q 7:19] |
| Tokyo | "over 150" | [COMM] |
| 2023 | "over 200"; about 250 in July 2023 | [VID UIpIx6n_uyg 5:40] [VID nJF6zyjL0M0 8:40] |
| Washington DC | "more than 150"; "over 150 components" | [VID QjHOqdHRybk 11:50] [COMM] |

The counts for 2023 are higher than the counts for Washington DC, which is a later release.
The speakers may count different sets of components. [UNSURE]

## 1.10 The words inside UI Builder

### 1.10.1 Experience and UX application

An experience is a set of pages at one URL path.
The documentation says: "An experience in UI Builder is a collection of web pages for users to interact with an application." [DOC]
The create dialog says: "An experience is a web interface that lives at a specific URL." [PDI]

The table is `sys_ux_page_registry`. [PDI]
The table label is "UX Application". [PDI]
So "experience", "UX application" and "page registry" name the same record. [PDI] [VID f9LgeUoMEE0 8:58]
The module that lists these records is "Experiences". [PDI]

![The Create an experience dialog on the PDI](../images/10-create-experience-dialog.jpg)

A portal experience and a workspace experience are both experiences. [VID sYM2By6l5yw 0:52]
A portal experience made in UI Builder is not a Service Portal. [DOC]
Service Portal is a separate, older technology on AngularJS. [COMM]
The documentation says UI Builder cannot build or configure Service Portal portals such as Employee Center. [DOC]

In the Australia time frame, a ServiceNow speaker uses the new name "AI Experiences" for this layer. [VID t24x-oH_-j0 8:13]

### 1.10.2 App shell

The app shell is the frame around the pages of an experience.
The documentation says: "An app shell is the wrapper of the contents of an experience page". [DOC]
The glossary says app shells are "the static elements of a web experience (for example, the header, footer, and menu navigation)". [DOC]

On the instance, an app shell is a macroponent.
The field `sys_ux_page_registry.root_macroponent` has the label "App Shell UI". [PDI]
The create dialog shows the same label, "App shell UI". [PDI]
The menu has a module "App Shell UIs" that lists `sys_ux_macroponent`. [PDI]

App shell names in the sources:

| App shell | Where | Evidence |
|---|---|---|
| Workspace App Shell | Documentation; 31 experiences on the PDI (27 before the write tests) | [DOC] [PDI] |
| UXR Base Experience Shell | Documentation calls it "UXR Base Experience app shell"; 60 experiences on the PDI | [DOC] [PDI] |
| Breadcrumb App Shell | Documentation; 4 experiences on the PDI | [DOC] [PDI] |
| Header app shell | Documentation; Store application `sn_header_appshell` on the PDI | [DOC] [PDI] |
| Portal App Shell | One set of notes lists "Portal app shell" in the documentation. The other set found no such row. | [DOC] [UNSURE] |
| Portal App Shell (Deprecated) | 2 experiences on the PDI; Store application `app_shell_portal` "Portal App Shell" | [PDI] |
| ACE Unified Nav App Shell | 19 experiences on the PDI | [PDI] |
| UIB App Shell, UIB Blank AppShell | The app shells of UI Builder itself | [PDI] |
| Agent Workspace App Shell | Older name of Workspace App Shell, with the same sys_id in exports from 2022; plugin `com.snc.app_shell_aw` | [PDI] [GH] [VID k8ORDYeI7fQ 1:48] |

A quote read in one video says Quebec had "Two default app shells": Workspace and Portal. [VID pP9Tv6lFKTY 5:56]

The public ServiceNow Store has no listing with the name "Portal App Shell". [DOC] A [Store search for "App Shell"](https://store.servicenow.com/store/apps?q=App%20Shell) on 2026-11-28 showed Workspace App Shell, Header App Shell, App Shell Utils and one listing whose name starts with "App Shell Component".
The listing "App Shell Utils" has the scope `sn_shell_utils`. Its card says "Common Utils for Appshells". It is for Brazil and Australia only. [DOC]
The listing "Workspace App Shell" has the scope `sn_app_shell_aw` and the version 29.2.0 of 2026-06-16. [DOC]
One more claim is reported by a search summary. It says that customers on the older Portal App Shell must move to a new Portal App Shell. We did not find this text on a live page. [UNSURE]

The documentation does not agree with itself on one point.
One page says: "An app shell is required for UI Builder." [DOC]
Another page says: "Shells are recommended but not required." [DOC]
On the PDI, 15 of 154 experiences have an empty `sys_ux_page_registry.root_macroponent`. [PDI]

A second layer has a similar name.
The table `sys_ux_app` (label "UX Parent Application") holds a "parent app". [PDI]
The record "Unified Navigation app shell" is a `sys_ux_app` row, not a macroponent. [PDI]
An experience points at it through `sys_ux_page_registry.parent_app`. [PDI]
So "app shell" can mean a macroponent (App Shell UI) or a parent app record. [PDI]
A community article uses "Parent App Shell" for the second meaning. [COMM]

### 1.10.3 Chrome

"Chrome" is engineer language for the frame around a page.
It is not in the UI Builder glossary. [DOC]
A community article by a ServiceNow employee uses "App Chrome". [COMM]
The word is exact in record values.

| Where | Value | Evidence |
|---|---|---|
| `sys_ux_macroponent.category` | `chrome` on app shell macroponents. The choice label of this value is "App Shell UI". | [PDI] |
| `sys_ux_page_property.name` | `chrome_header` (117 rows), `chrome_footer` (110), `chrome_toolbar` (23), `chrome_tab` (16), `chrome_main` (9), `chrome_preferences` (8). The counts include the test experiences. | [PDI] |
| Store application | `sn_canvas_chrome`, name "sn-canvas-chrome" | [PDI] |
| Store application | `sn_workspace_chrom`, name "workspace-chrome" | [PDI] |
| Binding in the shell | `activeExperienceChromeSettings` | [PDI] |

This word has no link to the Google Chrome browser.
The property `glide.ui.next_experience.seismic_developer_tool_chrome_webstore_url` is the one name here that does mean the browser. [PDI]

"Canvas" is a related word.
The shell components have names such as `sn-canvas-root` and `sn-canvas-appshell-layout`. [PDI]
The Store applications are `sn_canvas_core`, `sn_canvas_chrome` and `sn_canvas_blank`. [PDI]
The roles `canvas_admin` and `canvas_user` use the same word. [PDI]
The role descriptions name a "Canvas Core Application". [PDI]
The word reaches every new experience through an access control list (ACL) rule.
In a community export, UI Builder made a `ux_route` ACL for a new experience. [GH]
The user `system` created that ACL and gave it the role `canvas_user`. [GH]
Chapter 15 covers this ACL.
No other source defines "canvas" as a product name. [UNSURE]

### 1.10.4 Macroponent

A macroponent is the record that holds a page or a component.
The glossary says: "A core data structure that drives UI Builder pages. Its fields contain JSON data that builds the page." [DOC]
The table is `sys_ux_macroponent`. [PDI]
A ServiceNow speaker explains the word: a page is "a big component; we actually call it a macroponent". [VID BGqsCO4YC9M 36:32]
Another says: "a page is a macroponent and a component is a macroponent." [VID aq5Ww9NPXEc 40:23]
App shells are macroponents too. [PDI]

The menu gives three labels to this one table: "App Shell UIs", "UX Page Definitions" and "UX Component Definitions". [PDI]
The documentation also says "page definition" for the macroponent of a page. [DOC]
The framework builds a component at run time from the macroponent record. [VID QZaDPqlX6mw 30:55]
Chapter 4 describes every field of `sys_ux_macroponent`.

### 1.10.5 Other renamed terms

These smaller renames matter when you read records.

| Name today | Older or other name | Where the older name stays | Evidence |
|---|---|---|---|
| data resource | data broker | Table names `sys_ux_data_broker_*`; menu module "Composite Data Brokers"; property `glide.uxf.lib.batchingOptions.useDataBrokerSingleRequestStrategy` | [VID O4mu-BL92Yo 36:24] [DOC] [PDI] |
| required parameter | "Page Field" | A page variant sometimes shows the old word. | [VID qZfch57NrbY 10:47] |
| client state parameter | "client state variable" | Speech | [VID x08tAVE3SbQ 1:34] |
| page variant | screen | Table `sys_ux_screen` | [DOC] [PDI] |
| page collection | extension point | Table `sys_ux_extension_point` | [DOC] [PDI] |
| audience | applicability | Table `sys_ux_applicability` | [PDI] |
| action assignment | declarative action | Table `sys_declarative_action_assignment` | [VID 5IBrV0N6Ir8 0:02] [DOC] |
| alternate color palette | theme "variant" made by an admin | The word "variant" now means types such as dark. | [VID GfCCcR7gVoI 14:20] [DOC] |
| Standard Record Page | "SRP" (internal short form); the older page is "Record SNC" | Page names | [VID ZWvozg3cmHw 5:58] |

ServiceNow speakers also use the suffix "SNC" for a read-only base page or script that ServiceNow ships. [VID cmSlW4yKcWk 1:39]
EVAM means Entity View Action Mapper. [VID dWV5Exji6QU 0:02]
A speaker says it was built for mobile before UI Builder used it. [VID s9lgAOYkCvg 39:30]

### 1.10.6 Informal names from ServiceNow speakers

ServiceNow staff use some names in talks that no document defines.
A reader of video transcripts meets them.

| Name heard | Meaning the speaker gives | Evidence |
|---|---|---|
| "NED tools" | The Next Experience Developer Tools browser extension. | [VID m0IgJA-F8ew 11:02] |
| "stage 3.0" | The editing stage of UI Builder from the May 2024 Store release. | [VID m0IgJA-F8ew 18:29] [UNSURE] |
| "Toolbox 2.0" | The newer component picker of UI Builder. It has categories on the left, and presets and documentation links on the right. The speaker places it in the second Store release for Yokohama. | [VID m8g-rq7ycQs 23:09] |
| "visual data binding" | An internal name for a data binding feature. The speaker gives no confirmed external name. | [VID m0IgJA-F8ew 18:29] [UNSURE] |
| "L1" | The icons in the side navigation of a workspace. | [VID OwlxigbrcMU 27:17] [UNSURE] |
| "builder theme" | A nickname for the theme that App Engine Studio and UI Builder share. | [VID 3KDrbJK25FA 13:26] |
| "legacy" template | A page template on the older layout system. | [VID ZH2_iP08dk0 48:23] |
| "UXR blank app shell" | An app shell with no header and no navigation. The spelling is from captions. | [VID IWpuwOT2IMk 4:37] [UNSURE] |

The notes give three videos for "stage 3.0", "visual data binding" and "L1" as one group.
The time stamps for these three rows are therefore not certain. [UNSURE]
"Stage 3.0" and "Toolbox 2.0" name two generations of parts of the editor.
Chapter 17b lists the functions of the stage and of the toolbox.

### 1.10.7 What UI Builder itself runs on

The first UI Builder was not built with UI Builder. [VID mxQ0GZDhIWA 53:07]
It used components of the framework directly. [VID bv0gbgIizDc 47:18]
App Engine Studio was also not built with UI Builder, but it uses the same components. [VID 3KDrbJK25FA 13:26]
A ServiceNow speaker said in late 2024 that ServiceNow rebuilt UI Builder on UI Builder "two or three releases ago". [VID DRFW2SRc2c8 9:04]
The newer home page has a "Made with UI Builder" badge. [VID DRFW2SRc2c8 13:07]
On the PDI, the experience at `builder/ui` has the app shell "UIB App Shell". [PDI]

### 1.10.8 Neighbour products with their own names

These products sit next to UI Builder. Their names can confuse a search.

| Name | Relation to UI Builder | Evidence |
|---|---|---|
| Mobile App Builder | Built on the Now Experience framework. Its configuration is in `sys_sg_*` tables, not in `sys_ux_*` tables. | [VID eXRg_qx7he8 12:51] |
| Platform Analytics | The Next Experience replacement for Performance Analytics and Reporting dashboards. "Data visualization" replaces the words "widget" and "report". | [VID UbaWWaRoFz8 5:44] |
| "Technical dashboards" editor | An editor "built on top of UI Builder" for Platform Analytics dashboards. | [VID D_1qP3bbP34 3:22] |
| Sidebar | A chat tool on the framework. It replaces Connect Chat, which works only in UI16. | [VID xs_ZPqJ0JnI 2:25] [VID _-SpcwCjVpU 35:25] |
| Employee Slate | Its canvas widgets use the Lit library. Employee Center widgets use AngularJS. | [VID D72nYBN0bFI 7:47] |
| Content Management System (CMS) | The portal tool before Service Portal. | [VID cR2LCXwwyg4 7:20] |
| "BYOUI Files" | A `sys_ui_page` built with React can store its build output in `sys_ux_lib_asset` rows. A `sn_glider_source_artifact` row with a name that ends in "BYOUI Files" links them. The notes read BYOUI as "bring your own UI". No source spells it out. So a `sys_ux_lib_asset` row does not always belong to a UI Builder component. | [GH] [UNSURE] |
| Backendless "UI Builder" | A product of another company with the same name. It has no link to ServiceNow. | [VID xypfw2r9zZU 0:00] |

## 1.11 The newest names

These names are from the Australia and Brazil time frame.
They are not part of UI Builder, but a reader will meet them next to it.

| Name | What the sources say | Evidence |
|---|---|---|
| ServiceNow AI Platform | The platform name in the documentation text. It replaces "Now Platform". | [DOC] |
| ServiceNow Otto | The Brazil release notes have a "Now Assist > ServiceNow Otto announcement". | [DOC] |
| AI Experiences | A new name for the experience and workspace layer. | [VID t24x-oH_-j0 8:13] |
| Lux | "Lux is a framework for building widget-based UI experiences on a ServiceNow instance." | [DOC] |
| AIUX, `/aiux/` | The URL prefix and package prefix of Lux. | [DOC] |
| Lux Lab | A tool for Lux. A Visual Studio Code extension has the name "ServiceNow Lux Lab for VS Code". | [DOC] |
| UI Builder agent | An AI helper inside UI Builder. A speaker says it is available in Zurich. | [DOC] [VID m8g-rq7ycQs 11:16] |

Lux is a different framework from the Next Experience UI Framework.
A Lux application shows under `/aiux/<app-basename>/<route>`. [DOC]
Lux uses the base classes `AIUXElement` and `AIUXWidgetElement`. [DOC]
The documentation says Lux is installed "on instances running Australia Patch 5 or later or Zurich Patch 12 or later." [DOC]
The Lux pages in the notes do not mention UI Builder, Seismic, Polaris or Next Experience. [DOC]
No source says that Lux replaces the Next Experience UI Framework. [UNSURE]
One Brazil note says "Lux is the new experience for AI Admin Center." [DOC]

The file name of the Lux Lab extension page is `exploring-servicenow-ai-experience-lab-for-vs-code`. [DOC]
A video also says "ServiceNow AI Experience Lab". [VID vCVSGu9SQ2E 0:01]
So the tool may have had that name first. No source states the rename. [UNSURE]

### 1.11.1 The `sys_aix_*` tables

Lux has its own record model.
The PDI has 39 tables with a name that starts with `sys_aix_`. [PDI]
The PDI has an application menu with the title "Lux Framework". [PDI]
The table labels mix three names: "AIX", "AIUX" and "AI Experience". [PDI]

| Table | Label on the PDI | Evidence |
|---|---|---|
| `sys_aix_project` | "AIX Project" | [PDI] [SDK] |
| `sys_aix_experience` | "AI Experience" | [PDI] [SDK] |
| `sys_aix_experience_properties` | "AI Experience Properties" | [PDI] |
| `sys_aix_experience_page_rel` | "AIX Experience Page Relation" | [PDI] |
| `sys_aix_app_shell` | "AIX App Shell" | [PDI] [SDK] |
| `sys_aix_page` | "AIX Page" | [PDI] [SDK] |
| `sys_aix_page_region` | "Page Region" | [PDI] |
| `sys_aix_page_route_map` | "AIX Page Route Map" | [PDI] |
| `sys_aix_layout` | "AIX Layout" | [PDI] [SDK] |
| `sys_aix_widget` | "AIX widget" | [PDI] [SDK] |
| `sys_aix_widget_instance` | "AIX Widget Instance" | [PDI] |
| `sys_aix_menu` | "AIX Menu" | [PDI] [SDK] |
| `sys_aix_menu_item` | "AIX Menu Item" | [PDI] |
| `sys_aix_theme` | "AIX Theme" | [PDI] [SDK] |
| `sys_aix_dashboard` | "AIX Dashboard" | [PDI] [SDK] |
| `sys_aix_configuration` | "AIUX Configuration" | [PDI] |
| `sys_aix_service_artifact` | "AIUX Service Artifact" | [PDI] |

The table shows 17 of the 39 tables.
Appendix A does not list the `sys_aix_*` tables, because they are outside the UI Builder record model.

The ServiceNow SDK knows these tables.
Its build code has a plugin with the name `AiuxPlugin` for the `sys_aix_*` tables. [SDK]
That plugin reads a file with the name `aiux.json`. [SDK]
It is not an API that you call in a Fluent source file. [SDK]
The notes do not show how a developer writes these records. [UNSURE]

The words match the UI Builder words: experience, app shell, page, layout, menu and theme.
The tables are different.
An "AI Experience" row is a `sys_aix_experience` row. An experience from UI Builder is a `sys_ux_page_registry` row. [PDI]
No source states that the `sys_aix_*` tables are the record model of Lux in these words. [UNSURE]
The link comes from the menu title "Lux Framework" and from the `/aiux/` prefix. [PDI] [DOC]
No source states that these tables will replace the `sys_ux_*` tables. [UNSURE]
Chapter 13 notes the plugin. This book does not cover the `sys_aix_*` tables field by field.

The header utility table on the PDI already has a field for a different component type.
The field `sys_polaris_utility_menu_config.lit_widget` has the label "LIT Widget" and points at `sys_ux_widget`. [PDI]
Lit is the open-source library that the Lux documentation names as its base. [DOC]

## 1.12 Timeline by release

Release names are given only where a source states them.
"Stated" in the table means a speaker said it and no document in the notes confirms it.

![Timeline of the main names by release](../diagrams/ch01-timeline.svg)

| Release | What happened to the names and tools | Evidence |
|---|---|---|
| Helsinki | Service Portal arrived (stated: May 2016). | [VID 3SOiAN_1acE 4:45] |
| Madrid or New York | Agent Workspace arrived. The sources disagree on the release. | see 1.6.1 [UNSURE] |
| Orlando | The Now Experience UI Framework opened to customers. The first UI Builder edited Agent Workspace landing pages only. | [COMM] [VID DRFW2SRc2c8 5:44] |
| Paris | The framework was still limited to Agent Workspace. UI Builder had no release. | [COMM] [VID DRFW2SRc2c8 5:44] |
| Quebec | The full UI Builder arrived. Configurable workspaces arrived, CSM first. App Engine Studio arrived (stated). | [COMM] [VID GfCCcR7gVoI 1:55] |
| Rome | UI Builder gained smaller features, for example a native Viewport component. "Polaris" was named in public as the coming UI. | [VID PwZLd2phUZQ 3:05] [VID MLkK8OM-DIA 27:26] |
| San Diego | Next Experience UI and Unified Navigation arrived. The Polaris theme arrived. The framework got the name Next Experience UI Framework near this time. Service Operations Workspace first shipped. | [COMM] [VID QjHOqdHRybk 27:46] [VID KnnESkgOeac 11:42] |
| Tokyo | Controllers and presets arrived in UI Builder. | [COMM] [VID QjHOqdHRybk 49:39] |
| Utah | Theme Builder arrived as a Store application. UI Builder gained the experience view. ITSM Agent Workspace was hidden. Workspace Builder was named as a new tool. | [VID enjB3abGMjs 22:20] [VID jK1PO0mlar4 22:55] [VID lImkkFLWV8k 0:04] |
| Vancouver | An upgrade to Vancouver or later turns Next Experience UI on (stated). Admin-made theme "variants" got the name alternate color palettes (stated). | [VID W93-ZsbNcPk 4:04] [VID GfCCcR7gVoI 14:20] |
| Washington DC | UI Builder became a Store application, version line 25.x. The last version of the line named by ServiceNow is 25.2.6. ITSM Agent Workspace reached end of support (stated in one video only; no official page found, section 1.6.1). | [DOC] [COMM] [VID 3YT1cdGrmP0 0:00] |
| (May 2024) | The Horizon site launched (stated). Creator Studio got its first Store entry. | [VID gm77cGN2qHQ 4:01] [DOC] |
| Xanadu | UI Builder 26.x, from the base version 26.0.35. Responsive authoring arrived. ServiceNow Studio got its first Store entry (November 2024). | [DOC] |
| Yokohama | UI Builder 27.x. ServiceNow Studio became part of the platform by default (version 27.1.2). | [DOC] |
| Zurich | UI Builder 28.x. Component Builder arrived. Coral became the default theme for new customers. Legacy Studio is hidden on new instances. | [DOC] |
| Australia | UI Builder 29.x. UI interactions arrived. The release notes product name changed from "Workspace" to "Configurable Workspace". The legacy interfaces UI11 and UI15 are deprecated (section 1.5.2). | [DOC] |
| Brazil | UI Builder 30.x. Next Experience "is active by default". Lux is documented. "ServiceNow Otto" is announced. | [DOC] |

Notes on the timeline:

- The notes hold no source for the first release of UI16. [UNSURE]
- One speaker says workspaces have been "out since Rome". [VID sWBpJKOoWrs 3:04] Other sources date configurable workspaces to Quebec. [UNSURE]
- A community index places configurable workspaces at San Diego. [COMM] Other sources say Quebec. The likely reading is: the first ones in Quebec, most product workspaces from San Diego. [UNSURE]
- The Vancouver default comes from ServiceNow speakers. [VID cGrj_NuyAX0 2:47] The Zurich documentation says Next Experience is "turned on when you upgrade" for customers with no UI customization. [DOC]
- San Diego did not turn Next Experience on for upgraded customers. [COMM] New San Diego customers had it on by default. [COMM]

### Adoption of Next Experience UI over time

| Point in time | State | Evidence |
|---|---|---|
| San Diego | "enabled by default for new customers launching on San Diego"; "not enabled for existing customers when upgrading to San Diego" | [COMM] |
| San Diego | An admin sets a system property to turn it on. User preferences let groups move at different times. | [VID E-CFQsJgLKg 2:21] |
| Vancouver | Turned on by an upgrade (stated). | [VID W93-ZsbNcPk 4:04] |
| Zurich | "You must have UI16 installed before activating the Next Experience." | [DOC] |
| Brazil | "active by default"; an opt-out property can be created before the upgrade. | [DOC] |

The two switches are the property `glide.ui.polaris.experience` and the preference `glide.ui.polaris.use`. [DOC] [PDI] [SHARE]

## 1.13 Where you still see the old names

This table is the lookup for someone who reads records.
Each row gives a name, what it is, and where the old name still shows.

| Name | What it is | Where you still see the old name |
|---|---|---|
| Now Experience (old family name) | Now called Next Experience. | Application menu "Now Experience Framework" [PDI]. Documentation paths "All > Now Experience Framework > UI Builder" [DOC]. UI Builder glossary text "Now Experience UI Framework components" [DOC]. Property description "Now Experience User Interface (NXUI) engine version" on `glide.uxf.nxui_engine_version` [PDI]. Package "Banner Announcements - NOW Experiences" [PDI]. GitHub repository `now-experience-component-examples` [GH]. |
| Now CLI | First name of the command line tool for components. Today it runs as `snc ui-component`. | File `now-cli.json` and command `now-cli login` [GH]. Command `now-cli` of the npm package `@servicenow/cli`; output folder `.now-cli`; keychain service name "Now CLI" [NPM]. |
| Seismic | Internal name of the framework. | Preference label "Seismic Developer Tool" [DOC]; dev435256 shows "Next Experience Developer Tools" in its place [PDI]. Properties `glide.ui.next_experience.seismic_developer_tool_user_pref_enabled` and `..._chrome_webstore_url` [PDI]. Package "Glide PAR Seismic Dashboards" [PDI]. Generator `generator-seismic-component` and template variable `seismicVersion` [NPM]. |
| UXF, UX Framework | The framework as named in records. | Package "UX Framework" [PDI]. Property prefixes `glide.uxf.`, `glide.ux.`, `glide.uxr.` [PDI]. Table prefix `sys_ux_` [PDI]. Roles `uxframework_designer`, `uxframework_user` [PDI]. Scopes `sn_uxf_assets`, `sn_uxf_page` [PDI]. Term "UXF Client Action" [DOC]. |
| Tectonic | Internal name of the component build tool. | `__TECTONIC__` prefix in bundle code; `tectonicVersion` in `sys_ux_lib_asset.content_meta` [SHARE] [GH]. Author "Tectonic Team", aliases `t` and `tectonic`, variables `TECTONIC_*` in `@servicenow/cli` [NPM]. The text `tectonic-mvp:` in the sys_id rule; `sys_created_by` = `tectonic` in the records that the tool sends [NPM]. |
| Polaris (code name) | Now called Next Experience UI. | Properties `glide.ui.polaris.*`, `glide.polaris.*`, `glide.sp.polaris.*` [PDI]. Preferences `glide.ui.polaris.use`, `glide.ui.polaris.landing_page_header_collapsed` [PDI]. Tables `sys_polaris_menu_config`, `sys_polaris_configurable_menu_item`, `sys_polaris_utility_menu_config`, `polaris_app_shell_app_counts` [PDI]. Scope `polaris_app_shell` [PDI]. Plugins `com.polaris_app_shell`, `com.glide.polaris.admin.configuration`, `com.glide.polaris.admin.ui_overview` [PDI]. Component `sn-polaris-layout` [PDI]. Choice value `polaris` in `sys_ui_navigator_history.ui_type` and `sys_ui_bookmark.ui_type` [PDI]. API `sn_ui.PolarisUI`; globals `NOW.isUsingPolaris`, `NOW.isPolarisWrapper`; URL parameter `sysparm_use_polaris` [DOC]. |
| Polaris (theme) | Still a theme. Coral is the newer default. | `sys_ux_theme` "Polaris"; `sys_ui_theme` "Polaris"; `sys_ui_base_theme` "Polaris Base" [PDI]. Scope `sn_sppolaris_theme` [PDI]. Asset name `polaris-add-attachment-sm.svg` in `sys_ux_theme_asset` [PDI]. |
| Unified Navigation | Current name of the header. | Experience "Unified Navigation App" at `/now/nav/ui` [PDI]. Parent app "Unified Navigation app shell" [PDI]. Plugin names with "Unified Navigation" on `com.glide.polaris.*` ids [PDI]. Short form `unav` in `@devsnc/unav-utils` [PDI]. |
| UI16 | Now called Core UI. | Plugin id `com.glide.ui.ui16` [DOC]. Documentation file names `c_UI16`, `t_ActivateUI16` [DOC]. Preference `glide.css.theme.ui16` [PDI]. Package "UI16" on `sys_ui_theme` rows [PDI]. Style "UI16 Dashboard Visualization Compatibility" [PDI]. |
| Concourse | Word inside UI16. | `sys_ui_theme.device` = `concourse`; preference `use.concourse`; properties `glide.ui.concourse.*`; utility item `concourse-pickers` [PDI]. |
| Agent Workspace | Legacy workspace product. | Scope `sn_agent_workspace` [PDI]. Properties `sn_agent_workspace.*` [PDI]. Role `agent_workspace_user` [PDI]. URL `/workspace/agent` [PDI]. Table prefix `sys_aw_` [PDI]. Plugin `com.snc.app_shell_aw` "Agent Workspace App Shell" [PDI]. Display name "Agent Workspace App Shell" for the Workspace App Shell macroponent in exports from 2022 [GH]. Plugin `com.snc.uib.base_agent_workspace` "Base Agent Workspace" [PDI]. Theme "Base Agent Workspace theme" [PDI]. Documentation file `learn-about-agent-workspace` [DOC]. Product "Agent Workspace for HR Case Management" [VID 3yi5f4xDngw 0:00]. |
| WEP | Community short form for the UI Builder platform. | Description of the Service Operations Workspace app configuration: "WEP UI experience" [PDI]. Community articles from 2022 [COMM]. |
| UX Builder | Old tool name. | Description of `glide.uxbuilder.tracking.enabled`: "Ux Builder based apps (agent workspace)" [PDI]. Property `glide.uxbuilder.actiondispatchedhandler.enabled` [PDI]. |
| Legacy UI Builder | The Orlando landing page editor. | Store application `sn_lp_editor` "sn-lp-editor" [PDI] [UNSURE]. Experience rows `build/ui` and `build/pc` with a `sys_ux_page` reference [PDI]. |
| Now Design System | Older design system name. | Scope `sn_nds_megabundle` "nds-megabundle" [PDI]. |
| data broker | Now called data resource. | Tables `sys_ux_data_broker_*` [DOC]. Module "Composite Data Brokers" [PDI]. |
| UX Application | Table label for an experience. | Label of `sys_ux_page_registry` [PDI]. Related table label "UX Application Category M2Ms" [DOC]. |
| chrome | Engineer word for the app shell area. | `sys_ux_macroponent.category` = `chrome`; page properties `chrome_header`, `chrome_footer`, `chrome_toolbar`, `chrome_tab`, `chrome_main`, `chrome_preferences`; scopes `sn_canvas_chrome`, `sn_workspace_chrom` [PDI]. |
| Studio | Now called Legacy Studio. | Documentation slug `servicenow-studio-classic` is NOT this tool. It is the new ServiceNow Studio [DOC]. |
| Now Platform | Now called ServiceNow AI Platform. | Older documentation and videos. [DOC] |
| AIX, AIUX, AI Experience | Names of the Lux framework in records. | Table prefix `sys_aix_`; labels "AIX Page", "AIUX Configuration", "AI Experience" [PDI]. Plugin `AiuxPlugin` and file `aiux.json` in the ServiceNow SDK [SDK]. URL prefix `/aiux/` [DOC]. |

### URLs

| URL part | Meaning | Evidence |
|---|---|---|
| `/now/` | Prefix of every experience built on the framework. | [PDI] |
| `/now/nav/ui/` | The Unified Navigation experience. | [PDI] |
| `/now/nav/ui/classic/params/target/<encoded URL>` | A classic page inside Unified Navigation. | [DOC] [PDI] |
| `/now/builder/ui/home` | UI Builder. | [PDI] |
| `/now/theme-builder/home` | Theme Builder (the module stores it without the first `/`). | [PDI] |
| `/now/sow` | Service Operations Workspace. | [PDI] |
| `/workspace/agent` | Agent Workspace (module inactive on the PDI). | [PDI] |
| `/aiux/` | A Lux application. Not an experience from UI Builder. | [DOC] |

## 1.14 Rules for a reader of records

These rules follow from the tables above.

1. An identifier with `polaris` belongs to Next Experience UI or Unified Navigation. It does not prove that the Polaris theme is in use. [PDI]
2. An identifier with `uxf`, `ux_` or `uxr` belongs to the Next Experience UI Framework. [PDI]
3. An identifier with `aw` or `agent_workspace` can belong to a configurable workspace. Check `sys_ux_page_registry.root_macroponent` and `sys_ux_page_registry.admin_panel_table`. [PDI]
4. The label "Now Experience Framework" and the label "Next Experience" point at the same technology. [PDI] [VID 5fvAfQ3E8dg 50:53]
5. "Experience", "UX Application" and `sys_ux_page_registry` are one thing. [PDI]
6. "Page definition", "UX Page Definition" and a `sys_ux_macroponent` row are one thing. [DOC] [PDI]
7. "Data broker" and "data resource" are one thing. [VID O4mu-BL92Yo 36:24]
8. "Core UI" and "UI16" are one thing. "Classic environment" is wider: it means lists and forms in either main UI. [DOC]
9. `chrome` in a record value means the app shell area, not the browser. [PDI]
10. Lux, `/aiux/` and the `sys_aix_*` tables are outside the `sys_ux_*` record model of this book. [DOC] [PDI]
11. `now-cli` and `snc ui-component` run the same code from the npm package `@servicenow/cli`. [NPM]
12. `now-sdk` is a different tool. It is the ServiceNow SDK. [NPM]
13. The name "Agent Workspace App Shell" and the name "Workspace App Shell" mean one macroponent. Compare the sys_id. [GH] [PDI]
14. A `sys_ux_lib_asset` row does not always belong to a UI Builder component. [GH]

## 1.15 Open questions

The notes could not settle these points.

| # | Question | State |
|---|---|---|
| 1 | First release of Agent Workspace | Madrid, New York and London are all named. [UNSURE] |
| 2 | One official end-of-support date for all Agent Workspace products | Only per-product statements. [UNSURE] |
| 3 | Release in which the documentation changed "UI16" to "Core UI" | Not found. [UNSURE] |
| 4 | Official statement and date for the rename from Now Experience to Next Experience | Only community posts and videos. [UNSURE] |
| 5 | "Polaris" as an official "code name" | ServiceNow speakers say "code name". The documentation does not. |
| 6 | Meaning of "UXR", "Concourse", "Karuna" and "canvas" | Not defined in any source. [UNSURE] |
| 6a | Meaning of "Tectonic" | The npm package points at the build tool. No ServiceNow text states it. [UNSURE] |
| 6b | How `snc` starts the `ui-component` extension and passes the profile to it | The notes did not open the `snc` program. [UNSURE] |
| 6c | Release in which "Agent Workspace App Shell" became "Workspace App Shell" | Exports from 2022 have the old name. An export from December 2025 has the new name. [UNSURE] |
| 7 | First release of the term "Configurable Workspace" | Quebec in most sources; San Diego in one. [UNSURE] |
| 8 | First release of the Coral theme | Zurich in the notes; older notes not checked. [UNSURE] |
| 9 | Whether an app shell is required | The documentation gives both answers. [UNSURE] |
| 10 | Whether the documentation lists a "Portal app shell" | The two sets of notes disagree. The PDI has "Portal App Shell (Deprecated)". [UNSURE] |
| 11 | Lineage from Now Design System to Horizon | Not stated by a source. [UNSURE] |
| 12 | Whether Lux will replace the Next Experience UI Framework | Not stated by a source. [UNSURE] |
| 12a | Whether the `sys_aix_*` tables are the record model of Lux, and how a developer writes them | The menu "Lux Framework" and the SDK plugin `AiuxPlugin` point that way. No source states it. [UNSURE] |
| 13 | Whether "Seismic Dev Tools" and "Next Experience Developer Tools" are one extension | The PDI property links the first label to a URL with the second name. No source says so in words. [UNSURE] |
| 14 | Release family of the PDI | Store versions are 30.x. No record states the family. [UNSURE] |
