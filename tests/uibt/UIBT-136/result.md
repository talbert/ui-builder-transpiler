# UIBT-136: Read-only sweep 2: business rule scripts and lifecycle tables

- Date: 2026-11-28
- Status: PASS (read-only case; 20 items answered, see counts)
- Instance: dev435256 (personal developer instance) only. Nothing was written. No browser was used.
- Tool: `now-sdk query <table> -a pdi ...` only. Raw JSON of every read is in `tests/uibt/UIBT-136/reads/`.
- Tag for every fact below: [PDI] (read on the instance). A read of a script shows what the code says. It does not prove that the code ran.
- Tables that answered 403: none. Two script includes returned no `script` value because `sys_script_include.sys_policy` = `protected`: `global.BuilderToolkitAPIGlobal` (`8e3400c7779651100ed05d9c4f5a99da`) and `global.UXStarterExperiencePostOperation` (`2ea6e490733020104cb09434c4f6a790`). Marked "not read: protected" where they matter.
- Earlier tests used: UIBT-104 (which rules act on an update set commit) and UIBT-102 (assistant rule `b9411a0e…` needs `eventMappings`), both in `notes/instance/uibt-results-J-backlog1.md`. Test B1-18 (`payload_field_table`) is already cited in chapter 18.

## Summary

| U-id | One-line answer | Settled |
|---|---|---|
| U-0611 | The unmatched `definition.id` values are mostly controllers: 24 ids (31 entries) are `sys_ux_controller` rows with `definition.type` = `CONTROLLER`. 13 more ids (16 entries) have no row in `sys_metadata` at all. | partly |
| U-0645 | Script include `sn_uibtk_api.Experience` (`create` queues event `sn_uibtk_api.create.experience.acl`; script action "Create Experience ACLs" calls `createACL`). It does NOT use the four steps. | yes |
| U-0650 | Same code. The business rule only renames; the create code is `Experience.create` + `Experience.createACL`. | yes |
| U-0684 | No readable server code, reference field or property names `sys_ux_libuxf_endpoint`. The 38 rows are the general UX framework endpoints. Who reads the table is not shown. | no |
| U-0727 | All three points confirmed from the worker scripts in `sys_ux_lib_asset.content`. | yes |
| U-0734 | Read: 14 of 61 rules have a `test_script` (`function test(api) {...}`); 46 use `tests`; 1 has neither. | yes |
| U-0735 | `target_id` is the sys_id of the component's `sys_ux_macroponent` row on 38 of 40 rules that have one. One is a `sys_ux_controller` row, one is the text `earlyEvalId`. 21 rules have no `target_id`. | yes |
| U-0736 | Grammar of all 46 `tests` values listed: `or`/`and` groups, 3 query types, 3 `where` types, 13 expectation types, 4 operators. The engine is client code, so unused types are not known. | partly |
| U-0777 | Same as U-0684. Not tested, and no code to read. | no |
| U-0778 | Dictionary hints: `universal` = "Whether this MSW is meant to support infrastructure."; `order` = "import order of the service worker script". What each worker caches is read. Direction of `order` is still not proven. | partly |
| U-0779 | Same as U-0735 and U-0736: `target_id` answered, grammar listed for all 61 rows. | partly |
| U-1077 | The id is a hard-coded constant in `sn_uibtk_api.ComponentBuilderMetadata`. No row with this sys_id in `sys_metadata` or in 9 tables tried. | partly |
| U-1086 | Nobody fills it. `payload_field_table` is a calculated dictionary field (`sys_dictionary.virtual` = true). | yes |
| U-1097 | All five scripts read. All fill `required_translations`; conditions and sources differ per table. | yes |
| U-1098 | `JsonFormatterForMetadataRecords` read: every field of type `json` is parsed and written again with sorted object keys and indent 4. The 11 tables are confirmed. | yes |
| U-1099 | All six scripts read. Five reject; "Empty persistence config field" rejects nothing, it clears `state_persistence_config`. | yes |
| U-1100 | Both scripts read (duplicate extension point check; delete of `sys_ux_dependent_route` rows). | yes |
| U-1101 | All three scripts read. Only "Validate and Format Input Map JSON" rejects; the other two set fields. | yes |
| U-1103 | Script read: deletes the registry row that names the app config. | yes |
| U-1114 | Already settled by UIBT-102: the key is `eventMappings`. This read shows the same script line. | yes |

Counts: yes 13, partly 5, no 2.

## Per item

### U-0611
- Statement in the monograph: `ch14-scopes.md`, section 14.10.2 "How out-of-box experiences mix scopes": "48 `definition.id` values in the `data` JSON did not match a broker or a macroponent. [PDI] No source shows what they point at."
- What the read showed: Routes of `sys_ux_app_config` `4d69d0ed73c4301045216238edf6a7ea` (86 rows today) give 55 screen collections, 64 `sys_ux_screen` rows and 60 page macroponents. Their `sys_ux_macroponent.data` holds 190 entries with 109 distinct `definition.id` values. Looked up by sys_id: 72 ids (143 entries) are `sys_ux_data_broker` rows; 0 are `sys_ux_macroponent` rows; 24 ids (31 entries) are `sys_ux_controller` rows, all with `definition.type` = `CONTROLLER` (for example "Form", "List Controller", "SOW Record Controller", "Filter and Sort"); 13 ids (16 entries) match no row in `sys_ux_data_broker`, `sys_ux_macroponent`, `sys_ux_controller` or `sys_metadata` (9 `TRANSFORM`, 2 `REST`, 2 `CONTROLLER`; for example `9fb145750f9130100026c562ff767e3e` on "Service desk landing page PAR SNC", four ids on "Contact Card SNC" with Microsoft Teams names). 31 + 16 = 47 entries, close to the 48 of the note (the instance has changed since). Files: `reads/sow_data_defs_resolved.json`. [PDI]
- settled: partly. Two thirds of the unmatched entries are controllers. The 13 other ids point at rows that do not exist on this instance; the read does not show why (a plugin that is not installed is likely, not proven).

### U-0645
- Statement in the monograph: `ch14-scopes.md`, section 14 open questions, "All cases": "Which code writes the route ACL at create time, and whether it uses the four steps of "Update Ux Route ACLs"."
- What the read showed: `sys_script_include` `2cf577f89d231110f8772de6b52d4d8b` (`sn_uibtk_api.Experience`). The scripted REST operation `sys_ws_operation` `757f0bb6496f1110f8771a44d1920900` (POST `/api/sn_uibtk_api/buildertoolkit/experience`) calls `new Experience().create(name, appShellUI, path, homepage, roles)`. `create` inserts the app config and the registry row, then builds the name:
  `appACLPath = path.replaceAll("/", ".")`; `companyCode = gs.getProperty("glide.appcreator.company.code")` (906694 on this instance); `companyCodePrefix = "now"`; if the current application of the session is not `global` and `companyCode` is not empty and not `snc`, then `companyCodePrefix = "x." + companyCode`; `aclName = companyCodePrefix + "." + appACLPath + ".*"`.
  It then queues the event `sn_uibtk_api.create.experience.acl` (`sysevent_register` `bc5c1427a56f1110f877a4ad4cca489b`, table `sys_ux_page_registry`) with parm1 = the user's update set and parm2 = `{aclName, roles}`. The script action "Create Experience ACLs" (`sysevent_script_action` `d9dc1827a56f1110f877a4ad4cca4803`) calls `new Experience().createACL(aclName, roles, current.sys_scope)`. `createACL` looks for a `sys_security_acl` row with `operation=read`, `type=b9eb8a1b873303002941b53046cb1234` (`ux_route`), that name and that scope; if none, it inserts one through `global.BuilderToolkitAPIGlobal.createGlobalRecord` (not read: protected). If roles were given it inserts one `sys_security_acl_role` per role and deletes the auto-made role row for `7fcaa702933002009c8579b4f47ffbde` (`ACL_INTERNAL_ROLE_ID`). [PDI]
- The four steps are not used. Differences from the business rule: (1) the prefix comes from the system property and the session's current application, not from the scope name of the registry row; (2) there is no `sn` exception, only `snc`; (3) every `/` in the path becomes a dot (the business rule replaces only the first); (4) the ACL is written by an event, so it appears a moment after the experience.
- Other code that makes route ACL role rows: `sn_workspace_sta_0.StarterWorkspaceGenerator.updateAcl` (`ae4152a55b312010fb2a210bb881c789`) and `sn_portal_starte_0.StarterPortalGenerator.insertAclRoles` (`2aa0606fc31020100bf442583c40dd15`). The workspace one builds `x.<company code>.<path>.*`, or `now.<path>.*` when the code is `snc`, `sn` or `now`.
- settled: yes

### U-0650
- Statement in the monograph: `ch15-security.md`, section 15.4.2 "`ux_route` ACLs": "So this rule is not the code that writes the ACL on Create experience. That code is not in the notes."
- What the read showed: The business rule `576ab347776110105dccab6f58106119` was read again: after update, no condition, it only renames (`aclRecord.name = curACL; aclRecord.update()`), as the chapter says. The create code is `sn_uibtk_api.Experience.create` and `.createACL`, see U-0645. [PDI]
- settled: yes

### U-0684
- Statement in the monograph: `ch16-lifecycle.md`, section 16.2.6: "So the table may be an allow list for embedded pages only. We did not test this."
- What the read showed: `sys_ux_libuxf_endpoint`, 38 rows (22 `rest`, 16 `processor`), label "Embeddables Endpoint", package "UX Framework". The rows are the general endpoints of the framework (`/api/now/graphql`, `/api/now/uxf/databroker/exec`, `/api/now/uxframework/macroponent_drivers`, `/uxab/*`, `/amb`, `/xmlhttp.do`), plus two with "embeddable" in the name: `/uxembeddables.do` ("UxEmbeddables Processor") and `/api/now/uxframework/embeddable_macroponents`. No `sys_script_include`, `sys_script`, `sys_ws_operation`, `sys_processor` or `sys_ux_lib_asset` (category any) text contains `libuxf`; no `sys_dictionary` reference points to the table; no `sys_properties` name contains `libuxf` or `embeddable`. The only hint on a field is `sys_ux_libuxf_endpoint.type`: "Classification of the Endpoint". A sibling table `sys_ux_embeddable_log` ("Embeddable Log") exists. [PDI]
- settled: no. The reader of the table is platform code that is not on the instance as a record. The label and the two row names support "embeddables", nothing more.

### U-0727
- Statement in the monograph: `ch16-lifecycle.md`, section 16.11.4 "Managed service workers": "We did not read the scripts, so these three points are not confirmed."
- What the read showed: The scripts are in `sys_ux_lib_asset.content` (8 rows with `category=managed_service_worker`; no attachment). [PDI]
  - `polaris-sw-cache-uxf-rest` (`6b6d1b9fc82e597d9300f530d01da414`, 23,957 characters): answers POST requests to `/api/now/uxframework/macroponent_drivers` (not when the referrer is `/now/build/ui/…`, so not inside UI Builder) and `/api/now/uxframework/component_drivers`. Default config in the script: `referrerScope: '/now/'`, `cacheEnabled: true`, `ttl: 300000` for both URLs. It stores answers in IndexedDB `POLARIS_CACHE` (stores `macroponents`, `subroutes`) and the Cache API cache `polaris-cache`. On a hit it returns the cached answer and fetches again in the background; it can post `POLARIS_RELOAD_PAGE`. It takes the messages `POLARIS_CLEAR_CACHE`, `POLARIS_CONFIGURE_SW_CACHE`, `POLARIS_MSG_CHANNEL_INIT_PORT`.
  - `polaris-sw-prefetch-iframe` (`6cdff82efaecd4f65c913775acfa9dae`): on a navigation to `/now/nav/ui/classic/params/target/<page>` (or `/aiux/ui/classic`) it fetches the classic page `<page>` at once and keeps the promise (at most 6) for the iframe request that follows. It does not use a prefetch that was redirected.
  - `polaris-sw-prefetch-form-gql` (`8859110dbcf01b8c170db9e85fda9970`): only for POST `/api/now/graphql`. A request with the header `X-NOW-REQUESTED-PREFETCH` is fetched and kept under the header value (at most 20 entries). A later request with `X-NOW-REQUESTED-AS-PREFETCH-CACHED` and the same value gets that answer once.
- settled: yes

### U-0734
- Statement in the monograph: `ch16-lifecycle.md`, section 16.14.1, field table: "`sys_ux_diagnostic_rule.test_script` | script(8000) | Not read."
- What the read showed: `sys_ux_macroponent_rule`, 61 rows (all rules are of this child class). `test_script` has a value on 14 rows. The form is `function test(api) { … }`. The script reads `api.ruleElement` (the node under test: `elementId`, `propertyValues`, `eventMappings`, `definition.id`, `conditionals`, `extensionPoints`), `api.input.macroponent` (`sysId`, `composition`, `data`), `api.rule.notification_text`, `api.fetcher.GetAllClientScripts(mcpSysId)`, `api.fetcher.GetEventDefinitionById(sysId)`, `api.log.error`. It reports with `api.fail()` or `api.fail({element:{elementId, elementLabel}, target_type, notification_text, notification_target:[{type:'property', property:'pageDefinition'}]})`. Example rules: "Too many data brokers on the page" (more than 10 entries of the six broker types), "Too many controllers on the page" (more than 3), "All element must have a valid id", "Create warning for unused client scripts", "Remove orphaned page event handlers". 5 rules have `run_once` = true; all 5 are scripted. [PDI]
- settled: yes

### U-0735
- Statement in the monograph: `ch16-lifecycle.md`, section 16.14.1: "So the rule tests each node of the kind in `target_id`. That reading of `target_id` is not confirmed."
- What the read showed: 40 of 61 rules have a `target_id`. On 38 it is the sys_id of a `sys_ux_macroponent` row, and the rule name names that component (`15fe5064…` = "Image" for "image alt text empty"; `d37ce8ab…` = "Button" for "button event empty" and "button label empty"; 34 distinct macroponents). On 1 rule (`target_table=sys_ux_controller`) it is the `sys_ux_controller` row "Form" (`029f04e053610110ac9bddeeff7b1294`). On 1 rule ("Enable Early Evaluation for Data Brokers", `d2e524a4ffa52210763dffffffffff7d`) it is the text `earlyEvalId`, not a sys_id. The 21 rules with no `target_id` are general: 12 on `composition`, 3 on `layout`, 3 on `data`, 3 scripted with no `target_type`. The scripted rules take one node as `api.ruleElement`, which fits "one run per node". Note: `target_table` reads `sys_ux_data_broker` on the 3 layout rules and 3 data rules; it is not a reliable field. [PDI]
- settled: yes (for what `target_id` holds; the loop over nodes is in client code and was not read)

### U-0736
- Statement in the monograph: `ch16-lifecycle.md`, section 16.14.1: "The grammar of `tests` beyond this sample is not in the notes."
- What the read showed: 46 rules have a `tests` value. [PDI]
  - Top level: either one test `{"query":…, "expectation":…}` (36 rules) or `{"or":[…]}` (10 rules). Groups nest: `or` inside `or` (1 rule) and `and` inside `or` (1 rule). 58 single tests in all.
  - `query.type`: `Self` (50), `Children` (4), `Data` (4). `Children` and `Data` carry `where`: `{"type":"PropertyIsSet","propertyName"}`, `{"type":"PropertyIsSetToValue","propertyName","value"}` or `{"type":"DefinitionIsSetToId","id"}`.
  - `expectation.type` and keys: `PropertyIsSet` (`propertyName`, optional `path` array, for example `["button","aria-label"]`) 30; `ElementCount` (`operator`, `count`) 8; `EventCount` (`operator`, `count`) 4; `StyleIsNotUsingHardCodedValues` (`cssPropertyName`) 4; `Not` (`expectation`) 3; `StyleIsNotUsingNonResponsiveCssUnits` (`cssPropertyName`) 2; `PropertyIsSetToValue` (`propertyName`, `value`) 2; `IsPartOfBundle` 2; `EventTargetCount` (`operator`, `count`) 2; `PresetIsSetToId` (`value`) 1; `IsHiddenIsNotSetToTrue` 1; `LayoutVersionIsSetTo` (`operator`, `value`) 1; `StyleCSSPropertyIsSet` (`propertyName`, `styleType`) 1.
  - `operator` values: `>=` (11), `<=` (2), `=` (1), `>` (1).
- settled: partly. This is the full grammar in use on the instance. The engine that reads it is client code, so types that no rule uses are not known.

### U-0777
- Statement in the monograph: `ch16-lifecycle.md`, section 16.21 "Open questions", row 28: "Does the framework use `sys_ux_libuxf_endpoint` for every page, or only for embedded pages? | Not tested."
- What the read showed: See U-0684. No code that reads the table is stored as a record. [PDI]
- settled: no (needs a runtime test, for example an embedded page with one row set inactive or removed; that is a write and outside this case)

### U-0778
- Statement in the monograph: `ch16-lifecycle.md`, section 16.21, row 29: "What do `sys_ux_managed_service_worker.universal` and `order` do? What does each worker cache? | Scripts not read."
- What the read showed: `sys_documentation.hint`: `universal` = "Whether this MSW is meant to support infrastructure."; `order` = "import order of the service worker script"; `content_meta` = "JSON result of static analysis". `universal` is false on all 8 rows. What each worker does: [PDI]
  - `service-worker/core` (order 100, 39,879 characters): holds workbox 6.1.5 and `self.ServiceWorkerManager`. Caches JS assets `/uxasset/externals/…jsdbx` and `/uxab/…jsdbx` in `POLARIS_STATIC_ASSET_CACHE@<cache buster>`; page fragments `/uxpf/…jsdbx`; static UX globals `/uxgp/…jsdbx`; system properties `/uxsp/…jsdbx`; `$uxappimmutables.do?sysparm_request_type=ux_globals_minimal` (only when `Cache-Control` has `max-age=365000000` and `immutable`). `/uxasset/set-cache-buster/<n>` sets the cache buster. Status is kept in IndexedDB `POLARIS_SERVICE_WORKER`.
  - `polaris-sw-cache-uxf-rest` (200), `polaris-sw-prefetch-iframe` (300), `polaris-sw-prefetch-form-gql` (400): see U-0727.
  - `fetch-fallback` (1000): defines `self.handleFallbackResponse`. When no other worker wants a request and it is a navigation that is not a document or iframe, it fetches it itself.
  - `unified-developer-core-msw` (901), `glider-scripts-security-sw` (903), `vscode-workbench-webview-sw` (904): ServiceNow IDE. The last two are one line, `importScripts('/scripts/raw/sn_glider_app/….js?v=452')`.
- settled: partly. The hint says `order` is the import order, but not the direction. One fact speaks against "low first for all": the workers of order 100 to 400 call `self.handleFallbackResponse && self.handleFallbackResponse(shouldRespond)` at load, and that function is defined by the row with order 1000. The code that puts the scripts together is not a record. The effect of `universal` = true is not shown (no row has it).

### U-0779
- Statement in the monograph: `ch16-lifecycle.md`, section 16.21, row 30: "What is the full grammar of `sys_ux_macroponent_rule.tests`, and what does `target_id` point to? | One sample read."
- What the read showed: See U-0735 (`target_id` = the component's `sys_ux_macroponent` sys_id, one `sys_ux_controller`, one text) and U-0736 (grammar of all 46 values). [PDI]
- settled: partly (`target_id`: yes; grammar: all values in use, not the engine's full list)

### U-1077
- Statement in the monograph: `ch18-transpiler.md`, section 18.5 "Platform sys_ids that a generator must know": "`5832fd4d53c31010e6bcddeeff7b12db` | not found in `sys_metadata` | default layout template | `layout.default.templateId` | [TEST]" (and question 13 of section 18.12).
- What the read showed: `sys_metadata` by sys_id: 0 rows (also for the three other template ids in the notes: `28bde4cd…`, `1afa9dc1…`, `b09f4676…`). 0 rows in `sys_ux_macroponent`, `sys_uib_template` (24 rows in all, none with this id), `sys_uib_template_type`, `sys_uib_template_category`, `sys_ux_template_type`, `sys_ux_macroponent_type`, `sys_ux_layout_bounds`, `sys_ux_lib_component`, `sys_ux_style`, `sys_uib_toolbox_component`. One script include holds the id as a constant: `sn_uibtk_api.ComponentBuilderMetadata` (`d6254a8e53231210526a657920e5e6d3`), `RESPONSIVE_DEFAULT_CONTAINER_LAYOUT = {default: {type:'flex', root:null, children:null, rules:null, styles:{'flex-direction':'column'}, items:[], templateId:'5832fd4d53c31010e6bcddeeff7b12db'}, version:'3.1.0'}`. In the page create code (`sn_uibtk_api.Screen.create`), the argument `templateId` is a different thing: a `sys_uib_template` sys_id whose `macroponent` is copied. [PDI]
- settled: partly. The value is a fixed constant that the builder code writes, and no record has this sys_id in any table tried. That no table at all holds it is not proven.

### U-1086
- Statement in the monograph: `ch18-transpiler.md`, section 18.6.6, row 3: "`sys_declarative_action_payload_definition.payload_field_table` | `var__m_sys_declarative_action_payload_field_<row 3 sys_id>` | G. On a form save the platform fills it (test B1-18)." (the backlog text: "Who fills it on a form save is not known.")
- What the read showed: `sys_dictionary` row for `sys_declarative_action_payload_definition.payload_field_table`: `virtual` = true, `read_only` = true, `calculation` = `(function calculatedFieldValue(current) { return 'var__m_sys_declarative_action_payload_field_' + current.getUniqueValue(); }) (current)`. No business rule on the table sets the field (three rules read: "Verify Payload", "Generate / Update Variables", "Generate / Update Map Records"). [PDI]
- settled: yes. It is a calculated field. The platform computes it from the sys_id on every read; nothing "fills" it and a generator does not need to write it.

### U-1097
- Statement in the monograph: `ch18-transpiler.md`, section 18.8 "Business rules that fill fields", table "Rules that compute a field": "`sys_ux_screen`, `sys_ux_page_property`, `sys_ux_client_script`, `sys_ux_client_script_include`, `sys_declarative_action_payload_mapping` | "Extract translations ..." (one per table) | before insert, update | By their names: `required_translations`. Scripts not read."
- What the read showed: All five set `required_translations`, before insert and update. [PDI]
  - `sys_ux_screen`, "Extract translations from UX Screen" (`95871c9053031010d69cddeeff7b129e`), order 100, no condition: `UxFrameworkScriptables.extractTranslations(current.macroponent_config)`.
  - `sys_ux_page_property`, "Extract Translations from Page Property" (`53ebb2c7774710105dccab6f58106181`), order 100, condition `current.type == "json" || current.name == "experienceTitleAlias"`: `extractTranslations(current.value)`; for `experienceTitleAlias` the plain value is first wrapped as `{"type":"TRANSLATION_LITERAL","value":{"message":<value>,"comment":"","code":null}}`.
  - `sys_ux_client_script`, "Extract translations - UX Client Script" (`29172b8b050ae510f877765300c33cb6`), order 3000, when `script` or `type` changes: `JSON.stringify(new CreateUXTranslations().getRequiredTranslations(current.script, current.type), null, 4)`.
  - `sys_ux_client_script_include`, "Extract translations - UX Script Include" (`bddc98af058a2910f877765300c33ced`), order 3000, when `script` changes: the same call without `type`.
  - `sys_declarative_action_payload_mapping`, "Extract Translations" (`bed5b557c384311073890cf6bb40dd68`), order 100, when `payload_map` changes: `DeclarativeActionTranslationExtractor.getTranslations(payload_map, scope, previous list)`; empty string when there is none.
  - `CreateUXTranslations` (`d205af87050ae510f877765300c33ce4`): a regular expression finds `helpers.translate(` and `helpers.translateSync(` with a quoted string or an object literal as first argument. Result entries: `{message}` or `{message, code, comment}`; duplicates dropped.
  - `DeclarativeActionTranslationExtractor` (`a1373d97c384311073890cf6bb40ddcd`): a term value that is exactly `translate("…")` gives `{message, code: <scope name>, comment: ""}`; an entry of the old list with the same message is kept as it was.
- settled: yes

### U-1098
- Statement in the monograph: `ch18-transpiler.md`, section 18.8, same table: ""Fomrat JSON on record update" … The script is one call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. We did not read that script include."
- What the read showed: `sys_script_include` `e573310577022110569156391e5a9904` (`global.JsonFormatterForMetadataRecords`, public). `formatJsonRecord(record)` loops over every field of the record; when `getED().getInternalType() == "json"` it does `record[field] = JSON.stringify(JSON.parse(record[field]), this.replace, 4)`. `replace` returns each plain object with its keys sorted (`Object.keys(value).sort()`); arrays keep their order. There is no `try`/`catch` and no check for an empty value in the include. 11 rules have the name "Fomrat JSON on record update", all before insert and update, order 100, no condition: `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_addon_event_mapping`, `sys_ux_controller`, `sys_ux_extension_point`, `sys_uib_toolbox_component`, `sys_ux_app`, `sys_ux_interface`, `sys_ux_component_preset`, `sys_ux_controller_preset`, `sys_ux_dynamic_route_mapping`. Four more rules call the same include: "Validate and Format JSON on update" (`sys_ux_event`), "Validate and Format Input Map JSON" (`sys_declarative_action_assignment`), "Format JSON on record update" (`sys_ui_interaction`, `sys_ui_interaction_step_definition`). [PDI]
- settled: yes. The code agrees with the tested effect (sorted keys, indent 4, all JSON fields of the row). Only fields whose dictionary type is `json` are touched.

### U-1099
- Statement in the monograph: `ch18-transpiler.md`, section 18.8, table "Rules that reject a row": "`sys_ux_macroponent` | Detect Extends Circular Dependency; Detect Controller Circular Dependency; Restrict controller data id; Restrict controller properties; Block deprecated UXR Blank Appshell; Empty persistence config field | Scripts not read."
- What the read showed: All are before insert and update, order 100, active. [PDI]
  - "Detect Extends Circular Dependency" (`217a506a776211109b5e1b7dae5a997f`): aborts when `extends` is the row itself ("A macroponent cannot extend itself…"), when a row in the chain of `extends` extends this row, or when the chain reaches depth 10.
  - "Detect Controller Circular Dependency" (`0d2e08bf77b01110c9d933c1fa5a99f2`): only `category=ui_controller` with a value in `ext_controller_dep`. Walks `ext_controller_dep[].controllerSysId` to `sys_ux_controller.controller_macroponent`; aborts on a cycle or above level 20.
  - "Restrict controller data id" (`2559d28e431e511043478759bbb8f229`): only `category` `controller` or `ui_controller`. Aborts when a `data` entry has `elementId` = `controller`.
  - "Restrict controller properties" (`8fef492bff311110ef8fff4e253bf120`): same filter. Aborts when one key is in both `props[].name` and `output_prop_mapping`, or a key is `inputs`.
  - "Block deprecated UXR Blank Appshell" (`873dc458c753111072b211d4d8c260bf`, scope `sn_canvas_blank`): condition `previous.extends != fee17a0f5b130010b913cbd59b81c7c2 && current.extends == fee17a0f…`; aborts with "UXR Blank AppShell is deprecated…".
  - "Empty persistence config field" (`eaf6491243acc210526afe258fb8f2e8`): the script body is empty. The rule uses the "Set field values" part: `sys_script.template` = `state_persistence_config=`. Filter: `category` NOT IN `component,page,controller`. So it clears `sys_ux_macroponent.state_persistence_config` on other categories. It rejects nothing.
  - Also on the table and not in the chapter: "Clear layout bounds on record update" (`c9a9306837011210b373f94c24924bae`, after update): sets `sys_ux_layout_bounds.bounds` = `{}` for the page.
- settled: yes

### U-1100
- Statement in the monograph: `ch18-transpiler.md`, section 18.8, two places: "`sys_ux_app_route` | Check Duplicate Extension Point | Script not read." and (delete rules) "`sys_ux_app_route` | cascade delete of dependent routes | Script not read."
- What the read showed: "Check Duplicate Extension Point" (`8effd415933c82106bbcb05c6489184f`), before insert and update, order 100, filter `extension_pointISNOTEMPTY`: aborts with "Route - <route_type> already exists for this Extension point" when another `sys_ux_app_route` row has the same `route_type` and the same `extension_point`. "cascade delete of dependent routes" (`3a209714ff152210526affffffffff0f`), before delete: `deleteMultiple()` on `sys_ux_dependent_route` where `dependent_route` = the route's sys_id. The same script is on `sys_ux_interoperable_route` (`bb533f9cff952210526afffffffffffd`). A third rule not in the chapter: "Update par_dashboard name" (`0f5acbefc7a20110f376a0736cc26044`, after update), only for `app_config` `02dc36706f01011089060168e25b3691`. [PDI]
- settled: yes

### U-1101
- Statement in the monograph: `ch18-transpiler.md`, section 18.8, table "Rules that reject a row": "`sys_declarative_action_assignment` | Validate and Format Input Map JSON; Set action attributes; onInsert - Set condition fields defaults | Scripts not read."
- What the read showed: [PDI]
  - "Validate and Format Input Map JSON" (`be1a1bcf89103210cf79478b80c109f5`), before insert and update, filter `declarative_action_type=interaction`: rejects (four cases, see the rule table). It also formats the JSON fields of the row.
  - "Set action attributes" (`772e2f8653333300dda1ddeeff7b1243`), before insert and update, filter `declarative_action_type=action_component^ui_componentVALCHANGES`: sets `action_attributes`. It rejects nothing.
  - "onInsert - Set condition fields defaults" (`d5d60ba1378032105ea99c3fe4924bd8`), before insert: `read_access` = true and `required_user_role_names` = `snc_internal` when null. It rejects nothing.
  - Two more rules on the table fill `required_translations`: "Extract Translations From Input Map" (`b49ef65343531210d893e32b5bb8f2cf`) and "Extract Translations From Payload Map" (`9629389fc380311073890cf6bb40dd92`).
  - "Set Specificity for records - DA" (`2ad33ec1c7001010099a308dc7c260f0`): `specificity = Boolean(sys_domain) + tables * 10 + Boolean(view) + Boolean(workspace)`.
- settled: yes

### U-1103
- Statement in the monograph: `ch18-transpiler.md`, section 18.8, delete rules: "`sys_ux_app_config` | Cascade deletion of sys_ux_page_registry | Script not read."
- What the read showed: `sys_script` `fa4bf0c577b1211003565d9c4f5a99f9`, before delete, order 100: queries `sys_ux_page_registry` with `admin_panel` = the app config sys_id and `admin_panel_table` = `sys_ux_app_config`; deletes the first row found (`if (gr.next()) gr.deleteRecord()`). With the registry rule "Cascade deletion of sys_ux_app_config" the delete works from both sides. [PDI]
- settled: yes

### U-1114
- Statement in the monograph: `ch18-transpiler.md`, section 18.11 "What is known to break", item 45: "The rule expects a key that the node lacks. Which key is not known."
- What the read showed: Settled already by UIBT-102 (`notes/instance/uibt-results-J-backlog1.md`, row 13): the key is `eventMappings`. This read shows the same: `sys_ux_macroponent_rule` `b9411a0efff82210763dffffffffff70` "Remove orphaned page event handlers", `test_script` starts `const em = api.ruleElement.eventMappings; em.forEach(...)` with no check for a missing key. A second rule would fail the same way on a node with no `elementId`: "All element must have a valid id" (`c3443039ff8d2210763dffffffffff10`) reads `el.elementId.length`. [PDI]
- settled: yes

## Every business rule read

| Table | Business rule | sys_id | When | Order | Runs on | Active | What it does |
|---|---|---|---|---|---|---|---|
| `sys_ux_macroponent` | Block deprecated UXR Blank Appshell | `873dc458c753111072b211d4d8c260bf` | before | 100 | insert/update | true | Aborts when `extends` changes to `fee17a0f5b130010b913cbd59b81c7c2` (UXR Blank AppShell). |
| `sys_ux_macroponent` | Clear layout bounds on record update | `c9a9306837011210b373f94c24924bae` | after | 100 | update | true | After update: sets `sys_ux_layout_bounds.bounds` = `{}` on the first row whose `macroponent` is this page. |
| `sys_ux_macroponent` | Detect Controller Circular Dependency | `0d2e08bf77b01110c9d933c1fa5a99f2` | before | 100 | insert/update | true | Only `category=ui_controller` with a value in `ext_controller_dep`. Depth-first walk over `ext_controller_dep[].controllerSysId` -> `sys_ux_controller.controller_macroponent`; aborts on a cycle or above 20 levels. |
| `sys_ux_macroponent` | Detect Extends Circular Dependency | `217a506a776211109b5e1b7dae5a997f` | before | 100 | insert/update | true | Aborts when `extends` is the row itself, when a row in the `extends` chain extends this row, or when the chain is deeper than 10. |
| `sys_ux_macroponent` | Empty persistence config field | `eaf6491243acc210526afe258fb8f2e8` | before | 100 | insert/update | true | Does not reject. Empty script; the rule uses "Set field values": `state_persistence_config` = empty. Only when `category` is not `component`, `page` or `controller`. |
| `sys_ux_macroponent` | Extract translations from UX Macroponent | `ae3889b853871010d69cddeeff7b1214` | before | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_macroponent` | Fomrat JSON on record update | `a8653d4577022110569156391e5a99d3` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_macroponent` | Keyboard Shortcut Validator | `a934edc3ff632210811effffffffffab` | before | 200 | insert/update | true | Already in the chapter (order 200, aborts). |
| `sys_ux_macroponent` | Macroponent validator | `344e0850233200100e4bc50947bf65cd` | before | 100 | insert/update | true | Already in the chapter (never aborts). |
| `sys_ux_macroponent` | Restrict controller data id | `2559d28e431e511043478759bbb8f229` | before | 100 | insert/update | true | Only `category` `controller` or `ui_controller`. Aborts when a `data` entry has `elementId` = `controller` (reserved). |
| `sys_ux_macroponent` | Restrict controller properties | `8fef492bff311110ef8fff4e253bf120` | before | 100 | insert/update | true | Only `category` `controller` or `ui_controller`. Aborts on a key that is in both `props[].name` and `output_prop_mapping`, or on a key named `inputs` (reserved). |
| `sys_ux_app_route` | Check Duplicate Extension Point | `8effd415933c82106bbcb05c6489184f` | before | 100 | insert/update | true | Only when `extension_point` is not empty. Aborts with "Route - <route_type> already exists for this Extension point" when another `sys_ux_app_route` has the same `route_type` and `extension_point`. |
| `sys_ux_app_route` | Update Ux Route ACLs | `576ab347776110105dccab6f58106119` | after | 100 | update | true | Renames an existing `ux_route` ACL `<prefix>.<path>.<old route_type>` to the new `route_type`. Creates nothing. (Full script saved; matches chapter 15.) |
| `sys_ux_app_route` | Update par_dashboard name | `0f5acbefc7a20110f376a0736cc26044` | after | 100 | update | true | Only for `app_config` = `02dc36706f01011089060168e25b3691`: copies the route `name` to `par_dashboard.name` of the dashboard whose `sys_ux_macroponent` is the page of the route's screen collection. |
| `sys_ux_app_route` | cascade delete of dependent routes | `3a209714ff152210526affffffffff0f` | before | 100 | delete | true | On delete: deletes all `sys_ux_dependent_route` rows with `dependent_route` = this sys_id. |
| `sys_ux_app_config` | Cascade deletion of sys_ux_page_registry | `fa4bf0c577b1211003565d9c4f5a99f9` | before | 100 | delete | true | On delete: deletes the first `sys_ux_page_registry` row with `admin_panel` = this sys_id and `admin_panel_table` = `sys_ux_app_config`. |
| `sys_declarative_action_assignment` | Add playbooks to scratchpad | `b4a32da5ffa02010d48b53bd6338f1d1` | before_display | 100 | (display) | true | Display rule: `g_scratchpad.containsPlaybooks`. |
| `sys_declarative_action_assignment` | Calculate CRUD warning on load | `6161df83ff73b2109a84ffffffffffb5` | before_display | 100 | (display) | true | Display rule: `g_scratchpad.showCRUDWarningOnLoad`. |
| `sys_declarative_action_assignment` | Extract Translations From Input Map | `b49ef65343531210d893e32b5bb8f2cf` | before | 100 | insert/update | true | Fills `required_translations` from `translate("…")` calls found in `interaction_input_map`; empty string when none. Runs only for `declarative_action_type=interaction` when `interaction_input_map` changes. |
| `sys_declarative_action_assignment` | Extract Translations From Payload Map | `9629389fc380311073890cf6bb40dd92` | before | 100 | insert/update | true | Fills `required_translations` from `translate("…")` term values of `payload_map` (via `DeclarativeActionTranslationExtractor`); empty string when none. Only `declarative_action_type=uxf_client_action` and `payload_map` changes. |
| `sys_declarative_action_assignment` | Set Specificity for records - DA | `2ad33ec1c7001010099a308dc7c260f0` | before | 100 | insert/update | true | `specificity` = (1 if `sys_domain`) + 10 x number of tables in the hierarchy of `table` (0 for `global`) + (1 if `view`) + (1 if `workspace`). |
| `sys_declarative_action_assignment` | Set action attributes | `772e2f8653333300dda1ddeeff7b1243` | before | 100 | insert/update | true | Does not reject. Fills `action_attributes` (JSON object) from the attributes of `ui_component` (`DAUtility.getComponentAttributes`); `{}` when `ui_component` is empty. Only `declarative_action_type=action_component` and `ui_component` changes. |
| `sys_declarative_action_assignment` | Set values for model in new assignments | `5f62f665c7af3300099a308dc7c26091` | before_display | 100 | (display) | true | Display rule: on a new record copies the terms of `sysparm_fixed_query` into the fields; `form_position=action_bar` also sets `declarative_action_type=uxf_client_action`. |
| `sys_declarative_action_assignment` | Setup UX Form Action Info | `0b62e8ea0569d910f877a261ed35bb86` | after | 100 | insert/update | true | Already in the chapter (creates `sys_ux_form_action` and layout item). Not re-read in detail. |
| `sys_declarative_action_assignment` | Use Dynamic Evaluation property | `d138313aff2221108e72ffffffffffde` | before_display | 1 | (display) | true | Display rule: `g_scratchpad.dynamicEvaluationEnabled` from property `glide.list.actions_conditional_evaluation_enabled`. |
| `sys_declarative_action_assignment` | Validate and Format Input Map JSON | `be1a1bcf89103210cf79478b80c109f5` | before | 100 | insert/update | true | Only `declarative_action_type=interaction`. Aborts when `interaction_input_map` is not JSON ("Unable to parse JSON for 'Input Map'"), when `interaction` names no `sys_ui_interaction` row, when that row's `inputs` is not JSON, or when a required input has no value in the map. Also calls `JsonFormatterForMetadataRecords.formatJsonRecord(current)`. |
| `sys_declarative_action_assignment` | onInsert - Set condition fields defaults | `d5d60ba1378032105ea99c3fe4924bd8` | before | 100 | insert | true | Does not reject. Insert only. Sets `read_access` = true and `required_user_role_names` = `snc_internal` when each is null. |
| `sys_declarative_action_payload_definition` | Generate / Update Map Records | `5f909e5b533233003eddddeeff7b1277` | after | 200 | insert/update | true | When `applicable_to` or `payload_template` changes: one `sys_declarative_action_payload_mapping` per model (label = `<label> <model name>`, `payload_map` = `<element>=<default>^…^EQ` from the payload fields); deletes mappings of models no longer listed. |
| `sys_declarative_action_payload_definition` | Generate / Update Variables | `c8e98697533233003eddddeeff7b1256` | after | 100 | insert/update | true | When `payload_template` changes: one `sys_declarative_action_payload_field` per leaf key (`element` = key path joined with `@`, `internal_type=string`, `max_length=100`, `configurable=true`, `model` = this row); deletes fields no longer in the template; rewrites `payload_map` of each mapping. |
| `sys_declarative_action_payload_definition` | Verify Payload | `58ad0ad7533233003eddddeeff7b12a8` | before | 100 | insert | true | Insert only. Aborts with "Invalid JSON for payload" when `payload_template` is not JSON. |
| `sys_declarative_action_payload_field` | Update Map when configurable changes | `5d6b41e4539333003eddddeeff7b12ad` | after | 100 | update | true | When `configurable` changes: prepends `<element>=<default_value>^` to `payload_map` of every mapping of the definition. |
| `sys_declarative_action_payload_mapping` | Extract Translations | `bed5b557c384311073890cf6bb40dd68` | before | 100 | insert/update | true | Fills `required_translations` from `translate("…")` term values of `payload_map`; empty string when none. When `payload_map` changes. |
| `sys_ux_screen` | Delete Macroponent | `616e2bb577001110e70559033f5a99ac` | after | 100 | delete | true | Already in the chapter. Runs AFTER delete (not before). |
| `sys_ux_screen` | Detect Circular Dependency | `44041013b76832109e74b44f1e11a964` | before | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_screen` | Extract translations from UX Screen | `95871c9053031010d69cddeeff7b129e` | before | 100 | insert/update | true | `required_translations` = `UxFrameworkScriptables.extractTranslations(macroponent_config)`. No condition. |
| `sys_ux_screen` | Fomrat JSON on record update | `63cc79c977022110569156391e5a99be` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_screen` | Sync Screen name to Macroponent | `842f1a75e4801110f877229754cae880` | async_always | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_screen` | Validate screen conditions | `e0817362772200105dccab6f5810614a` | before | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_page_property` | Extract Translations from Page Property | `53ebb2c7774710105dccab6f58106181` | before | 100 | insert/update | true | Condition: `type` = `json` or `name` = `experienceTitleAlias`. `required_translations` = `UxFrameworkScriptables.extractTranslations(value)`; for `experienceTitleAlias` the value is first wrapped as a `TRANSLATION_LITERAL`. |
| `sys_ux_page_property` | UXR session ping validator | `77cebce3535a2010ff01ddeeff7b12e0` | before | 100 | insert/update | true | Only `name=uxr_session_ping`. Aborts unless `type` = `integer` and `value` is 0 or 30 to 1800. |
| `sys_ux_page_property` | UxPage Property Unique Name | `7b70833977622300c438c277d81061d3` | before | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_page_property` | Validate value if type is JSON | `4a11a0faff3322104955ffffffffff71` | before | 100 | insert/update | true | Already in the chapter. |
| `sys_ux_client_script` | Extract translations - UX Client Script | `29172b8b050ae510f877765300c33cb6` | before | 3000 | insert/update | true | `required_translations` = JSON (indent 4) of `CreateUXTranslations.getRequiredTranslations(script, type)`: every `helpers.translate(…)` / `helpers.translateSync(…)` call in the script. When `script` or `type` changes. |
| `sys_ux_client_script_include` | Extract translations - UX Script Include | `bddc98af058a2910f877765300c33ced` | before | 3000 | insert/update | true | Same call with `script` only. When `script` changes. |
| `sys_ux_addon_event_mapping` | Fomrat JSON on record update | `55eaf54977022110569156391e5a99e4` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_controller` | Fomrat JSON on record update | `f9ab398977022110569156391e5a992f` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_controller` | Prevent save if Definition already used | `ac989a7dc3ae2110ebed34897940dd4c` | before | 50 | insert/update | true | Aborts when `controller_macroponent` changed and a `sys_ux_controller` row already uses that macroponent. |
| `sys_ux_extension_point` | Fomrat JSON on record update | `fc5c71c977022110569156391e5a993f` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_extension_point` | Force controller to be provided | `1ede4d8443d52110e70583020cb8f2e7` | before | 100 | insert/update | true | Aborts with "Add a controller or fill in the controller dependencies field." when `controller` and `controller_dependencies` are both empty. |
| `sys_ux_extension_point` | Restrict controller dependency dep key | `653e5282435e511043478759bbb8f24a` | before | 100 | insert/update | true | Aborts when an entry of `controller_dependencies` has `depKey` = `controller` (reserved). |
| `sys_ux_extension_point` | Verify Component Field | `03fe642f77111110c9d933c1fa5a993e` | before | 100 | insert/update | true | Aborts when `type` is not `viewport` and `component` is empty, or `type` is `viewport` and `component` has a value. |
| `sys_uib_toolbox_component` | Fomrat JSON on record update | `9d0d79c977022110569156391e5a99ba` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_app` | Fomrat JSON on record update | `632bf54977022110569156391e5a99aa` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_interface` | Fomrat JSON on record update | `859cf1c977022110569156391e5a99cc` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_component_preset` | Fomrat JSON on record update | `ea6b718977022110569156391e5a99eb` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_controller_preset` | Fomrat JSON on record update | `58ebf98977022110569156391e5a9934` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |
| `sys_ux_dynamic_route_mapping` | Fomrat JSON on record update | `e53a798577022110569156391e5a9906` | before | 100 | insert/update | true | One call: `new JsonFormatterForMetadataRecords().formatJsonRecord(current)`. Rewrites every field of dictionary type `json` as `JSON.stringify(parsed, sortKeys, 4)`. |

All rows: [PDI]. Full rows with `filter_condition`, `condition` and `script`: `reads/br_ux.json` (137 rules on `sys_ux*`, `sys_uib*` and `sys_declarative_action*` tables).

Script includes, script actions and other code read:

| Record | sys_id | What it does |
|---|---|---|
| `global.JsonFormatterForMetadataRecords` | `e573310577022110569156391e5a9904` | See U-1098. |
| `global.CreateUXTranslations` | `d205af87050ae510f877765300c33ce4` | See U-1097. |
| `global.DeclarativeActionTranslationExtractor` | `a1373d97c384311073890cf6bb40ddcd` | See U-1097. |
| `global.JsonValidatorForExtControllerDepField` | `8b0e760ea3a312107e0bfe54f31e619f` | Called by "Macroponent validator". Aborts when `ext_controller_dep` is not a JSON array, when it has a value on a row that is not `ui_controller`, `bundle` or a Controller Builder component, or when an item lacks `name`, `label` or a real `controllerSysId`. |
| `sn_uibtk_api.Experience` | `2cf577f89d231110f8772de6b52d4d8b` | See U-0645. Also `_getRolesForExperience`: reads roles with the query `name=now.<path with dots>.*` only. |
| `sn_uibtk_api.BuilderToolkitConstants` | `56ddc65f1c72111003e45b7517caa3da` | `UX_ROUTE_ACL_TYPE_ID` `b9eb8a1b…1234`, `ACL_INTERNAL_ROLE_ID` `7fcaa702…`, `POLARIS_PARENT_APP_ID` `c86a62e2…`, `WORKSPACE_APP_SHELL_ID` `c276387c…`, `BREADCRUMB_APP_SHELL_ID` `e341e22c…`, `UXR_BASE_APP_SHELL_ID` `76a83a64…`. |
| `sn_uibtk_api.ACL`, `sn_uibtk_api.ACLRole` | `7f2e767f772f211003565d9c4f5a9968`, `dd0f32bf772f211003565d9c4f5a991d` | Thin handlers for `sys_security_acl` and `sys_security_acl_role`. |
| `sn_uibtk_api.ComponentBuilderMetadata` | `d6254a8e53231210526a657920e5e6d3` | Holds the constant layout with `templateId` `5832fd4d…` (U-1077). |
| `sysevent_script_action` "Create Experience ACLs" | `d9dc1827a56f1110f877a4ad4cca4803` | See U-0645. |
| `sys_ws_operation` "Experience" (POST) | `757f0bb6496f1110f8771a44d1920900` | Calls `Experience.create`. |
| `sn_workspace_sta_0.StarterWorkspaceGenerator` | `ae4152a55b312010fb2a210bb881c789` | `updateAcl`: adds role rows to the route ACL of a starter workspace. |
| `global.BuilderToolkitAPIGlobal`, `global.UXStarterExperiencePostOperation` | `8e3400c7…`, `2ea6e490…` | not read: `sys_policy` = `protected` |
| 8 `sys_ux_lib_asset` rows, `category=managed_service_worker` | in `reads/msw_assets.json` | See U-0727 and U-0778. |

## Monograph statements proven wrong

1. `ch18-transpiler.md`, section 18.8, table "Rules that reject a row", row `sys_declarative_action_assignment`: "Set action attributes" and "onInsert - Set condition fields defaults" reject nothing. They set `action_attributes`, and `read_access` / `required_user_role_names`. They belong in "Rules that compute a field". Only "Validate and Format Input Map JSON" rejects, and only for `declarative_action_type=interaction`.
2. `ch18-transpiler.md`, section 18.8, same table, row `sys_ux_macroponent`: "Empty persistence config field" rejects nothing. It clears `state_persistence_config` when `category` is not `component`, `page` or `controller`.
3. `ch18-transpiler.md`, section 18.6.6, row `payload_field_table`: "Set by G. On a form save the platform fills it". The field is calculated (`sys_dictionary.virtual` = true). Nobody fills it and a generator does not need to write it.
4. `ch15-security.md`, section 15.4.2, and `ch18-transpiler.md` section 18.7.8 (which "holds the same rule"): the four steps of `getVendorPrefix` describe the rename rule only. Create experience in UI Builder uses another rule: `now` unless the session's current application is not Global and the property `glide.appcreator.company.code` is set and is not `snc`; then `x.<company code>`. The scope name is not used. Every `/` of the path becomes a dot.
5. `ch16-lifecycle.md`, section 16.14.1, text under the sample: "So the rule tests each node of the kind in `target_id`" holds for 38 rules, but the field table should say that `target_id` can be empty (21 rules), a `sys_ux_controller` sys_id (1) or plain text (1), and that `target_table` is wrong on 6 rules (layout and data rules say `sys_ux_data_broker`).
6. `ch14-scopes.md`, section 14.10.2: "48 `definition.id` values … did not match a broker or a macroponent … No source shows what they point at": 31 of the entries are controllers (`sys_ux_controller`).

## Monograph statements confirmed

1. `ch15-security.md` 15.4.2: "Update Ux Route ACLs" runs after update, finds the registry through `admin_panel`, replaces only the first `/`, renames and never creates. All confirmed by the script.
2. `ch18-transpiler.md` 18.8: "Fomrat JSON on record update" on 11 tables, before insert and update; one call to `JsonFormatterForMetadataRecords`; sorted keys and indent 4 for every JSON field.
3. `ch18-transpiler.md` 18.8: the five "Extract translations" rules fill `required_translations` before insert and update (with the conditions listed under U-1097).
4. `ch18-transpiler.md` 18.8: "Verify Payload" stops an insert with invalid `payload_template`; "Generate / Update Variables" makes one field per leaf key; "Generate / Update Map Records" makes one mapping per model; "Set Specificity for records - DA" sets `specificity`.
5. `ch18-transpiler.md` 18.5 and question 13: `5832fd4d53c31010e6bcddeeff7b12db` is not in `sys_metadata`.
6. `ch18-transpiler.md` 18.11 item 45 with UIBT-102: the assistant rule `b9411a0e…` fails on a node with no `eventMappings`.
7. `ch16-lifecycle.md` 16.11.4: the three name-based guesses about the Polaris workers; 8 worker rows, `universal` false on all; each points to a `sys_ux_lib_asset` row with `category=managed_service_worker`.
8. `ch16-lifecycle.md` 16.14.1: 61 rules, all of the child class; `target_type` `composition` 50, `data` 5, `layout` 3, empty 3; severity 52 `warning` and 9 `error`; 59 active; the five category counts; "Enable Early Evaluation for Data Brokers" has an empty `tests`.
9. `ch16-lifecycle.md` 16.2.6: 38 `sys_ux_libuxf_endpoint` rows, 22 `rest` and 16 `processor`, three packages (31, 4, 3).

## Extra finding (outside the 20 items)

- `ch14-scopes.md`, open question "Why the experience overview shows "Roles: No roles found" for scoped experiences that have a route ACL": `sn_uibtk_api.Experience._getRolesForExperience` reads the roles with `name=now.<path>.*`. An ACL named `x.<code>.<path>.*` never matches. This is a code read, not a test. [PDI]
