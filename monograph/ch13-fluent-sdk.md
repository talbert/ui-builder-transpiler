# Chapter 13. The Fluent SDK and UI Builder

This chapter covers the ServiceNow SDK version 4.14.3. The ServiceNow SDK is a set of tools that builds a ServiceNow application from source files on a developer's computer. The command line tool of the SDK is `now-sdk`. Fluent is the TypeScript-based language that the SDK uses to describe records as code. [SDK]

The chapter answers three questions.

- Which workspace and user interface records can Fluent write?
- Which fields does each Fluent property write?
- What can Fluent not write for UI Builder?

The chapter also names one gap. The SDK has no function for the content of a UI Builder page. Section 13.18 covers that gap. It shows how `Record()` rows fill it.

**The main result.** A full page can be written as Fluent source. The source is a set of `Record()` rows with 32-hex `Now.ID` keys. A 32-hex key is a key of 32 hexadecimal characters, the form of a sys_id. The source builds and installs with no change to any field. The page runs at its URL. It opens in UI Builder with no repair (test UIBT-80). [TEST] Section 13.18.1 shows a short example. Section 13.18.10 gives all results of the tests UIBT-80 to UIBT-83.

Those four tests ran on 2026-11-27 on dev435256. The instance then had UI Builder (`sn_ui_builder`) 30.1.12. The SDK was `now-sdk` 4.14.3. [TEST]

The evidence has seven kinds. [SDK] marks the documents and the build code inside the 4.14.3 package. [TEST] marks our write tests on the instance dev435256. [PDI] marks a read-only query on the same instance. [GH] marks public GitHub and GitLab repositories. [NPM] marks the source of other npm packages. [DOC] marks the official documents. [VID] marks a video.

Two limits apply to the [SDK] facts. The research read the build code as text from the minified file `dist/lsp/index.js`. It did not read the 4.14.3 TypeScript type files of `@servicenow/sdk-core`. Some property types come from a local copy of `@servicenow/sdk-core` 4.13.3. Section 13.19 lists the known differences.

## 13.1 The SDK in short

### 13.1.1 What the SDK says about itself

The package README describes the SDK as "core libraries and tools for authoring applications with application metadata written in code using the ServiceNow Fluent language, as well as server-side JavaScript modules and third-party libraries." [SDK]

One SDK guide describes Fluent as a "TypeScript-based domain-specific language (DSL) invented to represent ServiceNow metadata as code". The SDK compiles Fluent "into deployable XML-based app artifacts." [SDK]

A Fluent file has the extension `.now.ts`. [SDK] Each call in a Fluent file describes one record or one group of records. The build turns each call into XML record files. The install sends those files to an instance as one application. [SDK] [TEST]

The SDK needs Node.js `v20.18.0` or later. [SDK] The install command for a project is `npm install -D @servicenow/sdk`. The command for a new application is `npx @servicenow/sdk init`. [SDK]

### 13.1.2 Package layout

| Fact | Value | Evidence |
|---|---|---|
| Package name | `@servicenow/sdk` | [SDK] |
| Version studied | `4.14.3` | [SDK] |
| Packages it depends on | `@servicenow/sdk-api`, `@servicenow/sdk-cli`, `@servicenow/sdk-core`, all 4.14.3 | [SDK] |
| Command names | `now-sdk`, `now-sdk-debug`, `@servicenow/sdk` | [SDK] |
| Import path for the Fluent functions | `@servicenow/sdk/core` | [SDK] |
| Import path for the `Now` namespace | `@servicenow/sdk/global` | [SDK] |
| Import path for flow functions | `@servicenow/sdk/automation` | [SDK] |

One import line gives every function that this chapter names. [SDK]

```ts
import '@servicenow/sdk/global'
import {
    Workspace, UxListMenuConfig, Applicability, Dashboard,
    Acl, Role, Record, List, Form, UiAction, UiPage, ApplicationMenu, default_view,
} from '@servicenow/sdk/core'
```

The `Now` namespace gives the language helpers. [SDK]

| Helper | What it does | Evidence |
|---|---|---|
| `Now.ID['key']` | Gives a record a stable name. The build maps the name to a sys_id. A sys_id is the 32-character key of a record. | [SDK] |
| `Now.ref(table, {...})` | Points to a record that another application owns. | [SDK] |
| `Now.include(path)` | Puts the content of a file into a field. | [SDK] |
| `Now.attach(path)` | Attaches an image file. The build writes a `sys_attachment` row. | [SDK] |
| `Now.del()` | Marks a record for deletion. | [SDK] |
| `$override` | Sets fields that the typed function does not have. | [SDK] |
| `$meta.installMethod` | Chooses the output folder: `'first install'`, `'demo'` or `'once'`. | [SDK] |

The build code maps `'first install'` to the folder `unload` and `'demo'` to the folder `unload.demo`. The `UiMacro()` document adds that `'once'` maps to `apply_once`. [SDK]

The package has more import paths: `@servicenow/sdk/api`, `@servicenow/sdk/api/browser` and `@servicenow/sdk/lsp`. [SDK] This chapter does not use them.

### 13.1.3 What the SDK says about UI Builder

The SDK documents are direct about UI Builder. [SDK]

- "Fluent does not and will never have parity with the platform's dynamic editing surfaces."
- "ServiceNow Fluent doesn't currently support extensive on-rails, platform-native ServiceNow UI frameworks."
- "You still need the instance UI ... for parts of the platform Fluent doesn't cover, such as UI Builder."

These quotes are about help, not about ability. Fluent has no function for page content. But `Record()` rows can hold a full UI Builder page (test UIBT-80). [TEST] Section 13.18 covers this.

The SDK path for a custom user interface is a UI Page. A UI Page is a classic page record in the table `sys_ui_page`. The SDK puts a bundled JavaScript application into that page. Section 13.12 covers this path.

The videos agree. No video in our set shows Fluent code for a workspace or a UI Builder page. One video shows the Build Agent in the ServiceNow IDE. The Build Agent makes a Fluent project with a React UI Page, not a UI Builder page. [VID eiPpWSvAobU 12:25]

One guest says the SDK came out in the Washington release. The guest says the plan is to bring component development into the same development experience. [VID 06CGO3sGKBI 23:33] That statement is about the future. It is not a fact about 4.14.3.

Other facts from the videos. None of them shows UX framework records.

| Fact | Evidence |
|---|---|
| Fluent defines tables, records, ACLs, business rules, client scripts, menus and modules. A record object in Fluent makes the record on the instance at build and install. | [VID eiPpWSvAobU 8:16] |
| The Build Agent project has a `package.json`, a server side with Fluent, and a client side with React. | [VID eiPpWSvAobU 12:25] |
| The ServiceNow IDE has no terminal. Git commands run through the command palette. The speaker says the instance user interface is only needed for global-scope work or cross-scope scripting. | [VID eiPpWSvAobU 14:53] |
| Source control in Studio stores the application as XML. Git in the ServiceNow IDE stores Fluent source. The speaker warns against one repository for both. | [VID eiPpWSvAobU 37:29] |
| One speaker calls the ServiceNow IDE the tool for "code-only full-stack developers". The video does not name Fluent. | [VID JRdZj6OLnWA 7:32] |
| A coding agent built a Fluent project from a Markdown proposal. The project had a scoped application, a table, seed data, ACLs, a cross-scope privilege and a Scripted REST endpoint. It had no user interface content. The author installed it on each instance with a `now-sdk` login alias. | [VID sOoTS6HD4HA 4:18] |
| The prerequisites in one tutorial are a personal developer instance, VS Code, Node.js, the SDK and an SDK login to the instance. | [VID 4XeFxgD5ULA 3:13] |
| A `now-sdk auth` alias holds the host, the type, the user name and a default flag. | [VID 4XeFxgD5ULA 10:26] |
| `now-sdk build` builds. `now-sdk install` sends the application to the instance. The speaker stresses that `npm install` is a different command. | [VID 4XeFxgD5ULA 13:40] |
| The tutorial read its patterns from the public `ServiceNow/sdk-examples` repository. Its description says the SDK can also make UI Pages and Service Portal parts. The video shows none. | [VID 4XeFxgD5ULA 15:15] |
| The AI Experience Lab extension for VS Code needs `now-sdk` 4.10 or later. Its components use Lit. Its deploy step uses the SDK. It is another framework, not UI Builder. | [VID vCVSGu9SQ2E 3:18] |

An older tool is the ServiceNow Extension for VS Code. It has the commands "Now: Setup Workspace" and "Now: Sync Current File". [VID qVc1KP9wCC4 3:17] It is not the SDK.

### 13.1.4 The inventory

The SDK has four Fluent functions for workspaces. These are the only ones. [SDK]

| Fluent function | Root table | Child tables | Build plugin |
|---|---|---|---|
| `Workspace()` | `sys_ux_page_registry` | `sys_ux_app_config`, `sys_ux_registry_m2m_category`, `sys_ux_page_property`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_ux_macroponent` | `WorkspacePlugin` |
| `UxListMenuConfig()` | `sys_ux_list_menu_config` | `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability_m2m_list` | `UxListMenuConfigPlugin` |
| `Applicability()` | `sys_ux_applicability` | none | `ApplicabilityPlugin` |
| `Dashboard()` | `par_dashboard` | `par_dashboard_tab`, `par_dashboard_canvas`, `par_dashboard_widget`, `par_dashboard_visibility`, `par_dashboard_permission` | `DashboardPlugin` |

Other functions touch workspaces in a smaller way. [SDK]

| Function or feature | What it does for a workspace | Section |
|---|---|---|
| `Acl()` with `type: 'ux_route'`, `'ux_page'` or `'ux_data_broker'` | Secures a route, a page or a data broker | 13.8 |
| `UiAction()` with the `workspace` object | Sets the workspace fields of `sys_ui_action` | 13.9 |
| `Record()` | Writes a row in any table, also in `sys_ux_*` tables | 13.10 |
| `UiPage()` | Writes a `sys_ui_page` row that can hold a React application | 13.12 |
| `<sdk:now-ux-globals>` | Gives a UI Page the Next Experience theme | 13.13 |
| Static content build | Writes `sys_ux_lib_asset` and `sys_ux_theme_asset` rows | 13.14 |
| `List()`, `Form()` | Write classic list and form layouts that a workspace reads through a view | 13.11 |

A macroponent is the record that holds a page or a component of UI Builder. The table is `sys_ux_macroponent`. Chapter 4 covers it. No Fluent function describes the content of a macroponent. Section 13.17 lists every limit. Section 13.18 covers the page content gap.

The `DashboardPlugin` also registers the table `par_dashboard_user_metadata`. No `Dashboard()` property writes to it. [SDK]

### 13.1.5 The other Fluent functions

The table lists the other Fluent functions by area. It shows what the SDK covers outside the UX framework. [SDK]

| Area | Functions and their tables |
|---|---|
| Classic user interface | `UiPage` (`sys_ui_page`), `UiMacro` (`sys_ui_macro`), `UiAction` (`sys_ui_action`), `UiPolicy`, `ClientScript` (`sys_script_client`), `Form` (`sys_ui_form`), `List` (`sys_ui_list`, `sys_ui_list_element`), `ApplicationMenu` (`sys_app_application`), `Interceptor` (`sys_wizard`), `UserPreference` (`sys_user_preference`) |
| Workspace | `Workspace`, `UxListMenuConfig`, `Applicability`, `Dashboard` |
| Service Portal | `ServicePortal` (`sp_portal`), `SPPage` (`sp_page`), `SPWidget`, `SPWidgetDependency` (`sp_dependency`), `SPAngularProvider`, `SPTheme` (`sp_theme`), `SPHeaderFooter` (`sp_header_footer`), `SPMenu` (`sp_instance_menu`), `SPPageRouteMap` |
| Service Catalog | `CatalogItem` (`sc_cat_item`), `CatalogItemRecordProducer` (`sc_cat_item_producer`), `VariableSet` (`item_option_new_set`), `CatalogClientScript` (`catalog_script_client`), `CatalogUiPolicy` (`catalog_ui_policy`), and the variable types |
| Data model | `Table` (`sys_db_object`), the column functions, `ChoiceSet` (`sys_choice_set`), `DatabaseView` (`sys_db_view`), `DataLookup` (`dl_definition`), `DataPolicy`, `ImportSet` (`sys_transform_map`), `Record`, `StateModel` |
| Server logic | `BusinessRule`, `ScriptInclude`, `ScriptAction`, `ScheduledScript`, `Property` (`sys_properties`), `SLA` (`contract_sla`) |
| Security | `Acl` (`sys_security_acl`), `Role` (`sys_user_role`), `CrossScopePrivilege`, `UserCriteria` (`user_criteria`) |
| Integration | `RestApi` (`sys_ws_definition`), `RestMessage` (`sys_rest_message`), `GraphQLApi` (`sys_graphql_schema`), `Alias` (`sys_alias`), `AliasTemplate` (`sys_alias_templates`), `RetryPolicy` (`sys_retry_policy`) |
| Notifications | `EmailNotification`, `InboundEmailAction` |
| Automation, from `@servicenow/sdk/automation` | `Flow` (`sys_hub_flow`), `Subflow`, `Action`, `FlowStage`, the `wfa` namespace, `Playbook` (`sys_pd_process_definition`) |
| Artificial intelligence | `AiAgent`, `AiAgenticWorkflow`, `NowAssistSkillConfig` |
| Tests and checks | `Test` (`sys_atf_test`), `TestSuite` (`sys_atf_test_suite`), the Instance Scan checks, `Assessment` (`asmt_metric_type`), `RiskAssessment` (`change_risk_asmt`) |

Each function has a build plugin. A record with no plugin of its own goes to the generic `RecordPlugin`. That plugin serves `Record({ table, data })`. [SDK] The build code holds a plugin list with `UxListMenuConfigPlugin`, `WorkspacePlugin`, `DashboardPlugin` and `ApplicabilityPlugin` in that order. [SDK]

### 13.1.6 Three command line tools with similar names

ServiceNow has three command line tools for developers. They are easy to mix up. Only `now-sdk` is the subject of this chapter. Chapter 12 covers the other two.

| Tool | npm package | What it builds | Evidence |
|---|---|---|---|
| `now-sdk` | `@servicenow/sdk`. The npm registry showed version 4.14.3 on 2026-11-27. | A whole application from Fluent source | [SDK] [NPM] |
| `now-cli` | `@servicenow/cli`. The npm registry showed version 30.2.0 on 2026-11-27. | A custom component for UI Builder | [NPM] |
| `snc` | none. It is a program from the ServiceNow Store. The GitHub repository `ServiceNow/servicenow-cli` gives another download. | Nothing by itself. It runs extensions. | [GH] [DOC] |

`snc ui-component` is not a third build tool. It is the package `@servicenow/cli`, which `snc` runs as an extension. [NPM] In version 30.2.0 the commands `now-cli login` and `now-cli logout` only print a notice. The notice says the login command is deprecated. It tells the developer to use `snc` profiles. [NPM]

The two build tools differ in every step that matters for a generated record.

| Topic | `now-sdk` | `now-cli` or `snc ui-component` | Evidence |
|---|---|---|---|
| What goes to the instance | One application package | Single rows, through the Table API, the attachment API and `/api/now/appcreator` | [TEST] [NPM] |
| How a row gets its sys_id | The build gives each `Now.ID` name a sys_id in `keys.ts`. | The tool computes each sys_id as an md5 hash of a text that holds the component tag. | [TEST] [NPM] |
| Update set | The install writes none. | The `deploy` command makes no update set call. The instance still records the writes in a `Default` update set of the new application. The command `generate-update-set` writes an update set file for transport. | [TEST] [NPM] |
| Rollback | The install writes a `sys_rollback_context` row. | None. The tool logs each failed row and continues. | [TEST] [NPM] |
| Where the login lives | `~/.now-sdk/credentials.enc` | The operating system keychain up to version 24.0.1. A `snc` profile for later versions. `snc` keeps the password in the operating system keychain. | [SDK] [NPM] [TEST] |
| Scope name | Length 4 to 18 | At most 18 characters | [SDK] [NPM] |
| Vendor prefix | The author reads `glide.appcreator.company.code`. | The tool reads `glide.appcreator.company.code`. | [SDK] [NPM] |
| Tables it can write | Any table, through `Record()` | A fixed list of component tables | [TEST] [NPM] |

One rule follows for a project that uses both tools. Do not deploy a component with `now-cli deploy --force` into the scope of a Fluent application. With `--force`, the tool deletes rows in the target scope that are not part of the component build. The list of tables for that delete step holds `sys_ux_macroponent`. [NPM] A UI Builder page is a `sys_ux_macroponent` row. The "Record Default" page of a Fluent workspace is one too. So the delete step removes these pages. We read this from the package source of version 24.0.1. A test with version 30.2.0 proved the delete in a component scope, with decoy rows and with a live page variant. [TEST] The test did not use a Fluent application. Give each custom component its own scope.

The SDK has no command that builds a UI Builder component. [SDK] The `now-cli` package has no command that reads Fluent. [NPM] The two tools meet only on the instance.

## 13.2 A Fluent project

### 13.2.1 Folders and files

The table shows the default folders. Each one is a key in `now.config.json`. [SDK]

| Key in `now.config.json` | Default | What it holds |
|---|---|---|
| `fluentDir` | `src/fluent` | The `.now.ts` files |
| `generatedDir` | `generated` (inside `fluentDir`) | `keys.ts` and the output of `now-sdk transform` |
| `clientDir` | `src/client` | Client files for UI Pages. An empty value turns the client build off. |
| `serverModulesDir` | `src/server` | Server JavaScript modules. The build writes them to `sys_module`. |
| `metadataDir` | `metadata` | XML record files. The files stand in `<metadataDir>/update/`, and the build copies them into the package unchanged (test OPS-1, 13.10.5). [TEST] |
| `appOutputDir` | `dist/app` | The built application |
| `packOutputDir` | `target` | The zip file for the install |
| `staticContent.buildDir` | `dist/static` | The output of the client build |

The SDK guide suggests these files for a workspace. [SDK]

```
src/fluent/workspaces/<name>/workspace.now.ts
src/fluent/workspaces/<name>/list-menu.now.ts
src/fluent/workspaces/<name>/dashboard.now.ts
```

![The path from Fluent source to records on the instance](../diagrams/ch13-build-flow.svg)

### 13.2.2 `now.config.json`: scope and scopeId

`now.config.json` is the settings file at the project root. It has two required keys: `scope` and `scopeId`. [SDK] It does not hold the instance address. The `auth` command holds that. [SDK]

| Key | Type | Rule | Evidence |
|---|---|---|---|
| `scope` | string | Pattern `^((x\|sn)_[a-z0-9_]+\|global)$`. Length 4 to 18. | [SDK] |
| `scopeId` | string | Pattern `^([0-9a-f]{32}\|global$)` in the document. The schema in the build code allows upper-case letters too. | [SDK] |
| `name` | string | Length 3 to 100. The application name. | [SDK] |
| `type` | string | `"package"` is the default and the only documented value. The build code also knows `"configuration"`. | [SDK] |

A scope is the name space of an application. `scope` is the scope string, such as `x_906694_uibm_a`. `scopeId` is the sys_id of the application record in `sys_app`. [TEST]

The scope string of a customer application has the form `x_<vendor prefix>_<app name>`. The vendor prefix comes from the system property `glide.appcreator.company.code`. [SDK] On dev435256 that property holds `906694`. [TEST]

`now-sdk init` does not look up the vendor prefix. It does not check if the scope name is free. The SDK tells the author to query `sys_properties` and `sys_scope` first. [SDK] One video gives the same warning: "if your application is not getting deployed, 100% the scope is wrong". [VID vCVSGu9SQ2E 5:41]

Our test used these two files. [TEST]

```json
{
    "scope": "x_906694_uibm_a",
    "scopeId": "6388e0404f5e45199962da3ba184869c",
    "name": "UIBM Scope Test A",
    "tsconfigPath": "./src/server/tsconfig.json"
}
```

```json
{
    "scope": "global",
    "scopeId": "e50fc91ae89342c9bb1e4b6cf36f6751",
    "name": "UIBM Scope Test B GlobalApp",
    "tsconfigPath": "./src/server/tsconfig.json"
}
```

### 13.2.3 Global apps

A Fluent project can be an application in global scope. The value is `"scope": "global"`. [SDK] [TEST]

The schema lets `scopeId` be a 32-character id or the word `global`. The documents do not say which one a global application needs. [SDK] Our test settled it. `now-sdk init --scopeName global` wrote a new 32-character `scopeId`. It did not write the word `global`. [TEST]

So a global application from the SDK is a named application. It has its own `sys_app` row. Its scope string is `global`. Chapter 14 covers this case in full.

One public GitHub project has the same form. Its `now.config.json` holds `"scope": "global"` and the 32-character `scopeId` `ecb9be4493450b5049a9fb47b503d678`. [GH]

| Fact about a global application | Value | Evidence |
|---|---|---|
| `sys_app.scope` | `global` | [TEST] |
| `sys_app.sys_id` | the `scopeId`, here `e50fc91ae89342c9bb1e4b6cf36f6751` | [TEST] |
| `packageResolverVersion` | "Must be 2.0.0+ for Global apps" | [SDK] |
| `sys_app.package_resolver_version` after the build | `2.0.0`. The build set it. We did not put it in `now.config.json`. | [TEST] |
| `sys_app.package_resolver_version` for the `x_` application | `1.0.0` | [TEST] |
| `sys_scope` and `sys_package` on each record | the application's sys_id, not `global` | [TEST] |

![The Custom Application form of "UIBM Scope Test B GlobalApp". Scope is `global` and read-only. Version is 0.0.1.](../images/req-ch13-04.jpg)

The SDK guide gives this command for a global application. [SDK]

```
now-sdk init --appName=example --packageName=example --scopeName=global --template=base
```

One SDK guide adds a limit. A project cannot be a set of changes inside another application's scope. The text is: "ServiceNow SDK projects must represent apps, not fragments." [SDK]

### 13.2.4 Name prefix rules

The build checks name prefixes for some record types. [SDK]

| Record type | Rule in an `x_` scope | Rule in `global` |
|---|---|---|
| `Table()` | The name must start with `<scope>_`. | The name must start with `u_`. |
| `DatabaseView()` | The name must start with `<scope>_`. | The name must start with `u_`. |
| Table augment columns | The column name must start with the scope prefix. | not stated |
| `Role()` | `x_scope.role_name` | not stated |
| `Property()` | The name must start with the scope. | `glide.*` properties have no prefix. |
| `UiPage()` | `endpoint` must start with `<scope>_`. | No prefix. |
| `UiMacro()` | Write the name with no prefix. The build makes `scoped_name`. | `scoped_name` is empty. |

The build applies no prefix rule to these values: `Workspace.path`, `Workspace.title`, `UxListMenuConfig.name`, `Applicability.name` and `Dashboard.name`. [SDK] Our test confirmed it. Both applications built with paths that have no prefix. [TEST]

The SDK does not check if a workspace path is unique on the instance. [SDK]

More prefix facts from the build code. [SDK]

- A table name holds only lower-case letters, digits and underscores. It ends in a letter or a digit.
- The `Table()` error text in an `x_` scope is "'name' property should start with scope prefix '<scope>_'".
- The `Table()` error text in `global` is "Global table 'name' property should start with custom prefix 'u_'".
- Scopes that start with `sn_` are exempt from the `Table()` prefix rule.
- A `UiMacro()` name with a scope prefix gives a warning in every scope that is not `global`.
- The build code treats a scope as a ServiceNow scope when it does not start with `x_` and is not `global`.
- The key `snManaged` is "not allowed for scopes starting with 'x_' or the 'global' scope".

### 13.2.5 Other keys

| Key | Default | Meaning | Evidence |
|---|---|---|---|
| `jsLevel` | `es_latest` | Also `helsinki_es5` or `traditional` | [SDK] |
| `tableOutputFormat` | `bootstrap` | Also `component` | [SDK] |
| `tsconfigPath` | none | The TypeScript settings file for server modules | [SDK] |
| `modulePaths` | none | Path mapping for modules. It cannot be set with `tsconfigPath`. | [SDK] |
| `defaultLanguage` | `en` | Language of built messages | [SDK] |
| `sourceMap` | `true` for ServiceNow scopes, else `false` | Writes `source-manifest.json` | [SDK] |
| `staticContent.paths` | `{ "src/client/*.html": "dist/static/*.html" }` | Maps a source HTML file to its built file | [SDK] |
| `staticContent.assets` | `{}` | More file patterns, each with a `publicPath` | [SDK] |
| `scripts` | none | Script names for `now-sdk run`. `prebuild` runs before the build. `postbuild` runs after it. | [SDK] |
| `taxonomy.mapping`, `taxonomy.fallbackFolderName` | fallback `other` | Folder for each table in the output of `transform` | [SDK] |
| `dependencies.<scope>.roles`, `.tables` | none | Records of other scopes that the project uses | [SDK] |
| `accessControls.*` | see the list below | Fields of the `sys_app` row | [SDK] |
| `applicationRuntimePolicy` | `none` | Also `tracking` or `enforcing` | [SDK] |
| `ignoreTransformTableList`, `excludeFilePatterns` | none | Filters for `transform` | [SDK] |
| `trustedModules` | `[]` | npm packages that may use Glide | [SDK] |
| `packageSourceCodeOnInstance` | `false` | Stores client source files on the instance. Only the build code names this key. | [SDK] |
| `menu`, `logo`, `guidedSetupGuid` | none | sys_ids for the application record | [SDK] |
| `description`, `active` | none | Fields of the application record | [SDK] |
| `packageResolverVersion` | `1.0.0` | The version of the module resolver. "Must be 2.0.0+ for Global apps". | [SDK] |
| `serverModulesIncludePatterns`, `serverModulesExcludePatterns` | TypeScript, JavaScript and JSON files; test files and `.d.ts` files are excluded | File patterns for server modules | [SDK] |
| `licensing` | none | `enforceLicense` (default `log`), `licensable`, `licenseCategory`, `licenseModel`, `subscriptionEntitlement` | [SDK] |
| `networkPolicies`, `performancePolicy`, `wildcardPolicy` | none | Runtime policy records: `sys_arp_network_policy`, `sys_app_resource_limit_template`, `sys_arp_segment_policy` | [SDK] |
| `linter.module.enabled` | `true` | Turns the module linter on | [SDK] |
| `npmUpdateCheck` | `10` | The settings reference gives no more detail in our notes. | [SDK] |
| `installedAsDependency` | `false` | The settings reference gives no more detail in our notes. | [SDK] |
| `typesDir` | `@types/servicenow` | Folder for downloaded type files. Only the dependencies guide names it. | [SDK] |
| `staticContentDir`, `staticContentPaths`, `tableDefaultLanguage` | none | Old names. The SDK moves `staticContentDir` to `staticContent.buildDir`. | [SDK] |

The `accessControls` keys are `canEditInStudio`, `hideOnUI`, `private`, `restrictTableAccess`, `runtimeAccessTracking`, `scopedAdministration`, `trackable`, `uninstallBlocked` and `userRole`. [SDK] The defaults are `true` for `canEditInStudio`, `false` for `hideOnUI` and `permissive` for `runtimeAccessTracking`. [SDK] Our installed applications show `can_edit_in_studio` = `true` and `runtime_access_tracking` = `permissive` on the instance. [TEST]

The `"configuration"` project type forbids several keys. The build message is: "A configuration project cannot include server module configuration or modify sys_app properties." [SDK] The 4.14.3 settings reference does not describe this type. [SDK]

The forbidden keys are `serverModulesDir`, `tsconfigPath`, `packageResolverVersion`, `serverModulesIncludePatterns`, `serverModulesExcludePatterns`, `transpiledSourceDir`, `modulePaths`, `licensing`, `accessControls`, `menu`, `logo`, `guidedSetupGuid`, `tableOutputFormat` and `installAs`. [SDK]

### 13.2.6 The keys file

The build writes `src/fluent/generated/keys.ts`. This file maps each `Now.ID` name to a table and a sys_id. [SDK] [TEST]

The SDK documents name three groups. [SDK]

| Group | What it holds |
|---|---|
| `explicit` | Records with a `Now.ID` name |
| `composite` | Records that the build finds by a key field, such as `sys_ui_page` by `endpoint` |
| `deleted` | Records that the build must delete |

An entry from our test: [TEST]

```ts
uibm_workspace: {
    table: 'sys_ux_page_registry'
    id: '4a8d8a1ea1ee461287561c172073c295'
}
```

Rules for the keys file. [SDK]

- Commit the file to source control.
- `now-sdk build --frozenKeys` fails when the build would change the file. The message is "Keys file is out-of-date. To update it, run the build again without frozen keys."
- A changed `Now.ID` name makes a new record. The old record stays on the instance with no source.
- A removed Fluent call with a kept entry makes a delete record. The next install deletes the row from the instance (test UIBT-226). [TEST]
- Records of other scopes never go into the file. Use `Now.ref()` for them.

Our test shows the delete case. We removed the template file `src/server/script.ts`. The keys file then held the entry `src_server_script_ts` in the `explicit` group, with `deleted: true`. The build wrote one XML file to the folder `author_elective_update`. [TEST] That file holds only the keys of the record. Its record element has `action="DELETE"`. [TEST] The full path of the folder is `dist/app/author_elective_update/`.

```xml
<record_update table="sys_module">
  <sys_module action="DELETE" apply_defaults="true">
    <sys_id>e5f1db86db41401592ba1a86cd116683</sys_id>
    <sys_scope display_value="x_906694_uibm_a">6388e0404f5e45199962da3ba184869c</sys_scope>
    <sys_update_name>sys_module_e5f1db86db41401592ba1a86cd116683</sys_update_name>
  </sys_module>
</record_update>
```

The keys file also held two entries that our source did not write: `bom_json` and `package_json`. Both are in the `explicit` group, with the table `sys_module`. [TEST]

Test UIBT-226 ran the delete to the end. [TEST] Six `Record()` calls were removed from the source of the app "UIBM T226 Fluent 3". The build wrote six `DELETE` files into `dist/app/author_elective_update/`. The install deleted the four rows that existed. Each deleted row got a `sys_metadata_delete` row, with `sys_db_object`, `sys_update_name` and `sys_name` filled. A `DELETE` file for a row that the instance never stored gave no error. Every later build writes the same `DELETE` files again, because the key stays in `keys.ts` under `deleted`. [TEST] So a removed call is a delete on the instance. Check the folder before each install: each `DELETE` file must name a row of your own app.

Test OPS-1 (2026-12-24, SDK 4.14.3) saw the same delete in a large app. [TEST] Two `sys_ux_client_script` rows, `shift_alt_close` and `shift_alt_add`, left the source. The next install deleted them, and `sys_metadata_delete` shows both.

A file in `author_elective_update` is not always a delete. A build of that app wrote 12 files `sys_choice_<table>_<field>.xml` there, one for each choice column. All 12 had `action="INSERT_OR_UPDATE"`. [TEST] So read the action, not the number of files. Search all of `dist/app`:

```bash
grep -rl 'action="DELETE"' dist/app
```

For a workspace, the keys file holds the `sys_ux_page_registry` sys_id under the workspace `$id`. It holds the 22 child records under their generated names. [SDK] [TEST]

**A 32-hex key fixes the sys_id.** `$id: Now.ID['<32 hex characters>']` makes a row with exactly that sys_id (test UIBT-80). [TEST] The `keys.ts` entry then holds the same 32 characters as the key and as `id`. [TEST] So the author knows the sys_id before the build. JSON in one row can then name another row.

`Workspace()` accepts such a `$id` too. The `sys_ux_page_registry` row got that sys_id (test UIBT-82). [TEST] The 22 child rows still got generated sys_ids. Their keys start with the 32 characters, such as `992d070d…_sys_ux_app_config_workspace`. [TEST]

The SDK document `docs/fluent/now-id-guide.md` forbids this form. It says: "Never invent or generate a sys_id value". [SDK] The build does not check it. [TEST]

**Never copy `keys.ts` from another project.** In test UIBT-80 the first build ran with a copied `keys.ts`. The build wrote 40 files with `action="DELETE"` into `dist/app/author_elective_update`. They named the rows of the other project. The build also used two `sys_module` sys_ids of that project again. [TEST] We saw this before any install. We deleted `keys.ts`, `dist`, `.now` and `target`. The next build made a new `keys.ts`. [TEST] So a copied project must get a new `keys.ts` from its own build.

## 13.3 CLI commands

The research did not run `--help`. The flags below come from the SDK documents and the example projects. The documents say `now-sdk <command> --help` shows the rest. [SDK] The global flags are `--help`, `--version` and `--debug`. [SDK]

| Command | What it does | Flags that the sources show |
|---|---|---|
| `init` | Makes a new project in the current folder. | `--appName`, `--packageName`, `--scopeName`, `--template`, `--from <sys_id or path>`, `--auth <alias>` |
| `auth` | Stores the login for an instance under an alias. | `--add <url>`, `--type basic\|oauth`, `--alias`, `--username`, `--password-stdin`, `--list`, `--use <alias>`, `--delete all`, `--print [alias] --format headers\|bearer\|env` |
| `build` | Compiles Fluent and runs the client build. | `--frozenKeys`, `--sourceMap` |
| `install` | Sends the last build to the instance. | `--auth <alias>`, `--reinstall` |
| `transform` | Turns XML records into Fluent source. | `--from <file or folder>`, `--table`, `--id` |
| `download` | "Download specific records or update sets from an instance." | none shown |
| `query` | Reads rows through the Table API. | `-q`, `--limit`, `--offset`, `-f`, `--display-value`, `--exclude-reference-link`, `--no-count`, `--view`, `-o json\|raw`, `-s`, `-a`, `--timeout`, `--query-category`, `--query-no-domain` |
| `dependencies` | Downloads type files for tables, roles and flow parts. | `--type-defs-only`, `--fluent-only`, `--add <table or alias> <sys_id> --scope <scope>`, `--auth` |
| `clean` | "Remove build output and cached artifacts." | none shown |
| `pack` | Makes the zip file with XML and `package_inventory.csv`. | none shown |
| `explain` | Reads the documents inside the installed package. | `--format=raw`, `--list`, `--peek`, `--range` |
| `exec` | Runs a server script on the instance. | `--file`, `--scope`, `--auth`, `--reason`, `--record-for-rollback`, `--no-record-for-rollback`, `--timeout`, `--output`, `--select`, `--server-logs` |
| `cicd` | Calls the `sn_cicd` REST API. | `testsuite run --test-suite-name`, `test run`, `publish`, `install`, `rollback`, `--app-sys-id`, `--app-version`, `--wait`, `--select` |
| `run <name>` | Runs a project script, such as `now.dev.mjs` for `run dev`. | none |

Notes on single commands.

**`init`.** With no flags it asks questions. One video shows the questions: template, application name, package name, scoped or global, and scope name. [VID 4XeFxgD5ULA 12:47] Our test used these commands. [TEST]

```
now-sdk init --appName "UIBM Scope Test A" --packageName uibm-scope-a --scopeName x_906694_uibm_a --template typescript.basic -a pdi
now-sdk init --appName "UIBM Scope Test B GlobalApp" --packageName uibm-scope-b --scopeName global --template typescript.basic -a pdi
```

`init` wrote nothing to the instance. [TEST]

The build code holds these template names. [SDK]

| Template | Description in the build code |
|---|---|
| `base` | "An empty NowSDK application with only the necessary boilerplate" |
| `configuration` | "An empty NowSDK configuration project for creating modifications to existing records" |
| `inplace-conversion` | Sets `metadataDir` to a plugin folder |
| `build-agent.react` | A React template for the Build Agent |
| `javascript.basic`, `typescript.basic` | Basic application |
| `javascript.react`, `typescript.react` | "A fullstack incident response application using NowSDK, React, and JavaScript/TypeScript" |
| `typescript.vue` | A Vue application |
| `javascript.aiux`, `javascript.aiux-extension` | Applications for another framework with `sys_aix_*` tables |
| `partial.*` | Parts for an existing project, such as `partial.typescript.react` |

All templates allow a global application, except the two `aiux` ones. [SDK]

`init` makes the project in the current folder. It makes no sub-folder. [SDK] The flag `--from` takes the sys_id of a `sys_app` record or the path of a repository. It pulls an existing application as XML into the `metadata` folder. [SDK]

**`auth`.** The SDK stores logins in `~/.now-sdk/credentials.enc`. The operating system keychain holds the key. [SDK] With basic login and multi-factor authentication, the command asks for a 6-digit code. It allows 3 tries. It asks only when a person runs the command. [SDK] `--password-stdin` works only with basic login. `--list` marks the default alias with `*`. [SDK]

**`build`.** The build runs the client build first. Then it compiles Fluent to XML and writes `keys.ts`. It writes the application to `dist/app` and a zip to `target`. [SDK] [TEST] Our build put each record in one file named `<table>_<sys_id>.xml` in `dist/app/update`. The `sys_app` record went to `dist/app/scope`. [TEST]

The build also wrote `dist/app/package_inventory.csv`. The file starts with four header lines. Each later line holds a file path, a semicolon and a hash. [TEST] The pack document calls the file a "SHA-256 manifest". [SDK]

| Header line | Application A | Application B |
|---|---|---|
| `#build=` | `x_906694_uibm_a` | `e50fc91ae89342c9bb1e4b6cf36f6751` |
| `#appVersion=` | `0.0.1` | `0.0.1` |
| `#type=` | `scoped` | `global` |
| `#version=` | `1.0.0` | `1.0.0` |

The zip files in `target` had the names `uibm_scope_a_0_0_1.zip` and `uibm_scope_b_0_0_1.zip`. [TEST]

The build wrote script fields and JSON fields as plain element text. The built files of our first test hold no CDATA sections. [TEST] That is true only for inline strings. Test UIBT-80 shows two forms. [TEST]

| Source form | Built XML | On the instance |
|---|---|---|
| Inline template string | Plain element text, with no CDATA section. `<`, `>` and `&` become entities. | The same text as the source |
| `Now.include('./file.json')` or `Now.include('./file.client.js')` | A CDATA section | The same text as the file |

`Now.include()` works for a `.json` file and for a `.client.js` file in a `Record()` data field. [TEST] In an inline template string, `\\` gives one backslash and `\${` gives `${` (test UIBT-81). [TEST]

The build also runs the TypeScript check. It treats an unused name as an error. An unused import stopped the build with the error TS6133 (test UIBT-81). [TEST]

**`install`.** The output of our install: [TEST]

```
[now-sdk] Starting installation with SDK 4.14.3...
[now-sdk] Rollback (undo installation): https://dev435256.service-now.com/sys_rollback_context.do?sys_id=5942f0b183f01310d6401665eeaad338
[now-sdk] Installation completed. Access the application at: https://dev435256.service-now.com/sys_app.do?sys_id=6388e0404f5e45199962da3ba184869c
```

The documents name `now-sdk deploy` once in running text. In all other places `deploy` is only the name of an npm script. [SDK] `now-sdk deploy` is an alias of `now-sdk install` (test UIBT-132). [TEST] The help of the tool lists `install` with the note `[aliases: deploy]`. `npx now-sdk deploy --help` prints the help of `install`. The test did not run `deploy` against the instance.

A second install acts in two ways (test UIBT-132). [TEST]

- When the source equals the instance, the install changes nothing. All 53 `sys_metadata` rows of the test application kept `sys_mod_count`, `sys_updated_on` and `sys_updated_by`. The 7 `sys_update_xml` rows of the application stayed.
- When a field on the instance differs, the install overwrites it with the source value. It gives no warning.
- The overwrite does not change `sys_mod_count` or `sys_updated_on` of the row. So these two fields do not show that an install changed a row.
- The install keeps the `sys_update_xml` row of the earlier change on the instance.
- The install leaves alone a field that the source does not set. Examples are `sys_ux_page_property.required_translations` and `sys_ux_page_property.unique_name`. This is true for a field that only a business rule fills. A field with a dictionary default gets that default at install (test UIBT-226). [TEST]

So an install is not a merge. Run `now-sdk transform` first when someone changed the application on the instance. Section 13.20 lists this trap with the others.

Test T11/C of prompt v1.0 (2026-11-29) confirmed both points on a real change. [TEST] The change added a third button and a script to the page of test T2/C. It used the same project, with the same `scopeId` and the same `keys.ts`, and it did not run `new-scope-id`.

- The install updated the T2 rows in place. It made no second application. `sys_metadata` of the scope went from 15 to 16 rows (the new script).
- The page content changed in exactly the three fields of the change. But `sys_updated_on` and `sys_mod_count` of the page did not move. The scoped page has no `sys_update_xml` row.
- The other T2 rows were written again with the same values. No field changed, not even `sys_updated_on`.
- Test PV110-T11 (2026-12-24) saw the same with one new `Record()`: exactly one new entry in `keys.ts` and one new row in `sys_metadata`. The ACL role row kept its sys_id. [TEST]

So on the Fluent path no time stamp and no update set row shows that someone changed a page since the last install. Only `transform` or a compare of the fields can show it. The detail is in `tests/prompt-v1/T11/C/result.md`.

The SDK guide names `now-sdk install --reinstall`. It says the command "produces a clean installation". It uninstalls the application first. For a scoped application, that removes the tables of the application and all their rows. [SDK] Our test did not use `--reinstall`. [TEST]

**`transform`.** With `--from`, the command converts XML files to Fluent. It writes the output to `generatedDir`. It removes the XML file when the conversion works. [SDK] With no `--from`, it pulls changes from the instance into the `.now.ts` files. That second form overwrites local changes. [SDK] The documents call it "the CLI equivalent of the Sync action in the ServiceNow IDE". [SDK] When a record exists as both Fluent and XML, the build uses the XML. [SDK]

Test UIBT-83 ran the form with no `--from` twice. [TEST]

- A run with no change on the instance still edits the source files. It keeps every template string, every `Now.include`, every constant and every comment. It adds the fields that the instance filled. [TEST]
- On page properties and screens it added `sys_domain: 'global'` and `sys_domain_path: '/'`. [TEST]
- On `sys_ux_macroponent` it added seven empty fields: `associated_types`, `component_dependencies`, `da_relay_models`, `dispatched_events`, `handled_events`, `interfaces` and `macroponent_dependencies`. [TEST]
- It added `sys_name` on the client script and on the data broker. It added `batch_exclude: 'false'` on the data broker. It added `localOrExisting: 'Existing'` on the data broker `Acl()`. [TEST]
- `keys.ts` did not change at `transform`. The next build added the keys of the new rows. [TEST]

Test T11/C of prompt v1.0 (2026-11-29) saw the same additions on a page that nobody had changed: `sys_domain` and `sys_domain_path` on three rows, the seven empty page fields and `sys_name` on the client scripts (`tests/prompt-v1/T11/C/result.md`). [TEST] So a check "did anyone change the page" must not stop on a non-empty difference. Compare only the fields that the source sets, and treat empty values, `sys_domain`, `sys_domain_path` and `sys_name` as noise. Run `transform` in a copy of the project, because it rewrites the source in place.

Section 13.18.10 shows what the command wrote after a change on the instance.

`transform` can write a source that does not build (tests UIBT-132 and UIBT-153). [TEST] Two runs in the project `tests/uibt/fluent-app2` gave two build errors of the kind TS2561.

- `transform` wrote the key `override_word_wrap_user_pref` into a `UxListMenuConfig()` list. The type knows only `overrideWordWrapUserPref`. Section 13.5.3 has the detail.
- `transform` copied a `Record()` row of `sys_ux_list` into the `UxListMenuConfig()` call as a new list entry. It kept the `Record()` call too. The copy holds the audience with the key `role_names`. The type knows only `roleNames`.
- The copy has no `hide_context_actions`. It has `hideCheckboxHover: true` and `hideDragAndDrop: true`, which the source did not hold.
- `transform` also formats files again that it has no reason to change. One example is `src/client/app.ts`.
- `transform` with no `--from` leaves an XML file in the `metadata` folder in place. It writes no Fluent for it.

So build the project after every `transform`, and read the difference before an install. In the tests we put the file `t132.now.ts` back by hand before each build.

**`query`.** The command only reads. Its answer has the form `{ok, hasMore, nextOffset, records}`. [SDK] The defaults are `--limit` 100, `--offset` 0, `--display-value` false and `--timeout` 30000. [SDK] The skill file in the `ServiceNow/sdk` repository says `query` exists from SDK 4.8.0. [GH] This monograph used it for every read on dev435256. `-q` is mandatory: the CLI refuses a query command without it (test PV110-T13). [TEST]

**`dependencies`.** The command writes type files to the folder `@types/servicenow`. `--add` takes a table or one of these aliases: `tables`, `roles`, `automation.actions`, `automation.triggers` and `automation.subflows`. [SDK] The guide warns against `--add tables '*' --scope global`. [SDK]

**`explain`.** The skill file in the `ServiceNow/sdk` repository says `explain` exists from SDK 4.6.0. It says the search by phrase exists from 4.14.1. [GH]

**`exec`.** The command runs a script in the same way as the "Scripts - Background" page. The default scope is the scope of the project. The application must be on the instance. The command prints links to `sys_script_execution_history.do` and `sys_rollback_context.do`. [SDK] This monograph did not use `exec`.

**`run`.** `now-sdk run <name>` runs the file `now.<name>.mjs` or the key `scripts.<name>`. [SDK]

**`cicd` and CI.** The documents say: "Do not use `now-sdk install` from CI to deploy to production instances". They tell the author to use the application repository through `cicd publish` and `cicd install`. [SDK]

The environment variables for an install with no user present are these. [SDK]

| Variable | Value |
|---|---|
| `SN_SDK_NODE_ENV` | `SN_SDK_CI_INSTALL` |
| `SN_SDK_AUTH_TYPE` | `oauth` or `basic` |
| `SN_SDK_INSTANCE_URL` | the instance address |
| `SN_SDK_OAUTH_CLIENT_ID`, `SN_SDK_OAUTH_CLIENT_SECRET` | for `oauth` |
| `SN_SDK_USER`, `SN_SDK_USER_PWD` | for `basic` |

The documents name more variables: `SN_SDK_SESSION_TOKEN`, `SN_SDK_SESSION_COOKIE`, `SN_SDK_SESSION_BEARER_TOKEN`, `SN_SDK_KEY_SOURCE` (`keyring` or `env`), `SN_SDK_ENCRYPTION_KEY` and `SN_SDK_CREDENTIALS_DIR`. [SDK]

The OAuth login uses the client credentials grant at `<instance>/oauth_token.do`. It needs the system property `glide.oauth.inbound.client.credential.grant_type.enabled` set to `true`. The service user needs the `admin` role and `Identity Type = Human`. [SDK]

The order of work in the documents is `init`, `npm install`, `auth`, write Fluent, `build`, `install`. The documents say not to install right after `init`. [SDK]

## 13.4 `Workspace()`

`Workspace(config)` makes a workspace. The SDK document calls a workspace "a configurable agent or admin experience in ServiceNow's unified navigation framework (`sys_ux_page_registry`)." [SDK]

An experience is one `sys_ux_page_registry` row. Chapter 3 covers that table.

### 13.4.1 Properties

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | `string \| number \| ExplicitKey<string>` | yes | none | sys_id of the `sys_ux_page_registry` row. Also the start of each child id. |
| `title` | `string` | yes | none | `sys_ux_page_registry.title` and `sys_ux_app_config.name` |
| `path` | `string` | yes | none | `sys_ux_page_registry.path` |
| `landingPath` | `string` | no | `'home'` | `sys_ux_app_config.landing_path` |
| `active` | `boolean` | no | `true` | `sys_ux_page_registry.active` only |
| `order` | `number` | no | `1000` | `sys_ux_registry_m2m_category.order` |
| `listConfig` | `string \| UxListMenuConfig` | no | `'d305c0a873601010a0a79329faf6a7cb'` | `sys_ux_page_property.value` of the row named `listConfigId` |
| `tables` | array of table names | no | none | JSON in `sys_ux_page_property.value` of the row named `chrome_tab` |
| `defaultRecordOverrides` | `Record<string, Record<string, unknown>>` | no | `{}` | Field values that replace the generated ones |
| `$meta.installMethod` | `'first install' \| 'demo' \| 'once'` | no | none | The output folder |

All rows in this table have the evidence [SDK]. Our test confirmed `title`, `path`, `listConfig` and `tables` in the built XML. It also confirmed the defaults `home` for `landingPath` and `1000` for `order`. [TEST]

Notes.

- `active: false` sets only `sys_ux_page_registry.active`. The build always writes `sys_ux_app_config.active` as `true`. [SDK]
- The default of `listConfig` is a fixed sys_id. On dev435256 that sys_id is the `sys_ux_list_menu_config` row with the name "Default", in Global. [PDI]
- A `listConfig` string goes into the `listConfigId` row as written. One GitHub test project passes `listConfig: 'abc123'`. [GH]
- The build reads `tables` as an array and has no default for it. Every example in the documents passes `tables`. [SDK] One GitHub test project passes `tables: []`. [GH]
- A `Workspace()` call with no `tables` fails without a clear sign (test UIBT-132). [TEST] The type check passes, because the 4.14.3 type marks `tables` as optional. The build then prints the error below. After that it prints `Build completed successfully`. The exit code is 0.
- The package then holds the other rows and no row of the workspace. It has no `sys_ux_page_registry` row, no `sys_ux_app_config` row and no page. A `Record()` page property that names the workspace is still written. Its `page` value points to nothing. [TEST]
- An install of that package gives an application with no workspace. So always pass `tables`. The value `[]` is enough: the build is clean, writes the 23 rows, and the workspace opens. [TEST]

```
ERROR: Plugin "WorkspacePlugin" failed to transform "CallExpressionShape" shape into record (...): Failed to cast UndefinedShape to ArrayShape
```

- The 4.13.3 type file holds a property `additionalRecords` inside a comment. The property is not available. [SDK]
- One guide example passes `tables: ['alm_asset', 'cmdb_ci', 'user']`. `user` is not a platform table name. It may be an error in the document. [UNSURE]

### 13.4.2 The 23 records

One `Workspace()` call makes 23 records. [SDK] [TEST]

| Table | Rows | Key name ending in `keys.ts` |
|---|---|---|
| `sys_ux_page_registry` | 1 | the `$id` itself |
| `sys_ux_app_config` | 1 | `_sys_ux_app_config_workspace` |
| `sys_ux_registry_m2m_category` | 1 | `_sys_ux_registry_m2m_category_unifiedNav` |
| `sys_ux_page_property` | 7 | `_sys_ux_page_property_<property name>` |
| `sys_ux_screen_type` | 4 | `_sys_ux_screen_type_<page key>` |
| `sys_ux_app_route` | 4 | `_sys_ux_app_route_<page key>` |
| `sys_ux_screen` | 4 | `_sys_ux_screen_<page key>` |
| `sys_ux_macroponent` | 1 | `_sys_ux_macroponent_record` |

The build makes each child id as `<workspace $id>_<table>_<suffix>`. [SDK] Our keys file shows the rule. The workspace `$id` was `uibm_workspace`. One child key was `uibm_workspace_sys_ux_app_config_workspace`. [TEST]

The four page keys are `home`, `list`, `record` and `simple-list`. [SDK] [TEST]

The next sections give every field of every generated record.

### 13.4.3 `sys_ux_app_config`

`sys_ux_app_config` is the UX app configuration record. It joins the routes and the screens of one experience.

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_app_config.name` | the `title` | [SDK] [TEST] |
| `sys_ux_app_config.landing_path` | the `landingPath`, default `home` | [SDK] [TEST] |
| `sys_ux_app_config.active` | `true` | [SDK] [TEST] |
| `sys_ux_app_config.description` | `Workspace created by Fluent` | [SDK] [TEST] |
| `sys_ux_app_config.custom_icon` | empty | [SDK] [TEST] |
| `sys_ux_app_config.icon` | empty | [SDK] [TEST] |
| `sys_ux_app_config.disable_auto_reflow` | `false` | [SDK] [TEST] |
| `sys_ux_app_config.encode_query_string` | `false` | [SDK] [TEST] |

### 13.4.4 `sys_ux_page_registry`

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_page_registry.title` | the `title` | [SDK] [TEST] |
| `sys_ux_page_registry.path` | the `path` | [SDK] [TEST] |
| `sys_ux_page_registry.active` | the `active`, default `true` | [SDK] [TEST] |
| `sys_ux_page_registry.admin_panel` | sys_id of the `sys_ux_app_config` row | [SDK] [TEST] |
| `sys_ux_page_registry.admin_panel_table` | `sys_ux_app_config` | [SDK] [TEST] |
| `sys_ux_page_registry.root_macroponent` | `c276387cc331101080d6d3658940ddd2` | [SDK] [TEST] |
| `sys_ux_page_registry.parent_app` | `c86a62e2c7022010099a308dc7c26022` | [SDK] [TEST] |
| `sys_ux_page_registry.page` | empty | [SDK] [TEST] |
| `sys_ux_page_registry.auth_routes` | empty | [SDK] [TEST] |

The two fixed sys_ids are platform records. `c276387cc331101080d6d3658940ddd2` is the macroponent "Workspace App Shell". Its `sys_ux_macroponent.category` is `chrome`. [PDI] `c86a62e2c7022010099a308dc7c26022` is a `sys_ux_app` row with the name "Unified Navigation app shell". [PDI] [TEST]

The built XML file for our test workspace: [TEST]

```xml
<?xml version="1.0"?>
<record_update table="sys_ux_page_registry">
  <sys_ux_page_registry action="INSERT_OR_UPDATE" apply_defaults="true">
    <sys_id>4a8d8a1ea1ee461287561c172073c295</sys_id>
    <sys_scope display_value="x_906694_uibm_a">6388e0404f5e45199962da3ba184869c</sys_scope>
    <sys_update_name>sys_ux_page_registry_4a8d8a1ea1ee461287561c172073c295</sys_update_name>
    <active>true</active>
    <admin_panel>3e2b5a674b144faa9aa19c4637a94021</admin_panel>
    <admin_panel_table>sys_ux_app_config</admin_panel_table>
    <auth_routes/>
    <page/>
    <parent_app>c86a62e2c7022010099a308dc7c26022</parent_app>
    <path>uibm-scoped</path>
    <root_macroponent>c276387cc331101080d6d3658940ddd2</root_macroponent>
    <title>UIBM Scoped WS</title>
  </sys_ux_page_registry>
</record_update>
```

Every built file has this shape. The root element is `record_update`. The record element has `action="INSERT_OR_UPDATE"` and `apply_defaults="true"`. The `sys_scope` element holds the `scopeId` and shows the scope string. [TEST]

### 13.4.5 `sys_ux_registry_m2m_category`

This row puts the experience into the "Workspaces" group of the Unified Navigation menu. [SDK]

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_registry_m2m_category.experience_category` | `afb4e3e173322010f0ca1e666bf6a726`. The build code names this constant `WORKSPACE`. | [SDK] [TEST] |
| `sys_ux_registry_m2m_category.order` | the `order`, default `1000` | [SDK] [TEST] |
| `sys_ux_registry_m2m_category.page_registry` | sys_id of the `sys_ux_page_registry` row | [SDK] [TEST] |

On dev435256 the `sys_ux_experience_category` row `afb4e3e173322010f0ca1e666bf6a726` has the name "Workspace". [PDI]

### 13.4.6 The seven `sys_ux_page_property` rows

A page property is a named setting of an experience. The table is `sys_ux_page_property`.

Each of the seven rows has these fields. [SDK] [TEST]

| Field | Value |
|---|---|
| `sys_ux_page_property.name` | the property name |
| `sys_ux_page_property.suffix` | the same text as `name` |
| `sys_ux_page_property.description` | empty |
| `sys_ux_page_property.route` | empty |
| `sys_ux_page_property.page` | sys_id of the `sys_ux_page_registry` row |
| `sys_ux_page_property.type` | `json` or `string` |
| `sys_ux_page_property.value` | see the next table |

| `name` | `type` | `value` | Evidence |
|---|---|---|---|
| `chrome_toolbar` | `json` | A list with two items: Home and List. See below. | [SDK] |
| `chrome_tab` | `json` | Made from `tables`. See 13.4.7. | [SDK] |
| `chrome_header` | `json` | A fixed object. See below. | [SDK] |
| `chrome_footer` | `json` | A fixed object. See below. | [SDK] |
| `view` | `string` | `workspace-<sys_id of the sys_ux_app_config row>` | [SDK] [TEST] |
| `wbApplicabilityConfigId` | `string` | sys_id of the `sys_ux_app_config` row | [SDK] [TEST] |
| `listConfigId` | `string` | the `listConfig`, or the default sys_id | [SDK] [TEST] |

In our test the `view` row held `workspace-3e2b5a674b144faa9aa19c4637a94021`. The `wbApplicabilityConfigId` row held `3e2b5a674b144faa9aa19c4637a94021`. That sys_id is the `sys_ux_app_config` row of the same application. [TEST]

The `listConfigId` row held `b6e997f62e0f4314a7cbb0de7214f512`. That sys_id is the `sys_ux_list_menu_config` row from the same source file. [TEST]

The value of `chrome_toolbar`: [SDK]

```json
[
  {
    "id": "home",
    "label": { "translatable": true, "message": "Home" },
    "icon": "home-fill",
    "routeInfo": { "route": "home" },
    "group": "top",
    "order": 100,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {}
  },
  {
    "id": "list",
    "label": { "translatable": true, "message": "List" },
    "icon": "list-fill",
    "routeInfo": { "route": "list" },
    "group": "top",
    "order": 200,
    "badge": {}, "presence": {}, "availability": {}, "viewportInfo": {}
  }
]
```

The value of `chrome_header`: [SDK]

```json
{
  "privatePage": {
    "userPrefsEnabled": false,
    "searchEnabled": false,
    "currentScreenLinkConfiguration": {},
    "globalTools": { "collapsingMenuId": 0, "primaryItems": [], "secondaryItems": [] }
  },
  "publicPage": {
    "menuEnabled": false,
    "searchEnabled": false,
    "logoRoute": {},
    "actionButtons": []
  }
}
```

The value of `chrome_footer`: [SDK]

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

The build stores each JSON value as one line with no spaces. The examples above add line breaks for reading. [SDK]

UI Builder writes page properties in a different way. The comparison uses our UI Builder test and one public application that an author built in UI Builder. [TEST] [GH]

| Point | `Workspace()` | UI Builder |
|---|---|---|
| `sys_ux_page_property.suffix` | the same text as `name` on all 7 rows [TEST] | empty on the rows that the builder made in the public application [GH] |
| `sys_ux_page_property.unique_name` | empty after the install [TEST] | `<source>.<registry sys_id>.root.global.<name>`, where `<source>` is `sys_scope.source` (the scope string for an `x_` app) [TEST] [GH] [PDI] |
| `sys_ux_page_property.order` | not written [TEST] | `1000` [TEST] |
| `chrome_header` and `chrome_footer` | written at build time [TEST] | written when UI Builder first opens the experience [TEST] |
| `chrome_toolbar` | always written, with Home and List [SDK] | not written for a new experience [TEST]. In the public application the row has the time stamp of the side navigation step. [GH] |
| `view` and `wbApplicabilityConfigId` | always written [TEST] | not written for a new experience [TEST] |

Both forms of `suffix` exist on working experiences. We do not know what `suffix` does at run time. [UNSURE]

### 13.4.7 `tables` and the `chrome_tab` property

The build makes the `chrome_tab` value from `tables`. [SDK]

```json
{
  "contextual": ["record"],
  "newTabMenu": [
    {
      "label": { "translatable": true, "message": "New <table>" },
      "routeInfo": {
        "route": "record",
        "fields": { "table": "<table>", "sysId": "-1" },
        "multiInstField": "sysId"
      },
      "condition": { "tableDescription": { "table": "<table>", "canCreate": true } }
    }
  ],
  "maxMainTabLimit": 10,
  "maxTotalSubTabLimit": 30
}
```

Rules. [SDK]

- The build writes one `newTabMenu` item for each table. With `tables: []` the list is empty, the install is clean and the tab bar has no "+" (test PV110-T7). [TEST]
- The label is the table name, not the table label. `incident` gives "New incident".
- The limits are fixed: 10 main tabs and 30 sub-tabs.
- `tables` changes nothing else.

So `tables` only fills the "+" menu of the workspace tab bar.

Our test passed `tables: ['incident']`. The built `chrome_tab` row held this value. [TEST]

```json
{"contextual":["record"],"newTabMenu":[{"label":{"translatable":true,"message":"New incident"},"routeInfo":{"route":"record","fields":{"table":"incident","sysId":"-1"},"multiInstField":"sysId"},"condition":{"tableDescription":{"table":"incident","canCreate":true}}}],"maxMainTabLimit":10,"maxTotalSubTabLimit":30}
```

In the other direction, `transform` reads the table names from `newTabMenu[].routeInfo.fields.table`. [SDK]

### 13.4.8 The four pages

For each page the build makes one `sys_ux_screen_type` row, one `sys_ux_app_route` row and one `sys_ux_screen` row. [SDK] [TEST] A route is the URL part that selects a page. A screen is one variant of a page. A screen type joins a route to its screens. Chapter 3 covers these tables.

| Page key | Name of the three rows | `sys_ux_app_route.route_type` | `sys_ux_app_route.fields` | `sys_ux_app_route.optional_parameters` | `sys_ux_screen.macroponent` |
|---|---|---|---|---|---|
| `home` | `Dashboards Default` | `home` | empty | `sysId,edit,tabSysId,filter,element` | `163a913b532c0110aab9ddeeff7b1241` |
| `list` | `List Page` | `list` | empty | `listId` | `2c08111d0fc21010036a83fa68767ef6` |
| `record` | `Record Default` | `record` | `table,sysId` | `query,extraParams,views,selectedTab` | a new macroponent for this workspace |
| `simple-list` | `Simple List` | `simplelist` | `table` | `listTitle,query,disableInlineEditing` | `8515f3e853031010ffa5ddeeff7b1297` |

All values have the evidence [SDK]. Our built XML shows the same values for all four routes and screens. [TEST]

Three pages point at macroponents that the platform owns. Only the `record` page gets its own macroponent. [SDK] [TEST] On dev435256 the three platform macroponents have these names. Each has the `category` `page`. [PDI]

| sys_id | `sys_ux_macroponent.name` |
|---|---|
| `163a913b532c0110aab9ddeeff7b1241` | Dashboards |
| `2c08111d0fc21010036a83fa68767ef6` | List |
| `8515f3e853031010ffa5ddeeff7b1297` | Simple List |

The build code holds one more constant, `e3c63f089db4729086517760a31f5558`. The build uses it for the `record` page only if it makes no macroponent. [SDK] dev435256 has no `sys_ux_macroponent` row with that sys_id. [PDI]

**`sys_ux_screen_type`.** The build writes `name` and `description`. `description` is empty. [SDK]

**`sys_ux_app_route`.** [SDK] [TEST]

| Field | Value |
|---|---|
| `sys_ux_app_route.name` | the page name |
| `sys_ux_app_route.description` | empty |
| `sys_ux_app_route.order` | `0` |
| `sys_ux_app_route.route_type` | see the table above |
| `sys_ux_app_route.fields` | see the table above |
| `sys_ux_app_route.optional_parameters` | see the table above |
| `sys_ux_app_route.parent_macroponent` | `c276387cc331101080d6d3658940ddd2` |
| `sys_ux_app_route.app_config` | sys_id of the `sys_ux_app_config` row |
| `sys_ux_app_route.screen_type` | sys_id of the `sys_ux_screen_type` row |
| `sys_ux_app_route.parent_macroponent_composition_element_id` | empty |
| `sys_ux_app_route.extension_point` | empty |
| `sys_ux_app_route.interoperable` | `false` |
| `sys_ux_app_route.icon` | empty |

**`sys_ux_screen`.** [SDK] [TEST]

| Field | Value |
|---|---|
| `sys_ux_screen.name` | the page name |
| `sys_ux_screen.active` | `true` |
| `sys_ux_screen.description` | empty |
| `sys_ux_screen.order` | `0` |
| `sys_ux_screen.macroponent` | see the table above |
| `sys_ux_screen.parent_macroponent` | `c276387cc331101080d6d3658940ddd2` |
| `sys_ux_screen.screen_condition` | empty |
| `sys_ux_screen.screen_type` | sys_id of the `sys_ux_screen_type` row |
| `sys_ux_screen.app_config` | sys_id of the `sys_ux_app_config` row |
| `sys_ux_screen.macroponent_config` | the JSON below |
| `sys_ux_screen.disable_auto_reflow` | `false` |
| `sys_ux_screen.disable_interoperable` | `false` |
| `sys_ux_screen.event_mappings` | empty |
| `sys_ux_screen.required_translations` | empty |
| `sys_ux_screen.rollback_screen` | empty |

The value of `sys_ux_screen.macroponent_config` is the same for all four screens. [SDK] [TEST]

```json
{
  "bare": { "type": "JSON_LITERAL", "value": true },
  "headerLevel": { "type": "JSON_LITERAL", "value": "1" },
  "headingOnlyVisibleToScreenReaders": { "type": "JSON_LITERAL", "value": false },
  "interceptNotifications": { "type": "JSON_LITERAL", "value": false },
  "label": { "type": "TRANSLATION_LITERAL", "value": { "code": null, "comment": "", "message": "" } },
  "propagateNotifications": { "type": "JSON_LITERAL", "value": false },
  "scrollable": { "type": "JSON_LITERAL", "value": "y" }
}
```

### 13.4.9 The generated record page macroponent

The build holds a template named `recordPage`. The template is about 63 KB of JSON text inside the build code. [SDK] The built XML file for this record was 70,944 bytes in our test. [TEST]

| Field | Value | Evidence |
|---|---|---|
| `sys_ux_macroponent.name` | `Record Default` | [SDK] [TEST] |
| `sys_ux_macroponent.category` | `page` | [SDK] [TEST] |
| `sys_ux_macroponent.extends` | `19be392623033300f4b4c50947bf65ba` | [SDK] [TEST] |
| `sys_ux_macroponent.handled_events` | `b94818a0cc2cebbe41369181e4c8d6a6` | [SDK] [TEST] |
| `sys_ux_macroponent.layout` | JSON text from the template | [SDK] [TEST] |
| `sys_ux_macroponent.props` | JSON text from the template | [SDK] [TEST] |
| `sys_ux_macroponent.internal_event_mappings` | JSON text from the template | [SDK] [TEST] |
| `sys_ux_macroponent.data` | JSON text from the template | [SDK] [TEST] |
| `sys_ux_macroponent.composition` | JSON text from the template | [SDK] [TEST] |
| `sys_ux_macroponent.disable_auto_reflow` | `false` | [SDK] [TEST] |

`19be392623033300f4b4c50947bf65ba` is the macroponent "Page Template". Its `category` is `component`. [PDI] UI Builder writes the same `extends` value for a new page. [TEST]

The build writes these fields as empty elements. [SDK] [TEST]

`associated_types`, `bundles`, `component_dependencies`, `da_relay_models`, `description`, `dispatched_events`, `ext_controller_dep`, `form_factors`, `interactions`, `interfaces`, `macroponent_dependencies`, `output_prop_mapping`, `required_translations`, `root_component`, `root_component_config`, `root_component_definition`, `schema_version`, `state_persistence_config`, `state_properties`, `style_config`.

What the template holds. [SDK]

| JSON field | Content |
|---|---|
| `sys_ux_macroponent.props` | Ten properties: `screen` (json), `activityLogs` (json), `extraParams` (string), `fields` (string), `table`, `sysId`, `query` (string), `userPrefs` (json, label "user preferences"), `views` and `selectedTab` (string). Only `table` and `sysId` have `"mandatory": true`. [TEST] |
| `sys_ux_macroponent.data` | Two data resources. Element id `record`, label "Form Controller", definition `029f04e053610110ac9bddeeff7b1294`, type `CONTROLLER`. Element id `agent_assist_search_prefetch_1`, label "Agent Assist Search Prefetch 1", definition `fb4d2bf1771211106c1ee297cd5a99a1`, type `GRAPHQL`. |
| `sys_ux_macroponent.layout` | A grid. `templateId` is `5832fd4d53c31010e6bcddeeff7b12db`. `version` is `3.0.0`. Top items: `top_container`, `ribbon_container`, `warning_messages_container`, `resizable_panes` (minimum width 880px), `domain_form_layout`. |
| `sys_ux_macroponent.internal_event_mappings` | The event `sn_uxf_page.NOW_UXF_PAGE#RECORD_LINK_CLICKED` runs the operation `SRP_UI_CTRL#RECORD_LINK_CLICKED` on the data resource `record`. |
| `sys_ux_macroponent.composition` | The standard record page. See the list of labels below. |

Element labels in the composition: Action bar, Activity Stream, Activity Stream Compose, Agent assist, Attachment, Confirm Modal, Details, Details resizable panes, Display Only Form, Domain Form Layout, Form, Form record presence, Form Template tab item, Header container, Header content, Header image, Main Tab, Modal Container (Viewport), Open Record Button, Primary field, Record History, Record History Related List, Record not found, Record tags, Reference Info Content, Reference Info Popover, RelatedList, Resizable panes, Ribbon, Ribbon Container, Secondary items, Security constraints, Stackable Side By Side Panel, Subheading, Tab sidebar, Template, Title row, Top Container, Top Container Left, Top Container Right, Warning Messages Container, list Related. [SDK]

Other event names in the template: [SDK]

```
sn_now_record_form.CTRL_RECORD#POPOVER_OPEN_REQUESTED
sn_now_record_form.CTRL_RECORD#FORM_LOADING_STATE_CHANGED
sn_now_record_form.CTRL_RECORD#PHONE_REQUESTED
sn_now_record_form.CTRL_RECORD#SCREEN_STATUS_CHANGED
sn_now_record_form.CTRL_RECORD#UPDATE_CONFIGURATION_MENU_REQUESTED
sn_canvas_core.SCREEN_STATUS_CHANGED
sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED
sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE
```

We counted the parts in the file that our test built. [TEST]

| Part of the built "Record Default" page | Count |
|---|---|
| Properties in `sys_ux_macroponent.props` | 10 |
| Data resources in `sys_ux_macroponent.data` | 2 |
| Top-level nodes in `sys_ux_macroponent.composition` | 8 |
| All nodes, with the child nodes under `overrides.composition` | 46 |
| Keys in `sys_ux_macroponent.internal_event_mappings` | 1 |
| Client state parameters in `sys_ux_macroponent.state_properties` | 0. The field is empty. |

The eight top-level nodes are `confirm_modal`, `modalContainerViewport`, `reference_info_popover`, `resizable_panes`, `top_container`, `ribbon_container`, `warning_messages_container` and `domain_form_layout`. [TEST]

One public application holds a record page that UI Builder copied from the "Standard record" template. That page has the same 10 properties, the same 2 data resources, the same 8 top-level nodes and the same 46 nodes. [GH] So the SDK template is very likely a copy of that platform template. We did not compare the two files byte by byte. [UNSURE]

The two pages differ in their other rows. The UI Builder copy came with one `sys_ux_client_script` row and one `sys_uib_screen_test_values` row. [GH] `Workspace()` writes neither row. [TEST]

No Fluent property changes this template. The author has two ways to change the page. One is `defaultRecordOverrides`. The other is to edit the page in UI Builder and pull the change back. [SDK]

### 13.4.10 What `Workspace()` does not make

`Workspace()` makes no record in these groups. [SDK] [TEST]

- No `sys_ux_list_menu_config`. Use `UxListMenuConfig()`.
- No `sys_ux_applicability`. Use `Applicability()`.
- No ACL. Use `Acl()`. Our test found 0 `sys_security_acl` rows in both applications. [TEST]
- No `par_dashboard`. Use `Dashboard()`.
- No role.
- No route or screen beyond the four.
- No `sys_ux_client_script`, `sys_ux_data_broker`, `sys_ux_event`, `sys_ux_theme` or `sys_ux_style` row.
- No `sys_uib_screen_test_values` row. That table holds the preview values of the UI Builder editor.
- No `sys_ux_applicability_m2m_screen` row. That table puts an audience on a page variant.
- No `m2m_app_config_theme` row. That table joins a theme to an experience.

UI Builder acts differently. When UI Builder makes an experience, it also writes one `sys_security_acl` row of type `ux_route` and one `sys_security_acl_role` row. [TEST] Chapter 14 compares the two paths.

UI Builder also writes one `sys_uib_screen_test_values` row for each new page variant. [TEST] [GH] It does not write a `sys_ux_registry_m2m_category` row for a new experience. [TEST] In one public application the author added that row by hand, with the order 500. [GH] `Workspace()` always writes it, with the default order 1000. [TEST]

### 13.4.11 `defaultRecordOverrides` and the conversion back to Fluent

The key of each entry is `<table>_<sys_id>` of one generated record. The value is an object of field names and values. [SDK]

When an entry exists, the build makes the record again from the entry. The code reads every field of the generated record from the entry. So an entry should hold every field of that record, not only the changed ones. This is a reading of the code, and test UIBT-132 confirms it as a hard rule. [TEST] The build does not merge a partial entry with the generated row. It writes every field that the entry leaves out as an empty element.

The test gave workspace B this entry: `sys_ux_app_config_3c9bde568e904a03b48f60403e42c4bd: { description: 'UIBM T132 partial override' }`. The build gave no error and no warning. [TEST]

| `sys_ux_app_config` field | Without the entry | With the partial entry |
|---|---|---|
| `name` | "UIBM T132 Workspace B" | empty |
| `landing_path` | `home` | empty |
| `active` | true | false |
| `description` | empty | "UIBM T132 partial override" |

[TEST]

At run time `/x/906694/uibm-t132b/home` still opens. The URL with no route, `/x/906694/uibm-t132b`, gives a blank page, because the landing path is empty. The All menu still lists the workspace. [TEST] A later `transform` wrote the whole broken row into the entry, with `name: ''` and `landing_path: ''`. [TEST]

A full entry works. The `chrome_toolbar` row of workspace A has an entry with all 7 fields: `name`, `page`, `route`, `suffix`, `type`, `description` and `value`. The built row equals the entry. A third toolbar icon shows and opens its page. [TEST]

Test UIBT-83 shows what `transform` writes into an entry: 10 fields of the row, with booleans as strings. [TEST] Section 13.18.10 shows that entry.

`now-sdk transform` works in the other direction. It reads records from the instance and writes Fluent. For a workspace it works like this. [SDK]

1. It checks that `WorkspacePlugin` made the `sys_ux_page_registry` record. If not, the conversion to `Workspace()` fails.
2. It checks that exactly one `sys_ux_app_config` record belongs to the registry record.
3. It makes the 23 default records again in memory.
4. It compares each default record with the record on the instance, field by field.
5. It writes each record that differs into `defaultRecordOverrides` as text. It writes JSON fields as strings again and escapes each backslash.

Records that someone added in UI Builder are a different case. A new page or a new page property is an example. The plugin reports these as `unhandledRecords`, and the result is `'partial'`. They do not become part of the `Workspace()` call. [SDK] The SDK sources do not show how `transform` then writes them. Test UIBT-83 shows it. [TEST] UIBT-83 A row that was added on the instance becomes a plain `Record()` call in a new file. [TEST]

One GitHub project shows the same form. It holds UI Builder records that `now-sdk` pulled into a Fluent project. The files are in the folder `src/fluent/generated/other/`. Each record is a plain `Record()` call. The JSON fields are template strings. [GH]

```ts
Record({ $id: Now.ID['c293e88053dd8710fea779b0a0490efb'], table: 'sys_ux_macroponent',
         data: { associated_types: 'd8899a0473000010f7353c78caf6a750', bundles: '[]',
                 category: 'component', composition: `[ {...} ]`, ... } })
```

The same project holds `Record()` calls for these tables: `sys_ux_macroponent` (2), `sys_uib_toolbox_component` (2), `sn_ui_builder_props_config` (2), transform data brokers (4) and client scripts (4). [GH] The folder name `other` fits the fallback folder of `transform`. The table below shows that folder. Test UIBT-83 confirms the folder. We added a client script on the instance. It came back as the file `src/fluent/generated/other/sys-ux-client-script/sys_ux_client_script_<sys_id>.now.ts`. [TEST]

A search of GitLab found three more Fluent projects. None of them holds a `Workspace()` call or a UI Builder record. [GH] So the public sources hold no page that a person wrote by hand as Fluent source.

Another GitHub project holds test projects that pair Fluent source with built XML. Its test file says the expected XML "must match the SDK 4.13 build of the same probe byte for byte". [GH] Its workspace test builds two workspaces into 54 files. The tables, the counts and the fixed sys_ids match section 13.4.2. [GH]

The plugin finds child records through these links. [SDK]

| From | To | Through the field |
|---|---|---|
| `sys_ux_page_registry` | `sys_ux_registry_m2m_category` | `page_registry` |
| `sys_ux_page_registry` | `sys_ux_page_property` | `page` |
| `sys_ux_page_registry` | `sys_ux_app_config` | `admin_panel` |
| `sys_ux_app_config` | `sys_ux_screen` | `app_config` |
| `sys_ux_screen` | `sys_ux_macroponent` | `macroponent` |
| `sys_ux_app_config` | `sys_ux_app_route` | `app_config` |
| `sys_ux_app_route` | `sys_ux_screen_type` | `screen_type` |

`transform` puts each table into a folder. The default folders for workspace tables are these. [SDK]

| Table | Folder |
|---|---|
| `sys_ux_page_registry` | `user-interface/workspace` |
| `sys_ux_app_config` | `user-interface/ux-app-configuration` |
| `sys_ux_extension_point` | `user-interface/page-collection` |
| `sysrule_view` | `user-interface/view-rule` |
| any table with no mapping | `other/<table>` |

### 13.4.12 URLs

The SDK guide gives the runtime URL as `/now/{path}/{landingPath}`. Its example is `path: 'my-example'` and the URL `/now/my-example/home`. [SDK]

Our test shows that this is not true for an `x_` scope. [TEST]

| Application scope | `sys_ux_page_registry.path` | URL tried | Result |
|---|---|---|---|
| `x_906694_uibm_a` | `uibm-scoped` | `/now/uibm-scoped/home` | "The page you are looking for could not be found." |
| `x_906694_uibm_a` | `uibm-scoped` | `/x/906694/uibm-scoped/home` | The workspace opens. |
| named application with the scope string `global` | `uibm-globalapp` | `/now/uibm-globalapp/home` | The workspace opens. |

![The page at `/now/uibm-scoped/home` says "Page not found". The block below it comes from a browser extension.](../images/req-ch13-02.jpg)

So the rule on dev435256 is this. [TEST]

- A workspace in a scope `x_<vendor>_<app>` has the URL `/x/<vendor>/<path>/...`.
- A workspace whose scope string is `global` has the URL `/now/<path>/...`.
- `sys_ux_page_registry.path` never holds the prefix.
- Only the vendor code goes into the URL. The application part of the scope name does not.

Test UIBT-80 confirms the rule for a second application. Its scope is `x_906694_uibm_tf` and its path is `uibm-t80`. The page runs at `/x/906694/uibm-t80/home`. The URL `/now/uibm-t80/home` gives "The page you are looking for could not be found". UI Builder shows the URL path `/x/906694/uibm-t80/`. [TEST]

Chapter 2 gives the full URL rule.

The URL of the workspace in UI Builder is `/now/builder/ui/experience/<sys_id>`. The sys_id is the `sys_ux_page_registry` sys_id. The author reads it from `keys.ts` after the build. [SDK] [TEST] With a 32-hex `Now.ID` as the `Workspace()` `$id`, the registry sys_id is that id, so the author knows it before the build (prompt v1.9 test T8/C, `tests/prompt-v1.9/results-T7-T8.md`).

### 13.4.13 Examples

The smallest workspace in the SDK document: [SDK]

```ts
import { Workspace } from '@servicenow/sdk/core'

export const BasicWorkspaceExample = Workspace({
    $id: Now.ID['basic-workspace'],
    title: 'Test Workspace',
    path: 'test_workspace',
    tables: ['incident', 'problem', 'sys_user'],
})
```

A workspace with its own landing path that is not active: [SDK]

```ts
export const WorkspaceWithLandingExample = Workspace({
    $id: Now.ID['workspace-landing'],
    title: 'Test Workspace',
    path: 'test_workspace',
    landingPath: 'test_home',
    active: false,
    tables: ['incident', 'problem', 'sys_user'],
})
```

A workspace with roles, an audience and a list menu: [SDK]

```ts
import { Workspace, UxListMenuConfig, Applicability, Role } from '@servicenow/sdk/core'

const role1 = Role({ name: 'x_snc_works_7.user', containsRoles: ['canvas_user'] })
const role2 = Role({ name: 'x_snc_works_7.admin', containsRoles: ['canvas_admin'] })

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

export const WorkspaceWithListConfigExample = Workspace({
    $id: Now.ID['workspace-with-list'],
    title: "Kevin's Grass 3",
    path: 'kevins-grass3',
    landingPath: 'home',
    tables: ['incident', 'problem', 'sys_user'],
    listConfig: listConfig,
})
```

Every role in the SDK examples contains `canvas_user` or `canvas_admin`. [SDK] A public GitHub project uses the same pattern. [GH]

### 13.4.14 The full recipe from the SDK guide

The guide gives six steps. [SDK]

1. Find or define the tables.
2. Write `UxListMenuConfig()` in `list-menu.now.ts`.
3. Write `Workspace()` in `workspace.now.ts`, and an ACL for the route.
4. Write `Dashboard()` in `dashboard.now.ts`. Link it with `visibilities`.
5. Check the references and the ACL.
6. Build, install, and read `keys.ts`.

The guide says of step 4: "The dashboard is mandatory for the workspace to function correctly". [SDK] Our test wrote no dashboard. The workspace shell still opened. The home page showed "You don't have any dashboards yet". [TEST] Test UIBT-55 wrote the dashboard rows through the Table API for a workspace of the same shape. The home page then showed the dashboard. One `par_dashboard_visibility` row for the experience was enough (Chapter 9, section 9.10). [TEST] Test UIBT-153 built and installed a `Dashboard()` call. The workspace home page then showed the dashboard, through one `par_dashboard_visibility` row. Before that install the same URL showed "You don't have any dashboards yet". [TEST] Section 13.7.3 has the widget results.

![The workspace "UIBM Scoped WS" at `/x/906694/uibm-scoped/home`. The side bar has Home and List icons. The page says "You don't have any dashboards yet".](../images/req-ch13-01.jpg)

The recipe code from the guide: [SDK]

```ts
import { Workspace, UxListMenuConfig, Acl, Applicability, Role } from '@servicenow/sdk/core';

// 1. Define roles
const userRole = Role({
  $id: Now.ID['asset_workspace_user_role'],
  name: 'x_snc_asset.user',
  containsRoles: ['canvas_user'],
});

// 2. Define applicability
const assetApplicability = Applicability({
  $id: Now.ID['asset_applicability'],
  name: 'Asset Management Users',
  roles: [userRole],
});

// 3. Create list configuration (see UxListMenuConfig section)
const assetListConfig = UxListMenuConfig({ /* ... */ });

// 4. Create workspace
export const assetWorkspace = Workspace({
  $id: Now.ID['asset_management_workspace'],
  title: 'Asset Management',
  path: 'asset-management',
  tables: ['alm_asset', 'cmdb_ci', 'user'],
  listConfig: assetListConfig,
});

// 5. Create ACL -- field MUST match workspace path + .*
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

Section 13.8 discusses the ACL in step 5. The name it makes may not fit an `x_` scope.

## 13.5 `UxListMenuConfig()`

`UxListMenuConfig(config)` makes the list menu of a workspace. The list menu is the panel of list names on the List page. The SDK document says it "Configures list menus for workspaces, defining categories of lists with table bindings, column layouts, conditions, and applicability rules (`sys_ux_list_menu_config`)." [SDK]

![The List page of "UIBM Scoped WS". The menu cuts the category label short. The lists are Open (132) and All.](../images/req-ch13-03.jpg)

Chapter 9 covers the list tables.

### 13.5.1 Top level: `sys_ux_list_menu_config`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | `string \| number \| ExplicitKey<string>` | yes | none | sys_id |
| `name` | `string` | yes | `''` | `sys_ux_list_menu_config.name` |
| `description` | `string` | no | `''` | `sys_ux_list_menu_config.description` |
| `active` | `boolean` | no | `true` | `sys_ux_list_menu_config.active` |
| `categories` | `UxListCategory[]` | no | `[]` | child rows |
| `$meta.installMethod` | `'first install' \| 'demo' \| 'once'` | no | none | the output folder |

Evidence for all rows: [SDK].

### 13.5.2 Category: `sys_ux_list_category`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `title` | `string` | yes | `''` | `sys_ux_list_category.title` |
| `active` | `boolean` | no | `true` | `sys_ux_list_category.active` |
| `order` | `number` | no | `100` | `sys_ux_list_category.order` |
| `description` | `string` | no | `''` | `sys_ux_list_category.description` |
| `lists` | `UxList[]` | yes | none | child rows |
| (set by the build) | | | | `sys_ux_list_category.configuration` = the parent `sys_ux_list_menu_config` |

Evidence for all rows: [SDK]. Our built XML shows `active`, `configuration`, `description`, `order` and `title`. [TEST]

### 13.5.3 List: `sys_ux_list`

The build sets two fields by itself. `sys_ux_list.category` is the parent category. `sys_ux_list.configuration` is the list menu record. [SDK]

| Property | Type | Default | `sys_ux_list` field |
|---|---|---|---|
| `$id` | id, required | none | sys_id |
| `table` | `string`, required | none | `table` |
| `title` | `string`, required | none | `title` |
| `active` | `boolean` | `true` | `active` |
| `order` | `number` | `100` | `order` |
| `columns` | `string`: field names with commas | none | `columns` |
| `condition` | `string`: an encoded query. `''` means all records. | none | `condition` |
| `fixedQuery` | `string`: a query that users cannot change | none | `fixed_query` |
| `view` | `string` | none | `view` |
| `groupByColumn` | `string` | none | `group_by_column` |
| `enableInfiniteScroll` | `boolean` | `false` | `enable_infinite_scroll` |
| `roles` | `string`: names with commas | none | `roles` |
| `groups` | `string` | none | `groups` |
| `applicabilities` | `UxListApplicability[]` | none | child `sys_ux_applicability_m2m_list` rows |
| `maxCharacters` | `number` | `4000` | `max_characters` |
| `wordWrap` | `boolean` | `false` | `word_wrap` |
| `overrideWordWrapUserPref` | `boolean` | `false` | `override_word_wrap_user_pref` |
| `highlightContentColor` | `string` | none | `highlight_content_color` |
| `highlightContentPattern` | `string`: a regular expression | none | `highlight_content_pattern` |
| `listAttributes` | `string` | none | `list_attributes` |
| `liveUpdates` | `string` | `'off'` | `live_updates` |

Evidence: the field mapping is from the build code. The types are from the 4.13.3 type files. [SDK]

The list also has 40 `hide*` properties. Each is a `boolean` with the default `false`. Each writes the `sys_ux_list` field with the same name in snake case. [SDK]

| Property | Field | Property | Field |
|---|---|---|---|
| `hideCellFilter` | `hide_cell_filter` | `hidePagination` | `hide_pagination` |
| `hideCheckboxHover` | `hide_checkbox_hover` | `hidePanelAdvanced` | `hide_panel_advanced` |
| `hideColumnFiltering` | `hide_column_filtering` | `hidePanelButton` | `hide_panel_button` |
| `hideColumnGrouping` | `hide_column_grouping` | `hidePanelConditionDelete` | `hide_panel_condition_delete` |
| `hideColumnResizing` | `hide_column_resizing` | `hidePanelFooter` | `hide_panel_footer` |
| `hideColumnSorting` | `hide_column_sorting` | `hidePanelRestore` | `hide_panel_restore` |
| `hideDragAndDrop` | `hide_drag_and_drop` | `hidePersonalization` | `hide_personalization` |
| `hideEmptyStateImage` | `hide_empty_state_image` | `hidePreviousPage` | `hide_previous_page` |
| `hideFirstPage` | `hide_first_page` | `hideQuickEdit` | `hide_quick_edit` |
| `hideHeader` | `hide_header` | `hideRange` | `hide_range` |
| `hideHighlightContent` | `hide_highlight_content` | `hideRecordCountBadge` | `hide_record_count_badge` |
| `hideHighlightedValues` | `hide_highlighted_values` | `hideReferenceLinks` | `hide_reference_links` |
| `hideInlineEditing` | `hide_inline_editing` | `hideRefreshButton` | `hide_refresh_button` |
| `hideLastPage` | `hide_last_page` | `hideRowCount` | `hide_row_count` |
| `hideLastRefreshedText` | `hide_last_refreshed_text` | `hideRowSelector` | `hide_row_selector` |
| `hideLinks` | `hide_links` | `hideRowsPerPageSelector` | `hide_rows_per_page_selector` |
| `hideListActions` | `hide_list_actions` | `hideSelectAll` | `hide_select_all` |
| `hideMenuButton` | `hide_menu_button` | `hideSharingButton` | `hide_sharing_button` |
| `hideNextPage` | `hide_next_page` | `hideTitle` | `hide_title` |
| `hideOptionToSaveAs` | `hide_option_to_save_as` | `hidePages` | `hide_pages` |

`hide_range` hides the text of the form "1-20 of 100". [SDK]

The SDK document does not list these properties. It says: "Additional display customization properties (`hide*` flags …) are available -- see the TypeScript type definition for the complete list." [SDK]

The build writes every `hide_*` field into the XML, with `false` for the ones that the source does not set. Our built `sys_ux_list` files show all 40 fields with `false`. They also show `live_updates` = `off`, `max_characters` = `4000`, `word_wrap` = `false` and `enable_infinite_scroll` = `false`. [TEST] A GitHub test project shows the same defaults, with `order = 100`. [GH]

The dictionary of `sys_ux_list` on dev435256 has 41 `hide_*` fields. [PDI] The 40 Fluent properties map to 40 of them. The one field with no Fluent property is `sys_ux_list.hide_context_actions`. That field hides the row-level declarative actions of a list. Chapter 10 covers it. So `UxListMenuConfig()` cannot set it. An author who needs it must write the `sys_ux_list` row with `Record()`. That form works (test UIBT-132). [TEST]

```ts
Record({ table: 'sys_ux_list', data: { title, table, condition, columns,
  category: '<category sys_id>', configuration: '<config sys_id>',
  order, active, hide_context_actions: true } })
```

The call needs one more `Record()` on `sys_ux_applicability_m2m_list` for the audience. The category and the configuration have 32-hex `Now.ID` keys, so the row can name them. The row builds and installs. The instance keeps `hide_context_actions` = true and fills the other `hide_*` fields with false. The list shows in the list menu of the workspace. [TEST] The test did not look at the effect of `hide_context_actions` on the row actions. [UNSURE]

One trap follows. A later `now-sdk transform` copies this row into the `UxListMenuConfig()` call and keeps the `Record()` call. The copy loses `hide_context_actions` and stops the build (section 13.3). [TEST]

The plugin finds child records through these links: `sys_ux_list_category.configuration`, `sys_ux_list.configuration` and `sys_ux_applicability_m2m_list.list`. [SDK]

One defect shows in the build code. The path from the instance back to Fluent writes the key `override_word_wrap_user_pref`. The path from Fluent to the record reads `overrideWordWrapUserPref`. So a file from `transform` may hold a key that the build does not know. [SDK] Test UIBT-132 shows the result: the build does not ignore the key, it fails. [TEST]

- `override_word_wrap_user_pref: true` in a `UxListMenuConfig()` list stops the build with the exit code 1. The error is below.
- `overrideWordWrapUserPref: true` builds. The row gets `sys_ux_list.override_word_wrap_user_pref` = true, and the instance keeps it.
- `now-sdk transform` then rewrites the source line to `override_word_wrap_user_pref: true`. The next build fails with the same error.
- The defect shows only when the value on the instance is true. With false, `transform` wrote no such key (test UIBT-83).

```
error TS2561: Object literal may only specify known properties, but 'override_word_wrap_user_pref'
does not exist in type 'UxList'. Did you mean to write 'overrideWordWrapUserPref'?
```

So after a `transform`, rename the key by hand before the build. [TEST]

### 13.5.4 Audience link: `sys_ux_applicability_m2m_list`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `applicability` | `Applicability \| string` | yes | none | `sys_ux_applicability_m2m_list.applicability` |
| `active` | `boolean` | no | `true` | `sys_ux_applicability_m2m_list.active` |
| `order` | `number` | no | `0` | `sys_ux_applicability_m2m_list.order` |
| (set by the build) | | | | `sys_ux_applicability_m2m_list.list` = the parent `sys_ux_list` |

Evidence: [SDK]. Our built XML shows all four fields. [TEST]

```xml
<sys_ux_applicability_m2m_list action="INSERT_OR_UPDATE" apply_defaults="true">
  <sys_id>5572dd418fff475b93dcc67f86377e1e</sys_id>
  <sys_scope display_value="x_906694_uibm_a">6388e0404f5e45199962da3ba184869c</sys_scope>
  <sys_update_name>sys_ux_applicability_m2m_list_5572dd418fff475b93dcc67f86377e1e</sys_update_name>
  <active>true</active>
  <applicability>6560204c89764f21b9adc3e731726b18</applicability>
  <list>f21a4510bf7441e4a266dcfb68679812</list>
  <order>0</order>
</sys_ux_applicability_m2m_list>
```

### 13.5.5 Query patterns and examples

The guide gives these `condition` values. [SDK]

```ts
condition: 'active=true^EQ'                                           // Active records
condition: ''                                                          // All records
condition: 'assigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe^EQ'    // Assigned to current user
condition: 'priority=1^ORpriority=2'                                  // High priority
```

The basic example from the SDK document: [SDK]

```ts
import { UxListMenuConfig } from '@servicenow/sdk/core'

export const BasicListMenuConfigExample = UxListMenuConfig({
    $id: Now.ID['basic-config'],
    name: 'Test List Menu Config',
    description: 'Test description',
    categories: [
        {
            $id: Now.ID['category-1'],
            title: 'Category 1',
            order: 100,
            description: 'Category description',
            lists: [
                {
                    $id: Now.ID['incidents-list'],
                    table: 'incident',
                    title: 'Incidents',
                    order: 100,
                    columns: 'number,short_description,priority',
                    condition: 'active=true',
                },
            ],
        },
    ],
})
```

The list menu from our test. It has one category and two lists. Each list has one audience link. [TEST]

```ts
export const uibmListConfig = UxListMenuConfig({
    $id: Now.ID['uibm_list_config'],
    name: 'UIBM Scoped List Config',
    description: 'Scope write test list menu',
    categories: [
        {
            $id: Now.ID['uibm_cat_incidents'],
            title: 'UIBM Scoped Incidents',
            order: 10,
            lists: [
                {
                    $id: Now.ID['uibm_list_open'],
                    title: 'Open',
                    order: 10,
                    table: 'incident',
                    condition: 'active=true^EQ',
                    columns: 'number,short_description,priority,state',
                    applicabilities: [{ $id: Now.ID['uibm_list_open_app'], applicability: uibmApplicability }],
                },
                {
                    $id: Now.ID['uibm_list_all'],
                    title: 'All',
                    order: 20,
                    table: 'incident',
                    condition: '',
                    columns: 'number,short_description,priority,state',
                    applicabilities: [{ $id: Now.ID['uibm_list_all_app'], applicability: uibmApplicability }],
                },
            ],
        },
    ],
})
```

This call made 6 records: 1 `sys_ux_list_menu_config`, 1 `sys_ux_list_category`, 2 `sys_ux_list` and 2 `sys_ux_applicability_m2m_list`. [TEST]

The guide gives three checks for a list that does not show. [SDK]

- Check `active` on the category and on the list.
- Check that the audience includes the user's roles.
- Check that `listConfig` is set on the workspace.

## 13.6 `Applicability()`

`Applicability(config)` makes an audience. An audience is a named set of roles that decides who sees something. The table is `sys_ux_applicability`. The SDK document says it "Creates an applicability configuration for controlling visibility based on roles". [SDK]

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `name` | `string` | yes | none | `sys_ux_applicability.name` |
| `description` | `string` | no | `''` | `sys_ux_applicability.description` |
| `active` | `boolean` | no | `true` | `sys_ux_applicability.active` |
| `roles` | `string[] \| Role[]` | no | `[]` | `sys_ux_applicability.roles` |
| `roleNames` | `string`: role names with commas | no | `''` | `sys_ux_applicability.role_names` |
| `$meta.installMethod` | `'first install' \| 'demo' \| 'once'` | no | none | the output folder |

Evidence: [SDK].

Notes.

- The build joins `roles` into one text with commas. It removes doubles. A `Role` object gives its record id. A string goes in as written. [SDK]
- The document says: "Use either `roleNames` (comma-separated string) or `roles` (typed array) -- not both." The build code has no check for this. [SDK] One GitHub test project sets both, and the build writes both fields. [GH]
- The document says `roles` holds "Role references or sys_id strings". One example in the same document uses `roles: ['admin']`, a role name. The build writes that string into `sys_ux_applicability.roles` with no change. Test UIBT-115 settles a part. [TEST] The Table API turns a role name in `roles` into the sys_id, and that audience works. A raw name in the field, as a build writes it, was not tested. [UNSURE] `role_names` wins when both fields are filled, and names match without regard to case (chapter 15, section 15.6.8). [TEST]
- The safe forms are `Role` objects in `roles`, or names in `roleNames`.
- In the other direction, `transform` splits `sys_ux_applicability.roles` at each comma. Each part becomes a reference to `sys_user_role`. [SDK]

Examples from the SDK document: [SDK]

```ts
Applicability({
    $id: Now.ID['itil_applicability'],
    name: 'ITIL Users',
    description: 'Visible to ITIL and admin roles',
    roleNames: 'itil,admin',
})
```

```ts
const role = Role({ name: 'x_snc_app.user', containsRoles: ['canvas_user'] })

export const MinimalApplicabilityExample = Applicability({
    $id: Now.ID['minimal_applicability'],
    name: 'Minimal Audience',
    roles: [role],
})
```

Our test used `roleNames: 'itil,admin'`. The built XML held `role_names` = `itil,admin` and an empty `roles`. [TEST]

After the install, a read showed a value in `sys_ux_applicability.api_name`. The built XML did not hold that field. [TEST] Test UIBT-226 later showed that the instance does not store the value. The field is a calculated field (`sys_dictionary.virtual` = `true`), and a read computes `scope + "." + name`. The query `api_name=<value>` finds no row, and `api_nameISEMPTY` finds the row. [TEST]

| Application | `sys_ux_applicability.api_name` as a read shows it |
|---|---|
| `x_906694_uibm_a` | `x_906694_uibm_a.UIBM Scoped Audience` |
| named application in global scope | `global.UIBM GlobalApp Audience` |

## 13.7 `Dashboard()`

`Dashboard(config)` makes a dashboard in the table `par_dashboard`. The home page of a Fluent workspace shows the dashboards that are visible in that workspace. [SDK] The dashboard guide calls these dashboards Platform Analytics dashboards. [SDK]

On dev435256 the table `par_dashboard` extends the table `analytics_dashboard`. The fields `name`, `active`, `description` and `certified` belong to `analytics_dashboard`. `par_dashboard` gets them from its parent. [PDI]

The home route of the workspace has the name "Dashboards Default". It shows each dashboard whose `par_dashboard_visibility.experience` is the workspace. [SDK]

Our write test did not include a dashboard. So this section has only [SDK] and [GH] evidence.

### 13.7.1 Top level: `par_dashboard`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `name` | `string` | yes | none | `par_dashboard.name` |
| `active` | `boolean` | no | `true` | `par_dashboard.active` |
| `description` | `string` | no | `''` | `par_dashboard.description` |
| `certified` | `boolean` | no | `false` | `par_dashboard.certified` |
| `tabs` | `DashboardTab[]` | no | `[]` | `par_dashboard_tab` rows |
| `topLayout` | `{ widgets: DashboardWidget[] }` | no | none | one `par_dashboard_canvas` row with no tab, and its widgets |
| `visibilities` | `DashboardVisibility[]` | no | see 13.7.4 | `par_dashboard_visibility` rows |
| `permissions` | `DashboardPermission[]` | no | `[]` | `par_dashboard_permission` rows |
| `$meta.installMethod` | `'first install' \| 'demo' \| 'once'` | no | none | the output folder |

The sources differ on "Required". The API type marks `tabs`, `visibilities` and `permissions` as optional. The workspace guide marks all three "Yes". It adds that `permissions` "can be empty". [SDK]

The widgets of `topLayout` show outside the tabs. [SDK]

### 13.7.2 Tab: `par_dashboard_tab`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `name` | `string` | yes | none | `par_dashboard_tab.name` |
| `active` | `boolean` | no | `true` | `par_dashboard_tab.active` |
| `widgets` | `DashboardWidget[]` | yes | none | widgets on the canvas of the tab |
| (set by the build) | | | | `par_dashboard_tab.dashboard` = the parent |
| (set by the build) | | | | `par_dashboard_tab.order` = the position in the array, from 0 |

There is no `order` property. The position in the `tabs` array gives the order. [SDK]

Each tab also gets one `par_dashboard_canvas` row. That row has `dashboard` and `dashboard_tab` set. It has no `Now.ID` name. The build finds it by the two fields `dashboard` and `dashboard_tab`. [SDK]

### 13.7.3 Widget: `par_dashboard_widget`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `component` | `string`: a name or a 32-character sys_id | yes | none | `par_dashboard_widget.component` |
| `componentProps` | `Record<string, unknown>` | yes | the full default object | `par_dashboard_widget.component_props` as JSON text |
| `height` | `number` | yes | none | `par_dashboard_widget.h` |
| `width` | `number` | yes | none | `par_dashboard_widget.w` |
| `position.x` | `number` | yes | none | `par_dashboard_widget.x` |
| `position.y` | `number` | yes | none | `par_dashboard_widget.y` |
| `name` | `string` | no | `''` | `par_dashboard_widget.name` |
| (set by the build) | | | | `par_dashboard_widget.canvas` = the canvas of the tab or of the top layout |
| (set by the build) | | | | `par_dashboard_widget.sys_domain` = `global` |

`name` is in the 4.14.3 document. It is not in the 4.13.3 type file. [SDK]

The build turns a component name into a sys_id with this map. [SDK]

| Name | sys_id |
|---|---|
| `area` | `aba8630dc2ccc9b3c1774af1b6820696` |
| `boxplot` | `c5d01636ff2602109bd2ffffffffff0a` |
| `bubble` | `50dbc52a13c8b4691f7c60e0246bf28c` |
| `calendar-report` | `259e0221ff18a75c5f5f0fb28fa5d32f` |
| `column` | `2bd5dc19a7ad083941b7c992a966dd78` |
| `compatibility-mode-widget` | `0805a7bf91a93efbdf0a975b38b01051` |
| `dial` | `63f050cf050137731a828878839e0b33` |
| `donut` | `a2b0596cec6b9d49dd1ff9bf76b5084b` |
| `filter-group` | `ba8b5fa922351c2027c524c91a134bf2` |
| `gauge` | `037bd8ea3013833fd049186779528b70` |
| `geomap` | `9c8c44bd78fe5918950e0db8e286211d` |
| `heading` | `1f6e0643eca7a637e36bd7833549ec9e` |
| `heatmap` | `d1f6c60ce95607ea1ef236430d5fdec9` |
| `horizontal-bar` | `85855283b7e03010097cb81cde11a91d` |
| `image` | `15fe506403f8a98575b6df59008ea8f1` |
| `indicator-scorecard` | `9d31ba4d773ce32ef350d4A555b673f6e` |
| `line` | `18ac962264404bcc0039359d184b15f3` |
| `list` | `7ff373544303121093711347efb8f23c` |
| `pareto` | `53e0a2b49e3ff92ba54ea7ea6f0d0583` |
| `pie` | `96abe7e38d8790718022c5630a92176c` |
| `pivot-table` | `06f6aacbd1818110f877d87436272684` |
| `rich-text` | `2d56f06d55f46bbd4e79b5e624beb940` |
| `scatter` | `e3aade757ef3da131076d005cada40d5` |
| `semi-donut` | `3809c6583b8dd540a0bf735ed493bae2` |
| `single-score` | `d24d53f60350de7a652caf3188a46ed2` |
| `spline` | `0f1e76928c4814e1430774fb864003f0` |
| `step` | `7fa5f7264941fabfb1542985da30e0b8` |
| `vertical-bar` | `23051643b7e03010097cb81cde11a910` |

Rules for `component`. [SDK]

- The build does not care about upper or lower case in a name.
- A string of 32 hex characters passes through as a sys_id.
- A name that is not in the map also passes through with no change.

Test UIBT-153 confirms the last two rules. [TEST] `par_dashboard_widget.component` is a reference to `sys_ux_macroponent` with 32 characters.

| `component` in the source | Built XML | Instance | Run time |
|---|---|---|---|
| `'list-simple'` | `list-simple` | `list-simple` | "Unknown error occurred" |
| `'indicator-scorecard'` | `9d31ba4d773ce32ef350d4A555b673f6e` (33 characters) | `9d31ba4d773ce32ef350d4A555b673f6` (cut to 32) | "Unknown error occurred" |
| `'9d31ba4d773ce32ef350d4555b673f6e'` | the same | the same | The scorecard shows. |
| `'single-score'` | `d24d53f60350de7a652caf3188a46ed2` | the same | The score shows. |
| `'2b1c080881e05dc63b917044290b233f'` | the same | the same | A list of 10 incidents shows. |

[TEST]

The console shows `Error loading up dashboard element. Payload: Object` for each broken widget. [TEST]

The 4.13.3 copy also holds a type file for the table `par_component`. The documents do not explain that table. [SDK]

Two points need care.

- The value for `indicator-scorecard` has 33 characters and one upper-case `A` in the build code. [SDK] It is a defect (test UIBT-153). [TEST] The instance cuts the value to 32 characters. No macroponent has that sys_id, so the widget fails. The real macroponent on dev435256 is "Indicator scorecard", `9d31ba4d773ce32ef350d4555b673f6e`. Write that sys_id in place of the name. `now-sdk transform` writes the cut value back into the source, so check the source after a `transform`.
- The dashboard guide lists `filter` and `list-simple` as component names. Neither is in the map. The text `list-simple` is not in the build code at all. [SDK] The name `list-simple` goes into `par_dashboard_widget.component` as written and does not work (test UIBT-153). [TEST] The macroponent "List - Simple" has the sys_id `2b1c080881e05dc63b917044290b233f`. That sys_id works. The name `filter` is not tested. [UNSURE] A sys_id is the safe value.

**`componentProps`.** [SDK]

- The build writes `JSON.stringify(componentProps ?? DEFAULT_PROPERTY_VALUES)`.
- The document says: "A partial `componentProps` is fine -- install fills in the rest of that component's default keys."
- The property has no type. The build does not check the values.
- A sys_id in the properties that points to nothing "deploys without error and renders an empty widget".

Some of the default values: [SDK]

| Key | Default | Key | Default |
|---|---|---|---|
| `chartVariation` | `'stacked'` | `showZero` | `false` |
| `followFilters` | `true` | `newReporting` | `false` |
| `filterConfigurations` | `'@state.parFilters'` | `period` | `'M'` |
| `userInfo` | `'@context.session.user'` | `enableDrilldown` | `true` |
| `mapSysId` | `'93b8a3a2d7101200bd4a4ebfae61033a'` | `showRefresh` | `true` |
| `showHeader` | `true` | `showExportOptions` | `true` |
| `showBorder` | `true` | `colorConfig` | `{ type: 'default' }` |
| `showLegend` | `true` | `gaugeArcAngle` | `'180'` |
| `legendPosition` | `'bottom'` | `minValue` | `0` |
| `sortByOrder` | `'desc'` | `headerTitleAlignment` | `'start'` |
| `lineClamp` | `1` | | |

In the other direction, `transform` removes some keys from `component_props`. [SDK]

- It removes `componentId`, `dataPassThrough`, `sharedContext` and `configVersion`. The build code names this list `RESTRICTED_PROPERTIES`.
- From each item of `dataSources` it removes `allowRealTime`, `isDatabaseView`, `preferredVisualizations` and `dataCategories`.
- It removes `metrics[].numberFormat` when the value is `{ customFormat: false }`.
- From each inner `groupBy` item it removes `isRange`, `isChoice` and `isPaBucket`.
- It removes empty objects.

These rules are a risk for a round trip. A round trip is the path from the instance to Fluent and back to the instance. The Fluent source from `transform` holds fewer keys than the row on the instance. The next build writes `component_props` from that smaller object. The document says the install fills in the default keys of the component. [SDK]

Test UIBT-153 ran the round trip. [TEST]

- Right after an install, each `component_props` value equals `JSON.stringify(componentProps)` of the source. The install adds no default key to the row. So the sentence of the document is not true at row level. The widgets with a good component still render.
- A row that Fluent wrote is the same after `transform`, build and install.
- A row with editor keys is not the same. The test put a 10-key object into the single-score row through the Table API. It added `componentId`, `configVersion`, `dataPassThrough`, `sharedContext`, an empty object, `showHeader: true`, four keys on the data source, and `metrics[0].numberFormat: { customFormat: false }`.
- `transform` then did not change the `Dashboard()` call at all. It dropped every added key, also `showHeader: true`.
- The next install wrote the 4-key object again. The 10-key object was gone. `sys_mod_count` stayed 1.

So `component_props` keys that `transform` removes are lost at the next install. [TEST] For this single-score widget the loss did not change what the user sees. The test used a Table API change, not a Save in the dashboard editor. A pivot table widget was not tested. [UNSURE]

One of the removed keys is also a key that a guide rule needs. The guide says a `pivot-table` needs `numberFormat: { customFormat: false }`. `transform` removes exactly that value. [SDK] So check a pivot table widget by hand after a `transform`.

### 13.7.4 Visibility: `par_dashboard_visibility`

| Property | Type | Required | The table.field it writes |
|---|---|---|---|
| `$id` | id | yes | sys_id |
| `experience` | `string \| Workspace` | yes | `par_dashboard_visibility.experience` |
| (set by the build) | | | `par_dashboard_visibility.dashboard` |

`experience` can be a `sys_ux_page_registry` sys_id, a `Workspace` constant, or `Now.ref('sys_ux_page_registry', { sys_id })`. [SDK]

The build finds this row by the two fields `dashboard` and `experience`. [SDK]

One rule is not obvious. When `visibilities` is empty or absent, the build still writes one `par_dashboard_visibility` row. Its `experience` is the fixed sys_id `08c73d60537101100834ddeeff7b1287`. [SDK] So `visibilities: []` does not mean "visible in no experience".

On dev435256 that sys_id is the `sys_ux_page_registry` row with the title "Platform Analytics" and the path `platform-analytics-workspace`. [PDI] So a dashboard with no `visibilities` shows in the Platform Analytics experience.

### 13.7.5 Permission: `par_dashboard_permission`

| Property | Type | Required | Default | The table.field it writes |
|---|---|---|---|---|
| `$id` | id | yes | none | sys_id |
| `user` | `string \| Record<'sys_user'>` | one of the three | none | `par_dashboard_permission.user` |
| `group` | `string \| Record<'sys_user_group'>` | one of the three | none | `par_dashboard_permission.group` |
| `role` | `string \| Record<'sys_user_role'>` | one of the three | none | `par_dashboard_permission.role` |
| `canRead` | `boolean` | no | `true` | `par_dashboard_permission.can_read` |
| `canWrite` | `boolean` | no | `false` | `par_dashboard_permission.can_write` |
| `canShare` | `boolean` | no | `false` | `par_dashboard_permission.can_share` |
| `owner` | `boolean` | no | `false` | `par_dashboard_permission.owner` |
| (set by the build) | | | | `par_dashboard_permission.dashboard` |

A permission names exactly one of `user`, `group` and `role`. TypeScript checks this rule. The build does not check it. [SDK]

The build finds this row by the four fields `dashboard`, `user`, `group` and `role`. [SDK]

### 13.7.6 Grid and sizes

The dashboard grid is 48 columns wide. It is not 12 columns wide. [SDK]

| Share of the width | `width` |
|---|---|
| full | 48 |
| half | 24 |
| third | 16 |
| quarter | 12 |

The guide's example with three columns uses the widths 14, 17 and 17 at `x` = 0, 14 and 31. `height` and `position.y` use another scale. [SDK]

The guide warns: "Some environments auto-scale `width`/`x` by 4x on first install of a new dashboard (a 12-column normalization, e.g. `12` -> `48`)". It tells the author to write real 48-column values. [SDK]

### 13.7.7 Widget families and data keys

| Family | Component names |
|---|---|
| Category | `pie`, `donut`, `semi-donut`, `vertical-bar`, `horizontal-bar`, `pareto` |
| Time trend | `column`, `line`, `spline`, `area`, `scatter`, `step` |
| Two dimensions | `heatmap`, `pivot-table`, `bubble`, `boxplot` |
| Single value | `single-score`, `dial`, `gauge` |
| Other data | `geomap`, `indicator-scorecard`, `list`, `list-simple`, `calendar-report` |
| Filters | `filter`, `filter-group` |
| Static | `heading`, `rich-text`, `image` |

Evidence: [SDK].

The data keys inside `componentProps`: [SDK]

| Key | Shape |
|---|---|
| `dataSources[]` | `sourceType` (`'table'`, `'indicator'` or `'pa'`), `tableOrViewName`, `filterQuery`, `id` |
| `metrics[]` | `dataSource`, `aggregateFunction`, `axisId`, and `id` if needed |
| `groupBy[]` | an inner `groupBy: [{ dataSource, groupByField, isChoice }]`, and `maxNumberOfGroups`, `sortBy`, `sortByOrder` |
| `trendBy` | `trendByFrequency`, `trendByFields: [{ field, metric }]` |

Rules by widget kind. [SDK]

| Widget | Rule |
|---|---|
| `single-score`, `dial`, `gauge` | Needs `dataSources` and `metrics`. |
| Category and two-dimension widgets | Also needs `groupBy`. |
| Time trend widgets | Also needs `trendBy`. Without it the widget shows "Invalid configuration -- A 'Trend By' must be selected". |
| `pivot-table` | Needs `newReporting: true`, `dataCategory: 'group'`, two `groupBy` items with `categoryIndex` 0 and 1, `metrics[].id`, `numberFormat: { customFormat: false }`, and the three keys `showFirstGroupAggregate`, `showSecondGroupAggregate`, `showTotalAggregate` set to `true`. |
| `single-score` | Set `showZero: true`. If not, a count of zero shows "No score". `height: 7` is enough. |
| `geomap` | `mapSysId` is a `sys_report_map` sys_id. |
| `indicator-scorecard` | `indicators[].id` from `pa_indicators`. `breakdowns[].breakdownId` from `pa_breakdowns`. `scorecardType` is `'list'` or `'pivot'`. `sourceType` is `'1'` manual, `'0'` condition, or `'2'` indicator group. |
| `list` | Uses `headerTitle` and `show*` keys. `columns` is one text with commas. |
| `list-simple` | Uses `listTitle`, `query`, `fixedQuery` and `hide*` keys. |
| `calendar-report` | `componentTitle`, `table`, `startDateField`, `endDateField` or `hideEndDate: true`, `eventDisplayFields` |
| `heading` | `{ label, variant, level }`, also `align`, `hasNoMargin`, `wontWrap`. Use `width: 48, height: 3`. |
| `rich-text` | `{ html }` |
| `image` | `{ src: '/<db_image.name>' }` |
| `filter` | `datasource`, `targets[]`, `filterName`, `filterComponentType` (`'multiselect'`, `'singleselect'` or `'date'`) |
| `filter-group` | Keeps its filters in `groupConfiguration.filters[]`. |

A list widget sorts only through the query, with `^ORDERBY<field>` or `^ORDERBYDESC<field>`. [SDK]

A widget that follows a filter needs `followFilters: true`. It usually needs `filterConfigurations: '@state.parFilters'`. [SDK]

The `sys_report_map` sys_ids in the guide: [SDK]

| Map | sys_id |
|---|---|
| World | `93b8a3a2d7101200bd4a4ebfae61033a` |
| United States of America | `6ee51951d7320200bd4a4ebfae610354` |
| Europe | `e20fb587d7230200bd4a4ebfae610322` |
| United Kingdom | `fd851380d7030200bd4a4ebfae610361` |
| Canada | `eeef56050fb012009f5a8fbce1050e06` |
| Australia | `5f1c0d3c0fb012009f5a8fbce1050e2e` |
| India | `04197a82d7301200bd4a4ebfae6103bd` |
| Germany | `25d6b682d7301200bd4a4ebfae610319` |

### 13.7.8 Examples

The landing dashboard from the workspace guide: [SDK]

```ts
import { Dashboard } from '@servicenow/sdk/core';

Dashboard({
  $id: Now.ID['incident_dashboard'],
  name: 'Incident Dashboard',
  tabs: [{
    $id: Now.ID['overview_tab'],
    name: 'Overview',
    widgets: [
      {
        $id: Now.ID['open_incidents_widget'],
        component: 'single-score',
        componentProps: {
          dataSources: [{
            label: 'Incident', sourceType: 'table',
            tableOrViewName: 'incident', filterQuery: '',
            id: 'data_source_1',
          }],
          headerTitle: 'Open Incidents',
          metrics: [{
            dataSource: 'data_source_1', id: 'metric_1',
            aggregateFunction: 'COUNT', axisId: 'primary',
          }],
        },
        height: 14, width: 14, position: { x: 0, y: 0 },
      },
      {
        $id: Now.ID['incidents_by_priority_widget'],
        component: 'vertical-bar',
        componentProps: {
          dataSources: [{
            label: 'Incident', sourceType: 'table',
            tableOrViewName: 'incident', filterQuery: '',
            id: 'data_source_1',
          }],
          headerTitle: 'Incidents by Priority',
          metrics: [{
            dataSource: 'data_source_1', id: 'metric_1',
            aggregateFunction: 'COUNT', axisId: 'primary',
          }],
          groupBy: [{
            groupBy: [{ dataSource: 'data_source_1', groupByField: 'priority' }],
            maxNumberOfGroups: 10, showOthers: false,
          }],
          sortBy: 'value',
        },
        height: 14, width: 17, position: { x: 14, y: 0 },
      },
    ],
  }],
  visibilities: [{
    $id: Now.ID['dashboard_visibility'],
    experience: assetWorkspace,
  }],
  permissions: [],
});
```

Permissions and visibility by reference: [SDK]

```ts
permissions: [
    {
        $id: Now.ID['user-permission'],
        canRead: true, canShare: true, canWrite: true, owner: true,
        user: Now.ref('sys_user', { sys_id: '6816f79cc0a8016401c5a33be04be441' }),
    },
    {
        $id: Now.ID['group-permission'],
        group: Now.ref('sys_user_group', { sys_id: 'abc123def456group' }),
        canRead: true, canWrite: false, canShare: false, owner: false,
    },
    {
        $id: Now.ID['role-permission'],
        role: Now.ref('sys_user_role', { sys_id: 'xyz789abc012role' }),
        canRead: true, canWrite: true, canShare: false, owner: false,
    },
],
visibilities: [
    {
        $id: Now.ID['visibility-1'],
        experience: Now.ref('sys_ux_page_registry', { sys_id: 'abc123def456789' }),
    },
],
```

## 13.8 `Acl()` for UX types

An access control list rule (ACL) is a record that allows or denies an operation. The table is `sys_security_acl`. Chapter 15 covers the UX ACL types.

### 13.8.1 Types

The `type` property of `Acl()` takes these values. [SDK]

```
'pd_action' | 'record' | 'client_callable_flow_object' | 'client_callable_script_include'
| 'processor' | 'ui_page' | 'ux_data_broker' | 'graphql' | 'rest_endpoint'
| 'ux_page' | 'ux_route' | 'aiux_page' | 'aiux_widget' | 'aiux_experience' | string
```

| Fluent `type` | Meaning in the SDK document | Value in `sys_security_acl.type` |
|---|---|---|
| `ux_route` | "UX routes (use for workspace ACLs)" | `b9eb8a1b873303002941b53046cb1234` |
| `ux_page` | "UX pages" | `b9eb8a1b873303002941b53046cb0b18` |
| `ux_data_broker` | "UX data broker scripts" | `6d9c40e9531210101cb3ddeeff7b12f6` |
| `aiux_page` | not covered here | `f7ca0655ff258310ef9affffffffff73` |
| `aiux_widget` | not covered here | `3bca0655ff258310ef9affffffffff78` |
| `aiux_experience` | not covered here | `fe7c98ae06cd5e401fb2469d3397df2b` |

Evidence: [SDK]. The `ux_route` sys_id is the same one that UI Builder writes. [TEST] On dev435256 the first three sys_ids are rows of the table `sys_security_type`. Their names are `ux_route`, `ux_page` and `ux_data_broker`. [PDI]

### 13.8.2 How the build makes the ACL name

The build makes `sys_security_acl.name` in this order. [SDK]

1. `dataBroker`, if it is set.
2. `name`, if it is a string.
3. `<table>.<field>`, if `field` is set.
4. `table`.

Test UIBT-81 confirms point 1. The `Acl()` call had `dataBroker` set to the sys_id of a data broker. The `sys_security_acl.name` on the instance is that sys_id. [TEST]

### 13.8.3 The route ACL: sources that do not agree

**The guide.** The workspace guide uses `table: 'now'` and `field: 'asset-management.*'`. It says: "ACL field MUST match workspace path + `.*`". With the naming rule above, the ACL name is `now.asset-management.*`. [SDK]

One public GitHub project uses the same form: `table: "now"` and `field: "ticket-workspace.*"`. That project is an application in global scope. [GH]

**The official documents.** The Fluent `Acl` reference on the ServiceNow documentation site says the `table` property "only applies and is required if the type property is one of the following values: ux_data_broker, ux_page, ux_route, pd_action, or record". [DOC] That text agrees with the guide. It does not agree with the warning in the build code below.

**The build code.** For `ux_route` and `ux_page`, the build gives this warning. [SDK]

```
The 'table' and 'field' properties are deprecated for 'ux_route' ACLs and will be ignored. Use the 'name' property instead.
```

The API document also treats these two types as types with a `name`. [SDK] The SDK documents give no `name:` example for `ux_route`. The naming code still reads `table` and `field` when `name` is absent. [SDK]

Test UIBT-133 shows that the warning text is wrong for SDK 4.14.3. [TEST] The source was `Acl({ $id, type: 'ux_route', operation: 'read', table: 'now', field: 'uibm-t133.*', roles: ['canvas_user'] })`, with no `name`.

- The build gives the warning as `warning TS11`, and no error.
- The built XML holds `<name>now.uibm-t133.*</name>`. So the build does not ignore `table` and `field`. With no `name`, the ACL name is `<table>.<field>`.
- On the instance, `sys_security_acl.name` is `now.uibm-t133.*`, with the type `ux_route` and the operation `read`. The instance filled `local_or_existing` = `Existing`. The `sys_security_acl_role` row names `canvas_user`.
- `now-sdk transform` rewrote the call to `localOrExisting: 'Existing', name: 'now.uibm-t133.*'`. It removed `table` and `field`.

That test did not check the effect of this ACL on access. Test UIBT-106 did. [TEST] A user with `canvas_user` opens the page, and a user with no role gets "Access Denied". So a Fluent `Acl()` route ACL works at run time (chapter 15, section 15.4.11).

**Our test.** UI Builder made a route ACL for an experience in each scope. [TEST]

| Scope of the experience | `sys_ux_page_registry.path` | `sys_security_acl.name` that UI Builder wrote |
|---|---|---|
| `x_906694_tt10` | `uibm-uib-scoped` | `x.906694.uibm-uib-scoped.*` |
| Global | `uibm-uib-global` | `now.uibm-uib-global.*` |

One public application shows the same rule on another instance. Its scope is `x_1183263_servic_0`. Its path is `cafteria-management-workspace`. UI Builder wrote the ACL name `x.1183263.cafteria-management-workspace.*`, with the role `canvas_user`. [GH]

The ACL name follows the URL prefix. The guide's value `now.<path>.*` fits a global scope. It does not match the name that UI Builder writes for an `x_` scope. [TEST] Chapter 18 gives the full rule and one case that does not fit it.

From these facts, the Fluent form for an `x_` scope is this. It was an inference at first. Test UIBT-80 then built and installed this form, with the name `x.906694.uibm-t80.*`. [TEST]

```ts
Acl({
    $id: Now.ID['uibm_route_acl'],
    type: 'ux_route',
    operation: 'read',
    localOrExisting: 'Existing',
    name: 'x.906694.uibm-scoped.*',
    roles: ['canvas_user'],
})
```

The install of test UIBT-80 wrote the `sys_security_acl` row and the `sys_security_acl_role` row. The build wrote a made-up sys_id for the role, with the attribute `name="canvas_user"`. The install found the real role by name and stored its sys_id. [TEST]

Test T10/C of prompt v1.0 (2026-11-29) showed the same rule for a role that the source makes itself, and its risk. [TEST] The source made the role `uibm_p10_viewer` with `Record()` on `sys_user_role` and named it in `Acl({ roles: ['uibm_p10_viewer'] })`.

- The build found the role of the same source. The built role row held `<sys_user_role name="uibm_p10_viewer">587cf4576d3c887bdc21648054c24e73</sys_user_role>`, the sys_id of the `Record()`.
- A role of that name already existed on the instance (made by test T10/A). The install dropped the `Record()` role with no log line (section 13.20, row 27).
- The install then bound the ACL to the existing role of the same name, `fd40b260a05943cd20cc2325393095ef`. The ACL worked at run time.

So `Acl()` binds a role by name when the sys_id is missing on the target. The ACL can then depend on a role of another application. If that application is removed, the ACL points at a deleted role. Check `sys_user_role` by `name` before the install. The detail is in `tests/prompt-v1/T10/C/result.md`.

With a free name in the scope of the app this works. In test PV110-T10 a `Record()` wrote the role `x_906694_uibm_k10.viewer`. The instance stored it with the given sys_id, the suffix `viewer` and the scope of the app. `Acl()` bound its role row to that sys_id. [TEST]

**One route with its own ACL (test OPS-1).** [TEST] The app has a wide ACL `x.906694.ops-floor.*` for its role `player` and a second `Acl()` call, `x.906694.ops-floor.shift-desk`, for its role `lead`. A user with only the role `player` opened the other pages and was refused on the Shift desk. So the rule of chapter 15, section 15.4.11, also holds for route ACLs from Fluent.

**A route ACL for every signed-in user.** The error pages of an experience need an ACL that names no role of the app. Test OPS-1 used the security attribute `user_is_authenticated`:

```ts
Acl({
    $id: Now.ID['f30ea146db42b104218f0915f70bd6fe'],
    type: 'ux_route',
    operation: 'read',
    localOrExisting: 'Existing',
    name: 'x.906694.ops-floor-wallboard.no-access',
    securityAttribute: 'user_is_authenticated',
})
```

The call builds with no role. On the instance, `sys_security_acl.security_attribute` shows "UserIsAuthenticated". [TEST] Nobody opened the error page as a refused user, so the effect in a browser is not tested. [UNSURE] Chapter 15, section 15.4.14, has the reason for this ACL.

Both open points of this test are now settled. [TEST]

- UI Builder still shows "Roles: No roles found" for this experience, although the ACL pair exists. Test UIBT-112 found the cause. UI Builder 30.1.12 looks up the ACL name `now.<path>.*` in every scope. The working name in an `x_` scope is `x.<company code>.<path>.*`, so UI Builder does not find it. Its Roles label is wrong for `x_` scope pages in both directions (chapter 15, section 15.4.11).
- Test UIBT-106 opened this page with real logins of test users. A user with `canvas_user` got the page. A user with no role got "Access Denied".
- Test UIBT-112 proved that the name form decides. An ACL `x.906694.uibm-t112x.*` with a custom role refused a user who has only `canvas_user`. An ACL `now.uibm-t112y.*` on an `x_` scope experience is ignored at run time.

Test UIBT-09 tested the same kind of pair from an update set, in Global. There the pair lets in only users with the role, and `admin` (section 15.4.9). [TEST]
One security rule goes with every route ACL. A refused page still runs its data resources. The route ACL protects the view, not the data (chapter 15, section 15.4.11). [TEST]

Our Fluent workspaces had no route ACL. Both opened in our browser test. [TEST] The test notes do not record the roles of the test user. Test UIBT-09 later showed the rule for a Global experience with no route ACL of its own. Two `ux_route` ACLs with the name `*` decide. The user needs `canvas_user` or one of three App Engine Studio roles. A user with no role gets "Access Denied" (section 15.4.9). [TEST] Test UIBT-106 opened the Fluent workspace `/x/906694/uibm-t82` as users without the role `admin`. The same rule holds there: `canvas_user` opens it, and a user with no role gets "Access Denied". [TEST]

### 13.8.4 Data broker ACLs and other facts

A data broker is a record that gets or changes data for a page. Chapter 5 covers it.

An ACL of type `ux_data_broker` must have `dataBroker`, or `table` and `field`. It cannot have both. [SDK] `dataBroker` is a sys_id or a `Record<'sys_ux_data_broker'>`. [SDK] The error texts are these. [SDK]

```
ACL of type 'ux_data_broker' must have either a 'dataBroker' property or 'table' and 'field' properties defined
'dataBroker' must be a valid GUID or a Record<'sys_ux_data_broker'>
```

Test UIBT-81 shows a limit of the `Record` form. A `Record()` of the child table `sys_ux_data_broker_transform` fails the type check. The form `dataBroker: <constant>.$id` fails too. Only the sys_id string works. [TEST] The error text is this. [TEST]

```
Type 'Record<"sys_ux_data_broker_transform">' is not assignable to type 'string | Record<"sys_ux_data_broker">'
```

So the data broker row needs a 32-hex `Now.ID` key. Section 13.2.6 covers that key.

Other facts about `Acl()`. [SDK]

- The build writes roles to `sys_security_acl_role`. It finds each row by `sys_security_acl` and `sys_user_role`.
- `adminOverrides` has the default `true`.
- `decisionType` has the default `'allow'`.
- The tests T7/C, T8/C and T9/C of prompt v1.0 (2026-11-29) confirm the defaults. [TEST] An `Acl()` call with no `active`, `adminOverrides` or `decisionType` built XML with `active` = `true`, `admin_overrides` = `true` and `decision_type` = `allow`, and the rows read back that way (`tests/prompt-v1/results-T7-T9.md`). This differs from a raw `sys_security_acl` row with no such fields, where `active` and `admin_overrides` stay `false` (chapter 18, section 18.11, item 123).
- The build warns: "ACLs must have at least one of the following: roles, security_attribute, condition, or script".
- The build writes the same name into `sys_security_acl.name` and `sys_security_acl.sys_name`.

A ServiceNow community article gives one more fact. It is not an official document. It says a transform data broker needs an ACL of type `ux_data_broker` with the operation `execute`. The ACL name is the sys_id of the data broker. Without the ACL, UI Builder shows "ACL failed for databroker". Test UIBT-27 confirmed the ACL rule. [TEST] UIBT-27 At runtime the error text was "ACL failed for data_broker with no defined failure result." The test did not check the message in UI Builder. This fits the naming rule in 13.8.2: with `dataBroker` set, the ACL name is the `dataBroker` value. Test UIBT-81 wrote such an ACL with the operation `execute` and the role `canvas_user`. The data broker then ran on a page for `admin`. [TEST] Test UIBT-27 tested the other cases with an update set. A transform data broker with no ACL fails for every user, also for `admin`. An ACL with the operation `read` fails for every user too (section 15.4.10). [TEST]

## 13.9 `UiAction()` workspace options

A UI action is the classic button record in `sys_ui_action`. `UiAction()` has a `workspace` object for configurable workspaces. [SDK] Chapter 10 covers the action records.

### 13.9.1 Properties

| Fluent property | Type | Default | `sys_ui_action` field |
|---|---|---|---|
| `workspace.isConfigurableWorkspace` | `boolean` | `false` | `format_for_configurable_workspace` |
| `workspace.showFormButtonV2` | `boolean` | `false` | `form_button_v2` |
| `workspace.showFormMenuButtonV2` | `boolean` | `false` | `form_menu_button_v2` |
| `workspace.clientScriptV2` | `string` | none | `client_script_v2` |
| `client.isUi11Compatible` | `boolean` | `false` | `ui11_compatible` |
| `client.isUi16Compatible` | `boolean` | `false` | `ui16_compatible` |

Evidence: [SDK].

Rules. [SDK]

- The build fails when `isConfigurableWorkspace` is `true` and both button properties are `false` or absent. The document explains that the action "has no button or menu entry rendered, so it becomes unreachable".
- The build fails with "Module scripts (sys_module) cannot be used on client-side UI Actions".
- The workspace client script has this form: `` clientScriptV2: `function onClick(g_form) { ... }` ``.
- `g_modal` is "available in workspace context".
- Two client UI actions can use the same function name. The guide says: "While Workspace/Lit UI handles this correctly with closures, UI16 may execute the wrong function".

All six `sys_ui_action` fields in the table exist on dev435256. [PDI]

### 13.9.2 Two more records by hand

`UiAction()` does not make the records that put the button on a workspace form. The guide says two more records "must be created explicitly" with `Record()`. Without them the button does not show in a workspace. [SDK]

The guide adds one step first. Query the instance for a `sys_ux_form_action` row with the same `ui_action` and `table`. Make a new row only if none exists. [SDK]

**Several rows with an empty `ui_action` stop the build (test OPS-1).** [TEST] A `sys_ux_form_action` row for a declarative action has no UI action. The SDK uses the field `ui_action` as the key of this table. So two or more `Record()` rows with an empty `ui_action` count as duplicates, and the build ends with an error that names one row several times. One such row builds. Write the others as XML files in the metadata folder (13.10.5). Test OPS-1 has five form action rows on the instance: four declarative ones from XML files and one with a UI action from `Record()`.

| Table | Field | Value |
|---|---|---|
| `sys_ux_form_action` | `table` | the table of the UI action |
| | `ui_action` | the UI action |
| | `action_type` | `ui_action` |
| | `active` | `true` |
| | `name` | the name of the UI action |
| `sys_ux_form_action_layout_item` | `table` | the table of the UI action |
| | `name` | the name |
| | `label` | the button text |
| | `color` | see the map below |
| | `overflow` | from `form_menu_button_v2` |
| | `order` | a number |
| | `active` | `true` |
| | `item_type` | `action` |
| | `action` | the `sys_ux_form_action` row |

Evidence: [SDK].

The guide maps the classic button style to the workspace colour. [SDK]

| `sys_ui_action.form_style` | `sys_ux_form_action_layout_item.color` |
|---|---|
| `primary` | `primary` |
| `primary-ai` | `primary-ai` |
| `secondary-ai` | `secondary-ai` |
| `destructive` | `primary-negative` |
| `unstyled` | `secondary` |

### 13.9.3 Example

The full example from the guide: [SDK]

```ts
import { UiAction, Record } from '@servicenow/sdk/core'

const deleteRequest = UiAction({
    $id: Now.ID['confirm-delete'],
    table: 'x_myapp_request',
    name: 'Delete Request',
    actionName: 'confirm_delete',
    showUpdate: true,
    form: { showButton: true, style: 'destructive' },
    client: { isClient: true, onClick: 'confirmDelete()' },
    workspace: {
        isConfigurableWorkspace: true,
        showFormButtonV2: true,
        clientScriptV2: `function onClick(g_form) {
            if (confirm('Are you sure you want to delete this request?')) {
                g_form.submit();
            }
        }`,
    },
    script: `function confirmDelete() {
        if (confirm('Are you sure you want to delete this request?')) {
            gsftSubmit(null, g_form.getFormElement(), 'confirm_delete');
        }
    }`,
})

const deleteFormAction = Record({
    $id: Now.ID['confirm-delete-form-action'],
    table: 'sys_ux_form_action',
    data: {
        table: 'x_myapp_request',
        ui_action: deleteRequest,
        action_type: 'ui_action',
        active: true,
        name: 'Delete Request',
    },
})

Record({
    $id: Now.ID['confirm-delete-layout-item'],
    table: 'sys_ux_form_action_layout_item',
    data: {
        table: 'x_myapp_request',
        name: 'Delete Request',
        label: 'Delete Request',
        color: 'primary-negative',
        overflow: false,
        order: 100,
        active: true,
        item_type: 'action',
        action: deleteFormAction,
    },
})
```

The documents do not agree with each other on one point. A second example in the guide writes `ui_action: Now.ID['approve-request']` and `action: Now.ID['approve-request-form-action']` inside `data`. The `Record()` document warns against that form: "Do not use `Now.ID["key"]` inside `data` … the literal key string is written to the database". [SDK] Use the record constant, as the example above does.

One more fact from the build code. The plugin for Now Assist skills writes `sys_ui_action` and `sys_ux_form_action` rows by itself for a skill. It uses `action_type: 'ui_action'`. It finds the `sys_ux_form_action` row by the field `ui_action`. [SDK]

The examples repository has a `uiaction-sample` project. Its `workspace` object sets `isConfigurableWorkspace`, `showFormButtonV2` and `showFormMenuButtonV2` to `true`, and it sets `clientScriptV2`. [GH]

## 13.10 `Record()` for `sys_ux_*` tables

### 13.10.1 The function

`Record()` writes one row in any table. The SDK document says: "Create a record in any table. This is a low-level function typically used as a fallback when the specific record type or metadata does not have its own dedicated API." [SDK]

| Property | Type | Required | What it does |
|---|---|---|---|
| `$id` | id, with `Now.ID['...']` | yes | The sys_id of the row |
| `table` | `string` | yes | The table name |
| `data` | object: field name to `string \| number \| boolean \| string[] \| Record` | yes | The field values |
| `$meta` | object | no | `installMethod` |

Evidence: [SDK].

Rules. [SDK]

- `Record()` "does not populate fields with their platform default values". It sets only the fields in `data`. This sentence describes the build output only. The built XML has no element for a field that `data` leaves out. But every built element has the attribute `apply_defaults="true"`, and the instance fills the dictionary defaults at install (test UIBT-226). [TEST] Examples with no element in the file: `sys_ux_page_registry.active` = `true`, where an update set commit gives `false`. `sys_security_acl.active` and `admin_overrides` = `true`. `sys_ux_app_route.order` = `0` and `sys_ux_page_property.order` = `1000`. `sys_ux_client_script_include.access` = `package_private`. `{}` in `sys_ux_macroponent.keyboard_shortcuts`, `form_factors` and `style_config`. A field that only a business rule fills stays empty. [TEST]
- For a reference field, pass the record constant. For a platform record, pass the sys_id as a string.
- Do not use `Now.ID[...]` inside `data`.
- Do not pass a `Role` object in a text field of `data`. In test OPS-1, `roles` on a `sys_app_module` row took the exported `Role` constant. The build gave no error, and the instance stored the text `[object Object]`. A list of role names works: `roles: ['x_906694_opsfloor.lead']`. [TEST] `Acl()`, `ApplicationMenu()` and `containsRoles` of `Role()` do take the `Role` object. [TEST]

### 13.10.2 Does it accept `sys_ux_*` tables?

Yes. Three kinds of evidence agree.

- The SDK's own guide writes `sys_ux_form_action` and `sys_ux_form_action_layout_item` with `Record()`. [SDK]
- The build code has no list of forbidden tables for `Record()`. [SDK]
- Our test wrote three `sys_ux_*` rows with `Record()` in two applications. The build gave no error and no warning. The install gave no error. [TEST]

The three rows from our test: [TEST]

```ts
export const uibmBroker = Record({
    $id: Now.ID['uibm_broker_transform'],
    table: 'sys_ux_data_broker_transform',
    data: {
        name: 'UIBM Probe Transform',
        description: 'Scope write test transform data broker',
        schema_version: '1.0.0',
        private: false,
        batch_exclude: false,
        mutates_server_data: false,
        props: '[]',
        script: `function transform(input) {
    return 'uibm probe: ' + gs.getCurrentScopeName();
}`,
    },
})

export const uibmClientInclude = Record({
    $id: Now.ID['uibm_client_script_include'],
    table: 'sys_ux_client_script_include',
    data: {
        name: 'UIBMProbeInclude',
        access: 'package_private',
        script_api_version: '2.0.0',
        script: `function include({imports}) {
    return 'uibm probe include';
}`,
    },
})

export const uibmPageProperty = Record({
    $id: Now.ID['uibm_page_property'],
    table: 'sys_ux_page_property',
    data: {
        name: 'uibmProbe',
        suffix: 'uibmProbe',
        type: 'string',
        value: 'probe value Scoped',
        description: 'Scope write test page property',
        order: 1000,
        page: uibmWorkspace,
    },
})
```

The built XML for the page property. The `page` field holds the sys_id of the workspace. The build resolved the constant `uibmWorkspace`. [TEST]

```xml
<sys_ux_page_property action="INSERT_OR_UPDATE" apply_defaults="true">
  <sys_id>c0a97c6017de43b39a30ca284236e36a</sys_id>
  <sys_scope display_value="x_906694_uibm_a">6388e0404f5e45199962da3ba184869c</sys_scope>
  <sys_update_name>sys_ux_page_property_c0a97c6017de43b39a30ca284236e36a</sys_update_name>
  <description>Scope write test page property</description>
  <name>uibmProbe</name>
  <order>1000</order>
  <page>4a8d8a1ea1ee461287561c172073c295</page>
  <suffix>uibmProbe</suffix>
  <type>string</type>
  <value>probe value Scoped</value>
</sys_ux_page_property>
```

The built XML holds only the fields from `data`. It holds no `api_name` and no `unique_name`. [TEST] The build wrote the `script` fields as the source gave them. [TEST]

The tests UIBT-80 to UIBT-82 add the tables of a page. `Record()` rows for `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_client_script` and `sys_uib_screen_test_values` built and installed. [TEST] `Record()` rows for `sys_ux_app_config` and `sys_ux_page_registry` did too (test UIBT-80). [TEST] Every field of the built XML was the same on the instance. [TEST]

### 13.10.3 Typed and untyped tables

The SDK ships type files for about 190 common tables. [SDK] The 4.13.3 copy holds type files for these user interface tables: `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_page_registry`, `sys_ux_screen`, `sys_ux_screen_type`, `par_component`, `sys_ui_view`, `sysrule_view`, `sysrule_view_workspace`, `sys_ui_list_control` and `sys_ui_action`. [SDK] We did not check this list for 4.14.3. [UNSURE]

Other `sys_ux_*` tables have no type file in the package. The author has two choices. [SDK]

- Accept `data` with no types. Our test did this. [TEST]
- Download the types with `now-sdk dependencies --add tables <sys_id> --scope global`.

The generic record plugin has a set of tables with script fields. The set holds `sys_script_fix`, `sys_processor`, `sys_ux_client_script`, `sys_ux_client_script_include`, `sys_ux_data_broker_transform`, `sys_ux_data_broker_scriptlet` and `sys_relationship`. [SDK] So four UX tables are in that set. Test UIBT-133 shows the effect: none on the script text. [TEST] The set has the name `CommonNowUnitScriptTables` in the file `sdk-build-plugins/dist/record-plugin.js`. Its comment says that NowUnit extracts and tests the scripts of these tables. For these tables the build keeps `sys_name` in `data`. For every other table it drops `sys_name`.

The test wrote four rows: two in `sys_ux_data_broker_transform` and two in `sys_ux_data_broker_scriptlet`. [TEST]

| Script source | Built XML | Instance |
|---|---|---|
| A template string in the `.now.ts` file | Plain element text. `<`, `>` and `&` are entities. `\\s` becomes `\s`, `\${` becomes `${`, and an escaped backtick becomes a backtick. | The text as meant |
| `Now.include('./t133/transform.server.js')` or `Now.include('./t133/scriptlet.js')` | A CDATA block with the file text | The file text |

No field of the four rows differs from the built XML. The instance filled only `batch_exclude` = false and `sys_name`. All four scripts run on a page with no console error. [TEST] A file name `*.server.js` and a plain `*.js` both work with `Now.include`. In the page `data` field, the type of a scriptlet is `"type":"SCRIPTLET"`. [TEST] Test UIBT-80 covers `sys_ux_client_script`. `sys_ux_client_script_include` works too: test OPS-1 installed seven includes as `Record()` rows and test PV110-T13 one, each with its `api_name` written in the source. The client scripts of the pages import them and run. [TEST]

### 13.10.4 Limits of `Record()` for UI Builder work

- **No JSON help.** UI Builder content is JSON text in string fields. Examples are `sys_ux_macroponent.composition`, `sys_ux_macroponent.data`, `sys_ux_macroponent.layout`, `sys_ux_macroponent.props`, `sys_ux_macroponent.internal_event_mappings`, `sys_ux_screen.macroponent_config` and `sys_ux_page_property.value`. `Record()` has no schema and no check for that JSON. The SDK's own workspace plugin only holds ready-made strings. [SDK]
- **No builder logic.** Nothing that UI Builder does on save runs. The author must write every generated id. [SDK] Dictionary defaults are different: the install applies them (test UIBT-226). [TEST] A default that only the builder writes still needs the author.
- **No business rules on install.** Section 13.16 shows two fields that stay empty for this reason. [TEST] The author can write both fields in `data`, and the install keeps them (tests UIBT-80 to UIBT-82). [TEST] Test UIBT-226 saw no rule run in five installs. The install made no helper row of a declarative action and computed no `specificity`. [TEST]
- **No conversion back to `Workspace()`.** A `sys_ux_page_registry` row from `Record()` does not convert to a `Workspace()` call. [SDK]
- **No attachment rows.** The build drops `Record()` rows of `sys_attachment` and `sys_attachment_doc` with no error (test OPS-1). [TEST] `Now.attach` serves image fields only. [SDK] Section 13.10.5 has the way around.

The SDK document gives its own advice for builder work. Do the work on the platform. Then pull it into the project with `now-sdk transform`. [SDK]

### 13.10.5 Tables, choices, attachments and rights beside the page rows

A page with its own data needs more than `sys_ux_*` rows. Two tests of 2026-12-24 on dev435256 wrote both kinds in one Fluent project: the game app of test OPS-1 and the small game of test PV110-T13 (chapter 18, section 18.13.16).

**Tables.** `Table()` calls work in the same project as the `Record()` rows of a page. [TEST] Test PV110-T13 put one `Table()` and two `Acl()` calls (operations `read` and `report_view`) in a file of their own, beside the page source that the converter `to_fluent.py` wrote. The app built, installed with no error and saved one row for each game. A user with only `itil` saw the bar chart on this table (chapter 7, section 7.4.12). Test OPS-1 has four tables. A column with `unique: true` refused a second row with the same value there. [TEST]

**Rows of your own data table arrive only once.** [TEST AD2027] The game ships seven rows of an own table with `Record()`. The first install wrote them. A later install with a new number in the source ended well, but all seven rows kept the old number. The CLI said nothing. `sys_upgrade_history_log` has the message: `disposition` 9 ("Skipped Error"), "Skipping because coalesced record already exists with a different scope". The table does not extend `sys_metadata`, so its rows have no `sys_scope`. To change such rows later, write them with a script after the install. After each install, look for `disposition` = 9.

**Choice columns need `dropdown`.** `ChoiceColumn({ choices })` with no `dropdown` builds `choice="0"`. After the install `sys_dictionary.choice` is empty. The labels are in `sys_choice`, but the platform does not use them. Every list, form, chart and card of test OPS-1 showed the value `live_queue` in place of the label "Live Queue". [TEST] This form shows the labels:

```ts
mode: ChoiceColumn({
    label: 'Mode',
    dropdown: 'dropdown_with_none',
    choices: {
        runbook: { label: 'Runbook', sequence: 0 },
        live_queue: { label: 'Live Queue', sequence: 1 },
    },
}),
```

| `dropdown` | `sys_dictionary.choice` after the install | Evidence |
|---|---|---|
| left out | empty | [TEST] |
| `'dropdown_with_none'` | 1 | [TEST] |
| `'dropdown_without_none'`, with a `default` | 3 | [TEST] |

After the change the labels showed in the browser. [TEST]

**Rows that must travel as XML.** Some rows cannot be `Record()` calls: attachments, and several form actions with no UI action (13.9.2). The metadata folder takes them. Put one file for each parent row in `<metadataDir>/update/<table>_<sys_id>.xml` and name the folder in `now.config.json`: [TEST]

```json
{
    "scope": "x_906694_opsfloor",
    "scopeId": "7fc419f54fb84823b81a84288b24a315",
    "name": "Ops Floor",
    "metadataDir": "src/native/assets/metadata"
}
```

A file holds the parent row and its child rows in one `<record_update>`:

```xml
<record_update table="sys_ux_theme_asset">
  <sys_ux_theme_asset action="INSERT_OR_UPDATE"> ... name, category = image ... </sys_ux_theme_asset>
  <sys_attachment action="INSERT_OR_UPDATE"> ... table_name, table_sys_id = the asset ... </sys_attachment>
  <sys_attachment_doc action="INSERT_OR_UPDATE"> ... position, length, data (base64) ... </sys_attachment_doc>
</record_update>
```

Test OPS-1 shipped nine such files: four theme assets with their attachments (two SVG images and two WOFF2 fonts), four form actions and one ribbon setting with its `sys_variable_value` rows. The four assets with their attachments and the form actions are on the instance after the install. [TEST] When the picture of such an asset changes, give the asset a new sys_id, or the page goes on with the old picture (chapter 11, section 11.13.7). [TEST AD2027]

The build says nothing when the files stand in another folder and the key `metadataDir` is missing. They are then not in the package. [TEST] So check after each build that every file is in `dist/app/update/`.

**Cross scope rights.** Both apps have `runtime_access_tracking` = `permissive`. The first server call to each global API made a `sys_scope_privilege` row. The install made none. Test OPS-1 got eight rows on the first calls and a ninth, `GlideRecord.update`, when a later part of the app ran. Test PV110-T13 had two rows after the first saved game: `GlideRecord.setValue` and `GlideRecord.insert`. [TEST] These rows are not in the source, so the package does not carry them. `CrossScopePrivilege()` puts them there:

```ts
CrossScopePrivilege({
    $id: Now.ID['2970375e83dd1b50d6401665eeaad393'],
    operation: 'execute',
    status: 'allowed',
    targetName: 'GlideRecord.insert',
    targetScope: 'global',
    targetType: 'scriptable',
})
```

- `$id` can be the sys_id of the row that the platform made. The install then keeps one row, not two. [TEST]
- **With another `$id`, the row of the platform blocks the row of the package.** [TEST AD2027] The platform had made two rows by itself while the app ran. The package had the same rights with other sys_ids, and the unique index of the table refused them. Every install logged a failed INSERT and still said that it was completed. After the two rows of the platform were deleted, the next install wrote the rows of the package. This was seen on one instance, before and after the change. So use the sys_id of the platform's row, or delete that row before the install.
- With the rows in the package, the platform added no other row in two tests: three rows for a broker that inserts into `incident` (test PV110-T4, as `admin`), and two rows for ten saved games (the second run of test PV110-T13). [TEST]
- `operation` `execute` goes with the target types `scriptable` and `sys_script_include`. The operations `read`, `write`, `create` and `delete` go with `sys_db_object`. [SDK]
- A read of another table is one more kind of row. In test PONDLIGHT the first save made four rows: `GlideRecord.insert`, `GlideRecord.setValue` and `GlideDigest.getSHA256Hex` as `scriptable`, and `read` on `sys_user` as `sys_db_object`. [TEST PONDLIGHT] The last one most likely comes from `getDisplayValue` on a reference field. [UNSURE]
- Leave out the rows that your own test scripts made. Test OPS-1 had 19 rows on the instance and 15 calls in the source. A script that runs in the scope of the app makes such rows when it reads a table of the platform, here six of `sys_ux_*` and the like, or follows a reference with a dot: `run.player.user_name` gave `ScopedGlideElement`. So run test scripts in the global scope. [TEST AD2027]
- What happens on another instance with no such rows and a stricter setting is not tested. [UNSURE]

Chapter 14, section 14.12.2, has the table and its fields.

## 13.11 Classic layout records that a workspace reads

A workspace list and a workspace form read a view. A view is a named layout, a row in `sys_ui_view`. Fluent can write views and classic layouts. [SDK]

| Function or table | Records | Main properties |
|---|---|---|
| `List()` | `sys_ui_list`, `sys_ui_list_element` | `table`, `view`, `columns`, `parent`, `relationship` |
| `Form()` | `sys_ui_form`, `sys_ui_form_section`, `sys_ui_section`, `sys_ui_element`, `sys_ui_annotation` | `table`, `view`, `roles`, `sections[]` |
| `Record()` on `sys_ui_view` | `sys_ui_view` | `name`, `title`, `hidden`, `roles` |
| `Record()` on `sysrule_view` | `sysrule_view` | `name`, `table`, `view`, `condition`, `match_conditions`, `device_type`, `active`, `advanced`, `script`, `overrides_user_preference`, `order` |
| `Record()` on `sys_ui_list_control` | `sys_ui_list_control` | `name`, `related_list`, `omit_new_button`, `omit_edit_button` and more |
| `ApplicationMenu()` | `sys_app_application` | Modules need `Record()` on `sys_app_module`. |

Evidence: [SDK].

Facts that matter for workspaces.

- `List()` needs no `$id`. The document says: "IDs are derived from `table + view + parent + relationship`". [SDK]
- `List()` allows one level of dot-walk in a column. A dot-walk is a field name that reaches a field of a referenced record with a dot. [SDK]
- A `List()` column is a field name, or an object `{ element, position, sum, averageValue, minValue, maxValue }`. [SDK]
- The `view` of `List()` and `Form()` is `default_view` or a `sys_ui_view` record constant. [SDK]
- A list group-by setting is a row in `sys_user_preference`. The guide says Fluent cannot deploy it. [SDK]
- A `Form()` section has a `caption` and a `content` array. A content block has `layout: 'one-column'` with `elements`, or `layout: 'two-column'` with `leftElements` and `rightElements`. [SDK]
- A `Form()` element has the `type` `'table_field'`, `'annotation'`, `'formatter'` or `'list'`. [SDK]
- A `sys_ui_view` name must match `/^[a-zA-Z0-9_,]+$/`. The build finds a view by `name`. [SDK]
- A view rule condition must end with `^EQ`. `match_conditions` is `'ALL'` or `'ANY'`. `device_type` is `'browser'`, `'mobile'` or `'tablet'`. [SDK]
- `sysrule_view` has no build plugin of its own. [SDK]
- The 4.13.3 type files hold a table `sysrule_view_workspace`. The 4.14.3 documents do not name it. The text is not in the 4.14.3 build code. So the SDK gives no help for workspace view rules. [UNSURE] The table exists on dev435256. Its label is "View Rule" and it extends `sysrule`. [PDI]
- The list control guide describes classic lists. It does not say if workspace lists use `sys_ui_list_control`. [UNSURE]
- A module is a `Record()` on `sys_app_module` with `title`, `application`, `link_type`, `name`, `query`, `filter`, `roles`, `active` and `order`. [SDK]
- A module starts with `active: false`. The documents give no example of a module that opens a workspace. [SDK]
- A module can open a workspace (test UIBT-132). [TEST] The source is `ApplicationMenu({ title })` plus a `Record()` on `sys_app_module` with `link_type: 'DIRECT'` and the workspace URL in `query`, for example `/x/906694/uibm-t132/home`. The All menu shows the menu and the module. A click opens the workspace in the same tab. The All menu also lists the workspace by itself, through the `sys_ux_registry_m2m_category` rows of `Workspace()`.

The guide gives this form for an advanced view rule script. [SDK]

```js
(function overrideView(view, is_list) { answer = 'view_name'; })(view, is_list);
```

An example of a view and a list from the SDK examples repository: [GH]

```ts
const llama_task_view_1 = Record({
    table: 'sys_ui_view',
    $id: Now.ID['llama_task_view_1'],
    data: { name: 'llama_task_view_1', title: 'llama_task_view_1' },
})

List({
    $id: Now.ID['1'],
    table: 'cmdb_ci_server',
    view: llama_task_view_1,
    columns: [
        { element: 'name', position: 0 },
        { element: 'business_unit', position: 1 },
        { element: 'vendor', position: 2 },
        { element: 'cpu_type', position: 3 },
    ],
})
```

The generated workspace sets the `view` page property to `workspace-<sys_id of the sys_ux_app_config row>`. [TEST] The SDK makes no `sys_ui_view` row with that name. [TEST] We did not test a list or form layout against that view name.

Other places where Fluent names a UX table. [SDK]

| Fluent place | Link to the UX framework |
|---|---|
| `SPTheme.matchingNextExperienceTheme` | `string \| Record<'sys_ux_theme'>`. It "Links this Service Portal theme to a Next Experience (`sys_ux_theme`) theme". |
| `CustomVariable` and `CustomWithLabelVariable`, property `macroponent` | `string \| Record<'sys_ux_macroponent'>`. It "renders the variable in UI Builder / Next Experience workspaces". |
| Automated Test Framework `Test()`, property `formUI` | `standard_ui` or the sys_id of a `sys_ux_page_registry` record. The same guide names the navigator styles `ui15`, `ui16` and `polaris`. |
| Playbook activity, `actionOverrides` | `{ actionAssignment, label, displayOrder }` for a `sys_declarative_action_assignment` row. The guide says those rows "are app/experience-specific platform configuration, not authored via Fluent". |

One example in the Service Portal document sets `matchingNextExperienceTheme` to `'now-dark'`. [SDK]

## 13.12 `UiPage()`

### 13.12.1 What it is

`UiPage(config)` makes a UI Page. The SDK document calls a UI Page "a standalone web page accessible via a `.do` endpoint that can contain HTML, CSS, client scripts, and processing scripts (`sys_ui_page`)." [SDK] It adds: "UI Pages support both traditional Jelly/HTML content and modern React-based single-page applications." [SDK]

Jelly is the older server template language of the platform.

The SDK uses the UI Page as its way to deliver a modern front end. One guide says: "Internally, the SDK uses UI Pages (sys_ui_page) to deliver standard HTML and JavaScript to the browser ... while the SDK handles the build pipeline automatically via its Rollup-based bundler, which you also have full control over and can replace if needed." [SDK]

The same guide names the frameworks: "React, Svelte, Vue, Preact, Solid, and more." [SDK]

### 13.12.2 Properties

| Property | Type | Required | The table.field it writes | Notes |
|---|---|---|---|---|
| `$id` | `string \| number \| ExplicitKey<string>` | yes | sys_id of the `sys_ui_page` row | In `keys.ts` the page is in the `composite` group, with the key `endpoint`. |
| `endpoint` | a string that ends in `.do` | yes | `sys_ui_page.endpoint`. The build also makes `sys_ui_page.name` and `sys_ui_page.sys_name` from it. | See 13.12.3. |
| `category` | `'catalog' \| 'general' \| 'homepages' \| 'htmleditor' \| 'kb' \| 'cms'` | no | `sys_ui_page.category` | |
| `description` | `string` | no | `sys_ui_page.description` | |
| `direct` | `boolean` | no | `sys_ui_page.direct`, default `false` | The React guide says "CRITICAL: Must be true". |
| `html` | `string` | no | `sys_ui_page.html` | Static HTML, Jelly, or an imported HTML file |
| `clientScript` | `string` | no | `sys_ui_page.client_script` | |
| `processingScript` | `string` or a function | no | `sys_ui_page.processing_script` | "Script that runs on the server when the page is submitted" |
| `protectionPolicy` | `'read' \| 'protected'` | no | probably `sys_ui_page.sys_policy` | The UI Page plugin does not list it. The mapping comes from the UI Macro plugin. [UNSURE] |
| `$meta.installMethod` | `'first install' \| 'demo' \| 'once'` | no | the output folder | |

Evidence: [SDK].

`transform` reads these fields from `sys_ui_page`: `name`, `endpoint`, `description`, `direct`, `category`, `html`, `client_script` and `processing_script`. [SDK] All eight fields exist in the dictionary of `sys_ui_page` on dev435256. [PDI]

The document describes `direct` with the words "Select this check box for a direct UI page". It says the endpoint is "typically in the format `<scope_name>_<ui_page_name>.do`". [SDK]

### 13.12.3 Endpoint and scope rules

| Case | Rule | Evidence |
|---|---|---|
| A customer scope | `endpoint` must start with `<scope>_`. The build error is `endpoint must begin with '<scope>_'`. | [SDK] |
| A customer scope | `sys_ui_page.name` is the endpoint without `<scope>_` and without `.do`. | [SDK] |
| `global` | `sys_ui_page.name` is the endpoint without `.do`. | [SDK] |
| `global` | The build writes `sys_ui_page.endpoint` as empty text. The platform uses `name`. | [SDK] |
| Any scope | An empty page name gives the error `endpoint must include a page name before .do`. | [SDK] |

So the URL of a UI Page in scope `x_app` is `x_app_page.do`. [SDK] Our test did not build a UI Page.

In the other direction, `transform` uses the stored endpoint. When the endpoint is empty, it uses `<name>.do` for `global` and `<scope>_<name>.do` for other scopes. [SDK]

### 13.12.4 What the build does to `html`

The build changes the `html` text in these steps. [SDK]

1. It finds the source. The text can come from `Now.include('x.html')` or from an import of a `.html` file.
2. It protects the content of `<script>`, `<style>` and `<textarea>` elements.
3. It reads the HTML as XML. Markup that is not valid XML stops the build. This is why the guide asks for "valid HTML with self-closing tags for void elements".
4. It replaces each `<sdk:now-ux-globals>` element with a block of Jelly and HTML. Section 13.13 shows the block.
5. It writes each plain `&` as `$[AMP]`. `$[AMP]` is the Jelly form of the ampersand. The guide says: "Use `$[AMP]` instead of `&` in text content within HTML files."
6. If a translations file exists next to the built HTML, it adds a script. The script fills `window.__TRANSLATIONS__` from `sn_i18n.Message.getMessage`. The build also makes `sys_ui_message` rows.
7. For an imported HTML file, it uses the built file, not the source file. The key `staticContent.paths` gives the mapping.

The text from an imported file starts with the marker `<!-- @fluent-import-html`. A warning follows the marker. It says the file "was imported from the output of a static build". [SDK]

More details of these steps. [SDK]

- In step 1, the import path must be a relative path inside the project.
- In step 3, the error text is `html must be valid` or the message of the XML reader.
- In step 5, the build keeps the five XML entities `&amp;`, `&lt;`, `&gt;`, `&apos;` and `&quot;`.
- In step 6, each message comes from `sn_i18n.Message.getMessage("<scope>", "<key>")`. The `sys_ui_message` rows have `code` = the scope and `language` = `defaultLanguage`.

One example project uses the package `sn-translate` version `24.0.1` and its function `t()` for translations. [GH]

### 13.12.5 Source files on the instance

The build can store the client source files on the instance. [SDK]

When the built page has a file `<page>.ui-source-manifest.json`, the plugin makes these records. [SDK]

| Table | Content |
|---|---|
| `sn_glider_source_artifact` | One row named `<endpoint> - BYOUI Files` |
| `sys_attachment`, `sys_attachment_doc` | The client source files |
| `sn_glider_source_artifact_m2m` | Links from the artifact to the `sys_ui_page` row and to each `sys_ux_lib_asset` row |

`transform` reads such an artifact and writes the source files back. It finds the artifact by a name that ends in `BYOUI Files`. It then writes a `.now.ts` file with an HTML import and a `UiPage()` call. [SDK]

One public application on GitLab shows these rows in an export. It has six `sys_ux_lib_asset` rows and no UI Builder component. One row has the name `x_2140052_ecopul_2/dashboard/main.js.map` and the `category` `source_map`. A `sn_glider_source_artifact_m2m` row joins it to the artifact `x_2140052_ecopul_2_kpi_dashboard.do - BYOUI Files`. [GH] So a `sys_ux_lib_asset` row does not prove that an application holds a custom component. It can belong to a UI Page.

More details. [SDK]

- The manifest file has the keys `files`, `entry` and `vendors`.
- The artifact also holds `now.prebuild.mjs` when the project has one.
- A `sn_glider_source_artifact_m2m` row has the fields `application_file` and `source_artifact`.
- The linked `sys_ux_lib_asset` rows are the entry bundle `<scope>/<entry>`, its `.js.map` file and the vendor bundles.
- The build prints `Built source artifact "<name>" (<n> MB, <n> files)`.

The key `packageSourceCodeOnInstance` in `now.config.json` turns this on. Its default is `false`. Only the build code names the key. The settings reference does not. [SDK] The `build-agent.react` template sets the key to `true`. [SDK]

### 13.12.6 Examples

A Jelly page from files, from the SDK examples repository: [GH]

```ts
UiPage({
    $id: Now.ID['ui-page-sample'],
    category: 'general',
    endpoint: 'x_uipagesample_mypage.do',
    description: 'This is a sample UI Page created with the SDK',
    html: Now.include('./ui-page.html'),
    clientScript: Now.include('./ui-page.client-script.client.js'),
    processingScript: Now.include('./ui-page.processing-script.server.js'),
})
```

A React page from the SDK guide: [SDK]

```ts
import "@servicenow/sdk/global";
import { UiPage } from "@servicenow/sdk/core";
import page from "../../client/index.html";

export const my_page = UiPage({
  $id: Now.ID["my-page"],
  endpoint: "x_app_page.do",
  html: page,
  direct: true
});
```

The HTML entry file for that page: [SDK]

```html
<html class="-polaris">
  <head>
    <title>My Page</title>
    <sdk:now-ux-globals></sdk:now-ux-globals>
    <script src="main.tsx?uxpcb=$[UxFrameworkScriptables.getFlushTimestamp()]" type="module"></script>
  </head>
  <body><div id="root"></div></body>
</html>
```

Notes on the entry file. [SDK]

- The guide gives no reason for `class="-polaris"`. [SDK] On a page of plain HTML the class changes nothing that we could measure (test UIBT-154). [TEST] The test built two pages, one with the class and one without. Fonts, colours, margins and the theme variables were the same on both. No loaded stylesheet has a rule with `-polaris` in a selector. The theme variables come from `<sdk:now-ux-globals>` with or without the class. The class with `@servicenow/react-components` is not tested. [UNSURE]
- The entry script can be plain TypeScript. Test UIBT-154 used `main.ts` in place of `main.tsx`, with no change to any config. [TEST] `import page from '../client/t154/index.html'` works in a `.now.ts` file with no extra type declaration. [TEST]
- The guide says of `uxpcb`: "The `uxpcb` parameter is required to ensure that stale UI Page contents are not mistakenly cached."
- `$[...]` is a Jelly expression. The server runs it.
- The React start line is `ReactDOM.createRoot(document.getElementById("root")).render(<App />)`.

The SDK document has four examples: a Jelly page from files, a page with inline content, a React page, and a simple page. [SDK]

The React example in the SDK document differs from the guide. Its call is `UiPage({ $id: Now.ID['react-app'], endpoint: 'x_myapp_react.do', html })`. It has no `direct` property. Its HTML file starts with `<!DOCTYPE html>`. [SDK] The document adds that the SDK "bundles the client build output as source artifacts alongside the UI page record." [SDK]

In the keys file of the examples repository, a UI Page is in the `composite` group. [GH]

```ts
{ table: 'sys_ui_page', key: { endpoint: 'x_uipagesample_mypage.do' } }
```

### 13.12.7 The React recipe from the guides

Two SDK guides give strict rules for a React UI Page. The guides address an AI build agent. Some rules are stricter than the SDK itself. [SDK]

**Stack.** [SDK]

| Item | Value in the guide |
|---|---|
| React | "Always use React 18.2.0." |
| `react-dom` | `18.2.0` |
| `@servicenow/react-components` | `^0.1.0` |
| `@types/react` | `18.3.12` |
| Language | TypeScript in `.tsx` files |
| `tsconfig.json` in `src/client` | `moduleResolution: "bundler"`, `module: "es2022"`, `target: "es2022"`, `lib: ["ES2022","DOM"]`, `jsx: "preserve"`, `skipLibCheck: true` |

The build checks the types of the files in `clientDir`. A type error stops the build with `Type check failed!`. [SDK]

The guide calls `skipLibCheck: true` "mandatory". The type files of `@servicenow/react-components` use the global `React` namespace with no import. Without the setting, TypeScript reports `TS2503: Cannot find namespace 'React'`. [SDK]

The guide says the caret in `^0.1.0` "is required". It also says an import path never ends in `.ts` or `.tsx`. [SDK]

**Layout.** [SDK]

```
src/
  client/
    tsconfig.json
    index.html
    main.tsx
    app.tsx
    utils/fields.ts
    components/
    services/
  fluent/
    ui-pages/
      page.now.ts
```

**Components.** The package `@servicenow/react-components` holds "official React wrappers for Now Design System web components". [GH] The guide maps HTML elements to components. [SDK]

| HTML | Components |
|---|---|
| `<button>` | `Button`, `ButtonIconic`, `ButtonBare`, `ButtonStateful` |
| `<input>` | `Input`, `InputUrl` |
| `<select>` | `Select`, `Dropdown` |
| `<textarea>` | `Textarea` |
| card | `Card`, `CardHeader`, `CardFooter`, `CardActions` |
| modal | `Modal` |
| tabs | `Tabs`, `Tab` |
| badge | `Badge` |
| `<img>` | `Image`, `Avatar` |
| `<a href>` | `TextLink` |
| tooltip | `Tooltip` |
| `<progress>` | `ProgressBar` |
| checkbox | `Checkbox`, `Toggle` |
| radio | `RadioButtons` |

These components differ from plain React in three ways. [SDK]

- Text goes in a `label` property, not in child elements.
- A list goes in an `items` array property.
- Event names have the form `onXxxSet` or `onClicked`. The data is in `event.detail`.

The example code reads `e.detail.payload`. The example README reads `e.detail` directly. The two do not agree. [GH] [UNSURE] Test UIBT-154 did not settle this point, because the component library was not installed in the test project.

The guide imports each component from its own path, such as `@servicenow/react-components/Button` or `@servicenow/react-components/NowRecordListConnected`. `RecordProvider` comes from `@servicenow/react-components/RecordContext`. The hook `useRecord` comes from the package root. [SDK]

The guide lists what the components do for the author. They "automatically match the instance's Polaris theme, dark mode, and branding". They also give "ACL enforcement -- field-level security and read-only rules applied automatically". [SDK]

**Lists.** The guide says to use `NowRecordListConnected`. Its properties in the guide are `table`, `listTitle`, `columns`, `limit`, `onRowClicked`, `onNewActionClicked` and `hideHeader`. The component "has no `query` prop". [SDK]

- `columns` is one text with commas.
- `onRowClicked` gives the record in `e.detail.payload.sys_id`.
- The author filters the list through the React `key`, such as `key="active=true^priority=1"`.
- `onNewActionClicked` is required unless `hideHeader` is `true`.
- One example also sets `hideInlineEditing`, `hideQuickEdit` and `hideRowSelector`. [GH]

**Forms.** The guide says to use `<RecordProvider table sysId isReadOnly={false}>` around `<FormActionBar />` and `<FormColumnLayout />`. A new record uses `sysId="-1"`. The hook `useRecord()` gives `form.isDirty`. [SDK]

- `FormActionBar` has the properties `onSubmit` and `onCancel`.
- The guide says: "There is no `RecordField` component".
- The page warns about unsaved changes with a `Modal`, not with `window.confirm()` or `window.alert()`.
- The `Modal` properties in the guide are `opened`, `size`, `headerLabel`, `content`, `footerActions`, `onOpenedSet` and `onFooterActionClicked`.
- A `key` on `RecordProvider` makes React build the form again for another record.

**Data.** The page calls the Table REST API at `/api/now/table/<table>?sysparm_display_value=all`. It sends the header `X-UserToken: window.g_ck`. [SDK] `<sdk:now-ux-globals>` sets `window.g_ck`. [SDK] With `sysparm_display_value=all`, each field comes back as an object `{ value, display_value }`. The guide puts two helper functions, `display(field)` and `value(field)`, in `src/client/utils/fields.ts`. [SDK]

**Routing.** The page uses `URLSearchParams` and `history.pushState`. The guide forbids hash routing. It also forbids `window.location.reload()`. Examples of the query strings are `?view=list` and `?view=details&id=123`. [SDK]

**CSS.** The page imports CSS files from TypeScript. The guide says "CSS Modules are NOT supported". It also forbids `@import` inside CSS and `<link rel="stylesheet">` in the HTML file. [SDK]

**Limits in the guide.** [SDK]

- "No media support: Audio, video, and WASM files are not supported".
- "Deterministic paths: No hashed output paths; file paths must be predictable".
- No server-side rendering.
- No Jelly, no `g_form`, no GlideAjax, no `client_script` and no `processing_script` on a React page.
- No `<!DOCTYPE html>` and no XML header in the HTML file.
- No content delivery network links.
- "`<link rel="preload">` is not supported" in the author's HTML.
- No inline event handlers.
- The page must meet the accessibility standard WCAG 2.1 AA.

The guide also makes a navigation entry mandatory. The agent must "Create the Application Menu and App Module". [SDK]

### 13.12.8 Where the guides and the examples differ

The examples repository `ServiceNow/sdk-examples` pins SDK 4.12.0. The documents describe 4.14.3. [GH] The two sources differ in several places.

| The guide says | The examples or other documents show |
|---|---|
| React 18.2.0 only | React 19, Vue 3.5.21, Svelte 5.38.7 and Solid in the examples [GH] |
| `@servicenow/react-components` `^0.1.0` | `0.1.8` [GH] |
| Never write a build settings file | Every framework example has `now.prebuild.mjs`. The Vite examples have `vite.config.mjs`. [GH] |
| CSS Modules are not supported | "CSS Modules (`*.module.css`) are supported on the Vite build path" [GH] |
| No DOCTYPE | The Solid example adds one through Jelly. The API document's React example has one. [GH] [SDK] |
| `<html class="-polaris">` and `?uxpcb=` | The examples use plain `<html>` and `src="./main.tsx"`. [GH] |
| Raw HTML elements are forbidden | Most examples use raw `<button>` elements and their own CSS. [GH] |

So the guide rules are one safe path. They are not the limits of the SDK.

The React templates of `init` also use plain `<html>` and `src="./main.tsx"`. [SDK]

More facts from the examples. [GH]

- The examples pin `@servicenow/glide` `27.0.5`, `@servicenow/isomorphic-rollup` `1.3.10` and `typescript` `5.8.2`.
- The Solid example adds the DOCTYPE with a Jelly `<g:evaluate>` block and `<g2:no_escape>$[docType]</g2:no_escape>` before `<html>`.
- The Svelte example imports `./App.svelte`, but the file on disk is `app.svelte`. That breaks on a file system that is case-sensitive.
- Nine examples share one `scopeId`, `fc1b5713c3db3110d6489a038a40dd83`. Three more share another one. So an author cannot install them together as they are.
- The README says CSS Modules are "not supported on the older Rollup development path".
- The Vite examples turn off the transformer of Vite. The package `isomorphic-rollup` transforms TSX with SWC.

The examples repository has 26 example folders. Its README table lists 25. None of them is a workspace, a dashboard or a UI Builder example. [GH]

| Example | Scope | What it shows |
|---|---|---|
| `uipage-sample` | `x_uipagesample` | A Jelly `UiPage` with `Now.include()` |
| `react-ui-page-ts-sample` | `x_reactuisample` | React 19 and TypeScript, built with Rollup |
| `react-ui-page-vite-sample` | `x_reactuisample` | The same application, built with Vite |
| `react-components-vite-sample` | `x_rcvitesample` | The same application with `@servicenow/react-components` |
| `solidjs-ui-page-sample` | `x_solidjs_example` | Solid with a Babel plugin |
| `svelte-ui-page-sample` | `x_svelteuisample` | Svelte 5 |
| `vue-ui-page-sample` | `x_vueuisample` | Vue 3 |
| `list-sample` | `x_listsample` | `List()` with a view from `Record()` |
| `uiaction-sample` | `x_uiactionsample` | `UiAction` with the `workspace` object |

Evidence: [GH].

### 13.12.9 How a UiPage differs from a UI Builder page

![The record chain of an SDK UiPage and of a UI Builder page](../diagrams/ch13-uipage-vs-uib.svg)

| Topic | SDK `UiPage` with a framework | UI Builder page | Evidence |
|---|---|---|---|
| Root record | `sys_ui_page` | `sys_ux_macroponent`, with `sys_ux_screen` and `sys_ux_app_route` under a `sys_ux_page_registry` | [SDK] [TEST] |
| URL | `<endpoint>.do` | `/now/<path>/...` or `/x/<vendor>/<path>/...` | [SDK] [TEST] |
| Where the author works | Source files in `src/client` | UI Builder on the instance | [SDK] |
| Page content | JavaScript code | JSON in fields of `sys_ux_macroponent` | [SDK] |
| Components | `@servicenow/react-components`, or any HTML | The `now-*` web components, set by configuration | [SDK] [GH] |
| Data | Table REST API with `window.g_ck`, or connected components | Data resources and data brokers | [SDK] |
| Routing | Query strings and `history.pushState` | `sys_ux_app_route` | [SDK] |
| Theme | `<sdk:now-ux-globals>` loads the theme stylesheet | The UX framework applies the theme | [SDK] |
| Place in the shell | Alone, or inside a frame of the Next Experience navigation | The UX framework draws it directly | [SDK] |
| JavaScript delivery | `sys_ux_lib_asset` rows | `sys_ux_lib_asset` rows too | [SDK] |
| Test | `atf.uiTestScript` | `atf.uiTestScript` | [SDK] |

The Automated Test Framework guide says `atf.uiTestScript` is for "custom UI pages, SPAs, workspace/UIB components, `now-*` web components". [SDK]

The sources hold no example of a UI Page inside a UI Builder page. They hold no example of a workspace that opens a UI Page. [SDK] Both work (test UIBT-154). [TEST]

- The test wrote a UI Builder page as `Record()` rows in a `Workspace()` workspace. The route type is `uibm-uipage`.
- The page holds one component, `sn-canvas-iframe` (`f0df29af8cbd7a633f5989a7d00bf192`). Its properties are `src` = `/x_906694_uibm_tg_t154.do`, `headerLabel` and `disableSandbox` true. The layout item style is `{"height":"600px","width":"100%"}`.
- A third entry in the `chrome_toolbar` page property opens the page. The entry holds `"routeInfo":{"route":"uibm-uipage"}`. The test set it through a full `defaultRecordOverrides` entry (section 13.4.11).
- The side bar shows a third icon. A click opens a tab at `/x/906694/uibm-t132/uibm-uipage`. The UI Page shows inside the frame, below the header label. Inside the frame `window.g_ck` is set.

The test did not open this page in the UI Builder editor. [UNSURE]

One more boundary rule comes from the UI Macro guide. It says never to "create a macro to hold a React component". It says that "React interfaces belong in a UI Page built from `@servicenow/react-components`, not in a form formatter." [SDK]

## 13.13 Theming hooks for a UiPage

### 13.13.1 `<sdk:now-ux-globals>`

The build replaces this tag with a block of Jelly and HTML. The build code says the tag is "Resolved from sdk:now-ux-globals tag at NowSDK build time to support earlier Glide releases". [SDK]

The guide says the tag "brings in support for theming and other platform support." [SDK]

The tag reads two attributes. The 4.14.3 documents describe neither. [SDK]

| Attribute | Default | Meaning |
|---|---|---|
| `theme-id` | `c86a62e2c7022010099a308dc7c26022` | The value of `sysparm_app_sys_id` in the theme stylesheet URL |
| `mode` | full | `minimal` gives a smaller block. Any other value gives the full block. |

The default `theme-id` is the same sys_id as `sys_ux_page_registry.parent_app` in a generated workspace. On dev435256 it is a `sys_ux_app` row that UI Builder shows as "Unified Navigation app shell". [SDK] [TEST]

The full block, in order: [SDK]

```html
<!-- @sdk:now-ux-globals -->
<script>
window.NOW = {};
window.NOW.user = {};
window.NOW.batch_glide_ajax_requests = false;
window.NOW.isUsingPolaris = true;
window.NOW.exclude_dark_theme = "false";
window.g_ck = "$[gs.getSession().getSessionToken() || gs.getSessionToken()]";
</script>
<g:requires name="scripts/doctype/functions_bootstrap14.js" />      <!-- full only -->
<g:requires name="scripts/lib/prototype.js" />                      <!-- full only -->
<g:requires name="scripts/classes/ajax/GlideURL.js" />              <!-- full only -->
<g:requires name="scripts/doctype/CustomEventManager.js" />
<g:requires name="scripts/classes/ajax/GlideAjax.js" />             <!-- full only -->
<g:requires name="scripts/classes/GlideUser.js" />                  <!-- full only -->
<g2:client_script type="user" />                                    <!-- full only -->
<link rel="preload" href="/uxasset/set-cache-buster/$[UxFrameworkScriptables.getFlushTimestamp()].js" as="script"></link>  <!-- full only -->
<g:requires name="scripts/polaris_theme_refresh_observer.js" />
<link data-source-id="glide-theme" id="polarisberg_theme_variables" rel="stylesheet"
      href="/$uxappimmutables.do?sysparm_request_type=ux_theme$[AMP]sysparm_app_sys_id=<theme-id>$[AMP]uxpcb=$[sn_ui.PolarisUI.getThemeVariableCssCacheKey()]"></link>
<script type="module" src="/uxasset/externals/@devsnc/library-uxf/index.jsdbx"></script>  <!-- full only -->
<!-- Array.from polyfill script (full only) -->
<!-- @sdk:now-ux-globals -->
```

What the block gives a UI Page. [SDK]

| Part | What the page gets |
|---|---|
| `window.g_ck` | The session token for REST calls |
| `window.NOW.isUsingPolaris = true` | A flag that the page uses the Polaris look |
| `window.NOW.exclude_dark_theme = "false"` | A flag for the dark theme |
| The `<link id="polarisberg_theme_variables">` element | The stylesheet with the theme CSS variables |
| `scripts/polaris_theme_refresh_observer.js` | By its name, a script for theme changes. We do not know its behaviour. [UNSURE] |
| `CustomEventManager.js` | `CustomEvent.fireTop(...)`, which talks to the navigation frame |
| `/uxasset/externals/@devsnc/library-uxf/index.jsdbx` | The UX framework library that `@servicenow/react-components` needs |
| Prototype, `GlideURL`, `GlideAjax`, `GlideUser`, user client scripts | Classic client parts |

`mode="minimal"` keeps four parts: the globals script, `CustomEventManager.js`, `polaris_theme_refresh_observer.js` and the theme `<link>`. [SDK]

The Svelte example leaves the tag out. So that page has no `g_ck` and no theme variables. [GH]

### 13.13.2 Navigation inside the Polaris frame

Polaris is the name of the Next Experience look. Chapter 1 covers the names. A UI Page can run alone. It can also run inside a frame of the Next Experience navigation. [SDK]

The guide says: "ALWAYS implement iframe detection for Polaris compatibility". [SDK]

```js
if (window.self !== window.top) {
  // Polaris iframe: Use CustomEvent.fireTop
  window.CustomEvent.fireTop("magellanNavigator.permalink.set", {
    relativePath: path,
    title: title
  });
} else {
  window.history.pushState({}, "", path);
  document.title = title;
}
```

The event name is `magellanNavigator.permalink.set`. Its payload is `{ relativePath, title }`. [SDK]

### 13.13.3 Design tokens

The theming guide tells the author to use the CSS variables of the Horizon Design System. A design token is a named CSS variable for one design value. [SDK]

The colour tokens hold three numbers for red, green and blue. The author must wrap them. [SDK]

```css
color: rgb(var(--now-color_text--primary, 16,23,26));
background: rgba(var(--now-window_overlay--background-color), var(--now-window_overlay--background-color-alpha));
```

The guide says: "Each token has light and dark mode values. The theme system handles switching automatically." [SDK]

Foundation tokens: [SDK]

| Token pattern | Values |
|---|---|
| `--now-static-space--{size}` | `xxs` 0.125rem, `xs` 0.25rem, `sm` 0.5rem, `md` 0.75rem, `lg` 1rem, `xl` 1.5rem, `xxl` 2rem, `3xl` 2.5rem |
| `--now-static-drop-shadow--{size}` | `sm`, `md`, `lg`, `xl`, `xxl` |
| `--now-static-border-radius--{size}` | `sm` 0.125rem, `md` 0.25rem, `lg` 0.5rem |
| `--now-static-font-size--{size}` | `sm` 0.75rem, `md` 1rem, `lg` 1.25rem, `xl` 1.5rem |
| `--now-static-line-height` | 1.25 |
| `--now-font-family` | Lato, Arial, sans-serif |

Token groups by meaning: `actionable` (buttons), `form-control` (inputs), `container` (cards), `window` (modals), `menu`, `navigation`, `messaging` (alerts), `indicator` (status) and `display-type` (text). [SDK]

The token names in the guides, with the fallback value where the guide gives one: [SDK]

| Group | Tokens |
|---|---|
| Base colour | `--now-color--primary-1` (0,128,163), `--now-color--secondary-1`, `--now-color_background--primary` (255,255,255), `--now-color_background--secondary` (245,246,247), `--now-color_background--tertiary` (226,229,231), `--now-color_text--primary` (16,23,26), `--now-color_text--secondary` (75,85,89), `--now-color_border--primary`, `--now-color_focus-ring` (53,147,37), `--now-color_focus-ring_shadow` (53,147,37), `--now-color_alert--critical-0` (226,63,74), `--now-opacity--least` (0.1) |
| Actionable | `--now-actionable--primary--background-color` (0,128,163), `--now-actionable--primary--background-color--hover` (0,138,173), `--now-actionable--primary--border-color`, `--now-actionable_label--primary--color` (255,255,255), `--now-actionable--secondary--background-color` (0,113,143), `--now-actionable--secondary--background-color--hover` (0,76,97), `--now-actionable--background-color-alpha` (0), `--now-actionable--background-color-alpha--hover` (0.08), `--now-actionable--border-radius` (6px), `--now-button--scale-size-block` (1), `--now-button--scale-size-inline` (1) |
| Form control | `--now-form-control-input--primary--border-color`, `--now-form-control-input--primary--border-color--focus` (53,147,37), `--now-form-control-input--primary--border-radius` (2px), `--now-form-control_label--primary--color`, `--now-form-control_label--primary--font-weight` (600), `--now-form-control_focus-ring--primary--color`, `--now-form-field--scale-size-block` (1), `--now-input--background-color` (255,255,255) |
| Container and window | `--now-container--color` (255,255,255), `--now-container--border-color` (207,213,215), `--now-container--border-radius` (8px), `--now-container-card--border-color`, `--now-container-card--border-radius` (8px), `--now-container-card--background-color`, `--now-container-card--background-color-alpha`, `--now-heading--header-primary--color` (245,247,249), `--now-window--background-color`, `--now-window--border-color`, `--now-window--border-radius` (8px), `--now-window_header--font-weight` (600), `--now-window_overlay--background-color` (0,0,0), `--now-window_overlay--background-color-alpha` (0.5) |
| Menu, navigation, tabs, tree | `--now-menu-list--primary--background-color` (245,247,249), `--now-menu-list--primary--background-color--hover` (235,237,239), `--now-navigation-page_tabs--primary--background-color`, `--now-tabs--color`, `--now-tabs--background-color`, `--now-tabs--background-color-alpha` (0), `--now-content-tree--background-color`, `--now-content-tree--color`, `--now-content-tree--background-color--selected` (224,234,222) |
| Messaging and status | `--now-messaging--primary_warning--border-color`, `--now-messaging_label--primary--color`, `--now-alert--color`, `--now-alert--warning--background-color` (239,224,176), `--now-alert--warning--border-color` (221,182,101), `--now-indicator--primary_positive--background-color` (62,134,0), `--now-indicator--primary_positive--border-color` (48,103,0), `--now-indicator_label--primary_positive--color`, `--now-indicator--primary_critical--background-color` (229,34,57), `--now-indicator_label--primary_critical--color`, `--now-progress-bar--background-color` (240,242,243), `--now-progress-bar_path--initial--background-color`, `--now-loading_indicator--primary--color`, `--now-display-type_label--font-weight` |

The guide gives two fallback values for `--now-form-control-input--primary--border-color`: 207,213,215 and 115,127,132. [SDK]

One example project also uses `--now-color--divider-primary`. [GH]

Rules from the guide. [SDK]

- Every control needs five states: `base`, `hover`, `active`, `focus-visible` and `disabled`.
- The status names are `positive`, `critical`, `warning` and `info`.
- A toast message "MUST use `--now-container-card--background-color` (NOT `--now-container--color`) for proper dark mode inversion".
- A tree uses the `content-tree` tokens, "NOT `navigation-sidebar`".
- Icons are SVG with `fill: currentColor`.

The guide suggests a layer of the author's own names on `:root`, such as `--snx-color-surface` and `--snx-color-primary`. Each one points to a platform token. The `--snx-*` names are not platform tokens. [SDK]

Chapter 11 covers how the platform stores themes.

### 13.13.4 A classic hook: `sys_ui_style.themed_style`

Field styles are rows in `sys_ui_style`. The author writes them with `Record()`. [SDK]

| Field | What it holds |
|---|---|
| `sys_ui_style.name` | the table |
| `sys_ui_style.element` | the field |
| `sys_ui_style.value` | a value, a `javascript:` condition, or empty |
| `sys_ui_style.style` | CSS, at most 1000 characters |
| `sys_ui_style.themed_style` | "Polaris-themed CSS override using `--now-color_*` design tokens", at most 1000 characters |

On dev435256 the dictionary gives `sys_ui_style.style` and `sys_ui_style.themed_style` a length of 1000. [PDI]

The guide's example: [SDK]

```ts
themed_style: 'background-color: RGB(var(--now-color_alert--critical-0, 226,63,74))'
```

The guide says: "On Polaris-themed instances, `background-color` styles render as a colored **dot indicator** next to the field value in list views". [SDK]

## 13.14 Static content and the client build

### 13.14.1 The client build

The build runs a client build before it compiles Fluent. It chooses the client build in this order. [SDK]

1. If the project has a `prebuild` script, the build runs it. The script is the file `now.prebuild.mjs`, or the key `scripts.prebuild` in `now.config.json`.
2. If not, and `clientDir` has a value, the build runs its default client build.
3. After the client build, the build reads the files in `staticContent.buildDir`.
4. A `postbuild` script runs after the build, if the project has one.

The default client build works like this. [SDK]

- It finds every HTML file in `clientDir`. With no HTML file it prints "No HTML files in ... skipping UI build."
- It deletes `staticContent.buildDir`.
- It runs Rollup with the plugins of the package `@servicenow/isomorphic-rollup`. Rollup is a tool that joins JavaScript files into bundles.
- It writes the output with source maps.
- It takes `@servicenow/isomorphic-rollup` from the `node_modules` folder of the project. If the project has none, it uses a copy inside the SDK.
- It passes the option `editableSourceCodeOnInstance: true` to the plugins.

A custom `now.prebuild.mjs` exports one function, or an array of functions. Each function gets `{ rootDir, config, fs, path, logger, registerExplicitId }`. [GH]

The examples import `servicenowFrontEndPlugins`, `rollup`, `watch` and `glob` from `@servicenow/isomorphic-rollup`. The Vite examples import `servicenowVitePlugins` and `createViteProxy` from `@servicenow/isomorphic-rollup/vite`. [GH]

Server modules follow another path. The build reads `serverModulesDir` and writes rows in `sys_module`. The documents say: "The SDK bundles modules using Rollup with the CommonJS plugin". [SDK]

The package `@servicenow/isomorphic-rollup` was not in our sources. So we do not know how it rewrites `<script src="./main.tsx">` to its final URL. [UNSURE]

### 13.14.2 The dev server

`now-sdk run dev` runs the project script `now.dev.mjs`. [GH]

- The script function gets `{ rootDir, config, fs, path, logger, credential }`.
- The Rollup examples watch the files and build them again.
- The Vite examples start a server at `http://localhost:3000`. The server passes API calls to the instance with the stored login.
- The example with `@servicenow/react-components` also passes the path `/amb` to the instance, so that WebSocket traffic carries the login.

Evidence: [GH].

### 13.14.3 Files to records

The build turns each file in `staticContent.buildDir` into a record. The file type decides the table. [SDK]

| File type | Table | Fields that the build sets |
|---|---|---|
| JavaScript | `sys_ux_lib_asset` | `name` = `<publicPath>/<path without extension>`, `category` = `component`, `es_module` = `true`, `engine` = `21`, `sys_package`, `mime_type`, `checksum`, and `content` or `is_attachment` |
| `.map` | `sys_ux_lib_asset` | `name` = `<publicPath>/<file>.js.map`, `category` = `source_map`, `es_module` = `false` |
| image | `db_image` | `name`, `size_bytes`, `active` = `true`, `image` |
| font or CSS | `sys_ux_theme_asset` | `name`, `category` = `font` |
| translations JSON | `sys_ui_message` | `code` = the scope, `key`, `language`, `message` |
| HTML | none | The HTML goes into `sys_ui_page.html`. |
| other | none | The build prints `Skipping packaging of '<file>'. Unsupported content type ...` |

Facts. [SDK]

- The default `publicPath` is the application scope. So a bundle has a name such as `x_reactuisample/main`.
- A `publicPath` in `staticContent.assets` can hold a token such as `[$config.scope]`.
- The built JavaScript files have the extension `.jsdbx`.
- The build finds a `sys_ux_lib_asset` row by `name`.
- A file over 4,194,304 bytes goes into `sys_attachment` and `sys_attachment_doc`. The build compresses it with gzip. The `sys_attachment` row has `compressed` = `true`, `state` = `available` and `chunk_size_bytes` = `933336`.
- An image or a font also gets a `sys_attachment` row.
- The asset URLs in the build code start with `/uxasset/`.
- In a prebuild script, `registerExplicitId` works only for the table `sys_ux_theme_asset`.

The keys file of a React example shows two asset keys. [GH]

```ts
{ table: 'sys_ux_lib_asset', key: { name: 'x_reactuisample/main' } }
{ table: 'sys_ux_lib_asset', key: { name: 'x_reactuisample/main.js.map' } }
```

One field needs care. The build code writes `engine: 21` on a JavaScript `sys_ux_lib_asset` row. [SDK] The dictionary of `sys_ux_lib_asset` on dev435256 has no field `engine`. Its fields are `name`, `category`, `checksum`, `content`, `content_meta`, `mime_type`, `es_module`, `is_attachment`, `device_type`, `config_option`, `bundled_asset` and `dependencies`. [PDI] Test UIBT-154 built two UI Pages. [TEST] The built XML holds `<engine>21</engine>`. The install drops the value with no error. The rows exist, and the instance serves the script. The other fields are as built: `checksum`, `content` and `is_attachment` = false. The instance filled `bundled_asset` = false and `sys_name`.

The test adds these facts about the names. [TEST]

- The asset name is `<scope>/<folder under src/client>/main`, for example `x_906694_uibm_tg/t154/main`. So the entry folder is part of the name. The map row has the name `x_906694_uibm_tg/t154/main.js.map`.
- Two entry folders in `src/client` give two bundles.
- The page loads the script from `/uxasset/externals/x_906694_uibm_tg/t154/main.jsdbx`.
- Each page gives 1 `sys_ui_page` row and 2 `sys_ux_lib_asset` rows. The same XML files hold `sn_glider_source_artifact`, `sn_glider_source_artifact_m2m`, `sys_attachment` and `sys_attachment_doc` rows. They also hold three `delete_multiple` lines. These lines clean old attachments of that one source artifact only.
- In `sys_ui_page.html` the build replaces `<sdk:now-ux-globals>` with a block of about 100 lines. The block sets `window.NOW` and `window.g_ck` and links the theme stylesheet.

This pipeline is for UI Pages. It does not make a UI Builder component. It writes no `sys_ux_macroponent` row and no `sys_uib_toolbox_component` row. [SDK] Chapter 12 covers custom components.

## 13.15 `UiMacro()` in short

`UiMacro(config)` makes a row in `sys_ui_macro`. A UI macro is a reusable piece of Jelly. [SDK] It is not part of UI Builder. It matters here for one scope rule.

| Property | Type | The table.field it writes |
|---|---|---|
| `$id` | id, required | sys_id |
| `name` | `string`, required, with no scope prefix | `sys_ui_macro.name`, `sys_ui_macro.sys_name` |
| (set by the build) | | `sys_ui_macro.scoped_name` = `<scope>_<name>` in a scoped application, empty in global |
| `active` | `boolean`, default `true` | `sys_ui_macro.active` |
| `category` | `'general' \| 'catalog' \| 'layout' \| 'cms' \| ''` or a string, default `'general'` | `sys_ui_macro.category` |
| `description` | `string` | `sys_ui_macro.description` |
| `mediaType` | `string` | `sys_ui_macro.media_type` |
| `protectionPolicy` | `'read' \| 'protected'` | `sys_ui_macro.sys_policy` |
| `xml` | Jelly text | `sys_ui_macro.xml` |

Evidence: [SDK].

A page calls a scoped macro with a tag such as `<g:x_myapp_alert_banner type="info" message="Hello" />`. The attributes reach the macro as `${jvar_type}` and `${jvar_message}`. [SDK]

Build checks for `UiMacro()`. [SDK]

- Two macros with the same `name` and `mediaType` in one project give a build error.
- A `<scope>_<name>` value over 100 characters gives a build error.
- A `mediaType` with `/` gives a warning. The value is a device type key, not a MIME type.
- XML that is not valid gives a warning. The build writes it as it is.

All seven `sys_ui_macro` fields in the table exist on dev435256. [PDI]

## 13.16 Our write test

### 13.16.1 The set-up

We built two Fluent applications with the same content. We installed both on dev435256. Then we only read the instance. [TEST]

| | Application A | Application B |
|---|---|---|
| Kind | scoped | named application in global scope |
| `scope` | `x_906694_uibm_a` | `global` |
| `scopeId` | `6388e0404f5e45199962da3ba184869c` | `e50fc91ae89342c9bb1e4b6cf36f6751` |
| Application name | UIBM Scope Test A | UIBM Scope Test B GlobalApp |
| Workspace title | UIBM Scoped WS | UIBM GlobalApp WS |
| Workspace path | `uibm-scoped` | `uibm-globalapp` |
| Template | `typescript.basic` | `typescript.basic` |

The build and the install used SDK 4.14.3. The `init` and `query` commands used the CLI version 4.14.2. [TEST]

Each application had one source file, `src/fluent/uibm.now.ts`. It held these calls. [TEST]

- One `Applicability()` with `roleNames: 'itil,admin'`.
- One `UxListMenuConfig()` with one category and two lists.
- One `Workspace()` on `incident`, with `listConfig`.
- Three `Record()` calls: `sys_ux_data_broker_transform`, `sys_ux_client_script_include` and `sys_ux_page_property`.

The file had no table, no role, no `Acl()` and no `Dashboard()`. [TEST]

The workspace call: [TEST]

```ts
export const uibmWorkspace = Workspace({
    $id: Now.ID['uibm_workspace'],
    title: 'UIBM Scoped WS',
    path: 'uibm-scoped',
    tables: ['incident'],
    listConfig: uibmListConfig,
})
```

The commands, in order: [TEST]

```
now-sdk init ...                       (once in each project folder)
npm install
npx @servicenow/sdk build              → Build completed successfully
npx @servicenow/sdk install --auth pdi → Installation completed.
```

The SDK refused nothing. The build gave no error and no warning. The install gave no error. [TEST]

### 13.16.2 The 35 rows

Each application put 35 rows into `sys_metadata`. `sys_metadata` is the parent table of all application files. A query by `sys_scope` and a query by `sys_package` both gave the same 35 rows. [TEST]

![The 35 rows of one test application and how they point to each other](../diagrams/ch13-workspace-records.svg)

| Table | Rows | Made by |
|---|---|---|
| `sys_ux_page_registry` | 1 | `Workspace()` |
| `sys_ux_app_config` | 1 | `Workspace()` |
| `sys_ux_registry_m2m_category` | 1 | `Workspace()` |
| `sys_ux_app_route` | 4 | `Workspace()` |
| `sys_ux_screen_type` | 4 | `Workspace()` |
| `sys_ux_screen` | 4 | `Workspace()` |
| `sys_ux_macroponent` | 1 | `Workspace()` |
| `sys_ux_page_property` | 8 | 7 from `Workspace()`, 1 from `Record()` |
| `sys_ux_list_menu_config` | 1 | `UxListMenuConfig()` |
| `sys_ux_list_category` | 1 | `UxListMenuConfig()` |
| `sys_ux_list` | 2 | `UxListMenuConfig()` |
| `sys_ux_applicability_m2m_list` | 2 | `UxListMenuConfig()` |
| `sys_ux_applicability` | 1 | `Applicability()` |
| `sys_ux_data_broker_transform` | 1 | `Record()` |
| `sys_ux_client_script_include` | 1 | `Record()` |
| `sys_module` | 2 | the SDK itself: `package.json` and `bom.json` |
| **Total** | **35** | |

Each application also has one `sys_app` row. That row is not one of the 35. [TEST]

The count by Fluent call is 23 + 6 + 1 + 3 + 2 = 35. [TEST]

The two `sys_module` rows come from the SDK, not from our source. [TEST] Every install adds them. The prompt v1.0 tests of 2026-11-29 counted the rows of each scope in `sys_metadata` after the install: 18 rows for T10/C (15 source rows, the role row of `Acl()` and the two `sys_module` rows) and 14 rows for T12/C (`tests/prompt-v1/T10/C/result.md`). [TEST] So a row count for a scope is the `Record()` rows plus the rows of the other calls, plus 2. The prompt v1.4 test T10/C showed that a `sys_user_role` row and `sys_ux_applicability_m2m_screen` rows also count under `sys_metadata`: 17 rows for 17 files (`tests/prompt-v1.4/T10/C/result.md`). [TEST]

| Application | `sys_module.sys_name` |
|---|---|
| A | `x_906694_uibm_a/uibm-scope-a/0.0.1/package.json` |
| B | `/global/uibm-scope-b/0.0.1/package.json` |

The sys_ids of the main rows: [TEST]

| Row | Application A | Application B |
|---|---|---|
| `sys_ux_page_registry` | `4a8d8a1ea1ee461287561c172073c295` | `5367341dd4454b878baa84c19066b832` |
| `sys_ux_app_config` | `3e2b5a674b144faa9aa19c4637a94021` | `46c8e2e59a9f42fbb676a9639260b321` |
| `sys_ux_registry_m2m_category` | `7b9ad4621dd04072b7bbf7e8927220ca` | `1dca2063dfac4d82b298cee253fa0da4` |
| `sys_ux_macroponent` "Record Default" | `4a718e4d93334c958bebe77213b403e8` | `ce5c008f81314acbadbdf0bf23551c2a` |
| `sys_ux_app_route` "Dashboards Default" | `fe80457db4ae40488d96e0df8752b05a` | `2aaf26a6e7844ee7b74cb3958fcad137` |
| `sys_ux_app_route` "List Page" | `680e61765be2414c931eda71cf16e4bc` | `868ea9d295a0461b9c2af53763ebb3af` |
| `sys_ux_app_route` "Record Default" | `40c56c8ff95c42438c4205d7c07b9812` | `28b6b3b6794e44e494348e463c965a6b` |
| `sys_ux_app_route` "Simple List" | `1c2264005aec41e28b406f41bd6995c0` | `e3c6ad1b32a14f87a0cd2c86bf1a9fc7` |
| `sys_ux_screen` "Dashboards Default" | `2e8f44de44134a16801c180d6adc3688` | `52513d82805c42b691979c583c422002` |
| `sys_ux_screen` "List Page" | `ba7fe1c90717431281f80c97a85e108c` | `827deda9912d474e92df7ac689364822` |
| `sys_ux_screen` "Record Default" | `3fae7c7381fd4803aacef7aa5083d281` | `77058650321a4661a956d798382219e6` |
| `sys_ux_screen` "Simple List" | `d8b169da58d64d7d997f7e7166ce7e3d` | `63a77ae4fc0d49d1956d46324bb95a3a` |
| `sys_ux_list_menu_config` | `b6e997f62e0f4314a7cbb0de7214f512` | `ef4fe7fd75d74b9bb28ad8c84339c6a4` |
| `sys_ux_list_category` | `1dc10e7ec70a408385474cb79d72f7d1` | `14c102226cd74c0490b99f3c4929576e` |
| `sys_ux_list` "Open" | `f21a4510bf7441e4a266dcfb68679812` | `ba346b46469740a7a4c853fc931424bf` |
| `sys_ux_list` "All" | `2cba455fb33a4bb282d539e4c31fd854` | `23fa62660988461f87a30c82a741ebf1` |
| `sys_ux_applicability` | `6560204c89764f21b9adc3e731726b18` | `aa4fb2ebe29c4f09ac1c3fc41c9eca62` |
| `sys_ux_data_broker_transform` | `9fc875fe80884858b065e0748c768912` | `391f1a6648f94c25851c9ab904704cff` |
| `sys_ux_client_script_include` | `4be6c335d3d94bebb20718f3a3232215` | `a651b63040714de8874ad4bbe62ed315` |
| `sys_ux_page_property` "uibmProbe" | `c0a97c6017de43b39a30ca284236e36a` | `548e37c09234407f81dd27320ffb43b4` |

The file `tests/scope-fluent/rows-table.md` holds all rows.

### 13.16.3 Fields that are the same on every row

| Field | Application A | Application B | Evidence |
|---|---|---|---|
| `sys_scope` | `6388e0404f5e45199962da3ba184869c` | `e50fc91ae89342c9bb1e4b6cf36f6751` | [TEST] |
| `sys_scope.scope` | `x_906694_uibm_a` | `global` | [TEST] |
| `sys_package` | the same sys_id as `sys_scope` | the same sys_id as `sys_scope` | [TEST] |
| `sys_policy` | empty | empty | [TEST] |
| `sys_update_name` | `<table>_<sys_id>` | `<table>_<sys_id>` | [TEST] |
| `sys_created_by` | `admin` | `admin` | [TEST] |

In application B, `sys_scope` holds the sys_id of the application. It does not hold `global`. [TEST] So a query `sys_scope=global` does not find these rows. A query `sys_scope.scope=global` finds them. [TEST]

### 13.16.4 Finding 1: fields left empty after the install

Two fields were empty on the instance after the install. On rows that the platform makes, a business rule fills them. A business rule is a server script that runs when a record changes. [TEST]

| Table.field | State after the install | The business rule that would fill it |
|---|---|---|
| `sys_ux_page_property.unique_name` | empty on all 8 rows, in both applications | "UxPage Property Unique Name", before insert and update |
| `sys_ux_data_broker_transform.api_name` | empty in both applications | "Calculate Data Broker API Name" on `sys_ux_data_broker`, before insert and update |

Both business rules exist on the instance. The fields are still empty. So the application install did not run them. [TEST]

The 8 page property rows include the 7 rows that `Workspace()` makes. So every Fluent workspace has page properties with an empty `unique_name`. [TEST]

For comparison, UI Builder wrote this `unique_name` form in our other test. [TEST]

```
<scope string>.<registry sys_id>.root.global.<property name>
```

An example is `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_header`. [TEST]

Two other fields did not read empty, although the built XML did not hold them. [TEST] The first text of this section said that the instance filled them. Test UIBT-226 corrected that. [TEST] Both are calculated fields: `sys_dictionary.virtual` is `true`. A read computes the value, and the stored column is empty. The table shows what a read returns.

| Table.field | Application A | Application B |
|---|---|---|
| `sys_ux_applicability.api_name` | `x_906694_uibm_a.UIBM Scoped Audience` | `global.UIBM GlobalApp Audience` |
| `sys_ux_client_script_include.api_name` | `x_906694_uibm_a.UIBMProbeInclude` | `global.UIBMProbeInclude` |

What a calculated field means here (test UIBT-226). [TEST]

- A read of the row shows `<scope>.<name>`. For an include, the calculation returns a written value first, else `<scope>.<name>`.
- A query does not compute. `api_name=<the shown value>` finds no row. `api_nameISEMPTY` finds the row.
- The same is true after an update set commit. The commit rows of test UIBT-116 are not found by `api_name=global.UIBM T116 IncAuto` or `api_name=global.UIBM T116 Aud`.
- Only a Table API insert stored a value that nobody wrote. The Table API row "UIBM T116 AutoAud" is found by its `api_name`.
- So write `api_name` in `data` for every include. The install stores a written value.
- The same holds for an audience. [TEST] In prompt v1.3 test T10 (2026-11-30), the path C source wrote the audience `api_name` `x_906694_uibm_w10.UIBM W10 Agents`. The install stored it exactly as written, and the read-back showed no change. Prompt v1.2 test T10 saw the same. The detail is in `tests/prompt-v1.3/T10/C/result.md`.
- Whether a page finds an audience or an include by a computed name is not tested. It needs a browser. [UNSURE]

What this means. [TEST]

- The workspaces opened with the empty `unique_name` values. So an empty `unique_name` did not stop the shell.
- We did not put that data broker on a page, and we did not run it. Test UIBT-108 later ran a broker with an empty `api_name` that came in by update set. A page that binds it by sys_id gets its output. [TEST] A Fluent-installed broker with an empty `api_name` was not run. [UNSURE]
- A Fluent author can set both fields in `data`. The install keeps them as written. [TEST] Test UIBT-81 wrote `api_name` = `x_906694_uibm_tf.UIBM T81 Transform` in the source. That data broker ran on a page and returned its text. [TEST] Tests UIBT-80 and UIBT-82 wrote `unique_name` on three page properties. [TEST]
- Test UIBT-80 gives one more proof that the install runs no business rule. The `sys_ux_macroponent.required_translations` value stayed as written. [TEST] A Table API write of the same kind of row builds that list again (test UIBT-83). [TEST] So a Fluent source must hold the full list itself.
- Test UIBT-132 shows the same for a page property. A `Record()` row of `sys_ux_page_property` with two translatable labels had an empty `required_translations` and an empty `unique_name` after the install. The 7 generated properties of `Workspace()` also have no `required_translations`. [TEST] One Table API PATCH of `description` then filled both fields. `required_translations` got two entries of the form `{"message":"...","code":"","comment":""}`, in alphabetical order. `unique_name` got `x_906694_uibm_tg.5a56bc1481ef6a08a45348dc9db405ab.root.global.uibmT132Labels`. [TEST] So the first later write through the platform fills the fields, and the install does not.
- In application B the `api_name` starts with `global.`. A row of true Global with the same name would get the same `api_name`. Test UIBT-116 tried this clash. [TEST] The clash cannot exist for data brokers and client script includes. The tables `sys_ux_data_broker` (with its child tables) and `sys_ux_client_script_include` have a unique database index on `api_name`. The first row written keeps the name. [TEST]
  - A Table API insert of the second row answers HTTP 403, "Error during insert of ...". [TEST]
  - An update set commit DROPS the second row. The retrieved set still says "committed", and the preview shows 0 problems. The error stands only in `sys_update_set_log`: "Duplicate entry 'global.UIBM T116 Lanes' for key 'api_name'". [TEST]
  - A Fluent install DROPS the second row too, and the install log still says "Installation completed" (test UIBT-226). [TEST] Every other row of the install is written. The only trace is a `syslog` row, level error, source `com.glide.ui.ServletErrorListener`: "Duplicate entry 'x_906694_uibm_th.UIBM T226 Dup' for key 'api_name'". For an include the key is `api_name_2`.
  - An include clashes only when both rows have a stored `api_name`. A row whose name is only computed does not block a second row. Then two or three rows show one `api_name` (test UIBT-226). [TEST]
  - A commit and a Fluent install write a second audience with the same shown `api_name`. The Table API still refuses it (403). [TEST] The dictionary says `unique` = `true` for `sys_ux_applicability.api_name` too. The rows do not clash, because their stored columns are empty (test UIBT-226). [TEST] Two stored values were not tested. [UNSURE]
  - So a Fluent author of application B must pick broker and include names that true Global does not use. After each install, read `syslog` for "Duplicate entry". Chapter 14, section 14.7, has the detail.

### 13.16.5 Finding 2: no update set rows

An update set is a named group of recorded changes. The table is `sys_update_set`. Each recorded change is a row in `sys_update_xml`.

| Query | Result | Evidence |
|---|---|---|
| `sys_update_set` where `application` is A or B | 0 rows | [TEST] |
| `sys_update_set` created at or after the install time | 0 rows | [TEST] |
| `sys_update_xml` where `application` is A or B | 0 rows | [TEST] |
| `sys_update_version` where `application` is A or B | 70 rows: 35 for each application | [TEST] |

So `now-sdk install` is an application install. It is not a customer update. It makes no update set, not even a "Default" one. [TEST] Test UIBT-226 saw the same after five installs: `sys_update_xml` has no row for the application. `sys_update_set_log` and `sys_upgrade_history_log` have no row for the test files. [TEST] So no log of these tables names a row that the install dropped (section 13.16.4).

The install writes version history. [TEST]

| Table | What the install wrote |
|---|---|
| `sys_update_version` | 35 rows for each application. All have `state` = `current` and `source_table` = `sys_upgrade_history`. |
| `sys_upgrade_history` | One row for each application. `to_version` is `x_906694_uibm_a` for A and `global` for B. |
| `sys_rollback_context` | One row for each application, with the state `recorded`. |

The result was the same for the scoped application and for the named global application. [TEST]

UI Builder acts differently. Every row that UI Builder made went into the current "Default" update set of the chosen application. [TEST]

Test UIBT-83 changed installed rows through the Table API. Each call had `sysparm_transaction_scope` set to the `sys_app` sys_id of the application. The instance made 4 `sys_update_xml` rows in the update set "Default" of the application. [TEST] So a later change on the instance is a recorded customer update. A real Save in UI Builder gives the same result (test UIBT-83, section 13.18.10). [TEST] A second Table API test made one `sys_update_xml` row per changed row (test UIBT-132). [TEST] A change in a classic form is not tested. [UNSURE] In test UIBT-132 the form of an installed row opened read-only, with the text "To edit this record click here". The test session could not use that link.

### 13.16.6 Finding 3: the URL prefix

The SDK guide gives the URL `/now/{path}/{landingPath}`. [SDK] That form failed for the `x_` application. [TEST]

| Workspace | URL | Result |
|---|---|---|
| UIBM Scoped WS, scope `x_906694_uibm_a` | `/now/uibm-scoped/home` | "The page you are looking for could not be found." |
| UIBM Scoped WS, scope `x_906694_uibm_a` | `/x/906694/uibm-scoped/home` | The workspace shell opens with a Home tab. The page says "You don't have any dashboards yet". |
| UIBM GlobalApp WS, scope string `global` | `/now/uibm-globalapp/home` | The same empty dashboard home opens. |

The prefix comes from the scope string of the `sys_ux_page_registry` row. [TEST]

- An `x_<vendor>_<app>` scope gives `/x/<vendor>/<path>`.
- The scope string `global` gives `/now/<path>`.
- No field on the row holds the prefix.
- The application part of the scope name is not in the URL. Two applications of one vendor share the same URL name space.

Store applications with an `sn_` scope use `/now/`. Service Operations Workspace is an example: its scope is `sn_sow` and its URL is `/now/sow/`. [PDI] We do not know the rule for other prefixes. [UNSURE]

### 13.16.7 Other findings

| Finding | Evidence |
|---|---|
| `Workspace()` made exactly 23 rows in both scopes. | [TEST] |
| `Workspace()` made no ACL. `sys_security_acl` had 0 rows for both applications. | [TEST] |
| The install made no `sys_scope_privilege` row. | [TEST] |
| `sys_app.runtime_access_tracking` is `permissive` and `sys_app.js_level` is `es_latest` in both applications. | [TEST] |
| `sys_app.can_edit_in_studio` is `true` in both applications. | [TEST] |
| The install of application B finished on the first try. We did not use `--reinstall`. | [TEST] |
| After the test, `sys_scope` where `scope=global` gives two rows: Global and application B. | [TEST] |
| The Table API cannot read `sys_package`. It answers 403. | [TEST] |
| Both workspaces have a URL in UI Builder: `/now/builder/ui/experience/<registry sys_id>`. | [TEST] |

More values of the two `sys_app` rows: `version` = `0.0.1`, `application_runtime_policy` = `none`, `trackable` = `true`, `licensable` = `true` and `enforce_license` = `log`. `source` is the same text as `scope`. [TEST]

A note on the field names. `sys_app` extends `sys_scope`, and `sys_scope` extends `sys_package`. On dev435256 the dictionary puts `js_level`, `runtime_access_tracking` and `can_edit_in_studio` on `sys_scope`. It puts `package_resolver_version` on `sys_package`. [PDI] A `sys_app` row gets these fields from its parents.

Both applications are still installed on dev435256. [TEST]

## 13.17 What the SDK cannot do

Each point below rests on one kind of evidence: the 4.14.3 package holds no function, no document and no plugin for the item. [SDK]

Only these `sys_ux_*` table names occur in the build code. [SDK]

`sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_registry_m2m_category`, `sys_ux_page_property`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability`, `sys_ux_applicability_m2m_list`, `sys_ux_form_action`, `sys_ux_lib_asset`, `sys_ux_theme_asset`, `sys_ux_extension_point`, `sys_ux_data_broker`, `sys_ux_data_broker_transform`, `sys_ux_data_broker_scriptlet`, `sys_ux_client_script`, `sys_ux_client_script_include`.

| # | Limit | Detail |
|---|---|---|
| 1 | No function for page content | No function describes a page, a variant, a layout, a component on a page, a property binding, an event mapping, a client state parameter, a data resource on a page or a client script. Section 13.18 covers this gap. |
| 2 | A fixed set of pages | `Workspace()` makes exactly four routes: `home`, `list`, `record` and `simplelist`. No property adds a page, changes route parameters, sets a screen condition or changes the order of screens. |
| 3 | A fixed record page | Each workspace gets one "Record Default" macroponent from a template. The template has no parameters. |
| 4 | Fixed chrome | `chrome_toolbar`, `chrome_header` and `chrome_footer` are constants. `chrome_tab` comes only from `tables`. No function sets toolbar items, search, notifications, user preferences or a logo. |
| 5 | No icon | The build writes `sys_ux_app_config.icon` and `sys_ux_app_config.custom_icon` as empty. |
| 6 | No choice of experience type | `root_macroponent`, `parent_app` and the menu category are fixed to the workspace shell. No function makes a portal-style experience or an experience with another app shell. |
| 7 | `active: false` is partial | It sets only `sys_ux_page_registry.active`. |
| 8 | No ACL, role, dashboard or list menu from `Workspace()` | The author writes each one with its own call. |
| 9 | No function for a custom component | No function defines a macroponent as a component. The package documents hold no component command. |
| 10 | No function for a data broker | `sys_ux_data_broker` is only the target of an ACL. |
| 11 | No function for a UX client script or a UX client script include | The two table names occur only in the script table set of the generic record plugin. |
| 12 | No function for a theme or a style | `sys_ux_theme` and `sys_ux_style` do not occur in the build code. The build writes `sys_ux_theme_asset` only for fonts and CSS files. |
| 13 | No function for declarative actions | The author writes `sys_ux_form_action` and `sys_ux_form_action_layout_item` by hand. No function covers list actions, related list actions or action assignments. Two or more form actions with an empty `ui_action` need the XML form (13.9.2). |
| 14 | No function for extension points or page collections | `sys_ux_extension_point` occurs only as a folder name for `transform`. |
| 15 | Dashboard widget properties have no types | A wrong sys_id installs with no error and shows an empty widget. |
| 16 | No builder behaviour | Nothing that UI Builder does on save runs. `Record()` writes only the listed fields. |
| 17 | A partial conversion back to Fluent | Changes from UI Builder to generated records come back as text in `defaultRecordOverrides`. Records that were added on the instance are unhandled records for the `Workspace()` call. `transform` writes each one as a `Record()` file in `src/fluent/generated/other/<table>/` (test UIBT-83). [TEST] |

Our test adds three limits of the install path. [TEST]

| # | Limit | Detail |
|---|---|---|
| 18 | Business rules do not run on install | `sys_ux_page_property.unique_name` and `sys_ux_data_broker_transform.api_name` stay empty, unless the source sets them. `sys_ux_macroponent.required_translations` stays as written (test UIBT-80). No path check runs, no `specificity` is computed and no helper row of an action is made (test UIBT-226). Dictionary defaults are applied. |
| 19 | No update set | The install writes no `sys_update_set` row and no `sys_update_xml` row. |
| 20 | The documented URL is wrong for an `x_` scope | The real URL starts with `/x/<vendor>/`. |

The `Record()` function removes none of limits 1 to 17 by itself. It lets the author write the rows. The author must still know every field and every JSON key. That knowledge is the subject of chapters 3 to 10. Test UIBT-80 shows that this knowledge is enough. A page written this way installs, runs and opens in UI Builder. [TEST]

### 13.17.1 Playbooks and the user interface

A playbook is a guided process that a workspace can show on a record page. The table is `sys_pd_process_definition`. Fluent writes playbooks with the `wfa.playbook` functions and the `Playbook` function. [SDK] Chapter 10 covers the playbook action records.

Fluent touches the playbook user interface in two places. [SDK]

| Place | What it holds |
|---|---|
| The fourth argument of `wfa.playbook.activity` | The experience properties of the activity. The guide says they control the presentation. Examples are a tagline, a title, an icon and a form view. |
| `actionOverrides` on an activity | A list of `{ actionAssignment, label, displayOrder }`. Each item changes one declarative action on the card of the activity. |

`actionAssignment` is a sys_id or a `Record<'sys_declarative_action_assignment'>`. The guide says those rows "are app/experience-specific platform configuration, not authored via Fluent". [SDK] The guide gives a filter for the assignments of the playbook card: `model=ca57d12e730333004a905ee515f6a7b2`. [SDK]

The guide lists what Fluent does not support for playbooks. The list holds Questionnaire activities, activity definitions outside `ActivityDefinitions.Core`, some triggers, custom process types, the legacy schema version and image attachments. [SDK]

The SDK documents that we read do not say how to put the Playbook component on a UI Builder page. [UNSURE] That step is page content. So it falls under limit 1.

Test OPS-1 installed a playbook from Fluent. After the install its row had `sys_pd_process_definition.active` = true and `status` = `draft`. [PDI] Nobody ran it on a page. [UNSURE] The README of the app says to activate it by hand in Workflow Studio after each install that changes it.

### 13.17.2 The `AiuxPlugin` and the `sys_aix_*` tables

The build code also holds a plugin named `AiuxPlugin` for tables that start with `sys_aix_`. [SDK]

| Fact | Evidence |
|---|---|
| The table names in the build code are `sys_aix_project`, `sys_aix_widget`, `sys_aix_page`, `sys_aix_experience`, `sys_aix_app_shell`, `sys_aix_menu`, `sys_aix_layout`, `sys_aix_theme` and `sys_aix_dashboard`. The list in our notes ends with "…", so it may hold more. | [SDK] |
| The plugin reads a file named `aiux.json`. It has no `.now.ts` function. | [SDK] |
| `init` has two templates for it: `javascript.aiux` and `javascript.aiux-extension`. Neither allows a global application. | [SDK] |
| `Acl()` has three types for it: `aiux_page`, `aiux_widget` and `aiux_experience`. | [SDK] |

These tables are not `sys_ux_*` tables. So this is another framework. It is not UI Builder. We do not know which ServiceNow tool writes these tables on an instance. We do not know if a newer builder uses them. [UNSURE] This monograph does not cover the framework. Chapter 1 notes the name.

## 13.18 The page content gap

This monograph serves a later tool that writes UI Builder records from text. That tool has two possible output forms. One is update set XML. The other is Fluent source with `Record()` calls. Chapter 18 compares them. This section states the gap in the SDK that the tool must fill. It then shows the Fluent form of a page. The tests UIBT-80 to UIBT-83 proved that form on dev435256. [TEST] Section 13.18.10 gives the results.

### 13.18.1 The gap in one paragraph

Fluent can write the frame of a workspace. `Workspace()` writes the experience, its routes and its screens. `UxListMenuConfig()` writes the list menu. `Applicability()` writes the audiences. `Record()` writes a row in any `sys_ux_*` table. [SDK] [TEST] But no Fluent function describes what is on a page. Page content is JSON text in five fields of one `sys_ux_macroponent` row. The SDK has no type, no schema and no check for that JSON. [SDK] So an author who wants a page from code must write that JSON by hand. Chapters 4 to 8 give the grammar of that JSON.

**The gap can be filled.** A full page can be written as Fluent `Record()` rows with 32-hex `Now.ID` keys. Test UIBT-80 wrote one experience with one page as 12 rows. The page has a heading, a button, a data resource, a client state parameter and a client script. The source built and installed with no change to any field. [TEST] The page ran at `/x/906694/uibm-t80/home`. Two clicks changed "Clicks: 0" to "Clicks: 2". UI Builder opened the page with no repair prompt. [TEST]

The example is a short part of the test source `t80.now.ts`. Five JSON fields and three default fields are cut here. The `composition` JSON names the client script by the sys_id `1a3e8282eedaa967079bf7e55824e221`. The 32-hex key gives the script row exactly that sys_id. [TEST]

```ts
export const t80Page = Record({
    $id: Now.ID['299c27ef47b8487e3b730e852884427d'],
    table: 'sys_ux_macroponent',
    data: {
        name: 'UIBM T80 Home default',
        category: 'page',
        extends: '19be392623033300f4b4c50947bf65ba',
        schema_version: '1.0.0',
        props: '[]',
        internal_event_mappings: '{}',
        // cut: required_translations, form_factors, state_properties, data, layout
        composition: Now.include('./t80/composition.json'),
    },
})

export const t80ClientScript = Record({
    $id: Now.ID['1a3e8282eedaa967079bf7e55824e221'],
    table: 'sys_ux_client_script',
    data: {
        name: 'UIBM T80 Count click',
        macroponent: t80Page,
        type: 'default',
        target: 'macroponent',
        script_api_version: '2.0.0',
        required_translations: '[]',
        script: Now.include('./t80/count-click.client.js'),
    },
})
```

The full source is in the project folder `tests/uibt/UIBT-83/src-0-installed/fluent/`. So the gap is a gap of help. It is not a gap of ability. The SDK still gives no type, no schema and no check for the page JSON.

![What Workspace() generates, what has no Fluent function, and the Record() rows for one more page](../diagrams/ch13-page-gap.svg)

### 13.18.2 What `Workspace()` generates and what it cannot express

The left column lists what one `Workspace()` call writes. [SDK] [TEST] The right column lists what no property of the call can express. [SDK]

| Part of an experience | What `Workspace()` generates | What it cannot express |
|---|---|---|
| Experience | 1 `sys_ux_page_registry` row with the workspace shell | Another app shell. An icon. |
| UX app configuration | 1 `sys_ux_app_config` row | Any field beyond `name` and `landing_path` |
| Menu entry | 1 `sys_ux_registry_m2m_category` row in the "Workspace" category | Another category |
| Page properties | 7 `sys_ux_page_property` rows. 3 hold fixed JSON. 1 comes from `tables`. | One more page property. A toolbar item for a new page. Search, notifications or a logo. |
| Routes | 4 `sys_ux_app_route` rows: `home`, `list`, `record`, `simplelist` | A fifth route. Other URL parameters. A nested route under a viewport. |
| Screen collections | 4 `sys_ux_screen_type` rows | A fifth one |
| Page variants | 4 `sys_ux_screen` rows, one for each route | A second variant. A `screen_condition`. An order. An audience on a variant. |
| Pages | 1 `sys_ux_macroponent` row, "Record Default", from a fixed template. The other 3 screens use platform pages. | A page with the author's own content |
| Components on a page | The 46 nodes of the template | One node in `sys_ux_macroponent.composition` |
| Data resources on a page | The 2 data resources of the template | One entry in `sys_ux_macroponent.data` |
| Layout of a page | The grid of the template | Any `sys_ux_macroponent.layout` |
| Client state parameters | None. The field is empty. | One entry in `sys_ux_macroponent.state_properties` |
| Page event handlers | 1 key of the template | Any `sys_ux_macroponent.internal_event_mappings` |
| Event mappings of components | The ones inside the template | One `eventMappings` entry on a node |
| Client scripts | None | A `sys_ux_client_script` row and its link to a page |
| Editor preview values | None | A `sys_uib_screen_test_values` row |
| Access | None | The `ux_route` ACL. `Acl()` writes it. |

The author can change a generated row through `defaultRecordOverrides`. That property takes the whole row as field values. It gives no help with the JSON inside a field. [SDK]

So the gap has two parts.

1. **Rows.** `Workspace()` cannot add a page, a variant or a client script. `Record()` can write these rows. Tests UIBT-80 and UIBT-82 wrote a page, a variant, a route and a client script this way. [TEST]
2. **Content.** Nothing in the SDK knows the JSON inside `sys_ux_macroponent`. `Record()` takes it as a string and does not check it. [SDK]

### 13.18.3 The rows of one page

Our UI Builder test shows which rows UI Builder writes. We made one experience and one empty page named "Home". [TEST]

| Step in UI Builder | Rows that UI Builder wrote | Fluent call that can write the row |
|---|---|---|
| Create experience | `sys_ux_app_config` | `Record()` |
| | `sys_ux_page_registry` | `Record()` |
| | `sys_security_acl` of type `ux_route`, and `sys_security_acl_role` | `Acl()` |
| First open of the experience | `sys_ux_page_property` rows `chrome_header` and `chrome_footer` | `Record()` |
| Create page | `sys_ux_screen_type` | `Record()` |
| | `sys_ux_app_route` | `Record()` |
| | `sys_ux_macroponent` | `Record()` |
| | `sys_ux_screen` | `Record()` |
| | `sys_uib_screen_test_values` | `Record()` |

One public application shows the same groups of rows, with time stamps that match the steps in a video. [GH] It adds three more groups. [GH]

| Step in UI Builder | Rows |
|---|---|
| New variant of a page | `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values`. No new route and no new screen collection. |
| Delete a variant | The same three rows become delete records. The route and the screen collection stay. |
| Audience on a variant | One `sys_ux_applicability_m2m_screen` row |

The fields of each row come next. They are the fields in the update set XML that UI Builder wrote. [TEST]

| Table | Fields that UI Builder set |
|---|---|
| `sys_ux_app_config` | `name`, `landing_path` = `home`, `active` = `true`, `disable_auto_reflow` = `false`, `encode_query_string` = `false` |
| `sys_ux_page_registry` | `title`, `path`, `active` = `true`, `admin_panel`, `admin_panel_table` = `sys_ux_app_config`, `root_macroponent`, `parent_app` |
| `sys_security_acl` | `name`, `type` = `ux_route`, `operation` = `read`, `active` = `true`, `admin_overrides` = `true`, `advanced` = `false`, `decision_type` = `allow`, `local_or_existing` = `Existing` |
| `sys_ux_page_property` | `name`, `type` = `json`, `value`, `page`, `order` = `1000`, `required_translations` = `[ ]`, `unique_name` |
| `sys_ux_screen_type` | `name` |
| `sys_ux_app_route` | `name`, `route_type`, `app_config`, `screen_type`, `parent_macroponent`, `order` = `0`, `interoperable` = `false` |
| `sys_ux_macroponent` | `name`, `category` = `page`, `extends`, `schema_version` = `1.0.0`, `props` = `[]`, `layout`, `form_factors`, `required_translations` = `[]`, `keyboard_shortcuts` = `{}`, `style_config` = `{}`, `disable_auto_reflow` = `false` |
| `sys_ux_screen` | `name`, `screen_type`, `app_config`, `macroponent`, `parent_macroponent`, `order` = `0`, `active` = `true`, `disable_auto_reflow` = `true`, `disable_interoperable` = `false`, `macroponent_config`, `required_translations` = `[ ]` |
| `sys_uib_screen_test_values` | `screen` |

The new page had no value in `composition`, `data`, `state_properties` and `internal_event_mappings`. We did not press Save. [TEST] The public application shows the same empty fields on three new pages. Its first save with content wrote `[]` into `data` and `{}` into `internal_event_mappings`. [GH]

The rows also held `sys_domain` and `sys_domain_path` on `sys_ux_screen` and `sys_ux_page_property`. [TEST] The example below leaves these two fields out. Chapter 16 covers domain fields.

### 13.18.4 A complete Fluent source for an experience with one empty page

The source below writes the same rows with Fluent. Each field value copies our UI Builder test. Only the names, the path and the ids are new. [TEST]

**Status.** We did not build this exact file. Test UIBT-80 built and installed a source of the same form. [TEST] That source holds the content of set C of chapter 18. It has the same 10 calls and one more call for a `sys_ux_client_script` row. It installed, the page rendered, and UI Builder opened it. [TEST] The test source differs in three points. It uses 32-hex `Now.ID` keys. It sets `unique_name`. Its JSON has line breaks. Section 13.18.10 gives the results.

The example is for an application with the scope `x_906694_uibm_a`.

```ts
import '@servicenow/sdk/global'
import { Record, Acl } from '@servicenow/sdk/core'

// 1. UX app configuration. It joins the routes and the screens.
export const uibpAppConfig = Record({
    $id: Now.ID['uibp_app_config'],
    table: 'sys_ux_app_config',
    data: {
        name: 'UIBM Fluent Page',
        landing_path: 'home',
        active: true,
        disable_auto_reflow: false,
        encode_query_string: false,
    },
})

// 2. The experience.
//    root_macroponent = the platform macroponent "Workspace App Shell".
//    parent_app       = the platform sys_ux_app row "Unified Navigation app shell".
export const uibpRegistry = Record({
    $id: Now.ID['uibp_registry'],
    table: 'sys_ux_page_registry',
    data: {
        title: 'UIBM Fluent Page',
        path: 'uibm-fluent-page',
        active: true,
        admin_panel: uibpAppConfig,
        admin_panel_table: 'sys_ux_app_config',
        root_macroponent: 'c276387cc331101080d6d3658940ddd2',
        parent_app: 'c86a62e2c7022010099a308dc7c26022',
    },
})

// 3. The route ACL. The build also writes the sys_security_acl_role row.
//    The name follows the URL prefix of an x_ scope: x.<vendor>.<path>.*
Acl({
    $id: Now.ID['uibp_route_acl'],
    type: 'ux_route',
    operation: 'read',
    localOrExisting: 'Existing',
    name: 'x.906694.uibm-fluent-page.*',
    roles: ['canvas_user'],
})

// 4. The two page properties that UI Builder writes on the first open.
Record({
    $id: Now.ID['uibp_prop_chrome_header'],
    table: 'sys_ux_page_property',
    data: {
        name: 'chrome_header',
        type: 'json',
        order: 1000,
        page: uibpRegistry,
        required_translations: '[ ]',
        value: `{"privatePage":{"userPrefsEnabled":false,"searchEnabled":false,"currentScreenLinkConfiguration":{},"globalTools":{"collapsingMenuId":0,"primaryItems":[],"secondaryItems":[]}},"publicPage":{"menuEnabled":false,"searchEnabled":false,"logoRoute":{},"actionButtons":[]}}`,
    },
})

Record({
    $id: Now.ID['uibp_prop_chrome_footer'],
    table: 'sys_ux_page_property',
    data: {
        name: 'chrome_footer',
        type: 'json',
        order: 1000,
        page: uibpRegistry,
        required_translations: '[ ]',
        value: `{"public_page":{"enable_footer_topbar":false,"footer_topbar_options":{},"enable_footer_bar":false,"footer_bar_options":{}}}`,
    },
})

// 5. The screen collection of the page.
export const uibpHomeScreenType = Record({
    $id: Now.ID['uibp_home_screen_type'],
    table: 'sys_ux_screen_type',
    data: { name: 'Home' },
})

// 6. The route. route_type is the URL part after the path.
export const uibpHomeRoute = Record({
    $id: Now.ID['uibp_home_route'],
    table: 'sys_ux_app_route',
    data: {
        name: 'Home',
        route_type: 'home',
        app_config: uibpAppConfig,
        screen_type: uibpHomeScreenType,
        parent_macroponent: 'c276387cc331101080d6d3658940ddd2',
        order: 0,
        interoperable: false,
    },
})

// 7. The page. extends = the platform macroponent "Page Template".
//    composition, data, state_properties and internal_event_mappings have no value,
//    as on a new page in UI Builder.
export const uibpHomePage = Record({
    $id: Now.ID['uibp_home_page'],
    table: 'sys_ux_macroponent',
    data: {
        name: 'Home default',
        category: 'page',
        extends: '19be392623033300f4b4c50947bf65ba',
        schema_version: '1.0.0',
        props: '[]',
        required_translations: '[]',
        keyboard_shortcuts: '{}',
        style_config: '{}',
        disable_auto_reflow: false,
        form_factors: `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}`,
        layout: `{"default":{"children":null,"items":[],"root":null,"rules":null,"styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"queries":[{"layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"},"queryId":"custom_ff_1"}],"version":"3.1.0"}`,
    },
})

// 8. The variant. It joins the screen collection to the page.
export const uibpHomeScreen = Record({
    $id: Now.ID['uibp_home_screen'],
    table: 'sys_ux_screen',
    data: {
        name: 'Home default',
        screen_type: uibpHomeScreenType,
        app_config: uibpAppConfig,
        macroponent: uibpHomePage,
        parent_macroponent: 'c276387cc331101080d6d3658940ddd2',
        order: 0,
        active: true,
        disable_auto_reflow: true,
        disable_interoperable: false,
        required_translations: '[ ]',
        macroponent_config: `{"bare":{"type":"JSON_LITERAL","value":true},"headerLevel":{"type":"JSON_LITERAL","value":"1"},"headingOnlyVisibleToScreenReaders":{"type":"JSON_LITERAL","value":false},"interceptNotifications":{"type":"JSON_LITERAL","value":false},"label":{"type":"JSON_LITERAL","value":""},"propagateNotifications":{"type":"JSON_LITERAL","value":false},"scrollable":{"type":"JSON_LITERAL","value":"y"}}`,
    },
})

// 9. The preview values of the UI Builder editor. UI Builder wrote only the screen.
Record({
    $id: Now.ID['uibp_home_test_values'],
    table: 'sys_uib_screen_test_values',
    data: { screen: uibpHomeScreen },
})
```

Notes on the example.

- The file has 10 Fluent calls. The build should write 11 rows, because `Acl()` also writes one `sys_security_acl_role` row. [SDK]
- A reference to one of our own rows is the record constant. A reference to a platform record is the sys_id as a string. Section 13.10.1 gives this rule. [SDK]
- The three platform sys_ids are the same in the SDK build code, on dev435256 and in the public exports that we read. [SDK] [PDI] [GH]
- Each JSON field is a template string. The public project that `now-sdk` pulled from UI Builder uses the same form. [GH]
- A template string has three traps. A backslash in the JSON needs a second backslash. The characters `${` start an expression, so the author writes `\${`. A backtick needs a backslash before it. Tests UIBT-81 and UIBT-83 show these three escapes. [TEST] The JSON above has none of the three.
- The JSON is on one line here. UI Builder wrote the same JSON with line breaks and spaces. [TEST] The form does not matter. One-line JSON (test UIBT-82) and JSON with line breaks (test UIBT-80) both rendered and opened in UI Builder. [TEST]
- The `Acl()` call uses the `name` form from section 13.8.3. That form built and installed in test UIBT-80. [TEST] UI Builder still showed "Roles: No roles found". The cause is the name that UI Builder looks up, `now.<path>.*` (test UIBT-112). The ACL works at run time (test UIBT-106). [TEST]
- The source does not set `sys_ux_page_property.unique_name`. The install does not fill it. Section 13.16.4 shows this. [TEST] UI Builder would write `x_906694_uibm_a.<registry sys_id>.root.global.chrome_header`. With a 32-hex `Now.ID` key on the registry row, the author can write the field at once. Test UIBT-80 did this, and the install kept the value. [TEST] With a named key, the author can add the field after the first build, when `keys.ts` holds the registry sys_id.
- The source writes no `sys_ux_registry_m2m_category` row. UI Builder wrote none. [TEST] Without that row, the experience is not in the "Workspaces" group of the menu. Section 13.4.5 gives the three fields of the row.
- By the rule in section 13.4.12, the URL is `/x/906694/uibm-fluent-page/home`. Test UIBT-80 confirmed the prefix `/x/906694/` for its own path. [TEST] In our UI Builder test, the same empty page showed the shell and the text "No content available." [TEST]
- A `sys_ux_page_registry` row from `Record()` does not convert back to a `Workspace()` call. [SDK]

### 13.18.5 The same page with one component

The next step is content. One public application gives a real example of the smallest step. The author added one "Stylized text" component to an empty page and saved. [GH] Five fields of the `sys_ux_macroponent` row changed: `composition`, `layout`, `required_translations`, `data` and `internal_event_mappings`. [GH]

The call below replaces call 7 of the example. The JSON copies that saved page. Only the text "Hello from Fluent" is new. [GH] The page in that application was not a responsive page. Its `form_factors` field holds `{}`. Its layout has the version `3.0.0` and no `queries` part. The call keeps these three values together. [GH]

```ts
export const uibpHomePage = Record({
    $id: Now.ID['uibp_home_page'],
    table: 'sys_ux_macroponent',
    data: {
        name: 'Home default',
        category: 'page',
        extends: '19be392623033300f4b4c50947bf65ba',
        schema_version: '1.0.0',
        props: '[]',
        disable_auto_reflow: false,
        form_factors: '{}',
        data: '[]',
        internal_event_mappings: '{}',
        required_translations: `[{"message":"Hello from Fluent","comment":""}]`,
        composition: `[{"definition":{"id":"4335ba6dca80378f7ba7a67cd6667bec","type":"MACROPONENT"},"elementId":"stylized_text_1","elementLabel":"Stylized text 1","eventMappings":[],"isHidden":{"type":"JSON_LITERAL","value":null},"preset":null,"propertyValues":{"configAria":{"type":"JSON_LITERAL","value":{}},"css":{"type":"JSON_LITERAL","value":"* { }"},"tag":{"type":"JSON_LITERAL","value":"h1"},"text":{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":"Hello from Fluent"}}},"slot":null,"styles":null}]`,
        layout: `{"default":{"children":null,"items":[{"element_id":"stylized_text_1","styles":{}}],"root":null,"rules":null,"styles":{"flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.0.0"}`,
    },
})
```

We did not build this exact call. Tests UIBT-80 and UIBT-82 built pages of the same form with other content. Both pages rendered and opened in UI Builder. [TEST]

Rules that this small page already shows. [GH]

- The `elementId` in `composition` and the `element_id` in `layout` must be the same text.
- The text of a `TRANSLATION_LITERAL` appears a second time, in `required_translations`.
- `definition.id` is the sys_id of the component's macroponent. On dev435256 the row `4335ba6dca80378f7ba7a67cd6667bec` has the name "Stylized text". Its scope is `sn_stylized_text`. [PDI]
- No part of the build checks any of these rules. [SDK]

Test UIBS-03 shows what UI Builder writes into the `queries` part of a responsive page after the author adds a component. [TEST] The test added a Heading to a responsive page in UI Builder 30.1.12 and saved. `layout.default.items` became `[{"element_id":"heading_1"}]`. `layout.queries[0].layout.items` stayed `[]`. So the builder does not copy the item into the `custom_ff_1` query. `form_factors` did not change. The detail is in `tests/uibt/UIBS-03/result.md`. Test UIBT-80 gives one pair that works in Fluent. Its page has `form_factors` with `custom_ff_1` and a layout of version `3.1.0`. The `default` part names two items. The `queries` entry has an empty `items` list. That page rendered and opened in UI Builder. [TEST]

Chapter 4 gives the full grammar of the five JSON fields. Chapter 18 gives a larger page with a data resource, a client state parameter, a client script and an event mapping.

### 13.18.6 One more page in a `Workspace()` workspace

A second form mixes the two ways. `Workspace()` writes the 23 standard rows. `Record()` rows add one more page. The new rows need three values from the generated rows.

| Value that the new rows need | Where it is | Problem |
|---|---|---|
| The sys_id of the `sys_ux_app_config` row | `keys.ts`, under `<workspace $id>_sys_ux_app_config_workspace` | The `Workspace` constant stands for the `sys_ux_page_registry` row, not for this row. [TEST] |
| A `route_type` that is free | The four generated routes use `home`, `list`, `record` and `simplelist`. | The author must choose another text. |
| The shell macroponent | `c276387cc331101080d6d3658940ddd2` | None. It is a fixed platform sys_id. |

The SDK documents show no way to name a generated child row in a `Record()` call. [SDK] One way is two builds. The first build writes `keys.ts`. The author then copies the sys_id into the source as a string. In our test application A that sys_id is `3e2b5a674b144faa9aa19c4637a94021`. [TEST] Test UIBT-82 ran both builds in another application. The sys_id string from `keys.ts` works in `app_config` of the route and of the screen. [TEST] In that test the sys_id was `4bacdcc8e8c641e884976d1029f5ebc0`. The install wrote 51 rows. All were the same as the built XML. The new page rendered at `/x/906694/uibm-t82/uibm-extra` and opened in UI Builder. [TEST]

```ts
// After the first build: the sys_ux_app_config sys_id from keys.ts, as a string.
// uibmExtraScreenType is a sys_ux_screen_type row, written as in call 5 of section 13.18.4.
export const uibmExtraRoute = Record({
    $id: Now.ID['uibm_extra_route'],
    table: 'sys_ux_app_route',
    data: {
        name: 'Extra',
        route_type: 'extra',
        app_config: '3e2b5a674b144faa9aa19c4637a94021',
        screen_type: uibmExtraScreenType,
        parent_macroponent: 'c276387cc331101080d6d3658940ddd2',
        order: 0,
        interoperable: false,
    },
})
```

The `sys_ux_screen` row needs the same `app_config` string. The route and the screen must name the same `app_config` and the same `parent_macroponent`. Chapter 18 calls this the rule of the two parents. The rule holds for a top-level page. A nested page differs (test UIBT-12). There the route names the page as its parent, and the screen names the shell. [TEST]

Two limits stay in this form.

- The generated `chrome_toolbar` holds only Home and List. So the new page has no icon in the side navigation. Test UIBT-82 confirms this. [TEST] A user reaches it only by URL or by a link from another page. To add an icon, the author must replace the whole `chrome_toolbar` row through `defaultRecordOverrides`. The key of that entry holds the sys_id of the row, so it also needs `keys.ts`. [SDK]
- `transform` reports the added rows as `unhandledRecords`. They do not become part of the `Workspace()` call. [SDK] `transform` keeps a `Record()` row in its own source file and edits it in place. It writes a row with no source as a new `Record()` file (test UIBT-83). [TEST]

### 13.18.7 What the author must get right with no help

The build accepted every `Record()` row in our test with no check of its content. [TEST] So each point below is the author's task. Nothing in the SDK reports an error. [SDK]

| Point | Rule | Where this monograph covers it |
|---|---|---|
| JSON grammar | Each JSON field must hold valid JSON of the right shape. | Chapter 4 |
| Ids inside JSON | `elementId` values must be unique on the page. `layout` must name the same ids. | Chapter 4 |
| Component ids | `definition.id` must be the sys_id of a macroponent on the target instance. | Chapter 7 |
| Property names | `propertyValues` keys must be the property names of the component. | Chapter 7 |
| Data resource ids | `definition.id` in `data` must be the sys_id of a data broker. | Chapter 5 |
| Script links | `composition` names a client script by sys_id. The `sys_ux_client_script` row names the page. Both must agree. | Chapters 6 and 18 |
| Fields that a business rule fills | `sys_ux_page_property.unique_name` and the data broker `api_name` stay empty after the install, unless the source sets them. The install does not build `required_translations` again. It computes no `specificity` (test UIBT-226). | Section 13.16.4 |
| Defaults | `Record()` "does not populate fields with their platform default values". This is true for the build output only. The instance fills the dictionary defaults at install (test UIBT-226). [TEST] | Section 13.10.1 |
| Names that must be free | A row with a stored `api_name` that exists is dropped at install, with no message in the install log (test UIBT-226). [TEST] | Sections 13.16.4 and 13.20 |
| Checks that a rule would do | No rule checks the registry path, the path depth or the number of registry rows of one app config (test UIBT-226). [TEST] | Section 13.20 |
| Access | The page needs a route ACL with the right name for the scope. | Section 13.8.3 |
| Translations | The text of each `TRANSLATION_LITERAL` must also be in `required_translations`. | Chapter 4 |

The script link needs one more step in Fluent. The page must hold the sys_id of the script row inside a JSON string. A record constant does not work inside a string. With a named key, the build makes the sys_id only when it writes `keys.ts`. [SDK]

A 32-hex `Now.ID` key solves this. The build uses the key as the sys_id of the row (test UIBT-80). [TEST] So the author knows the sys_id before the build and can write it into the JSON. One public project uses such keys, for example `Now.ID['c293e88053dd8710fea779b0a0490efb']`. [GH] That project came from `now-sdk transform`. The SDK document `now-id-guide.md` forbids invented sys_ids. [SDK] The build does not check this. [TEST] Section 13.2.6 gives the detail.

### 13.18.8 Tests that would settle this section

All tests run on dev435256 only. Tests 4 to 7 ran on 2026-11-27. Tests 1 to 3 did not run in their exact form. Chapter 18 holds the test plan and the test ids.

| # | Test | What it settles | Test id in chapter 18 | Result |
|---|---|---|---|---|
| 1 | Build and install the source of section 13.18.4. Read the rows. Open the URL. Open the experience in UI Builder. | Whether a page from `Record()` rows installs, renders and opens in the editor | none yet | Not run with this exact file. Test UIBT-80 settles the question with other content: yes. [TEST] |
| 2 | Replace call 7 with the call of section 13.18.5. Install again. | Whether hand-written `composition` and `layout` render | none yet | Not run with this exact call. In tests UIBT-80 and UIBT-82 hand-written `composition` and `layout` render. [TEST] |
| 3 | Open the page of test 2 in UI Builder. Press Save. Read the rows again. | What UI Builder rewrites on save | none yet | Not run. UI Builder opens the page read-only outside its scope. |
| 4 | Write a page with a client script. Use 32-character ids as `Now.ID` keys. | Whether a JSON string can name another `Record()` row | UIBT-80 | PASS. Yes. [TEST] |
| 5 | Write a transform data broker with `api_name` in `data`. | Whether the author can fill a field that a business rule would fill | UIBT-81 | PASS. Yes. The data broker also runs on a page. [TEST] |
| 6 | Use `Workspace()` and add a `Record()` page, as in section 13.18.6. Set `unique_name` on a page property. | Whether the mixed form works | UIBT-82 | PASS. Yes. 51 rows, all as written. [TEST] |
| 7 | Change the page of test 6 in UI Builder. Run `now-sdk transform`. | What comes back, and in which form | UIBT-83 | PASS. The first run changed rows through the Table API. A second run on 2026-11-28 used a real Save in UI Builder. `transform` brought both back with no loss (13.18.10). [TEST] |
| 8 | Install the source after the real Save again. Change a field on the instance and install once more. | Whether a second install changes rows | UIBT-132 | PARTIAL. The second install of an equal source changed nothing. An install overwrites a changed field and does not raise `sys_mod_count`. A change in a form did not run. [TEST] |
| 9 | Write an `Acl()` of type `ux_route` with `table` and `field`. Write data brokers with inline scripts and with `Now.include`. | The ACL name, and the script fields | UIBT-133 | PASS. The name is `<table>.<field>`. The scripts arrive with no change and run. [TEST] |
| 10 | Build a `Dashboard()` with four widgets. Run `transform` twice. | Component names and the round trip | UIBT-153 | PASS. Two names of the guide fail; the sys_ids work. `transform` drops editor keys. [TEST] |
| 11 | Build a `UiPage()`. Open it from a workspace toolbar item. | `engine`, `class="-polaris"`, a UI Page in a workspace | UIBT-154 | PARTIAL. All three settled for plain HTML. The React part did not run. [TEST] |

### 13.18.9 Facts for the choice of an output form

This section lists the facts from this chapter that matter for the choice between update set XML and Fluent source.

| Fact | Evidence |
|---|---|
| `Record()` accepts `sys_ux_*` tables. This includes `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_app_route`, `sys_ux_screen_type` and `sys_ux_client_script`. It also accepts `sys_uib_screen_test_values`. | [TEST] UIBT-80, UIBT-82 |
| A page written as `Record()` rows installs, runs and opens in UI Builder. | [TEST] UIBT-80 |
| `Record()` takes JSON fields as plain strings and does not check them. | [SDK] |
| The build turns a record constant in `data` into a sys_id. | [TEST] |
| The build gives each `Now.ID` name a stable sys_id in `keys.ts`. | [TEST] |
| A 32-hex `Now.ID` key becomes the sys_id of the row. So JSON can name another row. | [TEST] UIBT-80 |
| The install is an application install with a rollback record. | [TEST] |
| The install makes no update set. | [TEST] |
| The install does not run the business rules that fill `unique_name` and the data broker `api_name`. It leaves `required_translations` as written. | [TEST] UIBT-80 |
| The author can write `unique_name` and `api_name` in the source. The install keeps them. | [TEST] UIBT-80, UIBT-81, UIBT-82 |
| A Fluent project must be an application. It cannot be a set of changes inside another scope. | [SDK] |
| `now-sdk` wrote UI Builder records as `Record()` calls with template strings in one public project. | [GH] |
| `Workspace()` can make the shell records, and `Record()` rows can point to them. | [TEST] |
| The build writes an inline string as plain element text, with no CDATA section. It writes a field from `Now.include()` as a CDATA section. The instance holds the exact source text in both cases. | [TEST] UIBT-80 |
| `transform` brings a Table API change back into the source with no loss. A build of that source equals the instance rows field for field. | [TEST] UIBT-83 |
| `transform` brings a real UI Builder Save back the same way: in place for a known row, a `generated/other` file for a new row. | [TEST] UIBT-83 |
| UI Builder opens a page of the `x_` application read-only, until the author presses "Edit in original scope". | [TEST] UIBT-80, UIBT-83 |
| The build writes a removed record as a file with `action="DELETE"` in the folder `author_elective_update`. The next install deletes the row and writes a `sys_metadata_delete` row. Every later build writes the file again. | [TEST] UIBT-226 |
| The install applies dictionary defaults (`apply_defaults="true"`) and runs no business rule. | [TEST] UIBT-226 |
| The install drops a row with a duplicate stored `api_name` and reports success. The trace is only in `syslog`. | [TEST] UIBT-226 |
| One public project holds `Record()` calls for `sys_ux_macroponent`, `sys_uib_toolbox_component` and `sn_ui_builder_props_config`. | [GH] |

One row shows a mixed form. Our test file made the workspace with `Workspace()`. It then added a page property with `Record()` and `page: uibmWorkspace`. The build wrote the workspace sys_id into `sys_ux_page_property.page`. [TEST]

Tests UIBT-80 and UIBT-82 used `Record()` calls for `sys_ux_macroponent`, `sys_ux_screen` and `sys_ux_app_route` rows. All three kinds built, installed and worked. [TEST] Sections 13.18.4 to 13.18.6 show the form of that source.

### 13.18.10 Results of the tests UIBT-80 to UIBT-83

The four tests ran on 2026-11-27 on dev435256, with UI Builder 30.1.12 and `now-sdk` 4.14.3. The Fluent project is `tests/uibt/fluent-app`. Its scope is `x_906694_uibm_tf` and its name is "UIBM T80 Fluent". Two installs ran. Only `admin` opened the pages. [TEST] The real Save of test UIBT-83 ran on 2026-11-28.

| Test | What the source held | Result |
|---|---|---|
| UIBT-80 | One experience with one page, as 12 rows from `Record()` and `Acl()` | PASS |
| UIBT-81 | A transform data broker with `api_name` in the source, and its ACL | PASS |
| UIBT-82 | `Workspace()`, a list menu, one more page as `Record()` rows, and a `Record()` page property with `unique_name` | PASS |
| UIBT-83 | A change on the instance, then `now-sdk transform` | PASS (PARTIAL on 2026-11-27; the real Save ran on 2026-11-28) |

**Test UIBT-80.** The 12 rows are these: `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl`, `sys_security_acl_role`, 2 `sys_ux_page_property`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_client_script`, `sys_ux_screen` and `sys_uib_screen_test_values`. [TEST]

- All 12 rows are on the instance in the scope `x_906694_uibm_tf`, with `sys_mod_count` 0. [TEST]
- Every field of the built XML is the same on the instance, byte for byte. This includes the six JSON fields of the page and `unique_name` on the two page properties. [TEST]
- The instance filled only `sys_name`, and `sys_domain` and `sys_domain_path` on `sys_ux_screen` and `sys_ux_page_property`. [TEST]
- One field differs: `sys_security_acl_role.sys_user_role`. The install finds the role by name. [TEST]
- At runtime, the data resource call was a POST to `/api/now/uxf/databroker/exec` with HTTP 200. The console had no errors. [TEST]
- UI Builder shows the content tree Body > Heading 1, Button 1. It shows the data resource "Look Up Records 1", the client script and the client state parameter `clickCount`. The button shows both event handlers. [TEST]
- UI Builder wrote nothing when it opened the page. [TEST]
- UI Builder shows the banner "Different application scope. The page is in UIBM T80 Fluent." Save is disabled. The button "Edit in original scope" was not pressed in this test. Test UIBT-83 pressed it on 2026-11-28 (below). [TEST]

**Test UIBT-81.** The `api_name` from the source is on the instance as written. The data broker ran on the page of test UIBT-82 and returned its text. [TEST] The instance filled `batch_exclude` = `false` and `sys_name`. On the ACL it filled `local_or_existing` = `Existing`. [TEST]

**Test UIBT-82.** All 51 built rows are on the instance with `sys_mod_count` 0. [TEST] The `unique_name` of the `Record()` page property stays as written. The 7 page properties from `Workspace()` have an empty `unique_name`. [TEST] The instance filled `sys_ux_applicability.api_name`, `order` = 1000 on the 7 generated page properties, four fields on `sys_ux_list` and `keyboard_shortcuts` = `{}` on "Record Default". [TEST] Test UIBT-226 later explained these values. `order` and `keyboard_shortcuts` are dictionary defaults that the install applies. `sys_ux_applicability.api_name` is a calculated field: a read shows it, and the instance does not store it. [TEST] UI Builder lists 5 pages and opens the `Record()` page with no repair prompt. [TEST]

**Test UIBT-83.** The first run did not use a Save in UI Builder. UI Builder opens a page of the scope `x_906694_uibm_tf` read-only while the session is in Global. By the official document, a scope change in UI Builder changes the scope of the platform session. [DOC] Other tests were writing in Global in the same session, so we did not press "Edit in original scope" on 2026-11-27. [TEST] We made four changes with the Table API. Each call had `sysparm_transaction_scope` set to the application. Then we ran `now-sdk transform`. [TEST] The real Save followed on 2026-11-28. Its result is at the end of this section.

| Change on the instance | What `transform` wrote |
|---|---|
| A changed `Record()` page (`composition` and `layout`) | The same `Record()` call, edited in place. The `$id`, the constants and the comments stay. The JSON fields come back as template strings of many lines, with the instance text. |
| A new `sys_ux_client_script` row with no source | A new file `src/fluent/generated/other/sys-ux-client-script/sys_ux_client_script_<sys_id>.now.ts` with one `Record()` call |
| A changed row that `Workspace()` generated (`sys_ux_app_config.description`) | A `defaultRecordOverrides` entry in the `Workspace()` call, with 10 fields of the row |
| A changed script behind `Now.include` | The file `t80/count-click.client.js` was changed. The `Now.include(...)` call stays. |

The new file for the added row. The reference `macroponent` is a sys_id string, not a constant. The file has no `import '@servicenow/sdk/global'` line. [TEST]

```ts
import { Record } from '@servicenow/sdk/core'

Record({
    $id: Now.ID['287637376ce2a71ab71b042fa66891e3'],
    table: 'sys_ux_client_script',
    data: {
        macroponent: '7f8fb8a50e24c7289a1d01b1194d4860',
        name: 'UIBM T83 Added on instance',
        required_translations: '[]',
        script: `function handler({api, event, helpers, imports}) {
    // UIBT-83: this row has no Fluent source. Marks: \\d \${y} \`z\`
    console.log('t83');
}`,
        script_api_version: '2.0.0',
        sys_name: 'UIBM T83 Added on instance',
        target: 'macroponent',
        type: 'default',
    },
})
```

The script line shows the three escapes. A backslash comes back as `\\`. The characters `${` come back as `\${`. A backtick comes back with a backslash before it. [TEST]

The `defaultRecordOverrides` entry. The booleans are strings. The entry also holds `sys_scope` and `sys_update_name`. [TEST]

```ts
defaultRecordOverrides: {
    sys_ux_app_config_4bacdcc8e8c641e884976d1029f5ebc0: {
        name: 'UIBM T82 Workspace',
        landing_path: 'home',
        active: 'true',
        description: 'UIBM T83 changed this description on the instance',
        custom_icon: '',
        icon: '',
        disable_auto_reflow: 'false',
        encode_query_string: 'false',
        sys_scope: 'e3e4b699b55c1fd1c5cd258067a31fd9',
        sys_update_name: 'sys_ux_app_config_4bacdcc8e8c641e884976d1029f5ebc0',
    },
},
```

The way back works too. `now-sdk build` on the transformed source gave 52 files and no delete files. Every field of every built row equals the instance row, except the two role lookups. [TEST] So a page written as `Record()` rows keeps all its content through `transform` and a new build. This is proven for a change made through the Table API. [TEST] The source after the real Save was not built again.

One more fact matters for a comparison of rows. The Table API write ran the business rules. It built `required_translations` again. It also rewrote every JSON field of the `sys_ux_macroponent` row with sorted keys and an indent of four spaces. That includes `data` and `form_factors`, which the call did not send. [TEST] So `transform` brought back that pretty form, and the one-line JSON of the source was gone. [TEST]

**The real Save in UI Builder (2026-11-28).** A later run closed the open part of test UIBT-83. With it the test is PASS. [TEST] The steps were these.

1. We opened the page "UIBM T80 Home" in UI Builder as `admin`. The banner read "Different application scope. The page is in UIBM T80 Fluent." Save was disabled.
2. We pressed **Edit in original scope**. The banner changed to "You are editing in the UIBM T80 Fluent application scope." It has a Cancel button. The scope picker in the UI Builder header still showed "Global".
3. The label of Heading 1 is the formula `CONCAT("Clicks: ", clickCount)`. We changed the text to `T83 saved clicks:  ` and pressed Save. The text has two spaces at the end, a typing slip.
4. We ran `npx now-sdk transform -a pdi` with SDK 4.14.3. It answered "Transform completed successfully". Nothing was installed.

**The session scope.** Right after we left UI Builder, `GET /api/now/ui/concoursepicker/application` answered `current` = `global`. [PDI] So in this run "Edit in original scope" did not leave the platform session in the application scope. The Save still landed in the application scope. This is one observation. The official document says that a scope change in UI Builder changes the scope in the platform. [DOC] We do not know why the two differ. [UNSURE]

**What the Save wrote on the instance.** The Save made three `sys_update_xml` rows in the update set "Default" of the application scope. [TEST]

| Row | What changed |
|---|---|
| `sys_ux_macroponent` `299c27ef47b8487e3b730e852884427d` | The page. `sys_mod_count` went from 0 to 1. |
| `sys_ux_screen` `365ca6cd599de4e9ce700a287159b38c` | The screen. `sys_mod_count` went from 0 to 1. The Save wrote this row though only the heading changed. |
| `sys_uib_screen_test_values` `ef58a64a83b0d310d6401665eeaad323` | A NEW row. It points at the page by `macroponent`, not by `screen`. Its `macroponent_config` is `{}`. The installed test values row stays. |

**What `transform` brought back.** The diff has 58 lines. [TEST]

| File | Change |
|---|---|
| `fluent/t80/composition.json` (behind `Now.include`) | The heading text `"Clicks: "` became `"T83 saved clicks:  "`. The editor added two things to the heading node: `"preset": null` and `propertyValues.align`. |
| `fluent/t80.now.ts` | `bundles: '[]'` on the page macroponent `Record()`. `event_mappings: '[]'` on the screen `Record()`. |
| `fluent/generated/other/sys-uib-screen-test-values/sys_uib_screen_test_values_ef58a64a….now.ts` | A new file with one `Record()`. It holds `macroponent` as a sys_id string and `macroponent_config: '{}'`. |

The added property value on the heading node is this.

```json
"align": {"type": "JSON_LITERAL", "value": "start"}
```

The `Now.include` call, the constants, the comments and all other files stayed. [TEST] So a real Save comes back the same way as a Table API change. A known row is edited in place. A new row becomes a file in `generated/other`.

A first UI Builder Save on a generated page adds more than the author's change. [TEST]

- It adds `preset: null` to the touched node.
- It adds the default of a property that the generator left out. Here that was `align`.
- It sets `sys_ux_macroponent.bundles` to `[]` and `sys_ux_screen.event_mappings` to `[]` where they were empty.
- It makes a second `sys_uib_screen_test_values` row, keyed by `macroponent`.

The instance now differs from the installed source by this Save. The page `/x/906694/uibm-t80/home` shows "T83 saved clicks: 0". [TEST]

One point is still open, and one is answered.

- Why UI Builder shows "Roles: No roles found" although the `ux_route` ACL exists. ANSWERED [TEST] by test UIBT-112: UI Builder looks up `now.<path>.*` in every scope (chapter 15, section 15.4.11).
- A second install of the transformed source. ANSWERED [TEST] (test UIBT-132). The source after the real Save built to 53 rows with no delete file. The install completed and changed no row. `sys_mod_count`, `sys_updated_on` and `sys_updated_by` of all 53 `sys_metadata` rows stayed. The 7 `sys_update_xml` rows stayed. The page still shows "T83 saved clicks: 0". `keys.ts` gained one key, for the test values row that the Save made.

## 13.19 Open questions

| # | Question | State |
|---|---|---|
| 1 | Do the 4.14.3 type files differ from the 4.13.3 ones that we read? | Not read. One known difference: `DashboardWidget.name` is in the 4.14.3 document only. |
| 2 | What happens when `Workspace()` has no `tables`? | ANSWERED [TEST] (test UIBT-132, 13.4.1). The plugin fails, but the build prints success with the exit code 0. The package has no workspace. `tables: []` works. |
| 3 | Does a role name work in `Applicability.roles`? | Not tested. |
| 4 | Do the component names `filter` and `list-simple` work in `Dashboard()`? | PARTLY ANSWERED [TEST] (test UIBT-153, 13.7.3). `list-simple` does not work. The sys_id `2b1c080881e05dc63b917044290b233f` works. `filter` is not tested. [UNSURE] |
| 5 | Is the 33-character sys_id for `indicator-scorecard` a defect? | ANSWERED [TEST]: yes (test UIBT-153, 13.7.3). The instance cuts it to 32 characters and the widget fails. The right sys_id is `9d31ba4d773ce32ef350d4555b673f6e`. |
| 6 | Which `name` must a `ux_route` ACL have in an `x_` scope? | UI Builder writes `x.<vendor>.<path>.*`. An `Acl()` call with that `name` builds and installs (test UIBT-80). [TEST] ANSWERED [TEST]: it works for users who are not administrators (tests UIBT-106, UIBT-112 and OPS-1, 13.8.3). |
| 7 | Does the build ignore `table` and `field` on a `ux_route` ACL? | ANSWERED [TEST]: no (test UIBT-133, 13.8.3). With no `name`, the ACL name is `<table>.<field>`. |
| 8 | Must a `defaultRecordOverrides` entry hold every field? | Read from the code only. `transform` wrote 10 fields of the row into an entry (test UIBT-83). [TEST] ANSWERED [TEST]: yes (test UIBT-132, 13.4.11). A shorter entry builds with no warning, and every field that it leaves out becomes empty. |
| 9 | How does `transform` write records that UI Builder added to a Fluent workspace? | Answered (test UIBT-83). A new row becomes a `Record()` file in `src/fluent/generated/other/<table>/`. A changed `Record()` row is edited in place. A changed `Workspace()` row becomes a `defaultRecordOverrides` entry. [TEST] The first run made the change through the Table API. The real Save of 2026-11-28 gave the same forms (13.18.10). [TEST] |
| 10 | Does an empty `sys_ux_data_broker_transform.api_name` break a data broker at run time? | Not tested. A data broker with `api_name` set in the source runs (test UIBT-81). [TEST] |
| 11 | Does an empty `sys_ux_page_property.unique_name` break anything beyond the shell? | The shell opened. Nothing else is tested. |
| 12 | Which records are `d305c0a873601010a0a79329faf6a7cb` and `08c73d60537101100834ddeeff7b1287`? | Settled. The first is the `sys_ux_list_menu_config` row "Default". The second is the `sys_ux_page_registry` row "Platform Analytics". [PDI] |
| 13 | Does a Fluent workspace need a dashboard? | The shell opened without one, also in test UIBT-82. [TEST] The home page says "You don't have any dashboards yet". The guide calls it mandatory. ANSWERED [TEST]: no. Nothing breaks without one (test UIBT-50). With the six kinds of `par_dashboard*` row the home page shows the dashboard (test UIBT-55, by Table API). |
| 14 | Does a Fluent workspace with no route ACL open for a user who is not an administrator? | Answered for a Global experience with no route ACL (test UIBT-09). The two `ux_route` ACLs named `*` decide, so the user needs `canvas_user` or one of three App Engine Studio roles. [TEST] ANSWERED [TEST] for a Fluent workspace too: test UIBT-106 opened `/x/906694/uibm-t82` with `canvas_user`, and a user with no role got "Access Denied" (13.8.3). |
| 15 | Is `now-sdk deploy` a real command? | ANSWERED [TEST]: yes. It is an alias of `install` (test UIBT-132, 13.3). |
| 16 | What do `download`, `clean`, `pack` and `cicd` accept as flags? | `--help` was not run. |
| 17 | How does the platform record a later change by hand to an installed row? | Answered in part (test UIBT-83). A Table API change in the application scope made `sys_update_xml` rows in the update set "Default" of the application. [TEST] A real Save in UI Builder made three `sys_update_xml` rows in the same update set (test UIBT-83, 13.18.10). [TEST] A later install overwrites the changed field and keeps the `sys_update_xml` row (test UIBT-132, 13.3). [TEST] A change in a form is not tested. The test session could not use the link "To edit this record click here". [UNSURE] |
| 18 | What does `class="-polaris"` on `<html>` do? | PARTLY ANSWERED [TEST] (test UIBT-154, 13.12.6). Nothing that we could measure on a page of plain HTML. With `@servicenow/react-components` it is not tested. [UNSURE] |
| 19 | Does a `Record()` call for `sys_ux_macroponent`, with full JSON fields, install and render? | Answered: yes (tests UIBT-80 and UIBT-82). It also opens in UI Builder. [TEST] |
| 20 | What does the install do with `engine: 21` on a `sys_ux_lib_asset` row? | The dictionary on dev435256 has no field `sys_ux_lib_asset.engine`. ANSWERED [TEST]: the install drops the value with no error, and the rows work (test UIBT-154, 13.14.3). |
| 21 | Which macroponent is `e3c63f089db4729086517760a31f5558`? | dev435256 has no row with that sys_id. |
| 22 | Does the `table` and `field` form of a `ux_route` ACL still work in 4.14.3? | The guide, the official reference and one public project use it. The build code warns against it. ANSWERED [TEST]: yes, it works (test UIBT-133). The effect of the ACL on access is not tested. [UNSURE] |
| 23 | Does the source of section 13.18.4 build, install, render and open in UI Builder? | Answered with other content: yes (test UIBT-80). [TEST] The exact file of section 13.18.4 was not built. |
| 24 | Can a `Record()` call name a child row that `Workspace()` generated, such as the `sys_ux_app_config` row? | Answered: yes (test UIBT-82). The documents show no way to name the row. The sys_id string from `keys.ts` after a first build works. [TEST] |
| 25 | Does the build use a 32-character `Now.ID` key as the sys_id of the row? | Answered: yes (test UIBT-80). [TEST] The SDK guide forbids invented sys_ids, but the build does not check. |
| 26 | Must JSON in a `Record()` field have the line breaks and spaces that UI Builder writes? | Answered: no (tests UIBT-80 and UIBT-82). One-line JSON and JSON with line breaks both work. [TEST] |
| 27 | What does a responsive page hold in `layout.queries` after the author adds a component? | ANSWERED [TEST]: `layout.queries[].layout.items` stays `[]` after the author adds a component (test UIBS-03). The item goes to `layout.default.items` only. Test UIBT-80 shows that this form works in Fluent: an empty `items` list in the `queries` entry. [TEST] |
| 28 | Is a `Dashboard()` widget row the same after `transform` and a new build? | ANSWERED [TEST] (test UIBT-153, 13.7.3). A row that Fluent wrote is the same. A row with editor keys is not: `transform` drops them and the next install overwrites the row. The test used a Table API change, not the dashboard editor. |
| 29 | Does `now-cli deploy --force` delete the pages of a Fluent application in the same scope? | Read from the `@servicenow/cli` source of version 24.0.1. A test with 30.2.0 deleted a live page variant in a component scope. [TEST] The test did not use a Fluent application. |
| 30 | Which tool writes the `sys_aix_*` tables on an instance? | Not known. |
| 31 | Can `Record()` set `sys_ux_list.hide_context_actions` on a list that `UxListMenuConfig()` cannot reach? | ANSWERED [TEST]: yes (test UIBT-132, 13.5.3). The row installs with the value true and shows in the list menu. Its effect at run time is not tested. A later `transform` copies the row into `UxListMenuConfig()` and stops the build. |
| 32 | What does `transform` write after a real Save in UI Builder on a page from Fluent source? | ANSWERED [TEST] (test UIBT-83, 13.18.10). The change comes back in `composition.json` behind `Now.include`. `transform` also adds `bundles: '[]'` and `event_mappings: '[]'`, the node keys `preset` and `align`, and one `generated/other` file for a new `sys_uib_screen_test_values` row. After "Edit in original scope" and Save, the current application of the session was `global`. [PDI] |
| 33 | Why does UI Builder show "Roles: No roles found" although the `ux_route` ACL `x.906694.uibm-t80.*` with the role `canvas_user` exists? | ANSWERED [TEST] by test UIBT-112. UI Builder 30.1.12 looks up `now.<path>.*` in every scope, so it does not find `x.906694.uibm-t80.*`. The ACL works at run time (test UIBT-106). Chapter 15, section 15.4.11, has the tables. |
| 34 | Does a second install of the transformed source change any row? | The transformed source was built. The built rows equal the instance rows. ANSWERED [TEST]: no (test UIBT-132, 13.3). The source after the real Save was built and installed again. No row changed. A second install does overwrite a field that differs on the instance, and it does not raise `sys_mod_count`. |
| 35 | Does `Acl({ dataBroker })` accept a `Record()` of `sys_ux_data_broker_transform` in another SDK version? | In 4.14.3 the type check refuses it (test UIBT-81). [TEST] Other versions are not tested. |
| 36 | What does a change of an installed row on a classic form record? | Not tested (test UIBT-132). The form opens read-only outside the application scope. The test session could not use the link "To edit this record click here". [UNSURE] |
| 37 | What is the event detail shape of `@servicenow/react-components`: `e.detail` or `e.detail.payload`? | Not tested (test UIBT-154). The library was not in `node_modules`. [UNSURE] |
| 38 | Does the dashboard component name `filter` work? Is a pivot table widget the same after a round trip? | Not tested (test UIBT-153). [UNSURE] |
| 39 | What do the `ux_route` ACL `now.uibm-t133.*` and `sys_ux_list.hide_context_actions` do at run time? | Not tested. Only `admin` opened the pages (tests UIBT-132 and UIBT-133). [UNSURE] |
| 40 | What happens with `scopeId` `"global"`, with columns without `u_` on a Global table, and with `require` failures? | Not tested. The test batch could not use a Global application (test UIBT-132). [UNSURE] |
| 41 | Does the install apply dictionary defaults? | ANSWERED [TEST]: yes (test UIBT-226, 13.10.1). The SDK sentence describes the build output only. |
| 42 | What does the install do with a duplicate `api_name`? | ANSWERED [TEST] (test UIBT-226, 13.16.4): it drops the row and says "Installation completed". The error is only in `syslog`. |
| 43 | Which registry row takes the URL when two rows share one `path`? What do a 4-part path and a second registry for one app config do at run time? | Not tested. The install stores all of them (test UIBT-226). It needs a browser. [UNSURE] |
| 44 | Does a page find an audience or an include whose `api_name` is only computed? | Not tested (test UIBT-226). It needs a browser. [UNSURE] |
| 45 | Does a form or UI Builder treat an include with `sys_policy` = `read` from a `Record()` as read-only? | The install stores the value, and the next install still updates the row (test UIBT-226). [TEST] The form part needs a browser. [UNSURE] |
| 46 | Does a declarative action from Fluent work with no payload field rows and no mapping row? | Not tested on this path (test UIBT-226). It works on the commit path (test UIBT-114). [UNSURE] |
| 47 | What sets `sys_security_acl.decision_type` = `allow` after an install with no element: the install default or the script action? | Not split. The first read was one minute after the install (test UIBT-226). [UNSURE] |
| 48 | Does the install remove a `sys_declarative_action_group` row when the source drops it? | Not tested (test UIBT-226). The table does not extend `sys_metadata`. [UNSURE] |

## 13.20 Fluent SDK defects and traps seen in tests

This section lists the defects and traps of SDK 4.14.3 that our tests met. Rows 1 to 26 are from the tests UIBT-80 to UIBT-83, UIBT-132, UIBT-133, UIBT-153, UIBT-154 and UIBT-226 on dev435256. [TEST] Rows 27 to 30 come from the prompt tests, rows 31 to 38 from the tests OPS-1 and PV110-T13, and rows 39 and 40 from the tests AD2027 and PONDLIGHT. Rows 17 to 26 come from test UIBT-226. That test read rows back after five installs; no browser ran. A defect is a fault of the tool. A trap is a behaviour that works as built but leads an author into an error.

| # | What | How it shows | How to avoid it | Section |
|---|---|---|---|---|
| 1 | `Workspace()` with no `tables` builds a package with no workspace. | The build prints a plugin error, then `Build completed successfully`. The exit code is 0. The package has no `sys_ux_page_registry` row. | Always pass `tables`, at least `[]`. Search the build log for the word `ERROR`. Do not trust the exit code alone. | 13.4.1 |
| 2 | The build does not merge a partial `defaultRecordOverrides` entry. | No error and no warning. Every field that the entry leaves out is empty on the instance. In the test, `sys_ux_app_config.name` and `landing_path` became empty and `active` became false. | Write every field of the row into the entry. Take the full row from `now-sdk transform` or from the built XML. | 13.4.11 |
| 3 | `transform` writes the key `override_word_wrap_user_pref`, which the type does not know. | The next build fails with `error TS2561` and the exit code 1. It shows only when the value on the instance is true. | Rename the key to `overrideWordWrapUserPref` by hand after each `transform`. | 13.5.3 |
| 4 | `transform` copies a `Record()` row of `sys_ux_list` into `UxListMenuConfig()` and keeps the `Record()` call. | The copy has the key `role_names`, so the build fails with TS2561. The copy has no `hide_context_actions` and has two `hide*` flags that the source did not hold. | Remove the copy by hand after each `transform`. Keep a copy of the source file before the run. | 13.3, 13.5.3 |
| 5 | The SDK map value for the dashboard component `indicator-scorecard` has 33 characters. | The instance cuts the value to 32 characters. The widget shows "Unknown error occurred". `transform` writes the cut value into the source. | Write the sys_id `9d31ba4d773ce32ef350d4555b673f6e` in place of the name. | 13.7.3 |
| 6 | The dashboard component name `list-simple` of the guide is not in the SDK map. | The name goes into `par_dashboard_widget.component` as written. The widget shows "Unknown error occurred". | Write the sys_id `2b1c080881e05dc63b917044290b233f`. Use a sys_id for every name that is not in the map of section 13.7.3. | 13.7.3 |
| 7 | The install adds no default key to `par_dashboard_widget.component_props`, although the document says so. | The row holds only the keys of the source. | Write every key that the widget needs. | 13.7.3 |
| 8 | `transform` drops `component_props` keys that the dashboard editor writes. | The `Dashboard()` call does not change at `transform`. The next install writes the smaller object, and the editor keys are gone. | Do not mix dashboard editing on the instance with a Fluent source of the same dashboard. Check each widget after an install. | 13.7.3 |
| 9 | The build warning for a `ux_route` ACL says that `table` and `field` "will be ignored". | The build does not ignore them. With no `name`, the ACL name is `<table>.<field>`. | Write `name` in the call, so that the source shows the real ACL name. | 13.8.3 |
| 10 | The install drops `engine: 21` of a `sys_ux_lib_asset` row. | No error. The table has no field `engine`. The row works. | Nothing to do. Do not expect the field on the instance. | 13.14.3 |
| 11 | A second install overwrites a field that someone changed on the instance. | No warning. `sys_mod_count` and `sys_updated_on` of the row do not change. The `sys_update_xml` row of the earlier change stays. | Run `transform` before each install when others work on the instance. Compare the built XML with the instance, not the time stamps. | 13.3 |
| 12 | The install runs no business rule. | `sys_ux_page_property.unique_name`, `sys_ux_page_property.required_translations` and `sys_ux_data_broker_transform.api_name` stay empty unless the source sets them. The first later write through the platform fills them. Test UIBT-226 saw the same for nine more rules or rule groups: no path check, no ACL rename, no `parent_app`, no helper rows of an action. | Set these fields in the source. Do the checks of the rules yourself. | 13.16.4, 13.18.10 |
| 13 | `transform` edits and formats files that have no change on the instance. | The source control difference is large after each run. | Commit before a `transform`. Read the difference before the next build. | 13.3 |
| 14 | `Acl({ dataBroker })` refuses a `Record()` of `sys_ux_data_broker_transform` at the type check. | A build error (test UIBT-81). | Pass the sys_id string of the data broker. | 13.8.4 |
| 15 | `class="-polaris"` on `<html>` has no effect that we could measure on plain HTML. | Two pages, with and without the class, look the same. | Keep the class as the guide says. Do not rely on it for styles. | 13.12.6 |
| 16 | A form of an installed row is read-only outside the application scope. | The form says "This record is in the ... application, but Global is the current application". The dashboard editor says the same. | Change the current application first, or change the Fluent source and install. | 13.16.5 |
| 17 | The install drops a row whose stored `api_name` exists, on `sys_ux_data_broker*` and on `sys_ux_client_script_include`. | The install log says "Installation completed". All other rows are written. The only trace is a `syslog` row, level error, source `com.glide.ui.ServletErrorListener`: "Duplicate entry ... for key 'api_name'" (include: `api_name_2`). | Check that each `api_name` is free on the target. Read `syslog` for "Duplicate entry" after each install. Count the rows of the scope. | 13.16.4 |
| 18 | `api_name` of an audience and of a client script include is shown, not stored. Corrected after prompt v1.3 test T10 (2026-11-30): this is so only when the source does not write `api_name`. An audience `api_name` written in the source was stored exactly as written (`x_906694_uibm_w10.UIBM W10 Agents`), as in prompt v1.2 test T10. [TEST] | A read shows `<scope>.<name>`. The query `api_name=<value>` finds no row. Two includes can show one `api_name`. | Write `api_name` in `data` on every include. Query by sys_id or `name`. A written `api_name` on an audience is stored too. | 13.16.4 |
| 19 | The type check of `Record()` makes `landing_path` mandatory on `sys_ux_app_config` and `schema_version` on `sys_ux_macroponent`. | Build error TS2741, "Missing mandatory sys_ux_app_config field: landing_path". | Write both fields. | 13.10.3 |
| 20 | The type check refuses `decision_type: ''` on `sys_security_acl`. | Build error TS2322. Only `allow` and `deny` pass. Forced with `// @ts-expect-error`, the build writes `<decision_type/>` and the row reads `allow` one minute later. | Write `allow` or `deny`. | 13.8 |
| 21 | The type check refuses `NaN` as text in a number field. | Build error TS2322 for `order: 'NaN'`. When forced, the file holds `<order>NaN</order>` and the field is stored empty, with no message. | Write a number. | 13.10.3 |
| 22 | Each install logs "Unknown field sys_update_name in table sys_declarative_action_group". | A warning in `syslog` on every install. The build writes `sys_update_name` into every file, and this table has no such field. The row is stored. | Nothing to do. Do not read the line as a failed row. | 13.10.2 |
| 23 | `specificity` is not computed. | Empty on `sys_declarative_action_assignment`, `sys_ux_form_action` and `sys_ux_form_action_layout` after the install. The install makes no `sys_ux_form_action` row, no layout item, no link row and no payload row. `use_layout_items_only` stays as written. | Write `specificity` on all three rows. Write every helper row. | Chapter 10, 10.13 |
| 24 | A removed `Record()` call deletes the row on the instance. | The build writes a `DELETE` file into `dist/app/author_elective_update/`. The next install deletes the row and writes `sys_metadata_delete`. Every later build writes the file again. | Read that folder before each install. | 13.2.6 |
| 25 | `sys_policy` in a `Record()` is stored as written. | The row has `sys_policy` = `read`. The next install still updates it. The effect on a form is not tested. [UNSURE] | Do not write `sys_policy`. | Chapter 16, 16.8.3 |
| 26 | A placeholder left in an object, as a shorthand property, stops the build. | Build error TS304 "Only property assignments are allowed". | Write `key: value` for every field. | 13.10.1 |

The construct tests of prompt v1.0 (2026-11-29, dev435256, SDK 4.14.3) add four rows. [TEST] The detail is in `tests/prompt-v1/T10/C/result.md` and `tests/prompt-v1/T8/C/result.md`.

| # | What | How it shows | How to avoid it | Section |
|---|---|---|---|---|
| 27 | The install drops a `Record()` of `sys_user_role` whose `name` exists on the target. | "Installation completed". No "Duplicate entry" in `syslog`, and no other log line at all (test T10/C). Row 17 does leave a `syslog` line; this case does not. Only a read-back shows the missing row. | Query `sys_user_role` by `name` before the install. Read the rows back after it. Do not rely on `syslog`. | 13.8.3 |
| 28 | `Acl({ roles: [name] })` binds the role by name when the built sys_id is missing on the target. | The ACL role row names the existing role of that name, which can belong to another application (test T10/C). | Use a role name that is free, or name an existing role on purpose. | 13.8.3 |
| 29 | The type check makes `client_action` mandatory on `sys_declarative_action_assignment`. | Build error TS2741 "Missing mandatory sys_declarative_action_assignment field: client_action" (test T8/C). | Write `client_action: ''` for an action that does not use it. The built XML then holds `<client_action/>`, and the row reads back empty. | Chapter 10, 10.17 |
| 30 | A `data` value may not be an expression. | `unique_name: 'x_906694_uibm_p8.' + REGISTRY + '.root.global.actionConfigId'` gives TS303 "Failed to parse property" (test T8/C). A bare constant, such as `page: REGISTRY`, is accepted. | Write each value as one literal, or as a bare constant. | 13.10.1 |

Row 30 breaks the two-build method for a value that needs a sys_id from `keys.ts`. If the first build has any error, it writes no `keys.ts`. So leave the dependent `Record()` out of the first build, and its import too, or the unused import stops the build with TS6133. Then fill the literal and build again (test T8/C).

[TEST] For the registry sys_id, one build is enough. In prompt v1.9 test T8/C (2026-11-30, SDK 4.14.3), the `Workspace()` `$id` was a 32-hex `Now.ID['<32 hex>']`. The build and the install used it as the sys_id of the `sys_ux_page_registry` row (`2e36786dfc55baadf73129d4a0f00847`). A `Record()` page property `actionConfigId` named that id as `page` in the same build, and the action showed only in that workspace at run time. So the two builds and the `keys.ts` literal of the two-build method are not needed for this value (`tests/prompt-v1.9/results-T7-T8.md`). The two-build method is still the tested way for a generated child row such as `sys_ux_app_config` (section 13.18.6).

The game app of test OPS-1 and the small game of test PV110-T13 (2026-12-24, dev435256, SDK 4.14.3) add eight rows. [TEST]

| # | What | How it shows | How to avoid it | Section |
|---|---|---|---|---|
| 31 | `ChoiceColumn()` with no `dropdown` leaves `sys_dictionary.choice` empty. | No error. Lists, forms, charts and cards show the value (`live_queue`), not the label. | Write `dropdown: 'dropdown_with_none'`, or `'dropdown_without_none'` with a `default`. Read back `sys_dictionary.choice`: 1 or 3. | 13.10.5 |
| 32 | The build drops `Record()` rows of `sys_attachment` and `sys_attachment_doc`. | No error. The rows are not in `dist/app/update/`. | Ship the parent row and its attachments as one XML file in the metadata folder. | 13.10.5 |
| 33 | Two or more `sys_ux_form_action` rows with an empty `ui_action` stop the build. | A duplicate error that names one row several times. | Write these rows as XML files in the metadata folder. | 13.9.2 |
| 34 | XML files outside the metadata folder are left out. | No message. The files are not in the package. | Put them in `<metadataDir>/update/`, write the key `metadataDir`, and check `dist/app/update/`. | 13.10.5 |
| 35 | A `Role` object in a text field of `Record()` becomes `[object Object]`. | No error at build or install. Seen on `sys_app_module.roles`. | Write a list of role names. | 13.10.1 |
| 36 | The package does not carry the cross scope rights that the platform made at run time. | `sys_scope_privilege` rows of the app that no source names. | Add one `CrossScopePrivilege()` call for each row after the first full run, with the sys_id of that row as `$id`. With another `$id` the row of the platform blocks it (test AD2027). | 13.10.5 |
| 37 | `now-sdk query` with no `-q` is refused. | The CLI says that the option is required (test PV110-T13). | Always write `-q`. | 13.3 |
| 38 | The first load of a page just after an install can stay white for more than 10 seconds. | Seen on a record page (test OPS-1) and on a plain page, there also in the editor (test PV110-T1). Later loads were normal. The cause is not known. | Wait and load again before you look for a fault. | Chapter 16, 16.14.2 |
| 39 | A later install does not change the rows of an own data table that `Record()` wrote. | No error from the CLI. `sys_upgrade_history_log` has `disposition` 9 for the row. | Write later changes with a script after the install (test AD2027). | 13.10.5 |
| 40 | A `'use strict'` line in a client script include with `{ imports }` or a default value in its brackets passes the build. | The page opens, but the script that needs the include does not run. No console error names it. | Leave the line out (test PONDLIGHT). | Chapter 6, 6.7.3 |

The traps 3, 4, 5 and 13 share one cause: the output of `transform` is not always a source that builds or that equals the input. So treat every `transform` as a change to review. [TEST]
