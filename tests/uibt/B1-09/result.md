# B1-09 Utility panel and Dock: result

Status: **PASS**. Run 2026-11-28, about 14:39 to 14:40 Denver time, dev435256, UI Builder 30.1.12.

Page: route `b109`, page `sys_ux_macroponent` `4dca6999572767cce70268bd42c3202a`, screen `e6d9ac230e90df7838b26d9f5bdef912`. The page started empty. The content tree showed the roots Overlays, Utility panel, Dock and Body.
Reads: `mp-01-utility.json` (after the Utility panel save), `mp-02-utility-dock.json` (after the Dock save), `screen-02.json`.

## Steps
1. Hover "Utility panel", click +. The editor made a Container "Utility panel container" at once. Then "Add content" > Heading > Add. Save.
2. Hover "Dock", click +. The editor made a Container "Dock container". Then "Add content" > Button > Add. Save.

## Which field and which key
Field: `sys_ux_macroponent.composition`. Each root is an ordinary Container node (`definition.id` `d356d14b6e293a3020a244b63d278d8f`) at the top level of `composition`. The key that makes it a utility panel or a dock is **`hoistedContent`** on that node:

| Root | `elementId` | `hoistedContent` | `overrides.layout.default.styles` |
|---|---|---|---|
| Utility panel | `utility_panel_container` | `{"id":"utilityPanel","position":"left","type":"INJECTION_POINT_SOURCE"}` | `display` flex, `flex-direction` column, `height` 100% |
| Dock | `dock_container` | `{"id":"zoneThreeHoistTarget","position":"windowManager","type":"INJECTION_POINT_SOURCE"}` | `display` flex, `flex-direction` row, `align-items` center, `padding-right` 10px, `width` 100% |

- The component sits in `overrides.composition` of the container and in `overrides.layout.default.items` (`{"element_id":"heading_1"}`), as in any container.
- The two containers are NOT in the page `layout.default.items` (it stays `[]`). `slot` is null, `preset` is null, `styles` is null.
- The node has 11 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `hoistedContent`, `isHidden`, `overrides`, `preset`, `propertyValues`, `slot`, `styles`.
- After the second save `dock_container` is the first node in `composition` and `utility_panel_container` the second.
- `sys_ux_screen.macroponent_config` got the key `__hasUtilityPanel` = `{"type":"JSON_LITERAL","value":true}` (next to the 7 keys every first Save writes). No key for the dock was written there.
- The new Heading got a `TRANSLATION_LITERAL` with a `code`: `global.uxf.<sys_ux_app_config sys_id>.<page sys_id>.heading_1.label`.

## Not tested
- The runtime view (check R). In the editor preview the utility panel shows at the left of the body and the dock in a bar under the body.
- Which app shells offer the two roots. This experience is a copy of "UIBM Gen C".
