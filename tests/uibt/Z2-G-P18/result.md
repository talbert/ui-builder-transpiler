# Z2-G-P18: open a Custom modal from a page event (pattern P56, example 4)

**Status: PASS** for the page part (three forms). The set F chain on the record page of "UIBM T50 Workspace" (form button -> page event -> modal) was NOT run: the PATCH that would add the modal node and a second handler target to the existing page "UIBM T50 Record Default" (40489ba3bf854b7f80a5e72f910476ed, used by UIBT-56/57) was refused by the session permission check (change of an existing shared page). The page was not changed (sys_mod_count still 2). Letters Q, R, B. Route `/now/uibm-z2/gp18`.

## What was written
- Three `sys_ux_event` rows (Global): `MODAL_SELECTED_RELAY_3b51610f0914538770c5f18913c91317` (relay; `props` copied from the UIBT-35 relay), `UIBM_Z2_GP18_OPEN`, `UIBM_Z2_GP18_OPEN2` (`props` `[]`).
- Page: `handled_events` = the two page events; `dispatched_events` = the relay; Custom modal `custom_modal_1` as an overlay root node (UIBT-35 shape) with a body heading and a "Close modal" button (relay with `showModal` false).
- `internal_event_mappings`:
  - `global.UIBM_Z2_GP18_OPEN` -> `EVENT` target `global.MODAL_SELECTED_RELAY_<mp>` (`sysId` = relay row) with the ten-key literal payload (`modalId` `[component-id$='custom_modal_1']`, `showModal` true, `headerLabel` "UIBM Z2 G-P18 modal header").
  - `global.UIBM_Z2_GP18_OPEN2` -> `EVENT` target `sn_canvas_core.MODAL_SELECTED` (`sysId` 882eed4091382d3a41f1bb3f382ae089) with the ten-key literal payload, `headerLabel` "UIBM Z2 G-P18 direct header".
- `sys_ux_screen.event_mappings`: relay -> `sn_canvas_core.MODAL_SELECTED` with ten `EVENT_PAYLOAD_BINDING` keys (UIBT-35).
- Buttons: A = client script `api.emit('UIBM_Z2_GP18_OPEN', {})`; B = client script `api.emit('UIBM_Z2_GP18_OPEN2', {})`; C = an `EVENT` target with `apiName` `global.UIBM_Z2_GP18_OPEN` (`sysId` = the event row), payload `{}`.

## R
- A: the modal opens with header "UIBM Z2 G-P18 modal header" and the body text. "Close modal" closes it.
- B: the modal opens with header "UIBM Z2 G-P18 direct header". So a page handler may target `sn_canvas_core.MODAL_SELECTED` directly; no relay and no screen mapping are used on this path.
- C: the modal opens (relay header). An `EVENT` target on a component can raise a handled event of its own page.

## B
Opens with no repair prompt and no issue. Tree: Overlays > Modals > Custom modal 1 > Modal heading, Modal close; Body > Heading 1, Button A, B, C. Client scripts listed.

## Deviations from PATTERNS.md (P56, example 4)
- The gap's two forms are now `[T]`: a page-level handler (`internal_event_mappings`) to the relay, and a page-level handler straight to `sn_canvas_core.MODAL_SELECTED` with the ten-key payload. The direct form works for a Custom modal (UIBT-117 had tried it only for the legacy Viewport Modal).
- New: a component `EVENT` target to `global.<handled event>` raises the page event (form C).
- Still a gap: the declarative action chain (set F, form button on the workspace record page) to this handler. The page event side is now tested; UIBT-57 tested the chain to a page event. Joining them is expected to work, but it was not run.

## How it was run (whole batch Z2-patterns)
- 2026-11-28, about 22:20 to 23:05 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12.
- Table API writes from an own classic tab (`fetch` + `X-UserToken`), helper `tests/uibt/Z2-common/lib.js`, page specs in `tests/uibt/Z2-common/build-z2.js`. Every page is a copy of the "UIBM Gen C" rows (set C) with new content. sys_ids = first 32 hex of SHA-256(`uibm-z2:<key>`).
- Experience "UIBM Z2 Patterns", path `uibm-z2`: `sys_ux_app_config` c89427979a562cb5696267b8d741cffd, `sys_ux_page_registry` bae5f0dd67b1acb4c787f288a945b6d9, page properties `chrome_header` 1221f8292316c7fbb7b909a0fa1e004c and `chrome_footer` a9118fca599f4af51899d504f915ac2f (`tests/uibt/Z2-common/experience-readback.json`). Route ACL not created (needs an elevated role); only admin opened the pages.
- Every POST gave 201 with the sys_id of the body. The instance changed on insert only what earlier batches saw (JSON fields stored again with sorted keys and an indent of four; `required_translations` rebuilt with `code: ""`; `sys_domain` on the screen).
- I and F not run. Read-back rows: `records-readback.json` in this folder. The key nodes and data entries in full: `key-json.json` in this folder (copied below).

## The JSON that worked (from the read-back row)

```json
{
 "nodes": {
  "button_a": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_a",
   "elementLabel": "Button A",
   "eventMappings": [
    {
     "eventMappingId": "gp18_map_a",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_button.NOW_BUTTON#CLICKED",
      "id": null,
      "type": "UXEVENT"
     },
     "sourceEventSysId": null,
     "targets": [
      {
       "broker": null,
       "clientScript": {
        "payload": {
         "type": "JSON_LITERAL",
         "value": {}
        },
        "sysId": "97b9ba8ed90172c65092af7f79aa60a8"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp18_t_a",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "extensionPoints": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": null
   },
   "isNonDestructive": false,
   "items": [],
   "overrides": null,
   "propertyValues": {
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "A: page event, handler to relay"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "button_b": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_b",
   "elementLabel": "Button B",
   "eventMappings": [
    {
     "eventMappingId": "gp18_map_b",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_button.NOW_BUTTON#CLICKED",
      "id": null,
      "type": "UXEVENT"
     },
     "sourceEventSysId": null,
     "targets": [
      {
       "broker": null,
       "clientScript": {
        "payload": {
         "type": "JSON_LITERAL",
         "value": {}
        },
        "sysId": "6d1974aacc3895e6c84cb655bd56c04d"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp18_t_b",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "extensionPoints": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": null
   },
   "isNonDestructive": false,
   "items": [],
   "overrides": null,
   "propertyValues": {
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "B: page event, handler to MODAL_SELECTED"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "button_c": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_c",
   "elementLabel": "Button C",
   "eventMappings": [
    {
     "eventMappingId": "gp18_map_c",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_button.NOW_BUTTON#CLICKED",
      "id": null,
      "type": "UXEVENT"
     },
     "sourceEventSysId": null,
     "targets": [
      {
       "broker": null,
       "clientScript": null,
       "conditional": null,
       "declarativeAction": null,
       "event": {
        "apiName": "global.UIBM_Z2_GP18_OPEN",
        "payload": {
         "type": "JSON_LITERAL",
         "value": {}
        },
        "sysId": "710cb4ead2d5643860b99e4ded6df46e"
       },
       "operation": null,
       "targetId": "gp18_t_c",
       "type": "EVENT"
      }
     ]
    }
   ],
   "extensionPoints": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": null
   },
   "isNonDestructive": false,
   "items": [],
   "overrides": null,
   "propertyValues": {
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "C: EVENT target to page event"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "custom_modal_1": {
   "definition": {
    "id": "9c2e3b0978b3250ef3081204f151026a",
    "type": "MACROPONENT"
   },
   "elementId": "custom_modal_1",
   "elementLabel": "Custom modal 1",
   "eventMappings": [],
   "extensionPoints": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": null
   },
   "isNonDestructive": false,
   "items": [],
   "overrides": {
    "composition": [
     {
      "definition": {
       "id": "1f6e0643eca7a637e36bd7833549ec9e",
       "type": "MACROPONENT"
      },
      "elementId": "modal_heading",
      "elementLabel": "Modal heading",
      "eventMappings": [],
      "extensionPoints": [],
      "isHero": false,
      "isHidden": {
       "type": "JSON_LITERAL",
       "value": null
      },
      "isNonDestructive": false,
      "items": [],
      "overrides": null,
      "propertyValues": {
       "hasNoMargin": {
        "type": "JSON_LITERAL",
        "value": false
       },
       "label": {
        "type": "JSON_LITERAL",
        "value": "UIBM Z2 G-P18 modal body text"
       },
       "level": {
        "type": "JSON_LITERAL",
        "value": "2"
       },
       "variant": {
        "type": "JSON_LITERAL",
        "value": "header-primary"
       },
       "wontWrap": {
        "type": "JSON_LITERAL",
        "value": false
       }
      },
      "slot": null,
      "styles": {}
     },
     {
      "definition": {
       "id": "d37ce8abca89d02905fed903c8e34d8e",
       "type": "MACROPONENT"
      },
      "elementId": "modal_close",
      "elementLabel": "Modal close",
      "eventMappings": [
       {
        "eventMappingId": "gp18_map_close",
        "isConfiguration": false,
        "offRowStorageId": null,
        "sourceEventApiName": "sn_button.NOW_BUTTON#CLICKED",
        "sourceEventCorrelationId": null,
        "sourceEventDefinition": {
         "apiName": "sn_button.NOW_BUTTON#CLICKED",
         "id": null,
         "type": "UXEVENT"
        },
        "sourceEventSysId": null,
        "targets": [
         {
          "broker": null,
          "clientScript": null,
          "conditional": null,
          "declarativeAction": null,
          "event": {
           "apiName": "global.MODAL_SELECTED_RELAY_3b51610f0914538770c5f18913c91317",
           "payload": {
            "type": "JSON_LITERAL",
            "value": {
             "bare": false,
             "displayOptions": null,
             "headerLabel": "UIBM Z2 G-P18 modal header",
             "modalId": "[component-id$='custom_modal_1']",
             "preserveState": false,
             "showModal": false,
             "viewportElementId": null,
             "viewportFields": null,
             "viewportParams": null,
             "viewportRoute": null
            }
           },
           "sysId": "9ec9e3797e4cd35edd257e3f81723770"
          },
          "operation": null,
          "targetId": "gp18_t_close",
          "type": "EVENT"
         }
        ]
       }
      ],
      "extensionPoints": [],
      "isHero": false,
      "isHidden": {
       "type": "JSON_LITERAL",
       "value": null
      },
      "isNonDestructive": false,
      "items": [],
      "overrides": null,
      "propertyValues": {
       "label": {
        "type": "TRANSLATION_LITERAL",
        "value": {
         "code": null,
         "comment": "",
         "message": "Close modal"
        }
       }
      },
      "slot": null,
      "styles": {}
     }
    ],
    "layout": {
     "default": {
      "children": null,
      "items": [
       {
        "element_id": "modal_heading",
        "styles": {}
       },
       {
        "element_id": "modal_close",
        "styles": {}
       }
      ],
      "root": null,
      "rules": null,
      "styles": {
       "display": "flex",
       "flex-direction": "column"
      },
      "templateId": "5832fd4d53c31010e6bcddeeff7b12db",
      "type": "flex"
     },
     "version": "3.1.0"
    }
   },
   "preset": null,
   "propertyValues": {
    "bare": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "defer": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "disableDismiss": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "enableResizable": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "resizableMaxHeight": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "resizableMaxWidth": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "resizableMinHeight": {
     "type": "JSON_LITERAL",
     "value": 133
    },
    "resizableMinWidth": {
     "type": "JSON_LITERAL",
     "value": 420
    },
    "size": {
     "type": "JSON_LITERAL",
     "value": "md"
    }
   },
   "slot": null,
   "styles": null
  }
 },
 "data": [],
 "internal_event_mappings": {
  "global.UIBM_Z2_GP18_OPEN": [
   {
    "broker": null,
    "clientScript": null,
    "conditional": null,
    "declarativeAction": null,
    "event": {
     "apiName": "global.MODAL_SELECTED_RELAY_3b51610f0914538770c5f18913c91317",
     "payload": {
      "type": "JSON_LITERAL",
      "value": {
       "bare": false,
       "displayOptions": null,
       "headerLabel": "UIBM Z2 G-P18 modal header",
       "modalId": "[component-id$='custom_modal_1']",
       "preserveState": false,
       "showModal": true,
       "viewportElementId": null,
       "viewportFields": null,
       "viewportParams": null,
       "viewportRoute": null
      }
     },
     "sysId": "9ec9e3797e4cd35edd257e3f81723770"
    },
    "operation": null,
    "targetId": "gp18_iem_relay",
    "type": "EVENT"
   }
  ],
  "global.UIBM_Z2_GP18_OPEN2": [
   {
    "broker": null,
    "clientScript": null,
    "conditional": null,
    "declarativeAction": null,
    "event": {
     "apiName": "sn_canvas_core.MODAL_SELECTED",
     "payload": {
      "type": "JSON_LITERAL",
      "value": {
       "bare": false,
       "displayOptions": null,
       "headerLabel": "UIBM Z2 G-P18 direct header",
       "modalId": "[component-id$='custom_modal_1']",
       "preserveState": false,
       "showModal": true,
       "viewportElementId": null,
       "viewportFields": null,
       "viewportParams": null,
       "viewportRoute": null
      }
     },
     "sysId": "882eed4091382d3a41f1bb3f382ae089"
    },
    "operation": null,
    "targetId": "gp18_iem_direct",
    "type": "EVENT"
   }
  ]
 },
 "handled_events": "710cb4ead2d5643860b99e4ded6df46e,85d755cbc5e9fe37261964d0e11b0179",
 "dispatched_events": "9ec9e3797e4cd35edd257e3f81723770"
}
```

## sys_ids created

| Table | sys_id |
|---|---|
| `sys_ux_screen_type` | `1c3139d48e522268a6f753bda3a61f42` |
| `sys_ux_app_route` | `93d850f8b13f16cfacaadd41e7c8ed30` |
| `sys_ux_macroponent` | `3b51610f0914538770c5f18913c91317` |
| `sys_ux_screen` | `913837a253ca7c2778fe48dbb010a7ea` |
| `sys_uib_screen_test_values` | `3dcbeda08d152989f9c5dc9a3764fd77` |
| `sys_ux_client_script` | `97b9ba8ed90172c65092af7f79aa60a8` |
| `sys_ux_client_script` | `6d1974aacc3895e6c84cb655bd56c04d` |
| `sys_ux_event relay` | `9ec9e3797e4cd35edd257e3f81723770` |
| `sys_ux_event UIBM_Z2_GP18_OPEN` | `710cb4ead2d5643860b99e4ded6df46e` |
| `sys_ux_event UIBM_Z2_GP18_OPEN2` | `85d755cbc5e9fe37261964d0e11b0179` |
