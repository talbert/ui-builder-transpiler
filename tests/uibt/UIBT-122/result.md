# UIBT-122 Context values and root component config

**Status: PARTIAL** (the impersonation part was not run: the brief forbids impersonation). Letters run: Q, R. I not run.

## What was written
- `t122`: headings with `CONTEXT_BINDING` values of category `app` (`appId`, `headerConfigId`, `highlightedValueConfigId`, `routeParentTables`) and `session` (`user.sys_id`, `user.firstName`); a page-ready script that writes `api.context` to a client state parameter.
- Four pages for the root properties. `sys_ux_macroponent.root_component_config` / `sys_ux_screen.macroponent_config`:
  - `t122a`: `{"label":"LABEL FROM PAGE","bare":false,"headerLevel":"3"}` / the seven literals with `label` "LABEL FROM SCREEN", `bare` false.
  - `t122b`: the same page value / only `{"scrollable": literal "y"}`.
  - `t122c`: typed values `{"label":{"type":"JSON_LITERAL","value":"TYPED LABEL FROM PAGE"},"bare":{...false}}` / only `scrollable`.
  - `t122d`: empty / the seven literals with `label` "LABEL FROM SCREEN", `bare` false.

## What the runtime showed
- `appId` = the sys_id of the `sys_ux_page_registry` row. `headerConfigId`, `highlightedValueConfigId` and `routeParentTables` are empty. `api.context.app` has exactly the keys `chrome_header`, `chrome_footer`, `appId`: the two page property rows of the experience plus `appId`. So the shell supplies only `appId`; the other three exist only when the experience has page properties of those names.
- `api.context` has the keys `props`, `app`, `session`, `deviceInfo`, `sysprops`. `api.context.props` holds the root values of the screen (`label`, `bare`, `scrollable`, `headerLevel`, ...) and `nowMacroponentSysId`.
- `session` has `isLoggedIn`, `user`, `properties`, `userPrefs`. `session.user` has 29 keys, among them `sys_id`, `firstName`, `userName`, `roles`, `isImpersonating` (false), `canImpersonate` (true), `impersonatingUserId` (null), `elevatedRoles`.
- Root properties (read from the element `now-uxf-page` and from the visible H1):

| Page | `label` shown | `bare` | Reading |
|---|---|---|---|
| `t122a` | LABEL FROM PAGE | false | the page value wins over the screen value |
| `t122b` | LABEL FROM PAGE | false | the page value is used when the screen has no key |
| `t122c` | TYPED LABEL FROM PAGE | false | a typed value works in `root_component_config` too |
| `t122d` | LABEL FROM SCREEN | false | the screen value is used when the page has none |

## Deviations from the monograph
- ch04 4.13.2: `root_component_config` of the page wins over `sys_ux_screen.macroponent_config`, key by key. Plain values and typed values both work.
- ch17c F-WSP-295: the key is `session.user.isImpersonating` (with `impersonatingUserId`). Its value during impersonation was not read.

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
| `sys_ux_screen_type` | `54192a77577872171d7479e29ca62d35` | UIBM T122 Context values |
| `sys_ux_app_route` | `8a029b6d713bb9be42c2026ebea2e38d` | UIBM T122 Context values |
| `sys_ux_macroponent` | `a55c4069d9c6582589fc3947edc5b42d` | UIBM T122 Context values default |
| `sys_ux_screen` | `f49ebc0d1c6d0f33b3fccfaf049ed8d5` | UIBM T122 Context values default |
| `sys_uib_screen_test_values` | `0d9c8a048ba72f98f94b32a38a3b87dc` |  |
| `sys_ux_client_script` | `d74db419afa3de2a2e1cecb8de2a065e` | UIBM T122 Dump context |
| `sys_ux_screen_type` | `8d5f5a01df1ecaf8d4a033c79593db71` | UIBM T122 Root config both |
| `sys_ux_app_route` | `6c841250ec48fad23effa908d1510078` | UIBM T122 Root config both |
| `sys_ux_macroponent` | `f938ee4429c0d51640c32a59124b4934` | UIBM T122 Root config both default |
| `sys_ux_screen` | `d63c83d7035de79419c4cf73b4c12393` | UIBM T122 Root config both default |
| `sys_uib_screen_test_values` | `7cd455353bd9f89dfdd83a17557b0d5f` |  |
| `sys_ux_screen_type` | `b49d17d96959076a1e3536c9a80f043b` | UIBM T122 Root config page only |
| `sys_ux_app_route` | `91292c042b5408201633c44bba510db3` | UIBM T122 Root config page only |
| `sys_ux_macroponent` | `a868c8e44b6071edd64c8f9aac8461fe` | UIBM T122 Root config page only default |
| `sys_ux_screen` | `28da96f94a5f2525c0a33e9d41435c5c` | UIBM T122 Root config page only default |
| `sys_uib_screen_test_values` | `3f1f80d40113bb8b2c74664175c1c87f` |  |
| `sys_ux_screen_type` | `23d4d14dfecd5d0c1543083dbea6170a` | UIBM T122 Root config page typed |
| `sys_ux_app_route` | `d6b0355b2a6ea9b2ac22280e7e1adca0` | UIBM T122 Root config page typed |
| `sys_ux_macroponent` | `5c5d9182d70f5e0c30dccb7e7cd81fb3` | UIBM T122 Root config page typed default |
| `sys_ux_screen` | `4c11d3da2cd81444c7aafc9dd883c738` | UIBM T122 Root config page typed default |
| `sys_uib_screen_test_values` | `69e3b092766276b59709b1970f29b256` |  |
| `sys_ux_screen_type` | `0b4d83d17d51bddaa78d6b4c15a3cd5b` | UIBM T122 Root config screen only |
| `sys_ux_app_route` | `33ff777496bc71f7011a9a3608591e0c` | UIBM T122 Root config screen only |
| `sys_ux_macroponent` | `430125f704eb6777375727585827cda3` | UIBM T122 Root config screen only default |
| `sys_ux_screen` | `eedbc61f1ff8a06c2db5461367620a88` | UIBM T122 Root config screen only default |
| `sys_uib_screen_test_values` | `2713f93952fc4d19cbec3c11621af0c4` |  |
