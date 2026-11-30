# Z2-G-P08: Input value to client state, filter a look-up, small create form (patterns P43, P44)

**Status: PASS.** Letters Q, R, B. S not run. Route `/now/uibm-z2/gp08`.

## What was written
- State: `term` "", `query` "short_descriptionSTARTSWITHUIBM Z2", `title` "", `created` "none".
- `data[]`: `lk` look-up with `encodedQuery` = `STATE_BINDING` `query` (whole condition), `limit` 50; `create_record_1` Create Record (`GRAPHQL`, `EXPLICIT`) with `DATA_OP_SUCCEEDED` to a script that writes the new sys_id and short description to `created` and calls `api.data.lk.refresh()`.
- Three Inputs `bb0f92e8d7eff1590624bfe69d316f23` with the 31 builder properties of B1-06 (label as `TRANSLATION_LITERAL`, `code` null):
  - `input_term`: `sn_input.NOW_INPUT#VALUE_SET` -> `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` with `MAP_CONTAINER` `{propName:"term", value: EVENT_PAYLOAD_BINDING ["value"]}`.
  - `input_filter`: `VALUE_SET` -> client script: `const v = event.payload.value || ''; api.setState('query', v ? 'short_descriptionLIKE' + v : 'short_descriptionSTARTSWITHUIBM Z2');`
  - `input_title`: `VALUE_SET` -> state `title` (same form as `input_term`).
- Button "Create": `EXECUTE` on `create_record_1` with `MAP_CONTAINER` `{table:"incident", templateFields: CONCAT("short_description=", STATE_BINDING title), useSetDisplayValue:false}`.

## R
- `VALUE_SET` fires on blur only. Typing "hello" changed nothing; Tab showed "Term: hello". Enter did not fire it either (filter typed, Enter: no change; Tab: changed).
- Filter "G-P02" -> "Count: 1 query: short_descriptionLIKEG-P02"; "UIBM Z2" -> "Count: 2"; "zzqqnomatch" -> "Count: 0". The look-up runs again on every change of the bound state.
- Title "UIBM Z2 G-P08 created by Input form", Tab, "Create": "Created: 77fdfe56833c5710d6401665eeaad342 UIBM Z2 G-P08 created by Input form" (INC0010104).

## B
Opens with no repair prompt. Input term panel shows its configuration (Size, Type Text, Field layout, Value "Translatable turned on"). One warning (Performance, the EXPLICIT Create Record). Selecting an Input does not make the page dirty.

## Deviations from PATTERNS.md (P43, P44)
- The `[D]` part "the typed value goes to state by P15 with an `EVENT_PAYLOAD_BINDING`" is `[T]`: address `["value"]`.
- The `[B]`/`[D]` part "Input with `NOW_INPUT#VALUE_SET` to a client script that builds the query and calls `api.setState`" is `[T]`; `event.payload.value` holds the text.
- State the limit: `VALUE_SET` fires on blur (Tab or click elsewhere), not per key and not on Enter. For live filtering per key, `sn_input.NOW_INPUT#INPUT` (payload `fieldValue`) is the candidate; not tested here.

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
  "input_term": {
   "definition": {
    "id": "bb0f92e8d7eff1590624bfe69d316f23",
    "type": "MACROPONENT"
   },
   "elementId": "input_term",
   "elementLabel": "Input term",
   "eventMappings": [
    {
     "eventMappingId": "gp08_map_term",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_input.NOW_INPUT#VALUE_SET",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_input.NOW_INPUT#VALUE_SET",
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
        "apiName": "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
        "payload": {
         "container": {
          "propName": {
           "type": "JSON_LITERAL",
           "value": "term"
          },
          "value": {
           "binding": {
            "address": [
             "value"
            ]
           },
           "type": "EVENT_PAYLOAD_BINDING"
          }
         },
         "type": "MAP_CONTAINER"
        },
        "sysId": "32408b42ff7a10109046e490703bf176"
       },
       "operation": null,
       "targetId": "gp08_t_term",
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
   "preset": null,
   "propertyValues": {
    "align": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "autofocus": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "configAria": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "disabled": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "enableCaretSlot": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "fieldLayout": {
     "type": "JSON_LITERAL",
     "value": {
      "layout": "vertical"
     }
    },
    "helperContent": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "hideRequiredIndicator": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "invalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "Term (handler)"
     }
    },
    "landmark": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "manageInvalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "manageValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "maskConfig": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "max": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "maxlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "messages": {
     "container": [],
     "type": "LIST_CONTAINER"
    },
    "min": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "minlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "multiple": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "name": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "optional": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "pattern": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "placeholder": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "readonly": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "required": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "size": {
     "type": "JSON_LITERAL",
     "value": "md"
    },
    "step": {
     "type": "JSON_LITERAL",
     "value": "any"
    },
    "type": {
     "type": "JSON_LITERAL",
     "value": "text"
    },
    "value": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "wrapLabel": {
     "type": "JSON_LITERAL",
     "value": false
    }
   },
   "slot": null,
   "styles": null
  },
  "input_filter": {
   "definition": {
    "id": "bb0f92e8d7eff1590624bfe69d316f23",
    "type": "MACROPONENT"
   },
   "elementId": "input_filter",
   "elementLabel": "Input filter",
   "eventMappings": [
    {
     "eventMappingId": "gp08_map_filter",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_input.NOW_INPUT#VALUE_SET",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_input.NOW_INPUT#VALUE_SET",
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
        "sysId": "2e7da31d5fc831e257c88414f6147526"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp08_t_filter",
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
   "preset": null,
   "propertyValues": {
    "align": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "autofocus": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "configAria": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "disabled": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "enableCaretSlot": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "fieldLayout": {
     "type": "JSON_LITERAL",
     "value": {
      "layout": "vertical"
     }
    },
    "helperContent": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "hideRequiredIndicator": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "invalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "Filter (script)"
     }
    },
    "landmark": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "manageInvalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "manageValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "maskConfig": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "max": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "maxlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "messages": {
     "container": [],
     "type": "LIST_CONTAINER"
    },
    "min": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "minlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "multiple": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "name": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "optional": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "pattern": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "placeholder": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "readonly": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "required": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "size": {
     "type": "JSON_LITERAL",
     "value": "md"
    },
    "step": {
     "type": "JSON_LITERAL",
     "value": "any"
    },
    "type": {
     "type": "JSON_LITERAL",
     "value": "text"
    },
    "value": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "wrapLabel": {
     "type": "JSON_LITERAL",
     "value": false
    }
   },
   "slot": null,
   "styles": null
  },
  "input_title": {
   "definition": {
    "id": "bb0f92e8d7eff1590624bfe69d316f23",
    "type": "MACROPONENT"
   },
   "elementId": "input_title",
   "elementLabel": "Input title",
   "eventMappings": [
    {
     "eventMappingId": "gp08_map_title",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_input.NOW_INPUT#VALUE_SET",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_input.NOW_INPUT#VALUE_SET",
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
        "apiName": "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
        "payload": {
         "container": {
          "propName": {
           "type": "JSON_LITERAL",
           "value": "title"
          },
          "value": {
           "binding": {
            "address": [
             "value"
            ]
           },
           "type": "EVENT_PAYLOAD_BINDING"
          }
         },
         "type": "MAP_CONTAINER"
        },
        "sysId": "32408b42ff7a10109046e490703bf176"
       },
       "operation": null,
       "targetId": "gp08_t_title",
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
   "preset": null,
   "propertyValues": {
    "align": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "autofocus": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "configAria": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "disabled": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "enableCaretSlot": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "fieldLayout": {
     "type": "JSON_LITERAL",
     "value": {
      "layout": "vertical"
     }
    },
    "helperContent": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "hideRequiredIndicator": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "invalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "label": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "Title"
     }
    },
    "landmark": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "manageInvalid": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "manageValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "maskConfig": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "max": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "maxlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "messages": {
     "container": [],
     "type": "LIST_CONTAINER"
    },
    "min": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "minlength": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "multiple": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "name": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "optional": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "pattern": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "placeholder": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "readonly": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "required": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "size": {
     "type": "JSON_LITERAL",
     "value": "md"
    },
    "step": {
     "type": "JSON_LITERAL",
     "value": "any"
    },
    "type": {
     "type": "JSON_LITERAL",
     "value": "text"
    },
    "value": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "wrapLabel": {
     "type": "JSON_LITERAL",
     "value": false
    }
   },
   "slot": null,
   "styles": null
  },
  "button_create": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_create",
   "elementLabel": "Button create",
   "eventMappings": [
    {
     "eventMappingId": "gp08_map_create",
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
       "event": null,
       "operation": {
        "dataBrokerId": "beda4252770300108d070d74c810618f",
        "operationName": "EXECUTE",
        "parentResourceId": "create_record_1",
        "payload": {
         "container": {
          "table": {
           "type": "JSON_LITERAL",
           "value": "incident"
          },
          "templateFields": {
           "transform": {
            "operands": {
             "container": [
              {
               "type": "JSON_LITERAL",
               "value": "short_description="
              },
              {
               "binding": {
                "address": [
                 "title"
                ]
               },
               "type": "STATE_BINDING"
              }
             ],
             "type": "LIST_CONTAINER"
            },
            "operator": "CONCAT"
           },
           "type": "CLIENT_TRANSFORM"
          },
          "useSetDisplayValue": {
           "type": "JSON_LITERAL",
           "value": false
          }
         },
         "type": "MAP_CONTAINER"
        }
       },
       "targetId": "gp08_t_create",
       "type": "DATABROKER_OP"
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
      "message": "Create"
     }
    }
   },
   "slot": null,
   "styles": {}
  }
 },
 "data": [
  {
   "definition": {
    "id": "b997a84053021010cbc2ddeeff7b1228",
    "type": "COMPOSITE"
   },
   "elementId": "lk",
   "elementLabel": "Look Up Records 1",
   "eventMappings": [],
   "inputValues": {
    "encodedQuery": {
     "binding": {
      "address": [
       "query"
      ]
     },
     "type": "STATE_BINDING"
    },
    "limit": {
     "type": "JSON_LITERAL",
     "value": "50"
    },
    "offset": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "orderBy": {
     "type": "JSON_LITERAL",
     "value": "number"
    },
    "queryCategory": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "returnFieldMetadata": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "returnFields": {
     "type": "JSON_LITERAL",
     "value": "number,short_description"
    },
    "sortType": {
     "type": "JSON_LITERAL",
     "value": "asc"
    },
    "table": {
     "type": "JSON_LITERAL",
     "value": "incident"
    }
   },
   "readEvaluationMode": "EAGER"
  },
  {
   "definition": {
    "id": "beda4252770300108d070d74c810618f",
    "type": "GRAPHQL"
   },
   "elementId": "create_record_1",
   "elementLabel": "Create Record 1",
   "eventMappings": [
    {
     "eventMappingId": "gp08_map_created",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_uxf.DATA_OP_SUCCEEDED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_uxf.DATA_OP_SUCCEEDED",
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
        "sysId": "a4014e56c182d72d00d424ea0d58a1a1"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp08_t_created",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "inputValues": {
    "table": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "templateFields": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "useSetDisplayValue": {
     "type": "JSON_LITERAL",
     "value": null
    }
   },
   "readEvaluationMode": "EXPLICIT"
  }
 ]
}
```

## sys_ids created

| Table | sys_id |
|---|---|
| `sys_ux_screen_type` | `350dcc3b2a5ef3fbb0a67a8e4cb14cf6` |
| `sys_ux_app_route` | `ff99bbcaa747d1d9c8b99beab08de7d2` |
| `sys_ux_macroponent` | `f3db6f2d1aaf7f2ca4c273e27d77a931` |
| `sys_ux_screen` | `b10f58b55f1a890c5bd1de4fdc88a71a` |
| `sys_uib_screen_test_values` | `7af7c9315bafa287d6bde99c01553015` |
| `sys_ux_client_script` | `2e7da31d5fc831e257c88414f6147526` |
| `sys_ux_client_script` | `a4014e56c182d72d00d424ea0d58a1a1` |
| `incident INC0010104 (made by the test)` | `77fdfe56833c5710d6401665eeaad342` |
