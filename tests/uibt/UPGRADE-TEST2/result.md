# UPGRADE-TEST2 (batch "U2-upgrade"), 2026-11-28

Every fact below was seen on the instance on 2026-11-28. [TEST]

Instance: dev435256 (personal developer instance, UI Builder 30.1.12). User `admin`, no impersonation.
Run: 2026-11-28, about 16:08 to 16:35 Denver time. The instance stores UTC. Times below are UTC; Denver time is UTC minus 7 hours (23:20 UTC is 16:20 Denver).
Raw rows: `before/` (full rows of both app scopes before any change), `pre/` (just before the update), `post/` (after the update, before any resolution), `final/` (after the clean-up), `reads/`.
The table reads for `sys_upgrade_history`, `sys_upgrade_history_log` and `sys_store_app` were made in the browser as `admin`. The `now-sdk` user gets 0 rows from these three tables, so their values are in this file and not in JSON files.

## Summary

| Point | Status | Result in one line |
|---|---|---|
| 1. "Skipped and different": the vendor changed a record that the customer also changed | PASS (for `sys_ux_client_script`, not for a page) | 2 of 22 customized records were changed by the new version. Both got `disposition` 4 "Skipped", `changed` true, `change_type` `no_code`, `resolution_status` `not_reviewed`, and stood under "Skipped Changes to Review (2)". `sys_upgrade_history.skipped_and_different` was 2 and "Changes skipped" was 2. |
| 2. The "Resolve Conflicts" form with real differences | PASS (one limit) | Two columns "Base System" and "Customized". Rows with a difference have a darker background. Buttons "Revert to Base System" and "Save Merge". Limit: the two long text fields were read-only on the form, so the hand merge was done on the record itself. |
| 3. The three resolutions | PASS | "Save Merge" set `reviewed_merged` and changed nothing else. Setting Resolution to "Reviewed and Retained" changes only the log row. "Revert to Base System" writes the NEW vendor state: for a file that the vendor deleted, it deleted the record. |
| 4. (a) The original gets the update, the duplicate does not | PASS | The shipped page "Search and explore" changed (`composition` 478,715 to 406,793 characters, one client script deleted). The duplicate made 76 seconds before the update did not change in any field. The update log has no row for it. |
| 5. (b) Presets and updates | PASS (storage and UI Builder; no run-time check) | The update changed `properties` of 6 shipped presets. The pages that use them store no copy of these values. UI Builder shows the new preset value on a page whose own row did not change. A customized preset was skipped. |
| 6. A shipped page with `sys_policy` = `read` | New fact | The Table API refuses a write, also for `admin` and with `sysparm_transaction_scope`. All 124 `sys_ux_macroponent` rows of `sn_cmdb_ws` are like that. So a page of CMDB Workspace cannot become "skipped" at all. |
| 7. UI Builder after the update | PASS | No notice, banner or badge about a skipped record. Only the usual scope banner. |

Not reached: a `sys_ux_macroponent` page that is "skipped and different". The editable pages we changed (5 pages of `sn_admin_center`) were not changed by the new version. Version 6.4.5 changed no `sys_ux_*` file at all. The pages that the other update did change (32 macroponents of `sn_cmdb_ws`) are all read-only. Only one update round was run, because the first round already gave `skipped_and_different` = 2.

## Choice of the apps

Candidates (scope, installed version > latest version, facts):

| App | Versions | Facts | Choice |
|---|---|---|---|
| `sn_cmdb_ws` CMDB Workspace (c8ab76825371201032b7ddeeff7b1280) | 9.3.2 > 9.7.1 | Largest version jump. 124 macroponents (73 pages), 102 screens, 20 page properties, 1,178 client scripts, 463 presets, 31 controllers, 19 `sys_ux_list` rows, 43 declarative actions. The newest vendor change dates are from 2026-09 and 2026-10. All 124 macroponents have `sys_policy` = `read`; all other tables have an empty `sys_policy`. `sys_app_version.dependencies` of 9.7.1 names one app that is behind: `sn_cmdb_pg_templts` 3.2.7 (installed 3.2.6). | CHOSEN (presets, lists, actions, scripts, and the duplicate) |
| `sn_admin_center` Admin Center (1163fa730f102010e8c940c1df767e8c) | 6.2.1 > 6.4.5 | 48 pages, all editable (empty `sys_policy`), 73 screens, 241 client scripts, 1 page property. No preset, no list, no declarative action. No dependency is behind. | CHOSEN (editable pages) |
| `sn_oe_sfs` | 9.0.7 > 9.2.0 | 104 editable pages. No dependency is behind. | Kept as the second round. Not used. |
| `sn_vsc` Security Center | 3.4.2 > 3.5.3 | 53 editable pages. No dependency is behind. | Not used |
| `sn_sow`, `sn_sow_inc`, `sn_sow_interaction`, `sn_sow_itsm_common` | 9.3.1 > 9.4.2 | Small jump, long dependency chains (see the first test). | Not used |

How the records were picked: you cannot see the files of the new version before the install. So we took the records that the vendor changed last and most often (`sys_updated_on` and `sys_mod_count` of the shipped rows). This worked for 2 of 13 records in `sn_cmdb_ws` and for 0 of 9 in `sn_admin_center`.

Apps updated: 2. `sn_cmdb_ws` 9.3.2 to 9.7.1 and `sn_admin_center` 6.2.1 to 6.4.5. The installer pulled in 0 more apps. `sn_cmdb_pg_templts` stayed on 3.2.6 although the version row of CMDB Workspace 9.7.1 names 3.2.7. UI Builder and the `sn_uibtk*` apps were not updated.

## What was customized (23:13:05 to 23:13:18 UTC)

All 22 changes were made with `PATCH /api/now/table/<table>/<sys_id>?sysparm_transaction_scope=<app sys_id>` from a classic page tab. Each change is small and has the mark "UIBM".
The Table API made one new update set "Default" in each app scope: f5d3659e83f81710d6401665eeaad3ac (`sn_cmdb_ws`) and 26d3a59e83f81710d6401665eeaad392 (`sn_admin_center`). The session application stayed `global`.

| # | App | Table | sys_id | Name | Change |
|---|---|---|---|---|---|
| 1 | `sn_cmdb_ws` | `sys_ux_screen` | 785a21e34f63f610cc3187af20ce0bf3 | CMDB Group - All CIs Default | `order` 0 to 1 |
| 2 | `sn_cmdb_ws` | `sys_ux_screen` | dc11dd60430db51017b739603ab8f29d | Default | `order` 0 to 1 |
| 3 | `sn_cmdb_ws` | `sys_ux_page_property` | 509fbabfff803210cc31ffffffffffd3 | chrome_toolbar | `description` + " UIBM upgrade test 2" |
| 4 | `sn_cmdb_ws` | `sys_ux_page_property` | 3399d319ff18b210cc31ffffffffff06 | featureRoutes | `description` |
| 5 | `sn_cmdb_ws` | `sys_ux_client_script` | 81488f8db7810310a349ca5dde11a930 | SGW Process Dynamic IRE Property | first line "// UIBM upgrade test 2" added to `script` |
| 6 | `sn_cmdb_ws` | `sys_ux_client_script` | 4e9709094395b11017b739603ab8f285 | Get policy details success | same |
| 7 | `sn_cmdb_ws` | `sys_ux_client_script` | 046f8fa23f60b2101c67af4e001f8b26 | Handle content selection | same |
| 8 | `sn_cmdb_ws` | `sys_declarative_action_assignment` | dee1b98093f03110f769fa6074891855 | remediate_duplicate_task | `order` 200 to 201 |
| 9 | `sn_cmdb_ws` | `sys_declarative_action_assignment` | 896b27e27f931210e1a435c59c866519 | create-new-uxf | `order` + 1 |
| 10 | `sn_cmdb_ws` | `sys_ux_list` | 00a08b02ff9472104603ffffffffff85 | CI Identifier | `order` 20 to 21 |
| 11 | `sn_cmdb_ws` | `sys_ux_list` | 5cbfbaceff5472104603ffffffffff07 | CMDB Groups | `order` + 1 |
| 12 | `sn_cmdb_ws` | `sys_ux_component_preset` | dc336dc54380711017b739603ab8f2dc | Navigation content tree | `description` |
| 13 | `sn_cmdb_ws` | `sys_ux_component_preset` | 984285e5ff436210a27bffffffffff1f | Explore CI Main Content Loader | `description` |
| 14 | `sn_admin_center` | `sys_ux_macroponent` (page) | ef4e8de15b31011011ca51d11581c7d7 | Home (page "Adoption Blueprint Details") | `composition`: first `elementLabel` "Info Modal" to "Info Modal UIBM" |
| 15 | `sn_admin_center` | `sys_ux_macroponent` (page) | e37e41255b31011011ca51d11581c73c | Home | `description` |
| 16 | `sn_admin_center` | `sys_ux_macroponent` (page) | a7714adbb77211109cfe23508e11a928 | Share form default | `description` |
| 17 | `sn_admin_center` | `sys_ux_macroponent` (page) | 0761a7a37f32121053680a2d3b86653f | Default | `description` |
| 18 | `sn_admin_center` | `sys_ux_macroponent` (page) | b3b73710b78201109cfe23508e11a945 | Admin Center BOD Apps List | `description` |
| 19 | `sn_admin_center` | `sys_ux_screen` | af4e8de15b31011011ca51d11581c7d9 | Adoption Blueprint Details default | `order` 0 to 1 |
| 20 | `sn_admin_center` | `sys_ux_client_script` | cdae58d1ff6443102c47ffffffffff57 | install_ia_heading/text | first line added to `script` |
| 21 | `sn_admin_center` | `sys_ux_client_script` | c62ec32043b35510b643a7ec6bb8f25d | stylized_text_4/text | same |
| 22 | `sn_admin_center` | `sys_ux_page_property` | 0c8d01e15b31011011ca51d11581c7d7 | ace_application_id | `description` |

Side effects of these writes: a change of `description` on a `sys_ux_macroponent` row also rewrote `required_translations`. A change of `description` on the `sys_ux_page_property` row of `sn_admin_center` also filled `unique_name`.

Refused write: `PATCH sys_ux_macroponent/8609f09d53547610129bddeeff7b12a8` ("SGW Governance Default", `sn_cmdb_ws`, `sys_policy` = `read`) with `sysparm_transaction_scope`. Answer: status "failure", "Operation Failed", "ACL Exception Update Failed due to security constraints". Nothing was written.
UI Builder shows this banner on such a page: "Read-only. The page definition has a protection policy." The variant settings of the same page show "Protection policy: None", because that box reads the `sys_ux_screen` row, not the macroponent.

Duplicate (23:19:17 to 23:19:20 UTC), in UI Builder: experience "Service Graph Workspace" (`sys_ux_page_registry` 4234ee3fff403210cc31ffffffffff65, path `sgw`) > page "Explore and Search" > row menu "View settings" > variant "Search and explore" > Actions > "Duplicate" > dialog "Tell us about your variant" > "Create".
Green message: "A variant named Search and explore copy has been duplicated for the Explore and Search page." with the button "Open in editor". No hook notice about upgrades showed.
The step made 15 records, all in Global (`reads/dup_created_metadata.json`): 1 `sys_ux_macroponent` (b04521d2833c1710d6401665eeaad3a5), 1 `sys_ux_screen` (9945a1d2833c1710d6401665eeaad386, `order` 0 like the source), 10 `sys_ux_client_script`, 1 `sys_ux_event`, 1 `sys_ux_applicability_m2m_screen` (the audience "CMDB User") and 1 `sys_uib_screen_test_values`.
The copy of the macroponent has an empty `sys_policy` (the source has `read`). We renamed the screen and the macroponent to "UIBM dup2 of Search and explore" and set the screen to `active` = false, so it cannot be served.
The source is a read-only page. "Duplicate" works on it.

## The Store update

- Request: 23:20:07 UTC, `POST /api/sn_cicd/app/batch/install` (body in `reads/install_call.json`). Answer: status 0 "Pending", progress id 4d752dd2833c1710d6401665eeaad39a, batch plan 81752dd2833c1710d6401665eeaad39a.
- Progress: 23:21:14 "Running" 84 percent, "Enumerating customizations". 23:21:54 status 2 "Successful", "Successfully installed batch". About 105 seconds.
- Batch items: "Admin Center" 6.4.5 "Installed", "CMDB Workspace" 9.7.1 "Installed". No other item.
- `sys_store_app` after: `sn_admin_center` 6.4.5 (`update_date` 23:21:03), `sn_cmdb_ws` 9.7.1 (`update_date` 23:21:43), `sn_cmdb_pg_templts` still 3.2.6. `update_available` is still `true` on all three.

`sys_upgrade_history` rows made by the update (`from_version` is "n/a" on all):

| Short name here | sys_id | `history_type` | `to_version` | Started | Counters after the summary job |
|---|---|---|---|---|---|
| batch | 7785e116833c1710d6401665eeaad398 | `batch_install` | "UIBM upgrade test 2 sn_cmdb_ws + sn_admin_center" | 23:20:35 | none |
| AC | 2695e516833c1710d6401665eeaad37c | `application` | `sn_admin_center` | 23:20:47 | `summary` 125, `skipped` 21, `skipped_and_different` 12, `skipped_and_not_different` 9, `changes_skipped` 17, `changes_applied` 92, `changes_processed` 109, `updated` 90, `added` 2, `deleted` 0, `unchanged` 0 |
| C1 | 2795a916833c1710d6401665eeaad3a2 | `application` | `sn_cmdb_ws` | 23:20:51 | `summary` 1590, `skipped` 22, `skipped_and_different` 2, `skipped_and_not_different` 20, `changes_skipped` 2, `changes_applied` 462, `changes_processed` 464, `updated` 271, `added` 183, `deleted` 8, `unchanged` 915 |
| C2 | 4ec5a1d6833c1710d6401665eeaad360 | `application` | `sn_cmdb_ws` | 23:21:34 | `summary` 6960, `skipped` 13, `skipped_and_different` 0, `skipped_and_not_different` 13, `changes_skipped` 0, `changes_applied` 8, `changes_processed` 8, `updated` 4, `added` 4, `unchanged` 6620 |

Two things here are odd, and we only report them:

- The update wrote TWO `application` rows for `sn_cmdb_ws`. C1 holds the real changes. C2 is a second load 43 seconds later. In C2 all 13 customized records are "skipped and not different", also the two that were different in C1. This fits the help text of the form: a record counts as "different" when the vendor file differs from the file of the previous load.
- C1 also holds log rows with `plugin` = `sn_admin_center`: 9 "Skipped", 915 "Unchanged" and 3 "Not Latest". So the 9 skipped Admin Center records have a row in AC and a second row in C1. The counter `skipped_and_not_different` 20 of C1 is 11 + 9.

### `sys_upgrade_history_log` rows (exact)

Labels of `disposition` on this instance: 1 Inserted, 2 Updated, 3 Deleted, 4 Skipped, 5 Reverted, 6 Not Found, 7 Unchanged, 9 Skipped Error, 10 Skipped Manual Merge, 11 Skipped Apply Once, 12 Not Latest. Labels of `change_type`: `not_evaluated` "Not evaluated", `no_code` "Code unchanged", `code` "Code changed", `undetermined` "Unable to determine".

| History | `plugin` | `disposition` | Rows | `changed` | `change_type` | `resolution_status` |
|---|---|---|---|---|---|---|
| C1 | `sn_cmdb_ws` | 4 Skipped | 2 | true | `no_code` | `not_reviewed` |
| C1 | `sn_cmdb_ws` | 4 Skipped | 11 | false | `not_evaluated` | empty |
| C1 | `sn_cmdb_ws` | 1 Inserted | 183 | true | `not_evaluated` | empty |
| C1 | `sn_cmdb_ws` | 2 Updated | 271 | true | `not_evaluated` | empty |
| C1 | `sn_cmdb_ws` | 3 Deleted | 8 | true | `not_evaluated` | empty |
| C1 | `sn_admin_center` | 4 Skipped | 9 | false | `not_evaluated` | empty |
| C1 | `sn_admin_center` | 7 Unchanged | 915 | false | `not_evaluated` | empty |
| C1 | `sn_admin_center` | 12 Not Latest | 3 | false | `not_evaluated` | empty |
| C2 | `sn_cmdb_ws` | 4 Skipped | 13 | false | `not_evaluated` or empty | empty |
| C2 | `sn_cmdb_ws` | 1 Inserted / 2 Updated | 4 / 4 | true | `not_evaluated` | empty |
| C2 | `sn_cmdb_ws` | 7 Unchanged | 6620 | false | | empty |
| C2 | `sn_cmdb_ws` | 11 Skipped Apply Once | 315 | false | `not_evaluated` | empty |
| AC | `sn_admin_center` | 4 Skipped | 9 | false | `not_evaluated` | empty |
| AC | `sn_admin_center` | 10 Skipped Manual Merge | 5 | true | `no_code` | `not_reviewed` |
| AC | `sn_admin_center` | 1 Inserted / 2 Updated | 2 / 90 | true | `not_evaluated` | empty |
| AC | `sn_admin_center` | 6 Not Found | 12 | true | `not_evaluated` | empty |

The skipped rows are exactly the 22 customized records: 13 in `sn_cmdb_ws` and 9 in `sn_admin_center`. No other record of ours and no record of the duplicate has a row.
The 5 rows "Skipped Manual Merge" are `sys_choice` sets of Admin Center tables (for example `sys_choice_sn_admin_center_application_action`). We did not change them. They show that a second kind of row can sit under "Skipped Changes to Review".

The two "skipped and different" rows (history C1):

| Log sys_id | `file_name` | `type` | What the vendor did in 9.7.1 |
|---|---|---|---|
| 95b5ed56833c1710d6401665eeaad383 | `sys_ux_client_script_4e9709094395b11017b739603ab8f285` ("Get policy details success") | UX Client Script, Priority 5 | Changed `script` (17,063 to 18,126 characters) and `required_translations` |
| a9b52196833c1710d6401665eeaad38d | `sys_ux_client_script_81488f8db7810310a349ca5dde11a930` ("SGW Process Dynamic IRE Property") | UX Client Script | DELETED the file. The new version of the page "SGW Governance Default" does not use this script any more. |

Both rows: `payload` holds the vendor XML that was not applied (20,507 characters for the first), `payload_diff` is empty.
`change_type` is `no_code` ("Code unchanged") on both, although the `script` field differs. We do not know how the platform sets this field.

Where the rows stand on the history form (`sys_upgrade_history.do`, related lists):

| History | Before any resolution | After the resolutions |
|---|---|---|
| C1 | "Skipped Changes to Review (2)", "Customizations Unchanged (20)", "Changes Applied (462)", "Upgrade Details (1402)". Field "Changes skipped" 2, "Changes applied" 462, "Changes processed" 464, "Copies to review" 0, "Auto resolved" 0. | "Skipped Changes to Review" empty, "Skipped Changes Reviewed (2)", "Customizations Unchanged (20)" |
| AC | not read before | "Skipped Changes to Review (5)" (the `sys_choice` rows), "Skipped Changes Reviewed (9)" (our 9 reverted rows), "Customizations Unchanged" empty, "Changes Applied (92)", "Upgrade Details (118)". "Changes skipped" 17. |

So a "skipped and not different" row leaves the list "Customizations Unchanged" when it is reverted, and then stands under "Skipped Changes Reviewed".

`sys_update_version`: for each skipped record the update wrote two rows with `state` `history`, `source_table` `sys_store_app`, `sys_created_by` `system` (one per load, for example 23:21:14 and 23:22:42). The customer version stayed `current`.

## The "Resolve Conflicts" form

URL: `merge_form_upgrade.do?sysparm_upgrade_history_log_id=<log sys_id>`. Title: "Resolve Conflicts[sys_ux_client_script]Get policy details success". Image: `images/req-ch16-22.jpg`.

With the session application on Global, the form showed "Not authorized to update this record" and "This record is in the CMDB Workspace application, but Global is the current application. To edit this record click here." It had no buttons. So we set the session application to CMDB Workspace with `PUT /api/now/ui/concoursepicker/application` from 23:24:58 to 23:25:54 UTC (56 seconds) and set it back to `global` (checked with GET, also at the end of the run). No record of another helper was made in the CMDB Workspace scope in that time (checked on `sys_metadata`).

What the form shows:

- Buttons at the top right: "Revert to Base System", a help icon "?", "Save Merge". A back arrow at the top left.
- A red message: "Warning: This is a High Risk file that might get updated again in later releases. Revert this record to Base System to reduce conflicts: See comparison".
- Two columns: "Base System" (left, the vendor file of the new version, all fields grey and read-only) and "Customized" (right, the record on the instance, with normal form fields).
- One row per field: Action, Controller Preset, Client Script Include Dependencies, Macroponent, Name, Preset, Required translations, Script, API version, Protection policy, Target, Type.
- How a difference is marked: the whole row has a darker grey-blue background (CSS class `yes_highlight`; equal rows have `no_highlight`). For a screen reader the row has the text "Values are different"; an equal row has "Nothing to move". Here two rows were marked: "Required translations" and "Script".
- The row "Action" shows the vendor action. For the first record it is "INSERT_OR_UPDATE" on both sides. For the second record the left side shows "DELETE", all left fields are empty, and every row is marked as different.
- The two marked fields are long text fields. Both sides were read-only text boxes. We found no arrow and no diff editor for them on this form. The script file of the form (`mergeTool.jsx`) holds a side-by-side diff editor, but it did not open for these two fields. The first test saw a code editor on the form of a `sys_ux_macroponent` row.

The marks "≠ [SN Utils Compare]" and "[SN Utils] Switch to ... application" in the image come from a browser extension, not from ServiceNow.

## The resolutions and what each wrote

| Resolution | Row | What we did | What it wrote |
|---|---|---|---|
| "Reviewed and Merged" | 95b5ed56... (Get policy details success) | "Save Merge" on the form at 23:25:48, with no field changed (the long fields are read-only there). | Only the log row: `resolution_status` = `reviewed_merged`; `disposition` stays 4. The record did not change (`script` still our old version, `sys_mod_count` the same). One new `sys_update_xml` row for the LOG row itself (`sys_upgrade_history_log_95b5ed56833c1710d6401665eeaad383`) in the "Default" update set of the app scope, so the resolution can travel in an update set. No new `sys_update_version` row for the record. After the save the browser went back to the page before. |
| The merge itself, by hand | the same record | At 23:26:24 we wrote the record with the Table API: `script` = our comment line + the vendor script of 9.7.1 (taken from `sys_upgrade_history_log.payload`), `required_translations` = the vendor value. | The record (`sys_mod_count` 344 to 345). The same customer `sys_update_xml` row in the app's "Default" update set. A new `current` row in `sys_update_version` with `source_table` `sys_update_set`. The log row did not change. |
| "Reviewed and Retained" | a9b52196... (SGW Process Dynamic IRE Property) | Set `resolution_status` = `reviewed_retained` on the log row (the field "Resolution" of the form; we wrote it with the Table API) at 23:26:24. | Only the log row. `disposition` stays 4. The record and the version tables did not change. The Table API write made no `sys_update_xml` row (the form may make one, as "Save Merge" did; not tested). The form of the log row then still has "Resolve Conflicts" and "Revert to Base System". |
| "Revert to Base System" on a row that the vendor deleted | a9b52196... | Button on the log row form at 23:28:39, session in Global. No confirm dialog. | The record was DELETED (the vendor state of 9.7.1, not the old shipped version). Log row: `disposition` 5 "Reverted", `resolution_status` `reviewed_reverted`. Buttons then: Update, "Reapply Changes", Delete. One new `sys_update_xml` row with `action` DELETE in the GLOBAL "Default" update set (0f069bb055b703102ca070799200e85d). One new `sys_update_version` row: `state` `current`, `action` DELETE, `source_table` `sys_store_app`, `reverted_from` = the newest `history` row of the store. |
| "Revert to Base System" on 20 "not different" rows | the other 20 customized records | The same button, one row per record (the AC rows for Admin Center, the C2 rows for CMDB Workspace), 23:29:08 to 23:31:13. | Each record is equal to its row in `before/` in every field, also `sys_mod_count` and `sys_updated_on`. Per record: one more `sys_update_xml` row in the Global "Default" update set and one `sys_update_version` row `current` from `sys_store_app` with `reverted_from`. The revert works with the session in Global. |

"Revert to Base System" on the merged record (4e970909...) was not used. It is left as the live example.
A revert in one history row does not change the row of the same record in the other history: the C1 row of a record that was reverted from its C2 row still shows `disposition` 4.

## Duplicate against source (point a)

| Record | Before the update | After the update |
|---|---|---|
| Source `sys_ux_macroponent` 0838fdc2ff1c721096b3ffffffffffa2 "Search and explore" (`sn_cmdb_ws`) | `composition` 478,715 characters, `data` 30,526, `required_translations` 1,419, 10 client scripts | Log row in C1: `disposition` 2 "Updated". `composition` 406,793, `data` 12,290, `required_translations` 1,252, 9 client scripts (one deleted). `sys_updated_on` is the vendor's time 2026-09-28 22:47:00. |
| Source `sys_ux_screen` c438fdc2ff1c721096b3ffffffffffac | | Not changed |
| Duplicate `sys_ux_macroponent` b04521d2833c1710d6401665eeaad3a5 (Global) | `composition` 478,711 characters (the old content with new client script ids) | No field changed. No log row. |
| Duplicate `sys_ux_screen` 9945a1d2833c1710d6401665eeaad386 and its 10 client scripts | | No field changed. No log row. |

So the statement holds: the original got the update, the duplicate stayed on the old content. After one update the duplicate was already 72,000 characters of page content behind, and it still points to data resources of the vendor that the new page no longer uses.

## Presets (point b)

The update of `sn_cmdb_ws` changed 6 shipped `sys_ux_component_preset` rows (field `properties` only) and deleted one ("Search result count badge"). No `sys_ux_controller` row changed.

| Preset | Changed property | Page that uses it | Page row changed by the update? | What the page stores for this element |
|---|---|---|---|---|
| 852c3e9743c1b11017b739603ab8f271 "Work notes activity stream" | `table`: literal "cmdb_data_management_policy" became a binding to `policyData.table` | 58115920430db51017b739603ab8f235 "Default" (Data Manager Policy Details) | No | `preset.id` only; no property value |
| b4cb3a9743c1b11017b739603ab8f2a7 "Work notes compose" | `table`: the same change | the same page | No | `preset.id` only |
| 523f412f77271110960ced43ba5a9911 "(CMDB owned) Unified Map" | `reduceMotion`: other binding address | 50182083... "CMDB Unified Map" | No | 2 overridden values (`controlsPosition`, `disableEdgesContextMenu`); both stayed |
| 0cc884b6..., 1f33ae7c..., 55b22f0f... | `emptyStateContent`, `allRecordsSelected` and others | "Default" (0ccc086b...), "Data Manager Default" (0ccb2a08...) | Yes, in other parts; the element node is equal before and after | no changed key is stored in the page |

In UI Builder after the update, the page "Data Manager Policy Details" shows for the element "Work notes activity stream": "Preset used: Work notes activity stream", "Controller: Data Manager Policy Details", and the property "Table" as a data pill "dataManagerPolicy... > ... > table" with the wand icon. That is the new preset value. The page row itself did not change. So a value that is not overridden follows the preset.
A value that is overridden stayed in the page (the two values of "CMDB Unified Map"). No page overrides a property that the vendor changed, so the direct clash "override against new preset value" was not seen.
The two presets that we customized (rows 12 and 13) were skipped like any other record ("skipped and not different"; the vendor did not change them).
The preset of the first test (d7949c3dcbdd311078520592a2e8663a) did not change in 9.7.1.
Not done: no run-time check of the page in the browser.

## UI Builder and run time after the update

- Page "Adoption Blueprint Details" of Admin Center (macroponent ef4e8de1..., skipped): the tree shows our label "Info Modal UIBM". The only banner is "Different application scope. The page is in Admin Center." with "Edit in original scope". The page list of the experience shows "Modified Nov 28, 2026" for the page and the variant, and `order` 1. No notice, banner or issue badge about the update or about a skipped record.
- Run time: the records are what the run time reads. After the update and before any resolution, all 22 customized records were still our versions (`post/` against `before/`). For the script "Get policy details success" this means: the updated controller page "Data Manager Policy Form" (its `state_properties` changed) ran with our older script. The skipped script that the vendor deleted stayed as a row that no page uses. We did not open these pages at run time.

## Monograph statements (monograph/ch16-lifecycle.md)

| Place | Statement | What the test showed | Verdict |
|---|---|---|---|
| 16.9.2 | "The upgrade flags the record. A developer must merge it by hand." | True for a record that the vendor also changed: `disposition` 4, `changed` true, `resolution_status` `not_reviewed`, list "Skipped Changes to Review", counter "Changes skipped". The merge is by hand; for the two long fields the form gave no merge help. | Confirmed for "skipped and different" |
| 16.9.2 | "We did not see which `resolution_status` a 'skipped and different' row gets." | `not_reviewed`. Also `changed` = true and `change_type` = `no_code`. | Settled |
| 16.9.2 | "The case with a vendor change was not exercised. That case has the counter `skipped_and_different` and the list 'Skipped Changes to Review'." | Seen: `skipped_and_different` 2, `changes_skipped` 2, "Skipped Changes to Review (2)". | Settled |
| 16.9.2 | "For a customized record, the row has `disposition` 4 (Skipped) or 10 (Skipped Manual Merge)." | All 22 customized `sys_ux_*` and declarative action records got 4. Value 10 was on 5 `sys_choice` rows that we did not change. | Confirmed for 4; 10 seen on another record type |
| 16.9.2 | "Most shipped pages are read-only ... A customer cannot change them at all." and the skip rule applies to "shipped rows that an admin changes outside the page editor" ([UNSURE]) | All 124 macroponents of `sn_cmdb_ws` have `sys_policy` = `read`; the Table API refused a write as `admin`. But screens, page properties, client scripts, presets, `sys_ux_list` rows and declarative actions of the same app have no policy, can be changed, and were skipped. | Confirmed, and the second point is now proven |
| 16.9.2 | "Not every `not_reviewed` row is a sign of a customer change." | The 5 "Skipped Manual Merge" rows of Admin Center are `not_reviewed` and are not our changes. | Confirmed again |
| 16.9.2 / 16.9.11 | "A skipped `sys_ux_macroponent` row can lack the 'Resolve conflicts' option." | Not tested for a macroponent. The form of a skipped `sys_ux_client_script` row has "Resolve Conflicts". | Not settled |
| 16.9.3 | "When ServiceNow updates the original, the original gets the update. The duplicate does not." | Seen: the source page was "Updated" and lost 72,000 characters of `composition`; the duplicate had no log row and no changed field. | Confirmed |
| 16.9.3 | The `sys_uib_hook` notice "Duplicated variants will not automatically receive upgrades." is not general. | No such notice when a variant of "Service Graph Workspace" was duplicated. | Confirmed again |
| 16.9.3 | "The copy keeps the `order` of the source." | 0 and 0 again. | Confirmed |
| 16.9.3 / 16.9.13 (UIBW-04) | Which records does "Duplicate" make? | For this page 15 rows in Global: macroponent, screen, 10 client scripts, 1 `sys_ux_event`, 1 `sys_ux_applicability_m2m_screen` (the audience), 1 `sys_uib_screen_test_values`. The `sys_ux_event` row and the audience row are new compared with the first test. | Refined |
| 16.9.3 | "'Duplicate' works while the page is read-only" | Works on a page with `sys_policy` = `read`. The copy has an empty `sys_policy`. | Confirmed, with a new fact |
| 16.9.4 / 16.9.13 (UIBW-06) | "Do preset values that the customer did not override follow a Store update?" | Yes at the storage level and in UI Builder: 6 presets changed, the pages store no copy, UI Builder shows the new value on a page that did not change. Overridden values of other properties stayed. Not checked at run time. | Settled (run time not seen) |
| 16.9.13 (UIBW-03) | "Which field makes UI Builder show a shipped page as read-only?" | Fits `sys_ux_macroponent.sys_policy` = `read` again: banner "Read-only. The page definition has a protection policy." and the Table API refuses the write. The box "Protection policy" in the variant settings shows "None" for the same page. | Supported |
| 16.9.13 | "Does the next update see a reverted record as customized again?" | Not tested. | Open |
| 16.9.14 / first test | "'Revert to Base System' ... The record is equal to the row saved before." | True when the vendor did not change the file. When the vendor changed it, the revert applies the NEW vendor state (here: it deleted the record). | Refined |
| 16.9.6 | A Store update writes `sys_update_version` rows `history` from `sys_store_app` for skipped records. | Seen again; two rows per record, because the app was loaded twice. | Confirmed |
| 16.9.7 | "`sys_store_app.update_available` still shows `true`" and "Successfully installed batch". | Both seen again. | Confirmed |
| (new) | | `sys_app_version.dependencies` named `sn_cmdb_pg_templts:3.2.7`, but the batch install did not update that app. | New fact |
| (new) | | One batch install of two apps wrote two `application` history rows for one app, and put summary rows of the other app into the first of them. | New fact, not explained |

## Records left on the instance

Stock records (no "UIBM" prefix):

| Table | sys_id | Name | State now | How to restore |
|---|---|---|---|---|
| `sys_ux_client_script` | 4e9709094395b11017b739603ab8f285 | Get policy details success (`sn_cmdb_ws`) | LEFT CUSTOMIZED on purpose: the vendor script of 9.7.1 with the first line "// UIBM upgrade test 2 (merged by hand)". Log row 95b5ed56833c1710d6401665eeaad383 shows "Reviewed and Merged". | Open the log row and press "Revert to Base System". The row before the test is in `before/scope_sys_ux_client_script.json`, but the right state now is the 9.7.1 file. |
| `sys_ux_client_script` | 81488f8db7810310a349ca5dde11a930 | SGW Process Dynamic IRE Property (`sn_cmdb_ws`) | DELETED by "Revert to Base System". This is the state of version 9.7.1. | Nothing to do. To get our copy back: log row a9b52196833c1710d6401665eeaad38d, "Reapply Changes" (not tested). |
| The other 20 customized records (table above, rows 1 to 4 and 7 to 22) | | | RESTORED. Each is equal to its row in `before/` (`final/` holds the rows). | Done |
| `sn_cmdb_ws` | c8ab76825371201032b7ddeeff7b1280 | CMDB Workspace | On 9.7.1 (was 9.3.2) | Rollback link of the batch: `/api/sn_cicd/app/batch/rollback/81752dd2833c1710d6401665eeaad39a`. Not used. |
| `sn_admin_center` | 1163fa730f102010e8c940c1df767e8c | Admin Center | On 6.4.5 (was 6.2.1) | The same rollback link |

The two records that the first test left customized ("Assign SDM role", page and screen, `sn_sow_itsm_admin`) were not touched.

Records created:

| Table | sys_id | What | Scope |
|---|---|---|---|
| `sys_ux_screen` | 9945a1d2833c1710d6401665eeaad386 | UIBM dup2 of Search and explore (`active` false, `order` 0) | global |
| `sys_ux_macroponent` | b04521d2833c1710d6401665eeaad3a5 | UIBM dup2 of Search and explore | global |
| `sys_ux_client_script` (10), `sys_ux_event` (1), `sys_ux_applicability_m2m_screen` (1), `sys_uib_screen_test_values` (1) | see `reads/dup_created_metadata.json` | Copies made by "Duplicate" (the names are the vendor's names) | global |
| `sys_update_set` | f5d3659e83f81710d6401665eeaad3ac | "Default", made by the Table API for the app scope; 13 customer rows and 1 row for the merged log row | `sn_cmdb_ws` |
| `sys_update_set` | 26d3a59e83f81710d6401665eeaad392 | "Default", made the same way; 9 customer rows | `sn_admin_center` |
| `sys_update_xml` | 21 rows | Written by the 21 reverts into the Global "Default" update set (20 INSERT_OR_UPDATE, 1 DELETE), `application` = the app | global update set |
| `sys_update_version` | 107 rows since 23:00 UTC | 61 `history` from the store, 23 customer versions (now `previous`), 21 `current` from the reverts, 2 `current` customer versions | |
| `sys_batch_install_plan` | 81752dd2833c1710d6401665eeaad39a | UIBM upgrade test 2 sn_cmdb_ws + sn_admin_center | |
| `sys_upgrade_history` | 4 rows | see above | |

Session at the end: application `global`, update set "Default [Global]". Our two browser tabs are closed.

Image: `images/req-ch16-22.jpg` (the "Resolve Conflicts" form with two different fields).
