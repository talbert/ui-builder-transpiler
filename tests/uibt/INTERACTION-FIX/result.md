# INTERACTION-FIX (task Y1): update of four store apps to fix the UI interaction builder

- Date: 2026-11-28, 19:23 to 19:35 Denver. Instance: dev435256 (personal developer instance). User: `admin`.
- Status: **PARTIAL**. The update worked. The builder is **still empty**. The real cause is now known. The one step that should fix it (a repair of one app) was **not done**: the tool permission check refused the click.
- Tags: [TEST] = seen in this test. [PDI] = true for this personal developer instance.
- Files: `before.json` (app rows before), `batch.json` (request, progress, results, rollback id, upgrade logs, checks after), `test-interaction-before.json` (the row of the test interaction, unchanged).

## 1. Before (19:23 Denver)

| `sys_store_app.scope` | `sys_store_app.sys_id` | `version` | `latest_version` |
|---|---|---|---|
| `sn_interaction_bui` | `eb113973939c692eb06611f436b38225` | 30.0.3 | 30.0.6 |
| `sn_diagram_builder` | `1cf7ad026abf3abab12e761ddaa6e9df` | 30.1.0 | 31.0.1 |
| `sn_ui_interaction` | `40563045b2cbb0675bb573d678229c4f` | 30.0.5 | 30.0.7 |
| `sn_ui_int_modals` | `479bc684133680ce21b5f4c2a1b806fc` | 30.0.5 | 30.0.7 |

- `sn_diagram_builder_instance`: 9 rows. The row `9e5cf921436352109d3da2e285b8f22c` does not exist. [TEST]
- `sys_store_app.dependencies` of `sn_diagram_builder`: `com.servicenow_now_diagram:sys,com.sn_pd_picker:sys`. The other three apps have an empty `dependencies` field. [PDI]
- `sys_store_app.install_date` (UTC): `sn_ui_int_modals` 2026-10-05 23:13:36, `sn_diagram_builder` 2026-10-05 23:15:04. So the modals app was installed about 90 seconds **before** Diagram Builder. [PDI]

## 2. The update (19:23:55 to 19:25:07 Denver)

- One call: `POST /api/sn_cicd/app/batch/install` with the four apps and their `latest_version`. No other app was in the call. [TEST]
- Progress id `d47f861a83345710d6401665eeaad34c`. Status 2 "Successful", "Successfully installed batch", seen at 19:24:52. The whole batch took about one minute. [TEST]
- Results id and **rollback id: `1c7f861a83345710d6401665eeaad34b`** (`sys_batch_install_plan`, name "UIBM interaction builder fix"). No rollback was made.
- The installer pulled in no other app. The batch has four items. [TEST]
- No cache flush and no repair was run.

After:

| `sys_store_app.scope` | `version` after | `latest_version` | `assigned_version` |
|---|---|---|---|
| `sn_interaction_bui` | 30.0.6 | 30.0.6 | 30.0.6 |
| `sn_diagram_builder` | 31.0.1 | 31.0.1 | 31.0.1 |
| `sn_ui_interaction` | 30.0.7 | 30.0.7 | 30.0.7 |
| `sn_ui_int_modals` | 30.0.7 | 30.0.7 | 30.0.7 |

## 3. What the update changed

Rows of `sys_upgrade_history_log` by `sys_upgrade_history_log.disposition`, for the five `sys_upgrade_history` rows that the batch made (read with fetch in the browser; now-sdk gets 403 on `sys_upgrade_history_log` and on `sys_store_app`): [TEST]

| `sys_upgrade_history.to_version` | `sys_upgrade_history.sys_id` | Log rows | Inserted | Updated | Unchanged | Skipped |
|---|---|---|---|---|---|---|
| `sn_ui_interaction` | `c68f425a83345710d6401665eeaad379` | 35 | 5 | 30 | 0 | 0 |
| `sn_ui_int_modals` | `b58f425a83345710d6401665eeaad347` | 208 | 4 | 43 | 161 | 0 |
| `sn_interaction_bui` | `5a8fc25a83345710d6401665eeaad383` | 91 | 0 | 7 | 84 | 0 |
| `sn_diagram_builder` (first row) | `5c9fc65a83345710d6401665eeaad344` | 333 | 0 | 333 | 0 | 0 |
| `sn_diagram_builder` (second row) | `4cbfce9a83345710d6401665eeaad3cc` | 587 | 0 | 0 | 587 | 0 |

- No row has a "Skipped", "Skipped Error", "Reverted" or "Skipped Manual Merge" disposition. Our tests changed nothing in these apps, and the installer agrees. [TEST]
- `sn_interaction_bui`: the 7 updated files are 2 `sys_ux_lib_asset` rows (one is `91416dfb…`, the builder code), 4 `sys_ux_lib_component` rows and 1 `sys_ux_macroponent` row.
- `sn_ui_interaction`: the 5 inserted files are 3 `db_image` rows and 2 `sys_ux_lib_asset` rows.
- `sn_ui_int_modals`: the 4 inserted files are `db_image` rows.
- Diagram Builder has two history rows for one update. The second one lists 587 files, all "Unchanged". Why there are two rows is not known. [UNSURE]

## 4. The builder after the update (19:27 Denver): still empty

- `sn_diagram_builder_instance`: still 9 rows. The row `9e5cf921436352109d3da2e285b8f22c` is still missing (now-sdk: 0 rows; Table API as `admin`: 404; `sys_metadata`: 0 rows; `sys_update_version`: 0 rows). No new rows in any scope. [TEST]
- Page `/now/builder/ui/interaction/e0ab198683789310d6401665eeaad326` ("UIBM created in builder"), own tab, 20 seconds wait: 1 `sn-interaction-builder`, 1 `sn-db-go-diagram`, 0 `canvas` elements inside its shadow DOM, no `go-diagram-container`. Provider: `canvasReady` = `false`, `instanceId` = `""`, `builderConfig` = `{}`, `customShapes` = 8. The same values as in the diagnosis. [TEST]
- "Assign to me" was not opened again. The missing row is the same for every interaction.

## 5. New finding: the missing rows are files of `sn_ui_int_modals`, and the installer does not load them

- The upgrade log of `sn_ui_int_modals` lists 36 Diagram Builder files. This settles the open question of the diagnosis ("which app ships the row"): it is `sn_ui_int_modals` ("@devsnc/sn-ui-interaction-modals"), not `sn_interaction_bui` and not `sn_diagram_builder`. [TEST]

| Table of the file | Files |
|---|---|
| `sn_diagram_builder_instance` (`9e5cf921436352109d3da2e285b8f22c`) | 1 |
| `sn_diagram_builder_configuration` (`74013d61432352109d3da2e285b8f22f`) | 1 |
| `sn_diagram_builder_diagram_template` | 1 |
| `sn_diagram_builder_diagram_action` | 11 |
| `sn_diagram_builder_node_type` | 11 |
| `sn_diagram_builder_shape_template` | 11 |

- All 36 files have the disposition "Unchanged". None of the 36 records exists in `sys_metadata`. [TEST]
- So the installer compares the file of the new package with the file of the old package. They are equal, so it does nothing. It does not check that the record is in the database. A normal store update can never bring these rows. [TEST]
- Likely reason why the rows were never loaded: on the instance image, `sn_ui_int_modals` was installed at 23:13:36 and `sn_diagram_builder` at 23:15:04 (UTC, 2026-10-05). The Diagram Builder tables did not exist yet when the modals app loaded its files, and `sys_store_app.dependencies` of `sn_ui_int_modals` is empty, so nothing forced the right order. [UNSURE: the order is a fact, the reason is a deduction.]

## 6. Repair: offered by the product, not done

- The form of `sys_store_app` has the related link "Repair Application" (`sys_ui_action` `444ee0f8…`, table `sys_store_app`). Its condition needs only the role `admin` or `sn_appclient.app_client_user` and an active app. No elevated role. [PDI]
- It opens the dialog "Repair Application" (`GlideModal` `sn_appclient_install_or_update_app`) with the text "Are you sure you want to repair this application?" and the buttons "Cancel" and "Repair". [TEST]
- I opened this dialog on the app `sn_ui_int_modals`, because section 5 shows that this app holds the missing files. The task named `sn_interaction_bui` and `sn_diagram_builder`; a repair of those two cannot bring the rows, because the files are not in their packages.
- The click on "Repair" was refused by the permission check of the tool. I pressed "Cancel". **No repair ran.** I did not try another way.
- The same form also has the related link "Rollback Batch".

## 7. Step 4 (document the builder): NOT RUN

The builder does not draw. No screenshots were made. `images/req-ch08-07.jpg` and `images/req-ch10-07.jpg` were not replaced. `images/REQ-MANIFEST.md`: a RE-CHECK note was added to the two rows. The test interaction "UIBM created in builder" was not edited (`sys_ui_interaction.sys_mod_count` = 0, `steps` and `step_definitions` empty).

## 8. Next step (needs the owner)

1. Open `https://dev435256.service-now.com/sys_store_app.do?sys_id=479bc684133680ce21b5f4c2a1b806fc`, related link "Repair Application", button "Repair". Then check `sn_diagram_builder_instance` `9e5cf921436352109d3da2e285b8f22c` and open the builder. This is the step with the best chance. [UNSURE whether a repair loads "Unchanged" files; a repair is made to reload every file of the package.]
2. If the rows are still missing after the repair: the installer cannot load them on this instance. Then the builder cannot work here, and a new instance is the test.

## 9. Monograph statements this changes

- ch08, sections 8.8.x (UI interaction builder): the builder is still not seen on this instance. New facts: the canvas data (1 instance, 1 configuration, 1 diagram template, 11 diagram actions, 11 node types, 11 shape templates of Diagram Builder) is shipped by the app `sn_ui_int_modals`. On dev435256 these 36 records are missing, and the builder shows an empty canvas with no error. [PDI]
- ch10, sections 10.5.x: no change to the text about steps. The JSON that the builder writes on Save is still not known. [UNSURE stays]
- ch16, section 16.9 (store updates), one more data point: a batch update of four store apps with `POST /api/sn_cicd/app/batch/install` took about one minute, pulled in no dependencies, skipped nothing, and did **not** repair missing records. The installer marks a file "Unchanged" when the package file did not change, even when the record is not in the database. An app update is not a repair. [TEST]
- Correction to the diagnosis note `interaction-builder-diagnosis-2026-11-28.md`, "Proposed fix" step 2: the app to repair is `sn_ui_int_modals`, not `sn_interaction_bui` or `sn_diagram_builder`.

## 10. Every record changed

- `sys_store_app`: the four rows above (version fields), by the installer.
- Application files of the four apps: 5 + 4 inserted, 30 + 43 + 7 + 333 updated (see section 3), by the installer.
- New rows made by the installer: 1 `sys_batch_install_plan` (`1c7f861a83345710d6401665eeaad34b`), 4 batch item rows, 1 progress row (`d47f861a83345710d6401665eeaad34c`), 5 `sys_upgrade_history` rows with their log rows.
- Nothing else. No record with or without the "UIBM" prefix was changed by hand.

## 11. Tabs

Two own tabs were opened and both are closed. No other tab was used.
