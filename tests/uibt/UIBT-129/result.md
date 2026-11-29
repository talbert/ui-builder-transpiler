# UIBT-129 Stock data resources written by hand

**Status: PASS.** Letters run: Q, R, B. I not run.

## What was written
- One own `sys_ux_data_broker_scriptlet` row "UIBM T129 Scriptlet" (`props`: `text`; `script`: `function transform(input)` that returns the text in capitals and what it can see: `typeof window`, `document`, `gs`, `GlideRecord`, `scriptlet`).
- Page `t129` with nine `data` entries:
  - `lookup_dot`, `lookup_dot_desc`: "Look up multiple records" (b997a84053021010cbc2ddeeff7b1228, type `COMPOSITE`) on `incident`, `orderBy` = `caller_id.name`, `sortType` `asc` / `desc`, `returnFields` = `number,caller_id,caller_id.name`.
  - `agg_count`, `agg_group`: "Aggregation Query" (546cccd25310101024e5ddeeff7b123b, type `GRAPHQL`), `groupBy` empty / `priority`, `returnRowCount` true.
  - `gform_default`, `gform_forced`, `gform_view`: "Glide Form" (dc6e87a5232200100e4bc50947bf654b, type `CLIENT_STATE`) for INC0000002.
  - `scriptlet_1`: `{"definition":{"id":"<scriptlet>","type":"SCRIPTLET"},"inputValues":{"text": literal}}`.
  - `lookup_ctx`: look-up on `sys_user` with `encodedQuery` = `CONCAT("sys_id=", CONTEXT_BINDING session user.sys_id)`.
- Pages `t129f` and `t129v`: one Glide Form each, with `forcedViewName` = `ess` and with `view` = `ess`.

## What the runtime showed
| Resource | Output address | Value seen |
|---|---|---|
| Aggregation, no group | `@data.agg_count.output.data.GlideAggregate_Query.0.count` | 135 |
| Aggregation, grouped | `@data.agg_group.output.data.GlideAggregate_Query[n]` = `{count, groupBy:[{field, value, displayValue}]}` | 5 groups; first: count 17, priority "1 - Critical" |
| Scriptlet | `@data.scriptlet_1.output.upper` | "HELLO SCRIPTLET". `@data.scriptlet_1.upper` is empty |
| Look-up | `@data.<id>.results[n].<field>.value` / `.displayValue`, `_row_data` | as in ch05 |
| Look-up with the session binding | `@data.lookup_ctx.results.0.user_name.value` | "admin" (one row) |
| Glide Form | `@data.<id>.nowRecordFormBlob` (65 keys), `nowRecordCommonHeader` (11 keys) | see below |

- **Where the scriptlet runs: on the server, in a closed scope.** It saw `typeof window`, `document`, `gs` and `GlideRecord` = `undefined`, and `typeof scriptlet` = `function`. The error text of `window.location` was `ReferenceError: "window" is not defined.`, which is the wording of the server script engine (Rhino), not of the browser. The page load sent `POST /api/now/uxf/databroker/exec`. So a scriptlet is plain JavaScript with no Glide API, and it does not run in the browser.
- **Order by a dot-walked field works.** `asc` starts with eight rows of "Abel Tuter"; `desc` gives Taylor Vreeland, System Administrator (3), survey user (2), Sam Sorokin, Rick Berzle. The dot-walked RETURN field `caller_id.name` did not come back: each row has only the keys `number` and `caller_id`.
- **Forced view works.** One Glide Form per page: default view 4 sections and 29 fields; `forcedViewName` = `ess` 1 section and 10 fields (number, caller_id, watch_list, opened_at, closed_at, urgency, state, hold_reason, short_description, comments); `view` = `ess` the same 10 fields.
- With three Glide Form resources for one record on one page (`t129`), only the first one had output. The other two had `inputs` only.
- In a client script, `api.data.<id>` gives its values by name only: `Object.keys()` and `JSON.stringify()` return nothing for it. The values below the first level are plain objects. A client script has no `window`.

## UI Builder (B)
`t129` opens with no repair prompt. Data resources panel: Aggregation by priority, Aggregation count, Glide Form default, Glide Form forced ess, Glide Form view ess, Lookup dot-walked order, Lookup dot-walked order desc, Lookup with session binding, UIBM T129 Scriptlet 1.

## Deviations from the monograph
- ch05 5.6.8: the count is not directly under `output.data`; the full path is `output.data.GlideAggregate_Query.0.count`.
- ch05 5.4.4: the scriptlet ran on the server.
- ch05 5.6.2: "Dot-walked return fields work in newer releases" was not seen here (the hand-written `returnFields` value `caller_id.name` gave no key).

## Changes after the first write
The dump script was sent four times (a client script has no `window`; `api.data` cannot be listed). The page got nine probe headings that turned out useless (a heading label does not take an object). The two single Glide Form pages were added. `records.json` holds the final bodies.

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
| `sys_ux_data_broker_scriptlet` | `b5ec4f00b1cbecbc064acfc00f52d73d` | UIBM T129 Scriptlet |
| `sys_ux_screen_type` | `c750431fccdb3875c3fbbe0b59bdf1e3` | UIBM T129 Stock data resources |
| `sys_ux_app_route` | `fc30350284440185e82a3e26df0aef38` | UIBM T129 Stock data resources |
| `sys_ux_macroponent` | `ce060d4479d8089f0153e51c468b3cc0` | UIBM T129 Stock data resources default |
| `sys_ux_screen` | `4ec4e99b6d798f036293b5a19a067393` | UIBM T129 Stock data resources default |
| `sys_uib_screen_test_values` | `2d85effe049e43ec437fe33028495843` |  |
| `sys_ux_client_script` | `014aad3f1fa88c3ff94f0ef29419fef3` | UIBM T129 Dump data |
| `sys_ux_screen_type` | `310f1dd85e014293026bcd22b621ad19` | UIBM T129 Glide Form forced view ess |
| `sys_ux_app_route` | `a5d73d8df40c35b99c1dec867bdf5e09` | UIBM T129 Glide Form forced view ess |
| `sys_ux_macroponent` | `56f967aa43bcd0aeaeeec93912949e2f` | UIBM T129 Glide Form forced view ess default |
| `sys_ux_screen` | `30f656e8bf1b51fa412bce5a405546b9` | UIBM T129 Glide Form forced view ess default |
| `sys_uib_screen_test_values` | `befcbadbc79efea54b8e2ad27a3b8282` |  |
| `sys_ux_client_script` | `f17c741dc0db47c9d4e3d1ceb70036a5` | UIBM T129 Dump data t129f |
| `sys_ux_screen_type` | `47a980c9ba0e9bb877e76a148c1644b6` | UIBM T129 Glide Form view ess |
| `sys_ux_app_route` | `536742c2b9fb64579eb757a8f28af97a` | UIBM T129 Glide Form view ess |
| `sys_ux_macroponent` | `4f3a60d3defa8f366ad529762ec50d6b` | UIBM T129 Glide Form view ess default |
| `sys_ux_screen` | `a0b7580284fa9fe3d3f7340690586f0f` | UIBM T129 Glide Form view ess default |
| `sys_uib_screen_test_values` | `72a76f699d757568a4cf12e854e0df23` |  |
| `sys_ux_client_script` | `d542033f8e06267dff992a5634321e70` | UIBM T129 Dump data t129v |
