# UIBT-134 Small keys of the page JSON

**Status: PARTIAL** (no effect found for `stopPropagation` and `deferred`). Letters run: Q, R, B (page `t134f`). I not run.

## What was written
- `t134`: a Container with a click mapping (`sn_button.NOW_BUTTON#CLICKED`, script "Outer") and four Buttons inside it: mapping with `stopPropagation` null, true, false, and no mapping (script "Inner"). A Button that runs a client script whose `type` is empty. Three look-ups: plain; `"deferred": true`; `"cachePolicy": {"active":true,"policy":"CACHE_ONLY","ttl":300000}`. A Button with three `REFRESH` targets.
- `t134c`: an Input (`value`), a Stylized text (`text`) and a Heading, all bound to the client state parameter `shared`; the Input event `sn_input.NOW_INPUT#VALUE_SET` runs a script that sets `shared`.
- `t134v`: a viewport with two sub-pages and scripts on three keys of `internal_event_mappings`: `MACROPONENT_READY`, `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED`, `MACROPONENT_VIEWPORT_LOAD_COMPLETED`.
- `t134f`: three client state parameters and `state_persistence_config` = `[{"name":"counter","delegateToComponent":false,"persistTo":{"type":"JSON_LITERAL","value":"URL"},"stateMapping":"counter"},{"name":"word","delegateToComponent":true,"persistTo":{...URL},"stateMapping":"word"}]`; `plain` has no entry.

## What the runtime showed
| Key | Result |
|---|---|
| `stopPropagation` | No effect found. The inner script ran for null, true and false. The mapping on the Container never ran, also for the button with no mapping: a mapping on a parent node does not get the event of a child. |
| Client script with empty `type` | Runs. Note: a Table API POST with `type` = `""` stores `default` (dictionary default). The field was then set to empty with a PATCH, read back as empty, and the script ran again. |
| Two (three) components on one state parameter | The page loads. After typing "typed by test" into the Input, the Heading and the Stylized text show it. |
| `deferred` true | No effect found. The value is there at load, and a `REFRESH` asks the server as for the plain entry. |
| `cachePolicy` `CACHE_ONLY`, `ttl` 300000 | A `REFRESH` click sent one `POST /api/now/v1/batch` whose inner `databroker/exec` calls were for `look_plain` and `look_deferred` only. The cached entry was not asked again. The unit of `ttl` was not measured (5 minutes if it is milliseconds). |
| `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED` | Fires once at page load, after `MACROPONENT_READY`, with the payload `{"__uxfCompositionElId":"<sys_ux_screen sys_id>"}`. It does not fire when a sub-page is loaded later. |
| `MACROPONENT_VIEWPORT_LOAD_COMPLETED` | Fires after each load into a viewport, with `{"viewportElementId":"viewport_1","route":"vsub", "__uxfCompositionElId":...}`. Seen three times for three loads. |
| `state_persistence_config`, `persistTo` `URL` | Each change of `counter` or `word` rewrites the address to `/now/uibm-t117/t134f/params/__state__/b64~<base64>`. The base64 text is `{"<sys_ux_screen sys_id>":{"_":{"counter":1,"word":"wx"}}}`. Opening that URL again gives counter=2, word=wxx and plain=0: the listed parameters are restored, the other one starts again. `delegateToComponent` true or false made no difference on a page. `/params/counter/7/word/zz` does not set the state. |

On a full page load the data came with `POST /api/now/uxf/databroker/exec/macroponent` and two `exec` calls. On a navigation inside the shell it came with `POST /api/now/uxf/page/hydrate` and no `exec` call.

## UI Builder (B)
`t134f` opens with no repair prompt (Body > Heading 1, B count). Nothing written on open.

## Read on the instance (F-EDT-370)
Keys of `internal_event_mappings` for the page event "Add alert notifications" are scoped API names, for example `sn_sow_inc.NOW_UXF_PAGE#ADD_NOTIFICATIONS` on "Service desk landing page PAR SNC". The shipped controller "List Controller" is the only row with a filled `state_persistence_config`.

## Deviations from the monograph
- ch06 6.2.7: the page with an Input and a Stylized text on one parameter did load.
- ch06 6.3.2: confirmed; the Table API cannot insert an empty `type`.
- ch04 4.12.8 and ch06 6.2.8: the effect of `persistTo` `URL` is now known (a `__state__` URL parameter keyed by the screen sys_id).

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
| `sys_ux_screen_type` | `27e8e8245874f999a72e9d9b81fc4979` | UIBM T134 Small keys |
| `sys_ux_app_route` | `eaec4c2b0ceecceacc136664349f9571` | UIBM T134 Small keys |
| `sys_ux_macroponent` | `4450a0d538a4efd4d91d2106057cc2b5` | UIBM T134 Small keys default |
| `sys_ux_screen` | `7daf12348daeb8b8f121821d61b18cf7` | UIBM T134 Small keys default |
| `sys_uib_screen_test_values` | `6ff029f62950604126d27f7266cff71b` |  |
| `sys_ux_client_script` | `8623a81797a721f4e0156d38e81b80c1` | UIBM T134 Inner |
| `sys_ux_client_script` | `71154b27f322f35b436ca24299152d23` | UIBM T134 Outer |
| `sys_ux_client_script` | `2105637cd6ba1f9184af1872b2f00d5e` | UIBM T134 Empty type |
| `sys_ux_screen_type` | `8214cd711076e4d9c21ecd77ceb82a39` | UIBM T134 Shared state |
| `sys_ux_app_route` | `c0bac47cad2fb4739023b3ac39416acb` | UIBM T134 Shared state |
| `sys_ux_macroponent` | `9a03872f820110c3a15a1e7e53e6d43b` | UIBM T134 Shared state default |
| `sys_ux_screen` | `e88d5ccf14b23afd86b5bc3c41f9a345` | UIBM T134 Shared state default |
| `sys_uib_screen_test_values` | `c005ee9658fba36c622595f8e88ddcab` |  |
| `sys_ux_client_script` | `6d562584c39552f11dec686e86c03d98` | UIBM T134 Set shared |
| `sys_ux_screen_type` | `bd1324eb8d73893c9feda49c0f3f10b6` | UIBM T134 Viewport keys |
| `sys_ux_app_route` | `16880c7eef216d88debf04740e80123e` | UIBM T134 Viewport keys |
| `sys_ux_macroponent` | `f4246fefc59e860f2837d52be6e7b0b3` | UIBM T134 Viewport keys default |
| `sys_ux_screen` | `352475c47004712539f41f08efd725f9` | UIBM T134 Viewport keys default |
| `sys_uib_screen_test_values` | `2c9729af402ed6e37996019936ecf265` |  |
| `sys_ux_client_script` | `a9a08ea9b126f6d3bfebf7149eedb1c2` | UIBM T134 Route init |
| `sys_ux_client_script` | `b304b1b8172a2d89d014aaeff2106cf5` | UIBM T134 Load completed |
| `sys_ux_client_script` | `8174b3bd9e29655b1cf4f9362045c520` | UIBM T134 Ready |
| `sys_ux_screen_type` | `1badfe72e696818d48a1d206a5cb99fe` | UIBM T134 Viewport sub |
| `sys_ux_app_route` | `2c37da080130779eb9d047bbf68b7d14` | UIBM T134 Viewport sub |
| `sys_ux_macroponent` | `22bebb9c5755a922917a987f88a3edf8` | UIBM T134 Viewport sub default |
| `sys_ux_screen` | `91538c60314eb7a9a56633287956ecea` | UIBM T134 Viewport sub default |
| `sys_uib_screen_test_values` | `4e80ebeac3dd0336f242a396000cc9a5` |  |
| `sys_ux_screen_type` | `cf6f0fec6de092722adf6e0d8ec3e00e` | UIBM T134 Viewport sub 2 |
| `sys_ux_app_route` | `3b43d371e7d1ce36f5d38ba0a144e0c5` | UIBM T134 Viewport sub 2 |
| `sys_ux_macroponent` | `84daac317995229628f39251f945f73f` | UIBM T134 Viewport sub 2 default |
| `sys_ux_screen` | `d0142c792effcc89dc848477cebfa736` | UIBM T134 Viewport sub 2 default |
| `sys_uib_screen_test_values` | `6df2c4dd2377e2ae18f8063ff49a5838` |  |
| `sys_ux_screen_type` | `eda81207941a3ff4ba761f4d7ef4f9de` | UIBM T134 State persistence |
| `sys_ux_app_route` | `5ddb8e45cafa0527194cd9fb94d25532` | UIBM T134 State persistence |
| `sys_ux_macroponent` | `5fe904603afe85eff0eb08a075fc1884` | UIBM T134 State persistence default |
| `sys_ux_screen` | `ff9a48e2e2d97a93c37b0bbf3f204ff1` | UIBM T134 State persistence default |
| `sys_uib_screen_test_values` | `47fc95a084ce63e8b80d94be05cf3148` |  |
| `sys_ux_client_script` | `ab085be8ebfc1c17d8fd71c8c03ff275` | UIBM T134 Count |
