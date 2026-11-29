# UIBT-101: event identity (`event.sysId` = `null`, free mapping ids)

**Status: PASS** (with two findings that change the monograph). Letters Q, R, B, S ran. I, F not run. N: the wrong `sysId` and the duplicate ids are the negative cases. dev435256, UI Builder 30.1.12, 2026-11-28 about 14:40 to 14:50 Denver.

## What was written
`gen_t101.py` -> `records.json` (9 Table API bodies, path `uibm-t101`; set C without the client script). The page has one Heading ("Last: " + client state `last`, first value "none") and eight Buttons. Each button has one mapping on `sn_button.NOW_BUTTON#CLICKED` with one `EVENT` target. `composition-sent.json` holds the page JSON.

| Button | `eventMappingId` | `targetId` | `event.apiName` | `event.sysId` |
|---|---|---|---|---|
| B1 | `cuibmt…b1` (33 lower-case letters and digits, the generated form) | `cuibmt…tb1` | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | `32408b42ff7a10109046e490703bf176` (the real row) |
| B2 | generated form | generated form | same | `null` |
| B3 | `m3` | generated form | same | real |
| B4 | generated form | `t4` | same | real |
| B5 | `dup` | `dup_t` | same | real |
| B6 | `dup` (same as B5) | `dup_t` (same as B5) | same | real |
| B7 | generated form | generated form | `sn_uxf_page.NOW_UXF_PAGE#ADD_NOTIFICATIONS` | `null` |
| B8 | generated form | generated form | `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` | `8b82bf18e5276c8e423b6e4e0889b463` (the row of `NAV_ITEM_SELECTED`: a wrong id) |

## Q
All 9 POSTs returned 201. The stored page JSON equals what was sent (keys sorted, indent 4; `"code": ""` added in `required_translations`).

## R (`/now/uibm-t101/home`)
Each click was followed by a read of the heading after 700 ms.

| Click | Heading | Alert |
|---|---|---|
| start | "Last: none" | none |
| B1 | "Last: b1" | |
| B2 (`sysId` null) | "Last: b2" | |
| B3 (short mapping id) | "Last: b3" | |
| B4 (short target id) | "Last: b4" | |
| B5, B6 (same ids on two nodes) | "Last: b5", then "Last: b6" | |
| B7 (`sysId` null, alert) | unchanged | alert "UIBM T101 alert" |
| B8 (wrong `sysId`) | "Last: b8" | |

No console error. So the runtime sends the event by `apiName`. It does not need `sysId`, and it does not follow a wrong `sysId`.

## B (UI Builder)
- The page opened with no repair prompt. The tree shows Heading 1 and Button 1 to Button 8.
- Events tab of each button: "Button clicked" with one handler. B1 to B6: "Set client state parameter". B7: "Add alert notifications". **B8: "Open page or URL"**. So the editor names the handler by `sysId` when one is there, and by `apiName` when `sysId` is `null`.
- **The issue counter next to Preview showed 2 errors.** Both read: "Your macroponent is referencing a sys_ux_event record with ID null, that no longer exists in this instance. Check the page definition to review this issue. …" (category Functionality). They are the two targets with `sysId` `null` (B2 and B7). The short ids, the duplicate ids and the wrong `sysId` gave no issue.

## S (Save in UI Builder)
Save was disabled until a property changed. I ticked and then unticked "Disabled" and "Active" on Button 1 and pressed Save. `macroponent-after-save.json` holds the row (`sys_mod_count` 1).

Diff of `composition` against what was sent:
- `button_1.propertyValues.active` = `{"type":"JSON_LITERAL","value":false}` was added (from my two clicks).
- **`button_7` payload: `items[0].content` changed from `"UIBM T101 alert"` to `"translate(UIBM T101 alert)"`.** After the Save the runtime alert shows the text "translate(UIBM T101 alert)". A plain string in the translatable key `content` of a `JSON_LITERAL` payload does not survive a Save.
- Nothing else changed. `sysId` stayed `null` on B2 and B7. The Save did not fill it. `m3`, `t4`, `dup` / `dup_t` (on both nodes) and the wrong `sysId` of B8 stayed as written.
- After the Save all eight buttons still worked at runtime as before (B7 with the changed text).

## Open points settled

Line numbers in the column "Place" are the ones of `tests/uibt/UNSURE-BACKLOG.md` (made 2026-11-28). The chapters were edited after that, so find the place by its section name.
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.5 "EVENT target" (line 1645); ch04 4.17 "References to other records" (line 3785); ch04 4.18 (line 3897); ch06 6.10.5 (line 1571) | "Because `event.sysId` is sometimes `null`, the API name seems to be enough. No test proves it." / "Whether `event.sysId` can always be `null` when `event.apiName` is set." | For the runtime: yes, proven for two platform events (set client state, add alert). The runtime uses `apiName`; with a wrong `sysId` it still ran the event that `apiName` names. For the editor: the handler is shown, but UI Builder reports one error for each `null` id ("referencing a sys_ux_event record with ID null"). A Save keeps the `null`. A generator should write the real `sysId`. "Always" is not proven: two events were tested. | partly |
| ch05 5.8.4 (line 2165) | "So `eventMappingId` and `targetId` are free texts. … We think that they only need to be unique on the page." | Free texts: yes (`m3`, `t4` work at runtime, in the editor and through a Save). Unique on the page: not needed for the cases tested. Two buttons with the same mapping id and the same target id both worked, gave no issue, and kept their ids through a Save. Not tested: the same id twice inside one node, and editing or deleting one of the two handlers in the editor. | yes (free text); partly (uniqueness) |
| ch06 6.10.2 (line 1504) | "So a writer can choose its own unique strings. No test proves this." | Proven. See the row above. | yes |

## Deviations and new facts for the monograph
| Where | Chapter text | What was seen |
|---|---|---|
| ch04 4.5 / ch06 6.10.5 | `sysId` may be `null` | Works at runtime, but UI Builder lists an error issue for each such target. |
| ch06 6.10.5 | no statement on which key wins | Runtime follows `apiName`; the Events tab label follows `sysId`. |
| ch06 6.11.5 | "Real scripts also pass `content` as an object" | In a stored `EVENT` target, a plain string `content` inside a `JSON_LITERAL` payload is rewritten by a UI Builder Save to the text `translate(<text>)`. Write the payload in the form that UI Builder writes (not tested here which form that is). |

## sys_ids
| Table | sys_id |
|---|---|
| `sys_ux_app_config` | `0edcf62cd2017a30e69804af153f804f` |
| `sys_ux_page_registry` | `00f1ccf3cb7d5e40a129f8c0b47fc34f` |
| `sys_ux_page_property` | `3b4874315fd9013037e4ef79b29c4d35`, `41856e408712bdadc29b1c9389d84609` |
| `sys_ux_screen_type` | `356f8d8adb62d8fc5207140772581486` |
| `sys_ux_app_route` | `557fb9e837d69374b8f01271e0e964f5` |
| `sys_ux_macroponent` | `12bcb0d89c7e9ff76465783f9db23216` |
| `sys_ux_screen` | `a841963feab2d8265aca1bb0ccbe3bbe` |
| `sys_uib_screen_test_values` | `b0861d8528368e34ca6106d3aea992b3` |
