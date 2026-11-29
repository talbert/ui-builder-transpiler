# UIBT-64 Sidebar tab on a record page

Status: **PASS** (Q, R ran; I not run), only after a change of the parent page

Files: step 1 in `../UIBT-52/write-52-53-54-62-64.js`, step 2 in `write-step2.js`, `records-readback.json`.

## Step 1 (as the plan says): no tab
Route `uibm-t64` with `parent_macroponent` = the Workspace() record page (`40489ba3bf854b7f80a5e72f910476ed`), `parent_macroponent_composition_element_id` = `contextual_sidebar`, `icon` = `star-outline`, `order` = 50; screen with `parent_macroponent` = the same page; page "UIBM T64 Sidebar" with one heading.
Result: no tab. Cause: the Workspace() "Record Default" page has no element `contextual_sidebar`. Its viewports are `modalContainerViewport`, `record_page_tabs` and `viewport_gph`; its sidebar is the component `stackable_side_by_side_panel` with fixed items (attachment, form templates, agent assist).

## Step 2: works
- Copied the Global page "Record" `6007171953b8301033cdddeeff7b12af` (it has the viewport `contextual_sidebar`) to a new `sys_ux_macroponent` `3763b9c263364543abcb9948b91c2599`.
- Added a second variant of the record screen collection: `sys_ux_screen` "UIBM T64 Record problem", `screen_condition` = `table=problem`, `order` = 0.
- PATCHed the T64 route and screen: `parent_macroponent` = the copy.

Runtime `/now/uibm-t50/record/problem/-1`: the copied record page renders (breadcrumb, "Create New Problem", form). The sidebar shows one tab with a star icon, and its panel shows "UIBM T64 sidebar tab". Incident records still get the Workspace() page (the conditional variant wins only for `table=problem`; both variants have order 0).

UI Builder: the experience lists "UIBM T50 Record Default (2)" with both variants; the condition shows as "View". The sidebar route is not listed as a page (nested route). The copied variant opens in the editor with the dialog "Your parameters have been synced", a red "Update layout" button and 1 error + 11 warnings (old layout model of the platform page). Not saved.

## Instance changes
- The macroponent copy was sent with `name` = "UIBM T64 Record With Sidebar". After the insert of its screen the row is named "UIBM T64 Record problem" (`sys_mod_count` 1): the screen rename rule of 18.8 renamed the page to the screen name.

## Deviations from the chapter
- 18.13.8 row UIBT-64 and 18.6.5: a sidebar route with `contextual_sidebar` does nothing on the record page that `Workspace()` makes. It needs a record page that has that viewport (the platform "Record" pages of the standard record template have it).
- Route field `icon` gives the tab icon; `order` its place. The screen needs `parent_macroponent` = the page with the viewport.

## sys_ids
sidebar page `6af0f73310f1450aa5c4a7c20a0035cf`; screen type `8c8a12251a9947948354b18b7c2fef2f`; route `f6dd26c1c37640a2864614438206f53c`; screen `a2155d709a9942cfbf2bd331d1bb0376`; copied record page `3763b9c263364543abcb9948b91c2599`; problem variant screen `8376c388f0ac45ae9a687a0553706541`.
