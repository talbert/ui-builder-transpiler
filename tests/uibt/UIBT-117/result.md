# UIBT-117 Viewports, sub pages and app-level routes

**Status: PARTIAL** (five of six points settled; the modal viewport of point 4 did not open). Letters run: Q, R, B (parent page). I not run.

## What was written
- Parent page `p` ("UIBM T117 Parent"): three buttons and a plain viewport `viewport_1` (`pageCollectionMode` false); four buttons and a viewport `viewport_pc` (`pageCollectionMode` true, `extensionPoints` = `[{"controllerDependencyMap":{},"name":"UIBM T117 Collection","sysId":"<extension point>"}]`); three buttons and a legacy Viewport Modal node `modal_vp` (`definition.id` 61c315e9ccb8970546c30f3e2da41a32, `defaultRoute` = `uibm_t117_nosuch`).
- Each button has an `EVENT` target `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED` (sys_id f49aa75023071010b1e3c50947bf65de) with a `JSON_LITERAL` payload `{"viewportElementId","route","fields","params"}`.
- Sub-pages of `viewport_1` (route `parent_macroponent` = the parent page, `parent_macroponent_composition_element_id` = `viewport_1`):
  - `suba`: `sys_ux_screen.parent_macroponent` = the parent PAGE. This is the form UI Builder writes (test B1-15). It holds a second viewport `viewport_a` and a button that loads `subb`.
  - `subb`: route and screen parent = the page of `suba`, element `viewport_a` (second level).
  - `subc`: `optional_parameters` = `word`, one `props` entry `word`, a heading that shows the parameter.
  - `subd`: `sys_ux_screen.parent_macroponent` = the app shell. This is the hand-made form of test UIBT-12.
  - `msub`: element `modal_vp`.
- One `sys_ux_extension_point` "UIBM T117 Collection" (`type` `viewport`, `app_shell` = UXR Base Experience Shell, `controller_dependencies` `[]`) and four pages of category `sub_page` (route and screen with empty `app_config`, parent = that shell): `pcboth` (both `extension_point` fields set), `pcmp` (only `sys_ux_macroponent.extension_point`), `pcroute` (only `sys_ux_app_route.extension_point`), `pcnone` (neither).
- In the experience "UIBM T50 Workspace" (its `table=problem` record variant is the copy of the Global "Record" page with the viewport `contextual_sidebar`, test UIBT-64): two sidebar routes with `parent_macroponent_composition_element_id` = `contextual_sidebar` and an icon. `uibm-t117-sb1` has an empty `parent_macroponent` on the route and on the screen. `uibm-t117-sb2` names a sys_id that no `sys_ux_macroponent` row has (like the two SOW routes).

## What the runtime showed
| Point | Result |
|---|---|
| 1, 2. Which collection pages load | `pcboth` and `pcroute` load into `viewport_pc`. `pcmp` and `pcnone` do not: the viewport keeps its content and nothing is logged. So `sys_ux_app_route.extension_point` decides. `sys_ux_macroponent.extension_point` is not needed and is not enough. Checked three times in different click orders. |
| 3. Viewport inside a sub-page | Works. Element tree: parent page > viewport > page of `suba` > viewport > page of `subb`. Both headings show. |
| 4. Modal viewport, `defaultRoute` that no route has | Not settled. The Viewport Modal did not open in two hand-made forms: (a) a direct `EVENT` target `sn_canvas_core.MODAL_SELECTED` with `viewportElementId` `modal_vp`; (b) the node properties `bare`, `contents`, `displayOptions` bound to client state and a script that sets `contents` = `{route, fields, params}` (the way of the shipped "Record Modal" scripts). No modal, no console error, for the routes `msub`, `uibm_t117_nosuch` and an empty route. One fact was read: the component "Viewport Modal" has no property `defaultRoute` in `sys_ux_macroponent.props` (its props are `size`, `disableDismiss`, `enableResizable`, four `resizable...` values, `contents`, `displayOptions`, `bare`). |
| 5. Route with no parent page and element `contextual_sidebar` | No tab. `/now/uibm-t50/record/problem/-1` shows only the tab "UIBM T64 Sidebar" (its route names the page). Neither `uibm-t117-sb1` (empty parent) nor `uibm-t117-sb2` (parent sys_id that does not exist) adds a tab. |
| 6. Sub-page with `optional_parameters` | Works. The load handler with `params` `{"word":"fromhandler"}` shows "word=[fromhandler]". |

## The two forms of `sys_ux_screen.parent_macroponent` (extra check)
- Both forms load into the viewport with the same handler: `suba` (screen parent = parent page, the UI Builder form) and `subd` (screen parent = app shell, the form of UIBT-12). No difference was seen at runtime. The route decides: `sys_ux_app_route.parent_macroponent` and the element id.
- The sub-pages that UI Builder itself made (test B1-15, experience "UIBM S10 Layout") were loaded into `viewport_2` of `/now/uibm-s10/b15` too. The page has no load handler, and the rows were not changed. The test tab called `dispatch('MACROPONENT_VIEWPORT_LOAD_REQUESTED', {viewportElementId:'viewport_2', route:'sub1', fields:null, params:null})` on the viewport element. The page of `sub1`, then of `sub2`, appeared inside the viewport. Both are empty pages, and an empty page shows "No content available."
- The URL form `/now/<path>/<parent route>/sub/<child route>` is NOT a viewport load. Seen on `/now/uibm-t117/p/sub/suba`, `/now/uibm-s10/b15/sub/sub2` and `/now/uibm-t12/home/sub/child`: the Workspace App Shell draws the child page as its own full-size screen (a sub-tab of the parent), and the parent page is in the DOM with a size of 0 by 0. On UIBT-12 the child is there twice: once as the screen, once inside the hidden parent (its page-ready handler loads it).
- A sub-page route is also a top-level URL: `/now/uibm-t117/suba` and `/now/uibm-t117/subc/params/word/direct` open the sub-page alone ("word=[direct]"). `/now/uibm-t117/p/sub/subc/params/word/fromurl` gives "word=[fromurl]". A collection page is not: `/now/uibm-t117/pcboth` gives "Page not found" (its route has no `app_config`).

## UI Builder (B)
The parent page opens with no repair prompt. Content tree: Body > Heading 1, the buttons, Viewport 1, Viewport page collection. The legacy Viewport Modal node is not in the tree. Save was not pressed.

## Deviations from the monograph
- ch18 18.6.2 (text of UIBT-12) and ch07 7.12.1: "the URL form `<parent route>/sub/<child route>` loads a nested page with no handler" is wrong as a statement about viewports. It opens the child as a sub-tab screen of the shell; the parent is hidden.
- ch04 4.14.4: at runtime only `sys_ux_app_route.extension_point` is needed for a page of a page collection.
- ch09 9.6.10 and ch02 2.10.2: a route with an empty or a dangling `parent_macroponent` adds no tab. On this instance the SOW routes `collaborate` and `requestor-info` (and their screens) store the parent `fc319b36537030102d05ddeeff7b12bd`, which is in no `sys_ux_macroponent` row; they are not "app-level" routes with an empty parent.

## Changes after the first write
The parent page and `suba` were sent a second time (PATCH): the modal node got the state bindings and a script "UIBM T117 Open modal"; `suba` got the button "Load subb". `records.json` holds the final bodies.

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
| `sys_ux_extension_point` | `7051a6a63edc5bf024dd0b24d9e09b11` | UIBM T117 Collection |
| `sys_ux_screen_type` | `3e139a10abf46e6bc2d4450f88dbec9e` | UIBM T117 Parent |
| `sys_ux_app_route` | `8e5f67428263b72dde3b907f8fe5d266` | UIBM T117 Parent |
| `sys_ux_macroponent` | `d5473b14599a87171511d0253af0a154` | UIBM T117 Parent default |
| `sys_ux_screen` | `3d1ef92fd8cb310cda0074d257aff621` | UIBM T117 Parent default |
| `sys_uib_screen_test_values` | `612f0b85fc75985cd401b0038f0fdfab` |  |
| `sys_ux_client_script` | `f8db7a697bde56060c570579d46aaa84` | UIBM T117 Open modal |
| `sys_ux_screen_type` | `98f84cbf0b9683b3e4dc272097cf19be` | UIBM T117 Sub A |
| `sys_ux_app_route` | `7cda9b9f45208f28a168dec83dd9aa39` | UIBM T117 Sub A |
| `sys_ux_macroponent` | `545af82afe4dc828dd6336e3679f759b` | UIBM T117 Sub A default |
| `sys_ux_screen` | `4ec4cc36db388a4c87f81750b1ba6bf5` | UIBM T117 Sub A default |
| `sys_uib_screen_test_values` | `6ed8f67b96e9f3374ea86ee920b0430e` |  |
| `sys_ux_screen_type` | `92b28f7ac607e64227a4741b102af4af` | UIBM T117 Sub B nested |
| `sys_ux_app_route` | `a8f207dad5b4fda7b5fedd22a9b122ac` | UIBM T117 Sub B nested |
| `sys_ux_macroponent` | `2226f0f22faea7d609521844988856f6` | UIBM T117 Sub B nested default |
| `sys_ux_screen` | `ffa22f1fa908ea65de9c2878aa96d552` | UIBM T117 Sub B nested default |
| `sys_uib_screen_test_values` | `6e3c2b451180c236d2a586d1e82643f1` |  |
| `sys_ux_screen_type` | `52cf86aa08f091290016cde95131fb62` | UIBM T117 Sub C optional parameter |
| `sys_ux_app_route` | `eeb2c2834808280dcbbee3103efba3bd` | UIBM T117 Sub C optional parameter |
| `sys_ux_macroponent` | `280d04f9f3d35dfb33427c17a6d52d78` | UIBM T117 Sub C optional parameter default |
| `sys_ux_screen` | `76b0828d5403f7e708aa840bbd385672` | UIBM T117 Sub C optional parameter default |
| `sys_uib_screen_test_values` | `28692821353c7c578dab0e145b9ece67` |  |
| `sys_ux_screen_type` | `c6831950e965f60242d819e308fe549f` | UIBM T117 Sub D shell parent |
| `sys_ux_app_route` | `965fa29fa0f0f876e3fb80fd94a75d42` | UIBM T117 Sub D shell parent |
| `sys_ux_macroponent` | `57c72af8c027508f685e21909832a010` | UIBM T117 Sub D shell parent default |
| `sys_ux_screen` | `1a56535224835a4006c7d784401d20df` | UIBM T117 Sub D shell parent default |
| `sys_uib_screen_test_values` | `726fac6e24b88bdd4d9a29abf4db494e` |  |
| `sys_ux_screen_type` | `2503da61e87123f5f103878fd45f7fa8` | UIBM T117 Modal sub |
| `sys_ux_app_route` | `76bc9a2de0fcd54e2e75817cfc197caa` | UIBM T117 Modal sub |
| `sys_ux_macroponent` | `dae11e592223c585c10d268312b04a0e` | UIBM T117 Modal sub default |
| `sys_ux_screen` | `cf0be2c2e28e75b24c69a0170bd7ff60` | UIBM T117 Modal sub default |
| `sys_uib_screen_test_values` | `9a930bba801fa40788b3ceb7f394406c` |  |
| `sys_ux_screen_type` | `38829ecb880c90aa0dc4deedf04b50d8` | UIBM T117 Collection page pcboth |
| `sys_ux_app_route` | `ef02aee52df4715d8ffdfc450bd2e65b` | UIBM T117 Collection page pcboth |
| `sys_ux_macroponent` | `f6d24982812a188106dece5c91f0b47f` | UIBM T117 Collection page pcboth default |
| `sys_ux_screen` | `3fa8a8892453940271155005b936acd7` | UIBM T117 Collection page pcboth default |
| `sys_uib_screen_test_values` | `6113fd01c46f696127c818bd094b3a20` |  |
| `sys_ux_screen_type` | `c305220b40f74f14962912b7769e440b` | UIBM T117 Collection page pcmp |
| `sys_ux_app_route` | `38e7441d5d9f5230c8e2a991997313cc` | UIBM T117 Collection page pcmp |
| `sys_ux_macroponent` | `f294d2df778ef1a890dfeec7b0aaab5a` | UIBM T117 Collection page pcmp default |
| `sys_ux_screen` | `79c33b9f8d49d51da90666c5df624770` | UIBM T117 Collection page pcmp default |
| `sys_uib_screen_test_values` | `5d7f67da8949ada940e1d5677dc037d6` |  |
| `sys_ux_screen_type` | `a820d686e1684c69a4439ddf6c915dbe` | UIBM T117 Collection page pcroute |
| `sys_ux_app_route` | `07f74be0342740c6d560ba7910a8b97f` | UIBM T117 Collection page pcroute |
| `sys_ux_macroponent` | `fe34ba4c2dc55d48c7e0ad5d51437312` | UIBM T117 Collection page pcroute default |
| `sys_ux_screen` | `21f4fed1b50057e46a2fe032415ee3da` | UIBM T117 Collection page pcroute default |
| `sys_uib_screen_test_values` | `3171a6756816fa2d416406c2655da5ca` |  |
| `sys_ux_screen_type` | `8c505c9225e179ce1e38d33c4debf593` | UIBM T117 Collection page pcnone |
| `sys_ux_app_route` | `95107ef17db085f7a68cc61b0fe82be3` | UIBM T117 Collection page pcnone |
| `sys_ux_macroponent` | `20c38d65986921af7187c2fb58aa411b` | UIBM T117 Collection page pcnone default |
| `sys_ux_screen` | `62a4f0f80395034f7d3b57cb40768c6f` | UIBM T117 Collection page pcnone default |
| `sys_uib_screen_test_values` | `d59749e31ac717c1da1c47d575c6ff82` |  |
| `sys_ux_screen_type` | `451d9bc302f5f31c527fe7472937fe6e` | UIBM T117 Sidebar uibm-t117-sb1 |
| `sys_ux_app_route` | `4dbb3f2bb928ec010ce2f9af740fb3be` | UIBM T117 Sidebar uibm-t117-sb1 |
| `sys_ux_macroponent` | `57cdcc7695fe8d6115dcc250f7dc37a9` | UIBM T117 Sidebar uibm-t117-sb1 default |
| `sys_ux_screen` | `99679a2a33e7106583cba57434f32938` | UIBM T117 Sidebar uibm-t117-sb1 default |
| `sys_uib_screen_test_values` | `17a20113a0e7975b16c3fadc9838fb26` |  |
| `sys_ux_screen_type` | `ceefc6b6a47a8cf1e260ab5a207b0f89` | UIBM T117 Sidebar uibm-t117-sb2 |
| `sys_ux_app_route` | `5d9851d817427dc3e91cf969f3f95d6d` | UIBM T117 Sidebar uibm-t117-sb2 |
| `sys_ux_macroponent` | `77a717259f8e77afd19c08722fb9c2da` | UIBM T117 Sidebar uibm-t117-sb2 default |
| `sys_ux_screen` | `9b1d8c96afe6f2162632c53b1716c60e` | UIBM T117 Sidebar uibm-t117-sb2 default |
| `sys_uib_screen_test_values` | `a01cb6c9572f93b4f8ccc1b624656fc5` |  |
