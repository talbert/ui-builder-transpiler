# UIBW-18: `now-record-list-connected` in UI Builder 30.1.12

**Status: PASS.** Letters Q, R, B. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

| Question | Answer |
|---|---|
| Is it in the toolbox? | **No.** The three rows "List" (`66ee7d86…`, tag `now-record-list-connected`), "List - Related" and "List - Simple" exist in `sys_uib_toolbox_component` with `internal_component` = `true`. The editor's own cached component list (IndexedDB `UIB` > `COMPONENT_LIST_ALL_CACHED`, 486 entries, 241 internal) marks all three `internalComponent: true`. "Record list" (bundle `69785d8f…`) is `internalComponent: false`. The toolbox was not searched by eye in this batch; sweep S1-toolbox listed the visible entries. |
| Does a page with it still work? | Yes. A hand-made node (`records.json`: definition `66ee7d86e81f696c9f9be19d8424cc0d`, `table` incident, `query` `active=true`, `columns`, `limit` 5) on the page of "UIBM TW10" renders a list at runtime (`now-record-list-connected` > `now-record-list` > `now-grid`, 6 rows with the header). |
| Does the editor warn? | **No.** The editor opened the page with no repair prompt; the tree shows "List 1"; no text about "deprecated", "retire", "maintenance" or the Record List bundle was on the screen. The node was not selected, so the configuration panel of the node was not read. |

Side fact: the toolbox descriptions say "Consider using the Record List bundle in place of this component. All new features will be added to that bundle, and this component will be retired." (all three rows). A second `sys_ux_lib_component` row with the tag `now-record-list-connected` exists with `deprecated` = true (`d57daf10…`); the live one is `82541e85…`.

| Statement | What the test showed | Settled |
|---|---|---|
| ch07 7.4.9 "We did not test what the editor ..." | The editor accepts a page that holds the old List and shows no warning at page level. | partly (node panel not opened) |
