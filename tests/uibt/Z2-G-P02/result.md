# Z2-G-P02 and G-P03: Update Record and Delete Record written by hand (patterns P41, P42)

**Status: PASS** (G-P02 and G-P03). Letters Q, R, N, B. S not run. Route `/now/uibm-z2/gp02`. G-P03 is on the same page; `tests/uibt/Z2-G-P03/result.md` points here.

## What was written
- Test records (Table API POST to `incident`): INC0010102 "UIBM Z2 G-P02 update target" (`618c72de83f85710d6401665eeaad370`) and INC0010103 "UIBM Z2 G-P03 delete target".
- `data[]`: `update_record_1` = Update Record `9b4b978353211010cbc2ddeeff7b1245` (`GRAPHQL`, `EXPLICIT`), stored inputs as the builder writes them (UIBS-07): `recordId` "", `table` "", `templateFields` "", `useSetDisplayValue` null. `delete_record_1` = Delete Record `00cd9b8353211010cbc2ddeeff7b1205` (`GRAPHQL`, `EXPLICIT`), `recordId` "", `table` "". Both map `sn_uxf.DATA_OP_SUCCEEDED` and `sn_uxf.DATA_OP_FAILED` to a client script that shows the payload. A look-up `lk` lists `short_descriptionSTARTSWITHUIBM Z2 G-P0`.
- Button "Update": `DATABROKER_OP` `EXECUTE` with `MAP_CONTAINER` `{table:"incident", recordId:"<sys_id>", templateFields:"short_description=UIBM Z2 G-P02 updated by Update Record^urgency=1", useSetDisplayValue:false}`.
- Button "Update empty" (N): `EXECUTE` with `JSON_LITERAL` `{}`.
- Button "Delete": `EXECUTE` with `MAP_CONTAINER` `{table:"incident", recordId:"<sys_id of INC0010103>"}`.
- Button "Refresh": `REFRESH` on `lk`.

## R
- "Update empty" (N): `DATA_OP_FAILED` fired with `{"dataElemId":"update_record_1","operation":"EXECUTE","errors":[{"message":"Invalid syntax with ANTLR error 'token recognition error at: '.a' at line 2 column 7'","errorType":"InvalidSyntax","locations":[{"line":2,"column":7}]}],"__uxfCompositionElId":"<screen>"}`. Nothing changed. (Create Record with `{}` "succeeded" as a no-op in UIBT-208; Update Record FAILS instead.)
- "Update": `DATA_OP_SUCCEEDED` with `data.output.data.GlideRecord_Mutation.update_incident` = `{sys_id:{value}, short_description:{value, displayValue}, urgency:{value:"1", displayValue:"1 - High"}}`. So the output holds the fields named in `templateFields`. The record changed (now-sdk: short description and urgency 1, `sys_mod_count` 1).
- "Delete": `DATA_OP_SUCCEEDED` with `data.output.data.GlideRecord_Mutation.delete_incident` = `{modified_count: 1}`. INC0010103 is gone (now-sdk query returns 0 rows).
- The look-up did not refresh by itself; after "Refresh": "Rows: 1 / first: INC0010102 UIBM Z2 G-P02 updated by Update Record urgency 1 - High".

## B
Opens with no repair prompt. Data resources: Delete Record 1, Look Up Records 1, Update Record 1. Two warnings (Performance, "not eligible for early evaluation") for Update Record 1 and Delete Record 1. No error.

## Deviations from PATTERNS.md (P41, P42)
- P41 and P42 list only the transform-broker form as tested. Now the "Update Record" and "Delete Record" resources are `[T]` with this payload: Update = `table`, `recordId`, `templateFields` (encoded query style `field=value^field=value`), `useSetDisplayValue`; Delete = `table`, `recordId`.
- As with Create Record (UIBT-208), `EXECUTE` uses only the operation payload; the stored `inputValues` stay empty.
- Output paths: `event.payload.data.output.data.GlideRecord_Mutation.update_<table>` (fields of `templateFields` plus `sys_id`) and `...delete_<table>.modified_count`.
- An empty payload on Update Record fires `DATA_OP_FAILED` (GraphQL syntax error), unlike Create Record.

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
  "button_update": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_update",
   "elementLabel": "Button update",
   "eventMappings": [
    {
     "eventMappingId": "gp02_map_update",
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
        "dataBrokerId": "9b4b978353211010cbc2ddeeff7b1245",
        "operationName": "EXECUTE",
        "parentResourceId": "update_record_1",
        "payload": {
         "container": {
          "recordId": {
           "type": "JSON_LITERAL",
           "value": "618c72de83f85710d6401665eeaad370"
          },
          "table": {
           "type": "JSON_LITERAL",
           "value": "incident"
          },
          "templateFields": {
           "type": "JSON_LITERAL",
           "value": "short_description=UIBM Z2 G-P02 updated by Update Record^urgency=1"
          },
          "useSetDisplayValue": {
           "type": "JSON_LITERAL",
           "value": false
          }
         },
         "type": "MAP_CONTAINER"
        }
       },
       "targetId": "gp02_t_update",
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
      "message": "Update"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "button_update_empty": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_update_empty",
   "elementLabel": "Button update empty",
   "eventMappings": [
    {
     "eventMappingId": "gp02_map_update_empty",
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
        "dataBrokerId": "9b4b978353211010cbc2ddeeff7b1245",
        "operationName": "EXECUTE",
        "parentResourceId": "update_record_1",
        "payload": {
         "type": "JSON_LITERAL",
         "value": {}
        }
       },
       "targetId": "gp02_t_update_empty",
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
      "message": "Update empty"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "button_delete": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_delete",
   "elementLabel": "Button delete",
   "eventMappings": [
    {
     "eventMappingId": "gp03_map_delete",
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
        "dataBrokerId": "00cd9b8353211010cbc2ddeeff7b1205",
        "operationName": "EXECUTE",
        "parentResourceId": "delete_record_1",
        "payload": {
         "container": {
          "recordId": {
           "type": "JSON_LITERAL",
           "value": "bd8c72de83f85710d6401665eeaad3e3"
          },
          "table": {
           "type": "JSON_LITERAL",
           "value": "incident"
          }
         },
         "type": "MAP_CONTAINER"
        }
       },
       "targetId": "gp03_t_delete",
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
      "message": "Delete"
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
    "id": "9b4b978353211010cbc2ddeeff7b1245",
    "type": "GRAPHQL"
   },
   "elementId": "update_record_1",
   "elementLabel": "Update Record 1",
   "eventMappings": [
    {
     "eventMappingId": "gp02_upd_ok",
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
        "sysId": "da04ecdfe1777dd27e54df91b54f0a86"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp02_upd_t_ok",
       "type": "CLIENT_SCRIPT"
      }
     ]
    },
    {
     "eventMappingId": "gp02_upd_fail",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_uxf.DATA_OP_FAILED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_uxf.DATA_OP_FAILED",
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
        "sysId": "da04ecdfe1777dd27e54df91b54f0a86"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp02_upd_t_fail",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "inputValues": {
    "recordId": {
     "type": "JSON_LITERAL",
     "value": ""
    },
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
  },
  {
   "definition": {
    "id": "00cd9b8353211010cbc2ddeeff7b1205",
    "type": "GRAPHQL"
   },
   "elementId": "delete_record_1",
   "elementLabel": "Delete Record 1",
   "eventMappings": [
    {
     "eventMappingId": "gp02_del_ok",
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
        "sysId": "da04ecdfe1777dd27e54df91b54f0a86"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp02_del_t_ok",
       "type": "CLIENT_SCRIPT"
      }
     ]
    },
    {
     "eventMappingId": "gp02_del_fail",
     "isConfiguration": false,
     "offRowStorageId": null,
     "sourceEventApiName": "sn_uxf.DATA_OP_FAILED",
     "sourceEventCorrelationId": null,
     "sourceEventDefinition": {
      "apiName": "sn_uxf.DATA_OP_FAILED",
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
        "sysId": "da04ecdfe1777dd27e54df91b54f0a86"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp02_del_t_fail",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "inputValues": {
    "recordId": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "table": {
     "type": "JSON_LITERAL",
     "value": ""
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
| `sys_ux_screen_type` | `bea717d5a75273479d30693204c266f3` |
| `sys_ux_app_route` | `cb6a3250977566b675d6377db4e7f7a4` |
| `sys_ux_macroponent` | `c651b6a433dc7ab3ccbc07f8860009c5` |
| `sys_ux_screen` | `68727deb5d99146214e8fc2bf1216a64` |
| `sys_uib_screen_test_values` | `3af784905a7690fcc0d73405c3caeee6` |
| `sys_ux_client_script` | `da04ecdfe1777dd27e54df91b54f0a86` |
| `incident (INC0010102, kept)` | `618c72de83f85710d6401665eeaad370` |
| `incident (INC0010103, deleted by the test)` | `(gone)` |
