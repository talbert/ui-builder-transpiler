# INTERACTION-DIAG: Why the UI interaction builder shows an empty canvas

- Date: 2026-11-28, about 16:00 to 16:45 Denver. Instance: dev435256 (personal developer instance).
- Status: **CAUSE FOUND**. The fix was NOT made. Nothing was written to the instance.
- Tools: `now-sdk query ... -a pdi` (reads), and one own Chrome tab as `admin` (read-only JavaScript, GET reads of the Table API, three GraphQL queries). The tab is closed.
- Tag for all facts: [PDI].

## The cause in one paragraph

The builder asks the server for one fixed Diagram Builder record: the row of `sn_diagram_builder_instance` with `sys_id` `9e5cf921436352109d3da2e285b8f22c`. This row is not on the instance. The GraphQL call returns `null` and an error. So the diagram never gets its configuration and its first model. The step that sets `canvasReady` to true never runs. The view returns nothing while `canvasReady` is false. That is the empty canvas. 11 more fixed ids that the builder code uses as node ids and shape template ids are missing too. So a whole set of Diagram Builder data for the UI interaction builder was never installed.

## Files saved

| File in `assets/` | Row |
|---|---|
| `sn-interaction-builder.js` and `.json` | `sys_ux_lib_asset` `91416dfbb2fbb096197b843991d6685a`, name `@devsnc/sn-interaction-builder/index`, scope `sn_interaction_bui`, 419,689 characters, updated 2026-10-05 |
| `sn-diagram-builder.js` and `.json` | `sys_ux_lib_asset` `c4819acab110f43ab3b1f6d5a82e3914`, name `sn-diagram-builder/index`, scope `sn_diagram_builder`, 358,279 characters, updated 2026-10-05 |
| `ui-interaction-core.js` and `.json` | `sys_ux_lib_asset` `704739b55f07f7ce615eb68ee95d1e14`, name `@devsnc/ui-interaction-core/30.0.5/index`, scope `sn_ui_interaction`. Not needed for the answer |

The element `sn-db-go-diagram` is defined in the asset `sn-diagram-builder/index`. It has no row of its own in `sys_ux_lib_component` (only `sn-db-diagram` and `sn-db-palette` have rows).

## What the code says

All fragments are from `sn-diagram-builder.js`, but the two marked (IB) are from `sn-interaction-builder.js`.

1. The view draws nothing until both flags are true (`O` is the state `customShapesLoaded`, `s` is the property `canvasReady`):

```js
...canvasReady:s,...},customShapesLoaded:O,...
if(!O||!s)return null;try{return(0,M.createElement)("div",{id:"go-diagram-container"},...
```

2. `customShapesLoaded`: at start the element asks for the custom shapes with a GraphQL query. When the property `customShapes` changes, the state is set.

```js
Gc=B()({[fc]:e=>{let{dispatch:t}=e;t(Rs.GO_DIAGRAM__FETCH_CUSTOM_SHAPES_REQUESTED)},...
Ht={query:"query { snDiagramBuilder { BuilderQueries { getCustomShapes { componentName script } } } }",method:"getCustomShapes"}
else if(b===At.DG_CUSTOM_SHAPES)w.forEach(e=>{...rt.go.Shape.defineFigureGenerator(t,...)}),i({customShapesLoaded:!0})
```

3. `canvasReady`: its default is false. Only the action `GO_DIAGRAM__CANVAS_READY` sets it. That action is sent only when the property `diagramJSON` changes.

```js
[At.DG_CANVAS_READY]:{default:!1,selectable:!0}
to=e=>{let{updateProperties:t}=e;t({[At.DG_CANVAS_READY]:!0,[At.DG_LOADER]:!1})}
if(b===At.DG_JSON||b===Ho.DG_COMPARE_JSON){...const e=(0,He.get)(w,"nodes",[]).length>0;e||r(ut.GO_DIAGRAM__CANVAS_READY),...
```

4. `diagramJSON` and `builderConfig` are set only when the configuration of a diagram instance comes back from the server:

```js
Vo={query:"query($id: String!){ snDiagramBuilder { BuilderQueries { getInstanceById(id: $id) { name sysId diagramJSON ... configuration { id name props ...
ji=(0,Ut.createGraphQLEffect)(Vo.query,{variableList:["id"],successActionType:Bo.DG_BUILDER__HANDLE_CONFIG_DATA,errorActionType:Bo.DG_BUILDER__GRAPHQL_ERROR})
n({...,[Ho.DG_BUILDER_CONFIG]:i.configuration,[Ho.DG_JSON]:i.diagramJSON||aa(),...,[Ho.DG_INSTANCE_ID]:i.sysId,...})
```

5. (IB) The UI interaction builder asks for one fixed instance at start. The `sys_id` is written in the code:

```js
_o={[go]:{effect:e=>{...t(Z.DB_DATA_FETCH_ACTION_TYPES.DG_BUILDER__GET_CONFIG_DATA_BY_INSTANCE,{id:"9e5cf921436352109d3da2e285b8f22c"}),t(me.ICON_SET_REQUESTED),...
```

6. (IB) The builder element `sn-interaction-builder` is the data provider of the diagram (`behaviors:[Z.dgDataFetchBehavior,Z.goDiagramBehavior,...]`). It draws `sn-db-go-diagram` with `component-id` `INTERACTION_DIAGRAM_BUILDER_COMPONENT`. It does not use the wrapper `sn-db-diagram`.

So the chain is: `getInstanceById` → `builderConfig` and `diagramJSON` → `GO_DIAGRAM__CANVAS_READY` → `canvasReady` → canvas. There is no property, plugin check, licence check or "nap" check in this chain.

## What the instance says

| Check | Result |
|---|---|
| `sn_diagram_builder_instance` with `sys_id` `9e5cf921436352109d3da2e285b8f22c` | 0 rows. Also 0 rows in `sys_metadata`, `sys_update_xml`, `sys_update_version`, and no `sys_metadata_delete` row with this name. So it was never here, and nobody deleted it |
| All rows of `sn_diagram_builder_instance` | 9 rows: 2 in scope `sn_flow_diagram`, 2 in `sn_pa_designer`, 1 in `sn_table_builder`, 3 samples in `sn_diagram_builder`, 1 in `sn_build_agent`. None for the UI interaction builder |
| `sn_diagram_builder_configuration` | 7 rows. None for the UI interaction builder |
| Fixed `sys_id` values in the builder code (29 in all) | 17 exist. 12 do not exist in `sys_metadata`: the instance `9e5cf921…`, and 11 ids that the code uses as node ids or shape template ids (`3267f1a9…`, `6dabf1ed…`, `5a99392d…`, `924535e5…`, `b788f9a9…`, `efaa7d6d…`, `9573b327…`, `258f8e0a…`, `fdd3f565…`, `c5667d29…`, `f8623de1…`). No `sys_metadata` row has a `sys_id` that contains `2352109d3da2e285b8f2` |
| Files of the app in scope `sn_interaction_bui` (`sys_metadata`) | 269 rows. No row of a `sn_diagram_builder_*` table. All 1,710 `sn_diagram_builder_*` rows are in the scopes `sn_diagram_builder`, `sn_flow_diagram`, `sn_pa_designer`, `sn_table_builder`, `sn_build_agent` |
| The Diagram Builder tables (`sn_diagram_builder_shape` 34 rows, `sn_diagram_builder_shape_template`, `sn_diagram_builder_node_type` 47 rows and so on) | They exist and hold rows. The Diagram Builder itself works |
| `sys_store_app` | `sn_interaction_bui` version 30.0.3, `latest_version` 30.0.6. `sn_diagram_builder` 30.1.0, `latest_version` 31.0.1. `sn_ui_interaction` and `sn_ui_int_modals` 30.0.5, `latest_version` 30.0.7. `sn_ui_builder` 30.1.12 (current). All active |
| `sys_upgrade_history_log` | No rows at all with `plugin` = `sn_interaction_bui` or `sn_diagram_builder` (both apps came with the instance image of 2026-10-05). No row for a file `sn_diagram_builder_instance_9e5cf921…`. The 8 "Skipped Error" rows of the UI Builder update are for 4 pages and 4 screens only. This scope clash did not touch the missing records |
| `sys_remote_app` (apps that can be installed) | No separate app for the UI interaction diagram was found |

## What the browser says

Page: `/now/builder/ui/interaction/e0ab198683789310d6401665eeaad326` ("UIBM created in builder", type Generic), as `admin`, after a reload.

- Elements: 1 `sn-interaction-builder`, 1 `sn-db-go-diagram`, 0 `sn-db-diagram`, 0 `canvas`. Inside `sn-db-go-diagram` there is `go-diagram-root` and the context menu, but no `go-diagram-container`.
- Properties of the provider element `sn-interaction-builder`: `customShapes` = array of 8, `builderConfig` = `{}`, `instanceId` = `""`, `diagramJSON` = the empty default, `templatesLoaded` = `{status:false,newTemplate:false}`, `canvasReady` = `false`.
- So `customShapesLoaded` is fine. `canvasReady` is the flag that blocks.
- The same GraphQL queries, sent by hand from the page:
  - `getCustomShapes`: 200, 8 shapes, no error.
  - `getInstanceById(id: "9e5cf921436352109d3da2e285b8f22c")`: 200, `"getInstanceById":null`, with `errors[0].message` = "Error occurred while executing the resolver" (`DataFetchingException`).
  - `getInstanceById(id: "0f85699653332110de44ddeeff7b129e")` (Sample Diagram Instance): 200, full answer. So the query works when the row exists.
- Network: all `/api/now/v1/batch` calls return 200. The only failed call is the 400 on `/api/sn_uibtk_api/buildertoolkit/ai/nap_enabled`. Console: only "not able to fetch the nap status".
- The `nap_enabled` error is not the cause. Nothing in the chain above reads it.

## Fix (proposed, NOT done)

The missing data is vendor data: one `sn_diagram_builder_instance` row, its `sn_diagram_builder_configuration` row, and node type and shape template rows with scripts. We cannot write these rows by hand, because we do not have their content.

Ranked:

1. **Update the store apps that are behind** (System Applications > My Company Applications > Updates, or Application Manager): "@devsnc/sn-interaction-builder" 30.0.3 → 30.0.6, "Diagram Builder" 30.1.0 → 31.0.1, "@devsnc/behavior-ui-interaction" and "@devsnc/sn-ui-interaction-modals" 30.0.5 → 30.0.7. Then check that the row `sn_diagram_builder_instance` `9e5cf921436352109d3da2e285b8f22c` exists and open the builder again. Which of these apps ships the row is not known from the instance. [UNSURE] This is a normal store update. It is small and safe on a personal developer instance, but it cannot be undone, and it changes the versions that the monograph describes.
2. **Repair the app** if the update does not bring the row: "Repair" on the application record of `sn_interaction_bui` (and of `sn_diagram_builder`). Safe on a personal developer instance. It reloads the vendor files of the app.
3. **If the row is still missing after 1 and 2**: the data is not in the store packages for this release. Then the UI interaction builder cannot work on this instance, and the monograph should say so. A new personal developer instance on a newer release would be the test.

## Not checked

- Which package holds the 12 missing records. The instance has no copy of the store packages.
- The builder was not opened again after a fix, because no fix was made.
