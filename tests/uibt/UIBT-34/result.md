# UIBT-34 Link to a page

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Three routes.
- `t34` (four-part form of section 6.12.2): relay row `sys_ux_event` `NAV_ITEM_SELECTED_RELAY_<page sys_id>` in Global (label "Link to destination Relay (UIBM T34 Link default)", `props` copied from a real relay row of the instance); its sys_id in `sys_ux_macroponent.dispatched_events`; a Button with an `EVENT` target (`apiName` `global.NAV_ITEM_SELECTED_RELAY_<page sys_id>`, `sysId` = relay row, payload `JSON_LITERAL` with `route` = `t34b` and nine `null` keys); `sys_ux_screen.event_mappings` maps the relay to `sn_canvas_core.NAV_ITEM_SELECTED` (`sysId` 8b82bf18e5276c8e423b6e4e0889b463) with a `MAP_CONTAINER` of ten `EVENT_PAYLOAD_BINDING` values.
- `t34b`: the target page with one heading.
- `t34c` (short forms, question 43): no relay row, `sys_ux_screen.event_mappings` empty. Button "Direct shell event" has an `EVENT` target straight to `sn_canvas_core.NAV_ITEM_SELECTED`. Button "Handled event then shell" fires the handled event `global.UIBM_T34_GO` (own `sys_ux_event` row, listed in `handled_events`); `internal_event_mappings["global.UIBM_T34_GO"]` holds an `EVENT` target to `sn_canvas_core.NAV_ITEM_SELECTED`.

## R
- `/now/uibm-tc2/t34`: click "Go to target" -> URL `/now/uibm-tc2/t34b`, heading "UIBM T34 target page reached". No console error.
- `/now/uibm-tc2/t34c`: "Direct shell event" -> `/now/uibm-tc2/t34b`. After a reload, "Handled event then shell" -> `/now/uibm-tc2/t34b`. No console error.

## B
- `t34`: Button 1 > Events: "Button clicked" > "Open page or URL" `/t34b`. Body > Events: "Variant event mappings" lists "Link to destination Relay (UIBM T34 Link default)" > "Open page or URL"; "Dispatched events" lists the relay.
- `t34c`: "Button direct" > "Button clicked" > "Open page or URL" `/t34b` (the editor shows the direct shell target as the normal handler). "Button handled" > "Button clicked" > "UIBM T34 go". Body > Events: "Page event mappings" > "UIBM T34 go" > "Open page or URL" `/t34b`; "Handled events" lists "UIBM T34 go"; "Variant event mappings": "No events available."
- No repair prompt on any of the three pages.

## Deviations from the chapter
- Section 6.12.1 prints nine relay props. Real relay rows on this instance have ten: the tenth is `navigationOptions` (json). The screen mapping passes ten keys. We wrote ten.
- Screen targets on real rows of the instance carry two more keys (`clientTransformScript`, `clientTransformScriptUxValue`) and `isConfiguration` = `null`. We wrote the eight-key target of set C with `isConfiguration` = `false`. It works.
- Section 6.12.6 and section 18.6.3 say that no test wrote either form by hand. Now all three forms are written by hand and work.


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
| `sys_ux_event` | `e0afac4b37d4dde5a9db5e5bd8931242` | NAV_ITEM_SELECTED_RELAY_74bdeeda0fd796a8efe0b3de58810178 |
| `sys_ux_screen_type` | `ad094e3fddc08f9dfa87cca6a94b65f7` | UIBM T34 Link |
| `sys_ux_app_route` | `0084617b9a1066db67d2f087ed28adc1` | UIBM T34 Link |
| `sys_ux_macroponent` | `74bdeeda0fd796a8efe0b3de58810178` | UIBM T34 Link default |
| `sys_ux_screen` | `126112dfd194037e7125c17b06d26887` | UIBM T34 Link default |
| `sys_uib_screen_test_values` | `6a3e0a0cedf18f9d792fdc0b29cbf386` |  |
| `sys_ux_screen_type` | `e31e0a9950f1876a2d0e0de54111f6c4` | UIBM T34 Link target |
| `sys_ux_app_route` | `d8fbf400454d2a64076ec819d5468e4a` | UIBM T34 Link target |
| `sys_ux_macroponent` | `ca9f53e52c6dac7100e60e8be11ec065` | UIBM T34 Link target default |
| `sys_ux_screen` | `14b6b4c96e9b61d4936701cf583cf510` | UIBM T34 Link target default |
| `sys_uib_screen_test_values` | `900277f1fa5967d07c05cf9065ca94d9` |  |
| `sys_ux_event` | `6fce62a50356e1d84331e614110b0376` | UIBM_T34_GO |
| `sys_ux_screen_type` | `ff1db99fda34067db6dd59ee078693d7` | UIBM T34 Link short forms |
| `sys_ux_app_route` | `06cd1bfe3dece1d982b5cda9c223778a` | UIBM T34 Link short forms |
| `sys_ux_macroponent` | `4a2a874faf1166bf460a7efdf4d66642` | UIBM T34 Link short forms default |
| `sys_ux_screen` | `93904ba51c7a163e3949cc3c715961cb` | UIBM T34 Link short forms default |
| `sys_uib_screen_test_values` | `b6e09c24c8e8365d17f19fd3dace2cb8` |  |
