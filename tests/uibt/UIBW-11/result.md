# UIBW-11: modeless dialog on a record page

**Status: PASS, runtime in part.** Letters B, S, Q, R (closed dialog only). dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Page "UIBM TW11 Record" in the experience "UIBM S-F3": made in UI Builder with Create new page > template "Standard record" (URL `/now/uibm-s-f3/uibm-tw11-record/{table}/{sysId}`; route `743bb55a83705710d6401665eeaad3ff`, screen `6d3bf55a83705710d6401665eeaad3c3`, macroponent `bc3bf55a83705710d6401665eeaad30d`). Then Content > Overlays > Modeless dialogs > "+" > Modeless dialog, Save. Row after the save: `macroponent-after.json`.

| Field | Before | After |
|---|---|---|
| `composition` root nodes | `confirm_modal`, `modalContainerViewport` (`MACROPONENT_VIEWPORT`), `reference_info_popover`, `resizable_panes`, `top_container`, `ribbon_container`, `warning_messages_container`, `domain_form_layout` | the same 8 + **`repeater_1`** (`definition` `{"id":"REPEATER","type":"REPEATER"}`, with a `preset`) as the last root node (index 8) |
| inside `repeater_1` | | `overrides.composition[0]` = `conditional_1` (`CONDITIONAL`; condition `compositionId` EQUAL `modeless_dialog_default`) > item `modeless_dialog_default` (definition `49f8386797ee87db5a39da2e3d7a39c3`, `bundleLink` root, preset `31fdb4e14399311025f01220bfb8f2e6` with `controllerElementId` `modeless_dialog_controller`) > `container` (slot `content`) |
| `layout.default.items` | `top_container`, `ribbon_container`, `warning_messages_container`, `resizable_panes`, `domain_form_layout` | the same 5 + **`{"element_id":"repeater_1","styles":{}}`** at the end |
| `data` | `record`, `agent_assist_search_prefetch_1` | + `modeless_dialog_controller` (`CONTROLLER`) |
| `bundles` | empty | one entry: `definitionId` `50436e784311311011d75aaa3ab8f296`, `instanceId` `_1`, name "Modeless dialog 1", `useByReference` false |

So on a record page the placeholder is the same as on a plain page (sweep B1-08): a root `REPEATER` that is also a normal item of the page layout, after the last body item. It is not put into the tabs and not into `resizable_panes`.

Runtime (`/now/uibm-s-f3/uibm-tw11-record/incident/0c67638008004b1ea9921d75c2d0e855`, dialog never opened): the page renders; no DOM element has a `component-id` that ends with `repeater_1` or `conditional_1`, and no modeless element exists; the page does not scroll (`scrollHeight` 806 = window). Tabs "Task SLAs", "Child Incidents", "Details" were selected one after the other: the same sizes each time, no extra space.

Not done: opening the dialog and then switching tabs (the reported fault may need an open dialog).

| Statement | What the test showed | Settled |
|---|---|---|
| web note "the modeless dialog report" | Storage place found (table above). With a closed dialog the placeholder takes no space and tab switches change nothing. | partly |
