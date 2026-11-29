# UIBW-16: blank `sys_ux_screen.screen_type`

**Status: PASS.** Letters Q, R, B, N. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Same experience and screen as UIBW-15 (`../UIBW-15/patches.json`, `../UIBW-15/screen.json`).

| Where | With `screen_type` empty |
|---|---|
| Table API | accepted (HTTP 200) |
| Runtime `/now/uibm-tw15/home` | title "Not found \| UIBM TW15 \| ServiceNow", text "Page not found" (the same as UIBW-15) |
| UI Builder experience page | the experience opens normally; the page is listed with **zero variants: "UIBM TW15 Home (0)"**. The experience is not blank. |
| UI Builder editor | not opened in this state |

Repair: `PATCH` `screen_type` back; UI Builder shows "UIBM TW15 Home (1)" again.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the blank experience report" | Not a blank experience on 30.1.12: the page stays in the list with the count (0), and the runtime gives "Page not found". | yes |
