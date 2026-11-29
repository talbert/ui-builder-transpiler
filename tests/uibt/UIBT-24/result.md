# UIBT-24: Set client state from an event

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: Q, R, B ran. I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: screen_type bbda1a201ce0c0c998fe57d47e900e71, route 578f33d011f606ccb3b86540256aad84, macroponent b6f726426f40d89ba965e3b2b33bbffd, screen b357d9e863be4358735e565b0960bb3b, test values b006c10d18536cf6e15811c05ff28381.

## Runtime (check R)
`/now/uibm-tb1/t24` starts with "Value: start". "Set literal" gives "Value: literal" (`JSON_LITERAL` payload). "Set map" gives "Value: from-map" (`MAP_CONTAINER` with a `STATE_BINDING` value). "Set script" gives "Value: script-from-map" (`CLIENT_TRANSFORM_SCRIPT` with inline `evaluateEvent`). No console error.

## UI Builder (check B)
Opens with no repair prompt. Each button shows "Button clicked" > "Set client state parameter". The map handler opens in Form mode with name `val` and the value pill `other`. The script handler opens in Script mode with our `evaluateEvent` code. Open wrote nothing.

## Deviations from the chapter and new facts
- Chapter 4 (EVENT target) says that with the script form the target has the code a second time in `clientTransformScript`. We sent no `clientTransformScript` key at all, and the handler ran and opened in the editor. Real rows on the instance (event `MACROPONENT_TRACK_USAGE_REQUESTED`) also have no such key.
- The inline script used `apiVersion` `1.0.0`, copied from a real row.

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-24"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
