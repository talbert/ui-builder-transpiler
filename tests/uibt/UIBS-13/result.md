# UIBS-13 Styles and layout panels: result

Status: **PARTIAL** (1 of 8 steps). Breakpoint styles are in S3-layout (B1-11). Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Clicks and typing in UI Builder; rows read with `now-sdk query -a pdi`. No runtime check (check R).

Step: page "UIBM T1C p09 Select" (responsive, layout 3.1.0), node `heading_2` with the flat map `"styles":{"color":"red","font-size":"20px"}` (Table API). Select it > Styles tab > Flex item **Grow**, Sizing **Width** 200 > Save.
Result: `heading_2.styles` = `{"default":{"flex":"1 0 auto","width":"200px"}}`. The flat keys `color` and `font-size` are gone. `layout.default.items[].styles` stayed `{}`; `style_config` stayed `{}`. (The select also added the default properties and `preset`, see UIBS-09.) The stage did not show the red colour before the edit.
Styles tab of a component, top to bottom: Style class (a picker of existing classes with a "…" menu and edit/delete icons; typing a new name gives "No results found"), Flex item (Flex None/Grow/Shrink/Custom, Alignment), Sizing (Width, Min. W, Max. W, Height, Min. H, Max. H), Spacing (Margin, Padding).
Reads: 20-09-01-select-save-sys_ux_macroponent.json (before), 21-13-01-styles-flat-*.json (after).

| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0203 (ch04) | Whether an edit in the Styles panel drops a flat `styles` map. | Yes. The builder rewrites the node `styles` as `{"default":{…}}` with only the keys of its own controls. | yes |
| U-0312 (ch07) | Which control writes to which of the three places. | On a responsive page, Flex item and Sizing write to the node `styles.default` (flex item style on the node, not in `layout.default.items[].styles`). Other controls not sampled. | partly |
| U-0889 (F-EDT-082) | How a node names its class. | Only the control was seen (a picker; a class must be made through the "…" menu). No class made. | no |
| U-0313, U-0314, U-0883, U-0884, U-0885, U-0886, U-0887, U-0888 | (see backlog) | Not run (time). | no |
