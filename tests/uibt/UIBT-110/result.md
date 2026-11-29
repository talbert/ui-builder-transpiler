# UIBT-110: relay events: `api.emit`, no screen mapping, names, undeclared events

**Status: PASS.** Letters Q (201 for all 27 rows), R. B, S, I, F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:42 to 15:50 Denver, batch K-backlog2, user `admin`.

## What was written (`gen_t110.py`, `records.json`, Table API)
Experience "UIBM T110", path `uibm-t110`, routes `home` and `p2` (both show the same page `bbc219feaa9739cec75281943150db02`). The page has a heading "Log: <state `log`>" and nine buttons. Each button runs one client script: `api.emit('<name>', <payload>)` inside `try`/`catch`, then `api.setState('log', ...)`. The navigation payload is `{route: 'p2', fields: {}, params: {}}`.

Five `sys_ux_event` rows in Global: `UIBM_T110_NOMAP_RELAY_<page>`, `UIBM_T110_NOTDECLARED`, `UIBM_T110_GO`, `NAV_ITEM_SELECTED_RELAY_<page>`, `UIBM_T110PAGE#PING`.
- `sys_ux_macroponent.dispatched_events`: the rows NOMAP, GO and the control relay. NOT the row NOTDECLARED.
- `sys_ux_macroponent.handled_events`: the PING row and the platform row `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` (`8c1321d50f1310107d20409dc4767e52`).
- `sys_ux_macroponent.internal_event_mappings`: `global.UIBM_T110PAGE#PING` -> a client script that sets the log to "PING handled by the page"; `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` -> `EVENT` target `sn_canvas_core.NAV_ITEM_SELECTED` (the mapping of the platform List page, copied; see `platform-list-internal-event-mappings.json`).
- `sys_ux_screen.event_mappings` (home screen): NOTDECLARED, GO and the control relay, each -> `sn_canvas_core.NAV_ITEM_SELECTED` with nine `EVENT_PAYLOAD_BINDING` keys. No mapping for NOMAP.

## R: `/now/uibm-t110/home`, one click per fresh page load for the navigation cases
| # | `api.emit` name | Row | In `dispatched_events` | Screen mapping | Result |
|---|---|---|---|---|---|
| 1 | `UIBM_T110_NOMAP_RELAY_<page>` | yes | yes | no | Nothing happens. No error is thrown, no message, the URL stays. |
| 2 | `UIBM_T110_NO_ROW` | no | no | no | Nothing happens. `api.emit` does not throw. |
| 3 | `UIBM_T110_NOTDECLARED` | yes | **no** | yes | Nothing happens. No navigation. |
| 4 | `UIBM_T110_GO` (no relay suffix) | yes | yes | yes | **Navigates** to `/now/uibm-t110/p2`. |
| 5 | `NAV_ITEM_SELECTED_RELAY_<page>` (control) | yes | yes | yes | Navigates to `/now/uibm-t110/p2`. |
| 6 | `PING` | - | - | - | Not handled (log shows only "b6 emitted PING"). The short name does not reach the key `global.UIBM_T110PAGE#PING`. |
| 7 | `UIBM_T110PAGE#PING` (full `event_name`) | yes | handled, not dispatched | - | **Handled by the page itself**: log "PING handled by the page". |
| 8 | `NAV_ITEM_SELECTED` | - | no | no | **Navigates** to `/now/uibm-t110/p2`. |
| 9 | `global.UIBM_T110_GO` (api name) | yes | yes | yes | Nothing happens. `api.emit` takes the `event_name`, not the api name. |

Case 8 again after a change: I took the platform event out of `handled_events` and the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` out of `internal_event_mappings` (Table API PATCH, 200) and loaded the page again. `api.emit('NAV_ITEM_SELECTED', payload)` **still navigates**. The page was left in this second state.

## What this means
- `api.emit('NAV_ITEM_SELECTED', payload)` needs no event row, no entry in `dispatched_events`, no screen mapping and no `internal_event_mappings` key. The app shell takes the plain name. So on the platform List page the script "Open Record From List" does not go through the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` at all. That key serves other senders of the handled event (for example the add-on event mappings of declarative actions, section 6.x "target event must be a handled event of the parent page").
- A relay event with no mapping in `sys_ux_screen.event_mappings` does nothing, silently.
- A relay needs three things to work: a `sys_ux_event` row, its sys_id in `dispatched_events`, and a screen mapping. Its name is free: no `_RELAY_<sys_id>` suffix is needed (case 4). Without the entry in `dispatched_events` the screen mapping is not used (case 3).
- `api.emit` never threw in any case. An unknown name fails silently.
- A page script can raise a handled event of its own page by its full `event_name` (case 7).

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.9 (relay rows, after the Cafeteria example): "So the suffix of a relay name is a naming habit. The runtime finds the event by its `sys_ux_event` row. That reading is ours." U-0177 | as quoted | Proven. A relay named `UIBM_T110_GO` navigates. The runtime needs the row AND its id in `dispatched_events`. | yes |
| ch06 6.13 (platform List page): "The sources do not show which step links the `api.emit('NAV_ITEM_SELECTED', …)` call to the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED`." U-0277 | as quoted | No step links them. The plain emit reaches the shell with no key and no declared event. | yes |
| ch06 6.13 and 6.14: "What a relay does when no variant maps it is still open."; ch18 18.6.3 "A link to another page" and 18.12 question 43 | as quoted | It does nothing: no navigation, no error, no console message. | yes |
| ch06 6.5.3 (docs rule: `api.emit` needs a declared dispatched event) | as quoted in 6.13 | True for a custom event with a screen mapping (case 3). Not true for the shell event name `NAV_ITEM_SELECTED` (case 8). | extra |

## Not tested
Other plain shell names (`CONTENT_UPDATED`, `SCREEN_STATUS_CHANGED`, `MODAL_SELECTED`) with no declaration. The Portal App Shell. UI Builder (B) for this page. Console output was not captured for all clicks (the browser tool started its console log late); the state text is the proof.

## sys_ids
`ids.json`. Experience registry `c83442a9a1d94f2bf16f52b8468ebd05`; events: nomap `6ef115d0d4676861a13764f79e5af45d`, notdecl `75ac8f4be6f712bb761327a3f53aac8a`, plain `735c5e505d7aeed55791fd014e01bc60`, ctrl `6db1a90eec90c7795db195c678e6a330`, ping `d57bba87bd125afd50159df47adc56f1`; page `bbc219feaa9739cec75281943150db02`.
