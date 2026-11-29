# UIBT-102: edge cases of the page JSON

**Status: PASS** (every case gave a clear answer). Letters Q, R, B ran for all pages; S ran for page 5. I, F not run. dev435256, UI Builder 30.1.12, 2026-11-28 about 14:45 to 14:50 Denver.

## What was written
`gen_t102.py` -> `records.json` (27 Table API bodies), `pages-sent.json` (composition and layout of each page), `ids.json`. One experience, path `uibm-t102`, with six pages. All 27 POSTs returned 201. Q: the stored JSON equals what was sent (keys sorted, indent 4).

| Route | Case |
|---|---|
| `p1` | Three Headings whose `label` uses a `CONTEXT_BINDING` with category `props` and address `["uibmNotDeclared"]`. The page `props` is `[]`. Heading 1: inside `CONCAT`. Heading 2: the binding alone. Heading 3: `EMPTY(binding)` inside `CONCAT`. |
| `p2` | Two root Headings. `layout.default.items` names only `heading_1`. |
| `p3` | One Heading. `"version": "3.0.0"` in `layout` (the rest is the full layout of set C). |
| `p4` | A column section: Container `column_layout_1` with two column Containers (grid `50fr 50fr`), one Heading in each. No `scratchPad` key on any node. The shape is copied from a store page (`sys_ux_macroponent` `0facc49b435402100ab481dc8bb8f276`). |
| `p4s` | Control for `p4`: the same page with the two `scratchPad` values (`columnSection` and `column`). |
| `p5` | The smallest node: `{"elementId","definition","propertyValues":{"label": JSON_LITERAL}}`. |

## R (runtime)
| Page | What the page showed | Console |
|---|---|---|
| `p1` | Heading 1: "P1 undeclared=[]". Heading 2: rendered, `label` property is `null` (no text). Heading 3: "P1 empty=true". | no error |
| `p2` | "P2 named in layout" is visible. The second `now-heading` exists in the DOM with its label, but its box is 0 by 0 pixels: it is not shown. | no error |
| `p3` | "P3 layout version 3.0.0" is visible, full width. | one uncaught exception in `ui-core-bundle` (`handshake` / `connect`), not tied to the page content; the other pages did not show it |
| `p4` | "P4 column 1" at x 0, width 756; "P4 column 2" at x 756, width 756 (window 1512). | no error |
| `p4s` | Exactly the same boxes as `p4`. | no error |
| `p5` | "P5 smallest node" is visible. | no error |

## B (UI Builder)
All six pages opened with no repair prompt.
- `p2`: the tree lists Heading 1 and Heading 2 under Body. The canvas shows only Heading 1.
- `p3`: opens in the normal editor. No "Update layout" button. One difference: the toolbar has no breakpoint picker ("Default (Primary)"); it shows only the width. The pages with `3.1.0` show the picker.
- `p4` (no `scratchPad`): the section is a plain Container. The tree shows "Column layout 1" with a container icon and the two columns under their raw labels `__cuibmt…t102__Column 1/2`. With the section selected the panel has the tabs Configure and Styles; Styles shows Layout Type "Grid", Columns 2, Rows 1, Direction, Gap. No column width bar on the canvas.
- `p4s` (with `scratchPad`): the tree shows a column-section icon and the children "Column 1", "Column 2". The canvas shows a width bar with "50%" above each column. The panel shows the column controls: Columns stepper (2), "Distribute columns evenly", Column gap, "Show advanced layout options".
- `p5`: the tree row has an icon and no name. The console has one error from the UI Builder assistant: `Scripted Rule unexpectedly failed | rule:b9411a0efff82210763dffffffffff70) element:heading_1 | Error message: Cannot read properties of undefined (reading 'forEach')`.

The rule row `sys_ux_macroponent_rule` `b9411a0efff82210763dffffffffff70` is "Remove orphaned page event handlers" (`target_type` `composition`, `severity` `error`, category `broken_item`). Its `test_script` starts with `const em = api.ruleElement.eventMappings; em.forEach(…)`. So **the key it expects on every node is `eventMappings`**. It then calls `api.fetcher.GetEventDefinitionById(et?.event?.sysId)` for each `EVENT` target and fails with the message "Your macroponent is referencing a sys_ux_event record with ID ${eventSysId}, that no longer exists …". This is the rule that reported the `null` ids in test UIBT-101.

## S (Save on `p5`)
Selecting the node made Save active (a preset picker also opened; I cancelled it). After Save (`sys_mod_count` 1) the node is:

```json
{"definition":{"id":"1f6e0643eca7a637e36bd7833549ec9e","type":"MACROPONENT"},"elementId":"heading_1","preset":null,
 "propertyValues":{"align":{"type":"JSON_LITERAL","value":"start"},"hasNoMargin":{"type":"JSON_LITERAL","value":false},
  "label":{"type":"JSON_LITERAL","value":"P5 smallest node"},"level":{"type":"JSON_LITERAL","value":"1"},
  "variant":{"type":"JSON_LITERAL","value":"header-primary"},"wontWrap":{"type":"JSON_LITERAL","value":false}}}
```

- Added: `preset: null` and the default property values (`align`, `hasNoMargin`, `level`, `variant`, `wontWrap`).
- Not added: `elementLabel`, `eventMappings`, `isHidden`, `slot`, `styles`, `overrides`, `items`, `extensionPoints`, `isHero`, `isNonDestructive`.
- `label` stayed a `JSON_LITERAL`. `layout` did not change. `required_translations` stayed `[]`.
- The Save also wrote `sys_ux_macroponent.bundles` = `[]` and `sys_ux_screen.event_mappings` = `[]`.
So a Save does not repair a small node. The assistant error will come back on every open.

## Open points settled

Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.4.14 scratchPad (line 1409); 4.15.2 (line 3430); 4.18 (line 3909); ch07 7.6.6 (line 1547); ch17b 17b.5 (line 224) and 17b.24 (line 1083); ch18 18.2.1 (line 190) and 18.12 (line 2432) | "Whether the runtime reads `scratchPad` is not known." / "The notes do not show which one the runtime reads." | The runtime does not need `scratchPad`. The page without it has the same two columns of 50 % as the page with it. The widths come from the layout styles (`grid-template-columns`). | yes |
| ch18 18.6.3 (line 987) | "A generator can likely leave it out. Then UI Builder may not show its column controls for that section." | Confirmed both parts. Without the key the editor treats the section as a plain Container with grid settings, and shows the raw column labels. With the key it shows the column controls. A generator that wants pages that are easy to edit must write `scratchPad`. | yes |
| ch04 4.16.5 (line 3673) | "So a binding to an undeclared property does not stop the page. What value it gives is not tested." | It gives no value (undefined). `CONCAT` writes it as an empty text, a `label` bound to it is `null`, and `EMPTY` gives `true`. No console error. | yes |
| ch04 4.17 rule 22 (line 3761) | "A `CONTEXT_BINDING` with category `props` should name a `props[].name` … [UNSURE whether an undeclared name fails]" | An undeclared name does not fail, at runtime or in the editor. It only gives an empty value. | yes |
| ch04 4.17 rule 77 (line 3869) | "We did not test `3.0.0` in our own file." | `"version": "3.0.0"` renders, and the editor opens with no "Update layout" button. The editor then shows no breakpoint picker in the toolbar. Keep `3.1.0` for a page of the responsive kind. | yes |
| ch07 7.14.1 (line 2582) | "No write test has checked the reverse case: a body component that the layout does not name." | The node is in the DOM but has no box (0 by 0): the user does not see it. UI Builder lists it under Body in the tree and does not show it on the canvas. No error anywhere. So every visible root node must be in `layout.default.items`. | yes |
| ch04 4.18 Open questions and 4.15.2 (extra: not in the backlog list of this test) | "Which key the UI Builder assistant rule `b9411a0efff82210763dffffffffff70` expects on a node." | `eventMappings`. The rule script calls `forEach` on it. Write `"eventMappings": []` on every node. | yes |
| ch04 4.15.2 (line 3430) (extra) | "No page with a smaller node was saved in UI Builder." | Saved. The Save adds `preset` and the default property values only. | yes |

## Deviations for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch04 rule 74 | The keys `eventMappings`, … are optional on a leaf node. | True for the runtime. But a node without `eventMappings` gives one assistant error in the editor console on each open. Treat `eventMappings` as needed. |
| ch04 rule 77 | `3.1.0` is the value to write. | `3.0.0` also works; the editor then has no breakpoint picker. |

## sys_ids
See `ids.json`. Registry `d5ab1cb97adb16ca1e7bc63e0fececa9`, app config `06c6e1e2ada308cb0cbcdd201b00b77e`, page properties `3d2bc88142e1a1430aea8804cec8c2ce` and `0733a393b18c5954af0b7dca20cb3b07`. Per page (screen collection, route, macroponent, screen):

| Page | `sys_ux_screen_type` | `sys_ux_app_route` | `sys_ux_macroponent` | `sys_ux_screen` |
|---|---|---|---|---|
| p1 | `c8353ea1ba723bcab86a60f1e7c2ef89` | `549b1e1cdbe34d109d57d0e6929c395c` | `ee30e479d2f1af4fc831ac00d7968011` | `43d5a55b76c4002760d2a71436967efa` |
| p2 | `4dccee44adad8613818a782462525509` | `85be8d98be91d52dd2f64ee5a0942ae8` | `308bfcf79f7b03fe7043af5031e92f0d` | `76694fc71027f18f3b41ad5a6cd8a7b7` |
| p3 | `891870e7648272516017fb22586d3f91` | `74344600a0a5fb30fdef701c5cfb0d37` | `948717d0a75fd160b2e65eb5e1a8d512` | `f4d279d30ee5329f9a1df4c575111118` |
| p4 | `4ed7590b799951b3ef3f0ebabf0a2542` | `121c26a98624a87a7c2496066fbcd275` | `9dbcd9935f5dde06857c53116d688857` | `9089b2431ef09b41b6ac14ad380e4945` |
| p4s | `93f84b7706e00a742cbc4e607e852abd` | `18b58d6255e941f8f365533117c13bd6` | `c30dc7aa5c1255312e0e9e07170fc6e6` | `c5806e5dc214e0767c5cfb2236b4d662` |
| p5 | `856a22dd55141a526d3ad140aa9c267d` | `9f7613958aab2b3989407a2f475d97ff` | `b2ef03860b039ef7beca53cb4f85b481` | `9cafce388f8c0855f5bc66c6414a5a90` |
