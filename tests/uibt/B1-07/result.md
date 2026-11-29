# B1-07 Handler sweep: result

Status: **PASS (done in part: 30 of about 43 list entries; all 23 standard entries done)**. Run 2026-11-28, about 14:25 to 14:33 Denver time, dev435256, UI Builder 30.1.12, user admin, Global scope.

Page: experience "UIBM S07 Handlers" (`uibm-s07`), route `b107`, page `sys_ux_macroponent` `4374c4ebf98b9928d521e2379965e440`, screen `ea81f37c0b9d58eeadd2238a36972159`.
The starting experience was made with the Table API (copy of the "UIBM Gen C" rows; script `tests/uibt/_experience-uibm-s07/build-browser.js`). The page had one Button. Everything after that was done in the editor.

How the clicks were made: the handler dialog lives in shadow DOM, so most clicks were sent as DOM `click()` calls on the visible element (found by its text); radio buttons, dropdowns and typing were real mouse and keyboard actions. No row was written by API.

## Product
- `handlers.md`: the catalogue table (44 rows: 30 from this page, 14 from the B1-08 page).
- `handlers.json`: the same with the full payloads and the screen targets.
- `make-catalogue.py` builds both from the reads.
- Reads: `mp-00-start.json`, `mp-01-save18.json` (after 18 handlers), `mp-02-save27.json` (27), `mp-03-save30.json` (30), `screen-01.json`, `screen-03.json`, `events-relay-01.json`, `events-relay-03.json`, `events-all-targets.json`, `client-scripts-03.json`, `interaction-class.json`.

## The "Add handler" list on this page (Button clicked)
Groups and counts as the dialog showed them: Most used (2), Notifications (3), URL (1), Overlays (3), Other (14), UI interactions (13), then one group for each data resource. A group "Client Scripts" appears when the page has a client script. A group "Modeless dialog (5)" appears when the page has a modeless dialog (B1-08).
- Most used: Set client state parameter; Open page or URL.
- Notifications: Add alert notifications; Remove alert notifications; Clear alert notifications.
- URL: Add parameters to URL.
- Overlays: Open or close modal dialog; Open popover; Viewport load request.
- Other: CHAT_SCREEN_ACTION_TO_APP_SHELL; Screen Status Changed; Content Items Selected; Opens the call dialer; Refresh Polaris app shell navigator menu; Page title update requested; History event fired from Magellan; Add History Entry; Add event tracking; Set focus on; Focus parent page; Measure interaction time; ARIA LIVE UPDATE; Set loading state.
- UI interactions (rows of `sys_ui_interaction`): Assign to me; DEMO Cascade delete; DEMO Close incident; DEMO Create new record; DEMO Open modal with record info; DEMO Reassign; DEMO Report knowledge gap; DEMO Save form and close tab; Execute UI action and redirect; New form action; New list action; UIBM created in builder; UIBM test interaction.
- "Added by controller" data resources (they come from the app shell, the page has none): UXR App Shell Data Source 1 (REFRESH); Save User Preference 1 (EXECUTE); Look Up User Preferences 1 (REFRESH).
- There is no entry named "Link to destination". The entry is "Open page or URL". There is no "Breadcrumb URL changed" and no "User preference updated" entry on this page.

## Coverage
| Group | In the list | Added and read | Not done |
|---|---|---|---|
| Most used | 2 | 2 (Set client state twice, Open page or URL twice) | none |
| Notifications | 3 | 3 | none |
| URL | 1 | 1 | none |
| Overlays | 3 | 3 (modal with no modal; popover "Create a new popover"; viewport with defaults) | the real modal targets are in B1-08 |
| Other | 14 | 14 | none |
| UI interactions | 13 | 1 (UIBM test interaction) | 12 skipped: same target type, only the sys_id differs (not proven for each) |
| Controller data resources | 3 | 2 | Look Up User Preferences 1 REFRESH skipped |
| Page data resource | 1 | 1 (Look up multiple records 1, REFRESH) | none |
| Client script | 1 | 1 | none |
| Handled event of the page | 0 offered | 0 | the page has no handled event, so the list had no such entry |

## What the builder writes
1. One mapping holds all handlers of one event. The wrapper has the 8 keys of section 18.6.3. `eventMappingId` and each `targetId` are random letter strings of 27 to 37 characters.
2. A target has 10 keys: `broker`, `clientScript`, `clientTransformScript`, `conditional`, `declarativeAction`, `event`, `interaction`, `operation`, `targetId`, `type`. `clientTransformScript` is `""` in form mode. The key `interaction` is new against the printed target of 18.6.3.
3. Four target types were written: `EVENT` (27), `DATABROKER_OP` (1 here, 5 in B1-08), `CLIENT_SCRIPT` (1), `INTERACTION` (1). The `INTERACTION` target has no `broker` key; `interaction` = `{controllerDependencyMap:{}, inputValues:{type:"JSON_LITERAL",value:{}}, sysId:<sys_ui_interaction sys_id>}`.
4. Direct events (no relay): the three notification handlers and Set loading state (`sn_uxf_page.NOW_UXF_PAGE#...`), and every `sn_uxf.*` event (state update, popover open, viewport load, track usage, focus element, focus parent, time to idle, ARIA live).
5. Relay events: for every handler whose real event belongs to the shell (scopes `sn_canvas_core`, `polaris_app_shell`, `sn_app_shell_aw`) and for every operation on a controller data resource, the builder writes three things at Save:
   - a new `sys_ux_event` row in Global, `event_name` = `<EVENT_NAME>_RELAY_<page sys_id>`, label "<handler label> Relay (<page name>)", `props` copied from the real event;
   - the target on the button with `event.apiName` = `global.<EVENT_NAME>_RELAY_<page sys_id>` and `event.sysId` = that new row;
   - one mapping in `sys_ux_screen.event_mappings` from the relay to the real event (`EVENT` target, payload a `MAP_CONTAINER` of `EVENT_PAYLOAD_BINDING`, one for each payload key) or to the operation (`DATABROKER_OP` target on the shell data resource).
   The new row is also added to `sys_ux_macroponent.dispatched_events` (13 sys_ids after the last save).
   13 relay rows were made on this page; two handlers of the same kind share one row (both "Open page or URL" use `NAV_ITEM_SELECTED_RELAY`).
6. A data resource of the page itself needs no relay: `DATABROKER_OP` with `dataBrokerId` (sys_id of the broker definition), `operationName`, `parentResourceId` (element id of the resource) and `payload`.
7. Form mode writes the payload as ONE `JSON_LITERAL` object with every payload key of the event (unset keys are `null`, or the default of the `sys_ux_event.props` entry). The only exception seen is "Add alert notifications": a `MAP_CONTAINER` with `items` as a `LIST_CONTAINER`, and the text as a `TRANSLATION_LITERAL` (the text also goes into `required_translations`).
8. "When to trigger: Conditionally" with the typed text `true` wrote `conditional` = `{"type":"JSON_LITERAL","value":"true"}` (a string, not a boolean). With "Always" the key is `null`.
9. "Open page or URL": page in the experience gives `route` = `"b108"` and all other keys `null`; external URL gives `external` = `{"url": "..."}` and `route` = `null`. The tick box "Open in new tab" was on by default for an external URL, but no key of the payload shows it. [UNSURE where it is stored]
10. "Open popover" with "Create a new popover" made the popover node at once and wrote `popoverElementId` = `"[component-id$='custom_popover_1']"`.
11. A client script made in the editor ("Client scripts" +) got its `sys_ux_client_script` row at the same Save (type `default`, `target` `macroponent`).
12. Side effects of the first Save: `sys_ux_screen.macroponent_config` got 7 keys (`bare`, `headerLevel`, `headingOnlyVisibleToScreenReaders`, `interceptNotifications`, `label`, `propagateNotifications`, `scrollable`); one `sys_uib_screen_test_values` row was inserted; `required_translations` got "Enter a label" (the tooltip default of the selected button).

## Odd things seen
- Once, right after a Save, the group "Other" showed 27 entries: the 14 standard ones plus the 13 relay events of the page, each with the label "... Relay (UIBM S07 b107 Handlers default)". On the next open it showed 14 again. Not reproduced, not tested further.
- The editor tab asks "Leave site?" on every navigation and on close, also when Save is greyed out.

## Not tested
- Running the handlers at runtime (check R). This sweep only read what the builder wrote.
- The tick box "Screen is dirty" of row F-EDT-356: the handler was added with defaults only (`isDirty` = `null`).
- Script mode for a handler payload: see B1-13.
- 12 of the 13 UI interactions and one of the three controller operations.
