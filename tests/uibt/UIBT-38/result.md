# UIBT-38 Handled event of the page

**Status: PASS**

Letters run: Q, B, R. I not run.

## What was built
Route `t38`. A `sys_ux_event` row in Global: `event_name` `UIBM_T38_PING`, label "UIBM T38 ping", one prop `text`. Its sys_id in `sys_ux_macroponent.handled_events`. `internal_event_mappings["global.UIBM_T38_PING"]` = one `CLIENT_SCRIPT` target. The script sets the state `msg` to `'Got: ' + event.payload.text`. A Button has an `EVENT` target with `apiName` `global.UIBM_T38_PING`, `sysId` = the event row and the payload `{"text":"hello from button"}`.

## R: `/now/uibm-tc2/t38`
"Message: none" -> click "Send ping" -> "Message: Got: hello from button". No console error.

## B
- Button 1 > Events: "Button clicked" > "UIBM T38 ping".
- Body > Events: "Page event mappings" > "UIBM T38 ping" > "Execute - Client script" > "UIBM T38 On ping". "Handled events" lists "UIBM T38 ping".

## Deviations from the chapter
None (section 6.13.1). The api name of a Global event is `global.<event_name>`.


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
| `sys_ux_event` | `fe9b098e3edf60d138b39962504f7da5` | UIBM_T38_PING |
| `sys_ux_screen_type` | `b1d2f529d299ed3b3ec4a286016e29e0` | UIBM T38 Handled event |
| `sys_ux_app_route` | `855f2360e5ece19f963b08cbcc05a569` | UIBM T38 Handled event |
| `sys_ux_macroponent` | `cf74a80b4f524011cb91a847b226b515` | UIBM T38 Handled event default |
| `sys_ux_screen` | `9034afa3efee03613e48959802e5ef68` | UIBM T38 Handled event default |
| `sys_uib_screen_test_values` | `4eed6908a198d44b9f516613b3bc1f34` |  |
| `sys_ux_client_script` | `75185cb39e5a50b3c88d6238489e21a4` | UIBM T38 On ping |
