# UIBT-125 `{{sysIds}}` with more than one selected row

**Status: PASS.** Letters run: R. No new rows (the page of test UIBT-58b was used as it is).

## What was done
`/now/uibm-t50/uibm-t58b`, list "UIBM T58b incidents". The check boxes "Select record 1", "2" (then "3") were ticked, then More Actions > "UIBM T58b List Event". The handler of UIBT-58b writes the payload to the console.

## What the runtime showed
- Two rows: `{"sysIds":"42afc55e...,0c676380...","table":"incident","__uxfCompositionElId":"8b9908c7..."}`
- Three rows: `{"sysIds":"42afc55e...,0c676380...,58c11102...","table":"incident","__uxfCompositionElId":"8b9908c7..."}`

`sysIds` is one string: the sys_ids of the selected rows, joined with a comma and no space, in the order of the rows. It is not an array. The payload template of UIBT-58b is `{ "table": "{{table}}", "sysIds": "{{sysIds}}" }`, with the token inside quotes.

## Not covered
An update set import and a user other than `admin` (ch10 10.12.10) are still open.

## How it was run (same for the whole batch L-backlog3)
- 2026-11-28, about 15:20 to 16:00 Denver time. Instance dev435256, user `admin`, Global scope, UI Builder 30.1.12. No impersonation, no role elevation.
- Records: Table API from a classic page tab (`fetch('/api/now/table/<table>')` with `X-UserToken`). The bodies are in `records.json` of this folder, in insert order. The generator is `tests/uibt/_L-backlog3/gen.py` (sys_ids are md5 of a fixed key, so a second run gives the same ids). The records file was given to the tab through a file input, then each record was sent with POST (or PATCH when the row was there).
- Experience of the batch: "UIBM T117 L-backlog3", path `uibm-t117`, `sys_ux_app_config` 87f59e7242570d0dad62b7da243d77b9, `sys_ux_page_registry` 4aaf2e1f7f91f78670b0d517a90d120f. It is a copy of set C ("UIBM Gen C") on the Workspace App Shell, with no tab bar. Bodies: `tests/uibt/_L-backlog3/records.json`.
- Runtime checks: each page was opened in an iframe of one own classic tab. A small script in that tab read the text and the element tree through the shadow roots, clicked buttons, and changed the width of the iframe. The browser window was never resized. A width in this file is the `innerWidth` of the iframe window.
- Q: all rows were read back with `now-sdk query -a pdi` (`tests/uibt/_J-backlog1/q.py`). Result for the whole batch: every sent field came back equal, except these. JSON fields were stored again with sorted keys and an indent of four spaces (same JSON). `sys_ux_macroponent.required_translations` got `"code": ""` in each entry. `sys_ux_client_script.type` sent as an empty text came back as `default` (see UIBT-134). `sys_ux_data_broker_scriptlet` got `api_name` = `global.UIBM T129 Scriptlet` and `batch_exclude` = `false`. Read-back rows: `tests/uibt/_L-backlog3/out/readback.json`.
- Route ACL not created (brief rule). Only `admin` opened the pages. I (update set import) and F (Fluent): not run.
