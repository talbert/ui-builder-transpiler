# UIBT-05

**Status: PASS.** Feature: required URL parameters `table,sysId`, one optional parameter `extra`, matching `props`.

## What was written
- `sys_ux_app_route`: `route_type` = `record`, `fields` = `table,sysId`, `optional_parameters` = `extra`.
- `sys_ux_macroponent.props`: three entries in the shape of the store page "Split": `{"defaultValue":"","description":"","disabled":false,"fieldType":"string","label":"Table","mandatory":false,"name":"table","readOnly":true,"selectable":false,"typeMetadata":null,"valueType":"string"}` (and `sysId`, `extra`).
- One Heading whose `label` is a `CLIENT_TRANSFORM` / `CONCAT` of literals and three `{"type":"CONTEXT_BINDING","binding":{"address":["table"],"category":"props"}}` values.

## Letters
- Q: ran. All fields equal, except that the insert re-serialised `sys_ux_macroponent.composition` (keys sorted by name; same content).
- R: ran.
  - `/now/uibm-t05/record/problem/abc123` -> H1 "T05 default table=problem sysId=abc123 extra=".
  - `/now/uibm-t05/record/problem/abc123/params/extra/hello` -> H1 "T05 default table=problem sysId=abc123 extra=hello".
- N: ran. `/now/uibm-t05/record/problem` (no `sysId`) and `/now/uibm-t05/record` -> "Page not found", title "Not found | UIBM T05 URL Params | ServiceNow".
- B: ran. Experience page lists "UIBM T05 Record (2)", URL path `/record/{table}/{sysId}`, type "Record". The editor opens with no repair prompt, shows "Test values (3)" with a warning icon and "Missing test values for URL parameters" on the stage; content tree Body > Heading 1. Nothing written on open.
- I: not run.

## Deviations from the chapter
- 18.6.3 says each parameter "appears again as an entry of `sys_ux_macroponent.props`" but prints no entry. The 11-key shape above works (with `readOnly` true, `mandatory` false for all three).
- The optional parameter goes in the URL as `/params/<name>/<value>` after the required parts.
- New on 30.1.12: the Table API insert rewrites `composition` with sorted keys (see the batch notes).

## Fields the instance changed on insert
`sys_ux_macroponent.composition`: text only (key order).

## How it was written

Written on 2026-11-27 (Denver) on dev435256 as `admin`, UI Builder 30.1.12. Writes: Table API from a classic page tab.
Recipe: `../_batch-A-experience/helpers.js` + the lines for this test in `../_batch-A-experience/writes.js` (the helper builds the exact JSON bodies; sys_ids are random per run).
Rows as stored: the `rows-*.json` files in this folder (read with `now-sdk query -a pdi`). Checks I and F: see "Letters".
Route ACL pair (`sys_security_acl` + `sys_security_acl_role`): not created (brief rule). UI Builder shows "Roles: No roles found". Only `admin` opened the pages.

## sys_ids created

| Table | sys_id | Name |
|---|---|---|
| `sys_ux_page_registry` | `86f910e9b834bdd0f39f37bce467cb4a` | UIBM T05 URL Params |
| `sys_ux_app_config` | `a7a839c4c3e076f17c7be4a82181ed46` | UIBM T05 URL Params |
| `sys_ux_page_property` | `14d726a6e23342f359811d9df8460f24` | chrome_footer |
| `sys_ux_page_property` | `7dadf9c06037b9a1c3f93d1e66f0eff2` | chrome_header |
| `sys_ux_app_route` | `b55197f2cb31f28b6e8fae9ca98fa64d` | UIBM T05 Record |
| `sys_ux_screen_type` | `21b7428564f67fd82ca00ef7e386395a` | UIBM T05 Record |
| `sys_ux_screen` | `503da75093f0ab374fa80bc76eb4cf49` | UIBM T06 Record incident |
| `sys_ux_screen` | `7f39a06fd0da9c6398036614deba41c5` | UIBM T05 Record default |
| `sys_ux_macroponent` | `188e7cc684e1762cdadd3365555903be` | UIBM T05 Record default |
| `sys_ux_macroponent` | `2a798fc07288f9aaef90f7db27abe39b` | UIBM T06 Record incident |
| `sys_uib_screen_test_values` | `72ea08399104038f9d9665ec327afbe8` |  |
| `sys_uib_screen_test_values` | `75b0759de93aae8ac190827c9db981d0` |  |
