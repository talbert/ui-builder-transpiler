# UIBT-36 Tabs

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t36`. One Tabs node: `definition` = `{"id":"b324da974cef96f2db1d484cfeda4e3e","type":"MACROPONENT_VIEWPORT"}`. The node key `items` holds two entries of `type` `local` (`id` `tab_one` and `tab_two`, `label` as `TRANSLATION_LITERAL`, `icon` `null`, `order` 100 and 200). `propertyValues.items` = `{"type":"JSON_LITERAL","value":[]}`. Two Container children (`definition.id` d356d14b6e293a3020a244b63d278d8f) in `overrides.composition`, each with `slot` = the tab id, a key `name` = "Untitled Tab", empty `propertyValues`, and one Heading inside. `overrides.layout` of the Tabs node = `null`. This is the container (local) tab kind, so one page was enough; no second route was needed.

## R: `/now/uibm-tc2/t36`
- Two tabs "Tab one" (selected) and "Tab two". "UIBM T36 content of tab one" is visible; the content of tab two is not in the DOM yet.
- Click "Tab two": `aria-selected` moves, "UIBM T36 content of tab two" is visible and the content of tab one is hidden. No console error.

## B
- Content tree: Body > Heading 1, Tabs 1 > Tab one > Tab one heading; Tab two > Tab two heading.
- Tabs 1 > Configure: the "Tabs" list shows "Tab one" and "Tab two" (kind "Tab"), plus Default tab, Selected tab, Label size, Tab position. The panel offers "Convert to viewport tabs".
- No repair prompt.

## Deviations from the chapter
None. The first child form of section 7.13.2 (`slot` = item id) works. A Container child with empty `propertyValues` works. Viewport tabs, repeater tabs and page collection tabs were not tested.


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
| `sys_ux_screen_type` | `4f0130dde52fe8f942960c6fa018f5e0` | UIBM T36 Tabs |
| `sys_ux_app_route` | `8e1c87dbba81a7993723141f6cd88d9f` | UIBM T36 Tabs |
| `sys_ux_macroponent` | `c8e8d60f6db93f21e36bc04e7da423a4` | UIBM T36 Tabs default |
| `sys_ux_screen` | `cc61646b808b47b12af411f5624c0468` | UIBM T36 Tabs default |
| `sys_uib_screen_test_values` | `98d61920afa49ae5a8b4b368d088ac9d` |  |
