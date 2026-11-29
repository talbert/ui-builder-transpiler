# UPGRADE-TEST (batch "U-upgrade"), 2026-11-28

Instance: dev435256 (personal developer instance, UI Builder 30.1.12, Brazil patch 1). User `admin`, no impersonation. Session application stayed `global` (checked before the update, after "Edit in original scope", and at the end).
Run: 2026-11-28, about 15:35 to 16:10 Denver time. The instance stores UTC; times below are Denver time (UTC minus 7 hours) unless marked UTC.
Detail files: `test1-upgrade.md`, `test2-duplicate.md`, `test3-presets.md`, `test4-blank-page.md`. Raw rows: `before/` (rows before any change), `pre/` (just before the update), `post/` (after the update), `after_revert/`, `reads/`, `t4/`.

## Summary

| Test | Status | Result in one line |
|---|---|---|
| 1. An upgrade skips a stock record that the customer changed | PASS (with one limit) | The Store update of `sn_sow_itsm_admin` 9.3.1 to 9.4.2 logged exactly the 3 customized records as `disposition` 4 "Skipped" and all 964 other files as 7 "Unchanged". Limit: version 9.4.2 changed no file of this app, so the 3 rows are "skipped and not different". The case "vendor changed the same record" was not exercised. |
| 2. Duplicate a shipped variant and diff | PASS | "Duplicate" made a new `sys_ux_screen` and a new `sys_ux_macroponent` in Global, with 5 new client scripts. Only ids, names, scope and the client script ids inside the JSON differ. No hook message showed. The copy got the same `order` (0) as the source. |
| 3. Presets and updates | PARTIAL | `composition` stores the preset as `preset.id` + `preset.controllerElementId` and stores only the overridden value. The upgrade part was not exercised: the updated app ships no preset and the preset's app (`sn_cmdb_ws`) was not updated. |
| 4. Blank page with an empty parent app | PASS (not reproduced) | `/now/uibm-t63p/home` (empty `sys_ux_page_registry.parent_app`): 51 loads, 51 rendered, 0 blank. Copy `/now/uibm-t63b/home` (`parent_app` = UXR Base Unified App): 51 loads, 51 rendered, 0 blank. |

## The Store update (test 1.c)

- Time recorded before the start: 2026-11-28 22:53:00 UTC (15:53 Denver). Request sent 22:53:07 UTC.
- Call: `POST /api/sn_cicd/app/batch/install`, body `{"name":"UIBM upgrade test sn_sow_itsm_admin","notes":"UIBM upgrade test: update Service Operations Workspace ITSM Admin Center 9.3.1 to 9.4.2 to test skipped customized records","packages":[{"id":"4d35fc0053b221104a61ddeeff7b1273","type":"application","load_demo_data":false,"requested_version":"9.4.2"}]}`.
- Answer: status 0 "Pending", progress id `e14f159e83b81710d6401665eeaad340`, batch plan `294f159e83b81710d6401665eeaad33f`.
- Progress at 22:53:55 UTC: status 2 "Successful", message "Successfully installed batch", 100 percent. About 48 seconds.
- Batch result: plan state "Installed"; one item: "Service Operations Workspace ITSM Admin Center", version 9.4.2, state "Installed". No dependency was pulled in. Only one `application` history row was made.
- `sys_store_app` after: `version` 9.4.2, `latest_version` 9.4.2, `assigned_version` 9.4.2, `update_date` 2026-11-28 22:53:45 UTC, `update_available` still `true`.
- UI Builder and the `sn_uibtk*` apps were not updated.

## Dispositions (exact)

`sys_upgrade_history` rows made by the update:

| sys_id | `history_type` | `to_version` | Counters (after the summary job ended at 22:55:14 UTC) |
|---|---|---|---|
| 935f999e83b81710d6401665eeaad343 | `batch_install` | "UIBM upgrade test sn_sow_itsm_admin" | all 0, `summary` 0; no log rows |
| 986f1d9e83b81710d6401665eeaad3e3 | `application` | `sn_sow_itsm_admin` | `summary` 967, `unchanged` 964, `skipped` 3, `skipped_and_not_different` 3, `skipped_and_different` 0, `changes_skipped` 0, `changes_applied` 0, `changes_processed` 0, `updated` 0, `added` 0, `deleted` 0, `copies_to_review` 0 |

`from_version` is "n/a" on both. `summary_complete_status` went `waiting` > `calculating` > `complete` in about 90 seconds.

`sys_upgrade_history_log` rows of the app row: 967.

| `disposition` | Label | Rows | `changed` | `change_type` | `resolution_status` |
|---|---|---|---|---|---|
| 4 | Skipped | 3 | false | `not_evaluated` | empty |
| 7 | Unchanged | 964 | false | `not_evaluated` | empty |
| 1, 2, 3, 9, 10 and all others | | 0 | | | |

The 3 skipped rows are exactly the 3 stock records that had a customer version. They were written first (22:53:35 UTC, `order` 0 to 2), with empty `type` and `target_name`. The summary job filled these fields and wrote the 964 "Unchanged" rows about 90 seconds later (22:55:11 UTC).

| Log sys_id | `file_name` | `type` | `target_name` | How it was customized |
|---|---|---|---|---|
| 906f1d9e83b81710d6401665eeaad3e6 | `sys_ux_macroponent_65336609ff713a10c3bbffffffffff4f` | UX Macroponent Definition | Assign SDM role | Heading added in UI Builder, Save |
| d46f1d9e83b81710d6401665eeaad3f8 | `sys_ux_screen_b9336609ff713a10c3bbffffffffff8c` | UX Screen | Assign SDM role default | Written by the same UI Builder Save (`event_mappings` "" became "[]") |
| 146f1d9e83b81710d6401665eeaad3e4 | `sys_ux_macroponent_586fbcad9310121004e40b2764891863` | UX Macroponent Definition | Learning Page default | `description` changed by Table API with `sysparm_transaction_scope` |

All three: `plugin` `sn_sow_itsm_admin`, `type_priority` 5, `replace_on_upgrade` false, `reason` empty, `payload` filled (15,566, 2,547 and 12,769 characters), `payload_diff` empty.
Rows for the source of the duplicate (macroponent 9fb647d7..., screen d7b6c7d7..., route 97b6c7d7..., collection 13b647d7...): 4 rows, all 7 "Unchanged". Rows for the duplicate: none. Rows for the preset or its controller: none (they belong to `sn_cmdb_ws`).
The filter `plugin=sn_sow_itsm_admin^disposition=4` gave the 3 rows (image `images/req-ch16-21.jpg`).

## Classic forms (exact texts)

Upgrade history form (`sys_upgrade_history.do`, title "System Upgrades"): fields From ("n/a"), To, Upgrade started, Upgrade finished. Form tabs "Upgrade History Details" (Changes skipped 0, Changes applied 0, Changes processed 0, Copies to review 0, Auto resolved 0) and "Review Skipped Records". Help text: "Changes skipped - The total number of records that were different from the previous upgrade and the upgrade component was not applied." Only button: Delete. Related lists: "Skipped Changes to Review" (empty), "Skipped Changes Reviewed", "Copies to Review", "Copies Reviewed", "Customizations Unchanged (3)", "Changes Applied", "Upgrade Details (967)", "Claim Outcomes to Review".
So the 3 rows are under "Customizations Unchanged", not under "Skipped Changes to Review".

Skipped log row form (`sys_upgrade_history_log.do`, title "Upgrade Details", image `images/req-ch16-20.jpg`):
- Buttons: Update, Resolve Conflicts, Revert to Base System, Delete.
- Fields: File name, Priority (Priority 1 to 5), Comment, Resolution (None, Not Reviewed, Reviewed, Reviewed and Merged, Reviewed and Retained, Reviewed and Reverted, Always Retain), Disposition ("Skipped"), Type, Target name, Update set, Plugin, Table.
- Blue text 1: "Use the following fields to track your progress in resolving skipped records: Priority is based on the elements contained in the record. ... Use Resolution Status to keep track of whether the skipped record was reviewed and ignored, retained in its customized form, or reverted to the base system version. You can add Comments ..."
- Blue text 2: "The Resolve Conflicts page displays a side-by-side comparison of the base system record and the corresponding customized record. Use the built-in diff editor to resolve conflicts in multi-line text fields."
- Related link: "Show Related Record". Related lists: "Upgrade History Tasks", "Previous Resolutions".
- "Resolve Conflicts" opens `merge_form_upgrade.do?sysparm_upgrade_history_log_id=<log sys_id>`, title "Resolve Conflicts[sys_ux_macroponent]Assign SDM role", columns "Base System" and "Customized", one row per field, a code editor for JSON fields. With the session in Global it showed "Not authorized to update this record" and "This record is in the Service Operations Workspace ITSM Admin Center application, but Global is the current application. To edit this record click here." Nothing was saved there.

## After the update (test 1.d)

- Edited page "Assign SDM role": still our version. `pre/` and `post/` rows are equal for all 10 macroponents, 14 screens, 14 routes, 14 collections and 111 client scripts of the scope. Not one row changed, not even `sys_updated_on`.
- Source of the duplicate: not changed (version 9.4.2 changed nothing). Duplicate: not changed.
- Preset: not changed (not in the update).
- UI Builder on the edited page after the update: the heading "UIBM upgrade test" is on the stage. The only banner is the usual "Different application scope. The page is in Service Operations Workspace ITSM Admin Center." with "Edit in original scope". No notice about the upgrade or about a skipped record. Page settings show Protection policy "None", Last modified "Nov 28, 2026 14:48:35".
- New `sys_update_version` rows: for each of the 3 skipped records the update wrote one row with `state` `history`, `source_table` `sys_store_app`, `sys_created_by` `system`, 22:53:35 UTC. The customer version stayed `current`. No such row for unchanged files was checked.
- "Revert to Base System" on ONE row (146f1d9e..., Learning Page default): no confirm dialog. Message: "Your update version entry has been successfully reverted to the selected version." The log row became Disposition "Reverted" (5), Resolution "Reviewed and Reverted" (`reviewed_reverted`). The button "Revert to Base System" was replaced by "Reapply Changes"; "Resolve Conflicts" was gone. The record is equal to the row saved in `before/` in every field (also `sys_mod_count` and `sys_updated_on`). A new `sys_update_version` row is `current` with `source_table` `sys_store_app` and `reverted_from` = the `history` row. It worked with the session in Global.
- Side effect of the revert: a second `sys_update_xml` row for the record (4581611a83f81710d6401665eeaad3a7) in the GLOBAL "Default" update set (0f069bb055b703102ca070799200e85d), `application` `sn_sow_itsm_admin`. The first customer row (ca1f1d5e...) is still in the app's own "Default" update set. Whether the next update sees this record as customized again was not tested.
- `sys_upgrade_history.skipped` still shows 3 after the revert.

## Monograph statements

| Place | Statement | What the test showed | Verdict |
|---|---|---|---|
| ch16 16.9.2 | "An upgrade skips a shipped page or component that the customer changed." | A Store update logged all 3 customized UX records as `disposition` 4 "Skipped" and left them as the customer saved them. A change by Table API counts the same as a change in UI Builder. | Confirmed |
| ch16 16.9.2 | "The upgrade flags the record. A developer must merge it by hand." | Only partly. When the vendor file did not change, the row is "Skipped" but `resolution_status` is empty, the history form puts it under "Customizations Unchanged", and "Changes skipped" is 0. Nothing has to be merged. The case with a vendor change (`skipped_and_different`, list "Skipped Changes to Review") was not exercised. | Refined |
| notes/instance/upgrade-read-2026-11-28.md, section 6 | "The flag is a row with `disposition` 4 or 10 and `resolution_status=not_reviewed`." | The 3 rows with `disposition` 4 have an empty `resolution_status`. | Contradicted for "skipped and not different" rows |
| ch16 16.9.2 | "If you configure it, you own it from that point." | One UI Builder Save of a page customized two stock records: the page macroponent and its `sys_ux_screen` (the editor rewrote `event_mappings`). Both were skipped. | Confirmed, with a new fact |
| ch16 16.9.3 | Steps "open Settings, choose 'Duplicate page variant'". | In 30.1.12: page menu > Settings > variant > Actions > "Duplicate". Dialog "Tell us about your variant" (Name, Audiences, Conditions), button "Create". | Refined (labels) |
| ch16 16.9.3 | "The duplicate belongs to the customer." | The copy is in Global (the session scope), with new sys_ids for screen, macroponent and 5 client scripts. The update log has no row for it. | Confirmed |
| ch16 16.9.3 | "When ServiceNow updates the original, the original gets the update. The duplicate does not." | Not exercised: the update changed no page. The source had 4 "Unchanged" log rows, the duplicate none. | Not settled |
| ch16 16.9.3 | Risk "Two variants can have the same order." | "Duplicate" gives the copy the same `order` as the source (0 and 0). We set the copy to 100 by hand. | Confirmed as the default behaviour |
| ch16 16.9.3 / upgrade-read 4.3 | The `sys_uib_hook` notice "Duplicated variants will not automatically receive upgrades..." | Not shown when a variant of the "Service Operations Workspace Admin Center" experience was duplicated. The one hook row is in scope `sn_sow_record` and is bound to one document (`context_table_document_id`). | Refined: the notice is not general |
| ch16 16.9.4 | "ServiceNow made controllers and presets for upgrade safety." | `composition` holds only `preset.id`, `preset.controllerElementId` and the overridden property. The other 4 preset values are not copied to the page. So they can only come from the preset row at run time. Not proven by an upgrade. | Supported, not proven |
| ch16 16.9.6 | "Our Fluent install wrote `sys_update_version` rows ... the platform treats an app install as an upgrade step." and upgrade-read "a store update wrote 0 `sys_update_version` rows" | A Store update writes `sys_update_version` rows (`state` `history`, `source_table` `sys_store_app`) for the skipped records. | Refined |
| ch16 16.9.6 | "A portal shell experience works with an empty `sys_ux_page_registry.parent_app`." | 51 of 51 hard reloads rendered. The 2-in-10 blank page of problem PRB1625935 did not occur. | Confirmed |
| ch03 3.4 | `parent_app`: "The outer frame that hosts the experience." | With `parent_app` = UXR Base Unified App the same page rendered 51 of 51 times, with no logo and no theme (as in UIBT-63). With an empty value it rendered with logo and theme. | Consistent |
| ch16 16.9.7 | "`sys_store_app.update_available` still shows `true`" and result text "Successfully installed batch". | Both seen again. | Confirmed |

## Records created or changed

Stock records changed (no "UIBM" prefix). Full rows before the change: `before/scope_sys_ux_macroponent.json`, `before/scope_sys_ux_screen.json`.

| Table | sys_id | Name | Change | State now | How to restore |
|---|---|---|---|---|---|
| `sys_ux_macroponent` | 65336609ff713a10c3bbffffffffff4f | Assign SDM role (scope `sn_sow_itsm_admin`) | Heading "UIBM upgrade test" added (`composition`, `layout`, `required_translations`; `bundles` "" to "[]", `root_component_config` "{ }" to "{}") | LEFT CUSTOMIZED | Open log row 906f1d9e83b81710d6401665eeaad3e6 and press "Revert to Base System"; or PATCH the fields from `before/` with `sysparm_transaction_scope=4d35fc0053b221104a61ddeeff7b1273` |
| `sys_ux_screen` | b9336609ff713a10c3bbffffffffff8c | Assign SDM role default | `event_mappings` "" to "[]" (by the UI Builder Save) | LEFT CUSTOMIZED | Log row d46f1d9e83b81710d6401665eeaad3f8, "Revert to Base System" |
| `sys_ux_macroponent` | 586fbcad9310121004e40b2764891863 | Learning Page default | `description` changed | RESTORED by "Revert to Base System" (equal to `before/`) | Done. Two `sys_update_xml` rows remain (ca1f1d5e83b81710d6401665eeaad363, 4581611a83f81710d6401665eeaad3a7) |
| `sys_store_app` / app | 4d35fc0053b221104a61ddeeff7b1273 | Service Operations Workspace ITSM Admin Center | Updated 9.3.1 to 9.4.2 | Stays on 9.4.2 | Rollback link of the batch exists (`/api/sn_cicd/app/batch/rollback/294f159e83b81710d6401665eeaad33f`); not used |

Records created:

| Table | sys_id | Name | Scope |
|---|---|---|---|
| `sys_update_set` | 473e5d1a83b81710d6401665eeaad34b | Default (made by UI Builder for the app scope) | `sn_sow_itsm_admin` |
| `sys_uib_screen_test_values` | 873edd1a83b81710d6401665eeaad319 | (made by the UI Builder Save) | `sn_sow_itsm_admin` |
| `sys_ux_screen` | 7b7e599a83b81710d6401665eeaad381 | UIBM dup of Landing Page Donut Config default (`order` 100, active) | global |
| `sys_ux_macroponent` | 177e199a83b81710d6401665eeaad3b7 | UIBM dup of Landing Page Donut Config default | global |
| `sys_ux_client_script` | 677e599a83b81710d6401665eeaad368, 6b7e599a83b81710d6401665eeaad363, 6f7e599a83b81710d6401665eeaad315, ab7e599a83b81710d6401665eeaad320, e77e599a83b81710d6401665eeaad31b | handleSaveButton, breadcrumbs/NODE__isHidden, handleAlertEvents, beforePageLoadV3, breadcrumbs/items (copies made by "Duplicate") | global |
| `sys_uib_screen_test_values` | b77e599a83b81710d6401665eeaad388, 5a0fd55e83b81710d6401665eeaad38d | (made by UI Builder for the duplicate) | global |
| `sys_ux_app_config` | f890e95683f81710d6401665eeaad3ce | UIBM T63b Portal App Config | global |
| `sys_ux_page_registry` | f8906d5683f81710d6401665eeaad3ba | UIBM T63b Portal Experience, path `uibm-t63b`, `parent_app` c4b650c2c702201072b211d4d8c260a4 | global |
| `sys_ux_screen_type` | 3c906d5683f81710d6401665eeaad3c2 | UIBM T63b Portal Home | global |
| `sys_ux_app_route` | 74906d5683f81710d6401665eeaad3e2 | UIBM T63b Portal Home | global |
| `sys_ux_screen` | 89906d5683f81710d6401665eeaad3ea | UIBM T63b Portal Home (macroponent 1298d3d7534548f0b6bba4043475e145, shared with T63) | global |
| `m2m_app_config_theme` | c990e95683f81710d6401665eeaad33c | link to "UIBM T63 Theme", order 0 | global |
| `sys_batch_install_plan` | 294f159e83b81710d6401665eeaad33f | UIBM upgrade test sn_sow_itsm_admin | |
| `sys_upgrade_history` | 935f999e..., 986f1d9e... | see above | |

Left customized on purpose: "Assign SDM role" (page and screen), so the two "Skipped" rows stay as live examples. The duplicate variant is active with `order` 100, so the stock variant (order 0) is still the one served. All test rows stay in place.
