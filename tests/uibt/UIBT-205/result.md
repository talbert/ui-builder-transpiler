# UIBT-205: routes into `modalContainerViewport`, linked routes and cross-experience routes

**Status: PASS** (Q, R). B, S, I, F not run. dev435256, user `admin`, 2026-11-28 about 19:33 to 19:55 Denver. Batch X2-backlog6.

## What was written
`../UIBT-204/gen_x2.py` -> `records.json` (47 Table API bodies), `ids.json`. All rows are new and have the prefix "UIBM T205". No existing row was changed.

**A. Modal routes, in the experience "UIBM T50 Workspace"** (`sys_ux_app_config` `62d9c4021ce34ba6aed77d3b4a37052f`). Its `table=problem` record page is "UIBM T64 Record problem" (`3763b9c263364543abcb9948b91c2599`, a copy of the Global "Record" page). That page has the node `modalContainerViewport` (`definition.id` `61c315e9ccb8970546c30f3e2da41a32`, `MACROPONENT_VIEWPORT`) with `bare`, `contents`, `displayOptions` bound to client state.

| `route_type` | `parent_macroponent` | Element id | Screen |
|---|---|---|---|
| `uibm-t205-m` | the record page | `modalContainerViewport` | heading "M" |
| `uibm-t205-e` | empty (also on the screen) | `modalContainerViewport` | heading "E" |
| `uibm-t205-x` | a sys_id that no row has | `modalContainerViewport` | heading "X" |
| `uibm-t205-both` (route `c72ae181c42a078f06afd5d777582554`) | the app shell | empty (a plain route) | screen collection 1: "screen of the PLAIN route" |
| `uibm-t205-both` (route `95878b15fcf712acfefdb69f4d812798`) | the record page | `modalContainerViewport` | screen collection 2: "screen of the MODAL route" |

**B. Shared and linked routes.** Source experience "UIBM T205" (`uibm-t205`) with the pages `share` (route `interoperable` = true; two buttons with a `NAV_ITEM_SELECTED` target to `linked` and to `share2`), `linked`, `share2` (`interoperable` = true). Rows: `sys_ux_interoperable_route` "UIBM T205 Shared Page" (`alias_route` = `t205alias`, target = the T50 app config), `sys_ux_interoperable_route` "UIBM T205 Shared Page 2 no alias" (**`alias_route` empty**), `sys_ux_dependent_route` (`route` = `share`, `dependent_route` = `linked`).

## R
**How the modal was opened.** On `/now/uibm-t50/record/problem/-1` the test tab set three properties of the element `now-uxf-modal-viewport` (component id `…-modalContainerViewport`): `bare` = true, `displayOptions` = `{size:'md'}`, `contents` = `{route, fields:{}, params:{}}`. These are the values the shipped script "Record Modal" writes into the client state on `RECORD#OPEN_MODAL`. The page was loaded again before each case.

| `contents.route` | Result |
|---|---|
| `uibm-t205-m` | A modal opens (overlay 1512 x 806). It shows the heading of page M (598 x 84), inside `sn-canvas-modal-hoist`. |
| `uibm-t205-e` (empty parent) | Nothing opens. No console error. |
| `uibm-t205-x` (dangling parent) | Nothing opens. No console error. |
| `uibm-t205-both` | A modal opens with **"screen of the MODAL route"**. So the modal uses the route that names the page and the element id. |
| `uibm-t205-nosuch` (no route) | Nothing opens. No console error. |

**The same routes as a URL.**
| URL | Result |
|---|---|
| `/now/uibm-t50/uibm-t205-both` | "screen of the PLAIN route" in the main content. So the URL uses the plain route. |
| `/now/uibm-t50/uibm-t205-m` | page M in the main content (a nested route is also a top-level URL, as in UIBT-117) |
| `/now/uibm-t50/uibm-t205-e` | "Not found" (title "Not found \| UIBM T50 Workspace") |

**Shared and linked routes.**
| Step | Result |
|---|---|
| `/now/uibm-t50/t205alias` | the shared page opens in the target workspace (tab "UIBM T205S Shared page") |
| `/now/uibm-t50/share` | "Not found" (with an alias the source `route_type` does not work; same as UIBT-150) |
| `/now/uibm-t50/share2` (**empty `alias_route`**) | the shared page 2 opens. So with an empty alias the page is reached by the `route_type` of the source route. |
| on the shared page, button "Open share2" | navigates: URL `/now/uibm-t50/share2`, new tab, page visible |
| on the shared page, button "Open linked page" (the route `linked` has only the `sys_ux_dependent_route` row) | No visible navigation: the URL and the tab stay. The page of `linked` is loaded into a second `sn-canvas-screen` that has `display: none` (its heading is in the DOM with a size of 0 x 0). |
| the same click after the `sys_ux_dependent_route` row was deleted (and the page loaded again) | exactly the same result. The row was then inserted again with the same sys_id. |
| control: `/now/uibm-t205/share`, "Open linked page" | navigates to `/now/uibm-t205/linked` in the source experience |
| `/now/uibm-t50/linked` | not opened in this test ("Not found" in UIBT-150 for the same kind of row) |

So the `sys_ux_dependent_route` row changed nothing that this test could see. A linked page needs its own `sys_ux_interoperable_route` row to be usable in the target.

## Open points settled
| Item | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| V-0077 (ch02 2.10.2; ch04 4.14.1), V-0085 (ch02 2.20), V-0103 (ch03 "Nested routes in viewports"), V-0127 (ch03 3.21 q. 7), V-0958 (ch18 18.6.2), V-1024 (ch18 18.12 q. 70) | "The viewport `modalContainerViewport` was not tested." | The same rule as for `contextual_sidebar`: a route with an empty parent, or with a parent sys_id that no row has, does not open in the modal viewport. The route must name the page that holds the viewport. Such a route with an empty parent is also not a top-level URL ("Not found"). | yes |
| V-0104 (ch03), V-1043 (ch18 18.12 q. 95) | "Which of the two routes the runtime uses for a modal open was not tested." | With two routes of one `route_type` and two different screen collections: the modal open uses the route with the page and the element id; the URL uses the plain route. | yes |
| V-0295 (ch08 8.2.11; ch09 9.3.1; ch16; ch18) | The copied list page has `defaultRoute` `list_modal_page`, and the app has no such route. | Related fact only: a modal open with a `route` that no route row has does nothing and logs nothing. `defaultRoute` itself was not tested. | partly |
| V-0105 (ch03 "Rows on the instance"), V-0128 (ch03 3.21 q. 8) | "Navigation from the shared page to the linked page is not tested." | Tested: no visible navigation in the target workspace; the linked page is loaded hidden. The same happens without the `sys_ux_dependent_route` row. | yes (no effect of the row seen) |
| V-0106 (ch03 `sys_ux_interoperable_route`) | "A row with an empty `alias_route` was not tested." | The shared page opens in the target under the `route_type` of the source route (`/now/uibm-t50/share2`). The UI Builder dialog was not opened. | yes for the empty alias |
| V-0297 (ch08 8.3.6) | two statements on what a sub page can reach | not tested | no |

## Deviations and new facts
| Where | Chapter text | What was seen |
|---|---|---|
| ch03 "Nested routes in viewports", rule for a generator | "a page that must open in the modal viewport needs a plain route too" | True for UI Builder (UIBW-10). At runtime the two routes can even point to two different screen collections: the modal gets one page and the URL gets the other. |
| ch04 4.14 (how a modal viewport opens) | "[UNSURE for the exact keys needed]" | Setting the node properties `bare`, `displayOptions`, `contents` = `{route, fields, params}` opens the route. This worked on the copy of the shipped Record page. (Test UIBT-117 did not get its own hand-made page to open with the same three values; the reason is still not known.) |

## sys_ids
See `ids.json`. Deleted and inserted again during the test: `sys_ux_dependent_route` `eeaf925d62548e1c1ec5c5f3a8b3d487`.
