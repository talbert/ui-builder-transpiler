# UIBT-131: deletes and data rows in an update set

**Status: PASS** (letters I, Q). R, B, S, F do not apply. An export or a publish of the scoped app was not made.
dev435256, 2026-11-28 about 17:16 to 17:21 Denver, batch Q-backlog4, user `admin`. Generator `gen_t131.py`, ids `ids.json`, files in `out/`.

## What was written
1. Table API (`victims.json`): three `sys_ux_screen_type` rows "UIBM T131 Victim A", "B", "C" (C is the control); one `sys_ux_metrics_app` row "UIBM T131 linked by API" (a UX data table of section 16.2.2); one `sys_metadata_link` row in scope `x_906694_tt10` (`sysparm_transaction_scope`) with `tablename` = `sys_ux_metrics_app`, `documentkey` = that row, `directory` = `update`, no `payload`.
2. `out/uibm-t131-del.xml` (Global, 2 rows): a `sys_update_xml` row with `action` = `DELETE` for victim A (payload element `<sys_ux_screen_type action="DELETE">`); a `sys_metadata_delete` row that names victim B (`sys_metadata` = B's sys_id, `sys_db_object` = `sys_ux_screen_type`, `sys_update_name` = `sys_ux_screen_type_<B>`), carried as an ordinary `INSERT_OR_UPDATE` update named `sys_metadata_delete_<sys_id>`.
3. `out/uibm-t131-link.xml` (scope `x_906694_tt10`, 1 row): a `sys_metadata_link` row whose `payload` is the full `record_update` document of a `sys_ux_metrics_app` row "UIBM T131 linked by commit" that did not exist.

## Results
| Part | Preview | Commit | After the commit |
|---|---|---|---|
| `DELETE` row for victim A | 1 error "Found a local update that is newer than this one" (the victim was made by Table API after the file's time stamp); preview row `collision_delete`. Solved with "Accept remote update" on the problem record (`status` = `ignored`). | committed (`a49912499f578b653731358580d24ed1`, local set `23e2311a83fc1710d6401665eeaad30d`) | **Victim A is gone.** The local update set holds the `DELETE` row. |
| `sys_metadata_delete` row for victim B | proposed action "insert" | committed, no error in `sys_update_set_log` | The `sys_metadata_delete` row exists (`e719623eaa4940f46db2c5f0b7770573`). **Victim B still exists.** An imported tombstone row deletes nothing. |
| control victim C | - | - | exists |
| `sys_metadata_link` by commit | 0 problems | committed (`373c7d97f594b400c79d3bc5f15c44e2`, local set `9c23b51a83fc1710d6401665eeaad3ce`, application "TT10 Scoped Test") | The link row exists in scope `x_906694_tt10`, and **the wrapped data row was created**: `sys_ux_metrics_app` `80e0dabad8d8d68f51db1e6e87e33b98` "UIBM T131 linked by commit", with the `sys_created_on` of the payload. |
| `sys_metadata_link` by Table API | - | - | The row is stored in the scope, `sys_name` = the display value of the data row, and the update set "Default" of "TT10 Scoped Test" records it (type "Metadata Snapshot"). But `payload` stays EMPTY: the platform does not build the snapshot on a plain insert. Such a row would carry no data to another instance. |

## Open points
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch16 16.5.2 (U-0706) | "So this table could ship rows of the 12 data tables in 16.2.2 with an app. We did not test it with a UX data table." | Works for `sys_ux_metrics_app`: a commit of a `sys_metadata_link` row with a payload creates the data row. The link row is an application file of the scope and is captured in the app's update set. The payload must be written; a Table API insert leaves it empty. | yes (update set path; app publish or export not run) |
| ch16 16.7.2, 16.20 (U-0712) | "We did not test whether an import of a `sys_metadata_delete` row by update set deletes the target record." | It does not. Only a `sys_update_xml` row with `action` = `DELETE` deletes. | yes |
| ch16 16.20 rule 27 (U-0759) | "Wrap a data row in a `sys_metadata_link` row when it must travel with the app. Treat this as not tested for UX data tables." | Tested, as above. | yes |
| ch16 16.21 question 27 (U-0776) | "Does an update set import of a `sys_metadata_delete` row delete the target record? What does `sys_scope_delete` hold? Not tested." | First half: no. `sys_scope_delete` was left empty in the file and stayed empty; its meaning is still open. | partly |
| ch16 16.21 question 31 (U-0780) | "Can `sys_metadata_link` ship rows of the 12 UX data tables in 16.2.2? Not tested." | Yes for `sys_ux_metrics_app` by update set commit. | yes |

New: a `DELETE` row for a record that was changed locally after the file's time stamp gives the preview error "Found a local update that is newer than this one"; a generator that deletes rows meets the same history rule as for updates (UIBT-113).

## Records
Left on the instance: `sys_ux_screen_type` "UIBM T131 Victim B" `15ccab984a756e9c7a129a5cc9df4458` and "Victim C" `67407b11def1a81e9c409277956be84a`; `sys_metadata_delete` `e719623eaa4940f46db2c5f0b7770573`; `sys_ux_metrics_app` `18cd240ffd57010ee630420286f6e214` and `80e0dabad8d8d68f51db1e6e87e33b98`; `sys_metadata_link` `7162bd9683fc1710d6401665eeaad3d6` and `ec8769db044f98554798874f2dcfa8bf` (scope `x_906694_tt10`). Deleted by the test: "UIBM T131 Victim A" `5698d6bbfb88aff2b8b24b8be088c2c1`.
