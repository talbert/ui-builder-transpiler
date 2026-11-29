# UIBT-138 App config fields and guard rules

Status: **PASS** (Q, R, N ran).

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation: every part that needs a non-admin user is "needs a second user, not run".
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).

## Results
| Case | Written | Result |
|---|---|---|
| Second registry for one app config | `sys_ux_page_registry` "UIBM T138 Second Registry", same `admin_panel` as "UIBM T138 Exp" | HTTP 403: "Operation against file 'sys_ux_page_registry' was aborted by Business Rule 'Disallow >1 page registries per UX App'". The rule text for the user: "A record with the same UX App Configuration already exists. Please create a new UX App Configuration." Nothing stored |
| `path` depth | registry rows with no admin panel, paths with 2, 3, 4, 5 and 6 parts | 2 parts (`uibm-t138d/a`): 201. 3 parts and more: HTTP 403, rule "Check base url path depth". So the maximum is 2 parts |
| `landing_path` as a full path | `now/uibm-t138/page2` | `/now/uibm-t138` redirects to `/now/uibm-t138/now/uibm-t138/page2`: "Page not found". The value is appended as a route. A full path does not work |
| `landing_path` empty, `default_route_type` = `page2` | | `/now/uibm-t138` stays, blank page, empty body. No redirect |
| `default_route_type` = `page2` with `landing_path` = `home` | | Lands on `home`. An unknown route gives "Not found". No effect seen |
| `prefetch_limits` | `{"default":1,"home":2}` | Stored as sent. The whole app config row, with both fields, is in the page HTML. No effect seen. No row on the instance fills either field |
| Both `root_macroponent` and `page` | "UIBM T138 Both": `root_macroponent` = Workspace App Shell, `page` = "Workspace Core" (`b70867ad...`) | Stored (201). At run time the Workspace App Shell renders (`macroponent-c276387c...`) with the routed page. So `root_macroponent` wins |

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch02 2.7, ch03 (app config notes), ch17a: what `default_route_type` and `prefetch_limits` do | Stored and sent to the client; no visible effect in five cases | partly (no effect found) |
| ch02 2.7, ch03, ch18 18.6.1: a full path in `landing_path` | Does not work; the value must be a `route_type` | yes |
| ch02 2.19 / 2.12: which shell wins when a row has both fields | `root_macroponent` | yes |
| ch03 (registry notes, record set step 12), ch18 18.6.1 and 18.11: rule "Disallow >1 page registries per UX App" not tested | Stops a Table API insert with HTTP 403 | yes (update set commit not tested) |
| ch18 18.7.7: `path` depth, number not known | 2 parts pass, 3 are refused | yes |
| ch02 (eight rows with both fields): paths list | Not a test item; see the row above | - |

## Rows
"UIBM T138 Exp" app config `434da9d283bc1710d6401665eeaad351`, registry `cb4da9d283bc1710d6401665eeaad3d3` (final values: `landing_path` home, `default_route_type` page2, `prefetch_limits` set). "UIBM T138 Both" app config `078da15683bc1710d6401665eeaad36e`, registry `4f8da15683bc1710d6401665eeaad376`. "UIBM T138 depth 2" registry `934de9d283bc1710d6401665eeaad323` (path `uibm-t138d/a`, no admin panel, no route).
