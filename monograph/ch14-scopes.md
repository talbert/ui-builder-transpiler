# Chapter 14. Scopes: Global, a named application in global scope, and an x_ application scope

## 14.1 What this chapter covers

An application scope is a name space plus a set of access rules for records and scripts. Every UI Builder record belongs to one application scope. This chapter describes three cases.

| Case | Short name | What it is |
|---|---|---|
| A | True Global | The one `sys_scope` row with `sys_scope.sys_id` = `global`. |
| B | Named application in global scope | A `sys_app` row with its own 32-hex `sys_id` and `sys_app.scope` = `global`. |
| C | Scoped application | A `sys_app` or `sys_store_app` row with a scope string such as `x_906694_tt10` or `sn_sow`. |

The chapter uses "scope string" for the text in `sys_scope.scope`. It uses "scope id" for the `sys_id` of the `sys_scope` row. The two differ in case B, and most of this chapter follows from that difference.

A UX row in this chapter is a row in a `sys_ux_*`, `sys_uib_*` or `sys_declarative_*` table.

The evidence comes from four places.

- Read-only pulls from the instance dev435256 on 2026-11-26. [PDI]
- Two write tests on the same instance. One test used UI Builder. One test used the Fluent SDK (Software Development Kit) 4.14.3. [TEST]
- The UIBT write tests of 2026-11-27 on the same instance, with UI Builder 30.1.12. This chapter names each one by its test id, for example "test UIBT-03". [TEST]
- Update sets from ServiceNow Share and application repositories on GitHub and GitLab. [SHARE] [GH]
- The source code of the component command line packages on npm. [NPM]
- Videos and the official documentation. [VID] [DOC]

Some facts come from the owner's notes on a global named application that he built earlier. This chapter calls it `acme-claims-fluent`, a made-up name. It owns one table, here called `u_acme_claim`. The owner built it with an older SDK on other instances. This chapter marks those facts as "owner's notes". Our tests did not repeat them unless the text says so.

## 14.2 The record model behind a scope

### 14.2.1 Tables

| Table | Label | Parent table | What it holds |
|---|---|---|---|
| `sys_package` | Package | none | Anything that can deliver records. [PDI] |
| `sys_plugins` | Sys Plugins | `sys_package` | Platform plugins. [PDI] |
| `sys_scope` | Application | `sys_package` | Application scopes. The Global row lives here. [PDI] |
| `sys_app` | Custom Application | `sys_scope` | Applications made on the instance or installed from source. [PDI] |
| `sys_store_app` | Store Application | `sys_scope` | Applications installed from the ServiceNow Store. [PDI] |
| `sys_metadata` | Application File | none | The parent of every tracked configuration record. [PDI] |
| `sys_scope_privilege` | Cross scope privilege | `sys_metadata` | One declared cross-scope access. [PDI] |

The Table API returns 403 ("Failed API level ACL Validation") for `sys_package` and `sys_store_app`. [PDI] The notes read both through dot-walks and through `sys_scope`. [PDI] So `now-sdk query sys_store_app` cannot read the version of UI Builder. Read `sys_scope` with `scope=sn_ui_builder` and the field `version` instead. Every run of the prompt v1.0 tests read 30.1.12 that way (`tests/prompt-v1/T12/A-named/result.md`). [TEST]

### 14.2.2 Scope fields on every UX row

An application file is a row in a table that extends `sys_metadata`. Each application file has these fields.

| Field | Type | What it holds | Example |
|---|---|---|---|
| `sys_metadata.sys_scope` | reference to `sys_scope` | The application scope of the row. Label "Application". | `global` or `8d3077db83e41310d6401665eeaad336` [PDI] |
| `sys_metadata.sys_package` | reference to `sys_package` | The package that delivered or owns the row. Label "Package". | a `sys_plugins` row, an application row, or `global` [PDI] |
| `sys_metadata.sys_policy` | string | The protection policy. Choices `read` ("Read-only") and `protected` ("Protected"). | empty on most rows [PDI] |
| `sys_metadata.sys_update_name` | string | The update name, `<table>_<sys_id>`. | `sys_ux_macroponent_8942f0b183f01310d6401665eeaad34d` [PDI] [TEST] |
| `sys_metadata.sys_name` | string | The plain display name. | `Home default` [TEST] |
| `sys_metadata.sys_class_name` | string | The table of the row. | `sys_ux_screen` [TEST] |

`sys_metadata.sys_scope` and `sys_metadata.sys_package` are two separate pointers. [PDI] They can point at the same row or at different rows. Section 14.3 shows each combination.

`sys_metadata.sys_scope` has this default value on the instance: [PDI]

```
javascript:(((typeof parent == 'object') && parent != null && parent.getTableName() == 'sys_app') ? parent.sys_id : gs.getCurrentApplicationId())
```

A new application file takes the current application of the session. [PDI] The one exception is a row made from a `sys_app` parent form. [PDI]

`sys_update_name` never holds a scope string. [PDI] [TEST] `sys_name` never holds a scope string. [PDI] For child tables, the update name uses the class table, for example `sys_ux_data_broker_transform_<sys_id>`. [PDI]

### 14.2.3 Which UX tables are application files

All 25 main UX tables extend `sys_metadata`, directly or through `sys_ux_data_broker`. [PDI] Each of them has `update_synch=true` in its collection attributes. [PDI] `update_synch=true` is the dictionary attribute that makes update sets capture a table.

Of the 157 `sys_ux_*`, `sys_uib_*` and `sys_declarative_*` tables, 145 have `update_synch=true`. [PDI] The other 12 do not. [PDI] Chapter 16 uses the same count. Thirteen tables have no parent table and are data tables, not application files. [PDI] Twelve of the thirteen have no `update_synch=true`: [PDI]

`sys_ux_banner_announcement_config`, `sys_ux_layout_bounds`, `sys_ux_sitemap_definition`, `sys_ux_my_list`, `sys_ux_search_result_component`, `sys_ux_banner_announcement`, `sys_ux_m2m_banner_announcement`, `sys_ux_asset_cache_buster`, `sys_ux_metrics_app`, `sys_ux_seo_sitemap_config`, `sys_ux_embeddable_log`, `sys_ux_user_override`.

The thirteenth is `sys_declarative_action_group`. It has `update_synch=true` but no `sys_metadata` parent. [PDI] Its dictionary has no `sys_scope`, `sys_package`, `sys_policy` or `sys_update_name` field. [PDI] Its only fields are `group`, `order`, `active` and the standard `sys_id`, `sys_created_*`, `sys_updated_*` and `sys_mod_count` fields. [PDI] So a row of that table carries no application scope of its own. [PDI]

`audit=false` on all 157 tables. [PDI]

### 14.2.4 The three pointer patterns

![Where sys_scope and sys_package point in each case](../diagrams/ch14-scope-pointers.svg)

| Pattern | `sys_metadata.sys_scope` | `sys_metadata.sys_package` | Where seen |
|---|---|---|---|
| Global row, made by hand | `global` | `global` (the Global row itself) | UI Builder test in Global [TEST]; 20 `sys_ux_lib_asset` rows [PDI] |
| Global row, shipped by a plugin | `global` | a `sys_plugins` row | Thousands of rows, for example package "UX Framework" [PDI] |
| Global row, shipped by a store application | `global` | a `sys_store_app` row | One row: `sys_ux_client_script_include` `mergePARFilters` [PDI] |
| Named application in global scope | the application's 32-hex id | the same application row | Fluent test [TEST]; CodeNow [SHARE] |
| Named application in global scope, repository export | the application's 32-hex id | `global` | All 31 records of `ui-builder-custome-app` [GH] |
| Scoped application | the application's 32-hex id | the same application row | UI Builder test, Fluent test [TEST]; all store rows [PDI] |

No UX row on the instance has an empty `sys_package`. [PDI] For every scoped UX row, `sys_scope.scope` equals `sys_package.source`. [PDI]

The diagram shows the four main patterns. It leaves out the single store application row and the repository pattern. The repository pattern comes from one GitLab repository only. [GH] There, `sys_scope` names the application and `sys_package` names Global. Section 14.3.3 describes that application. No row on the instance shows this pattern. [PDI]

## 14.3 The three cases defined

### 14.3.1 The application rows side by side

The Fluent test left one row of each kind on the instance. [TEST]

| Field | Case A: Global | Case B: named app in global scope | Case C: scoped app |
|---|---|---|---|
| `sys_scope.sys_id` | `global` | `e50fc91ae89342c9bb1e4b6cf36f6751` | `6388e0404f5e45199962da3ba184869c` |
| `sys_scope.sys_class_name` | `sys_scope` | `sys_app` | `sys_app` |
| `sys_package.name` | Global | UIBM Scope Test B GlobalApp | UIBM Scope Test A |
| `sys_scope.scope` | `global` | `global` | `x_906694_uibm_a` |
| `sys_package.source` | `global` | `global` | `x_906694_uibm_a` |
| `sys_package.version` | empty | `0.0.1` | `0.0.1` |
| `sys_scope.js_level` | `traditional` | `es_latest` | `es_latest` |
| `sys_scope.runtime_access_tracking` | empty | `permissive` | `permissive` |
| `sys_scope.application_runtime_policy` | `none` | `none` | `none` |
| `sys_scope.private` | `false` | `false` | `false` |
| `sys_scope.restrict_table_access` | `false` | `false` | `false` |
| `sys_scope.scoped_administration` | `false` | `false` | `false` |
| `sys_scope.can_edit_in_studio` | `false` | `true` | `true` |
| `sys_package.trackable` | `false` | `true` | `true` |
| `sys_package.licensable` | `false` | `true` | `true` |
| `sys_package.enforce_license` | `none` | `log` | `log` |
| `sys_package.package_resolver_version` | `1.0.0` | `2.0.0` | `1.0.0` |
| `sys_package.package_json` | empty | `/global/uibm-scope-b/0.0.1/package.json` | `x_906694_uibm_a/uibm-scope-a/0.0.1/package.json` |

All values in this table are from the Fluent test. [TEST]

The first column names the table whose dictionary defines the field. [PDI] `sys_package` defines `name`, `source`, `version`, `trackable`, `licensable`, `enforce_license`, `package_resolver_version` and `package_json`. [PDI] `sys_scope` defines `scope`, `js_level`, `private`, `restrict_table_access`, `scoped_administration`, `runtime_access_tracking`, `application_runtime_policy` and `can_edit_in_studio`. [PDI] A `sys_app` row inherits all of them, so this chapter also writes `sys_app.scope` and `sys_app.source` for an application row.

`sys_scope.scope` is a string field with a maximum length of 18. [PDI]

After the test, the query `scope=global` on `sys_scope` returns two rows. [TEST] [PDI] One row is Global. The other row is the named application.

The help text on the instance explains four of these fields. [PDI]

| Field | Help text on the instance |
|---|---|
| `sys_scope.private` | "Private apps cannot be configured when installed" |
| `sys_scope.restrict_table_access` | "Restrict design time access to tables outside application scope" |
| `sys_scope.scoped_administration` | "When checked, System Administrators will be prevented from accessing the application" |
| `sys_scope.runtime_access_tracking` | Choices `permissive` ("Tracking") and `enforcing` ("Enforcing"). Tracking logs access requests and lets scripts run. Enforcing needs an administrator to approve first. |

### 14.3.2 Case A: true Global

Global is one `sys_scope` row. Its `sys_id` is the literal text `global`. [PDI] It is not a `sys_app` row and not a `sys_store_app` row. [PDI]

A Global UX row has `sys_metadata.sys_scope` = `global`. [PDI] [TEST] Its package tells you how it arrived.

- A plugin shipped it: `sys_package` points at a `sys_plugins` row. [PDI]
- A person made it on the instance: `sys_package` = `global`. [TEST]

Global holds the framework base that every other scope uses. [PDI] Examples are the macroponents `Page Template` and `Component Template`. A macroponent is the record that stores one page, one app shell or one component as JSON. Global also holds the themes `Default` and `Sand`, the core styles and the generic record data brokers. [PDI] A data broker is the record that defines one data resource.

Global still holds whole experiences. An experience is one web application with its own URL path. The instance has 24 `sys_ux_page_registry` rows in Global. [PDI] All 24 are administration consoles shipped by plugins. [PDI] None is a workspace. [PDI]

UI Builder lets a developer create an experience directly in Global. [TEST] The builder showed no warning in our test. [TEST]

### 14.3.3 Case B: a named application in global scope

Case B is an application record that has its own `sys_id` but uses the global name space. `sys_app.scope` holds the text `global`. [TEST] `sys_app.sys_id` holds a 32-hex id. [TEST]

Every row of the application has `sys_scope` = `sys_package` = the application's own id. [TEST] No row has `sys_scope` = `global`. [TEST] The test checked all 35 application files of the test application by script. [TEST]

A query shows the difference. `sys_ux_page_registry` with `sys_scope=global` does not return the case B registry. [TEST] The same table with `sys_scope.scope=global` does return it. [TEST]

So case B splits into two rules.

- Anything that reads the scope string sees `global`. Examples are `api_name` prefixes and the URL prefix. [TEST]
- Anything that reads the scope id sees the application. Examples are `sys_scope`, `sys_package` and the application picker. [TEST]

Test UIBT-03 built a case B experience with no Fluent source. It wrote 4 rows through the Table API into the application "UIBM Scope Test B GlobalApp". Each call had the URL parameter `sysparm_transaction_scope=e50fc91ae89342c9bb1e4b6cf36f6751`. [TEST]

- All 4 rows got `sys_scope` = `sys_package` = `e50fc91ae89342c9bb1e4b6cf36f6751`. Every sent field came back equal. [TEST]
- The current application of the session stayed Global. [TEST]
- The URL prefix is `/now/`. The URL `/now/uibm-t03` loads the shell. [TEST]
- UI Builder shows the experience with the URL path `/now/uibm-t03/` and the Application scope "UIBM Scope Test B GlobalApp". [TEST]
- UI Builder wrote nothing when it opened the experience. [TEST]

So both rules hold for rows from the Table API too. Section 14.3.5 covers the parameter.

Four real examples of case B exist in our sources.

| Example | Source | Facts |
|---|---|---|
| UIBM Scope Test B GlobalApp | Fluent test | `sys_app.scope` = `global`, `sys_app.source` = `global`, id `e50fc91ae89342c9bb1e4b6cf36f6751`. [TEST] |
| CodeNow | ServiceNow Share | `sys_app.scope` = `global`, id `290619ac8348d21065c89470ceaad30b`. An experience with path `codenow` on the shell `UXR Base Experience Shell`. Every record holds the application id in `sys_scope` and in `sys_package`. [SHARE] |
| Basic Configuration Polaris | ServiceNow Share | `sys_app.scope` = `global`, `sys_app.source` = `e2791da1873f95107030ca280cbb356d`, its own id. [SHARE] |
| ui-builder-custome-app | GitLab repository `servicenow-custome-workspace` | `sys_app.scope` = `global`, `sys_app.source` = `37c78883c3e97610ac23973ed4013139`, its own id. `sys_app.js_level` = `helsinki_es5`. An experience with path `demo` on the shell `Workspace App Shell`. [GH] |

The sources disagree on `sys_app.source`. The Fluent application has `source` = `global`. [TEST] The Share application and the GitLab application have `source` = their own `sys_id`. [SHARE] [GH] The cause is not proven. The SDK built the first application. The notes do not say how the authors made the other two. [UNSURE]

The GitLab application is the only case B example that a developer built by hand in UI Builder. [GH] It gives four facts that the other examples do not give.

- It ships a route ACL. Section 14.5.2 gives the name. [GH]
- Every one of its 31 records has `sys_scope` = the application id and `sys_package` = `global`. [GH]
- Every record file has a `sys_claim` sibling element. Its `previous_claim_scope` value is the application id. [GH] Chapter 16 covers `sys_claim`.
- Its four page properties have a filled `unique_name`. Section 14.6.3 gives the values. [GH]

The dates in the files need care. The experience records have `sys_created_on` = 2025-12-02. The `sys_app` row has `sys_created_on` = 2025-12-05. [GH] So the records are three days older than the application row. The author may have built the experience in Global and moved the records into the application later. The files do not say so. [UNSURE] That reading would explain `sys_package` = `global`. [UNSURE]

Before our test, the instance had no case B row at all. [PDI] Out-of-box content does not use case B on this instance. [PDI] The nearest out-of-box row is `mergePARFilters`: scope Global, package a store application. [PDI]

#### How to build case B with the Fluent SDK

The file `now.config.json` sets the scope of a Fluent project. The schema requires two keys: `scope` and `scopeId`. [SDK]

| Key | Rule | Evidence |
|---|---|---|
| `scope` | Pattern `^((x|sn)_[a-z0-9_]+|global)$`, 4 to 18 characters. | [SDK] |
| `scopeId` | Pattern `^([0-9a-f]{32}|global$)` in the docs. The bundled schema allows upper-case letters too. | [SDK] |
| `packageResolverVersion` | `"1.0.0"` or `"2.0.0"`. The schema says: "Must be 2.0.0+ for Global apps". | [SDK] |

For case B, set `scope` to `"global"` and `scopeId` to a 32-hex id. [TEST] The command `now-sdk init --scopeName global` writes a generated 32-hex `scopeId` by itself. [TEST] The build then sets `sys_app.package_resolver_version` to `2.0.0` by itself. [TEST]

```json
{
  "scope": "global",
  "scopeId": "e50fc91ae89342c9bb1e4b6cf36f6751"
}
```

Never set `scopeId` to the literal `"global"`. The schema accepts that value. [SDK] The owner's notes report what happens next. The SDK treats the whole Global scope as the application. The install fails with `java.lang.IllegalStateException: RollbackContext is in invalid state`. A run with `--reinstall` answers "Metadata still exists for this global application. Delete or move them to delete 'Global'". The broken rollback context then blocks later installs until someone clears it. (Owner's notes, SDK 4.7.1, other instances; not repeated on dev435256.)

With a 32-hex `scopeId`, the install worked on the first try in our test. [TEST]

#### Table and column names in case B

Case B uses the global naming rules for tables.

- The SDK checks `Table()` names. In Global the message is: "Global table 'name' property should start with custom prefix 'u_'". [SDK]
- The SDK raises that Global message when the table name lacks `u_` and a schema column also lacks `u_`. [SDK]
- In an `x_` scope the message is: "'name' property should start with scope prefix '<scope>_'". [SDK]
- `sn_` scopes are exempt from the prefix check. [SDK]
- `DatabaseView()` names "must start with the custom prefix 'u_' in the global scope". [SDK]

The owner's notes add one silent failure. A custom column on a global table must start with `u_`. The install skips a column without the `u_` prefix and reports no error. The table then holds only its base `sys_` fields. The table `u_acme_claim` follows this rule: every column starts with `u_`, for example `u_active` and `u_number`. (Owner's notes; not repeated on dev435256.)

The same notes report a script limit. Server modules that the SDK wraps with `require('/global/...')` did not compile on one older instance. The error was `"require" is not defined`. The owner replaced them with inline scripts. (Owner's notes, another instance and release.)

Our test application had no tables, so our test did not check these three points. [TEST]

### 14.3.4 Case C: a scoped application

Case C is an application with its own scope string. A customer scope has the form `x_<vendor>_<app>`. The vendor part is the company code of the instance. The system property `glide.appcreator.company.code` holds it. [TEST] On dev435256 the value is `906694`. [TEST]

ServiceNow scopes usually start with `sn_`. Not all do. The instance has 766 `sys_store_app` rows. [PDI] 736 of them have a scope string that starts with `sn_`. [PDI] The other 30 include `now_list`, `polaris_app_shell`, `app_shell_portal` and `confirm_message`. [PDI] Some have hyphens, for example `now-sla-timer` and `sn-help-panel`. [PDI]

`sys_scope.scope` is at most 18 characters on the instance. [PDI] 218 scope strings are exactly 18 characters long. [PDI] Many of them are shortened names, such as `sn_uibtk_props_pan` and `sn_rec_list_menu_c`. [PDI] The SDK schema says the same: "Truncated by instance after 18 characters". [SDK]

The prompt v1.7 rerun (2026-11-30) installed a Fluent app under the 18-character scope `x_906694_uibm_m1_2`. The project was first built for the taken scope `x_906694_uibm_m1`; the scope and app name were then changed in `now.config.json`, with the same `scopeId`. The install was clean, the page ran, and the old app on the taken scope was not touched (`tests/prompt-v1.7/T1/C-taken/result.md`). [TEST] So the `_2` form of a taken scope works, and a scope string of exactly 18 characters installs.

Many store applications hold one component package each. [PDI] Their `sys_scope.name` is a package name such as `@servicenow/now-uxf-page`. [PDI] These rows often have `private=true` and `can_edit_in_studio=false`. [PDI]

Almost all out-of-box UX content is case C. [PDI] For example, `sys_ux_macroponent` has 192 Global rows and 3,540 scoped rows. [PDI]

At the first pull, no UX row in the 25 main tables was in an `x_` scope. [PDI] Our tests then added `x_` rows in two applications: `x_906694_tt10` and `x_906694_uibm_a`. [TEST] One of those rows is the page property that section 14.11 describes. [TEST]

One GitHub repository gives a full case C workspace that a developer built by hand. [GH] It is the Cafeteria Management application.

| Field | Value |
|---|---|
| `sys_app.sys_id` | `6b1ca64953e156109dac70c0a0490e71` |
| `sys_app.scope` | `x_1183263_servic_0` |
| `sys_app.ide_created` | `AES` |
| `sys_app.js_level` | `es_latest` |
| `sys_scope` on every record | the application id |
| `sys_package` on every record | the application id, with `source="x_1183263_servic_0"` |
| Tables | `x_1183263_servic_0_order`, `x_1183263_servic_0_dishes`, `x_1183263_servic_0_cooks`, `x_1183263_servic_0_cooking_duty` |
| Roles | `x_1183263_servic_0.admin`, `x_1183263_servic_0.user`, `x_1183263_servic_0.manager`, `x_1183263_servic_0.cook` |

All values are from the repository files. [GH] `AES` means App Engine Studio. The files agree with our case C test in every scope-dependent value. [GH] [TEST] Sections 14.5.2, 14.6.2 and 14.6.3 use them.

### 14.3.5 Scopes that the component command line tools make

A custom component is a web component that a developer builds outside the instance. The developer deploys it with `snc ui-component deploy` or `now-cli deploy`. Both commands run the npm package `@servicenow/cli`. [NPM] Chapter 12 covers the tools. This section gives only their scope rules.

The file `now-ui.json` holds the scope of a component project in the key `scopeName`. [NPM] The package source sets these rules. [NPM]

| Rule | Detail | Evidence |
|---|---|---|
| Length | `scopeName` has at most 18 characters (`MAX_SCOPE_LENGTH = 18`). The transform cuts a longer name to 18 and warns. | [NPM] |
| Characters | Only `[a-z0-9_]`, with no double underscore. | [NPM] |
| Start and end | The name must start with `x_` and a letter or digit. It must end with a letter or digit. | [NPM] |
| Documented form | `x_customerprefix_componentname`, in snake case. | [DOC] |
| No scope given | The `project` command says: "If not set, a unique scope name will be generated." | [NPM] |
| Vendor code | The deploy reads the system property `glide.appcreator.company.code`. | [NPM] |
| Component tag | Each `sys_ux_lib_component.tag` must start with `<vendor code>-` or `x-<vendor code>-`. | [NPM] |

So a component project is always case C. The rules do not allow `global` or an `sn_` name. [NPM] On dev435256 the fixed part `x_906694_` uses 9 characters. That leaves 9 characters for the name. [NPM] [TEST]

The deploy handles the application row in three steps (version 24.0.1 of the package). [NPM]

1. It reads `sys_app` with `scope=<scopeName>`. A hit gives the message "Found existing scope".
2. With no hit, it posts `{name, short_description, scope}` to `/api/now/appcreator`. The message is "Creating scope". For a user without the admin role this call fails with HTTP 400 in a REST session. The same call passes in a browser session. So an administrator must create the scope first (Chapter 12, section 12.7.19). [TEST]
3. It writes each record through the Table API with `sysparm_transaction_scope=<scope sys_id>`.

The parameter in step 3 matters. [TEST] A Table API POST with `sys_scope` and `sys_package` in the body made the row in Global. [TEST] The current application of that session was Global, and the instance ignored both body fields. [TEST] The same POST with `sysparm_transaction_scope=<sys_app sys_id>` made the row in that application scope. [TEST]

Later tests confirm the parameter for two more kinds of application. [TEST]

| Test | Target application | Result |
|---|---|---|
| UIBT-03 | A named application in global scope (case B) | 4 new rows. `sys_scope` and `sys_package` hold the application sys_id. The current application of the session stayed Global. |
| UIBT-83 | An `x_` application from a Fluent install (case C) | 4 writes: 3 PATCH and 1 POST. All landed in the application scope. The instance made 4 `sys_update_xml` rows in the update set "Default" of that application. |

So one session in Global can write rows into a named application. It needs no change of the current application. [TEST]

The tool creates no update set by itself. [NPM] The instance still records these writes in `sys_update_xml`. [TEST] The rows go to a new `Default` update set of the new application. [TEST] Chapter 16, section 16.3.5, covers that finding.

The record ids do not depend on the scope. The package computes each `sys_id` as an md5 hash of a fixed text and the component tag. [NPM] One example is `md5("tectonic-mvp:component:<tag>")`. [NPM] So one tag gives the same ids on every instance and in every scope. [NPM] Section 14.7 gives the collision that follows.

One option is dangerous for a scope that also holds pages. With `--force`, the deploy deletes rows of the target scope that are not part of the build. [NPM] The delete list of version 24.0.1 has nine tables. [NPM]

`sys_ux_lib_component_slot`, `sys_ux_lib_component_action`, `sys_ux_lib_component_attr`, `sys_ux_macroponent`, `sys_uib_toolbox_component`, `sys_ux_lib_component`, `sys_ux_lib_source_script`, `sys_attachment`, `sys_ux_event`.

Version 30.2.0 names the same tables in `DELETE_TABLES` and adds five more. [NPM] They are `sys_ux_lib_asset`, `sys_ux_lib_component_m2m_asset`, `db_image`, `sys_ux_keyboard_shortcut` and `sys_ux_keyboard_shortcut_definition`. [NPM]

A UI Builder page is a `sys_ux_macroponent` row. So `deploy --force` into a scope with pages deletes those pages. [NPM] A test with version 30.2.0 proved the delete. [TEST] The forced deploy deleted a decoy `sys_ux_macroponent` row of category `page` and a decoy `sys_ux_event` row. [TEST] Each delete wrote a `sys_update_xml` row with `action` = `DELETE`. [TEST] Those rows went to the Global `Default` update set, not to the update set of the application. [TEST] A later forced deploy deleted a real, live page variant in the scope, with no warning. [TEST] The `sys_ux_screen` row stayed, with an empty `macroponent` field. [TEST]

A scope border does not stop the use of a component. [TEST] A page in Global rendered a custom component from the scope `x_906694_uibm_cc`. [TEST]

The safe rule: give each component project its own scope. Never deploy a component into the scope of an experience. [NPM] One video shows the same layout: each component deploy made its own scoped application. [VID CdFnaYehZPQ 42:46]

## 14.4 Row counts by scope

The counts below come from the first pull, before the write tests. [PDI]

| Table | Rows | `global` | `sn_*` | `now_*` and `now-*` | `polaris_app_shell` | other | `x_*` |
|---|---|---|---|---|---|---|---|
| `sys_ux_page_registry` | 150 | 24 | 122 | 2 | 2 | 0 | 0 |
| `sys_ux_app_config` | 140 | 23 | 113 | 2 | 2 | 0 | 0 |
| `sys_ux_app_route` | 1985 | 166 | 1806 | 7 | 6 | 0 | 0 |
| `sys_ux_screen_type` | 1724 | 166 | 1545 | 7 | 6 | 0 | 0 |
| `sys_ux_screen` | 1926 | 179 | 1733 | 7 | 7 | 0 | 0 |
| `sys_ux_macroponent` | 3732 | 192 | 3418 | 97 | 15 | 10 | 0 |
| `sys_ux_macroponent_variant` | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| `sys_ux_page_property` | 426 | 47 | 373 | 2 | 4 | 0 | 0 |
| `sys_ux_app_property` | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| `sys_ux_client_script` | 12258 | 974 | 11206 | 52 | 24 | 2 | 0 |
| `sys_ux_client_script_include` | 216 | 20 | 194 | 1 | 0 | 1 | 0 |
| `sys_ux_event` | 4507 | 261 | 3951 | 269 | 21 | 5 | 0 |
| `sys_ux_controller` | 76 | 3 | 72 | 1 | 0 | 0 | 0 |
| `sys_ux_data_broker` | 1765 | 210 | 1532 | 10 | 12 | 1 | 0 |
| `sys_ux_list_menu_config` | 9 | 1 | 8 | 0 | 0 | 0 | 0 |
| `sys_ux_list_category` | 26 | 0 | 26 | 0 | 0 | 0 | 0 |
| `sys_ux_list` | 104 | 0 | 104 | 0 | 0 | 0 | 0 |
| `sys_ux_applicability` | 66 | 3 | 62 | 0 | 1 | 0 | 0 |
| `sys_declarative_action_assignment` | 701 | 192 | 507 | 0 | 2 | 0 | 0 |
| `sys_ux_theme` | 31 | 7 | 24 | 0 | 0 | 0 | 0 |
| `sys_ux_style` | 46 | 12 | 34 | 0 | 0 | 0 | 0 |
| `sys_ux_lib_component` | 1879 | 4 | 1792 | 70 | 4 | 9 | 0 |
| `sys_ux_lib_source_script` | 27 | 0 | 27 | 0 | 0 | 0 | 0 |
| `sys_ux_lib_asset` | 19971 | 23 | 19104 | 598 | 88 | 158 | 0 |
| `sys_uib_toolbox_component` | 471 | 15 | 409 | 46 | 0 | 1 | 0 |

Three facts stand out.

- `sys_ux_list` and `sys_ux_list_category` have no Global rows. [PDI]
- `sys_ux_list_menu_config` has one Global row, named `Default`, from package "UX Configurations". [PDI]
- `sys_ux_macroponent` rows spread over 608 scopes. [PDI]

The packages of Global rows are plugins. [PDI] The table gives the main Global packages for the core framework.

| Package (`sys_package.name`) | Global rows it ships | Evidence |
|---|---|---|
| UX Framework (`com.glide.uxbuilder`) | Macroponents `Page Template`, `Component Template`, `Blank Template`, `Record Page Template`, `Dialog Template`, `Modeless dialog`, `Session Context Loader`, `Blank Landing Page Template`. Themes `Sand`, `Builder Theme (Deprecated)`, `Default`. Styles `Typography`, `Dark`, `Spacing`, `Motion`, `Colors`, `Shape and Form`, `Imagery`, `Mobile Colors`. | [PDI] |
| UX Data Broker (`com.glide.ux.data_broker`) | Brokers `global.Delete Record`, `global.Update Record`, `global.Create Record`, `global.GlideRecord Collection Query`, `global.Look up a single record`. | [PDI] |
| UX Configurations | List menu configuration `Default`. | [PDI] |
| Agent Workspace - Declarative Actions | 33 `sys_declarative_action_assignment` rows. | [PDI] |

## 14.5 URL prefix and route ACL name

### 14.5.1 The URL rule

`sys_ux_page_registry.path` holds only the path text. [PDI] [TEST] It never holds a prefix. [PDI] [TEST] The platform adds the prefix from the scope string of the registry row. [TEST]

![How the scope string sets the URL prefix and the ACL name](../diagrams/ch14-url-rule.svg)

| Experience | How made | Scope string | `sys_ux_page_registry.path` | URL tried | Result |
|---|---|---|---|---|---|
| UIBM UIB Global | UI Builder, Global selected | `global` | `uibm-uib-global` | `/now/uibm-uib-global/` | UI Builder shows this URL. [TEST] |
| UIBM GlobalApp WS | Fluent, case B | `global` | `uibm-globalapp` | `/now/uibm-globalapp/home` | Works. [TEST] |
| UIBM Scoped WS | Fluent, case C | `x_906694_uibm_a` | `uibm-scoped` | `/now/uibm-scoped/home` | "The page you are looking for could not be found." [TEST] |
| UIBM Scoped WS | same | `x_906694_uibm_a` | `uibm-scoped` | `/x/906694/uibm-scoped/home` | Works. [TEST] |
| UIBM UIB Scoped | UI Builder, case C | `x_906694_tt10` | `uibm-uib-scoped` | `/x/906694/uibm-uib-scoped/home` | Works. The body says "No content available." [TEST] |
| UIBM T03 Named Global | Table API with `sysparm_transaction_scope`, case B | `global` | `uibm-t03` | `/now/uibm-t03` | The shell loads. The experience has no page, so the shell goes to `/now/uibm-t03/home` and shows "Page not found". [TEST] UIBT-03 |
| UIBM T80 Fluent C | Fluent `Record()` rows, case C | `x_906694_uibm_tf` | `uibm-t80` | `/x/906694/uibm-t80/home` | Works. The page shows "Clicks: 0" and a button. [TEST] UIBT-80 |
| UIBM T80 Fluent C | same | `x_906694_uibm_tf` | `uibm-t80` | `/now/uibm-t80/home` | "The page you are looking for could not be found". [TEST] UIBT-80 |
| UIBM T82 Workspace | Fluent `Workspace()`, same application | `x_906694_uibm_tf` | `uibm-t82` | `/x/906694/uibm-t82/home` | Works. [TEST] UIBT-82 |
| Service Operations Workspace | Store application | `sn_sow` | `sow` | `/now/sow/` | UI Builder shows this URL. [PDI] |

![The experience overview of "UIBM GlobalApp WS". URL path is `/now/uibm-globalapp/`. Application scope is "UIBM Scope Test B GlobalApp".](../images/req-ch14-03.jpg)

The rules that follow from the table:

- Scope string `global` gives `/now/<path>`. This holds for case A and case B. [TEST]
- Scope string `x_<vendor>_<app>` gives `/x/<vendor>/<path>`. [TEST]
- The application part of the scope string is not in the URL. Only the vendor code is. [TEST]
- The tests UIBT-80 and UIBT-82 show this again. The scope `x_906694_uibm_tf` gives `/x/906694/<path>/`. Two experiences of that application share the prefix. [TEST]
- UI Builder shows the same prefix in its URL path field: `/now/uibm-t03/` for case B and `/x/906694/uibm-t80/` for case C. [TEST]
- The platform serves a store application with an `sn_` scope under `/now/`. [PDI]
- One `path` can serve two experiences, one under each prefix. [TEST] The prompt v1.0 tests of 2026-11-29 wrote the paths `uibm-p1` to `uibm-p10` both in Global (update set) and in an `x_906694_` application (Fluent). Each `/now/<path>` URL opened the Global page, and each `/x/906694/<path>` URL opened the scoped page. Nothing clashed at import, install, run time or in UI Builder (`tests/prompt-v1/T10/C/result.md`, `tests/prompt-v1/T5/C/result.md`). So the path is unique per URL root, not per instance. Section 14.7 says where the platform checks the path.
- No source confirms the URL prefix for other vendor prefixes. [UNSURE] Section 14.5.2 gives the rule for the ACL name of such scopes.

The Fluent SDK documentation gives `/now/<path>` as the example URL. That is wrong for an `x_` application on this instance. [TEST]

The Create an experience dialog shows a URL preview. In our screenshot the preview starts with `/now/` while the application picker shows TT10 Scoped Test. [PDI] After the create, the UI Builder header showed `/x/906694/uibm-uib-scoped/`. [TEST]

![Create an experience dialog with a scoped application in the picker](../images/10-create-experience-dialog.jpg)

Application menu modules in the GitHub repositories use the same form. One `sys_app_module.query` value is `/x/759224/menu-builder/home`. [GH] The application scope there is `x_759224_menu_bu_0`. [GH]

The Share notes list `/now/dev-base` and `/now/agent-scratchpad` for two `x_` applications. [SHARE] Our test contradicts that form for `x_` scopes. Nobody loaded those two URLs, so no source confirms them. [UNSURE]

One Share file supports the `/now/` prefix for case B. A UI action of CodeNow opens `/now/codenow/editor/params/table/<table>/sys-id/<sys_id>`. [SHARE]

The UI Builder deep link does not depend on scope. It is `/now/builder/ui/experience/<sys_ux_page_registry.sys_id>` in every case. [TEST] [GH]

### 14.5.2 The route ACL rule

An ACL (access control list rule) is a `sys_security_acl` row. A route ACL is an ACL with `sys_security_acl.type` = `ux_route`. The `sys_id` of that type is `b9eb8a1b873303002941b53046cb1234`. [TEST] [SHARE]

UI Builder writes one route ACL when it creates an experience. [TEST] It also writes one `sys_security_acl_role` row for each role in the dialog. [TEST] Right after the create, the experience overview showed "Roles: No roles found". [TEST] For a Global experience this is a timing effect (test UIBT-F3): the builder writes the ACL pair 8 to 11 seconds after the registry row, and the page reads the roles one time. A reload shows the role. [TEST] The import tests show the same text for scoped experiences. A hand-made experience in scope `x_906694_tt10` showed "No roles found". Its ACL `x.906694.uibm-it-1s.*` and its `canvas_user` row exist. [TEST] The scoped experience that UI Builder made itself, `uibm-uib-scoped`, shows the same text. [TEST] A hand-made Global experience showed its role `canvas_user`. [TEST] So the text goes with scoped experiences on this instance, and not with a fault in the rows. Test UIBT-112 found the cause. [TEST] UI Builder 30.1.12 looks up the ACL name `now.<path>.*` in every scope. The working name in an `x_` scope is `x.<company code>.<path>.*`.

The UIBT tests add four more cases of the Roles text. [TEST]

| Test | Scope of the experience | Route ACL pair | Roles text in UI Builder |
|---|---|---|---|
| UIBT-23-XML | Global | `now.uibm-t23x.*` with `canvas_user`, from an update set commit | "canvas_user" |
| UIBT-03 | Named application in global scope | None. The test wrote no ACL pair. | "No roles found" |
| UIBT-80 | `x_906694_uibm_tf` | `x.906694.uibm-t80.*` with `canvas_user`, from a Fluent `Acl()` call | "No roles found" |
| UIBT-82 | `x_906694_uibm_tf` | None. The source had no `Acl()` call for a route. | "No roles found" |

So "No roles found" has two kinds of case.

- **No route ACL exists.** Then the text is right. This is true for every experience that the tests wrote through the Table API, in any scope. [TEST]
- **The experience is in an `x_` scope and the ACL pair exists.** Then the text is wrong. Four experiences show this now: `uibm-it-1s`, `uibm-uib-scoped`, `uibm-t80` and `uibm-t112x`. [TEST] The cause is the name that UI Builder looks up (test UIBT-112). [TEST]
- **The experience is in an `x_` scope and has an ACL with the wrong name `now.<path>.*`.** Then UI Builder shows the role of that ACL, and the run time ignores the ACL. The experience `uibm-t112y` shows this. Every user with `canvas_user` opens its page. [TEST]

So the Roles label of UI Builder is wrong for `x_` scope pages in both directions. Read `sys_security_acl` by name. [TEST]

The prompt v1.0 tests of 2026-11-29 show the third case without a wrong ACL in the experience itself. [TEST] The scoped experience can borrow the role label of a Global experience with the same `path`.

| Test | Scope of the experience | Route ACL pair | Roles text in UI Builder |
|---|---|---|---|
| T2/C | `x_906694_uibm_p2` (Fluent) | `x.906694.uibm-p2.*`. The Global experience T2/A has `now.uibm-p2.*` with `itil`. | "itil" |
| T10/C | `x_906694_uibm_p10` (Fluent) | `x.906694.uibm-p10.*`. The Global experience T10/A has `now.uibm-p10.*` with `uibm_p10_viewer`. | "uibm_p10_viewer" |
| T12/A-scoped | `x_906694_uibm_a` (update set), path `uibm-p12a` | `x.906694.uibm-p12a.*` with `itil`. No `now.uibm-p12a.*` exists. | "No roles found" |
| T12/A-named | Named app in global scope, path `uibm-p12b` | `now.uibm-p12b.*` with `itil` | "itil" |
| T8/C (prompt v1.1 rerun) | `x_906694_uibm_q8` (Fluent), path `uibm-q8` | `x.906694.uibm-q8.*` with `itil`. The Global experience of T8/A has the same path, with no `now.uibm-q8.*` ACL. | "No roles found" (the ACL works at run time) |
| T10/C (prompt v1.2 rerun) | `x_906694_uibm_v10` (Fluent), path `uibm-v10` | `x.906694.uibm-v10.*` with its own role `x_906694_uibm_v10.uibm_v10_viewer`. The Global experience T10/A has `now.uibm-v10.*` with `uibm_v10a_viewer`. | "uibm_v10a_viewer" (the run time used the experience's own ACL) |
| T4/C (prompt v1.3 rerun) | `x_906694_uibm_w4` (Fluent), path `uibm-w4` | `x.906694.uibm-w4.*` with `itil`, made by `Acl()` with the role by name. The Global experience T4/A has `now.uibm-w4.*` with `itil`. | "itil" (prompt v1.3 test T4, `tests/prompt-v1.3/T4/C/result.md`) [TEST] |

This fits the cause of test UIBT-112: UI Builder looks up `now.<path>.*` in every scope, and here that ACL belongs to the Global experience. So "No roles found" is not always the label of an `x_` experience. The detail is in `tests/prompt-v1/T10/C/result.md` and `tests/prompt-v1/results-T1-T3.md`.

The prompt v1.2 rerun of T10 made this clear, because the two paths had two different role names. [TEST] The "Roles" field of the experience reads the route ACL by path, not by scope. The detail is in `tests/prompt-v1.2/results-T10.md`.

**The access rule is the same in every scope case.** Tests UIBT-106 and UIBT-112 opened pages of case A, case B and case C with real logins of test users. [TEST]

**A cross-scope insert from a Fluent broker.** [TEST] In the prompt v1.1 rerun of test T4 (2026-11-29), a mutating transform broker in `x_906694_uibm_q4` inserted rows into the Global table `incident` when an admin pressed Save. `sys_db_object.access` of `incident` was empty, not `public`. The platform made three `sys_scope_privilege` rows with status "allowed" on the first use. So a pre-flight that demands `access` = `public` stops a write that works. A write as a user without admin was not tested. The detail is in `tests/prompt-v1.1/T4/C/result.md`.


- The user needs a role of the experience's own route ACL. With no own route ACL, the `*` ACL decides, and the user needs `canvas_user`.
- The most specific ACL name decides alone: the route name, then the wide name with `.*`, then `*`. The ACLs do not combine.
- A case C page needs `x.<company code>.<path>.*`. A `now.<path>.*` ACL there is ignored at run time.
- A Fluent `Acl()` route ACL works at run time.
- A refused page still runs its data resources. The route ACL protects the view, not the data.

Chapter 15, section 15.4.11, has the tables.

Test UIBT-116 made a case B experience with the route ACL `now.uibm-t116.*` and the role `canvas_user`. The ACL rows sit in the application. UI Builder shows Roles "canvas_user" for it. [TEST] So UI Builder reads `now.<path>.*` in case B. Whether the run time enforces that name for a user without the admin role needs a second user. That part was not run. [UNSURE]

| Case | `sys_security_acl.name` | `sys_security_acl_role.sys_name` | Evidence |
|---|---|---|---|
| A | `now.uibm-uib-global.*` | `now.uibm-uib-global.*.canvas_user` | [TEST] |
| C | `x.906694.uibm-uib-scoped.*` | `x.906694.uibm-uib-scoped.*.canvas_user` | [TEST] |

Both ACL rows have `operation` = `read`, `decision_type` = `allow`, `admin_overrides` = `true`, `advanced` = `false` and `active` = `true`. [TEST] Both ACL rows take `sys_scope` and `sys_package` from the selected application. [TEST]

The Cafeteria Management repository shows the same pair of rows for a hand-built case C workspace. [GH]

| Record | Fields |
|---|---|
| `sys_security_acl` `3d903f4d532996109dac70c0a0490eb1` | `name` = `x.1183263.cafteria-management-workspace.*`, `type` = `b9eb8a1b873303002941b53046cb1234`, `operation` = `read`, `decision_type` = `allow`, `admin_overrides` = `true`, `advanced` = `false`, `sys_created_by` = `system` |
| `sys_security_acl_role` `4a903f4d532996109dac70c0a0490eb9` | `sys_user_role` = `8536f54bc713330072b211d4d8c26080` (`canvas_user`), `sys_name` = `x.1183263.cafteria-management-workspace.*.canvas_user` |

The user `system` made both rows two to three seconds after the experience. [GH] The role is the plain platform role `canvas_user`, not a role of the application. [GH] The scope string there is `x_1183263_servic_0`, so the name fits the rule. [GH]

Most Share update sets agree. [SHARE]

| Application scope | `sys_ux_page_registry.path` | `sys_security_acl.name` |
|---|---|---|
| Global | `kanban-board-project` | `now.kanban-board-project.*` |
| Global | `rest-api` | `now.rest-api.*` |
| `x_1738992_forge` | `forge` | `x.1738992.forge.*` |
| `x_104095_dashboa_0` | `dsrm-manager` | `x.104095.dsrm-manager.*` |
| `x_snc_agentpad` | `agent-scratchpad` | `x.snc.agent-scratchpad.*` |
| `x_961977_dev_base` | `dev-base` | `x.961977.dev-base.*` |

So the ACL name is the URL with dots: `now.<path>.*` or `x.<vendor>.<path>.*`. [TEST] [SHARE]

A business rule on the instance shows how the platform builds the prefix. [PDI] Its name is "Update Ux Route ACLs". It sits on `sys_ux_app_route` and runs after update. [PDI] It renames a route ACL when `sys_ux_app_route.route_type` changes. [PDI] The script reads `sys_scope.scope` of the `sys_ux_page_registry` row and splits it at `_`. [PDI]

| Step | Test on the scope string | Prefix |
|---|---|---|
| 1 | Fewer than three parts | `now` |
| 2 | The first part is not `x` | `now` |
| 3 | The first part is `x` | `x.<second part>` |
| 4 | The first part is `x` and the second part is `sn` or `snc` | `now` |

The four steps explain several values. [PDI]

- `global` has one part, so case A and case B get `now`. Step 1 reads the scope string, not the scope id.
- `sn_sow` has two parts, so it gets `now`.
- `now_list` and `polaris_app_shell` do not start with `x`, so they get `now`.
- `x_906694_tt10` gets `x.906694`. This matches our test. [TEST]

The script proves the prefix for a rename only. [PDI] No source shows the code that writes the ACL at create time. Our two UI Builder tests fit the same four steps. [TEST]

The rule also shows a second name form. The script builds `<prefix>.<path>.<route_type>` and looks for an ACL with that exact name. [PDI] So a route ACL can end in one route type in place of `*`. One example on the instance is `now.sow.teams`. [PDI] In the path, the script replaces only the first `/` with a dot. [PDI]

Step 4 sorts the `x_snc_` cases from the repositories. [GH] [SHARE]

| Application scope | `sys_security_acl.name` | Fits step 4? | Source |
|---|---|---|---|
| `x_snc_bam_you_i_0` | `now.conference-notes.*` | Yes | [GH] |
| `x_snc_911_operat_0` | `now.911-operators-workspace.*` | Yes | [GH] |
| `x_snc_agentpad` | `x.snc.agent-scratchpad.*` | No | [SHARE] |
| `x_snc_911_operat_0` | `x.447499.911workspace.*` | No. The number is not a part of the scope string. | [GH] |

So the sources disagree for `x_snc_` scopes. The Share file may come from an older release. [UNSURE] For the last row, the notes suggest that the number is the company code of the authoring instance. [UNSURE] Two other route ACLs in the same repositories do fit the rule, for example `x.759224.menu-builder.*` in scope `x_759224_menu_bu_0`. [GH] A writer of records should use the four steps and test first for an `x_snc_` scope. Chapter 18 gives the same rule in section 18.7.8.

For case B, one source shows a route ACL. The GitLab application `ui-builder-custome-app` ships these rows. [GH]

| Record | Fields |
|---|---|
| `sys_security_acl` `e5d2680ac3a5f210ac23973ed40131fc` | `name` = `now.demo.*`, `type` = `b9eb8a1b873303002941b53046cb1234`, `operation` = `read`, `decision_type` = `allow`, `admin_overrides` = `true`, `sys_created_by` = `system` |
| `sys_security_acl_role` `25d2a80ac3a5f210ac23973ed4013102` | `sys_name` = `now.demo.*.canvas_user` |
| `sys_security_acl_role` `e5d2a80ac3a5f210ac23973ed4013108` | `sys_name` = `now.demo.*.itil` |

All three rows have `sys_scope` = the application id and `sys_package` = `global`. [GH] The name `now.demo.*` agrees with step 1 of the business rule. [GH] [PDI]

One limit applies. The ACL row is from 2025-12-02, and the application row is from 2025-12-05. [GH] So UI Builder may have written the ACL while Global was selected. [UNSURE] The file proves that a case B application can own a `now.<path>.*` ACL. It does not prove what UI Builder writes with a case B application selected. [UNSURE]

The other case B sources show no route ACL. The Fluent `Workspace()` call creates no ACL. [TEST] The CodeNow update set ships no route ACL. [SHARE]

A Fluent source can write the route ACL of a case C experience with `Acl()`. Test UIBT-80 used `type: 'ux_route'` and `name: 'x.906694.uibm-t80.*'`. The call built and installed. Both rows are in the scope `x_906694_uibm_tf`. [TEST] Chapter 13, section 13.8.3, shows the call.

Both Fluent workspaces loaded in the test browser session without a route ACL. [TEST] The user of that session was `admin`.

**An experience with no route ACL of its own.** Test UIBT-09 answered who can open it, for a Global experience. [TEST] The page is NOT open to every logged-in user. Two `ux_route` ACLs with the name `*` decide. One is in the scope `sn_canvas_core` and asks for `canvas_user`. The other is in the scope `sn_app_eng_studio`. It asks for `delegated_developer`, `sn_app_eng_studio.admin` or `sn_app_eng_studio.user`. A user with `canvas_user` got the page. A user with no role got "Access Denied". [TEST]

A specific ACL `now.<path>.*` wins over `*`. A user with only `canvas_user` got "Access Denied" on a page whose ACL asks for another role. [TEST] No base role is needed for the shell. [TEST] A refusal is HTTP 200, with the title "Access Denied" and the text "Security constraints prevent access to requested page". [TEST] Chapter 15, section 15.4.9, has the full table. Test UIBT-106 opened case B and case C experiences as users without the role `admin`. The same rule holds there (chapter 15, section 15.4.11). [TEST]

## 14.6 Names that carry the scope string

### 14.6.1 Field by field

| Table.field | Pattern | Case A value | Case B value | Case C value | Evidence |
|---|---|---|---|---|---|
| `sys_ux_data_broker.api_name` | `<scope string>.<name>` | `global.Look up a single record` | not observed | `sn_sow.Check for user roles` | [PDI] |
| `sys_ux_client_script_include.api_name` | `<scope string>.<name>` | `global.MICDetailPageController` | `global.UIBMProbeInclude`; `global.CodeNowUtils` | `x_906694_uibm_a.UIBMProbeInclude` | [PDI] [TEST] [SHARE] |
| `sys_ux_applicability.api_name` | `<scope string>.<name>` | `global.Public` | `global.UIBM GlobalApp Audience` | `x_906694_uibm_a.UIBM Scoped Audience` | [PDI] [TEST] |
| `sys_ux_page_property.unique_name` | `<first part>.<registry sys_id>.root.global.<name>` | starts `global.` | starts with the application `sys_id` | starts `x_906694_tt10.` | [TEST] [SHARE] |
| `sys_ux_event` API name used in JSON | `<scope string>.<event_name>` | not observed | `global.NAV_ITEM_SELECTED_RELAY_<sys_id>` (CodeNow); `global.MODAL_SELECTED_RELAY_<sys_id>` (`ui-builder-custome-app`) | `x_104095_dashboa_0.MY_TASKS_APPROVE` | [SHARE] [GH] |
| `sys_security_acl.name` (type `ux_route`) | see 14.5.2 | `now.<path>.*` | `now.demo.*` in one repository | `x.<vendor>.<path>.*` | [TEST] [GH] |
| Role names | `<scope string>.<role>` | not observed | not observed | `x_961977_dev_base.dev_base_user`; `sn_sow.sow_home`; `x_snc_works_7.user`; `x_1183263_servic_0.manager` | [SHARE] [PDI] [SDK] [GH] |
| `sys_module.sys_name` (SDK module) | path of the module | none | `/global/uibm-scope-b/0.0.1/package.json` | `x_906694_uibm_a/uibm-scope-a/0.0.1/package.json` | [TEST] |
| `sys_upgrade_history.to_version` | scope string | none | `global` | `x_906694_uibm_a` | [TEST] |

### 14.6.2 api_name details

A read shows a value in `sys_ux_applicability.api_name` and `sys_ux_client_script_include.api_name`, even after an application install. [TEST] The built XML of the Fluent application did not hold these values. [TEST] The platform does not store them. Both are calculated fields: `sys_dictionary.virtual` is `true` (test UIBT-226). [TEST] A read computes `<scope>.<name>`. A query `api_name=<value>` finds no row, and `api_nameISEMPTY` finds the row. Only a Table API insert stored a value that nobody wrote. Section 14.7 has the detail.

Two audiences can have the same `name` in two scopes. [TEST] In the prompt v1.2 rerun of test T10, both paths made the audience "UIBM V10 Agents", one in Global and one in `x_906694_uibm_v10`. Both rows imported and stayed active. Their `api_name` values differ by the scope prefix: `global.` and `x_906694_uibm_v10.`. This does not settle the case of two rows with one stored `api_name`. The detail is in `tests/prompt-v1.2/results-T10.md`.

`sys_ux_data_broker_transform.api_name` stayed empty after the Fluent install, in case B and in case C. [TEST] The table inherits the field from `sys_ux_data_broker`. [PDI] A business rule named "Calculate Data Broker API Name" exists on `sys_ux_data_broker`. It is active and runs before insert and update. [TEST] [PDI] It did not run on the application install. [TEST] So a broker written by an install has no `api_name` unless the source sets it. [TEST]

In Share update sets, brokers made in UI Builder have `api_name` = `<scope string>.<name>`. Spaces and punctuation stay, as in `x_1738992_forge.Create / Update User Preference (Forge)`. [SHARE]

An interactive rename does change `api_name`. In the Cafeteria Management repository, a developer renamed two audiences. [GH] An audience is a `sys_ux_applicability` row. Both `name` and `api_name` changed, for example to `x_1183263_servic_0.Cafteria Management Admin View`. [GH] So `api_name` is not a stable key. Spaces stay in the value, and a trailing space stays too. [GH]

The platform does not rewrite `api_name` when a row moves. Of 1,765 data brokers, 1,695 have a prefix equal to the scope string of the row, and 2 have an empty `api_name`. [PDI] The other 68 have a prefix that names another scope. [PDI] For example, `global.Data Driven Tabs` sits in scope `now_uxf_tab_set`. [PDI] Three of 216 client script includes show the same mismatch. [PDI] The cause is not proven. [UNSURE]

Two brokers use a package-style prefix in place of a scope string: `com.glide.ux.list.Record List Data Broker` and `com.glide.ux.list.List Navigation Information`. [PDI]

The event name in the event row has no prefix. JSON that names an event adds the scope string, as in `sn_uxf.DATA_FETCH_SUCCEEDED`. [PDI] The row does not store that prefixed name. [SHARE]

A video states the rule for client script includes: the API name comes from the scope plus the include name. [VID KaB-zywNRTo 5:37]

### 14.6.3 unique_name details

`sys_ux_page_property.unique_name` has five parts in current files. The first part is `sys_scope.source` of the row. Then come the registry `sys_id`, the text `root`, the `sys_domain` value and the property name. [PDI] [TEST] [SHARE] The business rule script on the instance builds the name in this order. [PDI] Chapter 18, section 18.7.5, gives the full rule.

| Case and source | `sys_ux_page_property.unique_name` |
|---|---|
| A, UI Builder test | `global.aea27cf183f01310d6401665eeaad3a8.root.global.chrome_header` [TEST] |
| A, Share file from 2023 | `global.229caa1397b43110059cbfb3f153afaf.root.chrome_footer` [SHARE] |
| B, Share file CodeNow | `290619ac8348d21065c89470ceaad30b.30a1bdf88300561065c89470ceaad368.root.global.chrome_footer` [SHARE] |
| B, GitLab repository | `37c78883c3e97610ac23973ed4013139.7bc2680ac3a5f210ac23973ed4013119.root.global.chrome_footer` [GH] |
| B, Fluent test | empty [TEST] |
| B, Table API insert (test UIBT-116) | `global.33b6ec87bea0475f0188cd6d9f0db68e.root.global.uibmT116Prop` [TEST] |
| B, update set commit with `unique_name` left out (test UIBT-116) | empty [TEST] |
| B, update set commit with the app sys_id as the first part (prompt v1.0 test T12/A-named) | `e50fc91ae89342c9bb1e4b6cf36f6751.c30436b3e260224d38245b7c9e1e1f22.root.global.chrome_header`, stored as written. The app's `sys_app.source` is `global`, and a platform-filled row of the same app reads `global.cdc4025650925aaef2904032846b5fe4.root.global.chrome_footer`. No effect at run time or in UI Builder. [TEST] |
| C, UI Builder test | `x_906694_tt10.2ae1f47183f01310d6401665eeaad345.root.global.chrome_footer` [TEST] |
| C, Cafeteria Management repository | `x_1183263_servic_0.5190fb4d532996109dac70c0a0490efa.root.global.listConfigId` [GH] |
| C, Share file from 2023 | `x_104095_dashboa_0.28cf74962f8121101dc093acf699b623.root.chrome_header` [SHARE] |
| C, Fluent test | empty [TEST] |

Three points need care.

- In two case B files the first part is the application `sys_id`, not the text `global`. [SHARE] [GH] The files are CodeNow and `ui-builder-custome-app`. Our own test gives another form. A Table API insert in a case B application made the business rule write `global.<registry sys_id>.root.global.<name>` (test UIBT-116). [TEST] The stored value was `global.33b6ec87bea0475f0188cd6d9f0db68e.root.global.uibmT116Prop`. So the business rule uses the scope string `global` in case B. The sys_id form of the two files comes from another writer. UI Builder with a case B application selected was not tested. [UNSURE]
- Older files have no `.global` part after `root`. [SHARE] That part is the `sys_domain` value of the row, not the scope. [PDI] Section 18.7.5 shows the script.
- A route-level property uses `<scope>.<registry sys_id>.route.<name>.<route sys_id>`. [GH]
- The field `sys_ux_page_property.suffix` does not change `unique_name`. All six Cafeteria Management rows use one pattern, with `suffix` empty or filled. [GH]

A business rule named "UxPage Property Unique Name" fills the field. [TEST] It sits on `sys_ux_page_property`, is active, and runs before insert and update. [PDI] It did not run on the Fluent install. [TEST] All 8 page properties of each Fluent application have an empty `unique_name`. [TEST] [PDI] Both workspaces still load. [TEST] The rule did not act on an update set commit either. Two imported page properties kept an empty `unique_name`. [TEST] That page rendered, and UI Builder opened the experience and added no rows. [TEST] Test UIBT-103 checked this more closely. [TEST] Two rows with an empty `unique_name` took full effect at runtime: the header menu, the search box and the footer showed. UI Builder used the rows and added no second row. So it finds the rows by `page` and `name`.
The same test showed that `unique_name` is not unique. The business rule gives the same value to two rows with one `name` on one experience. The insert is not refused. [TEST]
Route-level properties and a later Save of the settings page are not tested. [UNSURE]

### 14.6.4 Names that do not carry the scope string

| Table.field | Fact | Evidence |
|---|---|---|
| `sys_metadata.sys_update_name` | `<table>_<sys_id>` in every case. | [PDI] [TEST] |
| `sys_metadata.sys_name` | Plain display value. | [PDI] [TEST] |
| `sys_ux_page_registry.path` | No prefix. | [PDI] [TEST] |
| `sys_ux_app_route.route_type` | No prefix: `home`, `record`, `list`. | [PDI] |
| `sys_ux_event.event_name` | No prefix: `LOAD_FAILED`, `SN_DATAGRID#CELL_ACTION_CLICKED`. | [PDI] |
| `sys_ux_macroponent.name` | No prefix in general. | [PDI] |
| `sys_ux_lib_component.tag` | The custom element tag. Customer tags use `x-<vendor number>-<name>`, for example `x-827743-clickable-wrapper`. | [SHARE] |

The component tag and the scope string differ in shape. The tag uses hyphens and the scope string uses underscores. [SHARE] The name parts can differ too: tag `x-363288-uib-drawer`, scope `x_363288_uib_drawr`. [SHARE] Chapter 12 covers component tags.

Scoped table names appear inside JSON values. One `chrome_tab` page property holds the table name `x_1183263_servic_0_order`. [VID YKHqQ7Rm-Wo description]

## 14.7 Name collisions

The scope string is the name space. Case A and case B share the scope string `global`. So they share one name space for `api_name` values. [TEST]

| Name | Can two rows share it? | Evidence |
|---|---|---|
| `sys_ux_data_broker.api_name` (and its child tables) in case A and case B | No. The database has a unique index on `api_name`. The first row keeps the name (test UIBT-116). | [TEST] |
| `sys_ux_client_script_include.api_name` in case A and case B | No. Both get the prefix `global.`, and the database has a unique index (key `api_name_2`). The first row keeps the name (test UIBT-116). | [TEST] |
| `sys_ux_applicability.api_name` in case A and case B | Yes, by update set commit and by Fluent install. Two rows then show one `api_name`. The dictionary says `unique` = `true`, but the stored columns are empty on both rows (test UIBT-226). The Table API refuses the second row with HTTP 403 (test UIBT-116). | [TEST] |
| `sys_ux_event.event_name` | Yes. `ACE_ACTION_PERFORMED` has 12 rows. `NOW_UXF_PAGE#ADD_NOTIFICATIONS` has 6. `GFORM#SET_VALUE` has 5. | [PDI] |
| `sys_ux_lib_component.tag` | Yes. `sn-cmdb-timeline-card` has 3 rows. | [PDI] |
| URL path under `/now/` | Case A, case B and `sn_` store applications share the `/now/` prefix. | [TEST] [PDI] |
| URL path under `/x/<vendor>/` | Two `x_` applications of one vendor share one prefix. | [TEST] |
| `sys_metadata.sys_update_name` | No. It holds the `sys_id`. | [PDI] |
| `sys_id` of custom component records | No. The component deploy computes the id from the tag, not from the scope. | [NPM] |

**A clash of `api_name` between case B and true Global cannot exist for brokers and includes (test UIBT-116).** [TEST] The test wrote a broker "UIBM T116 Lanes" and an include "UIBM T116 Inc" in a case B application. Then it wrote twins with the same names in true Global. All four rows would have the `api_name` `global.<name>`.

| Way of writing the second row | `sys_ux_data_broker*` and `sys_ux_client_script_include` | `sys_ux_applicability` |
|---|---|---|
| Table API insert | HTTP 403, "Error during insert of sys_ux_data_broker_transform (UIBM T116 Auto)". Nothing is stored. | HTTP 403. Nothing is stored. |
| Update set commit | The commit DROPS the row. The preview shows 0 problems. The retrieved set says "committed". | The commit writes the row. Two rows then show one `api_name`. |
| Fluent install (test UIBT-226) | The install DROPS the row. The install log says "Installation completed". For an include this needs a stored `api_name` on both rows. | The install writes the row. Two rows then show one `api_name`. |

- The error of the commit stands only in `sys_update_set_log` of the local update set. Its text is `java.sql.BatchUpdateException: Duplicate entry 'global.UIBM T116 Lanes' for key 'api_name'`. For the include the key is `api_name_2`. A second log row says "Write for null_<sys_id> was unsuccessful, subsequent records in the file will skip loading". [TEST]
- The local update set still holds a `sys_update_xml` row for each dropped record. So the update set looks complete, and the record is not there. [TEST]
- The first writer wins. A page that names the sys_id of the dropped include in `sys_ux_client_script.includes` still works. It gets the first row under the shared key. Every button of the test page showed "Result: CASE B include". [TEST]
- Two audiences with one `api_name` showed no effect. Pages reference an audience by sys_id. [TEST]

**`api_name` of an audience and of an include is a calculated field (test UIBT-226).** [TEST] This changes how to read the tables above.

- `sys_dictionary.virtual` is `true` for `sys_ux_applicability.api_name` and for `sys_ux_client_script_include.api_name`. The audience calculation is `scope + "." + name`. The include calculation returns a written value first, else `<scope>.<name>`.
- A read shows the value. The stored column is empty after a commit and after a Fluent install, unless the file wrote the value.
- A query does not compute. `api_name=global.UIBM T116 IncAuto` and `api_name=global.UIBM T116 Aud` find no row, although test UIBT-116 read these values after its commit. `api_nameISEMPTY` finds such rows.
- Only a Table API insert stored a value that nobody wrote. The Table API row "UIBM T116 AutoAud" is found by its `api_name`.
- So the unique index sees only stored values. Two includes with an empty stored column show one `api_name` and both exist. Two audiences did the same.
- `sys_ux_data_broker.api_name` is different. It is a stored field, and it stays empty when nothing writes it.

**The Fluent result (test UIBT-226).** [TEST] The test installed the app "UIBM T226 Fluent 3" (`x_906694_uibm_th`) five times.

- A broker with the `api_name` of a broker of another app was not stored. The other app's row did not change.
- Of two new brokers with one `api_name` in one install, only one was stored.
- A second include with a written `api_name` that another include had stored was not stored. The key in the error is `api_name_2`.
- A second include was stored when the first row had no `api_name` in the source.
- Every other row of each install was written. The install log said "Installation completed" each time.
- The only trace is a `syslog` row, level error, source `com.glide.ui.ServletErrorListener`: "FAILED TRYING TO EXECUTE ON CONNECTION ... Duplicate entry 'x_906694_uibm_th.UIBM T226 Dup' for key 'api_name'".
- `sys_update_set_log` and `sys_upgrade_history_log` have no row for it.

Whether a page finds an audience or an include by a computed name is not tested. It needs a browser. [UNSURE]

So a generator must check `sys_ux_data_broker.api_name` and `sys_ux_client_script_include.api_name` on the target before it writes. After a commit it must read `sys_update_set_log` for rows with the status Error. The state "committed" does not prove that every row was written. After a Fluent install it must read `syslog` for "Duplicate entry". The text "Installation completed" does not prove it either (test UIBT-226). [TEST]

The platform blocks a path collision. The business rule "Enforce unique URL path" on `sys_ux_page_registry` aborts the save. [PDI] The rule compares the raw `path` value with every other registry row. [PDI] It does not read the scope or the URL prefix. [PDI] So where the rule runs, it covers the whole instance: a save that runs it cannot make a `/now/foo` experience next to an `/x/<vendor>/foo` experience. [PDI] The rule does not run on a commit or an install (below). The prompt v1.0 tests made such pairs that way, and both experiences work, one under each prefix (section 14.5.1, `tests/prompt-v1/T10/C/result.md`). [TEST] So the run time needs a path to be free only under its own URL root. The rule also rejects a path that equals another path with the last part removed, and the other way round. [PDI] The rule runs on insert and on update, when `path` changes. [PDI] Its message is `A record with the same URL path or sub path already exists`. [PDI] One pair of rows on the instance still shares `mobile_card_builder/patterns`, so some load path does not run the rule. [PDI]

An update set commit does not run the rule (test UIBT-104). [TEST] The test committed a second experience with the `path` of an existing one, `uibm-t104a`. The preview showed 0 problems. The commit succeeded. Two active `sys_ux_page_registry` rows then had the same `path`. The URL opened the new experience, which has the higher sys_id. The first experience was not reachable by URL. No warning showed. [TEST]
So a generator must check the path itself before it writes an update set. A Fluent install does not run the rule either (test UIBT-226). [TEST] Two registry rows with the `path` `uibm-t226-twin` were stored in one install, with no message. Which row takes the URL was not looked at; it needs a browser. [UNSURE] The rules "Disallow >1 page registries per UX App" and "Check base url path depth" did not run on the install either. [TEST]

Custom components collide across scopes. The deploy computes each `sys_id` from the component tag (section 14.3.5). [NPM] Two projects with the same tag address the same rows, even from different scopes. [NPM] The reading of the package was: the second deploy then updates the rows of the first. [NPM] Test UIBT-155 ran this on dev435256 with CLI 30.2.0, and the result is different and worse. [TEST]

- The tool looks for old rows only in its own scope. So the second deploy tries to create the rows again.
- Six inserts fail with "403 Error during insert", because the sys_ids exist. No row of the first scope changes.
- The run still ends with "Finished deploying!".
- The tool writes its own two bundle assets. It also writes one `sys_ux_lib_component_m2m_asset` row that links the component of the FIRST scope to the NEW bundle.
- At run time the tag then runs the code of the second project. The test page showed the text of the second project.
- To repair it, delete that one `sys_ux_lib_component_m2m_asset` row.

So the rows do not collide, but the code does. Never reuse a component tag across scopes. Chapter 12, section 12.7.19, has the detail.

Who made the scope matters for a component deploy too. Test UIBT-156 showed it. [TEST]

- A user with `ui_builder_admin` and no `admin` role deployed into a scope that `admin` had made.
- The run printed "Finished deploying!".
- All 21 `sys_ux_lib_component_attr` rows were written empty.
- The field ACLs of that table come from `var_dictionary.*` and `sys_dictionary.*`. The user holds none of their roles. So the Table API saved each row and dropped its field values.
- The same user wrote good rows in a scope that the user had made.
- An `admin` deploy with `--force` repaired the rows.

So check the attribute rows after a deploy by a user without the role `admin` (chapter 12, section 12.7.19).

One video reports a practical collision. Generic audience names collide across applications, and the speaker renames audiences with an application name. [VID ws0r7SJjJvg 9:24]

In a GraphQL data resource, the application name space is the scope string in camel case without underscores. The schema name space must be unique. [VID h81gYV03wCE 14:34]

## 14.8 What UI Builder shows

### 14.8.1 The application picker

UI Builder has an application picker in its top bar. [VID NXf4ynzcjXU 4:08] [PDI] The picker shows the current application of the session. The figure below shows "TT10 Scoped Test" at the top right.

![Experience overview: the application picker and the Application scope of the experience](../images/03-experience-pages-variants.jpg)

The documentation gives five rules. [DOC]

- The picker sits to the right of the URL field.
- The picker defaults to the current platform scope of the user.
- A change of scope in UI Builder changes the scope in the platform, "and vice versa".
- UI Builder sets the scope of a page when a developer creates the page. "You cannot change the application scope after creating the page."
- Experience settings are read-only when you are in a different scope.

The experience overview shows an "Application scope" value for the experience. [PDI] For Service Operations Workspace the value is "Service Operations Workspace Core". [PDI]

New records take the application in the picker. In our test every new row took `sys_scope` and `sys_package` from the picker. [TEST] The picker stays on the last choice. A scope picked for another tool stays selected in UI Builder. [VID Akpc0xarW6s 9:19]

In our release the Create an experience dialog has no Application field. [PDI] An older video shows an Application field on the create form. [VID z27BOcWKqQM 0:51] So the dialog differs by release.

One video says that UI Builder itself is a scoped store application from the Washington release. [VID ZH2_iP08dk0 13:05]

In case B the picker lists the named application apart from Global. [PDI] "UIBM Scope Test B GlobalApp" (scope `global`) is its own entry in the picker on dev435256. [PDI] It is a separate `sys_app` row with `can_edit_in_studio=true`. [TEST]

![The application picker of UI Builder with the filter "UIBM". "UIBM Scope Test B GlobalApp" is its own entry.](../images/req-ch14-02.jpg)

### 14.8.2 Records in a different scope

UI Builder does not let a developer edit a page from another scope. Speakers describe three views of this.

- "To edit a page you must be in the page's original application scope." [VID _-SpcwCjVpU 46:49]
- Nothing on the page is selectable until you switch scope and reload. [VID qzR_Rn-OJ7M 3:19]
- UI Builder offers "Edit in original scope". This opens the shipped page in its own scope. It does not duplicate the page. [VID eUfMmTq0StU 11:02] [VID XWp6TWkIf5w 0:56]

The same control exists in experience settings for store workspaces. [VID WLZoI1XLHSs 18:15]

Videos add four details.

- Variant settings and side panel items of Service Operations Workspace stay read-only until the picker matches their scope. [VID VEwmfs3HHwI 21:05]
- A preview that does not render can need a switch to the right scope and a refresh. [VID VEwmfs3HHwI 41:50]
- One speaker did UI Builder work for Service Operations Workspace in Global by mistake. The speaker says it "still worked", and advises to keep everything in the scope of the shipped records. [VID NjvDtO5U8X0 31:58]
- One record refused the scope switch with the message "error in switching application ... denied". [VID OhoLGbbXCEM 5:35]

Speakers name these scopes for shipped workspace content.

| Scope name (spoken) | Content | Evidence |
|---|---|---|
| "Incident Management for Service Operations Workspace" | Landing page content, incident UI actions, list menu and form layouts of Service Operations Workspace | [VID XWp6TWkIf5w 0:56] [VID M4mFgnW8Uhw 0:04] |
| "Interaction Management for Service Operations Workspace" | The interaction form action layout group | [VID mBWDv-5bA14 3:33] |
| "Service Operations Workspace ITSM Common" | Variant audiences of Service Operations Workspace | [VID gIw06ID_1KY 29:10] |
| "Service Operations Workspace Core" | The fuzzy count property | [VID WLZoI1XLHSs 24:15] |
| "Agent Workspace for HR Case Management" | The HR Agent Workspace landing page | [VID BbkUbv8BfAI 7:51] |
| "CSM Configurable Workspace" | Content of the CSM/FSM Configurable Workspace | [VID E9FhNpk0Mwk 1:39] |

The import tests give the exact text of the UI Builder banner. [TEST] We opened a page of scope `x_906694_tt10` in the editor while UI Builder was in Global. The editor opened and showed the heading. It showed the banner "Different application scope. The page is in TT10 Scoped Test." It offered the button "Edit in original scope". [TEST] Opening the page wrote nothing. We did not switch scope and did not save. [TEST] The screenshot is `tests/import/shots/t6-uib-editor-other-scope.jpg`.

The tests UIBT-80, UIBT-82 and UIBT-83 show the same for pages from a Fluent install. [TEST]

- The pages are in the scope `x_906694_uibm_tf`. The session was in Global. [TEST]
- The editor opened each page with no repair prompt. It showed the content tree, the data resources and the client script. [TEST]
- The banner read "Different application scope. The page is in UIBM T80 Fluent." Save was disabled. [TEST]
- Opening the page wrote nothing. All rows kept `sys_mod_count` 0. [TEST]
- The only way to edit is the button "Edit in original scope". [TEST] By the documentation, that changes the current application of the platform session too. [DOC] One test run did not see that change (below). [PDI]

So UI Builder opens a page of another scope read-only until the author presses "Edit in original scope". We did not press the button on 2026-11-27, because other tests were writing in Global in the same session. [TEST]

The prompt v1.0 tests of 2026-11-29 used this read-only view as their editor check. [TEST] The testers opened each page by the editor URL `/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>`, with the application picker of UI Builder left on Global. Pages of a named global app, of an `x_` app made by update set and of the Fluent apps of tests T2, T5, T7 to T10 and T12 all opened read-only with the banner "Different application scope ... Edit in original scope", with no repair prompt and the full content tree. So a check that only reads the page does not need the application to be selected first. The testers did not select it, because a change of the picker can change the current application of a shared session. The detail is in `tests/prompt-v1/T12/A-named/result.md` and `tests/prompt-v1/results-T7-T9.md`. Two more facts came from those runs. [TEST]

- `/now/builder/ui/experience/<sys_ux_app_config sys_id>` stays blank. The experience page needs the `sys_ux_page_registry` sys_id.
- The first open of a workspace record page in the editor took 40 to 90 seconds.

Test UIBT-83 pressed the button on 2026-11-28, on the page "UIBM T80 Home". [TEST] The banner changed to "You are editing in the UIBM T80 Fluent application scope." It has a Cancel button. The scope picker in the UI Builder header still showed "Global". We changed one heading text and pressed Save. The Save made three `sys_update_xml` rows in the update set "Default" of the application scope. The rows are the page (`sys_ux_macroponent`), the screen (`sys_ux_screen`) and a new `sys_uib_screen_test_values` row. [TEST]

Right after we left UI Builder, the current application of the session was `global`. The call `GET /api/now/ui/concoursepicker/application` answered `current` = `global`. [PDI] So in this one run the button did not leave the platform session in the application scope. The Save still landed in the application scope. It does not fit the sentence of the documentation above. We do not know the cause. [UNSURE] Chapter 13, section 13.18.10, shows what `now-sdk transform` brought back.

A second run on 2026-11-28 saw the same from the other side. [TEST] The test user `uibm.t.session` had the current application "UIBM S3". The user opened a Global page, "Home default" of "UIBM IT 1".

- The page opened read-only. The banner read "Different application scope. The page is in Global." It offered the button "Edit in original scope".
- After the click the banner read "You are editing in the Global application scope." It has a Cancel button.
- The application picker still showed "UIBM S3". The application of the session did not change.
- The user ticked one option and pressed Save. The Save went through.

So the banner texts have fixed forms: "Different application scope. The page is in <application>." and "You are editing in the <application> application scope." [TEST] In two runs the button did not change the application picker. Chapter 16, section 16.10.2, describes the rest of that test.

![A Service Operations Workspace variant in the editor with Global selected. The banner offers "Edit in original scope". Save and Preview are greyed.](../images/req-ch14-01.jpg)

Classic forms show a similar message. One video reads it for the `chrome_tab` property of Service Operations Workspace. The record is in the Service Operations Workspace application, Global is the current application, and a link offers to edit the record. [VID ahSTqx3AMTM 4:12]

Other builders behave alike. Mobile App Builder opens cross-scope records read-only with "edit in original scope". [VID eXRg_qx7he8 27:27] Component Builder has "Edit in original scope" too. [VID NVLiXXY1BDc 30:58]

ServiceNow Studio is different. Records from different scopes are editable side by side with no scope switch. It has no scope picker. The developer picks the scope at create time. [VID JRdZj6OLnWA 8:20]

### 14.8.3 Private scopes

`sys_scope.private` = `true` marks an application that "cannot be configured when installed". [PDI] Many component packages are private. [PDI]

Videos show three effects.

- The "UI Builder Default" experience sits in a private scope. The hosts could not duplicate the variant from that scope. [VID m0IgJA-F8ew 29:20]
- The demo scope `sn_uxf_demo` is not in the scope picker. The application is reference only. [VID IWpuwOT2IMk 6:36]
- A false "private scope" error banner went away after the speaker cleared the UI Builder cache. [VID 1GkjLg4exsU 38:25]
- The "Visual Board Demo" page is in a private application. The page was not editable and gave a 404 error on open. [VID klm-HJr7KVE 21:10]
- One speaker says the Polaris theme lives in a private scope. [VID zuITYAOBlUU 6:47]

### 14.8.4 The data resource picker

The add dialog for data resources groups them by owning application. [VID h24e-6Db9Y8 21:13] Common out-of-box data resources sit under Global. [VID h24e-6Db9Y8 21:13] UI Builder creates a custom data resource in the current scope and lists it under that scope. [VID 4IXL7Ki2oxI 4:40] The Washington release shows data resources of the current scope first. [VID A1Cun1VSUAY 26:30] It also has a search, so the developer does not need to know the scope. [VID ZH2_iP08dk0 32:17]

One speaker says a developer must make a data resource in the scope of the experience. [VID hAG4oN-2Cu4 4:20] Out-of-box content does not follow that as a hard rule: pages in many scopes bind Global brokers. [PDI]

## 14.9 Update set capture

### 14.9.1 Edits in UI Builder

An update set is a container of changes that moves from one instance to another. A `sys_update_xml` row is one captured change.

In the UI Builder test, every row went to the current "Default" update set of the selected application. [TEST] This was the same for case A and case C. [TEST] Each scope has its own current update set. [TEST]

UI Builder wrote these rows, in this order, in both cases. [TEST]

| Step in UI Builder | Rows written | Evidence |
|---|---|---|
| Create experience | `sys_ux_app_config`, `sys_ux_page_registry`, `sys_security_acl` (type `ux_route`), `sys_security_acl_role` | [TEST] |
| First open of the experience | Two `sys_ux_page_property` rows: `chrome_header`, `chrome_footer` | [TEST] |
| Create page | `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values` | [TEST] |

The only differences between the two runs were scope-dependent values. [TEST]

| Value | Case A | Case C |
|---|---|---|
| `sys_scope` on every row | `global` | `8d3077db83e41310d6401665eeaad336` |
| `sys_package` on every row | `global` | `8d3077db83e41310d6401665eeaad336` |
| `sys_security_acl.name` | `now.uibm-uib-global.*` | `x.906694.uibm-uib-scoped.*` |
| `sys_ux_page_property.unique_name` first part | `global` | `x_906694_tt10` |
| URL shown | `/now/uibm-uib-global/` | `/x/906694/uibm-uib-scoped/` |

All other fields matched, including the JSON in `sys_ux_macroponent.layout` and `sys_ux_screen.macroponent_config`. [TEST] Both page macroponents extend the Global `Page Template` (`19be392623033300f4b4c50947bf65ba`). [TEST] Both registries point at the same shell, `Workspace App Shell` (`c276387cc331101080d6d3658940ddd2`). [TEST] Both use the same `parent_app`, `c86a62e2c7022010099a308dc7c26022`. [TEST]

No UI Builder test ran with a case B application selected. [UNSURE]

### 14.9.2 A Fluent install

A Fluent install is an application install, not a customer change. [TEST]

| Record type | Rows written by `now-sdk install` | Evidence |
|---|---|---|
| `sys_update_set` with `application` = the application | 0 | [TEST] |
| `sys_update_xml` with `application` = the application | 0 | [TEST] |
| `sys_update_version` | 35 per application, all `state=current`, `source_table=sys_upgrade_history`. 34 rows point at the upgrade history row and 1 has an empty `source`. | [TEST] |
| `sys_upgrade_history` | 1 per application | [TEST] |
| `sys_rollback_context` | 1 per application, state `recorded` | [TEST] |
| `sys_scope_privilege` | 0 | [TEST] |

Case B and case C gave the same result. [TEST]

The owner's notes report a different result for the global named application. There, `now-sdk install` created its own batch update set, named after the application. The batch had a parent set and one child set per scope. The owner exported the parent to XML and moved it to other instances. (Owner's notes, SDK 4.7.1, another instance.)

So the sources disagree. Our test with SDK 4.14.3 found no update set after an install. [TEST] The owner's notes with SDK 4.7.1 found a batch update set. The difference in SDK version, instance release or install options may explain it. [UNSURE] A project that needs update set XML from a Fluent build must check this on its own instance.

Test UIBT-83 changed Fluent-installed rows through the Table API, with `sysparm_transaction_scope` set to the application. The instance made 4 `sys_update_xml` rows in the update set "Default" of the application. [TEST] So update sets capture such later changes. A real Save in UI Builder on such a page made three `sys_update_xml` rows in the same update set (test UIBT-83, section 14.8.2). [TEST] No test changed such a row in a form. [UNSURE]

The same test shows two more facts about a Fluent install. [TEST]

- The install runs no business rule. The value of `sys_ux_macroponent.required_translations` stayed as the source wrote it (test UIBT-80). [TEST]
- A later Table API write of the same kind of row runs the business rules. It built `required_translations` again. It rewrote every JSON field of the row with sorted keys and an indent of four spaces. [TEST]

### 14.9.3 Update set XML for each case

Share files show how an update set names its scope. [SHARE]

| Element | Case A | Case B | Case C |
|---|---|---|---|
| `sys_remote_update_set.application` | `global` | the application `sys_id` | the application `sys_id` |
| `sys_remote_update_set.application_scope` | `global` | `global` | the scope string, for example `x_1738992_forge` |
| `sys_remote_update_set.application_name` | `Global` | the application name | the application name |
| `sys_scope` inside each record | `<sys_scope display_value="Global">global</sys_scope>` | the application `sys_id` | the application `sys_id` |
| `sys_package` inside each record | `<sys_package display_value="Global" source="global">global</sys_package>` | the application `sys_id` | the application `sys_id` |

One update set holds one scope. A product that needs two scopes ships a batch: one parent set and one child set per scope. [SHARE] The Forge IDE file holds a parent, a child "Forge IDE - Scoped" and a child "Forge IDE - Global". [SHARE] 168 rows point at the scoped child and 3 at the Global child. [SHARE] The child sets have `state` = `in_hierarchy`. [SHARE]

Files in a source control repository name the scope in one more place. Each record file of `ui-builder-custome-app` has a `sys_claim` sibling element. [GH] Its fields are `claim_owner_scope`, `claim_timestamp`, `metadata_update_name`, `previous_claim_app_version`, `previous_claim_name` and `previous_claim_scope`. [GH] In that case B application, `previous_claim_scope` holds the application `sys_id`, not the text `global`. [GH] The Cafeteria Management files from 2024 have no `sys_claim` element. [GH] The release that adds it is not known. [UNSURE]

Our import test proves the case C column for a hand-made file. [TEST]

- The set element named the application `x_906694_tt10`. Every row had `sys_scope` and `sys_package` = that application.
- The route ACL name was `x.906694.uibm-it-1s.*`.
- We uploaded the file while the session scope was Global. The preview showed 0 problems and the commit succeeded.
- The commit made a local update set in the application "TT10 Scoped Test".
- The page rendered at `/x/906694/uibm-it-1s/home`.
- UI Builder opened the experience. It showed the URL path `/x/906694/uibm-it-1s/` and the scope "TT10 Scoped Test".

The application record already existed on the instance. The case A column is proven the same way, with 29 Global sets. [TEST] Test UIBT-116 imported case B. [TEST] A set of 21 rows for the application "UIBM Scope Test B GlobalApp" showed 0 preview problems and committed. The commit made a local update set in that application. Every row got `sys_scope` = `sys_package` = the application sys_id, also the `sys_security_acl` row. The session application stayed Global. So case B imports like case A and case C. [TEST] What a commit fills in case B: `sys_ux_client_script_include.api_name` and `sys_ux_applicability.api_name` (both `global.<name>`). It does not fill `sys_ux_data_broker_transform.api_name` and not `sys_ux_page_property.unique_name`. [TEST]

ServiceNow Studio tracks the update set per scope. It does no automatic batching across scopes. [VID JRdZj6OLnWA 26:17]

One speaker says that moving parts of an experience across instances is "not really supported", while whole experiences can move. [VID 42ZmioVMfzA 24:55]

Chapter 16 covers update sets and application files in full.

## 14.10 Cross-scope references

### 14.10.1 References are free

A reference field between UX rows holds a plain `sys_id`. The dictionary shows no scope limit on these fields. [PDI] Shipped content crosses scopes everywhere. [PDI]

| Reference | Rows with a value | Same scope | Cross scope |
|---|---|---|---|
| `sys_ux_page_registry.admin_panel` to `sys_ux_app_config` | 138 | 138 | 0 |
| `sys_ux_page_registry.root_macroponent` | 135 | 22 | 113 |
| `sys_ux_app_route.app_config` | 1808 | 1604 | 204 |
| `sys_ux_app_route.screen_type` | 1913 | 1820 | 93 |
| `sys_ux_app_route.parent_macroponent` | 1909 | 822 | 1087 |
| `sys_ux_screen.app_config` | 1706 | 1494 | 212 |
| `sys_ux_screen.screen_type` | 1846 | 1750 | 96 |
| `sys_ux_screen.macroponent` | 1880 | 1551 | 329 |
| `sys_ux_screen.parent_macroponent` | 1853 | 690 | 1163 |
| `sys_ux_client_script.macroponent` | 12143 | 12085 | 58 |
| `sys_ux_page_property.page` | 413 | 376 | 37 |
| `sys_ux_list.configuration` | 104 | 76 | 28 |
| `sys_ux_list.category` | 103 | 103 | 0 |
| `sys_ux_list_category.configuration` | 26 | 16 | 10 |
| `sys_declarative_action_assignment.action` | 97 | 26 | 71 |
| `sys_declarative_action_assignment.client_action` | 467 | 311 | 156 |
| `sys_ux_macroponent.extends` | 1712 | 172 | 1540 |
| `sys_ux_macroponent.extension_point` | 70 | 56 | 14 |
| `sys_ux_macroponent.root_component` | 1872 | 1848 | 24 |

All counts are from the instance. [PDI]

Four patterns follow. [PDI]

- A registry and its app config always share one scope.
- A client script almost always shares the scope of its macroponent (99.5 percent).
- The app shell is almost always in another scope than the experience.
- Add-on applications add routes and screens to another application's app config from their own scope.

Every UI Builder page depends on a Global row. 1,550 macroponents extend the Global `Page Template`. [PDI] Our case C page does the same. [TEST]

Themes cross scopes in both directions. `Vega` (scope `sn_ui_builder`) has the parent `Polaris` (scope `sn_themes`). A Global theme has the same scoped parent. `SOW Admin Center` (scope `sn_sow_admin`) has the Global parent `Default`. [PDI]

Extension points are a designed cross-scope link. Macroponents in `sn_sow` and `sn_sow_req` plug into extension points that `sn_sow_record` owns. [PDI]

Page collections work across scopes. One demo created a page collection in its own scope and used it in Service Operations Workspace. [VID ZWvozg3cmHw 16:26]

### 14.10.2 How out-of-box experiences mix scopes

![Service Operations Workspace is built from many scopes](../diagrams/ch14-sow-mix.svg)

Service Operations Workspace shows the full pattern. [PDI]

| Layer | Records | Scopes |
|---|---|---|
| `sys_ux_page_registry` | `Service Operations Workspace`, `path=sow`, `sys_id` `aa881cad73c4301045216238edf6a716` | `sn_sow` |
| `sys_ux_page_registry.root_macroponent` | `Workspace App Shell` | `sn_app_shell_aw` |
| `sys_ux_app_config` | `sys_id` `4d69d0ed73c4301045216238edf6a7ea`, `landing_path=home` | `sn_sow` |
| `sys_ux_page_property` | 32 rows before our tests | `sn_sow` 31, `sn_sow_record` 1 |
| `sys_ux_app_route` | 85 rows | 12 scopes: `sn_sow_itsm_common` 24, `sn_sow` 23, `sn_sow_inc` 16, and nine more |
| `sys_ux_screen` | 62 rows | 12 scopes: `sn_sow` 22, `sn_sow_itsm_common` 14, `sn_sow_inc` 7, and nine more |
| Page macroponents of those screens | 61 rows | 20 scopes, including `sn_km_uib`, `now_email_client`, `sn_cmdb_ws` |
| `sys_ux_screen.parent_macroponent` | | `sn_app_shell_aw` 43, others fewer |
| `sys_ux_client_script` on those macroponents | 503 rows | The scope of each macroponent |
| Data brokers bound in `sys_ux_macroponent.data` | | Cross-scope to `global` 44, `sn_canvas_core` 10, `sn_sow_itsm_common` 7, `sn_record_watcher` 6; same scope 59 |
| Components in `sys_ux_macroponent.composition` | | One scope per package: `sn_uxf_page` 65, `sn_button` 42, `sn_heading` 29 |
| `sys_ux_list_menu_config` | `Default - SOW` | `sn_sow`, with lists from `sn_sow_inc`, `sn_sow_req` and others |
| `sys_declarative_action_assignment` | 80 rows in `sn_sow*` scopes | 7 scopes; payload definitions often in `global` |

48 `definition.id` values in the `data` JSON did not match a broker or a macroponent. [PDI] Read-only case UIBT-136 looked them up again. Two thirds of them are controllers. [PDI] On 2026-11-28 the count was 47 entries:

- 31 entries (24 ids) are `sys_ux_controller` rows. All have `definition.type` = `CONTROLLER`. Examples: "Form", "List Controller", "SOW Record Controller".
- 16 entries (13 ids) match no row in `sys_ux_data_broker`, `sys_ux_macroponent`, `sys_ux_controller` or `sys_metadata`. 9 of the 13 ids have the type `TRANSFORM`.

Why those 13 ids have no row is not shown. A plugin that is not installed is likely. [UNSURE]

Videos confirm the effect for a developer. Editing one list in Service Operations Workspace touches "five different records in five different scopes". [VID m8g-rq7ycQs 10:26] The landing page content sits in "Incident Management for Service Operations Workspace". [VID XWp6TWkIf5w 0:56] Variant audiences sit in "Service Operations Workspace ITSM Common". [VID gIw06ID_1KY 29:10] One speaker gives the reasons for many scopes: store delivery needs a scope, and each part can update alone. [VID UIpIx6n_uyg 22:44]

The Next Experience shell mixes scopes too. [PDI]

| Layer | Records | Scopes |
|---|---|---|
| `sys_ux_page_registry` | `Unified Navigation App`, `path=nav/ui` | `polaris_app_shell` |
| Root macroponent | `UXR Base Experience Shell` | `sn_canvas_blank` |
| `sys_ux_app_route` | 13 rows | `polaris_app_shell` 5, `global` 4, `sn_admin_center` 3, `sn_search_result_w` 1 |
| `sys_ux_screen` | 15 rows | `polaris_app_shell` 6, `global` 4, `sn_admin_center` 4, `sn_search_result_w` 1 |
| `sys_ux_client_script` | 117 rows | `global` 61, `polaris_app_shell` 24, others fewer |
| `sys_ux_page_property` | 6 rows | `polaris_app_shell` 3, `sn_upgrade_mgmt` 2, `sn_notif_dashboard` 1 |

Other applications add page properties to the shell's registry from their own scopes. [PDI]

Two more workspaces show the same shape. [PDI]

| Workspace | Registry scope | Shell | Routes by scope | Screen macroponents by scope |
|---|---|---|---|---|
| Asset Workspace (`assetworkspace`) | `sn_itam_workspace` | `Workspace App Shell` (`sn_app_shell_aw`) | 112: `sn_itam_workspace` 80, `sn_app_analytics_w` 14, `sn_ace` 12, `sn_vsc` 6 | `sn_uib_base_aw` 31, `sn_itam_workspace` 29, `sn_itam_recomm` 6, `global` 1, `sn_record_page` 1 |
| CMDB Workspace (`cmdb`) | `sn_cmdb_ws` | `Breadcrumb App Shell` (`sn_app_shell_aw`) | 101: `sn_cmdb_ws` 87, `sn_sgc_central` 6, `sn_ace` 4, `sn_app_analytics_w` 4 | not counted |

The 150 registries use these root macroponents. [PDI]

| Root macroponent | Scope | Registries |
|---|---|---|
| `UXR Base Experience Shell` | `sn_canvas_blank` | 60 |
| `Workspace App Shell` | `sn_app_shell_aw` | 27 |
| `ACE Unified Nav App Shell` | `sn_ace` | 19 |
| none | | 15 |
| `Breadcrumb App Shell` | `sn_app_shell_aw` | 4 |
| `UIB Blank AppShell` | `sn_ui_builder` | 2 |
| `Form Builder App Shell` | `sn_table_builder` | 2 |
| `Portal App Shell (Deprecated)` | `app_shell_portal` | 2 |

### 14.10.3 Adding to a shipped experience from your own scope

A customer application can add pages to a store workspace. Share files show the record set. [SHARE]

- Agent Scratchpad (scope `x_snc_agentpad`) adds one page as a sidebar tab to two record pages of another workspace. It ships `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen` and one `sys_ux_macroponent`. [SHARE]
- Mindful Workspace ships a batch with a child set in scope `x_snc_mindful_work` and a child set in scope `sn_cwf_wrkspc`. The second child replaces the store workspace's own `chrome_toolbar` page property. [SHARE]

- Cafeteria Management (scope `x_1183263_servic_0`) holds one route of another experience. The files do not say why. Its route `interceptor` has `sys_ux_app_route.app_config` = `4d69d0ed73c4301045216238edf6a7ea`. [GH] That is the app config of Service Operations Workspace. [GH] [PDI] The repository exports the row with no error. [GH]

The third example shows that an export does not check references. A scoped application can ship a route that belongs to another application's experience. [GH]

The second example carries a risk. `chrome_toolbar` holds the whole toolbar as one JSON array. Adding one button means rewriting the whole property of the store application. [SHARE]

Speakers give a rule for shipped pages. Create a variant of a shipped page in the same scope as that page. [VID UIpIx6n_uyg 25:10] The reason given: UI Builder stores client scripts in separate records, and cross-scope problems can follow. [VID jFENqplU9bE 16:08] A duplicate attempt failed in the wrong scope in that demo. [VID jFENqplU9bE 16:08] For new pages, your own scope is fine. [VID RAT6Awh6QDY 22:25]

Two more videos support the same-scope rule. One demo switched scope before it used Duplicate variant on a shipped landing page. [VID UIpIx6n_uyg 38:59] Another speaker says a copy made in the scope of the existing variant moves to production as a customisation of that application. [VID TjUgm8Pu7F4 0:49]

Other speakers give the opposite advice for locked variants: duplicate them "into your own scope". [VID 5fvAfQ3E8dg 48:29] The sources disagree here. No test of ours settled which scope a duplicated variant and its client scripts land in. [UNSURE]

A community method copies shipped records by hand. The developer opens a record of Service Operations Workspace and uses "Insert and Stay". [VID T4s4rCz5iVw 5:10] The record can be a screen collection, a UX Screen, an App Route or a macroponent. [VID T4s4rCz5iVw 5:10] The platform creates the copy in the current scope. [VID T4s4rCz5iVw 5:10] The developer then points the references of the copy at their own app config. [VID T4s4rCz5iVw 5:10]

A developer can copy the Parent app record of a `sys_ux_page_registry` row into a scoped application and reference the copy there. [VID 2EV9klT590g 12:51] The demo itself used the Global record. [VID 2EV9klT590g 12:51]

An older pattern is a wrapper application. It is a scoped application that holds only the workspace, and the workspace works on the tables of another application. [VID M1lsoidXHzw 10:23]

## 14.11 The side effect of opening an experience

Opening an experience in UI Builder can write records. [TEST]

When a developer first opens an experience, UI Builder writes default chrome page properties if the experience lacks them. [TEST] A chrome page property is a `sys_ux_page_property` row whose name starts with `chrome_`. It configures part of the app shell. The rows go into the application that the picker shows, not into the scope of the experience. [TEST]

The test found this by accident. A session opened Service Operations Workspace with TT10 Scoped Test selected. UI Builder then created this row. [TEST] [PDI]

| Field | Value |
|---|---|
| `sys_ux_page_property.sys_id` | `300ee07983b01310d6401665eeaad3ff` |
| `sys_ux_page_property.name` | `chrome_footer` |
| `sys_ux_page_property.type` | `json` |
| `sys_ux_page_property.page` | `aa881cad73c4301045216238edf6a716` (Service Operations Workspace, scope `sn_sow`) |
| `sys_scope` | `x_906694_tt10` (TT10 Scoped Test) |
| `sys_package` | TT10 Scoped Test |
| `sys_policy` | empty |
| `sys_created_by` | `admin` |
| Created | 2026-11-26 23:00:56 Denver time |

The default values that UI Builder writes are the same in every scope. [TEST]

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

That is the `chrome_footer` value. The `chrome_header` value follows. [TEST]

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

Both rows have `type` = `json`, `order` = `1000` and `sys_domain` = `global`. [TEST]

The consequences are these.

- A visit to the builder that only reads is not read-only. [TEST]
- The new row lands in the current update set of the selected application. [TEST]
- A developer can ship that row by accident. One Share application ships two `chrome_footer` rows for experiences it does not own: "CMDB Workspace" and "Adoption Services Builder". [SHARE]
- Service Operations Workspace now has 33 page properties in three scopes. [PDI]

Test UIBT-103 shows how the platform picks between two page properties with one name. [TEST] The scope does not decide. The field `sys_ux_page_property.order` does not decide. In 9 of 9 cases the row with the higher sys_id won: a Global row over a scoped row, and a scoped row over a Global row. So a stray `x_` row does take effect when its sys_id is higher than the sys_id of the real row. [TEST]
The test did not touch the Service Operations Workspace rows. Compare the two sys_ids to know which `chrome_footer` row is live there. [UNSURE]

The test also confirmed the side effect for a generated experience. An experience with no page property row got `chrome_header` and `chrome_footer` on the first visit in UI Builder. UI Builder added no row when rows with an empty `unique_name` were there. [TEST]

`sys_ux_page_property` allows this by its table flags: other scopes may create and update rows but not delete them. [PDI] Section 14.12 gives the flags. Out-of-box applications do the same thing on purpose: `sn_upgrade_mgmt` and `sn_notif_dashboard` own page properties on the `polaris_app_shell` registry. [PDI]

A record writer should take two lessons from this. Write the chrome page properties with the experience, so the builder has nothing to add. Never write a page property of a store workspace unless the change is intended. [SHARE]

## 14.12 Cross-scope access rules

### 14.12.1 sys_db_object flags on UX tables

`sys_db_object` is the table that holds one row per table. Its access fields say what scripts in other scopes may do to the table. [PDI]

| `sys_db_object` field | Label | Help text on the instance |
|---|---|---|
| `access` | Accessible from | Choices `public` ("All application scopes") and `package_private` ("This application scope only"). |
| `read_access` | Can read | "Allow other application scopes to run scripts that read data from this table" |
| `create_access` | Can create | "Allow other application scopes to run scripts that create data in this table" |
| `update_access` | Can update | "Allow other application scopes to run scripts that update data in this table" |
| `delete_access` | Can delete | "Allow other application scopes to run scripts that delete data from this table" |
| `alter_access` | Allow new fields | "Allow design time configuration of new fields on this table from other application scopes" |
| `ws_access` | Allow access to this table via web services | "Flag to determine if web service calls can be made to this table" |
| `caller_access` | Caller Access | Choices `1` ("Caller Tracking") and `2` ("Caller Restriction"). |
| `client_scripts_access` | Allow client scripts | The instance repeats the `alter_access` text here. |
| `actions_access` | Allow UI actions | "Allow design time configuration of UI actions on this table from other application scopes" |
| `configuration_access` | Allow configuration | "Allow design time configuration of this table from other application scopes" |
| `is_extendable` | Extensible | "Allow other tables to extend this table" |

Facts across all 157 UX tables: [PDI]

- `access` is empty on every table. Neither `public` nor `package_private` is stored. How the platform reads an empty value is not proven. [UNSURE]
- `caller_access` is empty on every table.
- `read_access` is `true` on 156 tables. The one `false` is `sys_ux_sitemap_definition`.
- `ws_access` is `true` on every table.
- `alter_access`, `client_scripts_access` and `configuration_access` are `false` on every table.
- `actions_access` is `true` on five tables only: `sys_ux_lib_component_attr`, `sys_ux_lib_picker_slot_var`, `sys_declarative_action_model_field`, `sys_declarative_action_payload_field` and `sys_ux_custom_content_root_elem`.
- `is_extendable` is `true` only on `sys_ux_data_broker`, `sys_ux_data_broker_simple`, `sys_declarative_action_assignment`, `sys_ux_widget`, `sys_ux_page_element` and `sys_ux_diagnostic_rule`.

The create, update and delete flags split the tables into groups. [PDI]

| Group | create | update | delete | Tables |
|---|---|---|---|---|
| Open to scripts of other scopes | true | true | true | 54 tables. They include `sys_ux_page_registry`, `sys_ux_app_config`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_macroponent`, `sys_ux_macroponent_variant`, `sys_ux_client_script`, `sys_ux_client_script_include`, `sys_ux_event`, `sys_ux_controller`, `sys_ux_applicability`, `sys_ux_theme`, `sys_ux_style`, `sys_ux_list`, `sys_ux_list_category`, `sys_ux_extension_point`, `sys_uib_toolbox_component`. |
| Create and update only | true | true | false | 2 tables. `sys_ux_page_property` is one. |
| Create only | true | false | false | 1 table. |
| Closed to scripts of other scopes | false | false | false | 100 tables. They include `sys_ux_data_broker` and its eight child tables, `sys_declarative_action_assignment`, `sys_declarative_action_definition`, `sys_declarative_action_group`, `sys_ux_lib_component`, `sys_ux_lib_source_script`, `sys_ux_lib_asset`, `sys_ux_app_property`, `sys_ux_list_menu_config`. |

Most UX tables themselves belong to scope `global`. [PDI] Fourteen belong to a store application scope. [PDI] For example, `sys_ux_list`, `sys_ux_list_category` and `sys_ux_my_list` belong to scope `sn_rec_list_menu_c`. [PDI] Others belong to `sn_uibtk_api` and `sn_ux_seo_sitemap`. [PDI]

These flags govern scripts that run in another scope. [PDI] They do not stop a row of the table from belonging to a non-Global scope. The row counts prove it: 1,555 scoped data brokers exist although `create_access` is `false`. [PDI] The same holds for 509 scoped declarative action assignments and 1,875 scoped `sys_ux_lib_component` rows. [PDI] The Fluent install also created a `sys_ux_data_broker_transform` row and a `sys_ux_list_menu_config` row in an `x_` scope with no error. [TEST]

Test UIBT-120 ran a scoped server script that inserts into a closed table. [TEST] A transform data broker in `x_906694_tt10`, and one in `x_906694_uibm_a`, tried two inserts.

| Target table | `create_access` | `canCreate()` | Result of `insert()` |
|---|---|---|---|
| `sys_ux_list_menu_config` | `false` | true | null. No error is thrown. No row exists. |
| `sys_ux_screen_type` | `true` | true | a sys_id. The row exists. |

So the platform refuses the insert without any message. A script must test the return value of `insert()`. `canCreate()` does not show the refusal. [TEST]

One more fact came from the same test. The two `sys_ux_screen_type` rows that the scoped scripts inserted have `sys_scope` = `sys_package` = `global`. They did not get the scope of the script. [TEST] So a row inserted by a scoped broker script lands in Global.

### 14.12.2 sys_scope_privilege

A `sys_scope_privilege` row records one cross-scope access of a script. [PDI]

| Field | Choices |
|---|---|
| `sys_scope_privilege.target_type` | `sys_db_object` (Table), `sys_script_include` (Script Include), `scriptable` (Scriptable) |
| `sys_scope_privilege.operation` | `read`, `write`, `create`, `delete`, `execute` (Execute API) |
| `sys_scope_privilege.status` | `allowed`, `requested`, `denied` |
| `sys_scope_privilege.source_scope`, `target_scope`, `target_name` | The scope that asks, the scope that owns the target, and the target name. |

All values are from the instance. [PDI]

27 rows on the instance target UX tables or UX script includes. [PDI] All have `status=allowed` and `target_scope=global`. [PDI]

| Source scope | Target | Type | Operation |
|---|---|---|---|
| `sn_ace` | `sys_ux_page_registry`, `sys_ux_app_route`, `sys_ux_screen_type`, `sys_ux_screen`, `sys_ux_macroponent`, `sys_ux_client_script` | `sys_db_object` | read |
| `sn_ace` | `sys_ux_page_property` | `sys_db_object` | create |
| `sn_nowassist_admin`, `sn_mid_admin_ws` | `sys_ux_data_broker_transform` | `sys_db_object` | read |
| `sn_analytics_tk` | `sys_ux_macroponent` | `sys_db_object` | read |
| `sn_km_center` | `sys_ux_registry_m2m_category` | `sys_db_object` | read, create, delete |
| `sn_workspace_sta_0` (source field empty) | `sys_ux_macroponent`, `sys_ux_page_property`, `sys_ux_page_registry`, `sys_ux_screen` | `sys_db_object` | read |
| `sn_workspace_sta_0`, `sn_portal_starte_0` | `UXStarterExperiencePostOperation` | `sys_script_include` | execute |
| `sn_portal_starte_0` (source field empty) | eight UX tables, including `sys_ux_applicability` and three broker child tables | `sys_db_object` | read |

No row targets writes to `sys_ux_data_broker`, any `sys_ux_lib_*` table or any `sys_declarative_action_*` table. [PDI]

Privilege rows come from server scripts, not from UX records. [SHARE] Share applications ship 52 such rows for UI Builder applications. [SHARE] They cover table reads, script include calls and scriptable APIs such as `GlideRecord.insert`. [SHARE] Pages that use only platform data resources ship no privilege row. [SHARE]

A scoped script cannot do everything. Forge IDE keeps one broker in a Global child set, because its script calls `gs.setCurrentApplicationId(appSysId)`. [SHARE] The scoped page binds that Global broker by `sys_id`. [SHARE]

The three cases at install time: [TEST]

| Case | `sys_scope_privilege` rows after a Fluent install | `runtime_access_tracking` |
|---|---|---|
| B | 0 | `permissive` |
| C | 0 | `permissive` |

Test UIBT-120 ran broker scripts in four scopes and then counted the rows. [TEST] No application had a row before the test.

| Source scope | `runtime_access_tracking` | `sys_scope_privilege` rows after the first page load |
|---|---|---|
| `x_906694_uibm_a` | `permissive` | 7, all with `status` = `allowed` |
| `x_906694_tt10` | empty | 0. The scripts ran the same way. |
| named global application (case B) | `permissive` | 0 |
| Global | not applicable | 0 |

The 7 rows are: read on `incident`, `sys_ux_list`, `sys_ux_list_menu_config` and `sys_ux_screen_type`; create on `sys_ux_screen_type`; execute on `GlideRecord.setValue` and `GlideRecord.insert`. No row exists for create on `sys_ux_list_menu_config`, the refused insert. [TEST] So `permissive` tracking makes the rows at the first run. An empty tracking value makes none. Case B makes none, as expected for the scope string `global`. [TEST]

A Global broker read `sys_ux_list`, a table of the scope `sn_rec_list_menu_c`, with no check and no privilege row. [TEST] `gs.getCurrentScopeName()` returns `rhino.global` in a true Global broker and in a case B broker. [TEST]

An older test application on the instance shows what tracking creates. `x_906694_tt11` has 6 rows made by `system`, for example `sc_task` create and `ScopedGlideElement` execute. [PDI]

**The row of the platform and the row of a package exclude each other.** [TEST AD2027] The table has a unique index. When the platform has made a row, an install cannot insert the same right with another sys_id. The install says that it is completed, and only its log has the failed INSERT. Chapter 13, section 13.10.5, has the way out. A script that follows a reference with a dot makes a `ScopedGlideElement` row.

Videos report the visible effect. A server-side UI action in a scoped workspace showed several application-scope privilege messages when clicked. [VID 9Kldo72QG4I 2:30] Workspace generation in App Engine Studio shows "cross-scope app privileges" messages. [VID -jd7_dDKKxU 14:27]

### 14.12.3 Client script include access

A client script include is a `sys_ux_client_script_include` row. It holds client code that several client scripts can import. It is the one UX record type with its own cross-scope switch. [PDI]

| Field | Type | Choices | Counts |
|---|---|---|---|
| `sys_ux_client_script_include.access` | string(40), label "Accessible from" | `public` = "All application scopes"; `package_private` = "This application scope only" | 146 `package_private`, 70 `public` [PDI] |

Examples: `sn_sow_record.NACMUtils` is `public`. `sn_now_list_common.ListControllerUtils` is `package_private`. `global.MICDetailPageController` is `package_private`. [PDI]

A client script imports an include by its `api_name`: [PDI] [GH]

```javascript
const aceUtils = imports["sn_ace.ACEClientScriptUtils"](api, helpers);
```

The dictionary default of `sys_ux_client_script_include.access` is `package_private`, and the field is mandatory. [PDI]

Our Fluent rows are `package_private` in both cases. [TEST] The CodeNow include `global.CodeNowUtils` is `package_private` too. [SHARE] A CodeNow client script imports it as `imports["global.CodeNowUtils"]()`. [SHARE] Both rows sit in the same case B application, so this import does not answer the questions below.

| Case | `sys_id` | `api_name` | `access` | `sys_scope` |
|---|---|---|---|---|
| B | `a651b63040714de8874ad4bbe62ed315` | `global.UIBMProbeInclude` | `package_private` | `e50fc91ae89342c9bb1e4b6cf36f6751` |
| C | `4be6c335d3d94bebb20718f3a3232215` | `x_906694_uibm_a.UIBMProbeInclude` | `package_private` | `6388e0404f5e45199962da3ba184869c` |

Tests UIBT-116 and UIBT-120 answered both open questions for the user `admin`. [TEST]

- A `package_private` include is NOT blocked when a client script of another scope imports it. The test imported across five borders: `x_` to `x_`, `x_` to Global, case B to Global, case B to `x_`, and a store scope to `x_`. Every import worked. The store include was `sn_now_list_common.ListControllerUtils`. [TEST]
- True Global scripts import a case B include. `x_` scripts import it too. So the question of scope string or scope id does not arise. [TEST]
- The update set preview refused nothing. A cross-scope value in `sys_ux_client_script.includes` gave no preview problem. [TEST]
- So `sys_ux_client_script_include.access` did not act as a run-time gate for `admin`. Test UIBT-200 opened the cross-scope pages as a user with `canvas_user` and no `admin` role. [TEST] The pages opened and their data brokers ran, also the one with `private` = true. The buttons that call the includes were not clicked. So the import by such a user is still open. [UNSURE]

The test also showed how the platform fills `imports`. [TEST]

- `imports` is filled for the whole page, not for each script. A script with an empty `includes` field gets an include that another script of the page lists.
- On a page where no script lists an include, `imports` has no entry. The scripts of the test page `g2` did not reach `api.setState`. No message showed and the console stayed empty.
- So a generator must list each include in `includes` of at least one client script of the page. Listing it on the script that uses it is the safe form.

### 14.12.4 Data broker flags

`sys_ux_data_broker.private` is a boolean. Its hint says: "Mark private to keep hidden from selection menus". [PDI] 79 of 1,765 brokers are private. [PDI] By its hint the flag controls the picker, not cross-scope access. [PDI] Test UIBT-120 confirms it. A page in `x_906694_uibm_a` and a page in Global bound a `private` = `true` broker of `x_906694_tt10` by sys_id. The broker ran on both pages: "TT10 private=true broker ran in scope x_906694_tt10". The preview gave no problem for the cross-scope broker id in `data`. [TEST] So `private` is a picker flag only. It is not an access gate. All runs were as `admin`. [TEST]

Data brokers have their own ACL type, `ux_data_broker`. Share files ship one such ACL with each custom transform or REST broker. [SHARE] Chapter 15 covers these ACLs.

### 14.12.5 What scope switching means for a developer

Videos show the daily effects of these rules.

- A record opened read-only in a workspace because the session was in the developer's own scope. Global made it editable. [VID bx6uWNXLmRU 2:26]
- The Polaris system properties are Global records and are read-only from another scope. [VID _l_HTDZ9Hc0 3:16]
- A theme made in a custom scope failed to update related Global records. The speaker switched to Global and did it again. [VID AFYdrWNdE30 18:05]
- A related list has no New button when the parent record is in another scope. [VID 3-pot4CTH1Q 2:24] [VID C8KDDHUvNO8 3:55]
- A list category and its lists should be in the same scope as the workspace. [VID 8VvQZMAS0tE 5:26] The instance agrees in part: a list always shares its category's scope. [PDI]
- Scoped scripts in declarative actions accept newer JavaScript syntax. [VID ktoBZ_GBg3I 77:41] Our scoped rows have `js_level` = `es_latest` and Global has `traditional`. [TEST]

- Theme Builder themes live in the Theme Builder scope. Out-of-box themes are read-only from Global. [VID BXSbZBA_5yo 6:30]
- The declarative action form has an Application field that sets the scope of the action. [VID 48J1b8YC8Uk 0:20]
- A developer created a data broker with Application = Global on a `u_` table. [VID oESouYJgOcE 1:20]
- An import of an application repository conflicts when the instance already has the same scope installed. [VID 5FiBPnuB-Vc 8:26]
- A custom component deploy creates its own scoped application for each component. [VID CdFnaYehZPQ 42:46] Chapter 12 covers the scope rules for custom components.

A community method copies shell records into an application scope by hand. The developer pastes the application `sys_id` into the Application field and uses "Insert and Stay". [VID 47FcXL8MEJw 0:02] This works because `sys_scope` is a plain reference. [PDI]

## 14.13 Protection policy

`sys_metadata.sys_policy` is the protection policy of a row. Its choices are `read` ("Read-only") and `protected` ("Protected"). [PDI] The field is a plain string, not a checked choice. Five `sys_ux_client_script` rows hold bad values: `true` on four rows, and `read ` with a space on one. [PDI]

| Table | Rows | empty | `read` | `protected` |
|---|---|---|---|---|
| `sys_ux_client_script` | 12258 | 10417 | 1803 | 33 |
| `sys_ux_macroponent` | 3732 | 3169 | 561 | 2 |
| `sys_ux_data_broker` | 1765 | 1494 | 264 | 7 |
| `sys_ux_screen` | 1926 | 1692 | 232 | 2 |
| `sys_ux_app_route` | 1985 | 1781 | 202 | 2 |
| `sys_ux_event` | 4507 | 4115 | 390 | 2 |
| `sys_ux_page_registry` | 150 | 116 | 34 | 0 |
| `sys_ux_lib_asset` | 19971 | 3 | 19968 | 0 |
| `sys_ux_lib_component` | 1879 | 1879 | 0 | 0 |

All counts are from the instance. [PDI]

How the three cases use the field:

- Case A: Global rows can have a policy. 39 Global data brokers are `read`, and 4 are `protected`. [PDI] The 20 unpackaged Global `sys_ux_lib_asset` rows are `read`. [PDI]
- Case B: all 35 rows of the Fluent application have an empty policy. [TEST]
- Case C, customer: all rows from our tests have an empty policy. [TEST]
- Case C, store: a few applications use `read` heavily, for example `sn_vsc` and `sn_cmdb_ws`. [PDI] `protected` is rare and sits mostly in `sn_catalog_builder`. [PDI]

The documentation says UI Builder notifies you when you try to change a protected record. [DOC]

Shipped script includes often come in pairs. One class with an `SNC` suffix is read-only, and an editable class extends it. Developers override in the editable class. [VID NjvDtO5U8X0 45:36]

## 14.14 Comparison of the three cases

| Topic | Case A: true Global | Case B: named app in global scope | Case C: `x_` scoped app |
|---|---|---|---|
| Application row | `sys_scope`, `sys_id` = `global` [PDI] | `sys_app`, 32-hex `sys_id` [TEST] | `sys_app`, 32-hex `sys_id` [TEST] |
| Scope string | `global` [PDI] | `global` [TEST] | `x_<vendor>_<app>`, at most 18 characters [TEST] [SDK] |
| `sys_scope` on UX rows | `global` [TEST] | the application id [TEST] | the application id [TEST] |
| `sys_package` on UX rows | `global` when made by hand; a plugin when shipped [TEST] [PDI] | the application id [TEST] [SHARE]; `global` in one repository [GH] | the application id [TEST] [GH] |
| URL prefix | `/now/<path>` [TEST] | `/now/<path>` [TEST] | `/x/<vendor>/<path>` [TEST] |
| Route ACL name | `now.<path>.*` [TEST] | `now.<path>.*` in one repository [GH]; the business rule gives the same [PDI] | `x.<vendor>.<path>.*` [TEST] [GH]; `now.<path>.*` for `x_sn_` and `x_snc_` by the business rule [PDI] [UNSURE] |
| `api_name` prefix | `global.` [PDI] | `global.` [TEST] | `x_<vendor>_<app>.` [TEST] |
| `unique_name` first part | `global` [TEST] | `global` from the business rule (test UIBT-116) [TEST]; the application `sys_id` in two files [SHARE] [GH] | the scope string [TEST] [GH] |
| Custom table prefix | `u_` [SDK] | `u_` [SDK] | the scope string plus `_` [SDK] |
| Custom column prefix on Global tables | `u_` (owner's notes) | `u_` (owner's notes) | the scope prefix [SDK] |
| Shared name space | With case B [TEST] | With case A [TEST] | Its own; the URL is shared per vendor [TEST] |
| Update set for UI Builder edits | Default set of Global [TEST] | not tested [UNSURE]. An update set commit makes a local set in the application (test UIBT-116). [TEST] | Default set of the application [TEST] |
| Update set on Fluent install | not applicable | none [TEST]; a batch set in the owner's notes | none [TEST] |
| `sys_remote_update_set.application` | `global` [SHARE] | the application id [SHARE] | the application id [SHARE] |
| `sys_remote_update_set.application_scope` | `global` [SHARE] | `global` [SHARE] | the scope string [SHARE] |
| Application picker entry | Global [TEST] | Its own entry [PDI] (section 14.8.1). UI Builder shows the experience of test UIBT-03 with the application scope "UIBM Scope Test B GlobalApp". [TEST] UIBT-03 | Its own entry [TEST] |
| `js_level` of the application row | `traditional` [TEST] | `es_latest` [TEST]; `helsinki_es5` in one repository [GH] | `es_latest` [TEST] [GH] |
| `runtime_access_tracking` | empty [TEST] | `permissive` [TEST] | `permissive` [TEST] |
| `sys_scope_privilege` rows at install | none seen | 0 [TEST] | 0 [TEST] |
| Fluent `packageResolverVersion` | not applicable | `2.0.0` [TEST] [SDK] | `1.0.0` [TEST] |
| One record that owns all rows | No [TEST] | Yes, the `sys_app` row [TEST] | Yes, the `sys_app` row [TEST] |
| Protection policy on our rows | empty [TEST] | empty [TEST] | empty [TEST] |
| Custom component deploy target | not allowed by the name rules [NPM] | not allowed by the name rules [NPM] | Yes. Use a scope of its own. [NPM] |
| Out-of-box use | 24 plugin experiences, the framework base [PDI] | none on the instance [PDI] | almost all content [PDI] |

## 14.15 Decision guide

![Which case to pick](../diagrams/ch14-decision.svg)

The guide below gives the reason for each choice and its evidence.

1. **You change a shipped experience.** Work in the scope of the shipped record. UI Builder makes the page read-only in any other scope. [DOC] [VID _-SpcwCjVpU 46:49] One workspace can need several scopes. [VID UIpIx6n_uyg 25:10] Use one update set per scope and batch them. [VID UIpIx6n_uyg 25:10]
2. **You build a new experience with its own tables.** Pick case C. Speakers recommend a scoped application for every new workspace. [VID rYC-uvFaa_8 18:43] One scope for the whole application keeps every record editable. [VID jFENqplU9bE 17:57] Accept the `/x/<vendor>/` URL prefix. [TEST]
3. **You need global names.** Pick case B when the tables must be `u_` tables, or the URL must start with `/now/`. [TEST] [SDK] Case B still gives one application record that owns every row. [TEST] Use `scope` `"global"` with a 32-hex `scopeId`. [TEST]
4. **You make a small change with no application record.** Case A works. UI Builder creates experiences in Global with no warning. [TEST] Several demos do this. [VID Y8gfGxmj-zM 4:01] [VID 2gp_fgKEWcc 2:00] The rows then have `sys_package` = `global`, and no application record groups them. [TEST]

Things to check before you choose case B:

- The `api_name` name space is shared with true Global. [TEST]
- Custom columns need the `u_` prefix. (Owner's notes.)
- The `unique_name` of a page property starts with the application `sys_id` in the two files we have. [SHARE] [GH]
- Several runtime rules are untested for case B. Section 14.17 lists them.

Things to check before you choose case C:

- The URL has the vendor code, not the application name. [TEST]
- Two applications of one vendor share one URL prefix. [TEST]
- Server scripts that touch other scopes create `sys_scope_privilege` rows. [SHARE]
- A Global helper may be needed for calls that a scoped script cannot make. [SHARE]
- Custom components need a second scope. `deploy --force` can delete pages in the scope it targets (section 14.3.5). [NPM] [TEST]
- An `x_sn_` or `x_snc_` scope may get a `now.` route ACL name (section 14.5.2). [PDI] [UNSURE]

In every case, check the application picker before you open UI Builder. [VID TyFm1DI_8qE 0:05] Opening an experience can write page properties into the selected application. [TEST]

## 14.16 What a record writer must set per case

This section lists the values that a tool must write when it produces UX records as text. A transpiler is such a tool.

| Value | Case A | Case B | Case C | Evidence |
|---|---|---|---|---|
| `sys_scope` on each row | `global` | the application `sys_id` | the application `sys_id` | [TEST] [SHARE] |
| `sys_package` on each row | `global` | the application `sys_id`. One repository has `global` here. | the application `sys_id` | [TEST] [SHARE] [GH] |
| `sys_update_name` | `<table>_<sys_id>` | same | same | [TEST] |
| Route ACL `sys_security_acl.name` | `now.<path>.*` | `now.<path>.*` | `x.<vendor>.<path>.*`. For `x_sn_` and `x_snc_`, test first. | [TEST] [SHARE] [GH] [PDI] |
| `sys_security_acl.type` | `b9eb8a1b873303002941b53046cb1234` | same | same | [TEST] [SHARE] |
| `api_name` on brokers | `global.<name>` | `global.<name>`. A Table API insert computed `global.UIBM T116 Auto` (test UIBT-116). The name must not exist in true Global. | `<scope string>.<name>` | [PDI] [SHARE] [TEST] |
| `sys_ux_page_property.unique_name` | `global.<registry id>.root.global.<name>` | `global.<registry id>.root.global.<name>` is what the business rule writes (test UIBT-116). Two files have `<app sys_id>.<registry id>.root.global.<name>`. | `<scope string>.<registry id>.root.global.<name>` | [TEST] [SHARE] [GH] |
| `sys_remote_update_set.application` | `global` | the application `sys_id` | the application `sys_id` | [SHARE] |
| `sys_remote_update_set.application_scope` | `global` | `global` | the scope string | [SHARE] |
| Stock ids that are the same in all cases | `Page Template` `19be392623033300f4b4c50947bf65ba`; `Workspace App Shell` `c276387cc331101080d6d3658940ddd2`; `parent_app` `c86a62e2c7022010099a308dc7c26022` | same | same | [TEST] |

Two rules apply in every case.

- Write `api_name` and `unique_name` in the source. The business rules that fill them did not run on an application install. [TEST] They did not act on an update set commit either. Both fields stayed empty. [TEST] Test UIBT-116 gives the list for a commit. A read after a commit shows `sys_ux_client_script_include.api_name` and `sys_ux_applicability.api_name`. Test UIBT-226 showed that both are calculated and not stored (section 14.7). [TEST] A commit does not fill `sys_ux_data_broker*.api_name` and not `sys_ux_page_property.unique_name`. [TEST] So write `api_name` on every include too.
- Check on the target that no other row has the `api_name` of a broker or an include. The database has a unique index on `sys_ux_data_broker.api_name` and on `sys_ux_client_script_include.api_name`. A commit drops the second row and still says "committed" (test UIBT-116, section 14.7). [TEST] A Fluent install drops it and still says "Installation completed"; read `syslog` (test UIBT-226). [TEST] Case A and case B share the prefix `global.`, so they clash first.
- After a commit, read `sys_update_set_log` of the local update set for rows with the status Error. [TEST]
- Write every field in an update set payload. A commit applies no dictionary default (test UIBT-104). [TEST] Without the `active` elements the experience shows "Page not found".
- Check that the `path` is free before you write an update set. A commit does not run "Enforce unique URL path" (test UIBT-104). [TEST]
- Rename the route ACL yourself when an update set changes a `route_type`. A commit does not run "Update Ux Route ACLs". A Table API update does (test UIBT-104). [TEST]
- Never write two page properties with one name. `order` breaks no tie, and the higher sys_id wins (test UIBT-103). [TEST]
- Write the default `chrome_header` and `chrome_footer` page properties with the experience. Otherwise UI Builder adds them later in the scope of whoever opens it. [TEST]
- Write the route ACL and its `sys_security_acl_role` rows with the experience. UI Builder made them in every hand-built example. [TEST] [GH] The Fluent `Workspace()` call made none. [TEST] Use the role `canvas_user` (`8536f54bc713330072b211d4d8c26080`) unless the request names other roles. [GH]

For case B, prefer `sys_package` = the application `sys_id`. The Fluent test and CodeNow use that value. [TEST] [SHARE] The `global` value comes from one repository whose history is not clear. [GH] [UNSURE]

For a case B or case C target, the update set must also carry or assume the `sys_app` row. Share authors of scoped components tell users to create a new scoped application first. Users then replace the application `sys_id` and the scope name in the XML before import. [SHARE]

The JSON inside page records does not change with scope. The `layout`, `form_factors` and `macroponent_config` values matched between case A and case C. [TEST] Scope strings do appear inside JSON where it names an event, as in `x_104095_dashboa_0.MY_TASKS_APPROVE`. [SHARE] [GH]

## 14.17 What stays UNSURE

### Case A

- Whether a Global client script or broker script meets any cross-scope check when it touches scoped tables. ANSWERED in part [TEST]: a Global broker read `sys_ux_list`, a table of the scope `sn_rec_list_menu_c`, with no check and no `sys_scope_privilege` row (test UIBT-120). No custom `x_` table exists on the instance, and no write was tried. [UNSURE]
- How the platform reads an empty `sys_db_object.access`. [UNSURE]

### Case B

- ANSWERED [PDI]: the application picker lists the named application apart from Global (section 14.8.1).
- Whether UI Builder edits the experiences of the named application. [UNSURE] UI Builder opens such an experience and shows the application as its scope (test UIBT-03). [TEST] An edit and a Save are not tested.
- What UI Builder writes with a case B application selected: the route ACL name, the `sys_package` value and the update set. One repository shows `now.demo.*`, but its records may come from Global. [GH] [UNSURE]
- Whether `unique_name` always starts with the application `sys_id`. One Share file and one GitLab repository show it. ANSWERED in part [TEST]: no. The business rule writes `global.<registry sys_id>.root.global.<name>` for a Table API insert in a case B application. A commit leaves an omitted `unique_name` empty (test UIBT-116, section 14.6.3). Which writer made the sys_id form is not known. UI Builder with a case B application selected was not tested. [UNSURE]
- Why one case B repository has `sys_package` = `global` on every record. A move of the records from Global is one reading. [UNSURE]
- Whether a data broker made in UI Builder gets `api_name` `global.<name>`. A Table API insert in case B gets `global.<name>` (test UIBT-116). [TEST] UI Builder itself was not tested. [UNSURE]
- ANSWERED [TEST]: a case B row and a true Global row cannot have the same `api_name` on `sys_ux_data_broker*` and `sys_ux_client_script_include`. The database has a unique index. The Table API answers 403. An update set commit drops the second row and still says "committed" (test UIBT-116, section 14.7). A Fluent install drops it too (test UIBT-226). The older text said that `sys_ux_applicability` has no such index. The dictionary says `unique` = `true`; two audiences can share a shown name because their stored columns are empty (test UIBT-226).
- ANSWERED [TEST] for `admin`: `package_private` does not separate the application from true Global. True Global scripts and `x_` scripts import a case B include (tests UIBT-116 and UIBT-120, section 14.12.3). For a user without the admin role the pages open (test UIBT-200). The include buttons were not clicked. [UNSURE]
- ANSWERED [TEST]: runtime tracking created no `sys_scope_privilege` row for a case B application with `permissive` tracking (test UIBT-120, section 14.12.2).
- ANSWERED [TEST]: UI Builder shows Roles "canvas_user" for a case B experience with the route ACL `now.<path>.*` (test UIBT-116, section 14.5.2). The run-time check for a user without the admin role was not run. [UNSURE]
- ANSWERED [TEST]: a case B update set imports like the other cases (test UIBT-116, section 14.9.3).
- Why `sys_app.source` is `global` in the Fluent application and a `sys_id` in the Share and GitLab applications. [UNSURE]
- Whether a Fluent install creates an update set. Our test and the owner's notes disagree. [UNSURE]
- The three owner's notes points (literal `scopeId` `"global"`, skipped non-`u_` columns, `require` failures) on the current SDK and release. [UNSURE]

### Case C

- The URL prefix for vendor prefixes other than a numeric company code and `sn_`. [UNSURE]
- Which route ACL prefix an `x_snc_` scope gets on a current release. The business rule gives `now`. One Share file has `x.snc`. [UNSURE]
- Why one route ACL has the number `447499`, which is not in its scope string. [UNSURE]
- Closed: `deploy --force` of a custom component deletes other `sys_ux_macroponent` rows in the same scope. A test deleted a decoy row of category `page`, and later a live page variant. [TEST]
- ANSWERED [TEST] by test UIBT-155: two component projects with one tag in two scopes do not overwrite each other's rows. The inserts of the second deploy fail with 403. But the second bundle takes over the tag at run time through a new `sys_ux_lib_component_m2m_asset` row (section 14.7).
- ANSWERED [TEST] for a Global experience with no route ACL. A user without the admin role needs `canvas_user` or one of three App Engine Studio roles to open it. The two `ux_route` ACLs named `*` decide (test UIBT-09, section 14.5.2). A case B or case C experience is not tested with such a user. [UNSURE]
- ANSWERED [TEST]: of two page properties with one name, the row with the higher sys_id wins. Scope and `order` do not decide (test UIBT-103). Whether the `x_` `chrome_footer` row on Service Operations Workspace is the live one was not checked. Compare the two sys_ids. [UNSURE]
- Which scope the rows land in when a developer duplicates a store variant with an `x_` application selected. [UNSURE]
- ANSWERED [TEST]: a scoped server script cannot insert into a table with `create_access` = `false`. `insert()` returns null with no error (test UIBT-120, section 14.12.1).
- ANSWERED [TEST]: an `x_` broker script that reads a Global table creates `sys_scope_privilege` rows with `permissive` tracking, and none with an empty tracking value (test UIBT-120, section 14.12.2).
- ANSWERED [TEST] for `admin`: a page in one scope can bind a `private` = `true` broker of another scope by sys_id (test UIBT-120, section 14.12.4).
- ANSWERED [TEST] for `admin`: a `package_private` include is not blocked from another scope (test UIBT-120, section 14.12.3). For a user without the admin role the pages open (test UIBT-200). The include buttons were not clicked. [UNSURE]

### All cases

- Whether an empty broker `api_name` changes runtime behaviour. ANSWERED [TEST] for a page binding: a broker with an empty `api_name` runs on a page that binds it by sys_id (test UIBT-108). A call by API name from a script is not tested. [UNSURE] A broker with `api_name` set in the Fluent source runs on a page (test UIBT-81). [TEST] An empty `sys_ux_page_property.unique_name` did no harm at runtime or on a UI Builder visit (test UIBT-103). [TEST]
- ANSWERED [TEST]: the two business rules do not act on an update set commit. `api_name` and `unique_name` stayed empty. One field looked different: a read after a commit shows `sys_ux_applicability.api_name` (test UIBT-104). The value is calculated and not stored (test UIBT-226). [TEST]
- ANSWERED [TEST] for a commit: an update set commit does not run the business rule "Enforce unique URL path". Two experiences then share one `path`, and the row with the higher sys_id took the URL (test UIBT-104, section 14.7). The form and UI Builder cannot save two experiences with the same `path`. A Fluent install is not tested. [UNSURE]
- ANSWERED in part [TEST]: update sets capture a later Table API change of a row that a Fluent install created (test UIBT-83, section 14.9.2). A real Save in UI Builder is captured too (test UIBT-83, section 14.8.2). [TEST] A change in a form is not tested. [UNSURE]
- ANSWERED [TEST]: `sysparm_transaction_scope` puts Table API rows into a named application in global scope, and the session stays in Global (test UIBT-03, section 14.3.3).
- ANSWERED [TEST]: after a real Save in UI Builder on a page of an `x_` application, `now-sdk transform` brings the change back. A known row is edited in place. A new row becomes a `generated/other` file (test UIBT-83, sections 14.8.2 and 13.18.10).
- Why the current application of the session was `global` after "Edit in original scope" and Save in test UIBT-83. The documentation says the platform scope changes too. [UNSURE]
- Closed: the `global` part in `root.global` inside `unique_name` is the `sys_domain` value. [PDI] Chapter 18, section 18.7.5, shows the business rule.
- ANSWERED [TEST]: the UI Builder banner reads "Different application scope. The page is in TT10 Scoped Test." with the button "Edit in original scope" (section 14.8.2).
- Why the experience overview shows "Roles: No roles found" for scoped experiences that have a route ACL. Three scoped experiences show it: a hand-made one, a builder-made one and one from a Fluent install (test UIBT-80). [TEST] ANSWERED [TEST] by test UIBT-112. A code read gave the cause first (read-only case UIBT-136). The function `_getRolesForExperience` of `sn_uibtk_api.Experience` reads the roles with the query `name=now.<path with dots>.*`. An ACL named `x.<code>.<path>.*` never matches that query. [PDI] Test UIBT-112 confirms it from both sides. An `x_` scope experience with the working name shows "No roles found". One with the name `now.<path>.*`, which the run time ignores, shows the role. [TEST] Section 14.5.2 lists all cases.
- ANSWERED [PDI] (read-only case UIBT-136): the script include `sn_uibtk_api.Experience` writes the route ACL at create time, through the event `sn_uibtk_api.create.experience.acl`. It does not use the four steps of "Update Ux Route ACLs". Section 15.4.2 has the detail.
- Which release adds the `sys_claim` element to repository files. [UNSURE]

### Planned test

One follow-up test on dev435256 can close several items above. It has three steps.

1. Open the Fluent workspace, which has no route ACL, as a test user without the admin role.
2. Create an experience in UI Builder with the case B application selected.
3. Use Preview while impersonating the test user.

The test answers four questions. Who can open an experience with no route ACL? Which ACL name and URL does a case B experience get? Does the picker list the case B application apart from Global? Whose session does Preview use? The test needs a second test user, so the owner must approve it first. Chapter 18 lists the same questions.

Test UIBT-09 answered the first question on 2026-11-28, for a Global experience (section 14.5.2). [TEST] Steps 2 and 3 are still open.
