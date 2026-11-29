# UIBT-150 Rare route tables

Status: **PASS in part** (Q, R ran). Dynamic route mapping and shared route work. The linked route did nothing by itself. The inbox route opens an empty page.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation.
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).

## A. `sys_ux_dynamic_route_mapping` with `param_payload`
Rows: one `sys_ux_dynamic_route_config`, the page property `routeConfigId` on "UIBM T137 Workspace", four mappings for `cmn_cost_center` with `source_component` `list`, `simple_list`, `simplelist`, `dynamic_routing_simplelist`.
- The stock pages List and Simple List read the mappings through a data resource whose input `routeConfigId` is bound to `@context.app.routeConfigId`. The click script calls `routeMapping()` of the client script include `global.recordRoutesMapping` and emits `NAV_ITEM_SELECTED` with the result.
- The include picks the mapping whose `source_component` is **contained in the elementId** of the event source (`elementId.includes(key)`). On the Simple List page the key `list` matched; the other three did not.
- Every `{{token}}` in the payload text is replaced by the same key of the event payload, of its `fields` or of its `params`. Then the text is parsed as JSON.
- A payload with **no token at all** breaks the click: the include calls `matches.forEach` on a null match. Seen: the row click did nothing.
- Run 1 (route `simplelist`, `fields.table` = `{{table}}`): the row click opened a new tab with the simple list, not the record page. Run 3 (route `page2`): the click opened the tab "Page 2".
- The payload `title` was not used as the tab label. `params` did not show in the URL in run 1.
- Final state: a row click on a cost center in "UIBM T137 Workspace" opens Page 2.

## B. `sys_ux_interoperable_route` and a linked route
- Source route `t143` of "UIBM T138 Exp" set to `interoperable` = true. One `sys_ux_interoperable_route` with `target_experience` = the app config of "UIBM T137 Workspace", `screens` = the screen, `alias_route` = `t150alias`.
- `/now/uibm-t137/t150alias` opens the shared page inside the target workspace. `/now/uibm-t137/t143` gives "Not found": with an alias the page is reached by the alias only.
- One `sys_ux_dependent_route` row links a second route `t150linked` of the source experience to the shared route. `/now/uibm-t137/t150linked` gives "Not found". The row alone does not bring the linked page into the target.

## C. Routes to the shipped inbox and chat macroponents
- Route `inbox` > shipped page "Inbox" (`c1c621b2c336101080d6d3658940ddf9`): the tab opens, the content is empty, no error.
- Route `agent-chat` > shipped page "Agent Chat" (`e926636c53b4301033cdddeeff7b12b7`): this is the Agent Chat settings page for an admin, not the chat of an agent. It renders.
- Advanced Work Assignment and Agent Chat were not set up and no work item was assigned. A working inbox was not shown.
- A mistake on the way: both screens were first inserted with a wrong macroponent ("Catalog item VA") and corrected by PATCH before any page was opened.

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch03 3.9: what the runtime does with a linked route is not stated | A `sys_ux_dependent_route` row does not make the linked page reachable in the target experience | partly (navigation from the shared page to the linked page not tested) |
| ch03 (`sys_ux_interoperable_route`): shared pages "configured only in the platform" against the UI Builder steps | A Table API row with `alias_route` shares a page. The UI Builder dialog was not opened | partly |
| ch03 3.17: the match of `param_payload` keys with `helpers.navigate.to` is our reading | The payload text, with tokens replaced, is the payload of `NAV_ITEM_SELECTED`. `route` and `fields` act. `title` did not set the tab label. New: the `source_component` match rule and the no-token failure | yes for the mechanism; partly for each key |
| ch17c F-WSP-158: inbox and chat pages in a custom workspace, field values not observed | Rows are accepted and the routes open; the inbox page stays empty without the work assignment setup | no |
