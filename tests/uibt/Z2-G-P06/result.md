# Z2-G-P06: a row click on the List opens the record on a detail page (pattern P51)

**Status: PASS.** Letters Q, R, B, S. Routes `/now/uibm-z2/gp06` (list) and `/now/uibm-z2/record/<table>/<sysId>` (the G-P07 page).

## What was written
- List component `66ee7d86e81f696c9f9be19d8424cc0d` (`list_1`) with the literal properties of UIBT-58b (no `actionConfigId`) and one event mapping: `sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED` -> `CLIENT_SCRIPT` "UIBM Z2 G-P06 Open Record From List" (logic of the stock script "Open Record From List", without its Service Graph branch).
- Target page: the G-P07 page, route `record`, `fields` `table,sysId`, in the same experience (not in "UIBM T50 Workspace" as the gap idea said; the task asked for one route per gap in `uibm-z2`).
- In a test of the payload keys the console log was caught by wrapping `console.log` in the page.

## R
- A click on the number link INC0010102 navigates to `/now/uibm-z2/record/incident/618c72de83f85710d6401665eeaad370` and the form page shows that record. Same for INC0000002 (`9d385017c611228701d22104cc95c371`).
- A click on another cell (short description) only selects the cell; `ROW_CLICKED` fires on the link of the display column.
- Payload keys of `ROW_CLICKED`: `listTable, listTitle, nativeEvent, recordTable, row, table, sys_id, record_id`; `table` = "incident", `sys_id` = the record sys_id.
- `api.emit('NAV_ITEM_SELECTED', {route:'record', fields:{table, sysId}})` needs no event row and no mapping (as UIBT-110 showed) and works in a non-workspace experience (Gen C shell).

## B
Opens with no repair prompt and no issue. Tree: Heading 1, List 1; client script listed. Selecting "List 1" in the tree makes the page dirty at once (the editor fills in the List defaults).

## S
Save after selecting List 1: the List node got `preset` null and 65 default properties (`actionConfigId` "", `hideDragDrop` true, `hideListSharing` true, `view` "Default", `maxColumns` 5, `headingLevel` 1, ... see `records-readback.json`, which is the saved row). The event mapping, the 9 written properties and the rest of the page did not change; `bundles` "" -> "[]".

## Deviations from PATTERNS.md (P51)
- The List form of P51 is now `[T]` (mapping + script). The payload keys are `table` and `sys_id` (not `sysId`); the route field is `sysId`.
- `ROW_CLICKED` fires on the display-column link only.
- Not tested: the repeater form of P51 (a Button in a repeater with an item binding in `fields`); G-P04 proved the item binding in payloads, so only the navigation step of that form is untested.

## The JSON that worked
List node as written (the read-back after Save has 65 more default properties):

```json
{
 "definition": {
  "id": "66ee7d86e81f696c9f9be19d8424cc0d",
  "type": "MACROPONENT"
 },
 "elementId": "list_1",
 "elementLabel": "List 1",
 "eventMappings": [
  {
   "eventMappingId": "gp06_map_row",
   "isConfiguration": false,
   "offRowStorageId": null,
   "sourceEventApiName": "sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED",
   "sourceEventCorrelationId": null,
   "sourceEventDefinition": {
    "apiName": "sn_record_list_con.NOW_RECORD_LIST_CONNECTED#ROW_CLICKED",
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
      "sysId": "e4d2c5de9f93d69c7daadfddad15c285"
     },
     "conditional": null,
     "declarativeAction": null,
     "event": null,
     "operation": null,
     "targetId": "gp06_t_row",
     "type": "CLIENT_SCRIPT"
    }
   ]
  }
 ],
 "extensionPoints": [],
 "isHero": false,
 "isHidden": {
  "type": "JSON_LITERAL",
  "value": false
 },
 "isNonDestructive": false,
 "items": [],
 "overrides": null,
 "propertyValues": {
  "table": {
   "type": "JSON_LITERAL",
   "value": "incident"
  },
  "query": {
   "type": "JSON_LITERAL",
   "value": "short_descriptionSTARTSWITHUIBM Z2^ORnumber=INC0000002"
  },
  "columns": {
   "type": "JSON_LITERAL",
   "value": "number,short_description,priority,state"
  },
  "listTitle": {
   "type": "JSON_LITERAL",
   "value": "UIBM Z2 G-P06 incidents"
  },
  "hideDeclarativeActions": {
   "type": "JSON_LITERAL",
   "value": false
  },
  "hideSelectAll": {
   "type": "JSON_LITERAL",
   "value": false
  },
  "limit": {
   "type": "JSON_LITERAL",
   "value": ""
  },
  "page": {
   "type": "JSON_LITERAL",
   "value": "1"
  },
  "maxCharLimit": {
   "type": "JSON_LITERAL",
   "value": "4000"
  }
 },
 "slot": null,
 "styles": {
  "height": "600px"
 }
}
```

Client script `sys_ux_client_script` (`script` field):

```javascript
/**
 * @param {params} params
 * @param {api} params.api
 * @param {any} params.event
 * @param {any} params.imports
 * @param {ApiHelpers} params.helpers
 */
function handler({api, event, helpers, imports}) {
    const {payload} = event;
    console.log('UIBM Z2 GP06 ROW_CLICKED keys ' + Object.keys(payload || {}).join(',') + ' table=' + payload.table + ' sys_id=' + payload.sys_id);
    api.emit('NAV_ITEM_SELECTED', {
        route: 'record',
        fields: {
            table: payload.table,
            sysId: payload.sys_id
        }
    });
}
```

## How it was run (whole batch Z2-patterns)
- 2026-11-28, about 22:20 to 23:05 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12.
- Table API writes from an own classic tab (`fetch` + `X-UserToken`), helper `tests/uibt/Z2-common/lib.js`, page specs in `tests/uibt/Z2-common/build-z2.js`. Every page is a copy of the "UIBM Gen C" rows (set C) with new content. sys_ids = first 32 hex of SHA-256(`uibm-z2:<key>`).
- Experience "UIBM Z2 Patterns", path `uibm-z2`: `sys_ux_app_config` c89427979a562cb5696267b8d741cffd, `sys_ux_page_registry` bae5f0dd67b1acb4c787f288a945b6d9, page properties `chrome_header` 1221f8292316c7fbb7b909a0fa1e004c and `chrome_footer` a9118fca599f4af51899d504f915ac2f (`tests/uibt/Z2-common/experience-readback.json`). Route ACL not created (needs an elevated role); only admin opened the pages.
- Every POST gave 201 with the sys_id of the body. The instance changed on insert only what earlier batches saw (JSON fields stored again with sorted keys and an indent of four; `required_translations` rebuilt with `code: ""`; `sys_domain` on the screen).
- I and F not run. Read-back rows: `records-readback.json` in this folder. The key nodes and data entries in full: `key-json.json` in this folder (copied below).


## sys_ids created
| Table | sys_id |
|---|---|
| `sys_ux_screen_type` | `48fd2927c2b4e6394de22a6848505564` |
| `sys_ux_app_route` | `fda129ac5aaaa96e6a2999a919704cb2` |
| `sys_ux_macroponent` | `d21d168485bf50e82e5511f2aceae2cc` |
| `sys_ux_screen` | `e1d090ce5f016cca6c57cb07af8e44f3` |
| `sys_uib_screen_test_values` | `202dbb3a555c98721b475ad3d03616df` |
| `sys_ux_client_script` | `e4d2c5de9f93d69c7daadfddad15c285` |
The target page rows are listed in `tests/uibt/Z2-G-P07/result.md`.
