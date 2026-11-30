# Z2-G-P26: "my records" condition in a list menu list (patterns P34, example 3)

**Status: PARTIAL.** R ran as admin only (no second user: impersonation is forbidden, and a second login was not done). Letters Q, R. B not applicable (no page). Workspace "UIBM T50 Workspace" (path `uibm-t50`), new rows only.

## What was written (2 new `sys_ux_list` rows, Table API)
Both are copies of "UIBM T51 All (no audience row)" (`b31c303ab26f43b2b069c67e4908e28a`: same `configuration` a01f87938efb4f6885c90476add47521, `category` 17e2840486fd4d8b924859a0a4900e38 "UIBM T51 Incidents", `table` incident, `columns`, and all the `hide_*` flags) with a new `title`, `order` and `condition`:

| sys_id | title | order | condition |
|---|---|---|---|
| `1b9aa9a1a5f7274310373412ba4ce562` | UIBM Z2 G-P26 Mine (dynamic Me) | 30 | `short_descriptionSTARTSWITHUIBM Z2^assigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe^EQ` |
| `2c2a5e1c5986877c6882502081f6f740` | UIBM Z2 G-P26 Mine (javascript gs.getUserID) | 31 | `short_descriptionSTARTSWITHUIBM Z2^assigned_to=javascript:gs.getUserID()^EQ` |

The dynamic filter `90d1921e5f510100a9ad2572f2b477fe` ("Me") is the one the stock page "Next Experience Landing Page" uses in its Single score filters (`assigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe`). Rows read back unchanged: `records-readback.json`. No audience row (as the copied T51 list).

Test data: INC0010102 (a "UIBM Z2" test incident) was assigned to admin; INC0010104 ("UIBM Z2 G-P08 created by Input form") stays unassigned.

## R (as admin)
`/now/uibm-t50/list` > Lists > "UIBM T51 Incidents": both new lists show. Each shows exactly 1 row, INC0010102 (of the 2 "UIBM Z2" incidents only the one assigned to admin). The header reads "UIBM T51 Incidents - UIBM Z2 G-P26 Mine (dynamic Me)" and "... (javascript gs.getUse...".

## Not run
The check with a second user (the condition must resolve to that user, not to admin). It needs a login as a test user; not done in this batch.

## Deviations from PATTERNS.md (P34, example 3)
- The list menu form of "only my records" is `[T]` for admin: both `assigned_toDYNAMIC<Me>` and `assigned_to=javascript:gs.getUserID()` work in `sys_ux_list.condition`. Prefer the dynamic filter (no script in a condition). The per-user check is still open.

## Records changed
- `incident` INC0010102 (`618c72de83f85710d6401665eeaad370`, "UIBM Z2" test record): `assigned_to` = admin.
