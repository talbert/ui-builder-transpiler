# Prompt v1.0 tests T4 to T6: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin. Path A: upload, preview, commit (as in `tests/uibt/UIBT-23-XML/result.md`). Path C: `npm install`, `now-sdk build -a pdi`, `now-sdk install -a pdi`. Q by the answer's own read-back commands and `prompt/tools/verify_readback.py`. Details in each `T<n>/<path>/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T4/A | PASS | PASS | FAIL | PASS (note) | not run | PASS after fix | FAIL | Modal opens but is empty: Custom modal `overrides.layout` has no `version`. With it added: Save creates the incident, message shows the number; empty Save shows the error. |
| T4/C | PASS | PASS | FAIL | not run (see T5/C) | not run | not run | FAIL | Same empty modal. After the same fix the cross-scope broker write works (INC0010106). |
| T5/A | PASS | PASS | FAIL | not run (see T5/C) | not run | n/a | FAIL | Row on wide, stacked at 375 px, padding 16px; titles invisible (Container `overrides.layout` without `version`). After the fix: titles show, but on narrow the cards collapse to 34 px and the text overflows (`flex: 1 1 0px` in a column). |
| T5/C | PASS | PASS | FAIL | PASS (note) | not run | n/a | FAIL | Same as T5/A (unfixed). |
| T6/A | PASS | PASS | FAIL | PASS (note) | not run | n/a | FAIL | Tabs switch; both tab bodies 0x0 (Container `overrides.layout` without `version`). After the fix: "Overview text" and "Active incidents: 139" = count read 139. |
| T6/C | PASS | PASS | FAIL | not run (see T6/A) | not run | n/a | FAIL | Same as T6/A (unfixed); count in DOM 140 = live count. |

B note: every page opens with no repair prompt, but the content tree shows an extra group node named after each child's `element_id` (for example Container 1 > "heading_1" > Heading 1). This is the editor's view of an `overrides.layout` with no `version`.
S was not run: with no change, Save stays disabled in UI Builder, and I did not make editor changes.
Narrow checks for T5 used an iframe 375 px wide inside my own tab and `getBoundingClientRect` over the shadow DOM; the Chrome window was not resized.

## Hand fixes (each one makes its letter FAIL)
| Run | Fix | Row |
|---|---|---|
| T4/A | add `"version": "3.1.0"` to `custom_modal_1.overrides.layout` | `sys_ux_macroponent` `4c8e1bada33fd15ec7d2d9814e66415a` |
| T4/C | same, PATCH with `sysparm_transaction_scope` = the app | `sys_ux_macroponent` `8ed5392bd2bd1c2f2264dbf4d4ea6127` |
| T5/A | same on the three Containers | `sys_ux_macroponent` `dad43de94cb64a08db1fd7d2577f6b5c` |
| T6/A | same on `container_1`, `container_2` | `sys_ux_macroponent` `ee08e676fed7843879f6f4be309d6ec7` |
T5/C and T6/C were left unfixed. The Global PATCHes went into the session's current update set (it was not changed by me).

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T-1 | **`overrides.layout` needs `"version"` too.** LAY-003! and Section 13.3 item 11 say "always write `version` in `layout`", but both generators read it as the page `layout` only. A Container, modal or other default-slot parent whose `overrides.layout` has no `version` renders its children at 0x0 (invisible), with no console error, and the editor shows an extra group node per child. Fix: extend LAY-003! and item 11 to every `overrides.layout`, print a full Container and Custom modal node with `overrides.layout` (with `version`) in Section 7 / Appendix A, and make `check_page.py` flag a missing `overrides.layout.version`. Related: G10, G24. | LAY-003!, 13.3 item 11, 7.x (P05, P56), Appendix A, tools (`check_page.py`) | T4/A, T4/C, T5/A, T5/C, T6/A, T6/C |
| T-2 | **Equal-width row items break in the column query.** The model put `flex: 1 1 0px` on each card for equal widths; in the `custom_ff_1` column query this gives each card a height basis of 0, so on a phone the card is only its padding high and the text overflows. The prompt has no tested "row on wide, column on phone" form (G26). Fix: print a tested row-to-column form, with the item style that must change in the query (for example `flex: 1 1 auto` or a `queries` entry in the node `styles`), and its shape. | 7.x responsive (P06, P07, LAY-004!), G26 | T5/A (seen after fix), T5/C (same JSON) |
| T-3 | **A/C share one registry path value.** Path A and path C both write `sys_ux_page_registry.path` = `uibm-p<n>`. The Fluent install accepts the second row (no path check runs, 13.20 trap 12), and at runtime `/now/uibm-p<n>` and `/x/906694/uibm-p<n>` each open their own page. Not a failure, but the prompt should say that the path is unique only per URL root, and the path pre-flight query (`path=uibm-p<n>`) of a path C answer then finds the path A row and wrongly reports a clash. | ID-006, 14.x pre-flight, G12 | T4, T5, T6 (A and C) |
| T-4 | The version pre-flight (`sys_store_app` `scope=sn_ui_builder`) cannot be read through the Table API / `now-sdk query` (403, API-level ACL). Give a form that works (a list URL in the browser, or another table). | 14.x pre-flight, ask-first A2 | all six |
| T-5 | The answers' expected look of the success message ("a green message") does not match: `status: 'success'` with `NOW_UXF_PAGE#ADD_NOTIFICATIONS` showed a neutral outlined message with a check icon. Small; state the real look or do not promise a colour. | P22 | T4/A, T4/C |
| T-6 | The answers' read-back commands write `npx now-sdk`; in a path A answer there is no project, so `npx` needs a project with the SDK or a global `now-sdk`. Say which one to use. | CHECKS_AFTER_APPLY template, 14.2 | T4/A, T5/A, T6/A |

## What the answers guessed and the instance confirmed
- Relay `sys_ux_event` row with ten chosen props, and the screen relay mapping to `sn_canvas_core.MODAL_SELECTED` written from F.3 words: work (G24 shapes now have a working example in `T4/A/records.json`).
- Input `label` and `required`: valid; `required` shows "Field is required".
- Mutating transform broker returns the number in `event.payload.data.output` of `DATA_OP_SUCCEEDED` (G25 number gap is solved this way).
- Cross-scope broker write from `x_906694_uibm_p4` to Global `incident` with `GlideRecordSecure`: works for admin (DATA-028).
- Tabs `items` with `local` entries (`id`, `label`, `icon`, `order`, `type`) and slot = tab id: work (G24).
- Headless viewport node with `propertyValues` `{}`, sub-page loaded by `MACROPONENT_READY` into a viewport in a tab that is not selected: works (G26 second half).
- Flex row + `custom_ff_1` query with `flex-direction: column`: stacks at 375 px (G26 first half), but see T-2.

## Records left on the instance
All rows of the six plan tables; three retrieved and three local update sets; three Fluent apps (`fdb77968c75af6c6d9e99ee2106fef2b`, `60e4354561e5dd5f6bc84ffad7c44804`, `d64cb7fd6ffea35e0b3247c9a32c4882`); incidents INC0010105 ("UIBM P4 test A1") and INC0010106 ("UIBM P4 test C1"). No record without the "UIBM" prefix was changed. The `readback/`, `node_modules/`, `dist/`, `build.log` and `install.log` files were added in the run folders.
