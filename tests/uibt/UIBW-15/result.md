# UIBW-15: blank `sys_ux_screen.macroponent`

**Status: PASS.** Letters Q, R, B, N. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Experience "UIBM TW15" (`uibm-tw15`, copy of Gen C, `records.json`; registry `f731a5398049d3a0ba8a044b2c2db668`, screen `b347ab39cc29475fb11a1137b5a2caf1`, macroponent `b9884fb4a2d44cba25011dff62086859`). Patches: `patches.json`.

| Where | With `macroponent` empty |
|---|---|
| Table API | the `PATCH` is accepted (HTTP 200); no rule stops it |
| Runtime `/now/uibm-tw15/home` | browser title "Not found \| UIBM TW15 \| ServiceNow"; the shell renders and the content area shows the empty-state picture with the text "Page not found". No console error was captured. |
| UI Builder experience page | the page is still listed: "UIBM TW15 Home (1)", `/home/`, Landing |
| UI Builder editor (`/now/builder/ui/edit/experience/<registry>/<route>/<screen>`) | the frame opens with the page and variant name, the stage stays on "Loading...", the content tree is empty, the right panel says **"Can't edit. There is an unknown issue."** A "Saving..." text is in the DOM, but nothing was written: the screen row kept `sys_mod_count` 1 and no new macroponent was made. |

Repair: `PATCH` `sys_ux_screen.macroponent` back to the page macroponent. The next load of the runtime URL rendered "Clicks: 0" at once (no cache flush). The documented repair steps of the vendor were not looked up; this is the direct repair.

| Statement | What the test showed | Settled |
|---|---|---|
| ch16 16.9.6 "the official repair steps" | Error picture recorded; setting the reference again is enough. | yes for the symptom and the direct repair |
