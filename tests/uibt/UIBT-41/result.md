# UIBT-41 Styles

**Status: PASS at runtime; PARTIAL in the editor (the flat form is not shown)**

Letters run: Q, B, R, S. I not run.

## What was built
Route `t41`. Three Headings.
- `heading_flat`: node `styles` = `{"padding":"24px","background-color":"rgb(255, 230, 200)"}` (flat form).
- `heading_default`: node `styles` = `{"default":{"padding":"12px","background-color":"rgb(200, 230, 255)"}}`.
- `heading_layout`: node `styles` = `{}`; the style sits on the layout item: `layout.default.items[2].styles` = `{"background-color":"rgb(220, 255, 220)","padding":"6px"}`.

## R: `/now/uibm-tc2/t41`
All three forms work. Each `now-heading` host element gets an inline style: `min-height: 0px; min-width: 0px; background-color: ...; padding: ...`. Computed padding 24px, 12px and 6px, with the three background colours.

## B
- Opens with no repair prompt.
- The stage shows the blue box (default form) and the green box (layout item form). It shows NO padding and NO background for `heading_flat`.
- Styles panel of `heading_default`: Padding 12px on four sides, "2 more styles available".
- Styles panel of `heading_flat`: Padding 0, no "more styles available" line. The editor does not read the flat form.
- Styles panel of `heading_layout`: Padding 0 (the layout item style is not shown as node padding), but the stage shows it.

## S
Save was off with no change, so we deleted "Heading layout", pressed Undo and pressed Save.
- `composition` and `layout`: no change at all. The flat `styles` object is still there.
- `sys_ux_macroponent.bundles`: empty -> `[]`. `sys_ux_screen.event_mappings`: empty -> `[]`. Both `sys_mod_count` 0 -> 1.
- One new `sys_uib_screen_test_values` row 628691ca83389310d6401665eeaad3c3 (`macroponent` = the page, `macroponent_config` = `{}`).
- After the save the runtime still shows all three styles.

## Deviations from the chapter
Section 4.4.7 lists the flat CSS map as one of five equal shapes. On UI Builder 30.1.12 the runtime accepts it, but the editor neither shows nor edits it. A generator should write the `{"default":{...}}` form. Not tested: whether an edit of the flat-styled node in the Styles panel drops the flat values.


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
| `sys_ux_screen_type` | `1a626371d40974c773e3d9fa4089fefc` | UIBM T41 Styles |
| `sys_ux_app_route` | `1424565274cfc0ba586ea1bdc19ff52c` | UIBM T41 Styles |
| `sys_ux_macroponent` | `c662f03687415bbcadf48682bf7e02dd` | UIBM T41 Styles default |
| `sys_ux_screen` | `da3ea44d842da18f9993e333c5585c55` | UIBM T41 Styles default |
| `sys_uib_screen_test_values` | `4e35f6ed5a69a0f507dfd52c5340b402` |  |
