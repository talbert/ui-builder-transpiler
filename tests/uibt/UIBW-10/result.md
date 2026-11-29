# UIBW-10: `parent_macroponent_composition_element_id` = `modalContainerViewport` on a route

**Status: PASS (the report is confirmed on 30.1.12).** Letters Q, R, B. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Experience "UIBM TW10" (`uibm-tw10`, copy of Gen C, `records.json`, Table API; registry `e5002316a3d51e9681d3bf817fda4721`). Route `b2946b6232518954fd864576ebcd05f3` (`route_type` `home`). Patches: `patches.json`. Read-back: `routes.json`.

| State of the routes | UI Builder experience page | Runtime `/now/uibm-tw10/home` |
|---|---|---|
| one route, field empty (start) | page "UIBM TW10 Home (1)" in the list | renders "Clicks: 0" |
| one route, field = `modalContainerViewport` | **"There are no pages in this experience yet"**: the page is gone from the list | still renders in the main content (`sn-canvas-main` > `sn-canvas-screen`), not in a modal; both `now-modal` elements closed |
| first route empty again + a second route "UIBM TW10 Home modal route" `1e0879da83305710d6401665eeaad361` that differs only in this field (same `route_type`, same `screen_type`) | page "UIBM TW10 Home (1)" is back, listed once | renders in the main content as before |

The record list of the experience settings (Landing path) was not read in the middle state.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "Hidden page after a route edit" (Vancouver, Washington; "Xanadu was fine") | UI Builder 30.1.12 still hides a page whose only route has `modalContainerViewport`. The two-route form brings it back. The platform accepts two routes with the same `route_type` in one app config. | yes |
| rule for the generator | A page that must open in the modal viewport needs a plain route too, or UI Builder cannot list it. Which of the two routes the runtime uses for a modal open was not tested. | new rule, partly |

Also in this experience: the List node of UIBW-18 and the theme row of UIBT-F1.
