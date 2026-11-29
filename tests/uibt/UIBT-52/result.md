# UIBT-52 Toolbar item for a custom page

Status: **PASS** (Q, R, N ran; I not run)

Files: `write-52-53-54-62-64.js` (also holds the writes of UIBT-53, 54, 62 and step 1 of 64), `records-readback.json`.

## Written
`sys_ux_macroponent` "UIBM T52 Page" (set B/C shape, one Heading), `sys_ux_screen_type`, `sys_ux_app_route` (`route_type` = `t52`), `sys_ux_screen`; PATCH of the `chrome_toolbar` property to four items: home, list, `t52` (icon `star-fill`, order 300) and `t52n` with `routeInfo.route` = `uibm-no-such-route` (order 400).

## Runtime
- Toolbar shows four icons. Star icon (tooltip "T52 page") opens a tab "T52 page" with the heading "UIBM T52 custom page" at `/now/uibm-t50/t52`.
- N: the fourth icon (tooltip "T52 no route") opens a tab "Not found" with the picture and text "Page not found". Confirms 18.6.5.
- UI Builder lists "UIBM T52 Page" (/t52/) with one variant.

## Instance changes on write
`chrome_toolbar.required_translations` recomputed from the labels on update. Macroponent stored as sent (`required_translations` `[]`).

## Deviations
None.

## sys_ids
macroponent `1298d3d7534548f0b6bba4043475e145`; screen type `5aebb9960ea94acfa489fc351f867dff`; route `1e3861c3941a4b87b3e0f5b998cb0565`; screen `a5516c8071ea4fe29565c85ed53159b1`; property `5744936ce7e9413da6ed7b6d8b0af36b`.
