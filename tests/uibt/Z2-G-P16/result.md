# Z2-G-P16: Single score and a vertical bar chart with a data source (patterns P72, P73)

**Status: PASS** (after one fix). Letters Q, R, B, S (partial). Route `/now/uibm-z2/gp16`.

## How it was written
Source: the stock page "Next Experience Landing Page" (`sys_ux_macroponent` 7e476d4909697010f8778f1fbf1997d2), nodes `data_visualization_1` (Single score `d24d53f60350de7a652caf3188a46ed2`, 61 properties) and `data_visualization_4` (Vertical bar `23051643b7e03010097cb81cde11a910`, 77 properties), read with the Table API and copied. Changed: `elementId`/`elementLabel`; `dataSources` (one `MAP_CONTAINER`: `sourceType` table, `tableOrViewName` incident, `filterQuery` `active=true`, `id` = a base64 text `btoa('tableincident1795930000000')`, `label` TRANSLATION_LITERAL "Incident", `isDatabaseView` false, `allowRealTime` true, `reportSourceSysId` null); `metrics` (one `MAP_CONTAINER`: `aggregateFunction` COUNT, `axisId` primary, `dataSource` = the source `id`, own `id`, `label`, `numberFormat` `{customFormat:false}`); bar `groupBy` = `[{"groupBy":[{"dataSource":"<id>","groupByField":"priority","isPaBucket":false,"isRange":false}],"maxNumberOfGroups":"ALL","numberOfGroupsBasedOn":"NO_OF_GROUP_BASED_ON_PER_METRIC","showOthers":false}]`; `title`; bar `showHeader` true; bar `styles.height` 400px; **`eventMappings` = `[]`** (see deviation). `filterConfigurations` stays `STATE_BINDING` `parFilters` as on the stock page (the page has no such state; no error). No `data[]` entry: the components fetch their own data.

## R
"Active incidents 138" and bars 1 - Critical 17, 2 - High 6, 3 - Moderate 16, 4 - Low 96, 5 - Planning 3. The REST aggregate (`/api/now/stats/incident?sysparm_query=active=true`, group by priority) gave 138 and 17/6/16/96/3: exact match. (Compared with the Stats API, not with an Aggregation Query on the page.)

## B
- First version (stock `eventMappings` kept): the editor showed 2 ERRORS "Your macroponent is referencing a sys_ux_event record with ID d2c5ee55a4023010f8778be4d520070b, that no longer exists" (the stock mappings of `now_vis_extensions.NOW_VIS_WRAPPER#CLICKED` target `polaris_app_shell.NAV_ITEM_SELECTED_RELAY_<stock page>`). Runtime was not affected.
- Fixed version (`eventMappings` `[]`): opens with no repair prompt and no issue; the stage shows the score and the bars.
- Selecting "Single score 1" in the tree opens a preset picker (Record scorecard, ...) and makes the page dirty.

## S (partial, on the first version)
Save after selecting the Single score: the editor added 10 properties to the Single score (`allowChangeDateRange`, `autoAggregatePeriods`, `componentId`, `configVersion`, `filterPerMetric`, `hideMatrixAggregate`, `newReporting`, `periodOverPeriod`, `sharedContext`, `showDateRangeByDefault`), nothing to the bar, `bundles` "" -> "[]". The row was then written again with the fixed version by the Table API (`sys_mod_count` 3).

## Deviations from PATTERNS.md (P72, P73)
- P72 Single score data source shape and P73 vertical bar with `dataSources`, `metrics`, `groupBy` are now `[T]` (shapes above).
- Rule for the prompt: when a node is copied from a stock page, set `eventMappings` to `[]` (or remap them). The stock relay targets name the stock page and give editor errors.
- The data visualization fetches its own data; no data resource on the page is needed (the "data panel" of the gap idea is the component's own configuration).
- Not tested: donut, horizontal bar, a data source of type report, `followFilters` with a real `parFilters` state, drill-down click.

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
  "single_score_1": {
   "definition": {
    "id": "d24d53f60350de7a652caf3188a46ed2",
    "type": "MACROPONENT"
   },
   "elementId": "single_score_1",
   "elementLabel": "Single score 1",
   "eventMappings": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": ""
   },
   "isNonDestructive": false,
   "overrides": null,
   "propertyValues": {
    "applyDateRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "backgroundRefreshInterval": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "bareBorder": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "chartSize": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "colorConfig": {
     "type": "JSON_LITERAL",
     "value": {
      "type": "default"
     }
    },
    "dataCategory": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "dataPassthrough": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "dataSources": {
     "container": [
      {
       "container": {
        "allowRealTime": {
         "type": "JSON_LITERAL",
         "value": true
        },
        "filterQuery": {
         "type": "JSON_LITERAL",
         "value": "active=true"
        },
        "id": {
         "type": "JSON_LITERAL",
         "value": "dGFibGVpbmNpZGVudDE3OTU5MzAwMDAwMDA="
        },
        "isDatabaseView": {
         "type": "JSON_LITERAL",
         "value": false
        },
        "label": {
         "type": "TRANSLATION_LITERAL",
         "value": {
          "code": null,
          "comment": "",
          "message": "Incident"
         }
        },
        "reportSourceSysId": {
         "type": "JSON_LITERAL",
         "value": null
        },
        "sourceType": {
         "type": "JSON_LITERAL",
         "value": "table"
        },
        "tableOrViewName": {
         "type": "JSON_LITERAL",
         "value": "incident"
        }
       },
       "type": "MAP_CONTAINER"
      }
     ],
     "type": "LIST_CONTAINER"
    },
    "dateFormat": {
     "type": "JSON_LITERAL",
     "value": "default"
    },
    "description": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "enableDrilldown": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "enableRealTimeUpdate": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "endTime": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "filterConfigurations": {
     "binding": {
      "address": [
       "parFilters"
      ]
     },
     "type": "STATE_BINDING"
    },
    "followFilters": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "formats": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "groupBy": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "headerTitle": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "headingPosition": {
     "type": "JSON_LITERAL",
     "value": "top"
    },
    "metrics": {
     "container": [
      {
       "container": {
        "aggregateFunction": {
         "type": "JSON_LITERAL",
         "value": "COUNT"
        },
        "axisId": {
         "type": "JSON_LITERAL",
         "value": "primary"
        },
        "dataSource": {
         "type": "JSON_LITERAL",
         "value": "dGFibGVpbmNpZGVudDE3OTU5MzAwMDAwMDA="
        },
        "id": {
         "type": "JSON_LITERAL",
         "value": "aW5jaWRlbnRDT1VOVG51bGxudWxsMTc5NTkzMDAwMDAwMQ=="
        },
        "label": {
         "type": "TRANSLATION_LITERAL",
         "value": {
          "code": null,
          "comment": "",
          "message": "Active incidents"
         }
        },
        "numberFormat": {
         "type": "JSON_LITERAL",
         "value": {
          "customFormat": false
         }
        }
       },
       "type": "MAP_CONTAINER"
      }
     ],
     "type": "LIST_CONTAINER"
    },
    "numberOfPeriods": {
     "type": "JSON_LITERAL",
     "value": 0
    },
    "period": {
     "type": "JSON_LITERAL",
     "value": ""
    },
    "refreshFrequency": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "scoreSize": {
     "type": "JSON_LITERAL",
     "value": "md"
    },
    "scoreType": {
     "type": "JSON_LITERAL",
     "value": "latest"
    },
    "showAbsolutePeriod": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showBorder": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showChange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showChangeFrom": {
     "type": "JSON_LITERAL",
     "value": "previous"
    },
    "showChangePercentage": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showComment": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showConfidenceBand": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showDataPassthrough": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "showFilterIcon": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "showFirstGroupAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showForecast": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showForecastRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showGapPercentage": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showHeader": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showHeaderSeparator": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showMaximumRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showMetricLabel": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "showScoreDate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showScoreUpdateTime": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showSecondGroupAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showSparkline": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showSubAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTarget": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showThreshold": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTotalAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTotalValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTrend": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showZero": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "sortBy": {
     "type": "JSON_LITERAL",
     "value": "value"
    },
    "sortByOrder": {
     "type": "JSON_LITERAL",
     "value": "desc"
    },
    "sparklineStyle": {
     "type": "JSON_LITERAL",
     "value": "area"
    },
    "standardFormatData": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "startTime": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "title": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "UIBM Z2 active incidents"
     }
    },
    "trendBy": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "wrapTitle": {
     "type": "JSON_LITERAL",
     "value": false
    }
   },
   "slot": null,
   "styles": {}
  },
  "vertical_bar_1": {
   "definition": {
    "id": "23051643b7e03010097cb81cde11a910",
    "type": "MACROPONENT"
   },
   "elementId": "vertical_bar_1",
   "elementLabel": "Vertical bar 1",
   "eventMappings": [],
   "isHero": false,
   "isHidden": {
    "type": "JSON_LITERAL",
    "value": ""
   },
   "isNonDestructive": false,
   "overrides": null,
   "propertyValues": {
    "applyDateRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "backgroundRefreshInterval": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "bareBorder": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "chartSize": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "chartVariation": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "colorConfig": {
     "type": "JSON_LITERAL",
     "value": {
      "type": "default"
     }
    },
    "dataCategory": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "dataLabelPosition": {
     "type": "JSON_LITERAL",
     "value": "middle"
    },
    "dataPassthrough": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "dataSources": {
     "container": [
      {
       "container": {
        "allowRealTime": {
         "type": "JSON_LITERAL",
         "value": true
        },
        "filterQuery": {
         "type": "JSON_LITERAL",
         "value": "active=true"
        },
        "id": {
         "type": "JSON_LITERAL",
         "value": "dGFibGVpbmNpZGVudDE3OTU5MzAwMDAwMDA="
        },
        "isDatabaseView": {
         "type": "JSON_LITERAL",
         "value": false
        },
        "label": {
         "type": "TRANSLATION_LITERAL",
         "value": {
          "code": null,
          "comment": "",
          "message": "Incident"
         }
        },
        "reportSourceSysId": {
         "type": "JSON_LITERAL",
         "value": null
        },
        "sourceType": {
         "type": "JSON_LITERAL",
         "value": "table"
        },
        "tableOrViewName": {
         "type": "JSON_LITERAL",
         "value": "incident"
        }
       },
       "type": "MAP_CONTAINER"
      }
     ],
     "type": "LIST_CONTAINER"
    },
    "dateFormat": {
     "type": "JSON_LITERAL",
     "value": "default"
    },
    "description": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "enableDrilldown": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "enableRealTimeUpdate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "endTime": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "filterConfigurations": {
     "binding": {
      "address": [
       "parFilters"
      ]
     },
     "type": "STATE_BINDING"
    },
    "followFilters": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "formats": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "groupBy": {
     "type": "JSON_LITERAL",
     "value": [
      {
       "groupBy": [
        {
         "dataSource": "dGFibGVpbmNpZGVudDE3OTU5MzAwMDAwMDA=",
         "groupByField": "priority",
         "isPaBucket": false,
         "isRange": false
        }
       ],
       "maxNumberOfGroups": "ALL",
       "numberOfGroupsBasedOn": "NO_OF_GROUP_BASED_ON_PER_METRIC",
       "showOthers": false
      }
     ]
    },
    "headerTitle": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "legendExpandToFit": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "legendHorizontalAlignment": {
     "type": "JSON_LITERAL",
     "value": "center"
    },
    "legendMaxItemWidth": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "legendPosition": {
     "type": "JSON_LITERAL",
     "value": "bottom"
    },
    "metrics": {
     "container": [
      {
       "container": {
        "aggregateFunction": {
         "type": "JSON_LITERAL",
         "value": "COUNT"
        },
        "axisId": {
         "type": "JSON_LITERAL",
         "value": "primary"
        },
        "dataSource": {
         "type": "JSON_LITERAL",
         "value": "dGFibGVpbmNpZGVudDE3OTU5MzAwMDAwMDA="
        },
        "id": {
         "type": "JSON_LITERAL",
         "value": "aW5jaWRlbnRDT1VOVG51bGxudWxsMTc5NTkzMDAwMDAwMg=="
        },
        "label": {
         "type": "TRANSLATION_LITERAL",
         "value": {
          "code": null,
          "comment": "",
          "message": "Active incidents by priority"
         }
        },
        "numberFormat": {
         "type": "JSON_LITERAL",
         "value": {
          "customFormat": false
         }
        }
       },
       "type": "MAP_CONTAINER"
      }
     ],
     "type": "LIST_CONTAINER"
    },
    "numberOfPeriods": {
     "type": "JSON_LITERAL",
     "value": 3
    },
    "period": {
     "type": "JSON_LITERAL",
     "value": "M"
    },
    "refreshFrequency": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "scoreType": {
     "type": "JSON_LITERAL",
     "value": "latest"
    },
    "showAbsolutePeriod": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showBorder": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showChange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showChangeFrom": {
     "type": "JSON_LITERAL",
     "value": "previous"
    },
    "showChangePercentage": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showComment": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showConfidenceBand": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showDataLabels": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showDataPassthrough": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "showFilterIcon": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "showFirstGroupAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showForecast": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showForecastRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showGapPercentage": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showHeader": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "showHeaderSeparator": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showLegend": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showLegendValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showMaximumRange": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showMetricLabel": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showOverlappingLabels": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showSecondGroupAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showSparkline": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showStackedValues": {
     "type": "JSON_LITERAL",
     "value": "none"
    },
    "showSubAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTarget": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showThreshold": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTotalAggregate": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTotalValue": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "showTrend": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "sortBy": {
     "type": "JSON_LITERAL",
     "value": "report_range"
    },
    "sortByOrder": {
     "type": "JSON_LITERAL",
     "value": "asc"
    },
    "standardFormatData": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "startTime": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "title": {
     "type": "TRANSLATION_LITERAL",
     "value": {
      "code": null,
      "comment": "",
      "message": "UIBM Z2 active incidents by priority"
     }
    },
    "trendBy": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "wrapTitle": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "xAxisMaxLabelSize": {
     "type": "JSON_LITERAL",
     "value": 100
    },
    "xAxisTitle": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "xAxisTruncationType": {
     "type": "JSON_LITERAL",
     "value": "end"
    },
    "xAxisWrapLabels": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "yAxisFrom": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "yAxisHidden": {
     "type": "JSON_LITERAL",
     "value": false
    },
    "yAxisPosition": {
     "type": "JSON_LITERAL",
     "value": "bottom"
    },
    "yAxisShowGrid": {
     "type": "JSON_LITERAL",
     "value": true
    },
    "yAxisStyle": {
     "type": "JSON_LITERAL",
     "value": "clean"
    },
    "yAxisTitle": {
     "type": "JSON_LITERAL",
     "value": null
    },
    "yAxisTo": {
     "type": "JSON_LITERAL",
     "value": null
    }
   },
   "slot": null,
   "styles": {
    "height": "400px"
   }
  }
 },
 "data": []
}
```

## sys_ids created

| Table | sys_id |
|---|---|
| `sys_ux_screen_type` | `0ed5ce4002e5803c014e216127843dbf` |
| `sys_ux_app_route` | `24f9df74bf49c68094b1e841733fb5fd` |
| `sys_ux_macroponent` | `656c703613db7043f418fbc279572013` |
| `sys_ux_screen` | `d17aff7e50d6eb3a46b322cff83a3938` |
| `sys_uib_screen_test_values` | `1f4e5134298b9cce1b92b580a1103eeb` |
