# B1-11 Responsive (sweep S3-layout, 2026-11-28, UI Builder 30.1.12, dev435256)

Status: DONE (all steps; 4 extra steps).
Both pages were created in UI Builder: experience page > "+" > "Create a new page" > "Create from scratch instead" > name and path > "Looks good" > variant name > the question "Would you like to build your page across breakpoints like desktop, tablet and mobile?".
- b11r "UIBM S10 b11r Responsive", choice "Build responsive" (the default). `sys_ux_macroponent` 167c45da83741710d6401665eeaad340, `sys_ux_screen` d27c45da83741710d6401665eeaad363, `sys_ux_app_route` de7c45da83741710d6401665eeaad315.
- b11n "UIBM S10 b11n Not responsive", choice "Build without responsive". `sys_ux_macroponent` b08d411283b41710d6401665eeaad303, `sys_ux_screen` 748d411283b41710d6401665eeaad30b, `sys_ux_app_route` b08d011283b41710d6401665eeaad3fe.

## What the create dialog writes (question 14 of section 18.12)

| Field | Build responsive | Build without responsive |
|---|---|---|
| `form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` | `{}` |
| `layout.version` | `"3.1.0"` | `"3.0.0"` |
| `layout.queries` | one entry: `{"queryId":"custom_ff_1","layout":{"items":[],"styles":{"flex-direction":"column","height":"auto","min-width":null},"type":"flex"}}` | no `queries` key |
| `layout.default` | flex column, `templateId` 5832fd4d53c31010e6bcddeeff7b12db | the same |
| `composition`, `data`, `state_properties`, `internal_event_mappings`, `bundles` | empty string until the first Save | the same |
| Editor | breakpoint menu above the stage | no breakpoint menu; the stage shows 1366px |
| A component style (Width 300) | node key `styles` = `{"default":{...},"queries":[...]}` | `layout.default.items[]` entry: `{"element_id":"heading_1","styles":{"width":"300px"}}`; node `styles` stays `null` |

Both: `sys_ux_screen.macroponent_config` has 7 keys (`bare`, `headerLevel`, `headingOnlyVisibleToScreenReaders`, `interceptNotifications`, `label`, `propagateNotifications`, `scrollable`), `sys_ux_screen.parent_macroponent` and `sys_ux_app_route.parent_macroponent` = the app shell c276387cc331101080d6d3658940ddd2, one `sys_uib_screen_test_values` row with `screen` set and empty `macroponent_config`.

## Steps on the responsive page

| Step | Editor action | What the Save wrote | File |
|---|---|---|---|
| 1 | Add Heading | node with 9 keys (`definition`, `elementId`, `elementLabel`, `eventMappings`, `isHidden`, `preset`, `propertyValues`, `slot`, `styles`); `styles` null; `layout.default.items` = `[{"element_id":"heading_1"}]` (no `styles` key) | 01-b11r-heading-added.json |
| 2 | Breakpoint menu > "+ Add" > 900 px > Add | `form_factors` gets `"custom_ff_2":{"max-width":900,"reference":"macroponent"}`. `layout.queries` does NOT get an entry. Menu: Default (Primary) 1281px and up, Medium (1280px), Custom (900px), Custom (640px), Small (500px). | 02-b11r-breakpoint-900-added.json |
| 3 | At Custom (900px): Level 1 > 3 | `propertyValues.level` = `{"type":"CLIENT_RESPONSIVE_QUERY","value":{"default":{"type":"JSON_LITERAL","value":"1"},"queries":[{"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":"3"}}]}}`. No `sys_ux_client_script` row. | 03-b11r-property-at-900.json |
| 4 | At 900: Styles > Width 300 | node `styles` = `{"default":{},"queries":[{"queryId":"custom_ff_2","value":{"width":"300px"}}]}` | 04-b11r-style-at-900.json |
| 5 | At 900: Component visibility > Hide component | `isHidden` = `{"type":"CLIENT_RESPONSIVE_QUERY","value":{"default":{"type":"JSON_LITERAL","value":null},"queries":[{"queryId":"custom_ff_2","value":{"type":"JSON_LITERAL","value":true}}]}}` | 05-b11r-hide-at-900.json |
| 6 | At Medium (1280px): Hide bottom margin. At Small (500px): Disable text wrap. | `hasNoMargin` query with `"queryId":"now_medium"`; `wontWrap` query with `"queryId":"now_small"`. `form_factors` has no key for these two ids. | 06-b11r-medium-and-small.json |
| 7 | At Small: Body > Styles > Padding top M | `layout.queries` gets `{"queryId":"now_small","layout":{"items":[],"styles":{"padding-top":"var(--now-scalable-space--md)"},"type":"flex"}}` | 07-b11r-body-padding-at-small.json |
| 8 | At Default: Heading > Height 80 | node `styles.default` = `{"height":"80px"}` | 08-b11r-default-height.json |

## Facts
- `now_medium` = "Medium (1280px), 1280px and below". `now_small` = "Small (500px), 500px and below". They are built in and are not keys of `form_factors`.
- Custom breakpoints get `custom_ff_<n>`; the number is the next free one, not the order of width (900 px got `custom_ff_2`).
- A per-breakpoint property is NOT a script. No `sys_ux_client_script` row was written, so the name pattern `<elementId>/<queryId>/<property>` did not appear.
- Cascade: at Medium the 900 values do not apply. At Small the panel shows the 900 values with a "900px" tag, and the 1280 value with a "1280px" tag.
- Adding a Tabs component to a responsive page shows the toast "New breakpoint added" and writes `custom_ff_2` with `max-width` 320 to `form_factors`; `hideLabel` and `position` of Tabs become `CLIENT_RESPONSIVE_QUERY` with queries for `custom_ff_1` and `custom_ff_2` (seen in B1-15).
- On the Table API copy pages (b10, b14, b15) nothing differs from a page the dialog made: the "Gen C" pattern equals "Build responsive".

Not tested: runtime at each width; delete of a breakpoint; `layout.queries` item styles per breakpoint.
