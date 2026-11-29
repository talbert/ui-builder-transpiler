# UIBT-153: `Dashboard()`

Status: **PASS** (the feature works; two component names of the guide do not). Letters: build, install, Q, R, transform round trip. Not run: I, B, S.
Date 2026-11-28, batch O-fluent2, project `tests/uibt/fluent-app2` (scope `x_906694_uibm_tg`). Installs 2 (15:27), 3 (15:32) and 4 (15:33) Denver time.
Source: `fluent-app2/src/fluent/t153.now.ts` (final form). As first installed: `UIBT-153/src-0-installed/fluent/t153.now.ts`.

## What was written
`Dashboard({ $id: Now.ID['fe5f320ca706a5493665d0f8ca67379f'], name: 'UIBM T153 Dashboard', tabs: [1 tab, 4 widgets], visibilities: [{ experience: t132Workspace }],
permissions: [{ role: 'canvas_user', canRead: true }] })`. Rows built: 1 `par_dashboard`, 1 `par_dashboard_tab`, 1 `par_dashboard_canvas`, 4 (later 5)
`par_dashboard_widget`, 1 `par_dashboard_visibility`, 1 `par_dashboard_permission`.

## `par_dashboard_widget.component` (a reference to `sys_ux_macroponent`, 32 characters)
| Widget | `component` in the source | Built XML | Instance | Runtime |
|---|---|---|---|---|
| list-simple | `'list-simple'` | `list-simple` | `list-simple` | "Unknown error occurred" |
| indicator-scorecard by name | `'indicator-scorecard'` | `9d31ba4d773ce32ef350d4A555b673f6e` (33 characters) | `9d31ba4d773ce32ef350d4A555b673f6` (cut to 32) | "Unknown error occurred" |
| indicator-scorecard by sys_id | `'9d31ba4d773ce32ef350d4555b673f6e'` | same | same | scorecard, "Number of open incidents", 134, trend line |
| single-score | `'single-score'` | `d24d53f60350de7a652caf3188a46ed2` | same | 135 |
| list-simple by sys_id (install 4) | `'2b1c080881e05dc63b917044290b233f'` | same | same | list of 10 incidents, title from `listTitle` |
Console for the two broken widgets: `Error loading up dashboard element. Payload: Object` (twice).
The real macroponent on dev435256 is "Indicator scorecard" `9d31ba4d773ce32ef350d4555b673f6e`. The SDK map value has one more character, an upper-case `A`
after `d4`. So the map entry is a defect. "List - Simple" is `2b1c080881e05dc63b917044290b233f` (category `component`); the name is not in the map.
`now-sdk transform` writes the cut value back into the source: `component: '9d31ba4d773ce32ef350d4A555b673f6'`.

## Runtime
`/x/906694/uibm-t132/home` shows "UIBM T153 Dashboard" as the home page of the workspace, through the one `par_dashboard_visibility` row.
Before install 2 the same URL showed "You don't have any dashboards yet".

## `component_props` and the round trip
1. Right after the install each `component_props` equals `JSON.stringify(componentProps)` of the source: 8, 9, 9 and 4 keys. The install adds no default key
   to the row ("install fills in the rest" is not true at row level; the widgets with good components still render).
2. `transform` 1 (no change on the instance; `transform-1.log`, `transform-1.diff`): `componentProps` keep all their keys. Changes: the shared constant `SCORECARD_PROPS`
   is replaced by two inline copies; the cut component id (above); `canShare`, `canWrite`, `owner: false` added to the permission. A build of that source gives the same
   `par_*` XML as before, except the cut component id (`dist-0` against `dist-1`).
3. Then one Table API PATCH (app scope; body in `records.json`) put a 10-key object into the single-score row, to mimic a row saved by the dashboard editor:
   it added `componentId`, `configVersion`, `dataPassThrough`, `sharedContext`, an empty object, `showHeader: true`, four keys on the data source
   (`allowRealTime`, `isDatabaseView`, `preferredVisualizations`, `dataCategories`) and `metrics[0].numberFormat: { customFormat: false }`.
4. `transform` 2 (`transform-2.log`): the `Dashboard()` call did not change at all. All added keys were dropped, also `showHeader: true` (a default value).
5. Build and install 3: `component_props` on the instance is the 4-key object again. The 10-key object is gone. `sys_mod_count` stayed 1 and `sys_updated_on`
   stayed at the PATCH time. The widget still shows 135.
So the row is NOT the same after a round trip when the instance row holds keys that `transform` removes. The removed keys are lost at the next install.
For this single-score widget the loss did not change what the user sees. A pivot table (`numberFormat`) was not tested.
The real dashboard editor was not used: its edit mode says "This dashboard is in the UIBM T132 Fluent 2 application, but Global is the current application.
To edit this dashboard, click here", and a scope switch was not allowed in this session.

## Side findings
- Both `transform` runs also changed other files so that the project no longer built (see UIBT-132 parts 4 and 5). `t132.now.ts` was put back by hand before each build.
- `transform` reformats files it has no reason to touch (`src/client/app.ts`).

## Open points
| Id | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| U-0562 | ch13 13.4.14: "No test built a `Dashboard()` call." | Built and installed; the workspace home shows it with one visibility row. | yes |
| U-0566 | ch13 13.7.3: "The value for `indicator-scorecard` has 33 characters and one upper-case `A` … It looks like a defect." | It is a defect. The instance cuts the value to 32 characters, no such macroponent exists, the widget shows "Unknown error occurred". The right id is `9d31ba4d773ce32ef350d4555b673f6e`. | yes |
| U-0567 | ch13 13.7.3: "the two names would go into `par_dashboard_widget.component` as written. We do not know if they work." | `list-simple` goes in as written and does not work. The sys_id `2b1c080881e05dc63b917044290b233f` works. `filter` was not tested. | yes for `list-simple`; `filter` open |
| U-0568 | ch13 13.7.3: "We did not test if the row is the same after a round trip." | Same for rows that Fluent wrote. Not the same for a row with editor keys: `transform` drops them and the next install overwrites the row. No default key is filled in at install. | yes (with a Table API change in place of an editor Save) |

## sys_ids
Dashboard `fe5f320ca706a5493665d0f8ca67379f`, tab `327d512e163e4047812bb6a94b0e4642`, canvas `9ce5719737d1402fa2aba21206878b2d`,
visibility `846871c307d144168e83b0fe77dd3eda`, permission `14e0ecc0d63640f5993aadd7f56350ec`, widgets `cec6b6ddab7b41f182f1f2a6f15de296` (list-simple),
`9f41de564c5647a8950cdd337982cce0` (scorecard by name), `58d8f6a74dc24a23bbf6fe789cec2e34` (scorecard by sys_id), `2578e877f085437b83108e434755358c` (single-score);
the fifth widget id is in `keys.ts` (`uibm_t153_widget_list_simple_sysid`).
