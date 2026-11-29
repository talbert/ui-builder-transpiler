# UIBS-07: Data resource sweep (result, sweep X3-clicks, 2026-11-28)

Status: **PARTIAL (mostly settled)**. Letters run: B (builder writes, read back with now-sdk), S (Save with changes). R: one runtime look at another page only (see UIBS-41).

Where: experience "UIBM X3 Clicks" (path `uibm-x3c`, `sys_ux_page_registry` `dcb83ce1eb1e5a6e362323830cd4df58`), page p1 (route `1ce69f4bb2636c7a13353c6b7267955d`, screen `7a9b8cea8c409111cf0aa74e8d70582b`, macroponent `7db1cf9c13705789d3ba106402aaed91`). The experience was made by the first X3 helper; the data resources were added by clicks in UI Builder 30.1.12 (**Add data resource**, pick, **Add**) and saved three times. This helper finished the sweep: it read the live rows again (sys_mod_count 3, identical to `p1-save3-multi-configured.json`, so no save was lost) and wrote this result.

Evidence files (this folder):
- `p1-save1-core7-defaults.json`: the 7 resources of the group "Querying and updating records" plus Delete Record, defaults only.
- `p1-save2-all-defaults.json`: 31 resources, defaults only.
- `p1-save3-multi-configured.json`: Look up multiple records configured (table `incident`, return fields picked in the field picker incl. a dot-walked field).

## What the builder writes, per entry (all 31)

Common shape of every entry: `{definition:{id,type}, elementId, elementLabel, eventMappings:[], inputValues:{...}, readEvaluationMode}`. The builder writes **every** input of the broker with its default as `{"type":"JSON_LITERAL","value":<default>}`; it does not write `{}`. `elementId` is the label in snake case plus `_1`; `elementLabel` is "<broker name> 1". No `cachePolicy` or `headers` key unless the performance dialog is used (see UIBS-41: then `cachePolicy` and `headers: {}` appear).

| Label in the picker | definition.id | definition.type | readEvaluationMode | inputValues keys and default values |
|---|---|---|---|---|
| Look up a single record | 9664d48053461010cbc2ddeeff7b128e | COMPOSITE | EAGER | recordId "", returnFieldMetadata false, returnFields "", returnTableMetadata false, table null |
| Look up multiple records | b997a84053021010cbc2ddeeff7b1228 | COMPOSITE | EAGER | encodedQuery "", limit "1000" (string), offset null, orderBy null, queryCategory "", returnFieldMetadata false, returnFields null, sortType "asc", table "" |
| Aggregation Query | 546cccd25310101024e5ddeeff7b123b | GRAPHQL | EAGER | avgField null, encodedQuery "", groupBy null, having null, maxField null, minField null, orderBy "", queryCategory null, returnRowCount true, sumField null, table "" |
| Create Record | beda4252770300108d070d74c810618f | GRAPHQL | **EXPLICIT** | table "", templateFields "", useSetDisplayValue null |
| Update Record | 9b4b978353211010cbc2ddeeff7b1245 | GRAPHQL | **EXPLICIT** | recordId "", table "", templateFields "", useSetDisplayValue null |
| Delete Record | 00cd9b8353211010cbc2ddeeff7b1205 | GRAPHQL | **EXPLICIT** | recordId "", table "" |
| Record Watcher | bba46ec077223010f5025df90f5a9920 | CLIENT_STATE | EAGER | filterConditions null, subscribe false, table null |
| Update Multiple Records | 43f97dd2770300108d070d74c81061c2 | GRAPHQL | **EXPLICIT** | query "", table "", templateFields "" |
| Delete Multiple Records | f97b8252770300108d070d74c81061a9 | GRAPHQL | **EXPLICIT** | query null, table "" |
| EVAM Data Resource | e6af35d9dbb810106b3982c9689619e5 | COMPOSITE | EAGER | evamDefinitionId null, filterPreference "", pageCursor "", pageNumber "0", pageSize "20" (strings) |
| Fetch EVAM Metadata | 83b97b30773300108d070d74c81061f7 | GRAPHQL | EAGER | evamDefinitionId null |
| Fetch EVAM Data | eaafa603773300108d070d74c81061b6 | GRAPHQL | EAGER | evamMetadata "", filterPreference "", pageCursor "", pageNumber 0, pageSize 20 (numbers) |
| Bind data to component prop | 7b652701773300108d070d74c81061b8 | TRANSFORM | EAGER | graphqlData "" |
| Multi-table data | 9d736b7b776031104b5497228a1061e8 | GRAPHQL | EAGER | dataSources [], pageCursor "", pageNumber 0, pageSize 20, sort_order "descend" |
| Look Up Properties | 268e647553121010c495ddeeff7b1250 | COMPOSITE | EAGER | properties "" |
| Look Up Scope | d0106f40431211108b2b53c5abb8f2e5 | TRANSFORM | EAGER | `inputValues` = {} (no input) |
| Look Up Table Extensions | 910e99a5432211108b2b53c5abb8f242 | TRANSFORM | EAGER | table null |
| Look Up Regex | 51164685eb623010bcf32ed62852282c | COMPOSITE | EAGER | `inputValues` = {} (no input) |
| Now DateTime | 5d46138853231010c495ddeeff7b121d | TRANSFORM | EAGER | days "", months "", seconds "", weeks "", years "" |
| DateConverter | 8c0463224334211089418f2c8ab8f27b | TRANSFORM | EAGER | endDateTime "", isConvertToScheduleDateTime false, startDateTime "", timeZone "" |
| Data Driven Items | 8e8b6d6353211010cbc2ddeeff7b12cc | TRANSFORM | EAGER | dependentValue " " (one space), element null, table null |
| Data Driven Tabs Transform | 00ed7a51c7111010ae8df4b503c260fe | TRANSFORM | EAGER | items null |
| Table route map | 9d1e7b7db7531010fddc6c91de11a973 | GRAPHQL | EAGER | routeConfigId "" |
| Build route map | d050b527b7131010fddc6c91de11a9bb | SCRIPTLET | EAGER | gqlData "" |
| Service Catalog Glide Form | c4adb6c235001010f877265d86f08063 | CLIENT_STATE | EAGER | aiInferredValues "{}", engagementChannel null, hideRequestedFor false, mode "", referrer null, refreshToken null, requestedForId null, sysId null, table "sc_cat_item", userSession null, variableValues null |
| Look Up User Preferences (label ended `_2`) | 83114bc453231010c495ddeeff7b12d9 | COMPOSITE | EAGER | includeRoles false, preferences "" |
| AMB Watcher | 3dff33c5b72ca210dd8283e75e11a96f | CLIENT_STATE | EAGER | ambChannel null, channelParams null, subscribe null |
| Client state watcher | 8f55809377969e108087ed43ba5a9950 | SCRIPTLET | EAGER | optionalState null, state null |
| Update User Preferences | 6034989287930110a4a2c077f6cb0b01 | TRANSFORM | EAGER | payload "" |
| Data Visualization API for table data source | 1a44737f532201104096ddeeff7b12f5 | **REST** | EAGER | additionalKey "", aggregateField "sys_id", aggregateFunction "COUNT(DISTINCT", cacheExpirationTime "86400", filterConfigurations [], filterQuery "active=true", groupBy ["assigned_to.active"], invalidateCacheEntry false, numberOfGroups 10, showOther true, sortBy "value", sortOrder "desc", table "incident", trendBy "sys_created_on", trendInterval "date", trendMinuteInterval 15, useDataCache false |
| Canvas_User_Session_DB_GQL | b9bac388c3271010ebed34897940ddd8 | GRAPHQL | EAGER | (no keys) |

Configured (save 3): Look up multiple records with Table = Incident and Return fields picked in **Choose fields** (Caller, then Caller > Email) wrote `table` "incident", `returnFields` "caller_id,caller_id.email", and changed `encodedQuery` from "" to null (the condition builder was touched but left empty). UIBS-41 repeated the field picker on page p3 with the same result.

Data resource picker (dialog "Select a data resource"), seen on p3: a **Create** button, a group "Querying and updating records" (Aggregation Query, Create Record, Look up a single record, Look up multiple records, Record Watcher, Update Record; Delete Record is not in this group, it is listed with the scope list), then "Data resources from current scope" (365 rendered names in Global scope, lazy list). "Client Information" and a "Now Assist skill" entry were not found in the rendered part of the list (the list loads as you scroll, so this is not proof of absence).

The event handler dialog of p3 listed under "Added by controller" three data resources that are not in the page `data[]`: Look Up User Preferences 1, Save User Preference 1, UXR App Shell Data Source 1 (they come from the app shell controller).

## Open points (ch17b-features-editor.md, section 17b.14)

| Tag | Statement in the monograph | What the builder did or wrote | Settled |
|---|---|---|---|
| U-0950 (F-EDT-282) | Update Multiple Records: page entry `inputValues` `{}` [GH]; inputs `table`, `query`, `templateFields`; Delete Multiple Records `f97b8252…` inputs `table`, `query`; page entry not sampled. | Builder writes all inputs: Update Multiple `query` "", `table` "", `templateFields` ""; Delete Multiple `query` null, `table` ""; both `GRAPHQL` and `EXPLICIT`. A builder save never writes `inputValues` `{}` for a broker with inputs. | yes |
| U-0951 (F-EDT-290) | EVAM metadata/data/bind page entries not sampled. | Fetch EVAM Metadata `GRAPHQL` (`evamDefinitionId` null); Fetch EVAM Data `GRAPHQL` (5 inputs, pageNumber 0 and pageSize 20 as numbers); Bind data to component prop `TRANSFORM` (`graphqlData` ""), all EAGER. The EVAM Data Resource (composite) writes pageNumber "0" and pageSize "20" as strings. | yes |
| U-0952 (F-EDT-291) | Multi-table data page entry not sampled. | `GRAPHQL`, EAGER, `dataSources` [], `pageCursor` "", `pageNumber` 0, `pageSize` 20, `sort_order` "descend". | yes |
| U-0954 (F-EDT-295) | Data visualization data resource not yet observed. | "Data Visualization API for table data source", broker `1a44737f532201104096ddeeff7b12f5`, `definition.type` **REST**, EAGER, 17 inputs with real defaults (table "incident", filterQuery "active=true", groupBy ["assigned_to.active"], aggregateFunction "COUNT(DISTINCT" …). | yes |
| U-0955 (F-EDT-468) | Look Up Properties/Scope/Table Extensions/Regex page entries not sampled. | Types as the chapter says (COMPOSITE, TRANSFORM, TRANSFORM, COMPOSITE). Look Up Scope and Look Up Regex are written with `inputValues` `{}`; the others with their one input. | yes |
| U-0956 (F-EDT-469) | Now DateTime, DateConverter page entries not sampled. | Both `TRANSFORM`, EAGER; Now DateTime five inputs as ""; DateConverter four inputs (isConvertToScheduleDateTime false). | yes |
| U-0957 (F-EDT-470) | Data Driven Items / Tabs page entries not sampled. | Both `TRANSFORM`; Data Driven Items `dependentValue` " " (a single space), `element` null, `table` null; Tabs Transform `items` null. | yes |
| U-0958 (F-EDT-473) | Table route map / Build route map page entries not sampled; "no editor step is known". | Both can be added from the picker. Table route map `GRAPHQL` (`routeConfigId` ""); Build route map `SCRIPTLET` (`gqlData` ""). | yes |
| U-0959 (F-EDT-474) | Proxy brokers: `definition.type` on a page not yet observed. | Service Catalog Glide Form and AMB Watcher are written as `CLIENT_STATE` (Record Watcher too). Client Information was not added (not found in the rendered picker list). | partly |

## Statements proven wrong or changed
- ch17b F-EDT-280 says Update Record `inputValues` is `{}` (from a GitHub sample). UI Builder 30.1.12 writes all four inputs with defaults; `{}` is not what the builder writes (it may be a hand-made or older sample).
- ch17b F-EDT-473 "No editor step is known": both route-map brokers are in the picker.
- New: the Data visualization data resource is `definition.type` `REST` (first REST-typed stock entry in the catalogue).
- New: mutating resources (Create, Update, Delete, Update Multiple, Delete Multiple) are the only ones written `EXPLICIT`; all others `EAGER`.

## Not done
- A bound input (an input bound to a page parameter or client state) and a component property bound to a data resource output were not made by clicks in this sweep (time). The bound forms on p8 (UIBT-208) were written by Table API.
- Client Information proxy, Now Assist skill resource, GlideRecord Query / Collection Query, Glide Form (non-catalog): not added.

## Records
No new records by this helper for UIBS-07. Page p1 rows above (created by the first X3 helper, prefix "UIBM X3C").
