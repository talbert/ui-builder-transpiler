# UIBT-33 Repeater

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t33`. Client state parameter `rows` (`fieldType` and `valueType` = `json`) with three objects. A `REPEATER` node (`definition` = `{"id":"REPEATER","type":"REPEATER"}`, `repeatWith` = `STATE_BINDING` on `rows`, `propertyValues` = `{}`, `overrides.layout` = `null`) with one Heading child. The child label is a `CONCAT` of `"Item "`, `REPEATER_ITEM_BINDING` (`category` `index`, empty `address`), `": "` and `REPEATER_ITEM_BINDING` (`category` `value`, `address` `["name"]`).

## R: `/now/uibm-tc2/t33`
The page shows "UIBM T33 Repeater", then "Item 0: Alpha", "Item 1: Beta", "Item 2: Gamma". No console error.

## B
- Opens with no repair prompt. Content tree: Body > Heading 1, Repeater 1 (badge "3") > Rep heading. The stage shows the three items.
- Select Repeater 1: panel "Repeater 1", ID `repeater_1`, section "Repeater data", "Data array" = pill `rows ([{"name":"Al...)`. The panel offers "You can enable a preset".
- Delete (tree menu > Delete): the repeater and its child leave the tree and the stage, no error. Undo brings both back. Nothing was saved (`sys_mod_count` still 0).

## Deviations from the chapter
None. The node of section 7.11.2 and the bindings of section 7.11.3 work as printed. `overrides.layout` = `null` works (the repeater adds no box).


## How it was run (same for the whole batch C-editor2)
- Date 2026-11-27 (about 20:15 to 20:45 Denver). Instance dev435256, user admin, Global scope, UI Builder 30.1.12.
- Records: Table API POST from a classic page tab (`fetch('/api/now/table/<table>')` with `X-UserToken`). The exact bodies are in `records.json` of this folder (one object per record: `table`, `body`). The generator that made them is `tests/uibt/_experience-uibm-tc2/gen.py`.
- Experience: "UIBM T-C Editor 2", path `uibm-tc2`, `sys_ux_app_config` b4abae9e900481da874226be01eee981, `sys_ux_page_registry` 48a3d5ca43b317c94924234a06f31f04 (bodies in `tests/uibt/_experience-uibm-tc2/records.json`). One route per test.
- Each page is a copy of the rows of "UIBM Gen C" (set C): `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_macroponent`, `sys_ux_screen`, `sys_uib_screen_test_values`.
- Route ACL not created (the insert needs an elevated role). Only admin opened the pages.
- I not run (no update set import). F not run.

## Fields the instance changed on insert (same on every page of the batch)
- `sys_ux_macroponent.composition`, `.state_properties`, `.internal_event_mappings` and `sys_ux_screen.event_mappings`: same JSON, but stored again with the keys of every object in alphabetical order and an indent of four spaces.
- `sys_ux_macroponent.required_translations`: built again by the business rule. Each entry got `"code": ""` (key order `message`, `code`, `comment`).
- `sys_ux_screen.sys_domain` = `global`, `sys_domain_path` = `/` (not sent).
- All other sent fields came back as sent. All 61 + 4 POSTs gave HTTP 201 with the sys_id that the body named.

## UI Builder wrote nothing on open
After all B checks, every row of the batch still had `sys_mod_count` = 0 (apart from the two pages that were saved on purpose in UIBT-40 and UIBT-41). No page property row and no test values row was added.
Editor URL: `/now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>`.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_screen_type` | `9db1a8fc940da01cdb8d8d2eb24f75b3` | UIBM T33 Repeater |
| `sys_ux_app_route` | `80990021fa447fbb32608bda2b8dae60` | UIBM T33 Repeater |
| `sys_ux_macroponent` | `dd69436d434cd3fcea5579346504d554` | UIBM T33 Repeater default |
| `sys_ux_screen` | `e2d7f22cc70dc57722b91775fbd142b0` | UIBM T33 Repeater default |
| `sys_uib_screen_test_values` | `2c38b3712da14b1593dd00e5b40963e0` |  |
