# Z2-G-P07: the Form component on a record page with a `sysId` URL parameter (pattern P33)

**Status: PASS.** Letters Q, R, B. S not run. Route `record` with `fields` = `table,sysId`: `/now/uibm-z2/record/incident/<sys_id>`.

## What was written
- Route `route_type` = `record`, `fields` = `table,sysId`; `sys_ux_macroponent.props` = two string props `table` and `sysId` (shape of UIBT-31).
- `data[]`: Form controller `029f04e053610110ac9bddeeff7b1294` (`CONTROLLER`, preset `c22a5b134fb2351043475c11b1ce0ba8`, `EAGER`) with the 12 inputs of UIBT-44, but `inputTable` = `CONTEXT_BINDING` props `table` and `inputSysId` = `CONTEXT_BINDING` props `sysId`; `isMappedToAppShell` false.
- Nodes: a Heading with the "Record title" preset (`e61aa04af8f8f7b18abc73e3f61ab4e8`); a Button "Save form" with `DATABROKER_OP` target `{dataBrokerId: <Form controller id>, operationName: "CTRL_RECORD#SAVE_FORM", parentResourceId: "record", payload: {}}` (shape seen on the stock page "Simplified Slack Setup"); the Form component `cdf8d604a3fda59e69ccd6dd407263d6` as the bundle writes its member `form_default` (B1-06): preset `{"controllerElementId":"record","disabledEventTargetIds":[],"id":"187b98f917f400e17ab765dee8b4fb04"}`, 10 literal properties, `styles` null. Only this member of the Form bundle was written: no `bundles` entry, no modal viewport, no popover, no domain layout.

## R
- `/now/uibm-z2/record/incident/618c72de83f85710d6401665eeaad370`: the heading shows the props; "Record title" shows the short description; the form renders the default view of incident (Number, Caller, Category, ... Short description, Description, Notes with Work notes).
- Save: change Short description, leave the field (Tab), click "Save form": the record is saved (now-sdk: new short description, `sys_mod_count` +1) and the title heading shows the new text. In the first try I clicked "Save form" directly after typing, without leaving the field: the form went back to the old value and nothing was saved. Leave the field first (or the value is not yet in the form model).
- Also reached from G-P06 (row click) for INC0010102 and INC0000002.

## B
Opens with no repair prompt and no issue. Tree: Heading 1, Record title, Button save, Form Default; data resource "Form Controller". The stage shows "Missing test values for URL parameters" (the test values row is empty), as expected for a page with required fields.

## Deviations from PATTERNS.md (P33)
- The Form component `[S]` and the Form bundle `[B]`: the Form component alone, with the bundle member's preset and properties, is now `[T]`. The other three bundle members are not needed for the form to render and save.
- A save button: `DATABROKER_OP` with `operationName` `CTRL_RECORD#SAVE_FORM` on the controller is `[T]`. Not in PATTERNS.md.
- Bind `inputTable` and `inputSysId` to `CONTEXT_BINDING` props (the bundle default binds them the same way, `category` `props`).
- Not tested: reference popover (needs the `reference_info_popover` member), form modals (`modalcontainerviewport`), UI actions on the form (no action bar on this page).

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
  "heading_title": {
   "definition": {
    "id": "1f6e0643eca7a637e36bd7833549ec9e",
    "type": "MACROPONENT"
   },
   "elementId": "heading_title",
   "elementLabel": "Record title",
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
   "preset": {
    "controllerElementId": "record",
    "disabledEventTargetIds": [],
    "id": "e61aa04af8f8f7b18abc73e3f61ab4e8"
   },
   "propertyValues": {},
   "slot": null,
   "styles": {}
  },
  "button_save": {
   "definition": {
    "id": "d37ce8abca89d02905fed903c8e34d8e",
    "type": "MACROPONENT"
   },
   "elementId": "button_save",
   "elementLabel": "Button save",
   "eventMappings": [
    {
     "eventMappingId": "gp07_map_save",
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
        "dataBrokerId": "029f04e053610110ac9bddeeff7b1294",
        "operationName": "CTRL_RECORD#SAVE_FORM",
        "parentResourceId": "record",
        "payload": {
         "type": "JSON_LITERAL",
         "value": {}
        }
       },
       "targetId": "gp07_t_save",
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
      "message": "Save form"
     }
    }
   },
   "slot": null,
   "styles": {}
  },
  "form_default": {
   "definition": {
    "id": "cdf8d604a3fda59e69ccd6dd407263d6",
    "type": "MACROPONENT"
   },
   "elementId": "form_default",
   "elementLabel": "Form Default",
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
   "preset": {
    "controllerElementId": "record",
    "disabledEventTargetIds": [],
    "id": "187b98f917f400e17ab765dee8b4fb04"
   },
   "propertyValues": {
    "disableCollapse": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "inRecordPageTab": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "inUiBuilder": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "isContextMenuHidden": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "isFieldContextMenuHidden": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "isFormOptionsHidden": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "isRemovePaddingLeft": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "isSectionMenuHidden": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "isSectionTitleHidden": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "scrollableHost": {
     "type": "JSON_LITERAL",
     "value": null
    }
   },
   "slot": null,
   "styles": null
  }
 },
 "data": [
  {
   "definition": {
    "id": "029f04e053610110ac9bddeeff7b1294",
    "type": "CONTROLLER"
   },
   "dependencies": {},
   "elementId": "record",
   "elementLabel": "Form Controller",
   "eventMappings": [],
   "inputValues": {
    "forcedViewName": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "inputExtraParams": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "inputSysId": {
     "binding": {
      "address": [
       "sysId"
      ],
      "category": "props"
     },
     "type": "CONTEXT_BINDING"
    },
    "inputTable": {
     "binding": {
      "address": [
       "table"
      ],
      "category": "props"
     },
     "type": "CONTEXT_BINDING"
    },
    "isMappedToAppShell": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "overrideAppContextConfigIds": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "screen": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "selectedTabIndex": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "shouldSuppressGlobalEvents": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "sysparmView": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "userPrefs": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "view": {
     "type": "JSON_LITERAL",
     "value": ""
    }
   },
   "preset": {
    "id": "c22a5b134fb2351043475c11b1ce0ba8"
   },
   "readEvaluationMode": "EAGER"
  }
 ],
 "props": [
  {
   "defaultValue": null,
   "description": "",
   "disabled": false,
   "fieldType": "string",
   "label": "table",
   "mandatory": true,
   "name": "table",
   "readOnly": false,
   "selectable": false,
   "typeMetadata": null,
   "valueType": null
  },
  {
   "defaultValue": null,
   "description": "",
   "disabled": false,
   "fieldType": "string",
   "label": "sysId",
   "mandatory": true,
   "name": "sysId",
   "readOnly": false,
   "selectable": false,
   "typeMetadata": null,
   "valueType": null
  }
 ]
}
```

## sys_ids created

| Table | sys_id |
|---|---|
| `sys_ux_screen_type` | `92ae26f0c69ab5428d0ff3bbcc1ae35e` |
| `sys_ux_app_route` | `aa8d30a87eea0a64281c8b0ee91c75fc` |
| `sys_ux_macroponent` | `38ca33b924124a1c9f67f990115e7a1a` |
| `sys_ux_screen` | `f26eeac2789909dbabf607caa97069b1` |
| `sys_uib_screen_test_values` | `2a8fb315734523f61e033cd16ab346ae` |
