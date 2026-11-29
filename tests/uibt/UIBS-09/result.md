# UIBS-09 What a select, a Save, a duplicate and a delete write: result

Status: **PARTIAL** (steps 1 and 2 done in one Save; duplicate and underscore name not done; delete with a script is settled by S2, B1-13). Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Clicks and typing in UI Builder; rows read with `now-sdk query -a pdi`. No runtime check (check R).

Page "UIBM T1C p09 Select" (`sys_ux_macroponent` b58cff582ff2c047a22163466c18fc54), made by Table API with two Heading nodes that hold only `label` (same pattern as the UIBT-20 page; own page used so no other test record changes). `heading_2` also had a flat `styles` map.
Step: click "Heading 1" in the content tree (the preset picker opened by itself; Cancel), never touch Heading 2, Save (enabled without any property change).

| Row | Before | After the Save |
|---|---|---|
| node `heading_1` (selected) | `propertyValues` = `label` | `propertyValues` = `align` "start", `hasNoMargin` false, `label`, `level` "1", `variant` "header-primary", `wontWrap` false; new key `preset` null; `styles` `{}` |
| node `heading_2` (never selected) | `label`; `styles` `{"color":"red","font-size":"20px"}` | unchanged: `label` only, no `preset` key, flat `styles` kept |
| `sys_ux_macroponent.bundles` | empty | `[]` |
| `sys_ux_screen.event_mappings` | empty | `[]` |
| `layout`, `required_translations` | | unchanged |
| `sys_uib_screen_test_values` | none | 1 row |
Reads: 00-start-sys_ux_macroponent.json, 20-09-01-select-save-*.json.

| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0192 (ch04 "Whether `align` came from the Save or from selecting the component is not known"; also ch17a, ch17b, ch18 18.2.1) | open | The select. In one Save the selected Heading got `align` and the four other defaults plus `preset`; the Heading that was not selected got nothing. | yes |
| U-0882 (F-EDT-052) | No source shows what happens to the script rows. | Settled by S2 (B1-13): the row is deleted at Save. Not repeated. | skipped |
| U-0881 (F-EDT-051), U-0253 (underscore in a client state parameter name) | open | Not run (time). | no |
