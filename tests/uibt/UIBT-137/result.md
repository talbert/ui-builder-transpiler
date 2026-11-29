# UIBT-137 Shell page property JSON keys

Status: **PASS in part** (Q, R ran; B, S not run). 13 keys or values gave a visible result; 4 gave none.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation: every part that needs a non-admin user is "needs a second user, not run".
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).

## Test experiences
- "UIBM T137 Workspace", path `uibm-t137`, Workspace App Shell inside Unified Navigation: app config `2296400a51b5418c9709733b816ea904`, registry `e8b191c0f65c498b8febe674dc7b3cbd`. Routes record, list, home, simplelist, page2 (later also t144, inbox, agent-chat from UIBT-144 and UIBT-150).
- "UIBM T137 Portal", path `uibm-t137p`, Portal App Shell (Deprecated), `parent_app` emptied by PATCH: app config `993634000a8642a9a38e367424126d35`, registry `60deaeab45224057a8bfa255831bdfaf`.

## What each key did
| Property | Key or value | Shell | What changed on the screen |
|---|---|---|---|
| `chrome_header` | child item `value.type` = `email`, `value.value` = an address | portal | Menu entry is a link `<a href="mailto:...">` |
| `chrome_header` | child item `value.type` = `phone` | portal | Menu entry is a link `<a href="tel:...">` |
| `chrome_header` | child item `value.type` = `modal`, `value.value` = `{modalId, showModal, displayOptions}` | portal | Menu entry is a button. A click dispatches `MODAL_SELECTED` with exactly that object as payload |
| `chrome_header` | child item `value.type` = `route` / `external` | portal | button / `<a href>` (as known) |
| `chrome_header` | item `primaryDisplay` = `both` | portal | Icon and label both show in the bar |
| `chrome_header` | item `alert` = `{table:"incident", filter:"active=true"}` | portal | Red badge with the record count on the item (135 = count of the filter); the item is rendered inside `activity-center-link` |
| `chrome_header` | `privatePage.searchEnabled` | portal | true: search box; false: none |
| `chrome_header` | `privatePage.userPrefsEnabled` | portal | false: the avatar menu (primary item 0) is gone |
| `chrome_header` | `privatePage.notificationsEnabled` | portal | No element of its own seen in either state |
| `chrome_header` | `globalTools.collapsingMenuId` 0 > 1 | portal | The second primary item ("UIBM T137 Both") left the bar; only search and avatar stayed. Where it went was not checked |
| `chrome_header` | `currentScreenLinkConfiguration` and `contextualConfigurationItems` = `{_roles:["admin"], enabled:true, position:150}` | portal | Nothing visible |
| `chrome_toolbar` | `presence` = `{status:"available"}` | workspace | Presence dot on the icon (`now-icon-presence`) |
| `chrome_toolbar` | `badge` = `{count:7}` | workspace | Badge "7" on the icon |
| `chrome_toolbar` | `group` = `bottom` | workspace | The icon sits at the bottom end of the side bar |
| `chrome_toolbar` | `show` = false | workspace | No icon. But a tab of that route takes its label and icon from the hidden item ("UIBM T137 Hidden") |
| `chrome_tab` | `newTabMenu[].routeInfo.params` = `{query, listTitle}` | workspace | The entry opens `/now/uibm-t137/simplelist/incident/params/list-title/UIBM T137 P1/query/priority=1`; the list is filtered (27 records) and titled. So `params` = the optional parameters of the route |
| `chrome_main` | `maxCachedPageCount` 5 > 1 | workspace | The value reaches the prop `mainConfig` of the element `sn-canvas-main`. With 5 the page elements of earlier pages stay in the DOM; with 1 only one page that is not shown is kept, the next one is dropped |
| `fuzzyCount` | `{"default":5}`, type json | workspace | No change: lists still show exact counts (135, 27) |
| `ws_navigation_mode` | type `choicelist`, value `breadcrumb` | workspace | No change: the tab bar stays |
| `wbApplicabilityConfigId` | an audience sys_id (`03f63dea...`, no roles) | workspace | No change for admin |
| `alert_auto_dismiss_config` | type string, `info` `{enabled:true, timeout:3}`, `showTimer` true | workspace | An info alert gets `autoDismissConfig` `{enableAutoDismiss:true, duration:3000, showTimer:true}` and goes away in under 5.5 s. A positive alert (not enabled) stays |
| `auto_expand_now_alert_message` | boolean true | workspace | Alerts had `expanded` = true; the value before was not read, so the effect is not isolated |

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch03, "The schema record for chrome_header": the nav item types `email`, `phone`, `modal`, the key `alert` and `primaryDisplay` = `both` were not seen in a stored value [UNSURE] | All five work in the Portal App Shell, with the shapes above | yes |
| ch03, keys of chrome_header: `collapsingMenuId` "not explained" | A change 0 > 1 removed the second primary item from the bar | partly (the rule is not known) |
| ch03, keys of chrome_header: meaning of the boolean keys and of `currentScreenLinkConfiguration` is our reading | `searchEnabled` and `userPrefsEnabled` confirmed. `notificationsEnabled` and both link keys showed nothing in the portal shell | partly |
| ch03, "JSON shape: chrome_toolbar": meanings of `group`, `badge`, `presence`, `show` are our reading; ch17c F-WSP-023 (value for the bottom group) | All four confirmed. `group` = `bottom` is the bottom value. `presence` takes `{status:"available"}` | yes |
| ch03 / ch09 / ch17c F-WSP-027: `newTabMenu[].routeInfo.params`, key name from a video only | Works; the values become the optional URL parameters | yes |
| ch02, ch03 "JSON shape: chrome_main", ch09, ch17c F-WSP-035: meaning of each number not stated; prop `mainConfig` | `maxCachedPageCount` = how many pages that are not shown stay alive. The element is `sn-canvas-main`. `maxActivePageCount` and `timeLeftWarning` not tested | partly |
| ch09 (header values inside Unified Navigation show nothing) | Not tested again; all header keys were tested in the portal shell | no |
| ch17c F-WSP-009: breadcrumb navigation needs a workspace made in UI Builder; `ws_navigation_mode` | The property `ws_navigation_mode` = `breadcrumb` on a Workspace App Shell experience changes nothing | partly (the property is not the switch) |
| ch17c F-WSP-038: alert properties, link to the setting not confirmed | `alert_auto_dismiss_config` drives the auto-dismiss of page alerts by status | yes for auto-dismiss; partly for auto-expand |
| ch17c F-WSP-039: other shell properties, effect not observed | Not tested (`view_full_screen`, `side_nav_page_reload` and the others) | no |
| ch17c F-WSP-047: portal header and menu; `sys_ux_page_property.route` limits a row to one route | Header keys tested; the `route` field was not tested | partly |
| ch17c F-WSP-426: fuzzy count | `{"default":5}` had no effect on the stock List and Simple List pages | no (no effect found) |
| ch18 (18.6.5 and 18.12): an audience sys_id in `wbApplicabilityConfigId` | No visible change as admin. A user outside the audience: needs a second user, not run | partly |

## Rows
See `records-readback.json`: 2 registries, 2 app configs, 15 page properties, 9 routes, 9 screens (T144 and T150 rows included). The alert properties were added during UIBT-144.
