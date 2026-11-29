# UIBT-31: Context bindings

Status: **PASS** (2026-11-27, dev435256, UI Builder 30.1.12)

Letters: R, B ran (Q too). I not run.

Experience (shared by the batch): "UIBM T-B Editor 1", path `uibm-tb1`, `sys_ux_app_config` acbe63ca573cf16f34084f9cc2f9d1ee, `sys_ux_page_registry` 995f9608447f7a126a92dbb717aa41ee, three `sys_ux_page_property` rows. Rows: `../B-editor1-experience/records.json`.

sys_ids: route bdfc7ef79b780c4e499b315b202e95dc (`fields` = `word`), screen 613e1f2f44bc9d45c3ef56f957959d75; extra `sys_ux_page_property` `uibmT31Greeting` (type `string`, value `hello-from-app`).

## Runtime (check R)
`/now/uibm-tb1/t31/hello` shows "Prop: hello" (`props` / `word`, a required URL parameter), "User: System / 6816f79cc0a8016401c5a33be04be441" (`session` / `user.firstName` and `user.sys_id`), "App: hello-from-app" (`app` / our own page property) and "AppId: 995f9608447f7a126a92dbb717aa41ee" (`app` / `appId` = the `sys_ux_page_registry` sys_id). No console error.

## UI Builder (check B)
Opens with no repair prompt. Tree: four headings. Labels show `CONCAT(Prop: , props > word)` and `CONCAT(App: , app > uibmT31Greeting)`. The top bar shows "Test values (1)" because the required parameter `word` has no test value. Open wrote nothing. The session heading was not read in the editor.

## Deviations from the chapter and new facts
- Chapter 4 section 4.3.2 asks whether the shell supplies `appId`. Result: `appId` is supplied without a page property row, and it is the sys_id of the `sys_ux_page_registry` row.
- A `sys_ux_page_property` of type `string` is readable with category `app`.
- The `props` entry used the 11-key form of a real page (`mandatory` true, `valueType` null).

## How it was built
- Table API only, as admin, Global scope, UI Builder 30.1.12. The script that built every body is `../B-editor1-experience/build-browser.js` (search for "UIBT-31"). It copies the rows of "UIBM Gen C" and changes the page content.
- `records.json` here is the read-back of the rows with `now-sdk query -a pdi` after the test (after the Save for tests with the letter S).
- Route ACL not created (brief rule). Only admin opened the page.

## Fields the instance changed on insert (check Q)
- `sys_ux_macroponent.composition`, `.layout`, `.data`, `.state_properties`, `.props`: sent as compact JSON, stored with an indent of four spaces and keys in alphabetical order. Same content.
- `sys_ux_macroponent.required_translations`: each entry got `"code": ""` between `message` and `comment` (pages with a `TRANSLATION_LITERAL` only).
- All other sent fields came back as sent. `sys_mod_count` was 0.
