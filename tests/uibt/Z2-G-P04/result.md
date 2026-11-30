# Z2-G-P04: repeater over look-up results, item binding in handler payloads (pattern P28)

**Status: PASS.** Letters Q, R, B, S. Route `/now/uibm-z2/gp04`.

## What was written
- `data[]`: `lk` = Look up multiple records (`b997a84053021010cbc2ddeeff7b1228`, `COMPOSITE`, `EAGER`) on `incident`, `active=true`, `returnFields` `number,short_description,sys_id`, `limit` "5", order by number. `mu` = the mutating transform broker "UIBM T111 Mutate" (`713db8ef2747cf7d4c0a6be23a07cac6`, `TRANSFORM`, `EXPLICIT`, input `who`) of UIBT-111, with `sn_uxf.DATA_OP_SUCCEEDED` to a client script that writes `event.payload.data.output.text` to state `opout`.
- `REPEATER` node: `repeatWith` = `DATA_OUTPUT_BINDING` `["lk","results"]`, `propertyValues` `{}`, `overrides.layout` `null`, TWO children (a Heading and a Button) directly in `overrides.composition`.
- Heading label = `CONCAT` of `REPEATER_ITEM_BINDING` `["number","displayValue"]` and `["short_description","displayValue"]` (category `value`).
- Button "Pick", one click mapping, two targets: (1) `sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED` with `MAP_CONTAINER` `{propName:"picked", value: CONCAT(item ["_row_data","uniqueValue"], " | ", item ["sys_id","value"], " | ", item ["number","displayValue"])}`; (2) `DATABROKER_OP` `EXECUTE` on `mu` with `MAP_CONTAINER` `{who: REPEATER_ITEM_BINDING ["_row_data","uniqueValue"]}`.

## R
Five rows INC0000002, INC0000003, INC0000007, INC0000015, INC0000016, each with its own "Pick" button. A click on the second "Pick" gave "Picked: e8caedcbc0a80164017df472f39eaed1 | e8caedcbc0a80164017df472f39eaed1 | INC0000003" (the sys_id of INC0000003, checked with now-sdk) and "Mutate output: mutate e8caedcbc0a80164017df472f39eaed1 @1795930800676". So an item binding works inside an EVENT payload and inside a `DATABROKER_OP` payload; `["_row_data","uniqueValue"]` and `["sys_id","value"]` give the same value when `sys_id` is in `returnFields`.

## B
Opens with no repair prompt. Tree: Body > Heading 1, Heading picked, Heading op, Repeater 1 > Rep heading, Rep button. Repeater 1 panel: "Repeater data", Data array = pill `lk > results ([{"_row_data...)`. One issue, a warning (not an error): "This data broker is not eligible for early evaluation ..." on "UIBM T111 Mutate 1" (category Performance). Editor stage shows the five rows.

## S
After the "Got it" tip and a dismiss of the warning card the Save button was active; Save with no content change. Diff of `sys_ux_macroponent`: only `bundles` "" -> "[]" and `sys_mod_count` 0 -> 1. Composition, data, state, layout unchanged.

## Deviations from PATTERNS.md (P28)
- None in the shapes. P28's `repeatWith` and item binding `[S]` parts are now `[T]`. Addition: two children directly under the repeater work with `overrides.layout` = `null` (no container needed). Item bindings work in handler payloads (state event and data broker operation).
- An `EXPLICIT` data resource always gets the warning "not eligible for early evaluation" in the editor. It is not an error.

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
  "repeater_1": {
   "definition": {
    "id": "REPEATER",
    "type": "REPEATER"
   },
   "elementId": "repeater_1",
   "elementLabel": "Repeater 1",
   "eventMappings": [],
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": null
   },
   "overrides": {
    "composition": [
     {
      "definition": {
       "id": "1f6e0643eca7a637e36bd7833549ec9e",
       "type": "MACROPONENT"
      },
      "elementId": "rep_heading",
      "elementLabel": "Rep heading",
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
        "transform": {
         "operands": {
          "container": [
           {
            "binding": {
             "address": [
              "number",
              "displayValue"
             ],
             "category": "value"
            },
            "type": "REPEATER_ITEM_BINDING"
           },
           {
            "type": "JSON_LITERAL",
            "value": " - "
           },
           {
            "binding": {
             "address": [
              "short_description",
              "displayValue"
             ],
             "category": "value"
            },
            "type": "REPEATER_ITEM_BINDING"
           }
          ],
          "type": "LIST_CONTAINER"
         },
         "operator": "CONCAT"
        },
        "type": "CLIENT_TRANSFORM"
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
      "elementId": "rep_button",
      "elementLabel": "Rep button",
      "eventMappings": [
       {
        "eventMappingId": "gp04_map_pick",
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
           "apiName": "sn_uxf.MACROPONENT_STATE_UPDATE_REQUESTED",
           "payload": {
            "container": {
             "propName": {
              "type": "JSON_LITERAL",
              "value": "picked"
             },
             "value": {
              "transform": {
               "operands": {
                "container": [
                 {
                  "binding": {
                   "address": [
                    "_row_data",
                    "uniqueValue"
                   ],
                   "category": "value"
                  },
                  "type": "REPEATER_ITEM_BINDING"
                 },
                 {
                  "type": "JSON_LITERAL",
                  "value": " | "
                 },
                 {
                  "binding": {
                   "address": [
                    "sys_id",
                    "value"
                   ],
                   "category": "value"
                  },
                  "type": "REPEATER_ITEM_BINDING"
                 },
                 {
                  "type": "JSON_LITERAL",
                  "value": " | "
                 },
                 {
                  "binding": {
                   "address": [
                    "number",
                    "displayValue"
                   ],
                   "category": "value"
                  },
                  "type": "REPEATER_ITEM_BINDING"
                 }
                ],
                "type": "LIST_CONTAINER"
               },
               "operator": "CONCAT"
              },
              "type": "CLIENT_TRANSFORM"
             }
            },
            "type": "MAP_CONTAINER"
           },
           "sysId": "32408b42ff7a10109046e490703bf176"
          },
          "operation": null,
          "targetId": "gp04_t_state",
          "type": "EVENT"
         },
         {
          "broker": null,
          "clientScript": null,
          "conditional": null,
          "declarativeAction": null,
          "event": null,
          "operation": {
           "dataBrokerId": "713db8ef2747cf7d4c0a6be23a07cac6",
           "operationName": "EXECUTE",
           "parentResourceId": "mu",
           "payload": {
            "container": {
             "who": {
              "binding": {
               "address": [
                "_row_data",
                "uniqueValue"
               ],
               "category": "value"
              },
              "type": "REPEATER_ITEM_BINDING"
             }
            },
            "type": "MAP_CONTAINER"
           }
          },
          "targetId": "gp04_t_exec",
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
         "message": "Pick"
        }
       }
      },
      "slot": null,
      "styles": {}
     }
    ],
    "layout": null
   },
   "preset": null,
   "propertyValues": {},
   "repeatWith": {
    "binding": {
     "address": [
      "lk",
      "results"
     ]
    },
    "type": "DATA_OUTPUT_BINDING"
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
     "type": "JSON_LITERAL",
     "value": "active=true"
    },
    "limit": {
     "type": "JSON_LITERAL",
     "value": "5"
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
     "value": "number,short_description,sys_id"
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
    "id": "713db8ef2747cf7d4c0a6be23a07cac6",
    "type": "TRANSFORM"
   },
   "dependencies": {},
   "elementId": "mu",
   "elementLabel": "UIBM T111 Mutate 1",
   "eventMappings": [
    {
     "eventMappingId": "gp04_map_opok",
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
        "sysId": "d1f72cdc1db9ef7f9f4f45f1dbb9a833"
       },
       "conditional": null,
       "declarativeAction": null,
       "event": null,
       "operation": null,
       "targetId": "gp04_t_opok",
       "type": "CLIENT_SCRIPT"
      }
     ]
    }
   ],
   "inputValues": {
    "who": {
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
| `sys_ux_screen_type` | `ecfe948ec3e50e46003d49bd61969309` |
| `sys_ux_app_route` | `869fcff75315d52f8b91845d7e2d8c2e` |
| `sys_ux_macroponent` | `33325b8b9006935f501d7c4a7f288fda` |
| `sys_ux_screen` | `f299bdf7f7567979e087d2075a40771e` |
| `sys_uib_screen_test_values` | `e94093289112e7aeb1b80e40d41ae5d3` |
| `sys_ux_client_script` | `d1f72cdc1db9ef7f9f4f45f1dbb9a833` |
