# UIBS-19: Performance settings and property editors — result

Status: PASS (uploaded image not done). Run 2026-11-28, about 17:31 to 17:35 and 18:10 Denver time. Page p1 of "UIBM T2 Clicks" (macroponent `0f6e1f439c0cc06d7d91df0f4a4602f6`, screen `dc75cd5b0bb4b74e644baaf66c61d763`) and the page "UIBM T17 Simple List".
Snapshots: `p1-01-image-button-resource.json`, `p1-02-cache-header-priority.json`, `p1-03-fullpage-threshold-lazyoff.json`, `screen-attrs-03.json`, `simplelist-02-limit-filter.json`.

## The dialog
Editor menu (the three lines top left) > **Manage performance settings** > dialog **Advanced performance settings** with three tabs. **Apply** keeps the dialog open ("Changes applied") and turns Save on.
- **Loading**: Progressive loading (default) or Full page loading; tick box Enable lazy loading (default on); with Full page loading a field "Page loader threshold duration" (default 5 seconds).
- **Priority**: list of components, tick box "Show content tree"; per component "Make high priority" (a badge "Prioritized" shows).
- **Cache and headers**: list of data resources; per resource "Activate data policy", Policy (Cache or Network), TTL (time-to-live), HTTP Header "+ Add header" (Name, Value).

## Catalogue

| Click | Table and field | Value written |
|---|---|---|
| Activate data policy, Policy = Cache, TTL = 60 | `sys_ux_macroponent.data[]`, key `cachePolicy` | `{"active":true,"policy":"CACHE_ONLY","ttl":60}` |
| Add header X-UIBM-T2 = one | `sys_ux_macroponent.data[]`, key `headers` | `{"X-UIBM-T2":{"type":"JSON_LITERAL","value":"one"}}` |
| Make high priority on Image 1 | `sys_ux_macroponent.composition[]`, node key `renderStrategy` | `"priority"` |
| Full page loading, threshold 7, lazy loading off | new row in `sys_ux_screen_attrs` (`screen` = the variant), field `advanced_performance_settings` | `{"lazyLoading":{"enabled":false},"fullPageLoader":{"enabled":true,"timeout":7}}` |
| (same Save) | `sys_ux_screen_attrs.required_translations` | the text `org.mozilla.javascript.NativeArray@5edfb346` (a defect of the builder's write) |
| Image > Choose a custom image > Browse images > `10off.png` | node `propertyValues.src` | `{"type":"JSON_LITERAL","value":"10off.png"}` (the `db_image` name, no path) |
| Button > Icon > Choose a custom image > `10on.png` | node `propertyValues.icon` | `{"type":"JSON_LITERAL","value":"10on.png"}` |
| List Controller > Edit fixed filter > Use existing filter > "My work" > Apply | `data[].inputValues.fixedFilter` | `{"type":"JSON_LITERAL","value":"active=true^assigned_to=javascript:gs.user_id()"}` (the saved filter is copied as an encoded query; no reference to the filter row) |

Notes:
- The policy "Network" was seen in the list and not saved, so its stored word was not read.
- The row in `sys_ux_screen_attrs` was the first row of that table on the instance. It is in the update set (`sys_update_xml` name `sys_ux_screen_attrs_<sys_id>`).
- Undo of the loading change and a new Save did not change the `sys_ux_screen_attrs` row (see UIBS-23).
- The image dialog has two tabs, "Browse images" and "Upload new image". The upload was not done (it needs a file dialog). A URL in "Image source" was not typed.

## Open points

| Tag | Statement in the monograph | What the builder wrote | Settled |
|---|---|---|---|
| U-0228 (ch05) | "We think that this setting writes `cachePolicy`. We did not test it." | It writes `cachePolicy` `{active, policy, ttl}` on the `data[]` entry. `ttl` holds the number typed in the field. | yes |
| U-0249 (ch05, table row 23) | "Set a cache policy on a data resource. `cachePolicy` on the `data[]` entry. [PDI] [UNSURE]" | Confirmed by a builder write. | yes |
| U-0740 (ch16) | "The notes do not show which fields store the first two settings." | Loading mode, loader threshold and lazy loading: `sys_ux_screen_attrs.advanced_performance_settings`. High priority: node key `renderStrategy` = `priority`. | yes |
| U-0741 (ch16) | "Three stored items are probably linked to them. None of the links is confirmed." | Confirmed links: `sys_ux_screen_attrs.advanced_performance_settings`, node `renderStrategy`, `data[].cachePolicy`; new: `data[].headers`. | yes |
| U-0764 (ch16, question 10) | "Which fields store Progressive loading, the page loader threshold and Make high priority? Not found." | As in U-0740. Progressive loading is the state with no row (or `fullPageLoader.enabled` false: not written in this test). | yes |
| U-0834 (ch17a, F-PAGE-027) | "Performance settings: Not yet observed" | Observed, table above. | yes |
| U-0896 (ch17b, F-EDT-125) | "Saved filter: Not yet observed" | The filter editor has "Use existing filter" (list "Saved Filters") and "Save Filter". Picking one copies its conditions into the editor; the stored value is the encoded query. "Save Filter" was not clicked. | partly |
| U-0897 (ch17b, F-EDT-126) | "`propertyValues.icon` holds the icon name … Where an uploaded icon is stored is not yet observed" | A custom image picked for an icon is stored as the image name in `propertyValues.icon` (`"10on.png"`). The upload itself was not done. | partly |
| U-0898 (ch17b, F-EDT-127) | "The property holds the image name or the URL. The exact key was not sampled" | Key `src` of the Image node; value = the `db_image` name. Default of a new Image: `/now-image-placeholder.jpg`. | yes (name); URL and upload not done |
| U-0949 (ch17b, F-EDT-276) | "`cachePolicy` of the entry. One value on the instance: `{"active": true, "policy": "CACHE_ONLY", "ttl": 300000}`. The editor steps are not yet observed" | Editor steps observed; the editor wrote `ttl` 60 for the typed 60, so the editor does not convert the unit. | yes |
