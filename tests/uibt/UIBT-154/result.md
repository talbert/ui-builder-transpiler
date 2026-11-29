# UIBT-154: `UiPage()`

Status: **PARTIAL**. The UI Page builds, installs, runs, and opens from a workspace toolbar item. The React part of the recipe was not built, so the
event detail shape is not tested. Letters: build, install, Q, R. Not run: I, B (editor), S, N.
Date 2026-11-28, batch O-fluent2, project `tests/uibt/fluent-app2` (scope `x_906694_uibm_tg`), install 2 at 15:27 Denver time.
Source: `fluent-app2/src/fluent/t154.now.ts`, `src/client/t154/index.html` + `main.ts` (with `class="-polaris"`), `src/client/t154b/` (without),
`src/client/app.ts`, `src/client/tsconfig.json`.

## Deviation from the test text
The entry file is the one of the guide (`<html class="-polaris">`, `<sdk:now-ux-globals>`, the `uxpcb` script line), but the script is plain TypeScript, not React.
`react`, `react-dom` and `@servicenow/react-components` are not in `node_modules`, which this project shares with other test projects through a symlink;
nothing was installed from npm. So `main.tsx` became `main.ts`. The build accepted that with no change to any config.

## Build
`import page from '../client/t154/index.html'` works in a `.now.ts` file with no extra type declaration. Build log lines per page:
`Bundled chunk: t154/main.jsdbx`, `Bundled asset: t154/main.jsdbx.map`, `t154/index.html`, `t154/index.ui-source-manifest.json`, `t154/index.translations.json`,
`Built source artifact "x_906694_uibm_tg_t154.do - BYOUI Files"`. Two entry folders in `src/client` give two bundles.
Rows per page: 1 `sys_ui_page` (name `t154`, `endpoint` `x_906694_uibm_tg_t154.do`, `direct` true), 2 `sys_ux_lib_asset`, and inside the same XML files
`sn_glider_source_artifact`, `sn_glider_source_artifact_m2m`, `sys_attachment` + `sys_attachment_doc` (a zip of the client sources), and three `delete_multiple`
lines that clean old attachments of that one source artifact.
In `sys_ui_page.html` the build replaced `<sdk:now-ux-globals>` with a block of about 100 lines (`window.NOW`, `window.g_ck`, six `g:requires` scripts,
`polaris_theme_refresh_observer.js`, the theme stylesheet link `polarisberg_theme_variables`, `/uxasset/externals/@devsnc/library-uxf/index.jsdbx`) and rewrote the
script line to `/uxasset/externals/x_906694_uibm_tg/t154/main.jsdbx?uxpcb=$[UxFrameworkScriptables.getFlushTimestamp()]`.

## `sys_ux_lib_asset` rows
| sys_id | `name` | `category` | `mime_type` | `es_module` | Built `engine` | Instance |
|---|---|---|---|---|---|---|
| `e47e46489c0f48389a165073ef048798` | `x_906694_uibm_tg/t154/main` | `component` | `application/javascript` | true | `21` | no field `engine`; all other fields as built |
| `bd03cd99e5a4414f90c3d42c05e3c93c` | `x_906694_uibm_tg/t154/main.js.map` | `source_map` | `application/json` | false | none | as built |
| `fe2dd5d347ab4197a7d40b334e034d67` | `x_906694_uibm_tg/t154b/main` | `component` | `application/javascript` | true | `21` | no field `engine` |
| `6c5f2fe02b9a4b29bd4be2b2c61e78a3` | `x_906694_uibm_tg/t154b/main.js.map` | `source_map` | `application/json` | false | none | as built |
The install drops `<engine>21</engine>` with no error: the table has no such field, the rows exist, `checksum`, `content`, `is_attachment` = false are as built,
the instance filled `bundled_asset` = false and `sys_name`. The page loads the script from `/uxasset/externals/x_906694_uibm_tg/t154/main.jsdbx` and runs it.
The asset name is `<scope>/<folder under src/client>/main`, so the entry folder is part of the name.

## Runtime and `class="-polaris"`
`/x_906694_uibm_tg_t154.do` and `/x_906694_uibm_tg_t154b.do` both render (heading, paragraph, link, button, a diagnostic block). No console error.
Values read in the page, the same on both pages except the class:
`htmlClass` "-polaris" / "" ; body font `Times`, 16px; text colour `rgb(23, 43, 49)`; background `rgb(255, 255, 255)`; body margin 8px; h1 `Times` 32px;
button background `rgb(239, 239, 239)`; `--now-color--primary-1` = `0,128,163`; `--now-font-family` = `Lato, Arial, sans-serif`; `window.g_ck` a string; `window.NOW` an object.
The stylesheets of the page hold no rule with `-polaris` in a selector. So for plain HTML the class changes nothing that we could measure: the theme variables
come from `<sdk:now-ux-globals>` with or without it, and plain elements keep browser default styles (the text colour comes from the theme stylesheet on both pages).
Not tested: the class with `@servicenow/react-components` or with other platform stylesheets.

## Opened from a workspace toolbar item
A UI Builder page as `Record()` rows in workspace A (`uibm-t132`): route type `uibm-uipage`, one component `sn-canvas-iframe`
(`f0df29af8cbd7a633f5989a7d00bf192`) with `src` = `/x_906694_uibm_tg_t154.do`, `headerLabel` "UIBM T154 UI Page", `disableSandbox` true; layout item style
`{"height":"600px","width":"100%"}`. The toolbar item is a third entry in `chrome_toolbar`
(`{"id":"uibmUiPage","label":{…"UIBM T154 UI Page"},"icon":"document-outline","routeInfo":{"route":"uibm-uipage"},"group":"top","order":300,…}`), set through a full
`defaultRecordOverrides` entry of `Workspace()`.
Result: the side bar shows a third icon with the tooltip "UIBM T154 UI Page". A click opens the tab "UIBM T154 UI Page" at `/x/906694/uibm-t132/uibm-uipage`;
the UI Page shows inside the frame, with the header label above it; in the frame `inFrame` is true and `g_ck` is set.
UI Builder lists the page as "UIBM T154 UI Page frame" `/uibm-uipage/` (the editor was not opened).

## Open points
| Id | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| U-0577 | ch13 13.12.6: "The guide gives no reason for `class="-polaris"`. We do not know its effect." | No measurable effect on a page of plain HTML; no loaded rule uses the class. With the React component library: not tested. | partly |
| U-0578 | ch13 13.12.7: "The example code reads `e.detail.payload`. The example README reads `e.detail` directly. The two do not agree." | Not tested: the component library is not installed. | no |
| U-0579 | ch13 13.12.9: "The sources hold no example of a UI Page inside a UI Builder page … no example of a workspace that opens a UI Page." | Both work: `sn-canvas-iframe` on a `Record()` page, opened from a `chrome_toolbar` item. | yes |
| U-0582 | ch13 13.14.3: "We did not build a UI Page. So we do not know what the install does with the `engine` value." | The install drops it silently. The asset rows are made and served. | yes |

## sys_ids
`sys_ui_page` `ac2951cf3533e7f2c33b3cadd97ef481` (t154), `f222b6507bc07feb1875df0ae066b9cb` (t154b). Source artifacts `6cb482551f504cd79075bc3c21390f31`,
`a193b4af11854fb396ffeffd5fc138f9`. Frame page: screen type `7b9f13adde19fbcc7199f3d9d9c593b8`, route `b572d4c4e4e3b602b7f3e47825c6a259`,
macroponent `1863344116d4a71a0839f31c6a7d6aef`, screen `19ec6504e874a0baacea65b970add561`, test values `1f52a53e61af59a36c2e4d3794d77d40`.
Changed generated row: `sys_ux_page_property` `615a4eb4b14f4e8d9cc5b0750c8960c8` (`chrome_toolbar` of workspace A).
