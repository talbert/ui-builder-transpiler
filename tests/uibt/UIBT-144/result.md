# UIBT-144 Standard handlers written by hand

Status: **PASS** (Q, R ran; B, S not run). All eight hand-written `EVENT` targets ran. `sys_uxa_event` got no row.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation.
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).
Page "UIBM T144 Handlers" (`837f215e83bc1710d6401665eeaad3ac`), route `t144` in "UIBM T137 Workspace": `/now/uibm-t137/t144`. A Heading and eight Buttons. Each button has one event mapping for `sn_button.NOW_BUTTON#CLICKED` with one target in the 10-key shape of the builder (`broker`, `clientScript`, `clientTransformScript` "", `conditional`, `declarativeAction`, `event` {`apiName`, `payload`, `sysId`}, `interaction`, `operation`, `targetId`, `type` "EVENT"). The ids `eventMappingId` and `targetId` were made by hand ("uibmT144mapping1", "uibmT144target1").

## Results
| Button | Event and payload | What showed |
|---|---|---|
| Alert A | `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS`, `JSON_LITERAL` `{items:[{id, status:"info", icon, content:"...", action:{type:"dismiss"}}]}` | Blue info alert with the text and a close button |
| Alert B | same event, `JSON_LITERAL` `{items:[{type:"warning", message:"...", id}]}` | Yellow warning alert with the text and a close button |
| Alert C | same event, the builder shape: `MAP_CONTAINER` > `items` `LIST_CONTAINER` > `MAP_CONTAINER` with `content` (`TRANSLATION_LITERAL`), `header`, `icon`, `status` "positive" | Green alert with bold header and text, no close button |
| Loading on blocking | `sn_uxf_page.NOW_UXF_PAGE#SET_LOADING_STATE` `{loading:true, label, action:"UIBM T144 stop", nonBlocking:false}` | Page greyed out, spinner, the label and a button with the action text |
| (click on that button) | | Events `NOW_LOADER#ACTION_CLICKED` and `NOW_UXF_PAGE#LOADER_ACTION_CLICKED` with `{action:"UIBM T144 stop"}`. The loader stays |
| Loading on non blocking | `{loading:true, label, nonBlocking:true}` | Thin progress bar at the top edge of the page; the page stays usable; no label |
| Loading off | `{loading:false, nonBlocking:false}` | Ends both kinds |
| Track | `sn_uxf.MACROPONENT_TRACK_USAGE_REQUESTED` `{event:"UIBM T144 tracked", value:{type, page}}` | Event dispatched with `event`, `value` and `__uxfCompositionElId` (the screen sys_id). Nothing visible, no network request in 6 s |
| Measure | `sn_uxf.MACROPONENT_TIME_TO_IDLE_MEASUREMENT_REQUESTED` `{name, data:{a:1}}` | Event dispatched. Nothing visible, no network request |

The page also fires `NOW_UXF_PAGE#LOADING_STATUS_CHANGED` with `loaders_blocking` and `loaders_non_blocking` lists. Three alerts at once are stacked under a bar "Show alerts" / "Dismiss All".
`sys_uxa_event`: 0 rows before, 0 rows 4 minutes after the clicks and again about 10 minutes later.
The insert filled `required_translations` with the button labels.

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch06 6.11.5: the sources disagree on the alert item shape (`type`/`message` against `status`/`content`); "Both shapes may be accepted. No test proves it." | Both shapes work in a stored `JSON_LITERAL` payload, and so does the builder shape. The `type`/`message` alert had a close button; the builder shape with no `action` had none | yes |
| ch06 6.11.6: the action button fires `LOADER_ACTION_CLICKED` (an inference) | Confirmed: `sn_uxf_page.NOW_UXF_PAGE#LOADER_ACTION_CLICKED` with the action text. The click does not end the loading state | yes |
| ch06 6.11.10: form mode against script mode, key names `event`/`value` against `name`/`data` | A static `JSON_LITERAL` with `event` and `value` is dispatched as written. Script mode not tested | partly |
| ch06 6.11.10: where a tracked event is stored; `sys_uxa_event` has 0 rows | Still 0 rows after a tracked event. The link is not confirmed; the event may need Usage Insights to be set up | no |
| ch16 (usage tables): "We did not capture that handler in a page on the PDI" | The handler is now in a stored page (this test and B1-07) | yes |
