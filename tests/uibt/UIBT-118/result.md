# UIBT-118 Responsive rules by hand

**Status: PASS.** Letters run: Q, R, B (page `t118b`). I not run.

## What was written
- `t118a`: `form_factors` = `{}`. Layout 3.1.0, default flex row, one `layout.queries` entry with `queryId` `now_small`. Three headings whose `label` is a `CLIENT_RESPONSIVE_QUERY`: A = default / `now_medium` / `now_small` (in that order); C = the same with the two queries in the other order; B = default `CONCAT("B=default+", STATE_BINDING wide)` and `now_small` `CONCAT("B=small+", STATE_BINDING narrow)`.
- `t118b`: `form_factors` = `{"custom_ff_1":{"max-width":700,"reference":"page"},"custom_ff_2":{"max-width":700,"reference":"macroponent"},"custom_ff_3":{"min-width":1000,"reference":"macroponent"},"custom_ff_4":{"max-width":700}}`. One heading per form factor.
- `t118c`: `sys_ux_macroponent.disable_auto_reflow` = false, `sys_ux_screen.disable_auto_reflow` = false, `form_factors` `{}`, layout 3.1.0 with no `queries` key, default flex row; a Container whose `overrides.layout` is a flex row with `"disableAutoReflow": false`. `t118d`: the same with all three flags true.

## What the runtime showed (width = `innerWidth` of the iframe window, equal to the width of the page element)
| Value | Switch |
|---|---|
| `now_medium` | matches at 1280 px and below; 1281 px gives the default |
| `now_small` | matches at 500 px and below; 501 px gives `now_medium` |
| Both built-in ids match | the `now_small` value wins, in both orders of `queries[]` |
| Binding inside `CLIENT_RESPONSIVE_QUERY` | works: "B=default+stateWide" above 500 px, "B=small+stateNarrow" at 500 px and below |
| `"reference":"macroponent"`, `max-width` 700 | matches at 700 px and below |
| `"reference":"page"`, `max-width` 700 | matches at 700 px and below |
| Window 1198 px, page element forced to 600 px by a style in the test tab | the `macroponent` value switches; the `page` value stays at the default. So `macroponent` measures the page element and `page` measures the browser window |
| No `reference` key | never matches (default at every width from 400 to 1800) |
| `min-width` 1000 | never matches |
| `t118c` (flags false, no `queries`) | auto reflow works: the page row and the Container row become columns at 640 px and below (row again at 641 px). This is the width of the platform rule "Default rule for Page" |
| `t118d` (flags true) | rows stay rows down to 300 px |

## UI Builder (B)
`t118b` opens with no repair prompt; tree Body > four headings. Save not pressed.

## Not done
The three flags of `t118c` / `t118d` were always set together. Which one of them turns the reflow off was not split.

## Deviations from the monograph
None. New facts for ch04 4.12.4: exact edges 1280 and 500; `page` is a working second value of `reference`; an entry with no `reference` or with only `min-width` never matches.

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
| `sys_ux_screen_type` | `c0c14a441333d532a21ee0a2e2cb6c6a` | UIBM T118 Built-in query ids |
| `sys_ux_app_route` | `184f7c336ceffe6fd7f62a0641905ab7` | UIBM T118 Built-in query ids |
| `sys_ux_macroponent` | `21f0b61bfe80a2744c9eb6c00d0578d0` | UIBM T118 Built-in query ids default |
| `sys_ux_screen` | `3b92bcfe4d094934af96420ff2624ab3` | UIBM T118 Built-in query ids default |
| `sys_uib_screen_test_values` | `5ba1750221571ad2341cbe0258f0c32f` |  |
| `sys_ux_screen_type` | `87300fced8f5c9cda17bc05c4d2daa90` | UIBM T118 Reference page |
| `sys_ux_app_route` | `b2dac3f3fd4026838364d6a048c5f58a` | UIBM T118 Reference page |
| `sys_ux_macroponent` | `7f8745122dae88b36344ecac7f64b4ad` | UIBM T118 Reference page default |
| `sys_ux_screen` | `d418a59c1cb14da2a9fa435f5a89670a` | UIBM T118 Reference page default |
| `sys_uib_screen_test_values` | `ab38d44d36982b5d91b9e80fd5021a1f` |  |
| `sys_ux_screen_type` | `28e954315f7c2fec575fa4bb6dc17783` | UIBM T118 Auto reflow on no queries |
| `sys_ux_app_route` | `6a3ff4a05e98618cf28dfdd2a70eac9d` | UIBM T118 Auto reflow on no queries |
| `sys_ux_macroponent` | `65046162680a6f3d229267d3e2f3a1e5` | UIBM T118 Auto reflow on no queries default |
| `sys_ux_screen` | `837f314df72f6c29abb82cc48de8f50d` | UIBM T118 Auto reflow on no queries default |
| `sys_uib_screen_test_values` | `f4c88af81d1adb8da3ab14bac0ae489f` |  |
| `sys_ux_screen_type` | `4bcb5b8294252a54c5fc722663d5294b` | UIBM T118 Auto reflow off no queries |
| `sys_ux_app_route` | `04524d81bef5f22e03df1283ef4f9c2c` | UIBM T118 Auto reflow off no queries |
| `sys_ux_macroponent` | `daf1acc13ec5dbc5660c1595ddec0a29` | UIBM T118 Auto reflow off no queries default |
| `sys_ux_screen` | `56f5cfafde483255ab70a471cdc4008e` | UIBM T118 Auto reflow off no queries default |
| `sys_uib_screen_test_values` | `a5a5cad47691e787c7321ec84a860503` |  |
