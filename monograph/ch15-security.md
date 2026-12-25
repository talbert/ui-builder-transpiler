# Chapter 15. Security: roles, ACLs and audiences

This chapter describes who can build pages and who can use them.
It names every record that controls access to a UI Builder experience.
An experience is one application that UI Builder makes, such as a workspace.
The test instance is dev435256, a personal developer instance (PDI).
Most counts in this chapter come from one reading of the PDI before our write tests.
Our tests added a few rows, so a new count can be slightly higher. The text names the places where this matters.

## 15.1 The five layers

Five layers decide what a user sees in an experience.
Each layer uses different records.

![The five security layers of a UI Builder page, with the tested rules for route ACL names and for the variant choice](../diagrams/ch15-layers.svg)

| # | Layer | Question | Records |
|---|---|---|---|
| 1 | Experience access | Can the user open this URL? | `sys_security_acl` with type `ux_route` or `ux_page`, and `sys_security_acl_role` |
| 2 | Variant choice | Which variant of the page does the user get? | `sys_ux_screen.order`, `sys_ux_screen.screen_condition`, `sys_ux_applicability`, `sys_ux_applicability_m2m_screen`, `sys_ux_screen_condition` |
| 3 | Data resource access | Can the user run this data resource? | `sys_security_acl` with type `ux_data_broker`, and `sys_security_acl_role` |
| 4 | Record access | Can the user read or write this record? | The usual table and field ACLs in `sys_security_acl` (type `record`) |
| 5 | Page content | Which parts of the page does the user see? | Hidden components, list audiences, action conditions, role keys inside page property JSON |

An access control list (ACL) is a record in `sys_security_acl` that allows or denies one operation.
A variant is one `sys_ux_screen` row; it is one version of a page.
An audience is one `sys_ux_applicability` row; it is a named set of users.
A data resource is a record that brings data to a page.
The table name for a data resource is `sys_ux_data_broker`, so this book also says "data broker".

A video speaker lists four of these layers: experience roles, audiences on variants, component visibility, and platform ACLs. [VID MM24xvPPTD8 0:50]
The same speaker says: "UI Builder never bypasses ACLs". [VID MM24xvPPTD8 0:50]
The speaker adds that a data resource without read access "will simply return nothing". [VID MM24xvPPTD8 3:45]

Six tests of 2026-11-28 with real logins of test users settle most rules of layers 1 to 3 (batch N: tests UIBT-106, 109, 112, 115, 128 and 142). [TEST] Three more tests of the same evening complete them (tests UIBT-200, UIBT-206 and UIBT-207). [TEST] The short form is this.

- **Layer 1.** One rule holds for every scope case. The user needs a role of the experience's own route ACL. With no own route ACL, the user needs a role of the `*` ACL, for example `canvas_user` (section 15.4.11).
- **Layer 1 protects the view, not the data.** A refused page still runs its data resources. The refusal is in the HTML document of the page URL, not in an API call. Table ACLs, field ACLs and data broker ACLs must protect the data (section 15.4.11).
- **Layer 2.** The platform drops inactive variants and variants whose audience the user is not in. Variants with a fitting `sys_ux_screen.screen_condition` come first. Then it takes the lowest `sys_ux_screen.order`, then the lowest `sys_ux_screen.sys_id` (section 15.6.8).
- **Layer 3.** An `execute` ACL with no role is open to every logged-in user. A guest gets 403. GraphQL and composite data brokers need no ACL (section 15.4.12).

The official documents describe security in a different way.
They say that security in UI Builder is "controlled through your application scope, domain separation, and protection policy settings". [DOC]
Section 15.14 covers those three settings.

## 15.2 Roles for building

A role is a `sys_user_role` row that the instance gives to a user.

### 15.2.1 Roles that the official documents name

| Role | What the official documents say | Evidence |
|---|---|---|
| `ui_builder_admin` | "The ui_builder_admin role is required to complete tasks in UI Builder." The documents name it on almost every UI Builder task: create an experience, a page, a variant, a data resource, a client script, an event handler, a page collection, a custom controller, a custom preset. They also name it for Theme Builder tasks. | [DOC] |
| `admin` | "The admin role provides access to all features and capabilities." The documents require `admin` for these tasks: add, edit or delete a controller; select, override or reset a component preset; disable preset event mappings; create a page from a legacy template; add audiences; popovers; custom style classes and rules; viewport-enabled tabs; all declarative action tasks; raw theme records; Unified Navigation menus. | [DOC] |
| `workspace_admin` | "Role required: workspace_admin or ui_builder_admin" on the page template property pages and on many component setup pages. | [DOC] |
| `ui_interaction_admin` | "Provides full CRUD permissions and is inherited by admin and ui_builder_admin." | [DOC] |
| `ui_interaction_developer` | "Provides permissions to create, read, and update but not to delete UI interactions or their inputs." | [DOC] |
| `sn_app_eng_studio.user` or `delegated_developer` | Required for Workspace Builder in App Engine Studio. | [DOC] |

Note one point in that table.
The documents require `admin`, not `ui_builder_admin`, to add audiences. [DOC]

A delegated developer is a user who can develop in one application only.
The documents say that an application admin or a system admin can delegate development "at the UI Builder application level". [DOC]

### 15.2.2 Roles on the instance

The PDI holds these builder roles in `sys_user_role`.

| `sys_user_role.name` | Scope | `sys_user_role.description` | Evidence |
|---|---|---|---|
| `ui_builder_admin` | `global` | "May use the UI Builder APIs to create, update, read, and delete UX Pages" | [PDI] |
| `uxframework_designer` | `global` | "Has write access to UX Page and UX Page Element records, for desigining UIs" (spelling as stored) | [PDI] |
| `uxframework_user` | `global` | "May browse and select from the library of UX Component records, so they can set a Component reference field on any other table they have update access to" | [PDI] |
| `workspace_admin` | `global` | (empty) | [PDI] |
| `workspace_user` | `global` | (empty) | [PDI] |
| `workspace_list_admin` | `global` | "Can manage workspace lists and categories". `sys_user_role.elevated_privilege` is `true`. | [PDI] |
| `agent_workspace_user` | `global` | "Users of the Agent Workspace application, may navigate to the URL for that application" | [PDI] |
| `ux_widget_admin` | `global` | "Admin previlages for UX Widgets" (spelling as stored) | [PDI] |
| `ux_widget_editor`, `ux_widget_read` | `global` | (empty) | [PDI] |
| `playbook_experience.admin` | `global` | "Role required to configure tables used to render the Playbook Experience." | [PDI] |
| `sn_uib_collab.user`, `sn_uib_collab.sn_uib_collab_admin`, `sn_uib_notify.sn_uib_notify_admin`, `sn_uib_dyn_rel_rec.admin` | scoped | Roles of UI Builder add-on applications | [PDI] |
| `canvas_user` | `sn_canvas_core` | "User role for Canvas Core Application" | [PDI] |
| `ui_interaction_admin` | `global` | "UI Interaction admin, has full CRUD access" | [PDI] |
| `ui_interaction_developer` | `global` | "Developer for UI interactions, do not have delete access for UI interactions. This role has scripting access." | [PDI] |

A role can contain other roles.
The table `sys_user_role_contains` holds these links.
On the PDI, `ui_builder_admin` contains three roles: `canvas_user`, `workspace_admin` and `ui_interaction_admin`. [PDI]
So a user with `ui_builder_admin` passes every check that asks for `canvas_user`.

### 15.2.3 What the videos say about builder roles

- One video description names `ui_builder_admin` as the role to build in UI Builder. [VID DmxfEcrPm64 description]
- Another description names `ui_builder_admin`, `workspace_admin` and `admin`. [VID 0XO_ZtIeJy0 description]
- Theme Builder is for `admin` only, by two videos. [VID LoPLYSLVquM 28:50] [VID ATFPf9Kpej4 35:36]
- The official documents name `ui_builder_admin` for Theme Builder tasks. [DOC] The sources disagree on this point.
- On the PDI, the route ACL `now.theme-builder.*` asks for the role `ui_builder_admin`. [PDI] This supports the official documents.
- Older videos name four workspace roles: `workspace_admin`, `workspace_list_admin`, `agent_workspace_user` and `workspace_user`. [VID guj2-HNVdq0 20:46] [VID uOColSl0aW4 4:55] All four exist on the PDI. [PDI]
- Guided App Creator requires at least one role for a new application. [VID M1lsoidXHzw 51:08]
- A user "with UI Builder roles" converts a dashboard into a UI Builder page. [VID UIpIx6n_uyg 29:48]
- Technical dashboards need the UI Builder administrator role. [VID D_1qP3bbP34 5:41]
- The Service Operations Workspace (SOW) Admin Center needs the role `admin`. [VID aGZ40_4sNGE 0:00]
- The scope picker and the update set picker in Unified Navigation are for admins only. [VID T2XZKhKI3EI 0:46]
- To create an ACL, a user must elevate to the role `security_admin`. [VID 4IXL7Ki2oxI 5:48]
- To impersonate a user, a user needs `admin` or the impersonator role. [VID _V2jegw6cmU 12:06]

### 15.2.4 The builder guards itself with UX ACLs

UI Builder is itself an experience.
The PDI holds two experience records with the title "UI Builder". [PDI]
One has the path `build/ui`. It uses the older page model. [PDI]
The other has the path `builder/ui`. [PDI]
Their ACLs show how ServiceNow protects a builder.

| `sys_security_acl.type` | `sys_security_acl.name` | How it decides | Evidence |
|---|---|---|---|
| `ux_page` | `now.build.ui` | One row has the script `answer = UIBScriptables.isDDUserWithUIBuilderPermission();`. A second row has a role. The role count for `ui_builder_admin` on `ux_page` ACLs is 1. | [PDI] |
| `ux_route` | `now.build.ui.*` | A role row for `ui_builder_admin`. | [PDI] |
| `ux_route` | `now.builder.ui.*` | No role row. The script is `answer = gs.hasRole('ui_builder_admin') \|\| UIBScriptables.isDDUserWithUIBuilderPermission();`. | [PDI] |
| `ux_route` | `now.theme-builder.*` and `now.performance-analyzer.*` | A role row for `ui_builder_admin`. So this role is on 3 `ux_route` ACLs. The `now.performance-analyzer.*` row is a `deny` row. | [PDI] |
| `ux_data_broker` | 3 rows in the scopes `sn_ui_builder` and `sn_uibtk_api` | `sys_security_acl.security_attribute` is `isUIBuilderUser`. | [PDI] |

## 15.3 Roles for using an experience

### 15.3.1 The Roles field in the create dialog

The Create experience dialog has a **Roles** field.

![The Create experience dialog with the Roles field](../images/10-create-experience-dialog.jpg)

- The roles decide which users can open the experience. [VID jPsoEgePh_I 4:52] [VID Y8gfGxmj-zM 2:25]
- "Only users with these assigned roles can access the experience"; an admin can open it anyway. [VID O9wzfnGujvY 8:05] Test UIBT-09 saw both parts on dev435256 (15.4.9). [TEST]
- An experience with no route ACL of its own is not open to every user. The user needs a role of the two `*` ACLs, for example `canvas_user`. Test UIBT-09 proved it on UI Builder 30.1.12 on dev435256 (15.4.9). [TEST] One video says that every user can open an experience with an empty Roles field. It may describe an older version or a slip. [VID -pQM1DT5sV8 0:31] The test did not use the dialog with an empty Roles field. Test UIBS-11 ran the dialog with an empty Roles field three times, in Global. [TEST] The dialog still made the ACL `now.<path>.*` each time, with no `sys_security_acl_role` row. So an empty Roles field does not mean "no ACL". On one of the three ACLs (Portal App Shell) the platform then set `advanced` = `true`, with this script: `answer = gs.getSession().isLoggedIn(); if (!answer) { answer = gs.getProperty('glide.security.allow_unauth_roleless_acl', false); }`. The two other ACLs stayed plain, also 6 minutes later. Why only one changed is not known. [UNSURE] Test UIBT-200 opened four such experiences with real logins. [TEST] A logged-in user with no role passed the route check. The screen showed a "Page not found" text, not "Access Denied". These experiences have no `home` page. A user with `canvas_user` got the same result. A guest went to `/session_timeout.do`, the way to the login page. So an experience that Create made with an empty Roles field is open to every logged-in user, also to one with no role. The scripted `isLoggedIn()` ACL explains it.
- The dialog offers `canvas_user` as the default role. [TEST] [VID TyFm1DI_8qE 0:05]
- A builder-made experience gets its route ACL from this dialog. Test B1-16 pressed **Create** in UI Builder 30.1.12 for a Global experience with the path `uibm-s16`. [TEST] The user `system` wrote one `sys_security_acl` row `now.uibm-s16.*` (`type` = `ux_route`, `operation` = `read`) 9 seconds later, and one `sys_security_acl_role` row for `canvas_user`. In the Experience settings, Roles is read-only. The link "Open access controls" opens the ACL list with the query `name=now.uibm-s16.*`.
- The create page dialog writes no ACL (test UIBS-03, section 15.9). [TEST]
- The Workspaces menu lists only the workspaces that the user can open. [VID JX8QJmrCX6A 4:35] Test UIBT-11 saw this: the user `uibm.roletest` did not see four product workspaces that `admin` sees. [TEST]
- App Engine Studio asks which roles get access when it makes a workspace. A developer can add roles later through ACLs. [VID svsT5rco43Q 38:15]
- A newer experience view in UI Builder shows the roles that the experience requires. [VID jK1PO0mlar4 27:15]
- Workspace Builder asks you to "Add user roles" if "the workspace is missing an Access Control List (ACL)". [DOC]
- A newer dialog reports that it made basic access controls on Create. [VID hQPiCLRBzz0 0:00]

The experience record has no roles field.
Neither `sys_ux_page_registry` nor `sys_ux_app_config` stores the roles. [TEST]
UI Builder stores them as an ACL. Section 15.3.3 shows the records.

### 15.3.2 The role `canvas_user`

`canvas_user` is the most common role on `ux_route` ACLs: 23 shipped role rows on the PDI. [PDI]
Our two test experiences added 2 more, so the count is now 25. [PDI] [TEST]
It lives in the scope `sn_canvas_core`. [PDI]
`canvas_user` is also the role of one of the two `ux_route` ACLs with the name `*`. So it opens every experience that has no route ACL of its own (test UIBT-09, 15.4.9). [TEST]

Many product roles contain `canvas_user`.
On the PDI these roles contain it: `ui_builder_admin`, `asset`, `knowledge`, `model_manager`, `inventory_user`, `inventory_admin`, `contract_manager`, `sn_cmdb_user`, `sn_sow.sow_list`, `error_framework.operator`, `sn_creatorstudio.basic_fulfiller`, `sn_help_setup_player` and `sn_help_setup_admin`. [PDI]

A Fluent example in a community repository makes an application role that contains `canvas_user`. [GH]
The Fluent SDK documents show the same pattern. [SDK]

```typescript
const role = Role({ name: 'x_snc_app.user', containsRoles: ['canvas_user'] })
```

### 15.3.3 What UI Builder writes on Create experience

We made two experiences in UI Builder on the PDI.
One was in the scoped application TT10 Scoped Test (`x_906694_tt10`). The other was in Global.
In both, the Roles field held `canvas_user`.

On Create, UI Builder wrote four records, in this order. [TEST]

1. `sys_ux_app_config`
2. `sys_ux_page_registry`
3. `sys_security_acl`, with type `ux_route` and operation `read`
4. `sys_security_acl_role`, for `canvas_user`

The ACL record of the scoped experience had these fields. [TEST]

| Field | Value |
|---|---|
| `sys_security_acl.name` | `x.906694.uibm-uib-scoped.*` |
| `sys_security_acl.type` | `b9eb8a1b873303002941b53046cb1234` (display value `ux_route`) |
| `sys_security_acl.operation` | `read` |
| `sys_security_acl.active` | `true` |
| `sys_security_acl.admin_overrides` | `true` |
| `sys_security_acl.advanced` | `false` |
| `sys_security_acl.decision_type` | `allow` |
| `sys_security_acl.local_or_existing` | `Existing` |
| `sys_security_acl.sys_name` | `x.906694.uibm-uib-scoped.*` |
| `sys_security_acl.sys_scope` | `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) |
| `sys_security_acl.sys_package` | `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) |
| `sys_security_acl.sys_update_name` | `sys_security_acl_ccf1f47183f01310d6401665eeaad3f5` |

The role record had these fields. [TEST]

| Field | Value |
|---|---|
| `sys_security_acl_role.sys_security_acl` | `ccf1f47183f01310d6401665eeaad3f5` (the ACL above) |
| `sys_security_acl_role.sys_user_role` | `8536f54bc713330072b211d4d8c26080` (`canvas_user`) |
| `sys_security_acl_role.sys_name` | `x.906694.uibm-uib-scoped.*.canvas_user` |
| `sys_security_acl_role.sys_scope` | `8d3077db83e41310d6401665eeaad336` (TT10 Scoped Test) |
| `sys_security_acl_role.sys_update_name` | `sys_security_acl_role_14f1387183f01310d6401665eeaad33a` |

The Global experience gave the same two records with two differences. [TEST]

- `sys_security_acl.name` was `now.uibm-uib-global.*`.
- `sys_scope` and `sys_package` were `global`.

All rows went to the current "Default" update set of the selected application. [TEST]
The Share update sets show one more detail. In them, `sys_update_xml.table` on the ACL row and on the role row repeats the ACL name. [SHARE]

One display problem appeared.
Right after Create, the experience overview showed "Roles: No roles found". [TEST]
Test UIBT-F3 reproduced this for a Global experience and found the cause: timing. [TEST]
The builder writes the app configuration and the registry row first. It then shows "Your experience has been created" and the button **Open experience**.
It writes the route ACL and its role row 8 to 11 seconds later, in a later request.
The experience page reads the roles one time, when it opens. If it opens before the ACL exists, it shows "No roles found" and does not ask again.
In the test, a click 0.26 seconds after the button showed gave "No roles found" for the 25 seconds that we watched. A reload showed `canvas_user`. A click about 16 seconds after Create showed `canvas_user` at once.
So the earlier sentence "the ACL role row existed at that time" was probably a read made some seconds after the page. The figure below shows `canvas_user`.
The dialog text "Your initial access controls have been created for you" shows before the ACL row exists. [TEST]
The test also confirmed the four rows and their order: app configuration, registry row, ACL, role row. The ACL has the name `now.<path>.*`, `type` = `ux_route`, `operation` = `read`, `active` = `true`, `admin_overrides` = `true`, `decision_type` = `allow` and one role row for `canvas_user`. [TEST]
For a scoped experience the text stays wrong, and test UIBT-112 found the cause. [TEST] UI Builder 30.1.12 looks up the ACL name `now.<path>.*` in every scope. An experience in an `x_` scope has the working name `x.<company code>.<path>.*`. UI Builder does not find it, so it shows "No roles found" (section 15.4.11).
A video shows a similar case. A workspace had no roles in UI Builder. The speaker said: "you have to add the ACL for this workspace experience". [VID ws0r7SJjJvg 0:33]

Four write tests of 2026-11-27 and 2026-11-28 add to this, on UI Builder 30.1.12. [TEST]

- An experience written by Table API with no route ACL shows "Roles: No roles found". This held for every test experience of that kind.
- Test UIBT-23-XML brought the route ACL pair in by an update set commit. The pair was `sys_security_acl` `now.uibm-t23x.*` and one `sys_security_acl_role` row for `canvas_user`. UI Builder then showed Roles "canvas_user".
- Test UIBT-80 made the pair with a Fluent `Acl()` in an `x_` scope. The ACL `x.906694.uibm-t80.*` with `canvas_user` exists on the instance. UI Builder still shows "Roles: No roles found". The cause is the name that UI Builder looks up: `now.<path>.*` (test UIBT-112, section 15.4.11). [TEST] The ACL works at run time (test UIBT-106). [TEST]
- Test UIBT-09 brought a pair with a custom role in by update set, together with the `sys_user_role` row. The pair is `now.uibm-t09.*` with `uibm_t09_role`. Only users with that role opened the page, and `admin` (15.4.9).

Section 15.4.8 has the detail of the two write paths.

A community repository holds a second, independent case.
It is the scoped application "Cafteria Management Workspace" (scope `x_1183263_servic_0`; spelling as stored). [GH]
Its files show the same pair of records. [GH]

| Field | Value in the repository | Evidence |
|---|---|---|
| `sys_security_acl.name` | `x.1183263.cafteria-management-workspace.*` | [GH] |
| `sys_security_acl.type` | `b9eb8a1b873303002941b53046cb1234` (display value `ux_route`) | [GH] |
| `sys_security_acl.operation` | `read` | [GH] |
| `sys_security_acl.decision_type`, `admin_overrides`, `advanced` | `allow`, `true`, `false` | [GH] |
| `sys_security_acl.local_or_existing` | `Local` | [GH] |
| `sys_security_acl.sys_created_by` | `system` | [GH] |
| `sys_security_acl_role.sys_user_role` | `8536f54bc713330072b211d4d8c26080` (`canvas_user`) | [GH] |
| `sys_security_acl_role.sys_name` | `x.1183263.cafteria-management-workspace.*.canvas_user` | [GH] |

The ACL has a creation time 2 to 3 seconds after the experience record. [GH]
The author is the user `system`, not the developer. [GH]
One value differs from our test. That ACL holds `local_or_existing` = `Local`, and our ACLs hold `Existing`. [GH] [TEST]
The repository is from October 2024, so the release may explain the difference. [UNSURE]
The same application has no `ux_data_broker` ACL and no `ux_page` ACL. [GH]
Its 38 table ACLs have one role each, so it uses one ACL per role. [GH]

A video shows a link to the access control list in UI Builder.
On dev435256 the link reads **Open access controls**. [PDI]
The link shows the ACL after 2 to 3 seconds and a refresh. [VID NXf4ynzcjXU 8:12]
The experience settings link to the same ACL. [VID NXf4ynzcjXU 12:17]

![The General section of the experience settings of "UIBM UIB Global". Roles holds `canvas_user`. The link reads "Open access controls".](../images/req-ch15-03.jpg)

### 15.3.4 Roles that open product workspaces

| Role | What it opens | Evidence |
|---|---|---|
| `sn_sow.sow_user` | The route ACL `now.sow.*` asks for this role. | [PDI] |
| `itil` | A user with `itil` lands on SOW. One speaker says that `itil` inherits the SOW user role. On the PDI, `itil` contains `sn_sow.sow_user`, `sn_sow.sow_home` and `sn_sow.sow_list` in `sys_user_role_contains`. | [VID 5TErpVYNdoo 6:37] [VID gIw06ID_1KY 11:42] [PDI] |
| `sn_service_desk_agent` | A newer "service desk agent" role gives read and write on common processes without full `itil`. The role is in the scope `global` on the PDI. The role name appears in the SOW audience "Service desk agents". An admin assigns it to groups in SOW Admin Center, under Initial setup. | [VID 74_UkoNGIfE 16:15] [VID WLZoI1XLHSs 9:40] [PDI] |
| `sn_sow_admin.sow_admin_center_user` | The route ACL `now.sow-admin.*` asks for this role. | [PDI] |
| `agent_workspace_user` | The `ux_page` ACL `now.workspace.agent` asks for this role. | [PDI] |
| `sn_si.admin` | Security Incident Response workspace entry. | [VID HvtgTlLWhfc 35:39] |
| `sn_hr_core.admin`, `sn_hr_agent` | HR workspace. | [VID 3yi5f4xDngw 0:00] |
| `rota_manager`, `rota_admin` | On-Call pages. | [VID 5TErpVYNdoo 6:37] |
| GRC roles heard as "corporate compliance manager" and "corporate compliance analyst" | GRC workspace entry. The technical names are not known. | [VID MLkK8OM-DIA 3:58] [UNSURE] |

A group with no role cannot open SOW. [VID gIw06ID_1KY 23:09]
App Engine Studio does not give its template roles to the developer; without them the developer misses records and sometimes variants. [VID tEdB-0AZzyU 34:40]

## 15.4 UX ACL types in `sys_security_acl`

The table `sys_security_type` holds the ACL types.
Six rows relate to UX. All six are in the scope `global`. [PDI]

| `sys_security_type.name` | `sys_security_type.sys_id` | `sys_security_type.description` | Evidence |
|---|---|---|---|
| `ux_route` | `b9eb8a1b873303002941b53046cb1234` | (empty) | [PDI] |
| `ux_page` | `b9eb8a1b873303002941b53046cb0b18` | (empty) | [PDI] |
| `ux_data_broker` | `6d9c40e9531210101cb3ddeeff7b12f6` | (empty) | [PDI] |
| `aiux_page` | `f7ca0655ff258310ef9affffffffff73` | "ACL type for controlling access to AI Experience (aiux) pages" | [PDI] |
| `aiux_widget` | `3bca0655ff258310ef9affffffffff78` | "ACL type for controlling access to AI Experience (aiux) widgets" | [PDI] |
| `aiux_experience` | `fe7c98ae06cd5e401fb2469d3397df2b` | "Security type for AIUX experience ACLs." | [PDI] |

The Fluent SDK build writes the same six sys_ids into `sys_security_acl.type`. [SDK]
The update sets from ServiceNow Share use the same sys_ids for `ux_route` and `ux_data_broker`. [SHARE]
This chapter does not cover the three `aiux_` types further. The notes hold no more facts about them.

The main official page on ACL rule types does not describe `ux_data_broker`, `ux_page` or `ux_route`. [DOC]
A video speaker says of the data broker ACL: "This is not documented anyway." [VID jsnnARE95Io 17:34]

### 15.4.1 Counts on the PDI

| `sys_security_acl.type` | `sys_security_acl.operation` | Rows | Evidence |
|---|---|---|---|
| `ux_data_broker` | `execute` | 1429 | [PDI] |
| `ux_data_broker` | `read` | 1 | [PDI] |
| `ux_route` | `read` | 190 shipped, 192 with our two test experiences | [PDI] [TEST] |
| `ux_page` | `read` | 8 | [PDI] |

All of these rows are active. [PDI]
The three types have 2008 shipped role rows in `sys_security_acl_role`, and 2010 with our two test rows. [PDI] [TEST]

The field `sys_security_acl.decision_type` has two choices. [PDI]

| `sys_security_acl.decision_type` | Label | Evidence |
|---|---|---|
| `allow` (default) | Allow If | [PDI] |
| `deny` | Deny Unless | [PDI] |

So a `deny` row denies access unless the user meets its roles, attribute or script.

![How UX ACLs point to their targets by name](../diagrams/ch15-acl-records.svg)

A UX ACL has no reference field to its target.
The ACL finds its target by the text in `sys_security_acl.name`.

### 15.4.2 `ux_route` ACLs

A `ux_route` ACL controls who can open an experience or one route of it.
A route is one `sys_ux_app_route` row; it maps a URL part to a page.
The Fluent SDK documents describe the type as "UX routes (use for workspace ACLs)". [SDK]

**Naming.** The name is a dotted pattern.

| Case | Pattern of `sys_security_acl.name` | Example | Evidence |
|---|---|---|---|
| Experience in Global, all routes | `now.<path>.*` | `now.uibm-uib-global.*` | [TEST] |
| Experience in an `x_` scope, all routes | `x.<vendor code>.<path>.*` | `x.906694.uibm-uib-scoped.*` | [TEST] |
| Store application with an `sn_` scope, all routes | `now.<path>.*` | `now.sow.*` (scope `sn_sow`) | [PDI] |
| Application with an `x_sn_` or `x_snc_` scope, all routes | `now.<path>.*` by the business rule below. One exported application fits. One Share file does not fit. | `now.conference-notes.*` (scope `x_snc_bam_you_i_0`); but `x.snc.agent-scratchpad.*` (scope `x_snc_agentpad`) | [PDI] [GH] [SHARE] [UNSURE] |
| One shipped exception with an `sn_` scope | `x.snc.<path>.*` | `x.snc.notification-dashboard.*` (scope `sn_notif_dashboard`, path `notification-dashboard`). A second ACL `now.notification-dashboard.*` also exists. | [PDI] |
| One route | `now.<path>.<route>` | `now.sow.home`, `now.sow.list`, `now.assetworkspace.asset` | [PDI] |
| A path with a slash | The slash becomes a dot. | `now.build.ui.*` for the path `build/ui`; `now.preview.form.*` for `preview/form` | [PDI] |
| Everything | `*` | Two rows; see below. | [PDI] |

`<path>` is the value of `sys_ux_page_registry.path`.
The name follows the URL of the experience. A Global experience has the URL `/now/<path>/`. A scoped experience has the URL `/x/<vendor code>/<path>/`. [TEST]
The application part of the scope name is not in the ACL name. Only the vendor code is. [TEST]

**Two pieces of code build the name.** The script include `sn_uibtk_api.Experience` writes the ACL at Create experience. The business rule "Update Ux Route ACLs" only renames an ACL later. The four `getVendorPrefix` steps below describe only the rename rule. [PDI] The part "The code at Create experience" below has the create rule.

**The rename rule in code.** A business rule on the PDI shows how the platform builds the prefix when it renames. [PDI]
A business rule is a server script that runs when a record changes.
Its name is "Update Ux Route ACLs". Its table is `sys_ux_app_route`. It runs after an update. [PDI]
Test UIBT-104 showed when it runs. It runs on a Table API update: a `PATCH` of `route_type` renamed the ACL to `now.uibm-t104f.start`, with no elevated role. It does not run on an update set commit: the route became `start` and the ACL kept the name `now.uibm-t104e.home`. [TEST]
Its function `getVendorPrefix` splits the scope name at each `_`. Then it applies four steps. [PDI]

| Step | Test on the scope name | Prefix | Example scope |
|---|---|---|---|
| 1 | The name has fewer than three parts. | `now` | `global`, `sn_sow` |
| 2 | The first part is not `x`. | `now` | `sn_sow_inc` |
| 3 | The first part is `x`. | `x.<second part>` | `x_906694_tt10` gives `x.906694` |
| 4 | The first part is `x` and the second part is `sn` or `snc`. | `now` | `x_snc_bam_you_i_0` |

So the rule has one exception to the simple pattern. A scope that starts with `x_sn_` or `x_snc_` gets the prefix `now`. [PDI]
One exported application fits step 4. Its scope is `x_snc_bam_you_i_0` and its ACL is `now.conference-notes.*`. [GH]
One Share file does not fit. Its scope is `x_snc_agentpad` and its ACL is `x.snc.agent-scratchpad.*`. [SHARE]
The sources disagree. The Share file may come from an older release. [UNSURE]
Test on the instance before you write an ACL for an `x_sn_` or `x_snc_` scope. Chapter 18, section 18.7.8, holds the same rule.

The same business rule also renames a route-level ACL. [PDI]
It runs when `sys_ux_app_route.route_type` changes. [PDI]
It looks for a `ux_route` ACL with the exact name `<prefix>.<path>.<old route type>`. [PDI]
When it finds one, it writes the new route type into the name. [PDI]
It finds the experience through `sys_ux_page_registry.admin_panel`, which holds the `sys_ux_app_config` sys_id. [PDI]
In the path, the script replaces only the first `/` with a dot. [PDI]
The script does not create an ACL. It only renames one that exists. [PDI]
So this rule is not the code that writes the ACL on Create experience. Read-only case UIBT-136 read the rule again and confirms each point above. [PDI]

**A URL path change of the experience in UI Builder did not rename the ACL (test UIBS-12).** [TEST] Two findings stand side by side here. Each has its own conditions.

| Finding | What was changed | How | ACL in the case | Result |
|---|---|---|---|---|
| Test UIBT-104 and the read of the rule | `sys_ux_app_route.route_type` of one route | Table API `PATCH` | route-level ACL `now.uibm-t104f.home` | Renamed at once to `now.uibm-t104f.start` [TEST] |
| Test UIBS-12 | `sys_ux_page_registry.path` of the experience: `uibm-t1c-uxr` to `uibm-t1c-uxr2` | Experience settings of UI Builder 30.1.12, field URL path, Save | experience ACL `now.uibm-t1c-uxr.*`, made by the builder, one role | NOT renamed: same name and `sys_mod_count` 0 after 10 seconds and after 6 minutes [TEST] |

So the builder case left an ACL that no longer matches the path. The cause is not proven. [UNSURE] One reading fits the code: the rule sits on `sys_ux_app_route` and reacts to a change of `route_type`. The builder changed another field on another table. We did not test this reading. It was one case with one ACL. No user without the admin role opened the experience after the change, so the access result is not tested. [UNSURE]

Until this is settled, treat it as a rule: after a change of the URL path of an experience, rename the ACL `now.<old path>.*` yourself, or write a new one.

**The code at Create experience.** The script include `sn_uibtk_api.Experience` (`2cf577f89d231110f8772de6b52d4d8b`) writes the route ACL. It works through an event. Read-only case UIBT-136 read the code. [PDI]

1. UI Builder calls the scripted REST operation POST `/api/sn_uibtk_api/buildertoolkit/experience` (`sys_ws_operation` `757f0bb6496f1110f8771a44d1920900`).
2. The operation calls `new Experience().create(name, appShellUI, path, homepage, roles)`.
3. `create` inserts the `sys_ux_app_config` row and the `sys_ux_page_registry` row. Then it builds the ACL name.
4. `create` queues the event `sn_uibtk_api.create.experience.acl`. The event carries the user's update set and `{aclName, roles}`.
5. The script action "Create Experience ACLs" (`sysevent_script_action` `d9dc1827a56f1110f877a4ad4cca4803`) calls `new Experience().createACL(aclName, roles, current.sys_scope)`.
6. `createACL` looks for a `sys_security_acl` row with `operation=read`, the type `ux_route`, that name and that scope. If none exists, it inserts one.
7. For each role it inserts one `sys_security_acl_role` row. It deletes the role row that the platform made by itself.

All steps are [PDI]. The insert in step 6 goes through `global.BuilderToolkitAPIGlobal.createGlobalRecord`. That script include is protected, so its script was not read. [UNSURE]

The name rule of `create` is not the four steps: [PDI]

- The prefix is `now`.
- The prefix is `x.<company code>` when three things are true. The current application of the session is not Global. The property `glide.appcreator.company.code` has a value. That value is not `snc`.
- The name is `<prefix>.<path>.*`. Every `/` of the path becomes a dot.

The create rule differs from the rename rule in four points. [PDI]

| Point | Create experience (`sn_uibtk_api.Experience`) | Rename ("Update Ux Route ACLs") |
|---|---|---|
| Source of the prefix | The property `glide.appcreator.company.code` and the current application of the session | The scope name of the registry row |
| Exception | `snc` only | `sn` and `snc` |
| Slashes in the path | Every `/` becomes a dot | Only the first `/` becomes a dot |
| When the ACL appears | A moment after the experience, because an event writes it | At once, in the same update |

The event explains two earlier findings. The ACL author is `system`. The ACL appears some seconds after the create (9 seconds in test B1-16). [TEST] [PDI]

Two more script includes make route ACL role rows: `sn_workspace_sta_0.StarterWorkspaceGenerator.updateAcl` and `sn_portal_starte_0.StarterPortalGenerator.insertAclRoles`. The workspace one builds `x.<company code>.<path>.*`. It builds `now.<path>.*` when the code is `snc`, `sn` or `now`. [PDI]

A code read shows what the code says. Nobody ran Create experience for this read.

Five of six projects from ServiceNow Share fit the rule. The project with the scope `x_snc_agentpad` is the one that does not. [SHARE]

| Application scope | `sys_ux_page_registry.path` | `sys_security_acl.name` |
|---|---|---|
| Global | `kanban-board-project` | `now.kanban-board-project.*` |
| Global | `rest-api` | `now.rest-api.*` |
| `x_1738992_forge` | `forge` | `x.1738992.forge.*` |
| `x_104095_dashboa_0` | `dsrm-manager` | `x.104095.dsrm-manager.*` |
| `x_snc_agentpad` | `agent-scratchpad` | `x.snc.agent-scratchpad.*` |
| `x_961977_dev_base` | `dev-base` | `x.961977.dev-base.*` |

Two Share projects, CodeNow and Domain List Viewer, ship no route ACL. [SHARE]

Exported applications on GitHub show the same patterns. [GH]
Examples are `x.759224.menu-builder.*`, `x.447499.911workspace.*` and `x.1183263.cafteria-management-workspace.*`. [GH]

**Route-level ACLs.** SOW has an ACL for the whole experience and more ACLs for single routes. [PDI]

| `sys_security_acl.name` | Scope | Roles | Script | Evidence |
|---|---|---|---|---|
| `now.sow.*` | `sn_sow` | `sn_sow.sow_user` | (none) | [PDI] |
| `now.sow.home` | `sn_sow_inc` | `itil`, `sn_sow.sow_home` | (none) | [PDI] |
| `now.sow.list` | `sn_sow` | `sn_sow.sow_list` | (none) | [PDI] |
| `now.sow.teams` | `sn_sow` | `sn_sow.sow_user` | `new GlidePluginManager().isActive("com.snc.on_call_rotation");` | [PDI] |
| `now.sow.schedules` | `sn_sow` | `sn_sow.sow_user` | `new GlidePluginManager().isActive("com.snc.on_call_rotation");` | [PDI] |

The wide ACL and a route ACL do not combine. Test UIBT-112 proved it. [TEST] The most specific name decides alone: `now.<path>.<route>` beats `now.<path>.*`, and that beats `*`. A user with only the role of the route ACL opens that route. A user with only the role of the wide ACL is refused there. Other routes use the wide ACL (section 15.4.11). The test used plain roles. Test UIBT-207 then tested the scripted form. [TEST] A scripted route ACL follows the same name rule. Its role row and its script must both pass. A script with no `answer =`, as on `now.sow.teams`, counts by the value of its last expression. A script-only route ACL opened its route for a user without `canvas_user`. The other routes of that experience still need the wide ACL or `*`. Section 15.4.11 has the table.

**Decision type and scripts.** Of the 190 shipped rows, 175 have `decision_type` = `allow` and 15 have `deny`. [PDI]
Our two test rows are `allow` rows. [TEST]
29 rows have `advanced` = `true`, so they use a script. [PDI]

| `sys_security_acl.name` | `sys_security_acl.script` | Evidence |
|---|---|---|
| `now.preview.form.*` | `answer = gs.hasRightsTo("ui/configure.personalize_form/write", null);` | [PDI] |
| `now.experience.promin.*` | `answer = new global.ProminGlideUtil().isWorkspaceEnabled();` | [PDI] |
| `now.servicenow-studio.*` (deny) | `sn_udc.ExperienceConfiguration.isUserAuthorizedFor("servicenow_studio");` | [PDI] |

Some rows use a security attribute and no role.
A security attribute is a named, reusable condition in the field `sys_security_acl.security_attribute`.
Examples on deny rows: `HasUDCBasicRead` on `now.search.*`, `sn_studio_commons__HasUserLoggedIn` on `now.studio.create-app.*`, `sn_sns__Has_ServiceNow_Studio_Access` on `now.studio-pages.*`. [PDI]

**Roles.** The top roles on `ux_route` ACLs are: `canvas_user` 23 (25 with our tests), `admin` 12, `oauth_admin` 11, `sn_vsc.security_center_viewer` 10, `sn_vsc.security_center_admin` 10, `asset` 6, `itil` 6, `delegated_developer` 6, `catalog_builder_editor` 6. [PDI]
Two roles of interest come lower: `ui_builder_admin` 3 and `sn_sow.sow_user` 3. [PDI]
53 `ux_route` ACLs have no role row. [PDI]
Of these 53, 30 use a security attribute only, 22 use a script only, and 1 uses both. [PDI]
One ACL, `now.documents.*`, has the role `public`. [PDI] Section 15.10 returns to it.

**Scope.** The ACL takes the scope of the experience: `global` 40 (41 with our test), `sn_sns` 12, `sn_vsc` 11, and more. [PDI]
One shipped exception is `now.sow.home`. Its scope is `sn_sow_inc`, and the scope of the wide ACL `now.sow.*` is `sn_sow`. [PDI]

**The two `*` rows.** Two `ux_route` ACLs have the name `*`. Both are `allow` rows with no script. [PDI]

| Scope | Roles | Evidence |
|---|---|---|
| `sn_canvas_core` | `canvas_user` | [PDI] |
| `sn_app_eng_studio` | `delegated_developer`, `sn_app_eng_studio.admin`, `sn_app_eng_studio.user` | [PDI] |

The sys_ids are `f3d39740771300105dccab6f58106184` (`sn_canvas_core`) and `0875c850c7d71010d447c17cf4c2601a` (`sn_app_eng_studio`). Both have the operation `read`. [PDI]
Test UIBT-09 shows what the `*` rows match. [TEST]
They decide for every experience that has no route ACL of its own. A user with one of the four roles opens such a page. A user with none of them gets "Access Denied".
An earlier reading was that `canvas_user` gives a base right to every route. That reading is too wide. A specific ACL `now.<path>.*` wins over `*`. A user with only `canvas_user` got "Access Denied" on a page whose ACL asks for another role (15.4.9). [TEST]
Tests UIBT-106 and UIBT-112 show the same rule in every scope case: Global, a named app in the global scope, an `x_` scope by update set, an `x_` scope by Fluent, and a Fluent workspace (section 15.4.11). [TEST]

### 15.4.3 `ux_page` ACLs

The PDI has only 8 `ux_page` ACLs. All have the operation `read`. [PDI]
The name is the dotted path of the experience, mostly with no `.*` at the end.

| `sys_security_acl.name` | How it decides | Evidence |
|---|---|---|
| `now.build.ui` | Scope `sn_ui_builder`. One row with the script `answer = UIBScriptables.isDDUserWithUIBuilderPermission();` and one row with a role. | [PDI] |
| `now.tablebuilder` | Script `answer = gs.hasRightsTo("ui/configure.personalize_dictionary/write", null);` | [PDI] |
| `now.appenginestudio` | An `allow` row and a `deny` row, with the role `sn_app_eng_studio.user`. | [PDI] |
| `now.workspace.agent` | Role `agent_workspace_user`. | [PDI] |
| `now.ipki-cert-generator.*` | (not sampled) | [PDI] |
| `29f909ac87723010a4a2c077f6cb0b15` | A name that is a sys_id, in the scope `sn_ci_landing_exp`. | [PDI] |

The roles on these 8 rows are: `sn_app_eng_studio.user` 2, `ui_builder_admin` 1, `agent_workspace_user` 1, `virtual_agent_admin` 1, `hermes_admin` 1. [PDI]

Some of these experiences use the older page model.
For example, the experiences `build/ui` and `workspace/agent` have a `sys_ux_page_registry.page` value and no `root_macroponent`. [PDI]
A macroponent is the record that holds a page or a component (`sys_ux_macroponent`).
So `ux_page` may be the ACL type of the older model. The notes do not prove this. [UNSURE]

UI Builder did not write a `ux_page` ACL in our tests. It wrote `ux_route` only. [TEST]
The Fluent SDK documents describe the type only as "UX pages". [SDK]

### 15.4.4 `ux_data_broker` ACLs

A `ux_data_broker` ACL controls who can run one data resource.
The Fluent SDK documents describe the type as "UX data broker scripts". [SDK]

**Naming.** `sys_security_acl.name` is the sys_id of the data broker record. [PDI] [SHARE] [GH]
No data broker table has an ACL field. [PDI]

![The Access Control form of a `ux_data_broker` ACL. Operation is `execute`. Name holds a sys_id and is read-only. Requires role is `admin`.](../images/req-ch15-01.jpg)

Of 1384 different names on the PDI, 1353 match a data broker row. [PDI]
A few names match a `sys_ux_controller` row. One example is `dbdadd07ff5222109097ffffffffff89`, the controller "Rule management DMC". [PDI]
The other names match nothing on this instance. [PDI]

**A real example.** The transform data broker "Look Up Table Extensions" has the sys_id `910e99a5432211108b2b53c5abb8f242`. [PDI]

| Field | Value | Evidence |
|---|---|---|
| `sys_security_acl.sys_id` | `3891a569432211108b2b53c5abb8f2d1` | [PDI] |
| `sys_security_acl.type` | `ux_data_broker` | [PDI] |
| `sys_security_acl.operation` | `execute` | [PDI] |
| `sys_security_acl.name` | `910e99a5432211108b2b53c5abb8f242` | [PDI] |
| `sys_security_acl.decision_type` | `allow` | [PDI] |
| `sys_security_acl.admin_overrides` | `true` | [PDI] |
| Role, through `sys_security_acl_role` | `admin` | [PDI] |

A community repository gives the same shape from an exported application. [GH]

```
type = 6d9c40e9531210101cb3ddeeff7b12f6 (display "ux_data_broker") ; operation = execute ; name = 8415e22b1d721110c8ca6d8559728573 ; admin_overrides = true
```

**Which data broker classes have an ACL.** A transform data broker runs a server script (`sys_ux_data_broker_transform`).

| Class | Rows with at least one ACL | All rows | Evidence |
|---|---|---|---|
| transform | 1293 | 1303 | [PDI] |
| graphql | 22 | 229 | [PDI] |
| rest | 17 | 146 | [PDI] |
| composite | 17 | 47 | [PDI] |
| scriptlet | 3 | 25 | [PDI] |
| proxy | 1 | 13 | [PDI] |

So in practice the execute ACL is the gate for transform data brokers. [PDI]
Ten transform rows have no ACL. Two of them are "List Menu - Get Lists" (`sn_list_menu`) and "Update System Properties (NLU Settings)" (`global`). [PDI]
The runtime refuses a transform data broker with no ACL row for every user, also for `admin` (test UIBT-27, 15.4.10). [TEST] The ten shipped rows were not run.

For GraphQL and composite data brokers, the table ACLs are the only gate. Test UIBT-128 proved it. [TEST] Such a data broker needs no `ux_data_broker` ACL, and an ACL on it is not enforced. The table ACLs cut the data of a GraphQL data broker: users without `itil` got an empty list of incidents, and a user with `itil` got rows. Field ACLs were not tested. [UNSURE] Section 15.4.12 has the table.
One video says that a REST data broker also needs the ACL. [VID tbjxRXdhYmI 8:31]
A GraphQL data broker video shows no ACL step. [VID HxUjSjEVXyE 2:45]
In the Share projects, every transform and every REST data resource ships with exactly one ACL. [SHARE]

**How many ACLs per data broker.** 1339 data brokers have one ACL. 44 have two. One has three. [PDI]

**Allow and deny.** 1404 rows have `decision_type` = `allow` and 26 have `deny`. [PDI]
One data broker shows the pair. It carries an `allow` ACL and a `deny` ACL on the same sys_id. [PDI]
The `allow` row has the description "Allow to schedule and update one time delete rule if admin role". [PDI]
The `deny` row has the description "Deny to update and schedule onetime delete rule if not have admin role". [PDI]
Both rows list the roles `admin` and `data_mgmt_tools_admin`. [PDI]
The labels explain the pair. The `allow` row means "Allow If" and the `deny` row means "Deny Unless". [PDI]

**Admin override.** `admin_overrides` is `true` on 1322 rows and `false` on 108. [PDI]
`admin_overrides` cannot help where no ACL row exists. `admin` failed on a data broker with no ACL (test UIBT-27). [TEST]

**Scripts.** 37 rows have `advanced` = `true`. [PDI] Examples:

```javascript
answer = new global.OCCalendarUtils().canRead();
```

```javascript
var gr = new GlideRecordSecure('sys_user_group'); answer = gr.canRead();
```

```javascript
answer = gs.getSession().isLoggedIn(); if (!answer) { answer = gs.getProperty('glide.security.allow_unauth_roleless_acl', false); }
```

**Security attributes.** `sys_security_acl.security_attribute` holds: `UserIsAuthenticated` on 151 rows, `HasUDCBasicRead` on 12, `sn_studio_commons__HasUserLoggedIn` on 5, `isUIBuilderUser` on 3, and others. It is empty on 1253 rows. [PDI]

**Roles.** The top roles are: `sn_cmdb_user` 136, `sn_nowassist_admin.nsa_admin` 127, `sn_nowassist_admin.user` 86, `ais_admin` 86, `sn_vsc.security_center_admin` 80, `admin` 68, `sn_vsc.security_center_viewer` 56, `upgrade_admin` 54, `sn_ia_config.ia_user` 46, `virtual_agent_admin` 45, `cmdb_inst_admin` 43, `itil` 41, `cmdb_dedup_admin` 38, `public` 38. [PDI]
The role `sn_sow.sow_user` has 30 rows. [PDI]
160 data broker ACLs have no role row. [PDI]
Of these 160, 130 use a security attribute only, 26 use a script only, and 3 use both. [PDI]
One row has no role, no security attribute, no script and no condition. Its name is `6136492453e36210db4321e230e5e67a`. [PDI]
Test UIBT-128 shows how the platform decides for such a row. [TEST] An `execute` ACL with no role, no script and no condition passes for every logged-in user (section 15.4.12). It does not pass for a guest: a guest on a public page got 403 (test UIBT-207).
The Share projects use `canvas_user`, `itil`, `snc_internal`, `sn_customerservice_agent` and application roles. [SHARE]

**Scope.** The ACL takes the scope of the data broker's application: `sn_cmdb_ws` 242, `global` 166, `sn_nowassist_admin` 124, and more. [PDI]

**The single `read` row.** One `ux_data_broker` ACL has the operation `read`. Its name is `f17a47b40b23130008af2d1437673a90` and its scope is `sn_fdih_dashboards`. [PDI]
The videos say that `read` does not work. [VID KhySvnQ0j28 20:01] Test UIBT-27 confirms it. A `read` ACL failed for every user, also for `admin` and for a user with the role (15.4.10). [TEST]
One video says that Execute is the only option on the form. [VID tbjxRXdhYmI 8:31]

### 15.4.5 How a developer makes a data broker ACL by hand

UI Builder does not make the ACL for a new transform data broker. The videos all show a manual step.

1. Copy the sys_id of the data broker record. [VID 4IXL7Ki2oxI 5:48]
2. Elevate to the role `security_admin`. [VID 4IXL7Ki2oxI 5:48] [VID 3SgY8E6T7oA 7:20]
3. Open Access Controls and select New. [VID HxUjSjEVXyE 2:45]
4. Set **Type** to `ux_data_broker`. [VID jsnnARE95Io 15:53]
5. Set **Operation** to `execute`. [VID 3SgY8E6T7oA 7:20]
6. Put the sys_id in **Name**. [VID Q4Ue7iKF2t0 3:14]
7. Add a role, such as `snc_internal` or `itil`. [VID 4IXL7Ki2oxI 7:25] [VID jsnnARE95Io 17:34]

The **Name** field is a drop-down list and does not take a sys_id directly. The videos show two ways around this.

- Click the small arrow or "change mode" icon next to the field to get a free text box. [VID QrTc8PTOHmc 10:57] [VID Q4Ue7iKF2t0 3:14]
- Submit with a table name, then edit the Name cell in the ACL list view. [VID tvj9Pplney4 8:27]

Other facts from the videos:

- A link on the data broker record opens the list of its ACLs. [VID 4IXL7Ki2oxI 7:25]
- UI Builder needed no refresh after the ACL was made. [VID 4IXL7Ki2oxI 7:25]
- To make the next ACL, copy the first one with Insert. [VID C22oSsk5kNw 3:36]
- The ACL needs no role. One presenter added none. [VID KhySvnQ0j28 19:12] Test UIBT-128 confirms it: with no role the data broker is open to all logged-in users who reach the page (section 15.4.12). [TEST] A guest on a public page gets 403 (test UIBT-207). [TEST] So add a role when the data must be limited.
- The Fluent build warns when nothing limits an ACL. The text is: "ACLs must have at least one of the following: roles, security_attribute, condition, or script". [SDK]

### 15.4.6 What happens without the ACL

| Case | Result | Evidence |
|---|---|---|
| Add a data resource with no ACL in UI Builder | "you don't have permission to select this data resource - ACL failed for data broker" | [VID 4IXL7Ki2oxI 4:53] |
| The same, later release | The message says that the ACL did not allow execution. | [VID 8Q5gZMK_2Nk 8:20] |
| Run a transform or REST data broker with no ACL | "ACL did not allow execution" with status 403 | [VID tbjxRXdhYmI 8:31] |
| Add a transform data broker with no ACL to a page in UI Builder, as a user with the role `admin` | "ACL did not allow execution" in the data resource dialog, at once | [TEST] |
| Run a transform data broker with no ACL as a user who is not an admin | The data broker fails with status 403 and returns an empty output. An admin fails too; the next row shows it. Test UIBT-27 proved both on UI Builder 30.1.12 on dev435256. Two videos name only users who are not admins. They may describe an older version or a slip. | [TEST] [VID QrTc8PTOHmc 10:57] [VID jsnnARE95Io 17:34] |
| Run a transform data broker with no ACL on a runtime page, as a user with the role `admin` | The data broker fails. The call returns HTTP 200, and the part for the data broker holds status 403. The page shows no error. Test UIBT-27 saw the same. | [TEST] |
| Run a transform data broker with an `execute` ACL and a role | It works for a user with the role and for `admin`. Another user gets status 403 (test UIBT-27, 15.4.10). | [TEST] |
| Run a transform data broker whose only ACL has the operation `read` | It fails with status 403 for every user, also for `admin` (test UIBT-27). | [TEST] |
| A community article | UI Builder shows "ACL failed for databroker". This source is not official. | [DOC] |
| Open an experience with no `ux_route` ACL, as an admin | The page opens. Our two Fluent test workspaces had no `ux_route` ACL and they opened. The test experiences of the UIBT run (for example test UIBT-50) opened the same way. | [TEST] |
| Open an experience with no `ux_route` ACL, as a user who is not an admin | The two `*` ACLs decide. A user with `canvas_user` gets the page. A user with no role gets "Access Denied" (test UIBT-09, 15.4.9). | [TEST] |
| Open a route that a `ux_route` ACL denies | HTTP 200. The title is "Access Denied \| (experience name) \| ServiceNow". The content area shows "Security constraints prevent access to requested page" (test UIBT-09, 15.4.9). | [TEST] |
| Open a page with no variant that fits the user | "The page you are looking for could not be found" | [VID i6YusOVasao 20:18] |

We tested the data broker case on dev435256 with the transform data broker "UIBM no ACL broker". [TEST]
The role `admin` does not bypass a missing `ux_data_broker` ACL. [TEST]
The message "ACL did not allow execution" showed for `admin` at once. [TEST]
The message shows in the data resource dialog in UI Builder, not on the stage. [TEST]
The dialog also has the link "View ACLs". [TEST]

We also tested the runtime page `/now/uibm-it-1/home` as `admin`. [TEST]
The page sends a POST to `/api/now/uxf/databroker/exec/macroponent`. [TEST]
The call returns HTTP 200 with a multipart body. [TEST]
The part for the data broker holds an inner error: `"errors":["ACL failed for data_broker with no defined failure result."],"status":403`. [TEST]
The console shows nothing, and the page shows no visible error. [TEST]
So `admin` fails at runtime too, and the failure is silent. [TEST]
A check of the HTTP status alone does not find this failure. The tester must read the response body. [TEST]
Test UIBT-27 repeated this on 2026-11-28 with three data brokers and three users. Section 15.4.10 has the result.

![The data resource dialog "Edit UIBM no ACL broker 1" in UI Builder. It shows the message "ACL did not allow execution" and the link "View ACLs". The user had the role `admin`.](../images/req-ch15-04.jpg)

One speaker gives a reason for the data broker ACL: "because this data broker is too powerful they have applied an ACL". [VID Q4Ue7iKF2t0 3:14]
Another says: "Every data resource needs an ACL." [VID 4IXL7Ki2oxI 4:53]
Another says: "Even though it's called a transform, it's also called a UX data broker." [VID 3SgY8E6T7oA 7:20]

**The field `acl_failure_result`.** A transform data broker can say what it returns when the ACL denies.
The field is `sys_ux_data_broker_transform.acl_failure_result`. Its type is JSON. [PDI]
Its help text is "This object will be returned if ACLs deny access". [PDI]
45 transform rows on the PDI fill it. [PDI] Examples:

```json
{"message":"User does not have required roles to perform this action."}
```

```json
{"isError": true,"error": "ACL fail"}
```

```json
["ACL is missing"]
```

All 19 data brokers in the Share projects leave this field empty. [SHARE]

### 15.4.7 UX ACLs in the Fluent SDK

The Fluent SDK has the function `Acl()`.
Its `type` property accepts `ux_route`, `ux_page`, `ux_data_broker`, `aiux_page`, `aiux_widget` and `aiux_experience`, next to the classic types. [SDK]

The build computes `sys_security_acl.name` in this order. [SDK]

1. The value of `dataBroker`, if it is set.
2. The value of `name`, if it is a string.
3. `table` + `.` + `field`, if `field` is set.
4. `table`.

Rules for `ux_data_broker`: the ACL must have `dataBroker`, or `table` and `field`, and not both. [SDK]
`dataBroker` is a sys_id or a `Record<'sys_ux_data_broker'>`. [SDK]
The error texts are:

- "ACL of type 'ux_data_broker' must have either a 'dataBroker' property or 'table' and 'field' properties defined" [SDK]
- "'dataBroker' must be a valid GUID or a Record<'sys_ux_data_broker'>" [SDK]

Other defaults: `adminOverrides` is `true`; `decisionType` is `'allow'`. [SDK]
The build writes roles to `sys_security_acl_role` and matches rows on the pair `sys_security_acl` and `sys_user_role`. [SDK]

**The sources disagree on `ux_route`.**

- The SDK workspace guide uses `table: 'now', field: 'asset-management.*'`. It says: "ACL field MUST match workspace path + `.*`". [SDK]
- With the naming order above, that gives the name `now.asset-management.*`. This fits the pattern on the PDI. [SDK] [PDI]
- The build prints a warning for `ux_route` and `ux_page`: "The 'table' and 'field' properties are deprecated for 'ux_route' ACLs and will be ignored. Use the 'name' property instead." [SDK]
- So the newer form is `name: 'now.<path>.*'`. The SDK documents give no `name` example for `ux_route`. This form was first an inference from the naming code. Test UIBT-80 built and installed an `Acl()` with `name`. [TEST] Section 15.4.8 shows the call.
- The naming code still reads `table` and `field` when `name` is absent. [SDK] The warning text is wrong for SDK 4.14.3 (test UIBT-133). [TEST] An `Acl()` of type `ux_route` with `table: 'now'`, `field: 'uibm-t133.*'` and no `name` gave the ACL name `now.uibm-t133.*`. The name is the same in the built XML and in `sys_security_acl.name` on the instance. So with no `name`, the ACL name is `<table>.<field>`. The test did not check the effect of the ACL on access. [UNSURE]

The fragment below shows only the properties that the notes confirm.

```typescript
Acl({
    type: 'ux_route',
    operation: 'read',
    table: 'now',
    field: 'asset-management.*',
    roles: [/* Role objects */],
})
```

**A second disagreement.** The official Fluent page says that `table` "only applies and is required" for `ux_data_broker`, `ux_page`, `ux_route`, `pd_action` and `record`. [DOC]
The instance, the Share files and the videos all show that the data broker sys_id is in `sys_security_acl.name`. [PDI] [SHARE] [VID jsnnARE95Io 15:53]
Both can be true, because Fluent computes the stored `name` from its own properties. [SDK]

**A scope trap.** The SDK guide writes `now.<path>.*`. [SDK]
For an application in an `x_` scope, UI Builder writes `x.<vendor code>.<path>.*`. [TEST]
The URL `/now/<path>/` did not open our scoped Fluent workspace. The URL `/x/906694/<path>/` did. [TEST]
So a Fluent `ux_route` ACL for an `x_` scope needs the `x.<vendor code>.` form. [TEST] Test UIBT-80 wrote one with the name `x.906694.uibm-t80.*`. It built and installed. Tests UIBT-106 and UIBT-112 prove that the form is needed and that it works at run time. [TEST]

- A user with `canvas_user` opened `/x/906694/uibm-t80/home`. A user with no role got "Access Denied" (test UIBT-106).
- An ACL `x.906694.uibm-t112x.*` with a custom role refused a user who has only `canvas_user` (test UIBT-112).
- An ACL `now.uibm-t112y.*` on an `x_` scope experience is ignored at run time. The page then falls under the `*` ACL, so every user with `canvas_user` opens it (test UIBT-112).

UI Builder shows "Roles: No roles found" for the working form, because it looks up `now.<path>.*` (section 15.4.11). [TEST]

### 15.4.8 Three ways to write the route ACL pair: what the tests saw

The route ACL pair is one `sys_security_acl` row of the type `ux_route` and one `sys_security_acl_role` row. The write tests of 2026-11-27 tried three write paths on dev435256. [TEST] The user was `admin` with no elevated role.

| Write path | Result | UI Builder shows | Test |
|---|---|---|---|
| Table API insert | The Table API refuses the insert with HTTP 403. | "Roles: No roles found" (no ACL exists) | UIBT-23-XML |
| Update set commit | The pair comes in with the commit. No elevated role is needed. | Roles "canvas_user" | UIBT-23-XML |
| Fluent `Acl()` install | The pair installs. It works at run time (test UIBT-106). | "Roles: No roles found". The cause: UI Builder looks up `now.<path>.*` in every scope (test UIBT-112). | UIBT-80 |

**The update set path.** Test UIBT-23-XML imported a generated page as an update set XML file. [TEST] The file held the ACL `now.uibm-t23x.*` with the type `ux_route` and the operation `read`. It also held one role row for `canvas_user`. The preview showed 0 problems. The commit wrote both rows. So the role `security_admin` is not needed for an update set commit.

Test UIBT-09 repeated the update set path with a custom role. The file held the `sys_user_role` row, the ACL `now.uibm-t09.*` and its role row. The preview showed 0 problems. [TEST]

**The Fluent path.** Test UIBT-80 used this call in an application of the scope `x_906694_uibm_tf`. [TEST]

```typescript
Acl({
    type: 'ux_route',
    operation: 'read',
    localOrExisting: 'Existing',
    name: 'x.906694.uibm-t80.*',
    roles: ['canvas_user'],
})
```

The build wrote a made-up sys_id for the role, with the attribute `name="canvas_user"`. The install found the role by name. The instance stored the real role sys_id `8536f54bc713330072b211d4d8c26080` in `sys_security_acl_role.sys_user_role`. [TEST]

The page ran at `/x/906694/uibm-t80/home`. UI Builder still shows "Roles: No roles found" for this experience. The ACL and its role row exist. Test UIBT-112 found the cause: UI Builder builds the name as `now.<path>.*` for every scope (section 15.4.11). [TEST]

**What was untested on 2026-11-27.** On that day no user other than `admin` opened any of these pages. Test UIBT-09 closed this gap on 2026-11-28. [TEST] A user with only `canvas_user` opened the page of UIBT-23-XML. A user with no role got "Access Denied" there. Section 15.4.9 has the table. Test UIBT-106 closed the last gap: users without the role `admin` opened the Fluent page of test UIBT-80 (section 15.4.11). [TEST]

### 15.4.9 Who can open a page: the test with six users

Test UIBT-09 ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST]
It imported the experience "UIBM T09" by update set. The path is `uibm-t09`.
The set also held a new role, `uibm_t09_role`, and a route ACL pair for that role.
The ACL is `sys_security_acl` `now.uibm-t09.*`, with the type `ux_route` and the operation `read`.
The preview showed 0 problems. The commit needed no elevated role. [TEST]
A `sys_user_role` row imports by update set like any other row. Its `sys_update_xml.type` is "Role". [TEST]

The test then opened three pages as six users. It used impersonation. No test user has a password. [TEST]
The page `/now/uibm-gen-c/home` has no route ACL of its own.
The page `/now/uibm-t23x/home` has a route ACL for `canvas_user` (test UIBT-23-XML).

| User | Roles | `/now/uibm-t09/home` (ACL role `uibm_t09_role`) | `/now/uibm-gen-c/home` (no own ACL) | `/now/uibm-t23x/home` (ACL role `canvas_user`) |
|---|---|---|---|---|
| `admin` | `admin` | page | page | page |
| `uibm.t09.with` | only `uibm_t09_role` | page | "Access Denied" | not opened |
| `uibm.t09.without` | none | "Access Denied" | not opened | not opened |
| `uibm.t02.none` | none | not opened | "Access Denied" | "Access Denied" |
| `uibm.t02.canvas` | only `canvas_user` | "Access Denied" | page | page |
| `uibm.roletest` | builder roles, with `canvas_user` | not opened | page | page |

**What the test proves.** [TEST]

1. A route ACL with a custom role works when it comes in by update set. Only users with that role get the page, and `admin`.
2. A page with no route ACL of its own is NOT open to every logged-in user. The two `ux_route` ACLs with the name `*` decide (15.4.2). The user needs `canvas_user`, `delegated_developer`, `sn_app_eng_studio.admin` or `sn_app_eng_studio.user`. A user with no role gets "Access Denied". A user with only another role gets "Access Denied" too.
3. A specific ACL `now.<path>.*` wins over `*`. The user `uibm.t02.canvas` has `canvas_user` and still gets "Access Denied" on `uibm-t09`. So with the pair, the user needs a role of the pair. `canvas_user` alone is then not enough.
4. No base role is needed for the shell. A user whose only role is `uibm_t09_role` gets the Polaris header and the page. A user with no role gets the Polaris header too, and then "Access Denied" in the content area.
5. `admin` opens every page.

**What a refusal looks like.** A refusal is not an HTTP error. [TEST]

- `GET /now/<path>/home` answers HTTP 200 for every user, with the page shell.
- The HTML still holds the sys_id of the page macroponent.
- The calls `POST /api/now/uxf/databroker/exec/macroponent`, `/api/now/graphql` and `/api/now/uxf/databroker/exec` answer 200 too.
- The browser title becomes "Access Denied | (experience name) | ServiceNow".
- The content area shows the text "Security constraints prevent access to requested page".
- The Polaris header still renders.

So a tester must read the title or the page text. The HTTP status does not show a refusal. [TEST]

**The text depends on the shell.** [TEST] Impersonated users without the role opened pages of prompt v1.10 (`tests/prompt-v1.10/results-N.md`). In the Workspace App Shell (test PV110-T10 and path C of test PV110-T12) they saw the page above, with a picture of a lock. In the Portal App Shell with an empty `auth_routes` (test PV110-T9) they saw an empty page with one red line: "403: You do not have permissions to access this page." The tab title was the normal one, "UIBM K9 Themed | ServiceNow", with no "Access Denied". That the shell makes the difference is the likely cause. [UNSURE] Section 15.10.2 shows how a portal experience gets a page of its own for this case.

**Limits of this test.** It ran on one PDI, with impersonation. Test UIBT-106 repeated the cases with real logins, and it opened the Fluent page `/x/906694/uibm-t80/home` as users without the role `admin` (section 15.4.11). [TEST] Test UIBT-200 tested the empty **Roles** field of the Create experience dialog: such an experience is open to every logged-in user (section 15.3.1). [TEST]

### 15.4.10 Three transform data brokers: the test of the execute ACL

Test UIBT-27 ran on 2026-11-28 on dev435256. [TEST]
It imported the experience "UIBM T27" (path `uibm-t27`) by update set, with three transform data brokers (`sys_ux_data_broker_transform`).
The page binds the output of each data broker to one heading. Each data resource loads with `readEvaluationMode` = `EAGER`.

| Data broker | ACL in the update set |
|---|---|
| "UIBM T27 Broker A" | `sys_security_acl` with the type `ux_data_broker`, the operation `execute`, `name` = the data broker sys_id, and the role `uibm_t27_role` |
| "UIBM T27 Broker B" | none |
| "UIBM T27 Broker C" | the same as A, but with the operation `read` |

The preview showed 0 problems, and the commit needed no elevated role. [TEST]
The instance kept `sys_ux_data_broker_transform.api_name` as the update set payload wrote it (`global.<name>`). [TEST]

| User | A (`execute` ACL) | B (no ACL) | C (`read` ACL) |
|---|---|---|---|
| `admin` | works | fails, status 403 | fails, status 403 |
| `uibm.t27.with` (`uibm_t27_role` and `canvas_user`) | works | fails, status 403 | fails, status 403 |
| `uibm.t07.without` (`canvas_user`, no `uibm_t27_role`) | fails, status 403 | fails, status 403 | fails, status 403 |

**What the test proves.** [TEST]

- An `execute` ACL with a role works for the role holder and for `admin`. Another user fails.
- A transform data broker with no ACL fails for everyone, also for `admin`. `admin_overrides` cannot help where no ACL row exists.
- An ACL with the operation `read` in place of `execute` fails for everyone. It fails for `admin` and for a user with the role too.
- The script of the data broker runs as the session user. `gs.getUserName()` returned the name of that user.

**The call.** The page runs its data brokers in ONE call: `POST /api/now/uxf/databroker/exec/macroponent`. [TEST]
The HTTP status is 200 in every case. The body is multipart, with one JSON part for each data resource.
The status of each data resource is inside its part. A refused part looks like this:

```json
{"pipelineId":"t27_b_1","evaluationId":"FfBCs","evaluation":[{"executionResult":{},
 "errors":["ACL failed for data_broker with no defined failure result."],
 "status":403,"parentResourceId":null,"executionTime":0,
 "sysId":"c1c07abbbc3716e6d0ca0535165533fe"}]}
```

The error text names the field `sys_ux_data_broker_transform.acl_failure_result` (15.4.6).
The call `/api/now/uxf/databroker/exec` is a different call. It is the own call of the app shell for the page properties. It answers 200 with `uxPropertiesAndAuthRoutes`. [TEST]

A refused data broker gives an empty output. The heading showed "B:" with no text. The page shows no error message to the user. [TEST]

**Correction: the "Refresh" button does send a request.** The test page has a "Refresh" button with three `DATABROKER_OP` `REFRESH` targets. An older text here said: "A click sent no request." That was wrong. [TEST]

- Test UIBT-111 wrapped `window.fetch` on the page and clicked the button. The click sends one `POST /api/now/v1/batch` with the three calls. The status is 200.
- In the answer, broker A returns its text. Brokers B and C return the text "ACL failed". So the execute ACL also guards a refresh. [TEST]
- Two things hid the request in the first test. The request does not go to `/api/now/uxf/databroker/exec`. And broker A returns the same text on every run, so the page does not change.
- A copy of the page with a broker that returns the server time showed a new text after each click. [TEST]

UI Builder did not open this page in the test. [UNSURE]

### 15.4.11 One access rule for every scope case: tests UIBT-106 and UIBT-112

Tests UIBT-106 and UIBT-112 ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST]
They used real logins of test users in a browser, with no impersonation.
A script loaded each URL and read the title, the text and the answers of the data broker calls.

**The rule.** One rule holds for every scope case. [TEST]

1. Find the most specific `ux_route` ACL name for the route.
2. The order is: the route name `now.<path>.<route>`, then the wide name `now.<path>.*`, then `*`.
3. The most specific name that exists decides alone. The ACLs do not combine.
4. With no own route ACL, the `*` ACL decides. Its role for normal users is `canvas_user`.
5. A user with no fitting role gets "Access Denied".
6. For an experience in an `x_` scope, the names are `x.<company code>.<path>.<route>` and `x.<company code>.<path>.*`.

**Who gets what (test UIBT-106).** [TEST]

| URL | Scope of the experience, route ACL | User with no role | User with `canvas_user` | User with `canvas_user` and `uibm_t1_a` |
|---|---|---|---|---|
| `/now/uibm-gen-c/home` | Global, no own ACL | Access Denied | page | page |
| `/now/uibm-t23x/home` | Global, `now.uibm-t23x.*` with `canvas_user` | Access Denied | page | not run |
| `/now/uibm-globalapp/home` | Named app in the global scope, workspace, no own ACL | Access Denied | page | not run |
| `/x/906694/uibm-t80/home` | `x_906694_uibm_tf` (Fluent), `x.906694.uibm-t80.*` with `canvas_user` | Access Denied | page | page |
| `/x/906694/uibm-t82/home` | Fluent workspace, no own ACL | Access Denied | page | not run |
| `/x/906694/uibm-it-1s/home` | `x_906694_tt10` (update set), `x.906694.uibm-it-1s.*` with `canvas_user` | Access Denied | page | not run |
| `/now/uibm-t09/home` | Global, `now.uibm-t09.*` with `uibm_t09_role` | Access Denied | Access Denied | Access Denied |

- So the statement "only `admin` opened a page of an `x_` scope" is no longer true. Users without the role `admin` opened three `x_` scope experiences. [TEST]
- A Fluent `Acl()` route ACL works at run time. [TEST]
- A page of the named global app with no page row showed "Not found" and "Page not found" for every user. [TEST]

**The most specific name decides alone (test UIBT-112).** [TEST] The experience `uibm-t112w` has the wide ACL `now.uibm-t112w.*` with the role `uibm_t1_a`. It has the route ACL `now.uibm-t112w.home` with the role `uibm_t1_b`. All four test users have `canvas_user`.

| URL | ACLs | no role | `canvas_user` only | role a | role b | roles a and b |
|---|---|---|---|---|---|---|
| `/now/uibm-t112w/home` | wide a, route b | denied | denied | denied | page | page |
| `/now/uibm-t112w/other` | wide a | denied | denied | page | denied | page |
| `/x/906694/uibm-t112x/home` | `x.906694.uibm-t112x.*` with a | denied | denied | page | denied | page |
| `/x/906694/uibm-t112y/home` | `now.uibm-t112y.*` with a (wrong prefix) | denied | page | page | page | page |
| `/now/uibm-t142/secret` | route ACL with b, no wide ACL | denied | denied | denied | page | page |

- User b opens `home` without the role of the wide ACL. User a has the wide role and is refused there. So the two ACLs do not combine.
- A route ACL works with no wide ACL next to it. The other routes of that experience then fall under `*`.
- In an `x_` scope the name must be `x.<company code>.<path>.*`. A `now.<path>.*` ACL there is ignored at run time. The page then falls under `*`, and every user with `canvas_user` opens it.
- So a wrong prefix does not close a page. It opens the page to every user with `canvas_user`.

**"Roles: No roles found" explained (test UIBT-112).** [TEST] We read the Roles text in UI Builder as `admin` and saved nothing.

| Experience | ACL on the instance | Roles text in UI Builder | Run time |
|---|---|---|---|
| T112X, `x_` scope | `x.906694.uibm-t112x.*` | "No roles found" | The ACL decides. |
| T112Y, `x_` scope | `now.uibm-t112y.*` | "uibm_t1_a" | The ACL is ignored. |
| T112W, Global | `now.uibm-t112w.*` and `now.uibm-t112w.home` | "uibm_t1_a" (the wide ACL only) | The route ACL also decides. |

So UI Builder 30.1.12 looks up `now.<path>.*` in every scope. Its Roles label is wrong for an `x_` scope page in both directions. It shows "No roles found" for the ACL that works, and it shows a role for an ACL that the run time ignores. It also does not show a route ACL. [TEST]
Do not trust the Roles label for an `x_` scope experience. Read `sys_security_acl` by name.

**A refused page still runs its data resources.** This is a security rule for every generated page. [TEST]

- On a refused page the shell and the page data still load. All calls answer HTTP 200.
- The user `uibm.t1.ab` has `itil`, and has no role of the route ACL of `/now/uibm-t09/home`. The screen showed "Access Denied".
- The answer of `POST /api/now/uxf/databroker/exec/macroponent` in that browser still held the incident rows of the page's look-up data resource.
- The refusal is drawn in the content area afterwards. Test UIBT-200 found where the decision is carried (below). [TEST]

So the route ACL protects the view, not the data. Table ACLs, field ACLs and data broker ACLs must protect the data. [TEST]
A generator must not treat a route ACL as the guard of a table. Give each transform data broker an `execute` ACL with a role. Check the table ACLs for each table that a page reads.

**Where the refusal is carried (test UIBT-200).** [TEST] No API call carries it. The HTML document of `GET /now/<path>/<route>` carries it.

- The document holds `uxGlobals.experienceConfigs['now/<path>'].appRouteConfiguration`.
- For a refused route, the key `forwardedRoutes` maps the route to `custom403`. The route is missing in the key `routes`.
- The browser then calls `POST /api/now/uxframework/macroponent_drivers`. The answer names the page macroponent "custom403" (`af143fff775330105d57a2059f5a99b3`, scope `polaris_app_shell`).
- `custom403` and `custom404` are routes of the parent app `now/nav/ui`.
- Every call is HTTP 200. No answer holds a 403 for the route, and no answer holds the text "Security constraints".

The value for the refused page `/now/uibm-t09/home`, shortened:

```json
{
  "authRoutes": {"custom404": "custom404", "custom403": "custom403"},
  "errorPages": {},
  "forwardedRoutes": {"home": "custom403"},
  "landingPath": "home",
  "routes": {}
}
```

For each allowed route, the document lists only the one variant that the server chose for this user. It lists several variants when the browser must check `sys_ux_screen.screen_condition` strings (section 15.6.8).

**Why the data still runs (test UIBT-200).** [TEST] The same document holds an early data request for the real page. The request has `forOffDocumentEvaluation` = true, and its `macroponentSysId` is the real page macroponent. The document also holds a script tag for the page bundle. So `POST /api/now/uxf/databroker/exec/macroponent` runs for a refused user.

**What protects the data on a refused page (tests UIBT-200 and UIBT-207).** [TEST]

| Guard | Tested fact | Protects the data? |
|---|---|---|
| Table ACL | Three refused users with no access to `incident` got `{"results":[]}` from the look-up of `/now/uibm-t09/home`. The GraphQL data brokers of `/now/uibm-t128/home` returned no rows. | Yes |
| Data broker `execute` ACL with a role that the user lacks | A refused user with no role got 403 from data broker A: "ACL failed for data_broker with no defined failure result." All three data brokers of `/now/uibm-t27/home` answered 403. | Yes |
| Route ACL, user holds the data broker role | The user `uibm.t2.aonly` has the role `uibm_t1_a` and lacks `canvas_user`. The screen showed "Access Denied". Data broker A still ran and returned its output. | No |
| Route ACL, data broker ACL with no role | Data broker D ran for a refused user with no role. | No |
| Route ACL, data brokers of another scope | The cross-scope data brokers of test UIBT-120 ran for a refused user with no role, also the one with `private` = true. | No |

So the route ACL gives the data no protection of its own. The rule stays: the route ACL protects the view; table ACLs, field ACLs and data broker ACLs must protect the data. [TEST]

**The same access rule on 11 more pages (test UIBT-200).** [TEST] A user with `canvas_user` and a user with no role opened the pages of tests UIBT-120, UIBT-126, UIBT-137 and UIBT-107. The rule of this section held on each page. Three results show the next layer.

- The record page of test UIBT-126 opened for the `canvas_user` user with the text "Record not found". The user has no access to the `incident` table.
- An imported dashboard showed "You do not have permission to access this dashboard at the moment". The dashboard has no share for other users.
- The list pages showed "0 ... records" for the same reason.

**A scripted route ACL (test UIBT-207).** [TEST] Each row is a `ux_route` ACL with the operation `read`, `advanced` = true and the name `now.uibm-t207.<route>`. The user "a only" has the role `uibm_t1_a` and lacks `canvas_user`.

| Route | `sys_security_acl.script` | Role row | `canvas_user` only | role a | roles a and b | a only |
|---|---|---|---|---|---|---|
| `scr1` | `answer = gs.hasRole('uibm_t1_a');` | none | denied | page | page | page |
| `scr2` | `answer = false;` | `canvas_user` | denied | denied | denied | not run |
| `scr3` | `answer = true;` | `uibm_t1_b` | denied | denied | page | not run |
| `scr4` | `gs.hasRole('uibm_t1_a');` (no `answer =`) | none | denied | page | not run | not run |
| `scr5` | `answer = (gs.getUserName() == 'uibm.t1.a');`, `admin_overrides` = false | none | denied | page | denied | not run |
| `scr6` | the same, `admin_overrides` = true | none | denied | page | not run | not run |
| `home` | no own ACL | | page | page | not run | denied |

- The name rule is the same for a scripted ACL. The route ACL decides alone for its route. The `*` ACL with `canvas_user` is not asked.
- The role row and the script are joined with AND. Both must pass.
- A script with no `answer =` counts by the value of its last expression.
- With no role row, the script alone decides. It can open a page for a user without `canvas_user`.

**Still not tested.** `admin` on a scripted route ACL with `admin_overrides` = false. The button clicks on the pages of tests UIBT-120 and UIBT-126 as a user without the role `admin`. [UNSURE]

### 15.4.12 Data broker ACL variants: test UIBT-128

Test UIBT-128 ran on 2026-11-28 on dev435256. [TEST] The page `/now/uibm-t128/home` binds nine data resources. All answers come in one `POST /api/now/uxf/databroker/exec/macroponent` with HTTP 200. The status below is per data resource.

| Data broker | Type and ACL (`ux_data_broker`, `execute`) | `admin` | User with the role | User without the role |
|---|---|---|---|---|
| A | transform, ACL with the role `uibm_t1_a` | 200, output | 200, output | 403, "ACL failed for data_broker with no defined failure result." |
| D | transform, ACL with NO role and no script | 200 | 200 | 200, output |
| E | transform, ACL with the role, `acl_failure_result` = `{"text":"T128 E failure result"}` | 200, output | 200, output | 200, and `executionResult` is the failure JSON. No error. |
| F | transform, NO ACL, `acl_failure_result` filled | 200, the failure JSON | 200, the failure JSON | 200, the failure JSON |
| G | GraphQL on `incident`, no ACL | 200, rows | 200, `_results: []` | 200, `_results: []` |
| G2 | GraphQL, ACL with the role | 200, rows | 200, `[]` | 200, `[]` (not refused) |
| H | composite around A, no own ACL | 200 | 200 | 500, with the error of A |
| H2 | composite around F, no ACL | 200, the failure JSON inside | the same | the same |
| H3 | composite around D, own ACL with the role | 200 | 200 | 200 (the own ACL is not checked) |

A user with both test roles and `itil` got incident rows from G and G2. [TEST]

**What the test proves.** [TEST]

- An `execute` ACL with no role, no script and no condition lets every logged-in user run the data broker.
- "Every logged-in user" is the limit. Test UIBT-207 opened the same page as a public page for a guest. Data broker D then answered 403 (section 15.10.3). [TEST]
- Such an ACL also lets a user run the data broker who is refused by the route ACL (test UIBT-200, section 15.4.11). [TEST]
- `sys_ux_data_broker_transform.acl_failure_result` replaces the 403. The status is 200, with no error. The JSON is the `executionResult` itself. A normal answer has the shape `{"output":{...}}`. So a binding to `output.text` stays empty for the failure result.
- With no ACL at all, the failure result comes back for everyone, also for `admin`.
- GraphQL and composite data brokers need no `ux_data_broker` ACL. An ACL on them is not enforced.
- The table ACLs cut the data of a GraphQL data broker. Field ACLs were not tested. [UNSURE]
- A composite data broker fails with status 500 when an inner transform data broker refuses.

### 15.4.13 Access by role in four scope cases: prompt v1.0 tests T10 and T12

The checks ran on 2026-11-29 on dev435256, with UI Builder 30.1.12, by impersonation. [TEST] The admin session came from the "Open instance" link of the developer portal. No password was typed or set. Three test users were made with no password: `uibm.p10.viewer` (role `uibm_p10_viewer`), `uibm.p10.agent` (`uibm_p10_viewer` and `itil`) and `uibm.p10.itil` (`itil` only). Each check called `POST /api/now/ui/impersonate/<user sys_id>`, opened the URL and took a screenshot. The session went back to `admin` at the end. The detail is in `tests/prompt-v1/results-T10-T12.md`, last section.

The pages:

- T10/A is a Global experience from an update set. Its route ACL `now.uibm-p10.*` names `uibm_p10_viewer`. Its page has two variants: "Agent" (order 100) with the audience "UIBM P10 Agents", and the default variant (order 200). The audience has `role_names` = `itil` and an empty `roles` field.
- T10/C is the same experience from a Fluent source in `x_906694_uibm_p10`, with the ACL `x.906694.uibm-p10.*`. Its own role row was dropped at install, so its ACL names the role of T10/A (chapter 13, section 13.8.3).
- T12 has four experiences with one page each, all with a route ACL that names `itil`: Global (update set), a named app in global scope (update set), an `x_` app (update set) and a Fluent app.

| User | `/now/uibm-p10/home` (T10/A) | `/x/906694/uibm-p10/home` (T10/C) | The four T12 pages |
|---|---|---|---|
| Viewer | "Viewer view" | "Viewer view" | Access Denied on all four |
| Agent | "Agent view" | "Agent view" | page on all four |
| Itil only | Access Denied | Access Denied | not run |

What the run proves. [TEST]

- A variant audience by role works on a `/now/` experience and on an `/x/<vendor>/` experience. An audience with only `role_names` filled picks its variant.
- The route ACL refuses a user without its role in all four scope cases: Global, a named global app, an `x_` app and a Fluent app. Each refusal was the "Access Denied" page of section 15.4.9, with the text "Security constraints prevent access to requested page".
- The route ACL decides before the audience. The user with only `itil` matches the "Agent" audience, but is refused by the ACL.
- Impersonation by `POST /api/now/ui/impersonate/<user sys_id>` is a working test method for these checks. It needs no password.
- On the first sign-in, each user saw a "Work your way" tour dialog over the page. It is not part of the page under test. A tester must close it, or read past it, before reading the page.

The prompt v1.2 rerun repeated these checks on 2026-11-29, with all 17 checks as expected. [TEST] This time each path of T10 had its own role: `uibm_v10a_viewer` for path A and `x_906694_uibm_v10.uibm_v10_viewer` for path C. Two results are new.

- The two roles do not open each other's page. A user with only the path A role got Access Denied on the path C page, and the other way round.
- A user with only `itil` opened all four T12 pages. A user without `itil` got Access Denied on all four.

The detail is in `tests/prompt-v1.2/results-N.md`.

### 15.4.14 A real app with two roles: test OPS-1

Test OPS-1 is a game of 16 pages from the Fluent SDK (chapter 18, section 18.13.16). It has two roles of its own. The role `x_906694_opsfloor.player` contains `canvas_user` and `template_read_global`. The role `x_906694_opsfloor.lead` contains the player role. [PDI] A user with only the player role used the app in a browser on 2026-12-24.

| Part | Route ACL that decides | The player |
|---|---|---|
| Lobby, both games, High scores, Logbook | `x.906694.ops-floor.*`, role `player` | opened and worked, also saving a score [TEST] |
| Shift desk | `x.906694.ops-floor.shift-desk`, role `lead` | refused [TEST] |
| Wallboard, a second experience of the app | its own wide ACL, role `player` | opened [TEST] |

So a page by `Record()` rows, its data brokers, its table ACLs and its includes all work for a user without the role `admin`. [TEST] And one rule from section 15.4.11 is easy to miss: the ACL of one route replaces the wide ACL. It must name every role that may enter. A lead gets in here because the route ACL names `lead`.

**Error pages need their own route ACL.** The Wallboard uses the Portal App Shell and names two error pages in `sys_ux_page_registry.auth_routes`:

```json
{"custom404": "not-found", "custom403": "no-access"}
```

These pages are routes of the same experience, so the wide ACL with the role `player` covers them too. That ACL would refuse the very users who must see the error page. This is reasoning from the rule of section 15.4.11. The app has one more route ACL for each of the two pages, with the security attribute `UserIsAuthenticated` and no role: `x.906694.ops-floor-wallboard.no-access` and `x.906694.ops-floor-wallboard.not-found`. Both rows are on the instance. [PDI] No refused user opened the Wallboard, so the effect is not tested. [UNSURE] Chapter 13, section 13.8.3, has the Fluent call.

**A stock data broker can need an ACL of the app.** The search page of the app uses the stock data broker "Get Global Search Configurations" (`7e7ece495fd9921087a2067660731365`). Its stock ACLs name roles such as `workspace_user`, `agent_workspace_user` and `knowledge`, not the player role. The app adds its own `ux_data_broker` `execute` ACL for that sys_id with the role `player`. [PDI] The sources do not say that the player user ran the search. [UNSURE]

### 15.4.15 A save that the player cannot fake: test PONDLIGHT

A value that comes from the page can be any value, because the user controls the browser. The game of test PONDLIGHT sends no score. It sends the seed of the game and the presses. The server plays the game again with the same code and stores its own result. [TEST PONDLIGHT] A game of 1,997 steps took 611 ms on the server.

Two rules came out of it. They were run in Node, outside the instance. [PDI]

- **Make the row unique by a hash of the seed alone.** The table needs a unique index on that column. With the presses in the hash, a copy with one more press that changes nothing counts as a new game:

```js
var gameId = new GlideDigest().getSHA256Hex('seed ' + seed);
```

- **Drop presses that change nothing**, because a held key repeats.

Only an admin has played this game, so a save by a user with fewer roles is not tested. [UNSURE]

## 15.5 Table ACLs and data broker ACLs

These two kinds of ACL answer different questions.

| | Data broker ACL | Table ACL |
|---|---|---|
| `sys_security_acl.type` | `ux_data_broker` | `record` |
| `sys_security_acl.operation` | `execute` | `read`, `write`, `create`, `delete`, and the query operations `query_match` and `query_range` (section 15.5.1) |
| `sys_security_acl.name` | The sys_id of the data broker | A table name, `table.*` or `table.field` |
| Question | Can the user run this data resource? | Can the user see or change this record or field? |
| Who checks | The UX framework, before the data broker runs | The platform, when code or a query touches the record |

The classic ACL names are the table name, `table.*` and `table.field`. [VID 9CVzoJrA3_I 47:40]

The data broker ACL does not replace the table ACL.
A server script inside a transform data broker decides for itself if it respects table ACLs.

- The SOW data broker "Get Recent tasks" uses `GlideRecordSecure('task')`. Its execute ACL asks for `itil` or `interaction_agent`. [PDI] `GlideRecordSecure` is the query class that applies ACLs.
- The SOW data broker `sn_sow.Check for user roles` calls `gs.hasRole()` for each role in its input. Its execute ACL asks for `sn_sow.sow_user`. [PDI]

Table ACLs still apply in the finished page.

- Data in UI Builder pages and in workspace search is under ACL control. [VID rK7JuNJrLEw 46:52]
- Inline editing in a workspace list obeys ACLs. [VID w-TPY5-C0uw 44:10]
- A "+" entry for a new record needs the create right on the table. [VID md_6g9EdwaE 6:43]
- A playbook can hide a whole activity when the user cannot read its data. [VID PMGKlU5Komc 38:59]
- A declarative action can ask for write access in its record condition. Its server script can check write access for each selected record. [VID NA7ombR7EKI 5:51] [VID 5IBrV0N6Ir8 5:39]
- Notification tables are for admins only, by the shipped ACLs. [VID jK1PO0mlar4 20:20]
- The UI Builder home list once showed "rows removed by security constraints" in error. ServiceNow fixed it later. [VID OwlxigbrcMU 7:40]

A client-callable script include has its own ACL type, `client_callable_script_include`.
Saving such a script include asks for an ACL or makes one. [VID LdqBgEBhq_o 8:12]
The Share files hold 2 ACLs of that type. [SHARE]

### 15.5.1 Query ACLs: `query_match` and `query_range`

A query ACL is a table ACL with the operation `query_match` or `query_range`. [DOC]
It decides if a user may filter or sort on a field. [DOC]
The source is the documentation page `platform-security/access-control/query-acl-rule.md`. [DOC]

| `sys_security_acl.operation` | What it covers | Evidence |
|---|---|---|
| `query_match` | The exact tests: EQUALS, NOT_EQUALS, IN, NOT_IN, SAMEAS, NSAMEAS, ANYTHING, ISEMPTYSTRING, ISEMPTY, ISNOTEMPTY, ISNULL and ISNOTNULL | [DOC] |
| `query_range` | The range tests: STARTS_WITH, CONTAINS, `>=`, `<=` and BETWEEN. Sorting by the field also counts. | [DOC] |

**The default.** A field can have no query ACL of its own. Then read access to the field decides. [DOC]
On the PDI, the `*.*` `query_match` ACL applies in that case. [PDI]
It allows the filter only if the user can read the field. [PDI]
It uses the security attribute `HasRightsToReadIsTrue`. [PDI]

**First check read access.** A query ACL failure often has a read cause. [TEST] In the `sys_app.scope` test, a new `query_match` rule alone changed nothing. The Table API still answered 403, with the text "Field(s) present in the query do not have permission to be read". A read rule on the field removed the 403. The default `*.*` rule then let the filter pass. So add an explicit query ACL only when the role must filter on a field that it cannot read. Also check the parent tables. The closest read rule for `sys_app.scope` was `sys_scope.scope`, a rule of the parent table. [PDI]

**What the user sees.** A query ACL failure looks different in a list and in the Table API.

| Place | Result | Evidence |
|---|---|---|
| A list | The list drops the filter term. It shows the message "Part of the query on sys_app has been ignored because of insufficient access for 'query_match' operation on sys_app.scope". | [PDI] |
| The Table API | 403 "Insufficient rights to query records" | [TEST] |

**The example on the PDI.** A user with only the role `ui_builder_admin` filtered `sys_app` by `sys_app.scope`. [TEST]
No `sys_security_acl` row with the operation `query_match` exists for `sys_app.scope`. [PDI]
So the `*.*` `query_match` ACL applied. [PDI]
The read ACL `sys_app.*` has a script. It passes only a user with `admin` or a scope administrator of the app. [PDI]
The test user could not read the field, so the user could not filter on it. [PDI]
This is why the scope lookup of a custom component deploy fails for such a user. Section 12.7.16 of Chapter 12 gives the test. [TEST]

**The Fluent form.** The Fluent SDK writes a query ACL with `Acl()`, with the type `record`. [SDK]
The source is the SDK guide `docs/guides/security-guide.md`. [SDK]
The fragment below shows only the properties that the notes name.

```typescript
Acl({
    type: 'record',
    table: '<table>',
    field: '<field>',
    operation: 'query_match', // or 'query_range'
    decisionType: 'allow',
    roles: [/* Role objects */],
})
```

**The design rule.** List each field that a role without `admin` filters or sorts on.
Decide the `query_match` ACL and the `query_range` ACL for each of these fields.
Then test as a user with that role. Do not test as `admin`.
The role `admin` passes the read ACL of `sys_app.*`, so a test as `admin` does not show this failure. [PDI]

**A read rule with a condition (test OPS-1).** The shift plans of the game have a read ACL with a condition: a player reads ready and played plans, and own plans. The source of the app says that the wide platform rule then does not let a player sort by a column such as Mode. So the app has one `query_range` ACL for each plain column that a list sorts or filters by. Seven are on the instance: `state`, `mode`, `pace`, `seed`, `owner`, `sys_created_on` and `sys_updated_on`. [PDI] No source records the list before and after for a player. [UNSURE]
The free-text columns have no such ACL on purpose. A user who may filter on a column can count the matches, also of rows that the user cannot open. The count would tell what stands in the draft of somebody else. This is the design reason of the app, not a tested leak. [UNSURE]

## 15.6 Audiences: `sys_ux_applicability`

An audience is a named set of roles, with optional user criteria.
User criteria are `user_criteria` records that describe users by group, company and similar fields.
Speakers compare an audience to user criteria in the service catalog. [VID 5ZcP2cQ7uQw 1:38] [VID n5D6_2fdnP8 2:23]

The PDI has 66 shipped audiences. [PDI]
Most are in product scopes: `sn_sow_itsm_common` 8, `sn_cmdb_ws` 8, `sn_km_center` 5, `sn_sow` 5. Three are in `global`. [PDI]
Our Fluent tests added 2 more audiences, so the table now holds 68 rows. [TEST]

![Audience records and the records that use them](../diagrams/ch15-audience-records.svg)

### 15.6.1 `sys_ux_applicability` field by field

The table label is "Audience". The parent table is `sys_metadata`. The package is UX Framework. [PDI]

| Field | Label | Type | What it holds | Example | Evidence |
|---|---|---|---|---|---|
| `sys_ux_applicability.name` | Name | string, mandatory | The name of the audience | `Show Template View to Catalog Admins Only` | [PDI] |
| `sys_ux_applicability.api_name` | API Name | string | `<scope>.<name>` | `global.Public`, `sn_sow.SOW Common Audience` | [PDI] |
| `sys_ux_applicability.description` | Description | string | Free text | `CMDB Workspace User` | [PDI] |
| `sys_ux_applicability.active` | Active | boolean, default `true` | Turns the audience on or off | `true` | [PDI] |
| `sys_ux_applicability.role_names` | Role names | `user_roles` | Role names, joined by commas. This field wins over `roles`. | `itil`; `admin,sn_sow_admin.sn_sow_admin` | [PDI] |
| `sys_ux_applicability.roles` | Roles | `glide_list` to `sys_user_role` | Role sys_ids, joined by commas | `2831a114c611228501d4ea6c309d626d,e09d16f2c0a8016501281264b989e1db` | [PDI] |
| `sys_ux_applicability.sys_domain` | Domain | `domain_id`, default `global` | The domain. All rows hold `global`. | `global` | [PDI] |
| `sys_ux_applicability.sys_overrides` | Override | reference to `sys_ux_applicability` | An override link for domain separation | (empty) | [PDI] |

The help text of `roles` gives a clear rule: "Recommend do not use. This field uses role sys IDs to determine access. If "Role names" field is populated, this field does not take effect." [PDI]
So `role_names` is the field to write.
Role names keep their scope prefix, as in `sn_sow.sow_home`. [PDI]

Many shipped audiences still use `roles` only.
28 of the 68 rows fill `roles` and leave `role_names` empty. [PDI]
One of them is the audience "Public" (`global.Public`). Its `roles` holds `b0593b350a0a0aa7001d689e4542dc28`, the role `public`. [PDI]
Another is "Password Exclusion List Managers" (`global`), with two role sys_ids in `roles`. [PDI]
One row fills neither field. [PDI]
So the instance still reads `roles` when `role_names` is empty. Test UIBT-115 proved it. [TEST] An audience with a role sys_id in `roles` and an empty `role_names` chose the variant. When both fields are filled, `role_names` decides and `roles` is not read (section 15.6.8).
The other direction is tested. An audience with `role_names` only, and an empty `roles`, chose the variant in test UIBT-07 (15.6.7). [TEST]
On a Table API insert the instance filled `api_name` as `global.UIBM T07 Audience`. [TEST]

A community repository shows what the audience form wrote in October 2024. [GH]
The developer made two audiences in the user interface, each with one application role. [GH] [VID ws0r7SJjJvg 5:27]
Both rows hold the role sys_id in `roles`. Both leave `role_names` and `description` empty. [GH]

| `sys_ux_applicability.name` | `sys_ux_applicability.api_name` | `sys_ux_applicability.roles` | Evidence |
|---|---|---|---|
| Cafetria Management Manager View | `x_1183263_servic_0.Cafetria Management Manager View` | `d811f6c9536556109dac70c0a0490e6f` (the role `x_1183263_servic_0.manager`) | [GH] |
| Cafteria Management Admin View | `x_1183263_servic_0.Cafteria Management Admin View` | `7f1ce64953e156109dac70c0a0490e05` (the role `x_1183263_servic_0.admin`) | [GH] |

The names keep the spelling of the author.
The video shows that these audiences chose the variants as planned. [VID ws0r7SJjJvg 9:44]
So an audience with `roles` only worked on that instance. [GH] Our own test UIBT-115 shows the same (section 15.6.8). [TEST]

Two more facts come from the same files.

- The developer renamed both audiences. `api_name` changed with `name`. [GH] So `api_name` is not a stable key.
- A deleted audience in the files had no role at all. [GH] So the form can save an audience with no role.

An older video reports a defect: "Audiences are currently case sensitive". The speaker advises lower-case role names. [VID tEdB-0AZzyU 34:40]
The speaker called it a defect of one patch. On dev435256 the defect is not there. [TEST] In test UIBT-115 the value "UIBM_T1_A" in `role_names` matched the role `uibm_t1_a`. So role names match without regard to case (section 15.6.8).

### 15.6.2 The tables that attach an audience

| Table | Label | What it attaches | Fields | Rows on PDI | Evidence |
|---|---|---|---|---|---|
| `sys_ux_applicability_m2m_screen` | Screen Applicability | An audience to a variant | `applicability`, `screen`, `order` (default 0), `active` (default `true`) | 132 | [PDI] |
| `sys_ux_applicability_m2m_list` | List Applicability | An audience to a workspace list (`sys_ux_list`) | `applicability`, `list`, `active`, `order` (label "Order [DO NOT USE]") | 102 shipped, 106 with our Fluent tests | [PDI] [TEST] |
| `sys_ux_applicability_m2m_layout` | Layout Applicability | An audience to an action layout (`sys_ux_form_action_layout`) | `applicability`, `action_layout` (label "Layout"), `order`, `active` | 0 | [PDI] |
| `sys_ux_m2m_interoperable_route_applicability` | Cross-experience route applicability | An audience to a shared route (`sys_ux_interoperable_route`) | `audience`, `interoperable_route` (label "Cross experience route") | 0 | [PDI] |
| `m2m_app_theme` and `m2m_app_config_theme` | (theme links) | An audience to a theme | `applicability` | (see Chapter 11) | [DOC] [SHARE] |

A list with an audience shows only to that audience; admins bypass the check. [VID 8VvQZMAS0tE 8:25] Test UIBT-07 saw the same bypass for an audience on a variant (15.6.7). [TEST]
An empty Applicability on a theme row means all users. [DOC]
A Share project binds a theme to the audience "Public" in `m2m_app_config_theme.applicability`. [SHARE]
A video shows the full chain for a theme by role: a role, an audience, the Applicability on `m2m_app_theme`, then the role on the user. Without the role, the user gets the Polaris theme. [VID BXSbZBA_5yo 38:14]
Three more videos say that theme style rows reuse the same audience record. [VID 0XKjy2GaOHE 11:22] [VID 1CEXKORgWXE 1:43] [VID zuITYAOBlUU 43:23]
One speaker says that theme variants can also have an applicability. [VID GfCCcR7gVoI 20:55]

### 15.6.3 User criteria: include and exclude

Two tables add user criteria to an audience. Their package is "UX Framework User Criteria". [PDI]

| Table | Label | Field | Field label | Rows on PDI | Evidence |
|---|---|---|---|---|---|
| `sys_ux_criteria_m2m_inclusion` | User Criteria Inclusion | `applicability`, `user_criteria`, `active` | `user_criteria` has the label "Can Read" | 3 | [PDI] |
| `sys_ux_criteria_m2m_exclusion` | User Criteria Exclusions | `applicability`, `user_criteria`, `active` | `user_criteria` has the label "Cannot Read" | 2 | [PDI] |

Shipped examples:

- The audience "SOW Service Desk Landing Page Audience" has `role_names` = `itil` and the inclusion "Service Desk Group Inclusion". [PDI]
- The audience "SOW Service Desk Landing Page Audience Granular" has `role_names` = `sn_sow.sow_home` and the same inclusion. [PDI]
- The audience "SOW Service desk Incident Overview" has `role_names` = `itil,sn_incident_write`. It excludes the user criteria "Service desk agent role" and "Service Desk Group Inclusion". [PDI]
- The audience "KC Contributor Audience" has no roles. Its description says that the user criteria decide access. Its inclusion is the user criteria "KC Knowledge Base Contributors". [PDI]

All 5 rows in the two tables are active. [PDI]

**The property.** The system property `glide.ux.user_criteria_enabled` turns user criteria on.
Its description is "Enable use of User Criteria records instead of Roles fields for UX Framework variants". [PDI]
Its value on the PDI is `false`. [PDI]
The official documents say that audiences need this property set to `true` to target by role, department, group, location or company. [DOC]

![The Audience form of "SOW Service Desk Landing Page Audience". It shows no user criteria related lists. An info message names `glide.ux.user_criteria_enabled`.](../images/req-ch15-02.jpg)

**The sources disagree on how roles and user criteria combine.**

- The property description says "instead of Roles fields". [PDI]
- The audience form shows this message: "User criteria can be applied when the property is true and no role is associated to the audience". A speaker reads it as: roles and user criteria cannot be on one audience together. [VID ws0r7SJjJvg 5:27]
- But SOW ships audiences that have both a role and an inclusion. [PDI]
- A SOW engineering speaker describes tier 1 as "`itil` + member of Service Desk group". That reading needs both to apply. [VID 74_UkoNGIfE 11:40]

The notes do not settle the rule. [UNSURE]
The PDI property is `false`, so no read-only check can settle it either.

More statements on user criteria:

- When the property is true, the audience form shows the related lists **User criteria inclusions** and **User criteria exclusions**. [VID ws0r7SJjJvg 5:27]
- You must save a new audience before the user criteria lists work. [VID gIw06ID_1KY 25:20]
- A ServiceNow speaker said that support "would have to activate" user criteria for audiences "because there are some performance implications". [VID sOQzachwvCc 16:15]
- The same speaker said: "the user criteria plugin must be enabled by support". [VID sOQzachwvCc 38:56] This is older than the property documents. The sources disagree. [UNSURE]
- One speaker had trouble with user criteria and uses roles. [VID 8VvQZMAS0tE 8:25]
- In SOW, a redirection property also gates the user criteria path; see Chapter 9. [VID gIw06ID_1KY 23:09]
- The same video builds an audience from a user criteria record that names a group (`user_criteria.group`). [VID gIw06ID_1KY 23:09]
- One speaker says that "something with parity to user criteria was released" for audiences. With user criteria on, you combine roles, users and more in the classic user interface. [VID 9cmCOxE2gaY 51:25]
- A video description lists these audience condition types: role, group, "User Criteria (if using Adaptive Experiences)" and custom conditions. No other source confirms the list. [VID n5D6_2fdnP8 description] [UNSURE]
- The SOW setting for the Overview tab works by user criteria. It did not work in one demo. [VID w-TPY5-C0uw 53:10] [UNSURE]

The official documents list seven audience targets: Role, Group, User, Company, Department, Location, Script. [DOC]
The tables on the PDI support roles directly and the others through `user_criteria`. [PDI]

### 15.6.4 How an audience chooses a variant

A page can have many variants. Each variant is a `sys_ux_screen` row under one screen collection (`sys_ux_screen_type`).
A variant can have audiences, a condition, or both.

![Variant settings with audience and condition](../images/08-variant-settings.jpg)

The rules that the sources state:

1. The engine checks variants from the lowest `sys_ux_screen.order` to the highest. [VID VEwmfs3HHwI 42:50] Test UIBT-07 confirms it: the variant with `order` -10 came before the variant with `order` 0. [TEST]
2. For each variant it checks the audience and the conditions. A variant fits when the audience and the conditions both pass. [VID VEwmfs3HHwI 42:20] [VID jPsoEgePh_I 17:50]
3. The first variant that fits is shown. A user outside the audience of the first variant falls through to the next variant (test UIBT-07). [TEST] Tests UIBT-109, UIBT-115 and UIBT-206 give the complete rule, with the condition step and the tie rule (section 15.6.8). [TEST]
4. The official documents say that each audience has an Order: "The lower the number the higher the priority". [DOC] In test UIBT-115 the field `sys_ux_applicability_m2m_screen.order` played no part in the choice. [TEST]
5. **Open URL path** "checks the audience, conditions, and condition order, and then opens the appropriate variant". [DOC]

A role audience does not stop `admin`. Test UIBT-07 proved it on UI Builder 30.1.12 on dev435256 (15.6.7). [TEST]
The audience held only `uibm_t07_role`. The user `admin` does not have that role and still got the audience variant. [TEST]
A user with the role gets the audience variant at the same URL. [TEST] [VID -OicoBuL4pY 6:23]
A user without the role, who is not an admin, gets the default variant. [TEST]
Two videos say that an admin without the role of the audience does not get the audience variant. They may describe an older version or a slip. [VID tEdB-0AZzyU 34:40] [VID -OicoBuL4pY 5:09]

The SOW "Home" collection shows the pattern. [PDI]
Four of its variants are in the scope `sn_sow_itsm_common`. The variant "Service desk landing page SNC" is in `sn_sow_inc`. [PDI]
All 13 `sys_ux_applicability_m2m_screen` rows of these variants are active. [PDI]

| `sys_ux_screen.order` | `sys_ux_screen.active` | Variant | Audiences, with `sys_ux_applicability_m2m_screen.order` |
|---|---|---|---|
| 50 | `true` | Service desk manager landing page SNC | Service desk managers (0) |
| 100 | `false` | Service desk landing page SNC | SOW Common Audience (100), Service desk agents (0), SOW Service Desk Landing Page Audience Granular (200), SOW Service Desk Landing Page Audience (300) |
| 200 | `false` | Tier2/3 specialist landing page SNC | SOW Tier 2/3 landing page Audience (100), SOW Tier 2/3 Landing Page Audience Granular (200) |
| 1000 | `true` | Service desk landing page PAR SNC | SOW Common Audience, SOW Service Desk Landing Page Audience, the Granular audience, Service desk agents (all 0) |
| 2000 | `true` | Tier2/3 specialist landing page PAR SNC | SOW Tier 2/3 landing page Audience, the Granular audience (both 0) |

The audiences behind these variants: [PDI]

| `sys_ux_applicability.name` | `sys_ux_applicability.role_names` | User criteria |
|---|---|---|
| Service desk managers | `sn_sow_itsm_common.sn_service_desk_manager` | (none) |
| Service desk agents | `sn_service_desk_agent` | (none) |
| SOW Common Audience | `admin,sn_sow_admin.sn_sow_admin` | (none) |
| SOW Service Desk Landing Page Audience | `itil` | Inclusion: Service Desk Group Inclusion |
| SOW Service Desk Landing Page Audience Granular | `sn_sow.sow_home` | Inclusion: Service Desk Group Inclusion |
| SOW Tier 2/3 landing page Audience | `itil` | (none) |
| SOW Tier 2/3 Landing Page Audience Granular | `sn_sow.sow_home` | (none) |

The most narrow audience has the lowest order, 50. The wide defaults have the highest orders. [PDI]
A variant with several audiences fits if the user is in any one of them. The data suggests this, because "Service desk landing page PAR SNC" lists audiences for admins and for agents. Test UIBT-115 proved it. [TEST]
`sys_ux_applicability_m2m_screen.order` plays no part in the choice. Test UIBT-115 swapped the values 5 and 10 on two link rows, and the result did not change. [TEST]

Two variants can share one order.
In the community application "Cafteria Management Workspace", two variants of one page both have `sys_ux_screen.order` = 0. [GH]
Each variant has one `sys_ux_applicability_m2m_screen` row with `order` = 0 and `active` = `true`. [GH]
One row points to the manager audience and one to the admin audience. [GH]
So only the audience separates the two variants. [GH]
The files do not show which variant a user with both roles gets. Test UIBT-109 built the same set-up. [TEST] A user in both audiences gets the variant with the lower `sys_ux_screen.sys_id`. An audience gives no priority (section 15.6.8).

A SOW speaker describes the tiers in words. Tier 1 is: the service desk agent role; admins; `itil` and a member of the Service Desk group. Tier 2 is: `itil` and not in the Service Desk group. [VID 74_UkoNGIfE 11:40]
The speaker adds a "SOW home" role with the same group rule for each tier. [VID 74_UkoNGIfE 11:40]
On the PDI that role is `sn_sow.sow_home`, in the two "Granular" audiences. [PDI]

Videos give more audience examples: `admin`; "CAB manager" with several roles; "HR case writer"; and "GRC users". [VID -OicoBuL4pY 2:30] [VID UIpIx6n_uyg 39:51]

### 15.6.5 Audiences in UI Builder

- Add an audience to a variant with **Edit audience**, then **Add audience**. [VID i6YusOVasao 21:07]
- The create-variant step has the fields **Audiences** and **Conditions**. [DOC]
- Our test variant "Home default" had no audience. UI Builder wrote no `sys_ux_applicability_m2m_screen` row for it. [TEST]
- With an audience, UI Builder writes one `sys_ux_applicability_m2m_screen` row for each audience on the variant. A community repository shows the row: `order` = 0 and `active` = `true`. [GH]
- In that repository, the developer first picked the wrong audience and then corrected it. The row has one update and no second row. [GH] [VID ws0r7SJjJvg 7:28] Test UIBS-15 confirmed it on UI Builder 30.1.12. [TEST] Manage audiences > another audience > Save updated the same `sys_ux_applicability_m2m_screen` row (`applicability` changed, `sys_mod_count` 1). No second row came. `sys_ux_screen` was not touched.
- An experience can limit access by its own role. Then a variant may need no audience. [VID Ps2r2KlCA-U 3:26]
- A test set-up from a video: a group carries the access role and has two members. Each member gets a different application role. Impersonation then shows the matching variant. [VID ws0r7SJjJvg 9:44]

### 15.6.6 Audiences in the Fluent SDK

The function `Applicability()` writes one `sys_ux_applicability` row. [SDK]

| Property | Type | Default | Writes to | Evidence |
|---|---|---|---|---|
| `$id` | id, required | | `sys_id` | [SDK] |
| `name` | `string`, required | | `sys_ux_applicability.name` | [SDK] |
| `description` | `string` | `''` | `sys_ux_applicability.description` | [SDK] |
| `active` | `boolean` | `true` | `sys_ux_applicability.active` | [SDK] |
| `roles` | `string[]` or `Role[]` | `[]` | `sys_ux_applicability.roles`, as one comma-joined string with no repeats | [SDK] |
| `roleNames` | `string`, comma-separated role names | `''` | `sys_ux_applicability.role_names` | [SDK] |

The documents say: "Use either `roleNames` (comma-separated string) or `roles` (typed array) -- not both." [SDK]
The build has no check for this rule. [SDK]
One document example writes `roles: ['admin']`, a role name. The build writes that string as it is into `sys_ux_applicability.roles`. [SDK]
That field expects sys_ids. The Table API turns a role name in `roles` into the sys_id, and that works (test UIBT-115). [TEST] A raw name in the field, as a Fluent build or an update set writes it, was not tested. [UNSURE]
The safe forms are `Role` objects in `roles`, or names in `roleNames`. [SDK]
Because `role_names` wins on the instance, `roleNames` is the better choice. [PDI]

```typescript
Applicability({
    $id: Now.ID['itil_applicability'],
    name: 'ITIL Users',
    description: 'Visible to ITIL and admin roles',
    roleNames: 'itil,admin',
})
```

Our Fluent test used `roleNames: 'itil,admin'` and the build wrote one `sys_ux_applicability` row and two `sys_ux_applicability_m2m_list` rows. [TEST]
The Fluent SDK has no API to attach an audience to a variant. Chapter 13 lists what the SDK cannot do.

### 15.6.7 An audience on a variant: test UIBT-07

Test UIBT-07 ran on 2026-11-28 on dev435256, with UI Builder 30.1.12. [TEST]
It wrote the experience "UIBM T07" (path `uibm-t07`) by Table API. The page has two variants.

| Row | Values |
|---|---|
| `sys_ux_screen` "UIBM T07 Home audience" | the same `screen_type` as the default variant, `order` = `-10` |
| `sys_ux_screen` of the default variant | `order` = `0` |
| `sys_ux_applicability` "UIBM T07 Audience" | `role_names` = `uibm_t07_role`, `roles` empty, `active` = `true` |
| `sys_ux_applicability_m2m_screen` | `screen` = the audience variant, `applicability` = the audience, `order` = `0`, `active` = `true` |

All inserts answered 201. The instance filled three fields of the audience row. [TEST]
`sys_ux_applicability.api_name` became `global.UIBM T07 Audience`. `sys_domain` became `global`. `sys_domain_path` became `/`.

| User | Heading on `/now/uibm-t07/home` | Variant |
|---|---|---|
| `uibm.t07.with` (`uibm_t07_role` and `canvas_user`) | "AUDIENCE variant clicks: 0" | audience variant, `order` -10 |
| `uibm.t07.without` (`canvas_user` only) | "Clicks: 0" | default variant, `order` 0 |
| `admin` | "AUDIENCE variant clicks: 0" | audience variant |

**What the test proves.** [TEST]

- An audience row with `role_names` only is enough. The `roles` list can stay empty.
- One `sys_ux_applicability_m2m_screen` row attaches the audience to the variant.
- The engine tries the variant with the lowest `sys_ux_screen.order` first.
- A user outside the audience falls through to the next variant.
- `admin` passes a role audience without the role. Two videos say otherwise. They may describe an older version or a slip (15.6.4).

Both test users have `canvas_user`, because the experience has no route ACL of its own (15.4.9).
The test did not open the variant in UI Builder. It did not import the rows by update set.

### 15.6.8 The complete variant rule and the audience fields: tests UIBT-109 and UIBT-115

Tests UIBT-109 and UIBT-115 ran on 2026-11-28 on dev435256, with real logins of four test users. [TEST]
Test UIBT-109 used 20 routes of the experience `uibm-t109`. Each variant shows a heading with its own label. One rule fits all 60 results.

**The rule.** [TEST]

1. Drop inactive screens (`sys_ux_screen.active` = false).
2. Drop screens whose audience the user is not in. A screen with no audience row fits everyone. If no screen is left, the user gets "Access Denied".
3. Look at `sys_ux_screen.screen_condition`. Screens whose condition fits the route parameters come first. Drop screens whose condition does not fit. Screens with no condition come after all fitting ones. If only non-fitting screens are left, the user gets "Page not found".
4. Inside the group, take the lowest `sys_ux_screen.order`.
5. In a tie, take the lowest `sys_ux_screen.sys_id`.

Test UIBT-109 proved steps 1, 2, 4 and 5. Test UIBT-206 added step 3 and tested all steps together (below). [TEST]
The server does the audience step. The HTML document of the page lists only the screens that are left for this user (test UIBT-206). [TEST]

- An audience gives no priority. A user in the audience of a variant with `order` 10 still gets the default variant with `order` 0.
- The name, the creation order and the sys_id of the macroponent do not matter.
- The tie rule is the opposite of the rule for page properties and routes. There the HIGHER sys_id wins (test UIBT-103).
- No screen is left because of audiences: the user gets "Access Denied", with the text "Security constraints prevent access to requested page".
- No active screen at all: the user gets "Page not found".

| Route | Variants (all `order` 0 unless said) | `canvas_user` only | role a | role b | roles a and b |
|---|---|---|---|---|---|
| `tie1` to `tie5` | two or three variants with no audience | lowest sys_id | lowest sys_id | lowest sys_id | lowest sys_id |
| `aud` | audience A on the low sys_id, audience B on the high sys_id, no default | Access Denied | A | B | A (low sys_id) |
| `aud2` | audience A on the high sys_id, audience B on the low sys_id | Access Denied | A | B | B (low sys_id) |
| `audmix2` | audience A on the high sys_id, no audience on the low sys_id | no-audience variant | no-audience variant | no-audience variant | no-audience variant |
| `highaud` | audience A with `order` 10, default with `order` 0 | default | default | default | default |
| `inact` | inactive variant with `order` -10, default 0 | default | default | | |
| `inact2` | one screen, inactive | "Page not found" | "Page not found" | | |
| `nodef` | one screen with audience A | Access Denied | page | Access Denied | page |

**Scripted conditions on a top-level variant do nothing.** [TEST]

- A `sys_ux_screen_condition` row with a script that returns false did not hide the variant.
- Two script rows on one screen had no effect either.
- A script `gs.hasRole('uibm_t1_a')` did not keep user b away from the variant.
- The Table API refuses such a row. The business rule "Disallow scripted conditions for screens" answers: "Scripted conditions are supported only for viewports and not for top level screen variants".
- An update set commit lets the rows in. The run time then ignores them.

Test UIBT-109 did not try a condition inside a viewport, where the business rule allows the rows. It did not mix in the string `sys_ux_screen.screen_condition` (section 15.7.1). Test UIBT-206 did both.

**The rule with conditions (test UIBT-206).** [TEST] The experience `uibm-t206` has routes with the required route field `kind`. The condition is `kind=x`. The URL `/now/uibm-t206/<route>/x` fits it, and `/y` does not. Audience A holds the role `uibm_t1_a`, and audience B holds `uibm_t1_b`. "Low" and "high" mean the `sys_ux_screen.sys_id`.

| Route | Variants | `canvas_user` only | role a | roles a and b |
|---|---|---|---|---|
| `five/x` | F1 condition + A, order 5; F2 condition, order 10; F3 audience B, order -10; F4 and F5 plain, order 0 | F2 | F1 | F1 (not F3 at -10) |
| `five/y` | the same; the condition does not fit | F4 (low) | F4 | not run |
| `m1/x` | condition, order 10; plain, order -10 | condition | condition | not run |
| `m2/x` | condition + A, order 0, high; plain, order 0, low | plain | condition | condition |
| `m3/x` | condition, order 0; audience A plain, order -10 | condition | condition | condition |
| `m4/x` | two conditions, equal order | low sys_id | low sys_id | not run |
| `m5/x` | condition `kind=y`, order -10; default, order 0 | default | default | not run |
| `m6/x` | condition, order 10; condition, order 5 | order 5 | order 5 | not run |
| `m7/x` | condition + A, low; condition + B, high; both order 10; default | default | A | A (low sys_id) |
| `m8/x` | condition + A, order 10; audience B plain, order -10; default 0 | default | condition | condition |
| `m9/x` | only condition + A | Access Denied | page | page |
| `m9/y` | the same; the condition does not fit | Access Denied | "Page not found" | not run |

- A fitting condition ranks above `order`. It also ranks above an audience variant with a lower order.
- The audience filter comes first. A user outside the audience never gets the condition variant.
- A user in the audience, with a condition that does not fit and no default variant, gets "Page not found". A user outside the audience gets "Access Denied".

**Scripted conditions inside a viewport changed nothing by URL (test UIBT-206).** [TEST]

- The Table API accepted all 13 `sys_ux_screen_condition` rows. The business rule lets them in for a viewport route.
- The nested pages were opened by URL, `/now/uibm-t206/vp/sub/<route>`.
- A script that returns false did not hide the variant.
- A script that returns true gave the variant no priority.
- A script `gs.hasRole('uibm_t1_a')` did not keep a user without that role away.
- Only `sys_ux_screen.order` and the audience decided. An audience on the same variant did filter.
- The document named the chosen variant with `"applicable":true,"condition":""`. The route had `"hasRouteConditionScript":false`.

So how two script rows of one screen are joined is still not known. [UNSURE] The test opened the nested page by URL only. A viewport that is loaded by an event handler or by tabs was not tested. The field `conditions_params_mapping` was not tested. [UNSURE]

**The audience fields (test UIBT-115).** [TEST] Each route has an audience variant with `order` -10 and a default variant with `order` 0.

| What the test set | Result |
|---|---|
| `sys_ux_applicability.roles` = a role sys_id, `role_names` empty | Works. A user with the role gets the audience variant. |
| A role NAME sent in `roles` through the Table API | The Table API stored the sys_id. Works. |
| `role_names` = "UIBM_T1_A" (upper case) | Works. Names match without regard to case. |
| `roles` = role a, `role_names` = role b | `role_names` wins. User a gets the default variant, and user b gets the audience variant. |
| Two audiences on one screen | One of them is enough. |
| `sys_ux_applicability_m2m_screen.order` 10 and 5, then 5 and 10 | No effect. The lower screen sys_id won in both runs. |
| `sys_ux_applicability.active` = false | The audience STILL filters. The field does not switch it off. |
| `sys_ux_applicability_m2m_screen.active` = false (the link row) | The restriction is gone. The variant fits everyone. |
| An audience with no role in both fields | Fits everyone. |

**Lists.** A list with no `sys_ux_applicability_m2m_list` row is hidden from users without the role `admin`. [TEST]

- The workspace `/now/uibm-t50/list` has four lists on `incident` in one category.
- A user with `itil` saw only the list whose audience holds `itil`.
- The two lists with no link row did not show. The list whose audience the user is not in did not show.
- A user with `canvas_user` and no `itil` got "No lists available" and "You can request list access from your admin."
- `admin` sees a list with no link row (test UIBT-51).

So for normal users a list needs an audience link row. `sys_ux_list` also has its own fields `roles` and `groups`. They were not tested. [UNSURE]

## 15.7 Screen conditions

A screen condition is a second filter on a variant. It looks at the page data and not at the user.
Chapter 3 gives the full field tables. This section shows the parts that matter for security.

### 15.7.1 `sys_ux_screen.screen_condition`

The field holds a condition in encoded query style. [PDI]
68 of the 1926 screens on the PDI have one. [PDI]

| Form | Example | Evidence |
|---|---|---|
| A route field or parameter | `table=sys_email`, `table=sc_request` | [PDI] |
| A parent field | `parent.table=incident^parent.sysId!=-1`, `parent.table=interaction` | [PDI] |
| Script data | `__script_data__.record.variantToLoad=CatalogItemPageSNC` | [PDI] |

In UI Builder, you set conditions with drop-down lists or with an encoded query string. [DOC]
A variant with a fitting condition comes before every variant with no condition, at any `sys_ux_screen.order` (test UIBT-206, section 15.6.8). [TEST]

### 15.7.2 `sys_ux_screen_condition`: a server script on one variant

The table `sys_ux_screen_condition` holds a server script for one variant. The PDI has 31 rows. All have `scripted_condition` = `true`. [PDI]
Such a row works only for a variant inside a viewport. On a top-level variant it does nothing, and the Table API refuses the insert (test UIBT-109, section 15.6.8). [TEST]

| Field | Label | Type | What it holds | Evidence |
|---|---|---|---|---|
| `sys_ux_screen_condition.screen` | Screen | reference to `sys_ux_screen` | The variant | [PDI] |
| `sys_ux_screen_condition.scripted_condition` | Scripted Condition | boolean, default `false` | `true` when the script decides | [PDI] |
| `sys_ux_screen_condition.script` | Script | script | The server script | [PDI] |
| `sys_ux_screen_condition.conditions_params_mapping` | Parameter Mapping | JSON | Maps controller outputs to `params.data.*` of the script | [PDI] |
| `sys_ux_screen_condition.is_result_memoizable` | Cache Result | boolean, default `true` | "Set to false if script needs to re-evaluate on screen loads or changes" | [PDI] |
| `sys_ux_screen_condition.screen_condition` | Screen Condition | string | Empty on the sampled rows | [PDI] |
| `sys_ux_screen_condition.active` | Active | boolean, default `true` | | [PDI] |

The script runs on the server, so it can check rights.
One shipped sample script calls `new GlideRecordSecure(`. [PDI]
Another reads a system property:

```javascript
return gs.getProperty("glide.ui.show_template_bar." + params.table, true) == "true";
```

The SOW variant "Playbook SNC" uses this script and mapping. [PDI]

```javascript
(function showPlaybookTab(params) {
    return new sn_sow.SOWDefaultRecordRouteUtil().hasPlaybook(params.data.table, params.data.sysId);
})(inputProperties);
```

```json
{"type":"MAP_CONTAINER","container":{"table":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["sowrecordctrl","inputs","inputTable"]}},"sysId":{"type":"DATA_OUTPUT_BINDING","binding":{"address":["sowrecordctrl","inputs","inputSysId"]}}}}
```

A short mapping form also exists: `{"table": "@data.table"}`. [PDI]

### 15.7.3 `sys_ux_screen_type_condition_script`: a script for the whole page

This table holds one server script for a screen collection. The PDI has 3 rows. [PDI]
The script returns an object. Its keys become usable in `sys_ux_screen.screen_condition` as `__script_data__.<namespace_key>.<key>`. [PDI]
The fields are `name`, `description`, `screen_type`, `namespace_key`, `object_keys`, `script` and `active`. [PDI]

The default script comment states one limit: "params are limited to the required parameters of the route". [PDI]

### 15.7.4 Cross-experience routes

A page can be shared with another experience.
The route field `sys_ux_app_route.interoperable` has the label "Use across experiences". [PDI]
Its help text says: "The variant audiences and conditions for this page will still apply when used in other experiences." [PDI]
So sharing a page does not remove its audience checks.
The shared route record is one `sys_ux_interoperable_route` row. The PDI has 4 rows. [PDI]

| Field | Label | Type | Evidence |
|---|---|---|---|
| `sys_ux_interoperable_route.source_route` | Source route | reference, mandatory | [PDI] |
| `sys_ux_interoperable_route.target_experience` | Target experience | reference, mandatory | [PDI] |
| `sys_ux_interoperable_route.interoperable_name` | Name | string | [PDI] |
| `sys_ux_interoperable_route.interoperable_order` | Evaluation order | integer, default 0 | [PDI] |
| `sys_ux_interoperable_route.interoperable_condition` | Evaluation condition | string | [PDI] |
| `sys_ux_interoperable_route.advanced` | Use scripted evaluation condition | boolean, default `false` | [PDI] |
| `sys_ux_interoperable_route.interoperable_scripted_condition` | Script | script | [PDI] |
| `sys_ux_interoperable_route.screens` | Screens | `glide_list` | [PDI] |
| `sys_ux_interoperable_route.alias_route` | Alias route | string | [PDI] |
| `sys_ux_interoperable_route.active` | Active | boolean, default `true` | [PDI] |

So the shared route can add its own condition and its own script. [PDI]
It can also add its own audiences through `sys_ux_m2m_interoperable_route_applicability`. [PDI]
The 4 shipped rows have an empty condition and `advanced` = `false`. [PDI]

## 15.8 Role checks inside page JSON and other records

Some role checks are not ACLs and not audiences. They are keys inside JSON or fields on other records.

| Where | Key or field | What it does | Example | Evidence |
|---|---|---|---|---|
| Page property `chrome_toolbar` (`sys_ux_page_property.value`) | `availability.roles[]`, `availability.plugin` | Meant to show a toolbar button only to users with a role, or only when a plugin is active. In test OPS-1 the shell drew the icon for a user without the role too (chapter 9, section 9.4.4). Do not use it as access control. | `roles: ["itil,sn_sow.sow_home,sn_sow_srm.srm_responder"]` | [PDI] [TEST] OPS-1 |
| Page property `chrome_tab` | `condition.tableDescription.canCreate`, `condition.roles[]`, `condition.plugin` | Shows a "+" new-record entry only when the user can create on the table and has a role | `condition:{ tableDescription:{table:"incident", canCreate:true}, roles:["sn_incident_write","itil"] }` | [PDI] [VID YKHqQ7Rm-Wo 2:05] |
| Page property `chrome_header` | `_roles` arrays | Gate one header item by role | (see Chapter 9) | [PDI] |
| Page property `chrome_header` | `privatePage`, `publicPage` | Separate settings for users who are logged in and users who are not | `publicPage: { menuEnabled: false, searchEnabled: false, logoRoute: {}, actionButtons: [] }` | [TEST] |
| Page property `chrome_footer` | `public_page` | Footer settings for a public page | `{"public_page":{"enable_footer_topbar":false, ...}}` | [TEST] |
| `sys_ux_page_element_m2m_role` | `element`, `role`, `group` | Limits a page element of the older page model to a role or group. One row on the PDI. | `role` = `sn_incident_read` | [PDI] |
| `sys_ux_route_permission` | `route`, `type` (`read` or `write`, default `read`), `users`, `groups`, `roles`, `active` | "UX Dashboard Route Permission". One row on the PDI. It names two users and no group or role. | `type` = `write` | [PDI] |
| `sys_ux_composite_data_template_predicate` and `sys_ux_composite_data` | `required_roles` | Role limit on a view configuration of the Entity View Action Mapper. Empty on sampled rows. | (empty) | [PDI] [SHARE] |
| Declarative action records | conditions, `required_roles`, exclusions | Decide which actions a user sees; see Chapter 10 | "Caller is not empty" | [VID gIePb4VuGaY 19:15] [VID LxXg-txitj4 11:38] |
| Workspace list | **Edit fixed filter** | Sets a filter that users cannot change | | [VID z27BOcWKqQM 21:48] |
| Search sources | roles and groups | Limit a search source | | [VID 3XFU6AkiAMU 6:08] |
| Unified Navigation menus | Roles and Hidden roles | Hidden roles win over Roles | | [VID fnMZc1ETaFk 3:24] |
| Calendar component | `security.allowCreate` | Allows or blocks creating events | | [VID cGrj_NuyAX0 39:22] |
| Workspace View Rules | Roles | A view rule can name roles | | [VID M1lsoidXHzw 17:33] |
| List menu | role checks | The list modules that a user sees depend on the roles of the user | | [VID MLkK8OM-DIA 45:08] |
| Playbook activity overrides | roles | An override can depend on a role. In the demo, the employee role can edit and the fulfiller role can only read. | | [VID 1vGhqvw0MqE 15:05] |
| Response templates and record templates | Group visibility, User and Group fields | Limit who can use a template | | [VID 5y_QAgwPqb8 1:43] [VID ULqNXRtQMfc 0:54] |
| Dashboards | sharing | Share with users, groups or roles, as viewer or editor | | [VID UbaWWaRoFz8 11:19] [VID 5KX_W8jMy2E 43:43] |
| Change model | read roles, user criteria, "can write" | Limits who can read and write a change model | | [VID 096isardYLw 29:00] |

In the toolbar JSON, the `roles` array holds one string with commas, exactly as stored. [PDI]
The shipped Unified Navigation menus are also under ACL protection. [VID svsT5rco43Q 29:13]
A role can gate one action. In one demo, the action "kill process" shows only for users with the right. [VID 9w7dS7y7W0w 45:30]
The HR service list follows the access of the subject person. [VID QZaDPqlX6mw 45:54]
Per-route `chrome_header` rows can differ for users who are logged in and users who are not. [VID 3KDrbJK25FA 34:23]

### 15.8.1 Two small permission tables

Two tables in the list above need more detail. Both belong to older models.

**`sys_ux_route_permission`.** The table label is "UX Dashboard Route Permission". [PDI]
One row gives users, groups or roles a `read` or `write` right on one route.

| Field | Type or values | What it holds | Evidence |
|---|---|---|---|
| `sys_ux_route_permission.route` | reference to `sys_ux_app_route` | The route that the row shares | [PDI] [GH] |
| `sys_ux_route_permission.type` | `read` or `write`, default `read` | The right that the row gives | [PDI] [GH] |
| `sys_ux_route_permission.users` | list of sys_ids | Users with the right | [PDI] [GH] |
| `sys_ux_route_permission.groups` | list of sys_ids | Groups with the right | [PDI] [GH] |
| `sys_ux_route_permission.roles` | list of sys_ids | Roles with the right | [PDI] [GH] |
| `sys_ux_route_permission.active` | boolean | Turns the row on or off | [PDI] [GH] |

A GitLab repository holds two rows for one route. [GH]
The first row has `type` = `write` and one user in `users`. [GH]
The second row has `type` = `read`, and `users`, `groups` and `roles` are all empty. [GH]

The route of these rows is not a normal page route. [GH]

- Its `sys_ux_app_route.app_config` is empty. [GH]
- Its `sys_ux_app_route.parent_macroponent` is the platform macroponent "Dashboard viewport" (`3119f143532510102b54ddeeff7b126e`). [GH]
- Its `sys_ux_app_route.route_type` is a generated id, `cl39iuq7k0024396zn5k49gm7`. [GH]

So the rows look like the share list of a dashboard that a user made. The owner has `write`. [GH]
This reading comes from the names only. [UNSURE] Test UIBS-21 narrowed it. [TEST] For the current Platform Analytics dashboards the share list is `par_dashboard_permission`: one owner row with all rights, and one row for each user, group or role. A share writes no `sys_ux_route_permission` row. Test UIBT-207 then tested the rows on routes under "Dashboard viewport" (below). [TEST]
The files do not show if an empty `read` row means all users or no user. Test UIBT-207 shows it: an empty `read` row means no user. [TEST]
Test UIBT-142 tried the table on a normal page route. [TEST] It wrote four rows by Table API: an empty `read` row, a `read` row with one user, a `write` row with one user and a `read` row with one role. The rows changed nothing. They did not open a route for a user with no role, and they did not close a route for other users. Only the `ux_route` ACL decided. So route permission rows do nothing on a normal page route.

**What the rows do: test UIBT-207.** [TEST] The rows are the share list for route records. They do not decide who can open a page.

- The record ACLs of `sys_ux_app_route` (read, write, delete) and of `sys_ux_route_permission` (read, write) read the rows.
- These ACLs call `UxFrameworkScriptables.evaluateRoutePermission(<route>, <parent_macroponent>, "read")`, or the same with `"write"`.
- The rows act only for routes whose `sys_ux_app_route.parent_macroponent` is "Dashboard viewport".
- The test wrote six such routes with an empty `sys_ux_app_route.app_config`. The Table API accepted them for `admin`.
- Each test user then sent a `GET` and a `PATCH` for the route row through the Table API.

| Permission rows of the route | User named in the row | Other users |
|---|---|---|
| No row | (none) | read 200, write 403 |
| One `read` row, all fields empty | (none) | 404: nobody reads the route |
| One `read` row with a user or a role | read 200, write 403 | 404 |
| One `write` row with a user | read 200, write 200 | 404 |

- An empty `read` row also closes a route that was readable with no row at all.
- `write` includes read. A role in `sys_ux_route_permission.roles` works.
- A user sees a permission row only when that row gives the user access.
- A normal page route answered 404 for every test user, with or without a permission row.
- The "other users" all had `canvas_user`. A user with no role was not tried.

Not tested: a page that is rendered through the "Dashboard viewport" component, and groups in a row. [UNSURE]

The single row on the PDI has `type` = `write` and two users. Its `groups` and `roles` are empty. [PDI]
Its `route` holds `ab96c83377403010dd0359033f5a99ef`. No `sys_ux_app_route` row with that sys_id exists on the PDI. [PDI]
So the PDI row points to a route that is gone.

A transpiler does not need to write this table. It must recognise the table and leave the rows alone.
For a normal route, the `ux_route` ACL of section 15.4.2 is the access record.

**`sys_ux_page_element_m2m_role`.** One row limits one page element of the older page model.
The fields are `element`, `role` and `group`. [PDI]
The single row on the PDI has `role` = `sn_incident_read` and an empty `group`. [PDI]
Its `element` is the `sys_ux_page_element` row "Incident Overview (enabled for UI Builder)". [PDI]
Pages of the current model do not use this table. They use audiences and the role keys of section 15.8.
Chapter 3 covers the tables of the older page model.

### 15.8.2 Role data in the browser

The page context gives the client the session of the user.
`api.context.session.user.roles` holds the roles. It is `null`, and not an empty array, when the user has no roles. [DOC]
`api.context.session.isLoggedIn` is a Boolean. [DOC]
A formula can read the same data: `EMPTY(@context.session.user.roles)`. [DOC]
One speaker notes that the session shows all user roles to the client. [VID cGrj_NuyAX0 29:25]

A component can hide itself with a script on its hidden property. One video gives this example. The digest marks it as not seen on screen. [VID MM24xvPPTD8 2:30] [UNSURE]

```javascript
return !api.context.session.user.roles.includes('admin');
```

Hiding a component is not a security control.
The check runs in the browser, and the data resource can still return the data.
The ACLs in layers 3 and 4 are the real gate.

## 15.9 Experience access and variant access together

The official documents state the split in one line: experience access is by the **Roles** field on the experience, and variant access is by audiences. [DOC]

One speaker describes the SOW chain as: redirection, then role, then audience. [VID gIw06ID_1KY 13:47]
The tests UIBT-09 and UIBT-07 show the two checks one after the other. [TEST] The route ACL decides first if the user gets the page at all. Then the audience decides which variant the user gets. Both test users of UIBT-07 needed `canvas_user` to pass the first check.
The two checks give two different refusals. [TEST] A user who fails the route ACL gets "Access Denied". A user who passes it, and fits no variant, also gets "Access Denied". A route with no active variant gives "Page not found" (test UIBT-109, section 15.6.8). A user in the audience gets "Page not found" too, when every variant left has a condition that does not fit (test UIBT-206).

The create page dialog of UI Builder 30.1.12 has no access control option, and it writes no ACL. Test UIBS-03 made two pages in that dialog. [TEST] The dialog steps are: template, page details, URL parameters, variant with audiences and conditions, and the responsive choice. No `sys_security_acl` row was written for a page. So a builder-made experience has one route ACL only: the ACL `now.<path>.*` from Create > Experience (15.3.1).
Two videos show an option for page access controls in that dialog. [VID qZfch57NrbY 7:31] [VID z27BOcWKqQM 1:32] They may show another release; the test did not find the option.

## 15.10 Public pages

A public page is a page that a user can open without logging in.
The role `public` has this description: "No login is required to access features or functions with the public role". [PDI]

### 15.10.1 What the sources say

- Without set-up, a user who is not logged in gets "The page you are looking for could not be found". [VID i6YusOVasao 20:18]
- The page opens after you add an audience with the `public` role to the variant. Test it in a private browser window. [VID i6YusOVasao 22:42]
- The product manager says public pages are "extremely difficult to set up" and need custom data resources. [VID m8g-rq7ycQs 14:31]
- Public UI Builder pages are "challenging and not necessarily supported". [VID Akpc0xarW6s 10:07]
- Public pages are "doable but pretty difficult" in UI Builder; in Service Portal it is one check box. [VID svsT5rco43Q 12:59]
- The shipped data resources did not suit a public page. One team used a GraphQL API with "Requires authentication" turned off. [VID eOVuWMJaDrQ 20:53]
- Create the ACLs before the REST or GraphQL API. [VID h81gYV03wCE 11:08]
- Public routes go through the Auth route field of the experience record. [VID UdicyG8LdyY 17:50] [VID 6AXWj4RRiSs 3:15]

### 15.10.2 The records on the PDI

**The audience "Public".** `sys_ux_applicability` "Public" has `api_name` = `global.Public`, the description "Public audience", and the role `public` in `roles`. [PDI]

**One shipped public experience.** The experience "Document Permalink" has the path `documents` and the scope `global`. [PDI]

- Its variant "Default" in the screen collection "permalinks" has the audience "Public". [PDI]
- Its route ACL `now.documents.*` (type `ux_route`, `allow`) has the role `public`. [PDI]

So this experience uses `public` in two layers: the route ACL and the variant audience. [PDI]

**Public data brokers.** 38 role rows on `ux_data_broker` ACLs name the role `public`. [PDI]
One scripted ACL lets users through when they are logged in, or when the property `glide.security.allow_unauth_roleless_acl` allows it. [PDI]
The PDI has no `sys_properties` row with that name, so the script gets its default, `false`. [PDI]

**The field `sys_ux_page_registry.auth_routes`.** Its label is "Auth Routes" and its type is JSON. [PDI]
Its help text is "JSON Data for Authentication/Authorization public routes". [PDI]
13 experiences on the PDI fill it. [PDI]

| `sys_ux_page_registry.path` | `sys_ux_page_registry.auth_routes` | Evidence |
|---|---|---|
| `nav/ui` | `{"custom404":"custom404","custom403":"custom403"}` | [PDI] |
| `creatorstudio` | `{"custom404": "404", "custom403": "403"}` | [PDI] |
| `role_builder`, `appenginestudio`, `notification_builder` | `{"custom404": "custom404"}` | [PDI] |
| `workflow-studio`, `wdf-home`, `servicenow-studio` | `{"custom404": "404"}` | [PDI] |
| `build/form`, `preview/form` | `{"custom404":"error"}` | [PDI] |
| `assetworkspace` | `{"custom404":"page-not-found"}` | [PDI] |
| `build/diagram` | `{"login":"login"}` | [PDI] |
| `feature-flag` | `admin` (not JSON) | [PDI] |

Three keys appear: `custom404`, `custom403` and `login`. [PDI]
Each value is a route name of the same experience. Test UIBT-207 proved it on the Portal App Shell (below). [TEST] On the Workspace App Shell the field does nothing. Test UIBT-142 set `{"custom404":"notfound","custom403":"denied"}` and later `"login":"signin"` on an experience with the Workspace App Shell. Routes with these names exist there and have pages. An unknown URL still showed the standard "Page not found". A refused route still showed the standard "Access Denied". A logged-out browser still went to `/session_timeout.do`. So the three keys did not swap any page on that shell. The only change was the extra text "Log in" on the public page after the `login` key was set.

**The three keys work on the Portal App Shell (test UIBT-207).** [TEST] The experience `uibm-t207p` uses the Portal App Shell (`1e3d29d9ff9c321033b2ffffffffffa2`). Its `auth_routes` value is this.

```json
{"custom404": "notfound", "custom403": "denied", "login": "signin"}
```

| Key | What it does on the Portal App Shell | Seen in the test |
|---|---|---|
| `custom404` | Names the route whose page shows for an unknown URL. | `/now/uibm-t207p/nope` showed the page of the route `notfound`. |
| `custom403` | Names the route whose page shows for a refused route. The URL stays. | `/now/uibm-t207p/secret` showed the page of the route `denied` for users without the ACL role. |
| `login` | Names the route where a guest lands. | A guest on any route that is not public landed on `/now/uibm-t207p/signin`. |

- The route `signin` was not public in the test. So the guest saw the title of the experience and no content.
- The Workspace App Shell ignores the registry field. The HTML document there always names `custom403` and `custom404` of the parent app (tests UIBT-142 and UIBT-207).

**When the sign-in has ended, a portal page can answer 403.** [TEST AD2027] A browser whose session had ended opened a page on the Portal App Shell. It got no sign-in page. It got one red line on an empty page: "403: You do not have permissions to access this page." That looks as if a role is missing. After a visit to a workspace page in the same tab, the portal page opened again. The line was seen on one occasion, twice in a row in one browser. A signed-in user without the role sees the same line in this shell (test PV110-T9, `tests/prompt-v1.10/results-N.md`). [TEST]

So give a portal experience its own two error pages:

- `auth_routes` = `{"custom404": "not-found", "custom403": "no-access"}`.
- For each of the two routes: a page of its own, a `ux_route` ACL with the role `public`, and the stock audience "Public" (`7ec133e677022110df17f120aa5a9940`) on the variant.
- On the page for no access, say that the sign-in has probably ended, and give a link to `/login.do`. Show no data there.

What was seen in test AD2027: a signed-in user at a wrong address got the `custom404` page. The page for no access opened at its own address, signed in and not signed in. The platform sending a refused user to it was not seen in that test; test UIBT-207 above saw it for signed-in users. Whether a user whose sign-in has ended gets there is not known. [UNSURE]

The experience `documents` leaves `auth_routes` empty and is still public by its ACL and audience. [PDI]
Test UIBT-142 shows which rows make a route public (section 15.10.3). [TEST] `auth_routes` is not part of it.

**The chrome JSON.** UI Builder writes public settings into every new experience.
It writes them when a user first opens the experience in UI Builder. [TEST]
The page property `chrome_header` gets a `publicPage` block and `chrome_footer` gets a `public_page` block. [TEST]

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

A related hardening property exists. `glide.basicauth.required.databrokerrestapiprocessor` requires basic authorization for inbound Data Broker REST API requests. [DOC]
Its value on the PDI is `true`. [PDI]
The documents call it a "safe harbor" setting that cannot be reverted. [DOC]

### 15.10.3 The two rows that make a page public: test UIBT-142

Test UIBT-142 ran on 2026-11-28 on dev435256. [TEST] It opened two routes of the experience `uibm-t142` in a logged-out browser, after `logout.do`. The route `pub` has a variant with the audience "Public". The route `pub2` has a variant with no audience.

| Stage | `/now/uibm-t142/pub` (public audience) | `/now/uibm-t142/pub2` (no audience) |
|---|---|---|
| The audience only, no own route ACL | goes to `/session_timeout.do` | goes to `/session_timeout.do` |
| Plus a `ux_route` ACL `now.uibm-t142.<route>` with the role `public` | The page shows, with its heading. The data calls answer 200. | The shell only: the title of the experience, no content, no error text |
| ACLs set to `active` = false | goes to `/session_timeout.do` | goes to `/session_timeout.do` |

**Two rows make a page public.** Both are needed. [TEST]

1. A `ux_route` ACL that covers the route, with a `sys_security_acl_role` row to the role `public` (`b0593b350a0a0aa7001d689e4542dc28`). A route-level ACL is enough.
2. A `sys_ux_applicability_m2m_screen` row from the variant to an audience that holds the role `public`.

- The audience alone does nothing. The browser goes to the login page.
- The ACL alone opens the shell, with no page content.
- `sys_ux_page_registry.auth_routes` is not part of it. No `sys_public` row is part of it. No other app shell is needed.
- The other routes of the experience stay closed.
- Logged-in users with `canvas_user` open both routes.
- The stock page `/now/documents/x` answers a logged-out browser with "Document Permalink | ServiceNow".

The test page is switched off again. Its two ACLs are inactive, and their role rows point to a test role. Chapter 0 lists the rows.

**A public page with data resources (test UIBT-207).** [TEST] A guest opened three public pages. The table ACLs and the data broker ACLs held for the guest.

| Public page | The guest sees | Data calls of the guest |
|---|---|---|
| `/now/uibm-t207/pub`, with a look-up on `incident` | the heading and the text "Log in" | The look-up answers status 200 with `{"results":[]}`. The table ACL holds. |
| `/now/uibm-t207/pubb`, the page of test UIBT-128 with 9 data brokers | the shell and "Log in"; the headings are empty | A answers 403. D, whose ACL has no role, answers 403. G and G2 return no rows. H and H3 answer 500. |
| `/now/uibm-t207p/pub`, on the Portal App Shell | the heading | The look-up returns `{"results":[]}`. `portal_appshell_menu_provider` answers 403. |

- A data broker `execute` ACL with no role is open to logged-in users only. A guest gets 403.
- So a public page that must show data needs the role `public` in the table ACLs and in the `execute` ACL of each transform data broker.

**Caution: a public page tells a guest the route names.** [TEST] The HTML document of a public page lists only the public routes in the key `routes`. But its key `forwardedRoutes` names every other route of the experience, for example `"scr1":"custom403"`. So a guest can read the names of all routes. Do not put a secret in a route name.

The three public test pages are switched off again. The links to the audience "Public" are deleted, and the three ACLs are inactive. Chapter 0 lists the rows.

## 15.11 The data broker flag `private`

The field `sys_ux_data_broker.private` is a boolean with the default `false`. [PDI]
Its help text is "Mark private to keep hidden from selection menus". [PDI]

So `private` is not an access control. It hides the data resource from the pick lists in UI Builder.
The execute ACL still decides who can run it.

79 of the 1765 data brokers on the PDI are private: transform 41, graphql 18, scriptlet 14, rest 4, composite 2. [PDI]
Private data brokers are the building blocks inside composite data brokers. [PDI]
For example, every "… Scriptlet" row that "Look up a single record" uses is private. [PDI]

Two fields sit near this flag and also matter for safety.

| Field | What it holds | Evidence |
|---|---|---|
| `sys_ux_data_broker_simple.mutates_server_data` | `true` when the data broker changes server data. The field is on the middle table `sys_ux_data_broker_simple`, not on `sys_ux_data_broker`. It is `true` on 338 of 1303 transform rows, 99 of 229 graphql rows and 60 of 146 rest rows. | [PDI] |
| `sys_ux_data_broker_transform.acl_failure_result` | The JSON that the data broker returns when the ACL denies. See section 15.4.6. | [PDI] |

## 15.12 Client script include access

A client script include is a reusable browser script (`sys_ux_client_script_include`).
Its field `access` controls which application scopes can use it.

| `sys_ux_client_script_include.access` | Label | Meaning | Rows on PDI | Evidence |
|---|---|---|---|---|
| `package_private` (default) | This application scope only | Only client scripts in the same scope can import it. | 146 | [PDI] |
| `public` | All application scopes | Client scripts in any scope can import it. | 70 | [PDI] |

The field label is "Accessible from". It is mandatory. [PDI]
Our tests added 2 `package_private` rows, so the table now holds 148 of them. [TEST]

A public example is `sn_ace.ACEClientScriptUtils`. A client script imports it by its API name. [PDI]

```javascript
const aceUtils = imports["sn_ace.ACEClientScriptUtils"](api, helpers);
```

A package-private example is `sn_cmdb_ws.cmdbWSCommonUtil`. [PDI]

This field is a scope rule and not a user rule.
It does not check roles. The script runs in the browser of any user who opens the page.
Tests UIBT-116 and UIBT-120 ran this case as `admin`. [TEST] A script in another scope imports a `package_private` include with no refusal. The test crossed `x_` to `x_`, `x_` to Global, a named global application to Global and to `x_`, and a store scope to `x_`. So the field did not act as a run-time gate for `admin`. A user without the admin role was not tested across scopes. [UNSURE] Inside one scope it works: in test OPS-1 a user with only the player role played both games, and the scripts of those pages import `package_private` includes of the same app. [TEST] Chapter 14, section 14.12.3, has the detail.

A client script itself has no access field. It always belongs to one macroponent. [PDI]

## 15.13 Impersonation and preview

Impersonation is the platform feature that lets an admin act as another user.

- The UI Builder preview runs under your own session and not under the impersonated user. Test personas and session behaviour in the real workspace. [VID VL4xMBPMKRs 0:02]
- To test an audience, impersonate a user with the role and open the real URL. [VID -OicoBuL4pY 6:23] [VID Eq1vCWp611g 6:20]
- The tests UIBT-07, UIBT-09 and UIBT-27 used impersonation by a REST call: `POST /api/now/ui/impersonate/<sys_id>`. The test users have no password. The route ACL, the audience and the data broker ACL all followed the impersonated user. [TEST] The prompt v1.0 tests T10 and T12 used the same call on 2026-11-29 for variant and route ACL checks in four scope cases (section 15.4.13). [TEST]
- **A server script can ask for the rights of another user, but only from the global scope.** [TEST AD2027] In a global script `gs.getSession().impersonate(<user sys_id>)` works. In a scoped script it does not exist ("Cannot find function impersonate"). After it, `hasRightsTo` answers for that user. Always go back to the first user in a `finally`. The calls, put together:

```js
// Global scope only.
var me = gs.getUserID();
try {
    gs.getSession().impersonate(userSysId);
    var security = GlideSecurityManager.get();
    var page = security.hasRightsTo('ux_route/x.906694.ad2027.play/read', null);
    var broker = security.hasRightsTo('ux_data_broker/' + brokerSysId + '/execute', null);
} finally {
    gs.getSession().impersonate(me);
}
```

  Without the role of the app, all routes and data brokers gave false. With the role, all gave true. The script of a Transform broker can run from there too, in its own scope: set the field `script` on the GlideRecord in memory only, and call `new GlideScopedEvaluator().evaluateScript(record, 'script', null)`. This ran on one instance, with one user, without and with the role. It tests the rules. It does not show the page.
- A user who signs in for the first time sees a "Work your way" tour dialog over the page. It came up for each impersonated test user on 2026-11-29 (section 15.4.13). [TEST]
- A test that needs a real login needs a test user with a password. The Table API sets `sys_user.user_password` only with the URL parameter `sysparm_input_display_value=true`. [TEST] The password policy of the instance applies silently. On dev435256 the policy text is "Password must contain at least 1 special character(s)." The Table API gives no error for a password that breaks the policy. The password is then not usable, and the login fails. [TEST] The test user `uibm.t.session` was made this way for the save conflict test (Chapter 16, section 16.10.2).
- **Preview** opens an overlay for the current variant. **Open URL path** asks the server, which checks audience and conditions. [DOC]
- Preview does not support inactive variants or sub pages of a page collection. [DOC]
- Test a public page in a private browser window. [VID i6YusOVasao 22:42]
- The server logs in Next Experience Developer Tools need the `admin` role. They do not work during impersonation. [VID n42MzQjMXF4 6:28] [VID 06CGO3sGKBI 14:42]

One more fact matters for testers.
Opening an existing experience in UI Builder can write records. In our test, opening SOW wrote a `chrome_footer` page property in the selected application. [TEST]
So a visit to UI Builder to check security is not read-only.

## 15.14 Scope, protection policy and domain

The official documents name three more controls. [DOC]

**Application scope.** A scope is the namespace of an application.

- You set the scope when you create a page. "You cannot change the application scope after creating the page". [DOC]
- The scope picker is to the right of the URL field. It defaults to the current scope of the user. [DOC]
- A scope change in UI Builder changes the scope in the platform, "and vice versa". [DOC]
- The experience settings are read-only when you are in a different scope. [DOC]
- The route ACL and its role row take the scope of the experience. [TEST]
- A route-level ACL can be in another scope. `now.sow.home` is in `sn_sow_inc`. [PDI]
- A data broker ACL takes the scope of the data broker. [PDI]
- Scoped applications also carry `sys_scope_privilege` rows for cross-scope access. [SHARE] Chapter 14 covers scopes. With `runtime_access_tracking` = `permissive` the platform writes such a row at the first call, also when the caller has no `admin` role: in test OPS-1 the row for reading `sys_user` was made in the session of a test user. [TEST] Chapter 13, section 13.10.5, shows how a Fluent source carries the rows.
- Newer application files in a source control repository carry a `sys_claim` element next to each record. [GH] It names the scope that owns the record, in `claim_owner_scope`. [GH]
- `sys_claim` is ownership data of the file. The notes show no use of it as an access control. [UNSURE] One repository from late 2025 has it on all 31 records. [GH] It seems that the instance writes it when it saves an application to source control. No source states when. [UNSURE] Chapter 16 covers it.

**Custom component deploy.** A custom component reaches the instance through a command line tool, not through UI Builder.
The tool is the npm package `@servicenow/cli`. The command `snc ui-component` runs the same package as an extension. [NPM]
Chapter 12 covers the tool. These facts matter for security.

- All deploy calls are plain REST calls: the Table API, the attachment API and `/api/now/appcreator`. [NPM] So the rights of the deploying user decide what the deploy can write.
- No source names the role that a deploy needs. The calls need write access to the `sys_ux_*` tables and to the app creator. A test deploy worked with `admin`. [TEST]
- The role `ui_builder_admin` is enough for the record writes only. [TEST] It passes the ACLs of the component tables, and a user with no role got 403 on each write. [TEST] It is not enough for a full deploy. [TEST] A user with only this role got 403 on `POST /api/now/appcreator` and 403 on a query of `sys_app` by `sys_app.scope`. [TEST] The second 403 is a query ACL failure, not a plain read failure (section 15.5.1). [PDI] The same user got an empty result for the property `glide.appcreator.company.code`. [TEST] The tool makes these three calls before it writes. [NPM] A real `snc` deploy with only that role fails at the `sys_app` read, also into a scope that exists (section 12.7.18). [TEST] The process exit code is still 0. [TEST] Round 6 of the test found the fix. Two read rules for the role, on `sys_app` and on `sys_app.scope`, let the deploy into an existing scope pass. A `query_match` rule alone did not help. (section 12.7.19) [TEST]
- **Fault 1: the run passes, the result is broken (test UIBT-156).** [TEST] The role-only user deployed into a scope that `admin` had made. The run printed "Finished deploying!". But all 21 `sys_ux_lib_component_attr` rows were written empty: `element`, `label`, `internal_type`, `model` and `default_value` held nothing. The row ACLs of the table carry `ui_builder_admin`. The field ACLs come from the parent tables, `var_dictionary.*` and `sys_dictionary.*`, and the user holds none of their roles. So the Table API saves the row and drops the field values, with an HTTP success. The same user wrote good rows in a scope that the user had created. A deploy by `admin` with `--force` repaired the rows. So "a non-admin user can deploy into an existing scope" is true for the end message only.
- **Fault 2: one tag in two scopes (test UIBT-155).** [TEST] A second project deployed the same tag from another scope. Six inserts failed with 403, and the run still ended with "Finished deploying!". The tool wrote its own bundle and one `sys_ux_lib_component_m2m_asset` row for the component of the first scope. At run time the tag then ran the code of the second project. So a user who can deploy into any scope can replace the code of a component of another scope. Never reuse a component tag across scopes (section 12.7.19).
- A fourth test round added one candidate role at a time to that user. [TEST] `POST /api/now/appcreator` returned 201 with `sn_g_app_creator.app_creator`, `sn_app_eng_studio.user` or `app_engine_admin`. [TEST] It returned 403 with `delegated_developer`. [TEST] No `REST_Endpoint` ACL names the endpoint, so the check is in platform code. [TEST] After a create, the instance granted the creator `delegated_developer` and about 17 `sn_dd_<app name>_<permission>` roles. [TEST] With `sn_g_app_creator.app_creator` or `app_engine_admin`, the user still got 403 on the `sys_app` query by scope and no company code. [TEST] Later rounds settled the full deploy for such a user. [TEST] Into an existing scope it works with the two read rules of the bullet above. A new scope fails: `POST /api/now/appcreator` answers 400 "Application could not be created" for a non-admin user in a REST session. The same user gets 201 in a browser session. So the session type decides, and the `snc` tool is not at fault. An administrator must create the scope first. Why the platform refuses the REST session is not known. [UNSURE] Round 4 used impersonation in a browser session, not a Basic login by `snc`. [TEST] Chapter 12, sections 12.7.17 and 12.7.19, give the detail.
- One grant of `ui_builder_admin` gives many roles. [TEST] `sys_user_has_role` then lists `ui_builder_admin`, `workspace_admin`, `ui_interaction_admin`, `canvas_user`, `workspace_user`, `workspace_list_admin` and `agent_workspace_user`. [TEST] It also lists `uxframework_user`, `uxframework_designer`, `form_admin`, `ui_action_admin`, `personalize_form` and `template_read_global`. [TEST] The last ones are `interaction_admin`, `interaction_agent`, `chat_admin`, `ui_notification_admin`, `sn_uib_collab.user` and `snc_required_script_writer_permission`. [TEST]
- An instance can restrict Basic login to REST. Then the login user also needs the role `snc_basic_auth_api_access`. [TEST] Without it, `snc` reports "invalid username or password". [TEST]
- Versions up to 24.0.1 accept basic authentication only. `now-cli login` stores the credentials in the keychain of the operating system, under the service name "Now CLI". [NPM]
- Version 30.2.0 takes a user name and password, or an OAuth token, on each command. The Node code does not store them. [NPM] The `snc` profiles add the login methods OAuth and OAuth with multi-factor authentication. [DOC] `snc` keeps a profile in `~/.snc/config.json`, with no password. [TEST] It keeps the password in the operating system keychain, under the service name `snc`. [TEST]
- `deploy --force` deletes every `sys_ux_macroponent` row in the target scope that is not part of the build. [NPM] [TEST] A test deleted a live page variant this way, with no warning. [TEST] UI Builder pages are `sys_ux_macroponent` rows. So keep components in their own scope.

The tool also has an error for credentials in a configuration file. The message is "Authorization credentials found in now-cli config! Remove any credentials from config files!". [NPM]

**Protection policy.** UI Builder tells you when you try to change a protected record. [DOC]

**Domain separation.** Domain separation splits data and settings between domains on one instance.

- `ui_builder_admin` does not get the Domain Selection menu by default. It "must be coupled with a role that grants access, such as ITIL, or it can be added via system property". [DOC]
- A variant in another domain is read-only. **Create Override** makes a deep copy of the page definition without screen conditions and audiences. [DOC]
- Screen applicabilities are "domain supported as process". [DOC]
- `sys_ux_applicability` has the fields `sys_domain` and `sys_overrides`. [PDI]

## 15.15 Security advice from the sources

1. Give every custom transform data broker an execute ACL before you test with any user. [VID QrTc8PTOHmc 10:57] [VID tbjxRXdhYmI 8:31] Without the ACL the data broker fails for `admin` too (test UIBT-27). [TEST]
2. Use `execute`, not `read`, on a data broker ACL. [VID KhySvnQ0j28 20:01] [TEST]
3. Use `GlideRecordSecure` inside transform scripts, as the SOW data brokers do. [PDI]
4. Do not treat a hidden component as a security control. Platform ACLs still decide what data returns. [VID MM24xvPPTD8 0:50]
5. Write role names in `sys_ux_applicability.role_names` and leave `roles` empty. The help text of the field says so. [PDI]
6. Give the most narrow audience the lowest order and the default variant the highest. [VID QjHOqdHRybk 38:45]
7. Test audiences by impersonation at the real URL and not in the preview. [VID VL4xMBPMKRs 0:02]
8. Give an application role `canvas_user` as a contained role, as product roles do. [PDI] [SDK]
9. Use a fixed filter on a list to limit records for all users of that list. [VID z27BOcWKqQM 21:48]
10. Prefer Service Portal for public pages. [VID E-CFQsJgLKg 14:41] [VID LoPLYSLVquM 35:33]
11. Keep access to theme style links for admins only. [VID pbftlWaMzrU 4:01]
12. Use an iframe with "Disable sandbox" for testing only. [VID o3B0rATfERI 2:05]
13. Deploy custom components into their own scope. Do not use `deploy --force` in a scope that holds UI Builder pages. [NPM] [TEST]
14. Do not put instance credentials into the configuration files of a component project. [NPM]
15. Decide the query ACLs for each field that a role without `admin` filters or sorts on. Test as that role, not as `admin` (section 15.5.1). [DOC] [PDI]

## 15.16 What a transpiler must write

This section turns the chapter into rules for a tool that writes UI Builder records.

### 15.16.1 Records per feature

| Feature | Records to write | Key values | Evidence |
|---|---|---|---|
| Experience with roles | 1 `sys_security_acl` + 1 `sys_security_acl_role` per role | `type` = `b9eb8a1b873303002941b53046cb1234`; `operation` = `read`; `name` = `now.<path>.*` or `x.<vendor code>.<path>.*` (see rule 2); `decision_type` = `allow`; `admin_overrides` = `true`; `advanced` = `false`; `active` = `true` | [TEST] [GH] |
| Route with its own roles | 1 more `sys_security_acl` + role rows | `name` = `now.<path>.<route>`, or `x.<vendor code>.<path>.<route>` in an `x_` scope. This ACL decides alone for its route (test UIBT-112). | [PDI] [TEST] |
| Transform or REST data resource | 1 `sys_security_acl` + role rows | `type` = `6d9c40e9531210101cb3ddeeff7b12f6`; `operation` = `execute`; `name` = the data broker sys_id | [PDI] [SHARE] |
| Audience | 1 `sys_ux_applicability` | `name`, `role_names`, `active` = `true` | [PDI] |
| Audience on a variant | 1 `sys_ux_applicability_m2m_screen` | `applicability`, `screen`, `order` = 0, `active` = `true` | [PDI] |
| Audience on a list | 1 `sys_ux_applicability_m2m_list` | `applicability`, `list`, `active` = `true`. Needed for every list that a user without `admin` must see (test UIBT-115). | [PDI] [TEST] |
| Audience with user criteria | `sys_ux_criteria_m2m_inclusion` or `sys_ux_criteria_m2m_exclusion` rows | `applicability`, `user_criteria`, `active` | [PDI] |
| Scripted variant condition | 1 `sys_ux_screen_condition` | `screen`, `scripted_condition` = `true`, `script`, optional `conditions_params_mapping`. Only for a variant inside a viewport. On a top-level variant the row does nothing (test UIBT-109). | [PDI] [TEST] |
| Public variant | Audience with the role `public` on the variant, and a `ux_route` ACL with the role `public` | As in the experience `documents`. Both rows are needed (test UIBT-142, 15.10.3). | [PDI] [TEST] |

### 15.16.2 Rules

1. A UX ACL links to its target only by `sys_security_acl.name`. Write the exact text. [PDI]
2. The route ACL name must use the URL prefix of the scope: `now.` for Global and `x.<vendor code>.` for an `x_` scope. [TEST] A `now.<path>.*` ACL on an `x_` scope experience is ignored at run time. The page is then open to every user with `canvas_user` (test UIBT-112, 15.4.11). [TEST] The business rule "Update Ux Route ACLs" gives `now.` for a scope that starts with `x_sn_` or `x_snc_`. [PDI] One Share file does not fit that exception, so test such a scope first. [SHARE] [UNSURE] Section 15.4.2 holds the four steps.
3. `sys_security_acl_role.sys_name` is the ACL name, a dot, and the role name. [TEST]
4. The ACL and its role rows take the `sys_scope` of the experience or of the data broker. [TEST] [PDI]
5. The role `canvas_user` has the sys_id `8536f54bc713330072b211d4d8c26080` on the PDI and in the Share files. [TEST] [SHARE]
6. Writing `sys_security_acl` rows needs the role `security_admin` in the user interface. [VID 4IXL7Ki2oxI 5:48] The Table API refuses the insert for `admin` with no elevated role. [TEST] An update set commit needs no elevated role. The route ACL pair of test UIBT-23-XML came in with the commit. [TEST] A Fluent install also writes the pair (test UIBT-80). [TEST] Section 15.4.8 compares the three paths.
7. Newer exports add the fields `decision_type`, `local_or_existing`, `applies_to`, `security_attribute` and `controlled_by_refs`. Older exports do not have them. [SHARE]
8. UI Builder wrote `local_or_existing` = `Existing` on its route ACLs. [TEST] A community repository from 2024 holds `Local` on the route ACL that UI Builder made. [GH] The Share files hold `Local` on data broker ACLs. [SHARE] The meaning of the two values is not in the notes. [UNSURE]
9. `sys_security_acl.local_or_existing` has the type `radio`, the choices `Existing` and `Local`, and the default `Existing`. [PDI] Among the UX ACLs on the PDI, 690 hold `Local`, 573 hold `Existing` and 367 are empty. [PDI] So all three states work.
10. `sys_security_acl.decision_type` takes `allow` (label "Allow If", the default) or `deny` (label "Deny Unless"). [PDI]
11. The dictionary defaults are `admin_overrides` = `true` and `advanced` = `false`. [PDI]
12. Give every UX ACL at least one of: a role row, a security attribute, a script. Only one of the 1630 UX ACLs on the PDI has none. [PDI]
13. A tool that writes the experience by `Record()` or by update set must write the route ACL and its role row itself. The Create experience flow of UI Builder is what makes them. [TEST] [GH] Test B1-16 saw it again on UI Builder 30.1.12: Create > Experience wrote `now.<path>.*` with `canvas_user`. The create page dialog writes no ACL (test UIBS-03). [TEST]
14. When a tool renames a route type by a direct write, it must rename the route-level ACL too. The business rule "Update Ux Route ACLs" does this on an interactive update. [PDI] It also does this on a Table API update. It does not run on an update set commit (test UIBT-104). [TEST] After such a commit the route was `start` and the ACL was still `now.uibm-t104e.home`. As admin, `/now/uibm-t104e/start` rendered and `/now/uibm-t104e/home` showed "Not found". So a tool that renames a route by update set must write the renamed ACL row too.
15. `sys_ux_applicability.api_name` is `<scope>.<name>` and follows a rename. Do not use it as a key. Use the sys_id. [GH] The instance fills it on a Table API insert (test UIBT-07). [TEST] An update set commit fills it too: a payload with no `api_name` element gave `global.UIBM T104A Audience` (test UIBT-104). [TEST]
16. Do not write `sys_ux_route_permission` or `sys_ux_page_element_m2m_role` for a new page. Both belong to older models. [PDI] [GH]
17. An experience with no route ACL of its own is not open to every logged-in user. It falls under the two `*` ACLs. So write the route ACL pair, or state that every user needs `canvas_user` (test UIBT-09, 15.4.9). [TEST]
18. With the route ACL pair, the user needs a role of the pair. `canvas_user` alone is then not enough. [TEST]
19. A custom role can travel in the same update set as the ACL pair. The `sys_update_xml.type` of a `sys_user_role` row is "Role". [TEST]
20. A refusal is not an HTTP error. A check must read the title "Access Denied" or the text "Security constraints prevent access to requested page". In the Portal App Shell it must look for the line "403: You do not have permissions to access this page." (test PV110-T9, 15.4.9). [TEST]
21. A transform data broker needs an ACL with the operation `execute`, also for `admin`. No ACL and a `read` ACL both fail for every user (test UIBT-27, 15.4.10). [TEST]
22. For an audience, write `role_names` and one `sys_ux_applicability_m2m_screen` row. Give the audience variant a lower `sys_ux_screen.order` than the default variant (test UIBT-07, 15.6.7). [TEST]
23. **The route ACL protects the view, not the data.** A refused page still runs its data resources, and the answer reaches the browser of the refused user (tests UIBT-106 and UIBT-112, 15.4.11). [TEST] Protect the data with table ACLs, field ACLs and data broker ACLs. The refusal is in the HTML document of the page URL. The same document holds an early data request for the real page (test UIBT-200). [TEST]
24. The most specific route ACL name decides alone: `now.<path>.<route>`, then `now.<path>.*`, then `*`. The ACLs do not combine. A route ACL must name every role that may open the route (test UIBT-112). [TEST]
25. Do not check a route ACL of an `x_` scope page by the Roles label of UI Builder. UI Builder looks up `now.<path>.*` in every scope, so the label is wrong there in both directions (test UIBT-112). [TEST]
26. Give every `execute` ACL a role, a script or a security attribute. An `execute` ACL with none of them opens the data broker to every logged-in user (test UIBT-128, 15.4.12). [TEST] That includes a user whom the route ACL refuses (test UIBT-200). A guest gets 403 (test UIBT-207). [TEST]
27. Write no `ux_data_broker` ACL for a GraphQL or a composite data broker. The platform does not enforce it. The table ACLs cut the data of a GraphQL data broker. A composite data broker fails with status 500 when an inner transform data broker refuses (test UIBT-128). [TEST]
28. When you fill `sys_ux_data_broker_transform.acl_failure_result`, the refused user gets status 200 and that JSON as the `executionResult`. It has no `output` key. Bind to it with that in mind (test UIBT-128). [TEST]
29. The variant choice is: drop inactive screens, drop screens whose audience the user is not in, put screens with a fitting `sys_ux_screen.screen_condition` first and drop screens with a non-fitting one, lowest `sys_ux_screen.order`, lowest `sys_ux_screen.sys_id` (test UIBT-206). [TEST] Never write two variants that can tie for one user. Give each its own `order` (test UIBT-109, 15.6.8). [TEST]
30. Write a default variant with no audience for every page. With no fitting variant the user gets "Access Denied" (test UIBT-109). [TEST]
31. Do not write a scripted `sys_ux_screen_condition` row for a top-level variant. The Table API refuses it, and the run time ignores it (test UIBT-109). [TEST] Inside a viewport the Table API accepts the rows, but they changed nothing when the nested page was opened by URL (test UIBT-206). [TEST]
32. To switch an audience off, set the link row `sys_ux_applicability_m2m_screen.active` to false, or delete it. `sys_ux_applicability.active` = false does not switch it off. Do not write an audience with no role: it fits everyone (test UIBT-115). [TEST]
33. Write one `sys_ux_applicability_m2m_list` row for every `sys_ux_list` row. A list with no link row is hidden from users without `admin` (test UIBT-115). [TEST]
34. A public page needs two rows: a `ux_route` ACL with the role `public` and a variant audience with the role `public`. Do not write `auth_routes` for this (test UIBT-142, 15.10.3). [TEST]
35. A public page that shows data needs more. Give the role `public` to the table ACLs and to the `execute` ACL of each transform data broker. An `execute` ACL with no role is closed for a guest (test UIBT-207, 15.10.3). [TEST]
36. Do not put a secret in a route name. The document of a public page names every route of the experience (test UIBT-207, 15.10.3). [TEST]
37. Write `sys_ux_page_registry.auth_routes` only for an experience on the Portal App Shell. The keys `custom404`, `custom403` and `login` each name a route of the same experience. The Workspace App Shell ignores the field (test UIBT-207, 15.10.2). [TEST]
38. A scripted route ACL follows the same name rule. Its role row and its script are joined with AND. Write `answer =` in the script (test UIBT-207, 15.4.11). [TEST]
39. An empty Roles field in Create > Experience opens the experience to every logged-in user. Always name a role (test UIBT-200, 15.3.1). [TEST]
40. Write no `sys_ux_route_permission` row for a page route. The rows share route records under "Dashboard viewport" only. An empty `read` row there means nobody (test UIBT-207, 15.8.1). [TEST]
41. A side navigation icon is not a guard. The shell drew an icon for a user without the role in its `availability` (test OPS-1, chapter 3, section 3.15). Close the page with a route ACL. [TEST]
42. A custom component deploy by a user without the role `admin` can end with "Finished deploying!" and write empty `sys_ux_lib_component_attr` rows. Never reuse a component tag across scopes (tests UIBT-155 and UIBT-156, 15.14). [TEST]

### 15.16.3 Test cases

| ID | Test | Pass condition |
|---|---|---|
| T15-01 | Create a Global experience with the role `canvas_user`. | `sys_security_acl` exists with `name` = `now.<path>.*`, type `ux_route`, operation `read`, and one role row. |
| T15-02 | Create an experience in an `x_` scope. | `sys_security_acl.name` = `x.<vendor code>.<path>.*`. |
| T15-03 | Open the experience as a user without the role. | The page does not open. Record the exact message. DONE in test UIBT-09: "Access Denied" with HTTP 200 (15.4.9). |
| T15-04 | Open an experience that has no `ux_route` ACL as a user who is not an admin. | DONE in test UIBT-09. A user with `canvas_user` gets the page. A user with no role gets "Access Denied" (15.4.9). |
| T15-05 | Add a transform data broker with no ACL. Run it as a normal user. | The result is "ACL did not allow execution" or the `acl_failure_result` JSON. DONE in test UIBT-27: status 403 inside an HTTP 200 answer, with an empty output (15.4.10). |
| T15-06 | Add the execute ACL with a role. Run it as a user with the role. | The data broker returns its data. DONE in test UIBT-27 (15.4.10). |
| T15-07 | Add two variants. Give the lower order an audience with one role. | A user with the role gets that variant. Other users get the default. DONE in test UIBT-07. `admin` got the audience variant too (15.6.7). |
| T15-08 | Write an audience with `role_names` and a different `roles`. | The instance follows `role_names`. DONE in test UIBT-115 (15.6.8). |
| T15-09 | Add a variant with the audience "Public" and a route ACL with the role `public`. | The page opens in a private browser window. DONE in test UIBT-142: both rows are needed (15.10.3). |
| T15-10 | Import a `package_private` client script include from another scope. | DONE as `admin` (tests UIBT-116 and UIBT-120): the import works. Test UIBT-200: the cross-scope pages open for a user with `canvas_user`, and their data brokers run. The include buttons were not clicked. [UNSURE] |
| T15-11 | Set `sys_ux_data_broker.private` to `true`. | The data resource is absent from the pick list in UI Builder. |
| T15-12 | Add a `sys_ux_screen_condition` with a script that returns `false`. | The variant does not show. DONE in test UIBT-109 for a top-level variant: the variant DOES show. The row has no effect there (15.6.8). Test UIBT-206: no effect inside a viewport either, when the nested page is opened by URL. |
| T15-13 | Write an audience with `roles` only (role sys_ids) and an empty `role_names`. | A user with the role gets the variant. DONE in test UIBT-115 (15.6.8). |
| T15-14 | Write a `deny` data broker ACL with one role. Run the data broker as a user without the role. | Record the result. The label "Deny Unless" predicts that the run fails. |
| T15-15 | Write a route-level ACL `now.<path>.<route>` with a role that the wide ACL does not name. | Record which users can open the route. DONE in test UIBT-112: only users with the role of the route ACL, and `admin` (15.4.11). |
| T15-16 | Change `sys_ux_app_route.route_type` on a route that has a route-level ACL. | `sys_security_acl.name` ends in the new route type. |
| T15-17 | Give two variants the same `sys_ux_screen.order` and one audience each. Open the page as a user with both roles. | Record which variant shows. DONE in test UIBT-109: the variant with the lower `sys_ux_screen.sys_id` (15.6.8). |
| T15-18 | Create an experience in UI Builder in a scope that starts with `x_snc_`. | Record the ACL name and the URL. The business rule predicts `now.<path>.*`. |
| T15-19 | Rename an audience in the form. | `sys_ux_applicability.api_name` follows the new name. |

## 15.17 Open questions

| # | Question | Why it is open |
|---|---|---|
| 1 | What does the runtime do for a transform data broker with no ACL row, for an admin and for a normal user? | ANSWERED [TEST]: in UI Builder, a user with the role `admin` gets "ACL did not allow execution" in the data resource dialog (15.4.6). On a runtime page, `admin` and a normal user both fail (test UIBT-27, 15.4.10). The call returns HTTP 200 with an inner status 403 and the error "ACL failed for data_broker with no defined failure result." The page shows nothing. The ten shipped transform rows with no ACL were not run. |
| 2 | Does a GraphQL or composite data broker need an execute ACL? | ANSWERED [TEST] by test UIBT-128: no. Such a data broker runs for every user, and an ACL on it is not enforced. Table ACLs cut the data of a GraphQL data broker. Field ACLs were not tested (15.4.12). |
| 3 | What happens when an experience has no `ux_route` ACL and the user is not an admin? | ANSWERED [TEST] by test UIBT-09 (15.4.9). The two `*` ACLs decide. A user with `canvas_user` gets the page. A user with no role gets "Access Denied". One video says that everyone can open it. It may describe an older version or a slip. |
| 4 | How do `now.<path>.*` and `now.<path>.<route>` ACLs combine? | ANSWERED [TEST] by test UIBT-112: they do not combine. The route ACL decides alone for its route. Other routes use the wide ACL (15.4.11). The scripted form follows the same name rule (test UIBT-207). [TEST] |
| 5 | What do the two `ux_route` ACLs named `*` match? | ANSWERED [TEST] by test UIBT-09: every experience with no route ACL of its own. A specific ACL `now.<path>.*` wins over `*` (15.4.2, 15.4.9). |
| 6 | When does the platform use `ux_page` and not `ux_route`? | Only 8 rows. Some are on experiences of the older page model. |
| 7 | Do roles and user criteria on one audience combine, or does one replace the other? | The property text, the form message and the SOW data disagree. |
| 8 | Do several audiences on one variant combine with OR? | ANSWERED [TEST] by test UIBT-115: yes. One of them is enough (15.6.8). |
| 9 | What does `sys_ux_applicability_m2m_screen.order` do? | ANSWERED [TEST] by test UIBT-115: nothing in the variant choice (15.6.8). |
| 10 | What do the keys in `sys_ux_page_registry.auth_routes` do, and which step makes a route public? | ANSWERED [TEST] by tests UIBT-142 and UIBT-207. A route is public by a `ux_route` ACL with the role `public` plus a variant audience with the role `public` (15.10.3). The keys `custom404`, `custom403` and `login` did not swap a page on the Workspace App Shell. On the Portal App Shell all three work: each names a route of the same experience, for the unknown URL, the refused route and the guest (15.10.2). |
| 11 | Which records does "page access controls" in the create-page dialog write? | ANSWERED [TEST] for UI Builder 30.1.12: the dialog has no such option and writes no ACL (test UIBS-03). The videos show the option on another release. |
| 12 | Does the Fluent `Acl()` for `ux_route` need `x.<vendor code>.<path>.*` in an `x_` scope? | UI Builder writes that form. PARTLY ANSWERED by test UIBT-80: an `Acl()` with `name: 'x.906694.uibm-t80.*'` builds and installs. [TEST] ANSWERED [TEST] by tests UIBT-106 and UIBT-112: the form is needed, and it works at run time. A `now.<path>.*` ACL on an `x_` scope experience is ignored. UI Builder shows "Roles: No roles found" because it looks up `now.<path>.*` in every scope (15.4.11). |
| 13 | What is the difference between `local_or_existing` = `Existing` and `Local`? | Both values appear, also on route ACLs that UI Builder made. No source explains them. |
| 14 | Is the audience role name check still case sensitive? | ANSWERED [TEST] by test UIBT-115: no, on dev435256. "UIBM_T1_A" matched the role `uibm_t1_a` (15.6.8). One video from 2021 reports a defect. |
| 15 | Does the instance read `sys_ux_applicability.roles` when `role_names` is empty? | ANSWERED [TEST] by test UIBT-115: yes. When both are filled, `role_names` wins (15.6.8). |
| 16 | Why does one store application with an `sn_` scope have a route ACL named `x.snc.<path>.*`? | One row, `x.snc.notification-dashboard.*`. The business rule "Update Ux Route ACLs" gives `now` for an `sn_` scope. The URL of that experience was not tested. |
| 17 | Which technical names do the roles for AI generation, Platform Analytics and UX analytics have? | The videos give only spoken names. |
| 18 | Which prefix does a route ACL get in an `x_sn_` or `x_snc_` scope on a current release? | The business rule gives `now`. One Share file holds `x.snc.`. No test. |
| 19 | Which code writes the route ACL on Create experience? | The ACL author is `system` in one repository and in test B1-16 (9 seconds after the create). [GH] [TEST] The business rule "Update Ux Route ACLs" only renames. ANSWERED [PDI] (read-only case UIBT-136): the script include `sn_uibtk_api.Experience` writes it through the event `sn_uibtk_api.create.experience.acl` and the script action "Create Experience ACLs". See section 15.4.2. |
| 20 | Does an empty `read` row in `sys_ux_route_permission` mean all users or no user? | ANSWERED [TEST] by tests UIBT-142 and UIBT-207. On a normal page route the rows have no effect at all, empty or filled. On a route under "Dashboard viewport" an empty `read` row means no user. The rows decide record access to the route row, not page access (15.8.1). |
| 21 | Which variant wins when two variants have the same order and the user is in both audiences? | ANSWERED [TEST] by test UIBT-109: the variant with the lower `sys_ux_screen.sys_id` (15.6.8). |
| 22 | Which role does a custom component deploy need? | PARTLY ANSWERED [TEST]: `admin` works. `ui_builder_admin` is enough for the record writes only. It cannot make a scope, filter `sys_app` by `sys_app.scope` or read the company code property, so a real `snc` deploy fails (section 12.7.18). [TEST] The `sys_app` filter fails on a query ACL rule, not on a plain read (section 15.5.1). [PDI] The app creator call passes with `sn_g_app_creator.app_creator`, `sn_app_eng_studio.user` or `app_engine_admin` added, and not with `delegated_developer`. [TEST] That user still gets 403 on the `sys_app` query by scope, and still cannot read the company code property. [TEST] A full deploy into a new scope does not work for that user. `POST /api/now/appcreator` answers 400 in a REST session and 201 in a browser session of the same user (section 12.7.19, round 9). [TEST] So an administrator must create the scope first. The first tests of the added roles used impersonation and Table API calls, not a real `snc` login. A Basic login also needs `snc_basic_auth_api_access` where the restriction is on. Round 6 of the test found the fix. Two read rules for the role, on `sys_app` and on `sys_app.scope`, let the deploy into an existing scope pass. A `query_match` rule alone did not help. (section 12.7.19) [TEST] Test UIBT-156 narrows this. [TEST] In a scope that `admin` made, the deploy of the role-only user ends with "Finished deploying!" but writes empty `sys_ux_lib_component_attr` rows. The field ACLs come from `var_dictionary.*` and `sys_dictionary.*`. The run passes, and the result is broken until an `admin` deploy repairs it (15.14). |
| 23 | Does `admin` pass a role audience without the role? | Answered by test UIBT-07 (15.6.7). [TEST] Yes: on UI Builder 30.1.12 on dev435256, `admin` gets the audience variant without the role. Two videos say otherwise. They may describe an older version or a slip (15.6.4). |
| 24 | What does UI Builder write when the Roles field of the Create experience dialog is empty? | ANSWERED [TEST] by tests UIBS-11 and UIBT-200. The dialog still writes the ACL `now.<path>.*`, with no role row. A logged-in user with no role passed the route check on four such experiences. A guest went to the login page. So the documents are right: the experience is open to all logged-in users (15.3.1). Test UIBT-09 shows that a page with no ACL at all needs a `*` role. |
| 26 | Which call carries the access decision for a refused page? Does a scripted route ACL (`advanced` = true) follow the same name rule? | ANSWERED [TEST] by tests UIBT-200 and UIBT-207. No API call carries it. The HTML document of the page URL maps the refused route to `custom403` in `forwardedRoutes`. A scripted route ACL follows the same name rule, and its role row and script are joined with AND (15.4.11). |
| 27 | Do field ACLs cut the data of a GraphQL data broker? Does a scripted `sys_ux_screen_condition` row work inside a viewport? Do `sys_ux_list.roles` and `sys_ux_list.groups` filter a list? | PARTLY ANSWERED [TEST] by test UIBT-206: scripted rows inside a viewport are accepted, and they changed nothing when the nested page was opened by URL (15.6.8). A viewport that is loaded by a handler or by tabs is not tested. Field ACLs with a GraphQL data broker and the two `sys_ux_list` fields are not tested. [UNSURE] |
| 25 | Why did the "Refresh" button of the UIBT-27 page send no request? | ANSWERED [TEST] by test UIBT-111: it does send one, `POST /api/now/v1/batch`. The older observation was wrong. Brokers B and C answer "ACL failed" in that call (15.4.10). |
