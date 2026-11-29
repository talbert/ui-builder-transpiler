# UIBW-13: record page for a custom table with a non-Task parent and no form action layout

**Status: PARTIAL.** Letters Q, R. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

**No table was created.** A suitable table exists: `u_cmdb_qb_result_b00b22494898682e88f2afc87b19e98790d548d6` ("Insight - Cloud Storage Volume-Query Results", custom `u_` table, parent `cmdb_qb_result_base`, not Task, 0 rows, no `sys_ux_form_action_layout` row). So `u_uibm_t_w13` was not needed and there is no schema change.

Workspace: "UIBM T50 Workspace" (`/now/uibm-t50/record/<table>/-1`), action configuration `1d4f13050f3940ada5895777b3a45d64` ("UIBM T58 Action Config").

| State | Action bar of the new-record form |
|---|---|
| no `sys_ux_form_action_layout` row for the table | **Save** shows (`now-record-common-uiactionbar`, 83 px wide, one button) |
| after the insert of "UIBM TW13 Layout" `cea9f55283705710d6401665eeaad3c5` (`records.json`) | **Save** shows; nothing else |

What the platform did on the insert of the layout row: stored `use_layout_items_only` = `true` (sent `false`) and `specificity` = `30`; inserted 5 `sys_ux_m2m_action_layout_item` rows by itself: Save (order -100), Update (100), Compose Email (100, overflow), Copy URL (1000, overflow), Delete (1000, overflow) (`link-rows.json`). This fits test UIBT-56.

Limits: the table has no row, so only the new-record form was seen (Update and Delete cannot show there). The reported fault (all UI actions gone after an upgrade to Xanadu) was not seen: without a layout row the form still has Save on this release.

| Statement | What the test showed | Settled |
|---|---|---|
| ch16 16.9.11 / ch18 rule 81 "Write an own form action layout for a custom table ... The cause is not proven" | On this instance a custom non-Task table with no layout row keeps its Save action in a workspace. A layout row makes the platform link the UI actions by itself and changes nothing visible on a new record. | partly (new-record form only; no upgrade in between) |

Left on the instance: `sys_ux_form_action_layout` `cea9f55283705710d6401665eeaad3c5` and its 5 link rows (platform-made).
