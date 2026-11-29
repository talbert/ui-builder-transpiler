# UIBT-202: upgrade forms: "Reapply Changes", a saved merge, a duplicate with add-on event mappings

**Status: PARTLY.** "Reapply Changes" PASS (run twice), "Save Merge" PASS (with no field change; a real field merge is not possible on the form for the two long fields), duplicate with `sys_ux_addon_event_mapping` rows PASS. Not run: "Reviewed and Retained" set on the form, the plain value "Reviewed", the import of a file that holds a shipped sys_id (see "Not done").
Letters: Q (reads of every row after each step). R, B, S, I, F not run (this test works on the upgrade forms, not on a page).
Instance dev435256, UI Builder 30.1.12, user `admin`, no impersonation. Batch X2-backlog6.

Two helpers ran this test:

- Helper 1, 2026-11-28 about 19:47 to 19:53 Denver time (02:47 to 02:53 UTC on 11-29). It stopped on a rate limit before it wrote a result. Its steps are rebuilt below from its evidence files and from the instance.
- Helper 2, 2026-11-28 about 20:40 to 21:00 Denver time (03:40 to 04:00 UTC on 11-29). It read the instance, checked the merge form in the app scope, ran the duplicate and wrote this file.

The instance stores UTC. Denver time is UTC minus 7 hours. Both are given below.

## Evidence files (this folder)

| Folder / file | What it holds | Written by |
|---|---|---|
| `before/log-rows-key-fields.json` | key fields of the 4 log rows before helper 1's steps. The file says it was read at 19:52 Denver, but its file time is 19:49 Denver and it shows the state before the reapply (02:49:58 UTC), so it was read before that step. | helper 1 |
| `before/macroponent-65336609.json`, `before/screen-b9336609.json`, `before/client-scripts.json`, `before/update-xml.json`, `before/update-version.json` | full rows before helper 1's steps | helper 1 |
| `after-reapply/` | client script 81488f8d (empty result = the row does not exist), its `sys_update_xml` and `sys_update_version` rows after "Reapply Changes" | helper 1 |
| `screen-after-revert/`, `screen-after-reapply/` | screen b9336609 and its update rows after "Revert to Base System" and after "Reapply Changes" | helper 1 |
| `after-merge/` | macroponent 65336609 and its update rows after "Save Merge"; `metadata-in-scope-window.json` = what was written in the scope `sn_sow_itsm_admin` while the session application was switched | helper 1 |
| `before/log-95b5ed56-before-merge2.json`, `before/client-script-4e970909-before-merge2.json` | full rows (log payloads as length + SHA-256) before helper 2 opened the merge form in the app scope | helper 2 |
| `before/dup-source-addon-mappings.json`, `before/dup-source-screen.json` | the 3 mapping rows and the screen of the source variant before the duplicate | helper 2 |
| `after-duplicate/` | every record the duplicate made, the source and copy mappings side by side, the screens, the macroponents, the `sys_update_xml` rows | helper 2 |

`sys_upgrade_history_log` gives HTTP 403 to `now-sdk`, so log rows were read with `fetch('/api/now/table/sys_upgrade_history_log/<id>')` in the admin browser session. `sys_audit` has no row for these log rows or records after 02:00 UTC.

## 1. "Reapply Changes" (helper 1)

### 1a. On the script that the vendor deleted (log row a9b52196833c1710d6401665eeaad38d)

State before: upgrade test 2 had pressed "Revert to Base System" on this row (2026-11-28 23:28:39 UTC). That deleted `sys_ux_client_script` 81488f8db7810310a349ca5dde11a930 "SGW Process Dynamic IRE Property" (`sn_cmdb_ws`), because version 9.7.1 deletes the file. Log row: `disposition` 5 "Reverted", `resolution_status` `reviewed_reverted`, `sys_mod_count` 5.

Step: "Reapply Changes" on the log row form, 2026-11-28 19:49:58 Denver (02:49:58 UTC on 11-29). The session application was Global.

| Read | Result |
|---|---|
| The record | **Did not come back.** `sys_ux_client_script` 81488f8d... still does not exist (`after-reapply/client-script-81488f8d.json` is `[]`; read again by helper 2). |
| `sys_update_xml` | One NEW row 7675de5283f45710d6401665eeaad32b, `action` **DELETE**, update set "Default [Global]" 0f069bb055b703102ca070799200e85d, `application` = `sn_cmdb_ws` (c8ab76825371201032b7ddeeff7b1280). Its payload is the vendor DELETE file (1,818 characters), the same as the revert row 0267ad12837c1710d6401665eeaad310. The customer row ced3659e83f81710d6401665eeaad3f2 (our "// UIBM upgrade test 2" version, in the app's "Default" set f5d3659e...) did not change. |
| `sys_update_version` | No new row. The newest row is still 8267ed12837c1710d6401665eeaad398 (`current`, DELETE, `source_table` `sys_store_app`, from the revert at 23:28:40). |
| Log row | `disposition` **4 "Skipped"** (was 5 "Reverted"). `resolution_status` stays `reviewed_reverted`. `sys_mod_count` 5 to 7, `sys_updated_on` 02:50:09 UTC. The `sys_update_xml` row of the log row itself (c5e62d5e833c1710d6401665eeaad307) did not change. The field `comments` now holds "UIBM upgrade test 2: customization kept; vendor action was DELETE". We do not know which step wrote that text (no audit). |

### 1b. On a screen that the vendor did not change (log row d46f1d9e83b81710d6401665eeaad3f8)

Record: `sys_ux_screen` b9336609ff713a10c3bbffffffffff8c "Assign SDM role default" (`sn_sow_itsm_admin`). Upgrade test 1 had left it customized: `event_mappings` "" became "[]" (UI Builder Save), `sys_mod_count` 3.

| Step (time UTC on 11-29 / Denver on 11-28) | Record | `sys_update_xml` | `sys_update_version` |
|---|---|---|---|
| "Revert to Base System", 02:50:58 / 19:50:58 | Back to the vendor file: `event_mappings` "", `sys_mod_count` 2, `sys_updated_on` 2025-12-16 12:08:10 (the vendor's values) | NEW row 69b59e9283f45710d6401665eeaad384 in "Default [Global]", `application` = `sn_sow_itsm_admin`, payload = vendor file (`<event_mappings/>`) | NEW row 29b59e9283f45710d6401665eeaad39c, `current`, `source_table` `sys_store_app`, `reverted_from` 946f1d9e83b81710d6401665eeaad3f7 (the `history` row of the update) |
| "Reapply Changes", 02:51:24 / 19:51:24 | **No change.** Still the vendor version (`event_mappings` "", `sys_mod_count` 2). Our "[]" did not come back. | NEW row f7c552d283f45710d6401665eeaad331 in "Default [Global]", same payload as the revert row (vendor file, `<event_mappings/>`, `sys_mod_count` 2) | No new row |

Log row now: `disposition` 4, `resolution_status` `reviewed_reverted`, `sys_mod_count` 5 (was 1), `sys_updated_on` 02:51:24 UTC. The value of `disposition` between the two steps was not read; by the pattern of 1a it was 5 after the revert.

### What "Reapply Changes" does (both cases)

- It does NOT bring the customer version back. It writes the vendor file of the update again: one more `sys_update_xml` row in the CURRENT update set of the session (here "Default [Global]"), with the payload of the vendor version (a DELETE for a deleted file).
- It writes no `sys_update_version` row.
- It sets the log row back to `disposition` 4 "Skipped" and leaves `resolution_status` = `reviewed_reverted`.
- So on this instance the button name means "apply the upgrade changes again", not "apply the customer changes again". The customer version stays only in its old `sys_update_xml` row (and in `sys_update_version`, state `previous`).

## 2. "Save Merge"

### 2a. On the page "Assign SDM role" (log row 906f1d9e83b81710d6401665eeaad3e6, helper 1)

Record: `sys_ux_macroponent` 65336609ff713a10c3bbffffffffff4f "Assign SDM role" (`sn_sow_itsm_admin`, customized by upgrade test 1, `changed` false = the vendor did not change it). Helper 1 switched the session application to `sn_sow_itsm_admin` (`after-merge/metadata-in-scope-window.json`: the only row written in that scope in the window is this macroponent), opened `merge_form_upgrade.do?sysparm_upgrade_history_log_id=906f1d9e...` and pressed "Save Merge". Times of the switch were not recorded. The session application is `global` again (checked by helper 2).

| Read | Result |
|---|---|
| The record | Written again with NO field change: only `sys_mod_count` 80 to 81 and `sys_updated_on` 02:52:53 UTC (19:52:53 Denver) differ from `before/` (`composition`, `layout`, `required_translations` and the rest are equal). It is still our customized version. |
| `sys_update_xml` | No new row. The existing customer row c33edd1a83b81710d6401665eeaad30b (update set 473e5d1a83b81710d6401665eeaad34b of upgrade test 1, `application` `sn_sow_itsm_admin`) was updated in place: `sys_mod_count` 0 to 1, `sys_updated_on` 02:52:53. No `sys_update_xml` row was made for the LOG row (the "Save Merge" of upgrade test 2 on row 95b5ed56 did make one). |
| `sys_update_version` | No new row (`after-merge/update-version.json` and a read by helper 2). |
| Log row | `resolution_status` `reviewed_merged`, `disposition` stays 4, `sys_mod_count` 2 to 4, `sys_updated_on` 02:53:38 UTC (45 seconds after the record write). |

Whether helper 1 edited a value in the code editor of the form is not known. If it did, the value was equal to the old one.

### 2b. A real field merge on the client script (log row 95b5ed56833c1710d6401665eeaad383, helper 2)

Upgrade test 2 had pressed "Save Merge" here with no field change (23:25:48 UTC on 11-28) and then merged by hand with the Table API. So a merge was saved before. The open question was whether the form can move a value.

- Row state before (`before/log-95b5ed56-before-merge2.json`): `disposition` 4, `resolution_status` `reviewed_merged`, `sys_mod_count` 3. Record 4e9709094395b11017b739603ab8f285: `sys_mod_count` 345; `script` = the vendor script of 9.7.1 with the first line "// UIBM upgrade test 2 (merged by hand)"; `required_translations` has the same length as the vendor value (813 characters) but is not equal as text.
- Session application set to CMDB Workspace with `PUT /api/now/ui/concoursepicker/application` `{"app_id":"c8ab76825371201032b7ddeeff7b1280"}` at 03:52:48 UTC (20:52:48 Denver), set back with `{"app_id":"global"}` at 03:52:57 UTC (20:52:57 Denver), 9 seconds. GET after it: `current` = `global`. No `sys_metadata` row of the scope `sn_cmdb_ws` was written in that time.
- In the scope the form showed the buttons "Revert to Base System" and "Save Merge" and the red "High Risk file" warning. Two rows are marked as different: "Required translations" and "Script". On both rows **both text areas are read-only**, and the middle cell has only the hidden text "Nothing to move" (no arrow). The other rows (Controller Preset, Macroponent, Name, Preset, API version and more) are editable but equal.
- So a field merge with the form is not possible for these fields. "Save Merge" was NOT pressed again (it would repeat the no-change save of upgrade test 2). Nothing was written.

## 3. Duplicate of a variant with `sys_ux_addon_event_mapping` rows (helper 2)

Choice: 365 `sys_ux_addon_event_mapping` rows on the instance have `parent_macroponent` (95 macroponents). Many of those macroponents are shared by several screens (for example "Simple List" 8515f3e8... by 15 screens). We took a page with its own macroponent, 3 mappings, Global scope and an experience that opens in UI Builder:

- Experience "Conversational Interfaces Settings" (`sys_ux_page_registry` 403f3aa05374301033cdddeeff7b121e, path `conversation/v1settings`, app scope shown as "CI Landing Experience").
- Page "Branding Settings", variant "Branding Settings default": `sys_ux_screen` 2a7db007c3e230104b8e88c7c840dd33 (`order` 0, active), `sys_ux_macroponent` ae7db8c3c3e230104b8e88c7c840dd50 (Global, `sys_policy` empty, 19 client scripts).
- Mappings (all Global, `sys_package` f53d53bc55ff03102ca070799200e809): 1b7df007c3e230104b8e88c7c840dd2a "Branding Settings default Record Form Set Value", 2c36db73534330106d43ddeeff7b1209 "Branding Settings Record Reference Info Click", 94c713f3534330106d43ddeeff7b1222 "Branding Settings Related List New".

Steps (UI Builder, session application Global): experience page list > row "Branding Settings" > row menu "View settings" (clicked by element after reading its text) > variant "Branding Settings default" > Actions "Duplicate" > dialog "Tell us about your variant" (name changed to "UIBM T202 dup of Branding Settings default", no audience, no condition) > "Create", 03:54:35 UTC (20:54:35 Denver). The dialog showed "Creating UIBM T202 dup of Branding Settings default..." and then the settings of the new variant. No notice about upgrades showed.

Records made, 03:54:36 to 03:54:40 UTC, all in scope Global (`after-duplicate/created-metadata.json`): **26 rows**.

| Table | Rows | sys_id / note |
|---|---|---|
| `sys_ux_macroponent` | 1 | a9442a1283785710d6401665eeaad3a2 "UIBM T202 dup of Branding Settings default", `sys_policy` empty |
| `sys_ux_screen` | 1 | 66446a1283785710d6401665eeaad3c9, same name, `order` 0 (like the source), same `screen_type` and `app_config` |
| `sys_ux_client_script` | 19 | copies of the 19 scripts of the source (vendor names) |
| `sys_ux_event` | 1 | 0a446a1283785710d6401665eeaad3ad "Link to destination Relay (Branding Settings default)", `event_name` `NAV_ITEM_SELECTED_RELAY_a9442a12...` (the new macroponent id) |
| **`sys_ux_addon_event_mapping`** | **3** | 4e446a1283785710d6401665eeaad3b1, ca446a1283785710d6401665eeaad3b8, 86446a1283785710d6401665eeaad3bd |
| `sys_uib_screen_test_values` | 1 | 26446a1283785710d6401665eeaad3eb |

`sys_update_xml`: 26 rows, one per record, all in "Default [Global]" (0f069bb055b703102ca070799200e85d), `application` global.

Copy against source, row by row (`after-duplicate/addon-mappings-source-and-copy.json`):

| Field | Source | Copy |
|---|---|---|
| `parent_macroponent` | ae7db8c3... (source page) | **a9442a12... (the copy)** |
| `name`, `source_element_id`, `source_da`, `target_event`, `active`, `controller`, `source_component`, `description` | | **equal** (the copy points to the same declarative actions and the same target `sys_ux_event` rows) |
| `target_payload_mapping` | JSON | the same JSON object, written again with other key order and spacing (parsed: equal) |
| `sys_scope` | global | global |
| `sys_package` | f53d53bc55ff03102ca070799200e809 | **global** |
| `sys_mod_count` | 0, 1, 0 | 0 |

The 3 source mapping rows did NOT change (`sys_updated_on` 2021 dates and `sys_mod_count` as before). None of them points to the copy. The source macroponent and screen did not change.

After the reads the copy screen was set `active` = false with `PATCH /api/now/table/sys_ux_screen/66446a1283785710d6401665eeaad3c9` at 03:55:00 UTC (20:55:00 Denver), so it is never served (it had `order` 0, like the stock variant).

## Open points settled

| Item | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| V-0664 (`monograph/ch16-lifecycle.md`, 16.9.10 What the official sources say) | "'Reapply Changes' and the plain value 'Reviewed' are not tested." The table of the same section says: "'Reapply Changes' brings the customer version back." | "Reapply Changes" was pressed twice. It did NOT bring the customer version back: a deleted record stayed deleted, a reverted screen stayed on the vendor version. It wrote one more `sys_update_xml` row with the VENDOR payload in the current update set, no `sys_update_version` row, and set `disposition` back to 4 with `resolution_status` `reviewed_reverted`. "Reviewed" not tested. | partly (Reapply yes, "Reviewed" no) |
| V-0676 (ch16, 16.9.13 Open tests, "What does each resolution write?") | "'Reapply Changes' is not tested." | See the line above and section 1. | yes |
| V-0689 (ch16, 16.9.15 The second upgrade test) | "After a revert the buttons are Update, 'Reapply Changes' and Delete. We did not press 'Reapply Changes'." | Pressed on the same log row (a9b52196...): the record did not come back. | yes |
| ch16 16.21 Open questions, question 40 (not in the backlog list) | "Does 'Reapply Changes' bring back a record that 'Revert to Base System' deleted?" | No. It writes a second DELETE row. | yes (the second half, "does the next update see a reverted record as customized again", is still open) |
| V-0684 (ch16, 16.9.14 What a real upgrade test showed) | "We saved nothing on this page. So a merge is not tested." | "Save Merge" on the page "Assign SDM role" (log row 906f1d9e...), session in the app scope: the record was written again with no field change (`sys_mod_count` +1), the customer `sys_update_xml` row was updated in place, no `sys_update_version` row, no `sys_update_xml` row for the log row, log row `reviewed_merged` with `disposition` 4. | yes (for a save with no field change) |
| V-0677 (ch16, 16.9.13, "Can a long text field be merged on the 'Resolve Conflicts' form?") | "PARTLY: `script` and `required_translations` of a `sys_ux_client_script` row were read-only there." The first test saw a code editor for a JSON field of a macroponent. | The two fields are read-only on both sides ALSO with the session in the app scope, and there is no move control. For a `sys_ux_client_script` row the answer is no. For the macroponent row, helper 1 saved with no changed field, so a merge in the code editor is still not shown. | partly |
| V-0678 (ch16, 16.9.13, "Which records does 'Duplicate' make on UI Builder 30.1.12? Are `sys_ux_addon_event_mapping` rows among them, and in which scope?") | Page 1 and page 2 of UIBW-04 and UPGRADE-TEST2; no mapping row named | Page 3 (a page with 3 mapping rows): 26 rows, among them **3 `sys_ux_addon_event_mapping` copies** that point to the new macroponent, plus 1 macroponent, 1 screen, 19 client scripts, 1 `sys_ux_event`, 1 `sys_uib_screen_test_values`. All in Global. The source is Global too, so "scope of the source or of the new page" is not decided by this case; but `sys_package` of the copies is `global`, not the package of the source mappings. | yes for "are they among them"; partly for the scope |
| V-0657 (ch16, 16.9.3 Variants) | "The result files name no `sys_ux_addon_event_mapping` row. They do not say if the ..." | The step copies the mapping rows of the source page, with `parent_macroponent` = the copy. The source rows stay and do not point to the copy. | yes |
| V-0672 (ch16, 16.9.11 What the community reports, point on the two sources) | "The two sources do not agree" (employee: client scripts only; practitioner: also mapping rows) | The practitioner is right for UI Builder 30.1.12: the step copies the mapping rows (and the client scripts, an event, a test values row). | yes |
| V-0690 (ch16, 16.9.15) | "The Table API write of 'Reviewed and Retained' made no `sys_update_xml` row. The form may make one ..." | Not tested. | no |
| V-0651 (ch16, 16.9.1) | UI Builder landing page loads slowly after an upgrade | Not tested (no load time was measured). | no |
| V-1053 (`monograph/ch18-transpiler.md`, 18.14 Notes for the prompt) | a Store update gave customized records `disposition` 4 | Not tested again here. New related fact: "Reapply Changes" sets `disposition` back to 4 on a reverted row. | no |

## Deviations for the monograph

| Where | Chapter text | What was seen |
|---|---|---|
| ch16 16.9.10, table of resolutions | "'Reapply Changes' brings the customer version back." | On this instance (Australia family, UI Builder 30.1.12) it applies the vendor file again. The customer version did not come back in two cases. |
| ch16 16.9.15 / 16.9.10 | "Save Merge" writes only the log row and one `sys_update_xml` row for the log row (upgrade test 2, client script) | On a macroponent row (helper 1) "Save Merge" also wrote the record again (no field change, `sys_mod_count` +1) and updated the customer `sys_update_xml` row, and made NO `sys_update_xml` row for the log row. The two saves did not behave the same. |
| ch16 16.9.3 / 16.9.11 | duplicate copies: client scripts only, or also mapping rows | Also mapping rows, with the new `parent_macroponent`; `sys_package` becomes `global`. |

## Not done
- "Reviewed and Retained" set on the log row form (to see if the form writes a `sys_update_xml` row), and the plain value "Reviewed": not run (time, and every log row of the test now has a resolution).
- "Import one file that holds a shipped sys_id": not run in this batch (not in the brief for helper 2).
- The run time of the duplicate page was not opened (the copy is inactive).

## Records created or changed, and how to restore them

Stock records (no "UIBM" prefix):

| Table | sys_id | Name | State now | How to restore |
|---|---|---|---|---|
| `sys_upgrade_history_log` | a9b52196833c1710d6401665eeaad38d | SGW Process Dynamic IRE Property | `disposition` 4, `reviewed_reverted` (helper 1, Reapply) | Nothing needed. The record stays deleted, which is the 9.7.1 state. |
| `sys_ux_client_script` | 81488f8db7810310a349ca5dde11a930 | SGW Process Dynamic IRE Property (`sn_cmdb_ws`) | does not exist (vendor state) | Nothing needed |
| `sys_upgrade_history_log` | d46f1d9e83b81710d6401665eeaad3f8 | Assign SDM role default (screen) | `disposition` 4, `reviewed_reverted` (helper 1) | Nothing needed |
| `sys_ux_screen` | b9336609ff713a10c3bbffffffffff8c | Assign SDM role default (`sn_sow_itsm_admin`) | REVERTED to the vendor version by helper 1 (upgrade test 1 had left it customized) | Nothing needed |
| `sys_upgrade_history_log` | 906f1d9e83b81710d6401665eeaad3e6 | Assign SDM role (page) | `reviewed_merged`, `disposition` 4 (helper 1) | Nothing needed |
| `sys_ux_macroponent` | 65336609ff713a10c3bbffffffffff4f | Assign SDM role (`sn_sow_itsm_admin`) | still CUSTOMIZED (heading "UIBM upgrade test"), `sys_mod_count` 81 | Log row 906f1d9e..., "Revert to Base System" (session in the app scope or Global) |
| `sys_ux_client_script` | 4e9709094395b11017b739603ab8f285 | Get policy details success (`sn_cmdb_ws`) | not changed by this test (merged by hand in upgrade test 2) | As in `notes/instance/upgrade-test2-2026-11-28.md` |
| `sys_update_xml` | 7675de5283f45710d6401665eeaad32b, 69b59e9283f45710d6401665eeaad384, f7c552d283f45710d6401665eeaad331 | rows of the revert and the two reapplies, in "Default [Global]" | stay | Leave them; they hold vendor payloads. Remove from the set only if that set is ever exported. |
| `sys_update_version` | 29b59e9283f45710d6401665eeaad39c | revert of screen b9336609 | `current` | Leave |
| `sys_update_xml` | c33edd1a83b81710d6401665eeaad30b | customer row of macroponent 65336609 | updated in place by "Save Merge" | Leave |
| session | | application of `admin` | switched by helper 1 to `sn_sow_itsm_admin` (time not recorded) and by helper 2 to `sn_cmdb_ws` (03:52:48 to 03:52:57 UTC); now `global` | Done |

Records created by helper 2 (all Global, all in "Default [Global]"):

| Table | sys_id | Note |
|---|---|---|
| `sys_ux_screen` | 66446a1283785710d6401665eeaad3c9 | "UIBM T202 dup of Branding Settings default", set `active` false |
| `sys_ux_macroponent` | a9442a1283785710d6401665eeaad3a2 | same name |
| `sys_ux_addon_event_mapping` | 4e446a1283785710d6401665eeaad3b1, ca446a1283785710d6401665eeaad3b8, 86446a1283785710d6401665eeaad3bd | vendor names |
| `sys_ux_client_script` (19), `sys_ux_event` (1), `sys_uib_screen_test_values` (1) | see `after-duplicate/created-metadata.json` | vendor names |

To remove the duplicate: in UI Builder, variant "UIBM T202 dup of Branding Settings default" > Actions > Delete, then delete any of the 26 rows in `after-duplicate/created-metadata.json` that are left. The brief says to leave test records in place, so nothing was deleted.
