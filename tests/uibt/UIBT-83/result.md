# UIBT-83: change on the instance, then `now-sdk transform`

Status: **PARTIAL**. `transform` ran twice and the round trip is proven. The change was NOT made with a Save in UI Builder.

## Why there was no Save in UI Builder
The pages are in the scope `x_906694_uibm_tf`. UI Builder opens them read-only ("Different application scope", Save disabled). The only way to
edit is the button "Edit in original scope". By the official document (notes/web/official-docs-uib.md) a scope change in UI Builder changes
the scope of the platform session. The brief forbids a change of the current application, and other batches were writing in Global in the same
session at that time. So the button was not pressed. To finish this test: press "Edit in original scope" when no other batch runs, change the
page, Save, run `npx now-sdk transform -a pdi` in `tests/uibt/fluent-app`, and switch the scope back to Global.

## What was done in place of the Save
Four Table API writes from a classic page tab, with `sysparm_transaction_scope=e3e4b699b55c1fd1c5cd258067a31fd9`. Bodies: `UIBT-83/records.json`.
| # | Write | Row |
|---|---|---|
| 1 | PATCH `composition` + `layout` (one more Stylized text) | `sys_ux_macroponent` `7f8fb8a5…` "UIBM T82 Extra default" (a `Record()` row) |
| 2 | POST a new row | `sys_ux_client_script` `287637376ce2a71ab71b042fa66891e3` "UIBM T83 Added on instance" (no source) |
| 3 | PATCH `description` | `sys_ux_app_config` `4bacdcc8…` "UIBM T82 Workspace" (a row that `Workspace()` generated) |
| 4 | PATCH `script` (one comment line) | `sys_ux_client_script` `1a3e8282…` "UIBM T80 Count click" (source uses `Now.include`) |
All four answered 200/201 and landed in the app scope. The instance made 4 `sys_update_xml` rows in the update set "Default" of the app.
The page then showed the second text at runtime.

What the instance did on write 1 (business rules ran, unlike on install):
- `required_translations` was built again, with `message`, `code` = "", `comment`.
- ALL JSON fields of the row were rewritten pretty, with 4 spaces and sorted keys: also `data` and `form_factors`, which the PATCH did not send.

## Run 1: control, before any change (`transform-1-control.log`, `.diff`)
`transform` with no change on the instance still edits the source. It keeps every template string, every `Now.include`, every constant and every comment.
It adds the fields that the instance filled:
- `sys_domain: 'global'`, `sys_domain_path: '/'` on page properties and screens.
- On `sys_ux_macroponent`: `associated_types`, `component_dependencies`, `da_relay_models`, `dispatched_events`, `handled_events`, `interfaces`,
  `macroponent_dependencies`, each as `''`.
- `sys_name` on the client script and the broker; `batch_exclude: 'false'` (a string) on the broker; `localOrExisting: 'Existing'` on the broker `Acl()`.

## Run 2: after the change (`transform-2-after-change.log`, `.diff`; sources in `src-1-after-control` and `src-2-after-transform`)
| Change | What came back |
|---|---|
| 1. Changed `Record()` page | The same `Record()` call in `t82.now.ts`, edited in place. The `$id`, the constants (`t82ScreenType`, `T82_APP_CONFIG`) and the comments stay. The five JSON fields come back as multi-line template strings with the instance text (pretty, sorted keys). The one-line JSON of the source is gone. |
| 2. New row with no source | A new file `src/fluent/generated/other/sys-ux-client-script/sys_ux_client_script_287637376ce2a71ab71b042fa66891e3.now.ts` with one `Record()` call, `$id: Now.ID['287637376ce2a71ab71b042fa66891e3']`. The reference `macroponent` is the sys_id string, not the constant `t82Page`. The script is an inline template string. The file has no `import '@servicenow/sdk/global'` line. |
| 3. Changed row of `Workspace()` | `defaultRecordOverrides: { sys_ux_app_config_4bacdcc8…: { … } }` inside the `Workspace()` call, with 10 fields of the row (also `sys_scope` and `sys_update_name`), booleans as strings. |
| 4. Changed script behind `Now.include` | The file `t80/count-click.client.js` was changed. The `Now.include(...)` call stays. |
Escapes in template strings that came back: a backslash is `\\`, `${` is `\${`, a backtick is `` \` ``.
`keys.ts` did not change at transform. The next build added two keys: `287637376ce2a71ab71b042fa66891e3` and `4bacdcc8e8c641e884976d1029f5ebc0`
(the app config row now has two keys with the same id).

## Back direction (question 38)
`npx now-sdk build` on the transformed source: success, 52 files, no delete files. Every field of every built row equals the instance row
(`q-roundtrip.json`, built XML in `dist-roundtrip`), except the two role lookups. The transformed source was built but not installed again.
So a page written as `Record()` rows survives transform and build with no loss, for a change made through the Table API. The same for a
real UI Builder Save is still open.

## Side finding
The text of the new Stylized text is `T83 changed on the instance \ ${x} \`tick\``. The runtime shows "T83 changed on the instance \ `tick`".
The part `${x}` is not shown. A `TRANSLATION_LITERAL` message seems to treat `${…}` as a placeholder.

---
## 2026-11-28 (batch F-access): the real Save in UI Builder

Status of the open part: **DONE**. With this the test is **PASS** (question 38 is answered for a real Save too). About 02:33 Denver time, as `admin`.

### Steps
1. Source before: `src-2-before-real-save` (equal to `src-2-after-transform`).
2. UI Builder, `/now/builder/ui/edit/experience/f0fadc3a…/cb723285…/365ca6cd…` (UIBM T80 Home). Banner "Different application scope. The page is in UIBM T80 Fluent.", Save disabled. Pressed **Edit in original scope**. Banner: "You are editing in the UIBM T80 Fluent application scope." with a Cancel button. The scope picker in the UI Builder header still showed "Global".
3. Heading 1 > Label (a formula `CONCAT("Clicks: ", clickCount)`): opened the formula editor, changed the text to `T83 saved clicks:  ` (two spaces at the end, a typing slip), Apply, **Save**. Save went grey; the canvas showed "T83 saved clicks: 0".
4. `GET /api/now/ui/concoursepicker/application` right after leaving UI Builder: `current` = `global` already. So "Edit in original scope" did NOT leave the platform session in the app scope here. `PUT {"app_id":"global"}` answered 200; GET again: `global`.
5. `npx now-sdk transform -a pdi` (SDK 4.14.3): "Transform completed successfully" (`transform-3-after-real-save.log`). Source after: `src-3-after-real-save`. Diff: `transform-3-after-real-save.diff` (58 lines). Nothing was installed.

### What the Save wrote on the instance
Three `sys_update_xml` rows in the update set "Default" of the app scope:
- `sys_ux_macroponent_299c27ef47b8487e3b730e852884427d` (`sys_mod_count` 0 -> 1)
- `sys_ux_screen_365ca6cd599de4e9ce700a287159b38c` (`sys_mod_count` 0 -> 1): the Save also writes the screen row though only the heading changed.
- `sys_uib_screen_test_values_ef58a64a83b0d310d6401665eeaad323`: a NEW row. It points at the page by `macroponent` (not by `screen`) and has `macroponent_config` = `{}`. The installed test values row `eb69178a…` (by `screen`) stays.

### What came back into the source
| File | Change |
|---|---|
| `fluent/t80/composition.json` (behind `Now.include`) | the heading text `"Clicks: "` -> `"T83 saved clicks:  "`; plus two things the editor added to the heading node: `"preset": null` and `propertyValues.align` = `{"type":"JSON_LITERAL","value":"start"}` |
| `fluent/t80.now.ts` | `bundles: '[]'` added to the page macroponent `Record()`; `event_mappings: '[]'` added to the screen `Record()` |
| `fluent/generated/other/sys-uib-screen-test-values/sys_uib_screen_test_values_ef58a64a….now.ts` | new file, one `Record()` with `macroponent` (sys_id string) and `macroponent_config: '{}'` |
The `Now.include` call, the constants, the comments and all other files stayed. So a real Save comes back the same way as a Table API change: in place for known rows, a `generated/other` file for a new row.

### Notes for the chapter
- 18.3.4 row "Later hand edits in UI Builder" and question 38: the `[UNSURE]` part ("A real Save in UI Builder was not tested") is now tested.
- A first UI Builder Save on a generated page adds to the touched node `preset: null` (known) and the default of a property the generator left out (`align`). It sets `sys_ux_macroponent.bundles` = `[]` and `sys_ux_screen.event_mappings` = `[]` where they were empty, and makes a second `sys_uib_screen_test_values` row keyed by `macroponent`.
- The instance now differs from the installed source by this Save. The page `/x/906694/uibm-t80/home` shows "T83 saved clicks: 0".
