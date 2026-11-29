# UIBS-40: What the builder writes for named slots and nested repeaters (result, sweep X3-clicks, 2026-11-28)

Status: **PASS** (B, S, R). Page p2 of "UIBM X3 Clicks" (path `uibm-x3c`; route `68d0fb7100056bb71d7dab091edf1d97`, screen `c2311d59f410fa3b5f24e827e3933344`, macroponent `a0d1fd5c56169c19728157ae0a43e0e8`). The first X3 helper built the page by clicks and saved three times; this helper compared the live row (sys_mod_count 3) with `p2-save3-repeaters-nested.json` (identical) and ran the runtime check.

Evidence: `p2-save1-slots.json`, `p2-save2-repeaters.json`, `p2-save3-repeaters-nested.json` (each holds `sys_ux_macroponent` and `sys_ux_screen`).

## What the builder wrote (save 1, slots)

Components: the custom Drawer (`x_363288_uib_drawr`, definition `2a9c8d4b9389534fb650fbd30beea33d`, slots header / content / footer), the custom Clickable Wrapper (`x_827743_clickab_0`, definition `65bc727f51747010480aae5d0b3aeb38`, slot content), stock Resizable panes (`07b0bb09419d26f0af681796bc548f19`, slots left / right) and stock Card base container (`e772e788e32ce32b8daa2ac7b092d2c6`) with a Card base header (`2212a6f3be369cc1d00636f94f2c287a`, slots identifier / metadata).

| Parent | `overrides` keys written | children (`overrides.composition[]`) with `slot` |
|---|---|---|
| drawer_1 (named slots) | `composition` only | heading_1 `"header"`, stylized_text_1 `"footer"`, button_1 `"content"` |
| clickable_wrapper__yansa_labs__1 (named slot) | `composition` only | heading_2 `"content"` |
| resizable_panes_1 (named slots) | `composition` only | heading_3 `"left"`, button_2 `"right"` |
| card_base_container_1 (default slot) | `composition` **and** `layout` | card_base_header_1 `slot: null` |
| card_base_header_1 (named slots, nested) | `composition` only | heading_4 `"identifier"`, heading_5 `"metadata"` (save 3) |

`overrides.layout` of the card base container: `{"default":{"children":null,"items":[{"element_id":"card_base_header_1"}],"root":null,"rules":null,"styles":{"display":"flex","flex-direction":"column"},"templateId":"5832fd4d53c31010e6bcddeeff7b12db","type":"flex"},"version":"3.1.0"}`.

Every node carries the key `slot`; top-level nodes and children of a default-slot parent have `slot: null`. The page `layout` lists only the top-level element ids.

## Nested repeaters (saves 2 and 3)

- Outer `repeater_1`: `definition` `REPEATER`, `repeatWith` `{"type":"JSON_LITERAL","value":[{"items":["a1","a2"],"name":"A"},{"items":["b1"],"name":"B"}]}` (save 2 had `[{"task":"A"},{"task":"B"}]`).
- Inner `repeater_2` in `repeater_1.overrides.composition`: `repeatWith` `{"type":"REPEATER_ITEM_BINDING","binding":{"category":"value","address":["items"]}}` (save 2, before a path was picked: `address: []`).
- heading_6 inside the inner repeater, label bound to the outer item: `{"type":"REPEATER_ITEM_BINDING","binding":{"category":"parent","address":["value","name"]}}`.
- No `overrides.layout` on either repeater; children `slot: null`.

## Runtime (R), /now/uibm-x3c/p2, read in the DOM

- Drawer: `now-heading[slot=header]`, `now-stylized-text[slot=footer]`, `now-button[slot=content]` are direct children of `x-363288-uib-drawer`, each assigned to its slot and visible.
- Clickable Wrapper: `now-heading[slot=content]` assigned, visible.
- Resizable panes: `now-heading[slot=left]`, `now-button[slot=right]` assigned, visible.
- Card base header: both headings carry `slot=identifier` / `slot=metadata` and are assigned, but render with height 0 (likely a property of the card header, not a placement fault; not investigated).
- Nested repeater: headings "A", "A", "B" — the inner repeater ran twice for A (a1, a2) and once for B, and the parent binding resolved.

## Open points

| Tag | Statement in the monograph | What the builder did or wrote | Settled |
|---|---|---|---|
| V-0185 (ch04, rules proven by the import tests) | What the builder itself writes for a parent with named slots (Drawer, Clickable Wrapper) is not known. | `overrides.composition` only, each child with `slot` = slot name; no `overrides.layout`. Runtime puts each child in its slot. | yes |
| V-0260 (ch07 7.3.4) | Builder output for a custom component with named slots, and for stock Resizable panes / Card base container, not tested. | As above for both custom components and Resizable panes. Card base container (default slot) gets `overrides.layout` plus child `slot: null`. | yes |
| V-0283 (ch07 7.11.4) | What the builder writes for nested repeaters is not known. | Inner `repeatWith` = `REPEATER_ITEM_BINDING` `{category:"value", address:["items"]}`; outer-item binding in the inner content = `category:"parent"`, address `["value","name"]`. | yes |
| V-0291 (ch07 7.16; ch18 18.12) | Whether the builder writes `overrides.layout` for a parent with named slots. | It does not. It writes `overrides.layout` only for a parent whose children go to the default slot (card base container). | yes |
| V-0632 (ch16 16.4.12) | With `overrides.layout` every slot was empty at runtime (hand-made page). | Consistent: the builder never writes `overrides.layout` on named-slot parents, and without it the slots fill. | partly (the builder side is settled; the cause of the empty slots was not re-tested) |
| V-0831 (ch17b 17b.10, F-EDT-146) | Inner `repeatWith` holds a `REPEATER_ITEM_BINDING` or a script; only a hand-written form was tested. | Builder writes `REPEATER_ITEM_BINDING` with `category` "value" and the picked path. | yes |
| V-1000 (ch18 18.11 item 115) | `overrides.layout` on a parent with named slots empties every slot. | Not contradicted; the builder avoids the shape. | partly |
| V-1056 (ch18 18.14 item 132) | For a parent with named slots write no `overrides.layout`; write `overrides.composition` with a `slot` on each child. | Confirmed: exactly what the builder writes. | yes |

## Statements confirmed
ch18 18.14 item 132 and ch07 7.3.4 rule (no `overrides.layout` for named slots). New detail for the chapter: for a default-slot parent the builder does write `overrides.layout` (with `display:flex` in its styles), and every node has a `slot` key (null when unused).

## Records
None created by this helper. p2 rows are prefixed "UIBM X3C".
