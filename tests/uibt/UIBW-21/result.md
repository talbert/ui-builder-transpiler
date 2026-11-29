# UIBW-21: runtime DOM of a page with a list controller

**Status: PASS.** Letter R, read only. dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Page read: `/now/uibm-s10/b10/incident/-1` (sweep page "UIBM S10 b10 Presets default", macroponent `ff6f2ca9bd421c82dfdfbb83b0138775`; its `data` has two `CONTROLLER` entries: `record` and `list_controller`). Nothing was written.

Elements whose tag starts with `macroponent-` (through all shadow roots):
| Tag | `component-id` | Size, display | Parent |
|---|---|---|---|
| `macroponent-f51912f4…` (Unified Navigation shell) | hash only | 1512x806 | `body` |
| `macroponent-c276387c…` (Workspace App Shell) | hash only | 1512x754 | `sn-canvas-experience-shell` |
| `macroponent-ff6f2ca9…` (the page) | hash only | 1512x754 | `screen-action-transformer-<screen sys_id>` |
| `macroponent-67ee2538…` | `<page id>-record` | 0x0, `display` inline | a `div` of the page |
| `macroponent-1c65a308…` | **`<page id>-list_controller`** | 0x0, **`style="display: none"`** | a `div` of the page |

So each controller of `data` is a child `macroponent-<sys_id>` element of the page, and its `component-id` ends with the data `elementId`. The list controller has the inline style `display: none`; the record controller has no such style but no size. The tag's sys_id is the macroponent of the controller, not the id in `data[].definition.id` (`5865e308…` for the list controller).

The chain above it was read on `/now/uibm-tw10/home`: `macroponent-f519…` > `sn-canvas-appshell-root` > `sn-canvas-appshell-layout` > `sn-canvas-appshell-main` > `sn-canvas-experience-shell` > `macroponent-c276…` > `sn-canvas-chrome-state` > `sn-canvas-root` > `sn-canvas-layout` > `sn-canvas-tabsdata` > `sn-canvas-main` > `sn-canvas-screen` > `screen-action-transformer-<screen sys_id>` > `macroponent-<page sys_id>`.

Second page: `/now/uibm-t50/list` (shipped page "List" of `sn_uib_base_aw`). Its `CLIENT_STATE` data entry `list_navigation_information` shows as the element `sn-list-navigation-client` with `component-id` `<page id>-list_navigation_information` (1464x714: it wraps the content). So the suffix rule holds for other data element kinds too, but the tag is not always `macroponent-<n>`.

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the DOM chain report" | Confirmed, with two additions: the record controller is not `display: none`; a client-state element has its own tag. | yes |
