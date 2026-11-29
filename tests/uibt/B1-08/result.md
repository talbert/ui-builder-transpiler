# B1-08 Overlay sweep: result

Status: **PASS (all 8 overlay kinds the panel offers were added and read)**. Run 2026-11-28, about 14:34 to 14:38 Denver time, dev435256, UI Builder 30.1.12.

Page: route `b108`, page `sys_ux_macroponent` `f6b1237e2de6b12711a3291eaddcb360`, screen `efdf7f12ff3e91165b7688a4072b0c81`.
Reads: `mp-01-overlays.json` (the 8 overlays), `mp-02-handlers.json` (plus 14 handlers on Button 1), `screen-02.json`, `events-relay-02.json`, `overlay-definitions.json` and `overlay-events.json` (the component rows and their events).

## What the Overlays panel offers
- Modals +: Alert, Confirm, Confirm and destroy, Custom, Iframe, Viewport Modal (6).
- Modeless dialogs +: Modeless dialog (1).
- Popovers +: Custom popover (1).

## Which field holds overlays
There is no overlay field. Every overlay is a ROOT node of `sys_ux_macroponent.composition`.
- Modals and popovers are NOT in `layout.default.items`. The page layout lists only `button_1` and `repeater_1`.
- The modeless dialog is a bundle: its root is a `REPEATER` node, and that node IS in `layout.default.items` (`{"element_id":"repeater_1"}`, no `styles` key).
- Overlay nodes have 9 to 11 keys. None has `isHero`, `isNonDestructive` or `items`. `styles` is `null`, `slot` is `null`, `preset` is `null` (modals, popover).

## Catalogue
| Overlay | `elementId` | `definition` | Property keys with the default values | Children | Events of the component (`sys_ux_event.event_name`) |
|---|---|---|---|---|---|
| Alert | `alert_1` | `05d8b1515b230010b913cbd59b81c71a`, `MACROPONENT` ("Alert Modal") | `headerLabel` "Modal header", `content` "Modal body copy goes here", `buttonLabel` "Got it" (three `TRANSLATION_LITERAL`), `hasNoMargin` false, `size` "md", `preventDefaultAction` false, `defer` true, `enableResizable` false, `resizableMinHeight` 133, `resizableMinWidth` 420, `resizableMaxHeight` null, `resizableMaxWidth` null | none, no `overrides` key | `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#OPENED` |
| Confirm | `confirm_1` | `13ecfe155b630010b913cbd59b81c7d6` ("Confirm Modal") | as Alert, but `primaryButtonLabel` "Yes", `secondaryButtonLabel` "Cancel", `preventDefaultPrimaryAction` false, `preventDefaultSecondaryAction` false in place of `buttonLabel` and `preventDefaultAction` (14 keys) | none | `NOW_CONFIRM_MODAL#POSITIVE_BUTTON_CLICKED`, `NOW_CONFIRM_MODAL#NEGATIVE_BUTTON_CLICKED`, `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#OPENED` |
| Confirm and destroy | `confirm_and_destroy_1` | `637fc6a75b230010b913cbd59b81c779` ("Confirm-Destroy Modal") | same 14 keys as Confirm; `headerLabel` "Are you sure you want to delete?", `content` "This can't be reversed.", `primaryButtonLabel` "Delete", `secondaryButtonLabel` "Cancel" | none | `NOW_CONFIRM_DESTROY_MODAL#CONFIRM_CLICKED`, `NOW_CONFIRM_DESTROY_MODAL#CANCEL_CLICKED`, `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#OPENED` |
| Custom | `custom_1` | `9c2e3b0978b3250ef3081204f151026a` ("Custom") | `bare` false, `defer` true, `disableDismiss` false, `enableResizable` false, `size` "md", the four `resizable...` keys (9 keys; no `labelledby`) | `overrides.composition`: three Containers `header_1`, `body_1`, `footer_1` (label "Header 1" and so on), each `slot` null; `overrides.layout` lists them in `items` | `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#OPENED` |
| Iframe | `iframe_1` | `e80108425b101010b913cbd59b81c771` ("IFrame Modal") | `headerLabel` "Modal header", `src` "", `params` null, `size` "md", `disableSandbox` false, `defer` true, `enableResizable` false, the four `resizable...` keys (11 keys) | none | `SN_CANVAS_IFRAME#CLOSED`, `CANVAS_MODAL#CLOSED`, `CANVAS_MODAL#OPENED` |
| Viewport Modal | `modal_viewport_1` | `9c2e3b0978b3250ef3081204f151026a`: the SAME id as Custom | the same 9 keys and values as Custom; the node also has `extensionPoints` | `overrides.composition`: one node `viewport_1`, `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`, `propertyValues.pageCollectionMode` true | as Custom |
| Custom popover | `custom_popover_1` | `de328a48e97cdcc50a5043e029bf0a66` ("Custom popover") | `positioningToTrigger` "auto", `hideTail` false, `disableScroll` null, `focusPanel` false, `opened` false, `configAria` null, `positions` = `{"type":"JSON_LITERAL"}` with NO `value` key | `overrides.composition` only (no `overrides.layout`): one Container `container_2` with `slot` "content"; its own layout has `width` "250px" | `NOW_POPOVER#CONTENT_HIDDEN`, `NOW_POPOVER#CONTENT_VISIBLE`, `NOW_POPOVER#OPENED_SET` |
| Modeless dialog | `repeater_1` > `conditional_1` > `modeless_dialog_default` | root: `{"id":"REPEATER","type":"REPEATER"}` with `preset.id` `a571a832434d711025f01220bfb8f2f9` and `scratchPad` `{"uib":{"type":"modeless"}}`; child `{"id":"","type":"CONDITIONAL"}`; its `conditionals[0].item` is the dialog, `definition.id` `49f8386797ee87db5a39da2e3d7a39c3` ("Modeless Dialog"), `preset.id` `31fdb4e14399311025f01220bfb8f2e6` | the saved dialog node has NO `propertyValues` key (all values come from the preset); the component has 19 properties (see `overlay-definitions.json`) | dialog child: Container `container`, `slot` "content", `bundleLink.elementType` "member" | `NOW_MODELESS_DIALOG#OPENED_SET`, `#MOUSEDOWN`, `#CLOSE`, `#MINIMIZE`, `#MAXIMIZE`, `#MOUSEUP`, `#CONTENT_VISIBLE`, `#RESIZABLE_END`, `#CLICK`, `#DOUBLE_CLICK` |

The modeless dialog also writes, outside the node:
- `sys_ux_macroponent.bundles` = `[{"definitionId":"50436e784311311011d75aaa3ab8f296","instanceId":"_1","name":"Modeless dialog 1","useByReference":false}]`;
- one entry in `sys_ux_macroponent.data`: `elementId` `modeless_dialog_controller`, `definition` `{"id":"7cac5d4077343110c9d933c1fa5a99a6","type":"CONTROLLER"}`, `bundleLinks` (`elementType` "controller"), `dependencies` `{}`, `inputValues` `{}`;
- the condition of the `CONDITIONAL`: `BINARY` `EQUAL` of a `REPEATER_ITEM_BINDING` (`address` `["compositionId"]`, `category` "value") and the literal "modeless_dialog_default";
- each bundle node carries `bundleLink` = `{bundleInstanceId:"_1", elementType:"root"|"member", originalElementId}`; both presets have `controllerElementId` "modeless_dialog_controller" and `disabledEventTargetIds` `[]`.

## How a handler refers to each overlay (all on Button 1, "Button clicked")
| Handler | Target | Reference |
|---|---|---|
| Open or close modal dialog (any of the 6 modals) | `EVENT`, `event.apiName` `global.MODAL_SELECTED_RELAY_<page sys_id>`; the screen relays it to `sn_canvas_core.MODAL_SELECTED` (`882eed4091382d3a41f1bb3f382ae089`) | payload key `modalId` = `"[component-id$='<elementId>']"`, for example `"[component-id$='alert_1']"` |
| open or close | same | `showModal` true to open, false to close ("Open modal dialog" unticked). That is the only difference. |
| Alert, Confirm, Confirm and destroy, Iframe | same | `bare` false |
| Custom, Viewport Modal | same | `bare` true (the builder set it; the node property `bare` stays false) |
| Viewport Modal | same | `viewportElementId` = `"viewport_1"` (a plain element id, not a selector); `viewportRoute`, `viewportFields`, `viewportParams` null |
| all | same | other keys: `displayOptions` null, `headerLabel` null, `preserveState` false. 10 keys in total. |
| Open popover | `EVENT`, `sn_uxf.MACROPONENT_POPOVER_OPEN_REQUESTED` (`f8988b50c3602110ebed34897940dd57`), no relay | `popoverElementId` = `"[component-id$='custom_popover_1']"`; `popoverTargetElementId` null, `popoverTriggerElement` null |
| Open modeless dialog | `DATABROKER_OP`, `operationName` `UXF#OPEN_DIALOG`, `parentResourceId` `modeless_dialog_controller`, `dataBrokerId` `7cac5d4077343110c9d933c1fa5a99a6` | payload keys `category`, `compositionId`, `dialogTitle`, `hideOthers`, `instanceId`, `minimizedTitle`, `payload` (all null with defaults); `compositionId` is the key that would name the dialog (`modeless_dialog_default`, see the condition above) [not filled in this test] |
| Close modeless dialog | `DATABROKER_OP` `UXF#CLOSE_DIALOG` | `instanceId` |
| Minimize modeless dialog | `DATABROKER_OP` `UXF#HIDE_DIALOG` | `instanceId` |
| Update modeless dialog | `DATABROKER_OP` `UXF#UPDATE_DIALOG` | `category`, `compositionId`, `dialogTitle`, `instanceId`, `isDirty`, `minimizedTitle`, `payload` |
| Dirty modeless dialog | `DATABROKER_OP` `UXF#DIRTY_DIALOG` | `instanceId`, `isDirty` |

The right panel of a modal and of the popover shows "Triggered by" with the components that open it.

## Not tested
- Opening the overlays at runtime (check R).
- The handlers inside a modeless dialog (Close dialog, Set dirty state, Set heading; row F-EDT-477).
- Position, tail and scroll bar set to other than the defaults; a page collection in the viewport modal; the scope of the `CANVAS_MODAL#...` event rows.
- One "Open or close modal dialog" target was saved with `modalId` null (a dropdown click that did not register). It is left on the page as the empty form.
