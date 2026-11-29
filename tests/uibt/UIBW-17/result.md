# UIBW-17: `sys_cb_metadata`

**Status: PASS.** Letter Q, plus one builder create. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

- The table exists: `sys_cb_metadata`, label "Component Builder Metadata", scope `sn_cmpnt_builder`, extends `sys_metadata`, created on this instance 2026-10-05 23:14:02. Own columns: `macroponent` (reference `sys_ux_macroponent`), `component` (reference `sys_uib_toolbox_component`), `preview_image` (image), `usage_guidelines` (translated text).
- It has 25 rows. The newest was created 2025-09-02. All are shipped rows of store scopes.
- A component made today with UI Builder > Create > Component ("UIBM TW08 Component", `sys_ux_macroponent` `b41a35d283705710d6401665eeaad314`, test UIBW-08) got **no** `sys_cb_metadata` row (0 rows with that macroponent, 0 rows created since 2026-11-28). It got a `sys_uib_toolbox_component` row. The editor URL holds the `sys_ux_macroponent` sys_id.
- The new row has `category` = `component` and an empty `root_component`.

| Statement | What the test showed | Settled |
|---|---|---|
| ch08 8.7.3 / web note: the `sys_cb_metadata` wrapper "went away" by early 2026; the URL now holds the macroponent sys_id | Confirmed: the table is still there with old rows, but a new builder component gets none. | yes |
| "a macroponent with a root component is a code component; one without is a UI Builder component" | Fits the one new row (empty `root_component`). Not checked against all rows. | partly |
