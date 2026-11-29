# UIBT-124 Nested repeaters

**Status: PASS**, at the first try. Letters run: Q, R, B. I not run.

## What was written
Page `t124`. Client state `groups` = `[{"name":"G1","items":[{"t":"a"},{"t":"b"}]},{"name":"G2","items":[{"t":"c"}]}]`. Outer `REPEATER` with `repeatWith` = `STATE_BINDING groups`. Its children: a heading and an inner `REPEATER` whose `repeatWith` is `{"type":"REPEATER_ITEM_BINDING","binding":{"address":["items"],"category":"value"}}`. The inner heading joins five item bindings: `index` (category `index`, empty address), `["t"]` category `value`, `["value","name"]` category `parent`, `["index"]` category `parent`, `["name"]` category `parent`.

## What the runtime showed
```
outer[0]=G1
  inner[0]=a | parent value.name=G1 | parent index=0 | parent name (no value part)=
  inner[1]=b | parent value.name=G1 | parent index=0 | parent name (no value part)=
outer[1]=G2
  inner[0]=c | parent value.name=G2 | parent index=1 | parent name (no value part)=
```
- Inside the inner repeater the categories `value` and `index` mean the inner item.
- The category `parent` reads the item of the outer repeater. Its address starts with `value` (then the field) or is `index`. An address with no `value` part gives nothing.

## UI Builder (B)
Opens with no repair prompt. Tree: Body > Heading 1, Repeater outer > Outer heading, Repeater inner > Inner heading. Nothing written on open.

## Deviations from the monograph
None. ch04 4.3.2 and ch07 7.11.4: the reading of `parent` is now proven, with the stored form of the inner `repeatWith`.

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
| `sys_ux_screen_type` | `b54becb61cb107c29a8cc993cd6ae0c8` | UIBM T124 Nested repeaters |
| `sys_ux_app_route` | `7e170f0f223da8cb3eef1a7d3d7c8f77` | UIBM T124 Nested repeaters |
| `sys_ux_macroponent` | `ecf3ab4b834384a9511398ce8a8e5dbc` | UIBM T124 Nested repeaters default |
| `sys_ux_screen` | `d694e59fe3b9f4ca367a735c488db819` | UIBM T124 Nested repeaters default |
| `sys_uib_screen_test_values` | `15e1750784b5558f052ad073513993c8` |  |
