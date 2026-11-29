# UIBW-08: component builder, add / map / delete an event

**Status: PASS (the left-over reference was NOT reproduced).** Letters B, S, Q. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

## Steps
1. UI Builder > Create > Component, name "UIBM TW08 Component", Global. New row `sys_ux_macroponent` `b41a35d283705710d6401665eeaad314` (`category` = `component`, empty `root_component`, empty `extends`, `dispatched_events` = the two shipped events `882eed40…` "Open or close modal dialog" `MODAL_SELECTED` and `8b82bf18…` "Open page or URL" `NAV_ITEM_SELECTED`, both scope `sn_canvas_core`). The builder also made the toolbox row `sys_uib_toolbox_component` `f41ab9d283705710d6401665eeaad3df` (`internal_component` = false). The editor URL is `/now/builder/ui/component/<sys_ux_macroponent sys_id>`.
2. Events > Dispatched events > "+": dialog "Add an event" (Event label, Event name filled from the label, Description, Target parent event handler, Advanced mode). Label "UIBM TW08 Event" gave the name `UIBM_TW08_EVENT`. Save. New row `sys_ux_event` `5d1ab99283705710d6401665eeaad3aa` (Global), and its sys_id was added to `sys_ux_macroponent.dispatched_events`.
3. Map: the mapping was written by Table API, not with the editor (time): a Button `button_1` whose "Button clicked" has one `EVENT` target with `event.sysId` = the new event and `event.apiName` = `global.UIBM_TW08_EVENT` (`records.json`). The editor opened the row and showed "Button clicked > UIBM TW08 Event" on the Events tab, so it accepts this shape.
4. Delete the event in the editor (the "⋮" menu of the event > Delete; no confirm dialog). At once the handler line left the Events tab of the button ("Button clicked" stayed, with no handler) and the issues badge showed 1 error: "Buttons need at least one event to work." (group Functionality). No text about `sys_ux_event`.
5. Save.

## Search for the left-over sys_id after the Save
All fields of the macroponent row were searched for `5d1ab99283705710d6401665eeaad3aa`: **0 hits**. `dispatched_events` holds the two shipped ids again. The whole mapping entry is gone from `composition` (`eventMappings` = `[]`). The `sys_ux_event` row is deleted (HTTP 404; `sys_update_xml` row `sys_ux_event_5d1ab992…` has `action` = `DELETE`). `internal_event_mappings` = `{}`.

## The editor error
The text "Your macroponent is referencing a sys_ux_event record ... that no longer exists" did not show. To force it, the stale state was written by Table API (the deleted sys_id back in `dispatched_events` and in the button mapping) and the editor was opened again: it opened with no banner and no alert; the button showed. Only the first 10 seconds after the load were read, and the Events tab was not opened in that state. The stale values were then removed by Table API (`dispatched_events` = the two shipped ids, button with no mapping; `macroponent-after.json`).

## For the monograph
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch04 4.17 rule 43 and the web note: a deleted event leaves its sys_id in the macroponent | On 30.1.12 the builder removes the id from `dispatched_events`, removes the mapping that used it, and deletes the `sys_ux_event` row, all in the same Save. | yes for this path (delete inside the component editor). A page that maps the event of a component from outside was not tested. |
| the error text | not reproduced, also not with a hand-made stale id | no |

## Left on the instance
`sys_ux_macroponent` `b41a35d283705710d6401665eeaad314` "UIBM TW08 Component", `sys_uib_toolbox_component` `f41ab9d283705710d6401665eeaad3df`. The component shows in the toolbox of every page (label "UIBM TW08 Component").
