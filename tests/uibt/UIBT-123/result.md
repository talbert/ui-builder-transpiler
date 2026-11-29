# UIBT-123 Presets written by hand

**Status: PASS**, at the first try. Letters run: Q, R, B. I not run.

## What was written
- Two own `sys_ux_component_preset` rows:
  - "UIBM T123 Two controllers": `component` = Heading, `controller` empty, `controller_dependencies` = two Form controllers with the `depKey` values `rec_a` and `rec_b`; `properties.label` = `CONCAT("A=", DATA_OUTPUT_BINDING [rec_a, form, header, primaryItem, displayValue], " | B=", the same for rec_b)`.
  - "UIBM T123 Button with event": `component` = Button, `controller` = Form controller, `properties.label` = `CONCAT("Preset button for ", DATA_OUTPUT_BINDING [inputs, inputTable])`, `event_handlers` = one click mapping with an `EVENT` target (`targetId` `uibm_t123_preset_target`) that adds an alert.
- Page `t123` (a new page in the form of UIBT-44; the page of UIBT-44 was not changed): two Form controllers in `data`, `record` (INC0000002) and `record2` (incident 0c67...). Nodes:
  - `title_plain`: stock preset "Record title", `propertyValues` `{}`.
  - `title_override`: the same preset and `propertyValues` `{"label": literal, "level": "3"}`.
  - `two_ctrl`: `preset` = `{"controllerDependencyMap":{"rec_a":"record","rec_b":"record2"},"disabledEventTargetIds":[],"id":"<two controllers>"}`; `two_ctrl_swapped`: the map the other way round.
  - `btn_on`: `preset` = `{"controllerElementId":"record","disabledEventTargetIds":[],"id":"<button preset>"}`; `btn_off`: the same with `disabledEventTargetIds` = `["uibm_t123_preset_target"]`.

## What the runtime showed
- `title_plain`: "Network file shares access issue", level 1 (the preset values).
- `title_override`: "UIBM T123 node value of label", level 3. A key in `propertyValues` wins over the preset value.
- `two_ctrl`: "A=Network file shares access issue | B=UIBM T56 test incident". `two_ctrl_swapped`: the two texts change places. So the node maps each `depKey` to a data `elementId` with `preset.controllerDependencyMap`, and the first address part in the preset is the `depKey`.
- Both buttons read "Preset button for incident": in a preset with one controller the address has no controller part, and `preset.controllerElementId` names the data element.
- Click on `btn_on`: the alert "UIBM T123 preset handler ran". Click on `btn_off`: no alert. `disabledEventTargetIds` stops the target.

## UI Builder (B)
Opens with no repair prompt. Tree: Body > Heading 1, Title plain, Title override, Two controllers, Two controllers swapped, Preset button on, Preset button off. Nothing written on open.

## Deviations from the monograph
None. Addition for ch08 8.5.2: the stock two-controller preset "Compose with modeless dialog experience" is used the same way on real pages (`controllerDependencyMap` with equal names on both sides).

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
| `sys_ux_component_preset` | `aaeac5a4c0f707043cae13afe4c76399` | UIBM T123 Two controllers |
| `sys_ux_component_preset` | `b207942493fd3f449c661d9044d65bda` | UIBM T123 Button with event |
| `sys_ux_screen_type` | `7484d655a5de45846d5d39058affd16c` | UIBM T123 Presets by hand |
| `sys_ux_app_route` | `f03750bd6a595497023bf65cf91b3616` | UIBM T123 Presets by hand |
| `sys_ux_macroponent` | `633afa4de028c8f78771d9a0b4d4e0f1` | UIBM T123 Presets by hand default |
| `sys_ux_screen` | `210d996399825fa503911865af99e046` | UIBM T123 Presets by hand default |
| `sys_uib_screen_test_values` | `eea5439027883bbbadee943baedc704d` |  |
