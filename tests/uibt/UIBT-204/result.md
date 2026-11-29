# UIBT-204: event targets: `null` sysId for more events, repeated ids, the `INTERACTION` target

**Status: PASS** (the `INTERACTION` part: PARTLY). Letters Q, R, B, S ran. I, F not run. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 19:33 to 19:45 Denver. Batch X2-backlog6.

## What was written
`gen_x2.py` (this folder; it reuses the helpers of `../_L-backlog3/gen.py`) -> `records.json` (20 Table API bodies), `ids.json`. Experience "UIBM T204", path `uibm-t204`, on the Workspace App Shell. Pages: `home` (16 buttons, a plain viewport `viewport_1`, a Custom modal `custom_modal_1`), `p2` (navigation target), `vsub` (sub page of `viewport_1`). One relay event row `MODAL_SELECTED_RELAY_<page sys_id>` (`sys_ux_event` `7d567005bf4e918067ca07d1264814c1`, in `dispatched_events`); `sys_ux_screen.event_mappings` maps it to `sn_canvas_core.MODAL_SELECTED`.
Every button maps `sn_button.NOW_BUTTON#CLICKED`. Each "N" button has one `EVENT` target with **`"sysId": null`** and then a second target that sets the client state `last` (real `sysId`), so the heading shows that the handler chain ran.

Q: all 20 POSTs stored; the stored `composition` and `layout` equal what was sent (`mp-before-save.json`).

## R (`/now/uibm-t204/home`)
| Button | `event.apiName` (`sysId` null) | Payload | What was seen |
|---|---|---|---|
| N1 | `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS` | one item, id `uibm_t204_a1` | alert "UIBM T204 alert one" shows |
| N2 | `sn_uxf_page.NOW_UXF_PAGE#REMOVE_NOTIFICATIONS` | `{"items":[{"id":"uibm_t204_a1"}]}` | the alert is gone |
| N3 | `sn_uxf_page.NOW_UXF_PAGE#CLEAR_NOTIFICATIONS` | `{}` | the alert (added again) is gone |
| N4 | `sn_uxf.MACROPONENT_FOCUS_ELEMENT_REQUESTED` | `{"elementId":"b_add"}` | the focus moved to the button N1 |
| N5 | `sn_uxf.SEISMIC_ARIA_LIVE_REGION_UPDATE_REQUESTED` | message "UIBM T204 aria message", `type` polite | the text is in a `span` of the page (live region) |
| N6 | `sn_uxf.MACROPONENT_VIEWPORT_LOAD_REQUESTED` | `viewport_1`, route `vsub` | the heading "UIBM T204 vsub in viewport_1" shows in the viewport |
| N7 | relay `global.MODAL_SELECTED_RELAY_<page>` with `sysId` null; the screen target `sn_canvas_core.MODAL_SELECTED` also has `sysId` null | `modalId` `[component-id$='custom_modal_1']`, `showModal` true | the modal opens with the header "UIBM T204 modal header"; "Close modal" (same relay, null) closes it |
| N8 / N8b | `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` | `loading` true / false, `nonBlocking` true, label "UIBM T204 loading" | an element with `aria-label` "UIBM T204 loading" appears; N8b ran with no error |
| N9 | `sn_canvas_core.CONTENT_UPDATED` | `{"params":{"word":"null1"}}` | URL becomes `/now/uibm-t204/home/params/word/null1` |
| N9c (control, real `sysId` `75f3815f…`) | same | `word` = `real1` | URL becomes `…/params/word/real1` (same behaviour) |
| N10 | `sn_canvas_core.NAV_ITEM_SELECTED` | route `p2` | the page `/now/uibm-t204/p2` opens |
| C1 | one node, **two mappings with the same `eventMappingId` `same`** (first sets `last` = c1a, second sets `second` = c1b) | | both ran: "Last: c1a second: c1b" |
| C2 | one mapping, **two targets with the same `targetId` `tt`** | | both ran: "Last: c2a second: c2b" |
| I1 | `INTERACTION`, `interaction.sysId` `16cf70ca83f09310d6401665eeaad386` ("UIBM test interaction", scope of a test app, no inputs) | `inputValues` `{}` | nothing visible. Console, three errors: "Interaction response registry did not contain a value for key 16cf70ca…", "Error loading interaction 16cf70ca…: Registry did not populate.", "Failed to retrieve interaction 16cf70ca…". The next target of the same mapping still ran ("Last: i1"). |
| I2 | `INTERACTION`, `interaction.sysId` `1007fc993bf932102ac1b19704e45a79` ("DEMO Create new record") | `inputValues` `{}` | no console error; the click sent `POST /api/now/uxf/databroker/exec` and `POST /api/now/v1/batch`; nothing visible opened (no dialog, no new page; the page has no modeless dialog). The next target ran ("Last: i2"). |

No console error for any `null` target. So ten platform events (eleven with the relay) work at runtime with `"sysId": null`. The runtime follows `apiName`.

## B (UI Builder)
- The page opens with no repair prompt. A dialog "Your parameters have been synced" showed once (the route has `optional_parameters` = `word`; see S).
- The error badge shows **12**: one error for each page-level `EVENT` target with `sysId` null (11 buttons and "Close modal"). Text: "Your macroponent is referencing a sys_ux_event record with ID null, that no longer exists in this instance. …", category "Functionality". The `null` in `sys_ux_screen.event_mappings` gives no error.
- Events tab, "Button clicked": N2 "Remove alert notifications", N9 "Add parameters to URL", N10 "Open page or URL" with "/p2" (named by `apiName`). N7 (relay `apiName` with `sysId` null): **"This handler is not valid"**. So for a relay event the editor needs the `sysId`.
- C1 (two mappings with one id): the tab shows ONE "Button clicked" with ONE handler "Set client state parameter". The second mapping is not shown.
- C2 (two targets with one `targetId`): two handlers "Set client state parameter" are shown.
- I1 and I2: handler "UI Interaction" with the name of the interaction ("UIBM test interaction", "DEMO Create new record").

## S (one change, then Save)
Change: the tick box "Active" on the button C1. Save: `sys_mod_count` 1. Diff (`mp-before-save.json` / `mp-after-save.json`):
- `b_dupmap.propertyValues.active` added (the change).
- `bundles`: empty -> `[]`. `props`: empty -> one entry `word` (the parameter sync).
- Nothing else. All `"sysId": null` stayed `null`. Both mappings with the id `same` stayed (also the one the editor did not show). Both targets `tt` stayed. The `INTERACTION` targets stayed as sent (the sent form had no `broker` key). `sys_ux_screen.event_mappings` unchanged (the Save raised `sys_mod_count` of the screen to 1).
- After the Save C1 still runs both mappings.

## Open points settled
| Item | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| V-0157 (ch04 4.5.2 "EVENT target"), V-0187 (ch04 4.18; ch06 6.10.5) | "Only two events were tested, so '`null` always works' is not proven." | `null` works at runtime for ten more events: remove and clear notifications, focus, ARIA live, viewport load, modal (relay and screen target), loading state, add URL parameters, open page. With UIBT-101: 12 events, no failure. Not every event of the instance was tried. | yes for the events a generator uses |
| V-0181 (ch04 "References to other records") | "UI Builder then shows one error issue for each such target" | Confirmed: 12 `null` targets, 12 errors. New: a relay target with `sysId` null shows "This handler is not valid" in the Events tab; a `null` in the screen mapping gives no error. | yes |
| V-0212 (ch05 5.8.4) | "The same id two times inside one node is not tested. Editing one of two such handlers in the editor is not tested." | Runtime: both mappings with one `eventMappingId` run; both targets with one `targetId` run. Editor: of two mappings with one id only the first is shown; two targets with one id are both shown. A Save keeps all of them. Editing or deleting one of them in the editor was not tried. | partly |
| V-0156 (ch04 4.5.2), V-1014 (ch18 18.12 q. 60) | "What does an `INTERACTION` target do at runtime?" | The runtime loads the interaction by `interaction.sysId` from an "interaction response registry". For the test row "UIBM test interaction" the load fails with three console errors and nothing happens. For "DEMO Create new record" there is no error and the click calls `/api/now/uxf/databroker/exec`, but nothing visible opened on a page with no modeless dialog. The targets after it still run. What a working interaction shows was not seen. | partly |

## Deviations for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch04 4.5.2 | builder payload of "Remove alert notifications" is `{items: null}` | `{"items":[{"id":"<alert id>"}]}` removes the alert with that id. |
| ch04 / ch06 (direct and relay form) | the builder writes "Add parameters to URL", "Open page or URL" and "Open or close modal dialog" as relay events | a direct `EVENT` target `sn_canvas_core.CONTENT_UPDATED` and `sn_canvas_core.NAV_ITEM_SELECTED` on the page works too. (The modal was tested in the relay form only.) |

## sys_ids
See `ids.json`. Registry `b3d5a1bfe689d0279901a56ab349ef58`; page `home`: route `165dc238e3d9141bf4d3f6adaa3bdea3`, macroponent `22d0be25e688129b7e884687f9a28c43`, screen `a457b3a23b318fc48e8baffdb1fc871c`. Changed after the insert: the `home` macroponent and screen (by the Save).
