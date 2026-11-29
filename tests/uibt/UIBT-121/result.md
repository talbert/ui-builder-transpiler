# UIBT-121 Navigation payloads and URL parameter forms

**Status: PASS** (the "replace the current tab" key was not found). Letters run: Q, R. I not run.

## What was written
- `t121u` in the batch experience: route `optional_parameters` = `selectedTabIndex,word`, two `props` entries, one heading that shows both.
- Page "UIBM T121 Nav payloads", route `uibm-t121`, in the experience "UIBM T50 Workspace" (it has a tab bar). Ten buttons, each with a direct `EVENT` target `sn_canvas_core.NAV_ITEM_SELECTED` (the short form of UIBT-34) and a ten-key `JSON_LITERAL` payload. The target is the route `record` (required `fields` = `table,sysId`) with the incident 0c67638008004b1ea9921d75c2d0e855. The page of UIBT-34 was not changed.
- For the two payloads that open a browser window, the test tab replaced `window.open` of the iframe by a recorder, so no new browser tab was opened.

## URL forms
| URL | Heading |
|---|---|
| `/t121u/params/selectedTabIndex/4` | selectedTabIndex=[4] |
| `/t121u/params/selected-tab-index/4` | selectedTabIndex=[4] |
| `/t121u/params/selected-tab-index/4/word/w1` | [4], word=[w1] |
| `/t121u/params/word/w2/selectedTabIndex/5` | [5], word=[w2] |
| `/t121u/params/SelectedTabIndex/6` | [6] |
Both forms work. The address bar keeps the form that was typed.

## Payloads
| Button | Payload (other keys null) | Result |
|---|---|---|
| N1 | `route` `record`, `fields` {table, sysId} | URL `/record/incident/<id>`; the record opens in its own workspace tab; the tab of the page stays (seen in the overflow menu of the tab bar) |
| N2 | the two required values under `params`, `fields` null | no navigation at all, no error |
| N3 | N1 + `redirect` true | as N1; the tab of the page stays |
| N4 | N1 + `targetRoute` `"current"` | URL `/uibm-t121/sub/record/incident/<id>`: the record opens as a sub-tab of the current tab |
| N5 | N1 + `passiveNavigation` true | nothing visible; URL and tab unchanged |
| N6 | N1 + `navigationOptions` `{"replace":true}` | as N1 |
| N7 | N1 + `navigationOptions` `{"navigateExternal":true,"target":"_blank"}` | `window.open('/now/uibm-t50/record/incident/<id>', '_blank', '')`: a new browser tab; the workspace stays on the page |
| N8 | `route` null, `external` `{"url":"https://.../now/uibm-t117/t121u/params/word/external"}` | `window.open(<url>, '_blank', 'noreferrer')`; the workspace stays on the page |
| N9 | N1 + `multiInstField` `"sysId"` | as N4: sub-tab URL `/uibm-t121/sub/record/incident/<id>` |
| N10 | N1 + `title` | as N1 |

No payload replaced the content of the current tab. The incident tab was already open from earlier tests, so "opens a new tab" was seen as "selects the tab of that record and keeps the tab of the page".

## Deviations from the monograph
- ch06 6.11.2: a required route field under `params` does not navigate (the video note is not confirmed on the Workspace App Shell).
- ch06 6.11.2: `external.url` and `navigationOptions.navigateExternal` both end in `window.open`.

## How it was run (same for the whole batch L-backlog3)
- 2026-11-28, about 15:20 to 16:00 Denver time. Instance dev435256, user `admin`, Global scope, UI Builder 30.1.12. No impersonation, no role elevation.
- Records: Table API from a classic page tab (`fetch('/api/now/table/<table>')` with `X-UserToken`). The bodies are in `records.json` of this folder, in insert order. The generator is `tests/uibt/_L-backlog3/gen.py` (sys_ids are md5 of a fixed key, so a second run gives the same ids). The records file was given to the tab through a file input, then each record was sent with POST (or PATCH when the row was there).
- Experience of the batch: "UIBM T117 L-backlog3", path `uibm-t117`, `sys_ux_app_config` 87f59e7242570d0dad62b7da243d77b9, `sys_ux_page_registry` 4aaf2e1f7f91f78670b0d517a90d120f. It is a copy of set C ("UIBM Gen C") on the Workspace App Shell, with no tab bar. Bodies: `tests/uibt/_L-backlog3/records.json`.
- Runtime checks: each page was opened in an iframe of one own classic tab. A small script in that tab read the text and the element tree through the shadow roots, clicked buttons, and changed the width of the iframe. The browser window was never resized. A width in this file is the `innerWidth` of the iframe window.
- Q: all rows were read back with `now-sdk query -a pdi` (`tests/uibt/_J-backlog1/q.py`). Result for the whole batch: every sent field came back equal, except these. JSON fields were stored again with sorted keys and an indent of four spaces (same JSON). `sys_ux_macroponent.required_translations` got `"code": ""` in each entry. `sys_ux_client_script.type` sent as an empty text came back as `default` (see UIBT-134). `sys_ux_data_broker_scriptlet` got `api_name` = `global.UIBM T129 Scriptlet` and `batch_exclude` = `false`. Read-back rows: `tests/uibt/_L-backlog3/out/readback.json`.
- Route ACL not created (brief rule). Only `admin` opened the pages. I (update set import) and F (Fluent): not run.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_screen_type` | `8957a2afbb7b0e691ce58e900fb36cb5` | UIBM T121 URL parameter forms |
| `sys_ux_app_route` | `316876034205d72f99006576dabe2afc` | UIBM T121 URL parameter forms |
| `sys_ux_macroponent` | `c162b13d83552c041a22b795cb2c67db` | UIBM T121 URL parameter forms default |
| `sys_ux_screen` | `f53d592c0d46d681c61754dcd3f22341` | UIBM T121 URL parameter forms default |
| `sys_uib_screen_test_values` | `4dd37377d6a7bdd3a748db393d24d4b9` |  |
| `sys_ux_screen_type` | `404a902e43e985ad6ca9f7adb3f87b7e` | UIBM T121 Nav payloads |
| `sys_ux_app_route` | `a387c748b83f723232d3eb7a187832ec` | UIBM T121 Nav payloads |
| `sys_ux_macroponent` | `45f3dc51b959596a8061bb144ecde650` | UIBM T121 Nav payloads default |
| `sys_ux_screen` | `b0b54b1d93d41fec11af3cf54aa92c35` | UIBM T121 Nav payloads default |
| `sys_uib_screen_test_values` | `a887faf3d6c21181418fed15f07e1f63` |  |
