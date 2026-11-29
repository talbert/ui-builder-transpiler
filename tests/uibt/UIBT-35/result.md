# UIBT-35 Modal

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t35`. A Custom modal node (`definition.id` 9c2e3b0978b3250ef3081204f151026a, nine properties of section 7.14.3, `styles` = `null`) as a root node of `composition` that `layout.default.items` does not name. It has two children in `overrides.composition` (a Heading and a Button "Close modal", both `slot` = `null`) and an `overrides.layout`. Relay row `MODAL_SELECTED_RELAY_<page sys_id>` in Global, listed in `dispatched_events`. Button "Open modal" with an `EVENT` target to the relay, payload with `modalId` = `[component-id$='custom_modal_1']`, `showModal` = `true`, `headerLabel` = "UIBM T35 modal header". `sys_ux_screen.event_mappings` maps the relay to `sn_canvas_core.MODAL_SELECTED` (`sysId` 882eed4091382d3a41f1bb3f382ae089) with ten pass-through keys.

## R: `/now/uibm-tc2/t35`
- On load the modal content is in the DOM but has no size (not visible).
- Click "Open modal": a modal opens in the middle of the page with the header "UIBM T35 modal header", the text "UIBM T35 modal body text", the button "Close modal" and a close icon.
- Click "Close modal" (same relay with `showModal` = `false`): the modal closes. No console error.

## B
- Content tree: Overlays > Modals > Custom modal 1 > Modal heading, Modal close. Body > Heading 1, Button 1. So the editor puts a root node that the layout does not name under Overlays.
- Button 1 > Events: "Button clicked" > "Open or close modal dialog" > "Open Custom modal 1".
- Custom modal 1 > Configure: Modal size Medium, "Defer modal content loading" on, "Triggered by" lists Button 1 and Modal close.
- Body > Events: "Variant event mappings" > "Open or close modal dialog Relay (UIBM T35 Modal default)" > "Open or close modal dialog"; "Dispatched events" lists the relay.

## Deviations from the chapter
None. The rule of section 7.14.1 ("a root node that `layout.default.items` does not name is an overlay") now has a write test.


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
| `sys_ux_event` | `6d6f0b46f0f3a39344d7c91742c856f7` | MODAL_SELECTED_RELAY_c5f05f353b0f8c7da961d5327e77b674 |
| `sys_ux_screen_type` | `26ead4297a59df3ebf1bec898113ce3b` | UIBM T35 Modal |
| `sys_ux_app_route` | `7de38c9a87138da77fac146943c4b1fa` | UIBM T35 Modal |
| `sys_ux_macroponent` | `c5f05f353b0f8c7da961d5327e77b674` | UIBM T35 Modal default |
| `sys_ux_screen` | `ef11f7658bc3c3041b702af1e6a3f5e5` | UIBM T35 Modal default |
| `sys_uib_screen_test_values` | `a7f9ab3231a097f7c12793c464cf5188` |  |
