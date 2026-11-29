# UIBT-148: Read-only sweep 3: workspaces, actions and the shell

- Date: 2026-11-28
- Status: PASS (read-only case; 25 open points read)
- Instance: dev435256 (personal developer instance). **No writes.** No browser. No UI Builder.
- Tools: `now-sdk query <table> -a pdi` only. Raw JSON of every read is in `tests/uibt/UIBT-148/reads/` (helper scripts `q.sh`, `ld.py`).
- Tables that answered 403: none. One table gave 0 rows and no error: `pa_dashboards`.
- Earlier results checked first (`notes/instance/uibt-results-*.md`, `sweep-results-*.md`): none of them settles one of the 25 points, except U-0448, which tests UIBT-60 and UIBT-61 settled (the chapter text already says so).
- Tag for every finding below: [PDI].
- Counts: yes 11, partly 10, no 4.

## Summary

| U-id | One-line answer | settled |
|---|---|---|
| U-0361 | The target is `ui_notification_route` row "Agent Workspace" (table extends `notification_route`, package "UI Notifications") | yes |
| U-0363 | `wsLayout` binds `notificationsEnabled` to `uxPropertiesAndAuthRoutes.chrome_notificationsEnabled.global`; 0 `sys_ux_page_property` rows have that name | yes |
| U-0364 | `wsResizablePanes` binds 4 of the state values; the 2 `enable...ChatShellContainer` values are conditions of two chat shell nodes; `savedDividerPosition` is read by a client script | yes |
| U-0365 | Event `CHAT_SCREEN_ACTION_TO_APP_SHELL` has one payload field, `chatRenderedPayload` (json); the script reads `chatRenderedPayload.isChatShown` | yes |
| U-0379 | Field lists read: `pa_dashboards` 23 own fields + 10 from `analytics_dashboard`; `pa_tabs` 7 fields | yes |
| U-0381 | Both close matches exist with descriptions; the caption spellings cannot be proven from rows | partly |
| U-0389 | Two UI policies make `client_action` and `interaction` mandatory by `declarative_action_type` | yes |
| U-0399 | A UI policy makes `action_component` mandatory by type; it has no mandatory action for `action_component_tag` | partly |
| U-0401 | Of 30 related list actions "Add", 12 are `action_component` (no mapping needed); 1 SOW client action has 0 mappings | partly |
| U-0402 | 42 action configurations: 13 by page property, 22 more as a literal `actionConfigId` in a macroponent, 7 not found | partly |
| U-0413 | 12 route rows read; none has "SRP Record" as parent; the one `modalContainerViewport` row points to a macroponent sys_id with no row | partly |
| U-0414 | The data chain is complete: the List page maps `LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED`; no click | partly |
| U-0418 | `model` is dictionary-mandatory, an unconditional UI policy hides it, and every module filters on `model`; the fill at runtime was not clicked | partly |
| U-0428 | Same as U-0413: the likely row is `28eef3cb...`, but its parent sys_id is not "SRP Record" and has no row | partly |
| U-0434 | The rows hold only `src`, `userSettings` and the source script name `polaris-app-shell`; no row says how the URL loads | no |
| U-0438 | Three UI policies, one per field, make each field mandatory and visible only for its `type` | yes |
| U-0440 | `sys_app_module` has `route`, `screen`, `ux_list`, `karuna_route`; only 1 row fills one of them; no editor-made module exists | partly |
| U-0441 | Three values are `sys_app_application` rows; the fourth is a `sys_app_module` row ("Connect Chat") | yes |
| U-0443 | No property row; four LIKE queries gave 0 rows | no |
| U-0445 | Description is "Banner image for UI16", package "UI16" | yes |
| U-0446 | Same as U-0443: no row | no |
| U-0447 | Names still unknown; candidates on the instance are listed | no |
| U-0448 | Settled before by UIBT-60/61; today `admin` has 0 theme preference rows | yes |
| U-0465 | Spelling confirmed: 7 `sys_ux_style` rows hold `--now-unified-nav_menu--background-image-alpha` | yes |
| U-0472 | The logo picture comes through `MyCompany.getBannerSrc()` with the fallback `glide.product.image.light`; the logo target resolver is not in a row | partly |

## Per-item blocks

### U-0361
- Statement in the monograph: `ch09-workspaces.md`, 9.4.7 Other shell properties: "`chrome_notification_uiRoute` ... A sys_id for the notification tray. ... The target table is not confirmed."
- What the read showed: `sys_metadata` `sys_id=cb1af195872023002941b53046cb0b4e` gives `sys_class_name=ui_notification_route`, `sys_name=Agent Workspace`, scope `global`. The row in `ui_notification_route`: `name=Agent Workspace`, `description=UI Notifications for Agent Workspace`, `payload_type=e10e1a24872313002941b53046cb0be9` (reference to `ui_notification_payload_processor`), created 2018-09-13. `sys_db_object`: label "UI Notification Route", `super_class=notification_route`, package "UI Notifications". The table has 2 rows; the other is "Next Experience Route" (`bccd1214533201107cd3ddeeff7b1289`). The page property row is `b705ef1c531230108b91ddeeff7b12ad` on the page "Service Operations Workspace"; it is the only row with this name. [PDI]
- settled: yes

### U-0363
- Statement in the monograph: `ch09-workspaces.md`, 9.4.10 Inside the shell macroponent: "`wsLayout` also reads `notificationsEnabled` from a key named `chrome_notificationsEnabled`. No page property with that name is in the notes."
- What the read showed: `sys_ux_macroponent.composition` of "Workspace App Shell" (`c276387cc331101080d6d3658940ddd2`, scope `sn_app_shell_aw`), element `wsLayout`, property `experienceChromeSettings.notifications_config.notificationsEnabled` = `DATA_OUTPUT_BINDING` with address `["uxr_app_shell_data_source_1","uxPropertiesAndAuthRoutes","chrome_notificationsEnabled","global"]`. The sibling `notificationUiRoute` uses the same path with `chrome_notification_uiRoute`. So the key is a page property name. `sys_ux_page_property` with `nameLIKEnotificationsEnabled^ORnameLIKEnotifications`: 0 rows. All names that start with `chrome_` on the instance: `chrome_footer`, `chrome_header`, `chrome_toolbar`, `chrome_main` (9), `chrome_preferences` (8), `chrome_tab` (18), `chrome_notification_uiRoute` (1). [PDI]
- settled: yes (the key is a page property name, and no experience on the instance has that page property, so the binding gives no value)

### U-0364
- Statement in the monograph: `ch09-workspaces.md`, 9.4.10: "The names suggest that the pane values belong to `wsResizablePanes` and to the agent chat. The notes do not show the bindings."
- What the read showed: same row, element `wsResizablePanes`, `propertyValues`: `defaultDisplayedPane` = STATE_BINDING `resizePaneConfig.defaultDisplayedPane`; `displayDividerButton` = `resizePaneConfig.displayDividerButton`; `dividerStyles` = `resizePaneConfig.dividerStyles`; `defaultDividerPosition` = STATE_BINDING `dividerPosition`; `leftPaneConstraints` and `rightPaneConstraints` = STATE_BINDING of the same names; `panesPosition` = literal `left-right`. Two nodes that the chapter table does not list: `wsConditionalChatShellResize` (child of `wsResizablePanes`; condition = STATE_BINDING `enableResizeChatShellContainer`; item `wsResizeChatShellContainer`, "Chat Shell Container") and `wsConditionalChatShellNonResize` (child of `rightContainer`; condition = `enableNonResizeChatShellContainer`; item `wsChatShellContainer`). Each holds a viewport `wsChatShell` with `viewportInfo.route` = `chat`. `savedDividerPosition` has no binding in `composition`; client script `2875ffb743341210db435014cfb8f2dd` reads it (`api.setState('dividerPosition', api.state.savedDividerPosition)`). The state value `route` has no state binding in `composition` or `data`. [PDI]
- settled: yes (the use of the state value `route` stays unknown)

### U-0365
- Statement in the monograph: `ch09-workspaces.md`, 9.4.10: "`handled_events` holds one `sys_ux_event` sys_id, `6959ff3b43341210db435014cfb8f288`. ... The notes do not show the payload."
- What the read showed: `sys_ux_event` `6959ff3b43341210db435014cfb8f288`: `event_name=CHAT_SCREEN_ACTION_TO_APP_SHELL`, label the same, scope sys_id `4524dc30c331101080d6d3658940dd22` (`sn_app_shell_aw`), `props` = one field `{"name":"chatRenderedPayload","label":"Chat rendered payload","fieldType":"json","valueType":"string"}`. `sys_ux_client_script` `2875ffb743341210db435014cfb8f2dd`, name "Update Resize Left Panel in App Shell", macroponent "Workspace App Shell": it reads `event.payload.chatRenderedPayload.isChatShown`. When no utility panel content is hoisted, it sets `resizePaneConfig.defaultDisplayedPane` to `both` if `api.context.app.enable_resize_shell_container` and `isChatShown` are true, else `right`. With `both` it also sets `dividerPosition` from `savedDividerPosition`. `sys_ux_macroponent.dispatched_events` of the shell is empty. [PDI]
- settled: yes

### U-0379
- Statement in the monograph: `ch09-workspaces.md`, 9.10.8 Older dashboard tables: "The notes hold no field list for `pa_dashboards` and `pa_tabs`."
- What the read showed: `sys_db_object`: `pa_dashboards` label "Dashboard", `super_class=analytics_dashboard`, package "Performance Analytics"; `analytics_dashboard` label "Analytics Dashboard", `super_class=sys_metadata`, package "PAR Analytics Artifacts"; `pa_tabs` label "Tab", `super_class=sys_metadata`. `sys_dictionary` (40 rows with an element, file `reads/u0379_dict.json`):
  - `analytics_dashboard`: `name` (translated_field, 100, mandatory), `description` (translated_field, 4000), `active` (boolean, default true), `certified` (boolean), `base_dashboard` (reference `analytics_dashboard`), `ready_to_migrate` (string, default "Not Applicable"), `sys_domain`, `sys_domain_path`, `sys_overrides`, `sys_id`.
  - `pa_dashboards` own fields: `owner` (reference `sys_user`, mandatory, default `javascript:gs.getUserID();`), `group` (reference `pa_dashboards_group`), `order` (integer), `color` (string 7), `no_tabs` (boolean), `experience_dashboard` (reference `par_dashboard`), `breakdown_source` (reference `pa_dimensions`), `is_breakdown`, `managed_breakdown` (reference `pa_breakdowns`), `managed_publisher` ("Act as filter", reference `sys_ui_hp_publisher`), `disable_multiple_element`, `no_bulk_migration`, `should_migrate_permissions`, `notification_text`, `notification_link_label`, `notification_link_url`, `visible_to` (integer, default 2), `role_override` ("Visible by all roles", default true), `roles` (user_roles), `restrict_to_roles` (user_roles), `users` (glide_list `sys_user`), `groups` (glide_list `sys_user_group`), `sys_id`.
  - `pa_tabs`: `name` (translated_field, 255, mandatory), `page` (reference `sys_portal_page`, mandatory), `canvas_page` (reference `sys_grid_canvas`), `sys_domain`, `sys_domain_path`, `sys_overrides`, `sys_id`.
  - Row counts: `pa_tabs` 24 rows; `pa_dashboards` 0 rows returned (no error). [PDI]
- settled: yes

### U-0381
- Statement in the monograph: `ch09-workspaces.md`, 9.13.3 Search, menu and banners: "The captions do not give exact spellings for the second and fourth names. ... Two properties on the PDI are close matches".
- What the read showed: `sys_properties` with `nameLIKElanding_page^ORnameLIKEuser_criteria^ORname=glide.login.home` (10 rows). `glide.next_experience.user_selected_landing_page_enabled` = `true`, type string, no description, package "Unified Navigation Admin Configuration" (`1a2a9378553f03102ca070799200e832`). `glide.ux.user_criteria_enabled` = `false`, boolean, package "UX Framework User Criteria", description "Enable use of User Criteria records instead of Roles fields for UX Framework variants." (`623a47da73205010fd843c78caf6a772`). `glide.login.home` = `ui_page.do?sys_id=9463468983e41f10d6401665eeaad3ac`. No other property name with `landing_page` or `user_criteria` fits a workspace landing page. [PDI]
- settled: partly (the two rows fit what the videos say, and the description of the second one matches; the spoken names cannot be proven from rows)

### U-0389
- Statement in the monograph: `ch10-actions.md`, 10.4.2 Implementation: "`client_action` and `interaction` both show as mandatory in the dictionary. But 228 rows leave `client_action` empty. So the form can make each field mandatory only for the matching type."
- What the read showed: `sys_dictionary.mandatory=true` on `sys_declarative_action_assignment`: `client_action`, `interaction`, `label`, `model`, `table`. `sys_ui_policy` `d7b80e1c73933300cf4794ebc4f6a764` "Show/Hide OOB action reference": `conditions=declarative_action_type=dispatch_action^ORdeclarative_action_type=uxf_client_action`, active, `on_load=true`, `reverse_if_false=true`; its `sys_ui_policy_action` on `client_action`: `mandatory=true`, `visible=true`. `sys_ui_policy` `2b02270493071210f2ad6626e1891839` "Show/Hide UI interaction": `conditions=declarative_action_type=interaction`, reverse true; action on `interaction`: `mandatory=true`, `visible=true`. The table has 67 UI policies and 1 data policy (`9f46b7b673133300cf4794ebc4f6a7ca`, makes `model` read-only when filled; no mandatory rule). Rows today: 706 (703 `sys_declarative_action_assignment`, 3 `sys_row_action_assignment`); 230 leave `client_action` empty; `interaction` is filled on 12 rows, all of type `interaction`. [PDI]
- settled: yes (count today is 230 of 706, not 228)

### U-0399
- Statement in the monograph: `ch10-actions.md`, 10.7 `sys_declarative_action_definition`: "The dictionary marks `action_component` and `action_component_tag` as mandatory. ... So the form can enforce the rule only for the component type."
- What the read showed: `sys_dictionary.mandatory=true` on the table: `action_component`, `action_component_tag`, `applicable_to`. `sys_ui_policy` `6d6f347553332300099addeeff7b12a9` "Show / Hide action comonent on action type selection": `conditions=action_type=action_component^action_typeNOT INdispatch_action,glide_record`, reverse true. Its two actions: `action_component` `mandatory=true`, `visible=true`; `action_component_tag` `mandatory=ignore`, `visible=true`. A sister policy `11dfb87553332300099addeeff7b1261` makes `dispatch_action` mandatory for the type `dispatch_action`. The table has 3 UI policies, no data policy, and 1 client script ("Remove UI Component choice", removes the option `action_component` for users without `maint` on other records). Rows: 16; `action_component` type 6 rows (component and tag both filled), `dispatch_action` 7 rows and `server_script` 3 rows (both empty). [PDI]
- settled: partly (proven for `action_component`; for `action_component_tag` the policy only shows or hides the field and leaves "mandatory" as the dictionary has it, so how the form treats the hidden tag was not seen)

### U-0401
- Statement in the monograph: `ch10-actions.md`, 10.8.8 Out-of-box actions with no mapping: "He found no event mapping row in its related list. ... The cause is not known."
- What the read showed: `sys_declarative_action_assignment` with `label=Add` and model "Related List": 30 rows. 12 rows have `declarative_action_type=action_component` (all scope `global`; tables `incident`, `task_ci`, `task_location`, `task_outage`, `task_cmdb_ci_service`, `task_service_offering`, `change_request`, `interaction_related_record`, `task_cmdb_ci_business_app`); all 12 have 0 `sys_ux_addon_event_mapping` rows (`source_da`). 18 rows are `uxf_client_action`; 15 of them have 1 to 5 mappings and 3 have none: `0a31e90077e63010012f06e57b5a99ba` (scope `sn_sow_inc`, table `task_location`), `3f5293b277e2301058119a372e5a992b` (`global`, `cmdb_m2m_business_process_ci`), `6b5063bb4388421066b7c0aed9b8f26c` (`sn_gf`). The SOW rows with mappings use the controller "Form" with `RECORD#OPEN_MODAL`, or the parent "Incident Overview" with `SOW_RECORD#OPEN_MODAL`. [PDI]
- settled: partly (one cause is shown: an "Add" of the type `action_component` renders a component and needs no mapping; which row the speaker opened is not known, and one SOW client action really has no mapping)

### U-0402
- Statement in the monograph: `ch10-actions.md`, 10.9.2 How an experience points to its action configuration: "Many action configurations have no page property that points to them. Component properties probably bind them."
- What the read showed: `sys_ux_action_config`: 42 rows. `sys_ux_page_property` with `nameLIKEactionConfig`: 13 rows, all named `actionConfigId`, each value one of the 42 sys_ids. For the other 29, a search `sys_ux_macroponent.compositionLIKE<sys_id>^ORdataLIKE<sys_id>^ORstate_propertiesLIKE<sys_id>` found 22 in at least one macroponent (file `reads/u0402_like_search.json`). Sample: macroponent "Catalog items" (`ccccb74573021010e12d1e3014f6a7ca`) holds `"actionConfigId": {"type":"JSON_LITERAL","value":"5c3af4c1eb002010e0ef83c45e5228d0"}`. 7 were found nowhere in those fields or in `sys_ux_screen.macroponent_config`: `0aacbb7c436755101f6d73e60db8f2bd`, `34875603b7a23210cc4880408e11a9c3`, `66e3c307531731101152ddeeff7b12fa`, `6fe416daff102210c1b3ffffffffffb1`, `7da45826ffa21e10f14017fe793bf1c8`, `c583647b77311110638cfe21fe5a9989`, `fa4769927711011023651605bc5a9992`. [PDI]
- settled: partly ("component properties bind them" is true for 22 of 29; 7 have no pointer in the fields searched)

### U-0413
- Statement in the monograph: `ch10-actions.md`, 10.12.3 A button that opens a modal: "No route row names "SRP Record" itself as its parent. Which row the page uses for this click is not tested."
- What the read showed: `sys_ux_app_route` with `route_type=sowformmodalv2`: 12 rows; 11 have `app_config` "Service Operations Workspace", 1 (`faa79a2e43093110c0d35dd2f7b8f224`) has no app config and the parent "UXR Base Experience Shell". Parents and element ids: "Record Information" `modal_viewport` (2 rows), "SOW Overview" `modal_viewport` (2), "SOW Overview Tier2" `modal_viewport` (2), "Incident Overview" `modal_viewport` (1), "Record Information - Catalog" `modal_viewport` (1), "Workspace App Shell" with no element id (2: `af32ab6c530131102f10ddeeff7b12ea` with `view` as a field, `bf0f7bcbb7573110a7ba0f68ee11a91d` without), and 1 row `28eef3cbb7573110a7ba0f68ee11a937` with `modalContainerViewport` and `parent_macroponent=fc319b36537030102d05ddeeff7b12bd`. That sys_id has no row in `sys_ux_macroponent` and none in `sys_metadata`. "SRP Record" is `sys_ux_macroponent` `c5d9c00443fa2110f20fff53e9b8f2d0` (scope `sn_sow_record`); `sys_ux_app_route.parent_macroponent=c5d9c004...`: 0 rows. Its `composition` has the viewport `modalContainerViewport` with the preset "Record viewport modal" (`b76d5b8043432110379ea5dccbb8f297`) and two extension points ("SOW Record page modals" `2dc9d29a43372110361dff53e9b8f267`, "Record page modals" `e38960c1c30301103581a5a1d840dd45`). Its `internal_event_mappings` key `sn_sow_record.SOW_RECORD#OPEN_FORM_MODAL_V2` has one `DATABROKER_OP` target: controller "Form" (`029f04e053610110ac9bddeeff7b1294`), operation `RECORD#OPEN_MODAL`, payload `route`, `fields`, `params` plus `parentFormFields: api.data.record.form.fields`, and `size` when given. Optional parameters differ per row; "Incident Overview" also has `hideOptionalFields`. [PDI]
- settled: partly (the handler and all 12 rows are read; the only row for `modalContainerViewport` points to a parent that is not on the instance, so the row used at runtime needs a click with the network panel)

### U-0414
- Statement in the monograph: `ch10-actions.md`, 10.12.6 A list action that fires a page event: "The target event is a navigation event. So the click opens the record page for a new record. This reading comes from the data."
- What the read showed: `sys_ux_addon_event_mapping` `533cee390f2350107d20409dc4767ee3` "UXF List New": `source_da=17c13e7273131010a0a79329faf6a794` (label "New", `action_name=create-new-uxf`, `declarative_action_type=uxf_client_action`, `action_payload={"route":"record","fields":{"table":"{{table}}","sysId":"-1"}}`), `parent_macroponent=2c08111d0fc21010036a83fa68767ef6` ("List", scope `sn_uib_base_aw`), `source_element_id=list`, `target_event=8c1321d50f1310107d20409dc4767e52` (`LIST#NAV_ITEM_SELECTED`, empty `props`). The "List" macroponent lists that event in `handled_events`, and its `internal_event_mappings` key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` has one target of type `EVENT` with `apiName=sn_canvas_core.NAV_ITEM_SELECTED` (event sys_id `8b82bf18e5276c8e423b6e4e0889b463`) and the payload keys `route`, `fields`, `params`, `redirect`, `passiveNavigation`, `title`, `external`, `multiInstField`, `targetRoute`, each an `EVENT_PAYLOAD_BINDING` of the same name. [PDI]
- settled: partly (the chain from the action to the shell navigation event is complete in the rows; nobody clicked New in this case)

### U-0418
- Statement in the monograph: `ch10-actions.md`, 10.14 Menu paths: "A new form has a hidden required field. ... The field is most likely `model`."
- What the read showed: `sys_dictionary` on `sys_declarative_action_assignment`: `model` has `mandatory=true` (the others are `client_action`, `interaction`, `label`, `table`). `sys_ui_policy` `52a59b2653032300099addeeff7b12e1` "Show / Hide Position for form actions" has empty `conditions`, `on_load=true`, `global=true`; its action on `model` is `visible=false`, `mandatory=ignore`. Data policy `9f46b7b673133300cf4794ebc4f6a7ca` makes `model` read-only when it is filled. `sys_app_module` rows for the table (15 rows): every active list module carries the model in its filter, for example "List Actions" (`0d18d65673033300cf4794ebc4f6a7dd`) `query=sys_declarative_action_assignment_list.do?sysparm_fixed_query=model%3Dc3547169534723003eddddeeff7b126c&sysparm_view=list_action`, "Related List Actions" with `model%3Dd91731a9534723003eddddeeff7b121c`, "Form Actions" with `model%3D360935e9534723003eddddeeff7b127d^form_position=action_bar`. The one module without a filter, "Action Assignments" (`f329aecc536b2300099addeeff7b1231`), is inactive. [PDI]
- settled: partly (the rows fit `model` exactly: mandatory, always hidden, and filled by every module filter; the form was not opened)

### U-0428
- Statement in the monograph: `ch10-actions.md`, 10.19 Open points: "Which `sowformmodalv2` route row the "SRP Record" page uses."
- What the read showed: see U-0413. Candidates by data: row `28eef3cbb7573110a7ba0f68ee11a937` (element `modalContainerViewport`, fields `table,sysId,title`, `view` as an optional parameter, parent sys_id `fc319b36537030102d05ddeeff7b12bd` with no macroponent row) and the two rows under "Workspace App Shell" with no element id. The same missing parent sys_id is on 5 SOW route rows: 3 with `modalContainerViewport` ("SOW Form Modal V2", "Interceptor", "Knowledge Article Template Selector Modal") and 2 with `contextual_sidebar`. One more row with that parent and `modalContainerViewport` has no app config ("Taxonomy Topic Selection Modal"). The screen "SRP Record" is `sys_ux_screen` `ddd9404843fa2110f20fff53e9b8f2bf`, screen type "Record", parent "Workspace App Shell". [PDI]
- settled: partly (needs a runtime click; the rows alone do not link "SRP Record" to one route row)

### U-0434
- Statement in the monograph: `ch11-next-experience.md`, 11.6 The `classic` route: "No record says how `sn-legacy-screen` loads the classic URL. An inline frame is the likely way."
- What the read showed: `sys_ux_macroponent` `9928b8e08a055e1e590e0bca7c5456b0` "sn-legacy-screen": `category=component`, empty `composition`, `root_component=83c10c8e346453e03c48cd98335edaa5`, `root_component_config={"src":"@context/src","userSettings":"@context/userSettings"}`, props `src` and `userSettings` as in the chapter. `sys_ux_lib_component` `83c10c8e...`: `tag=sn-legacy-screen`, `source_script_name=polaris-app-shell`, `required_sys_props=glide.next_experience.mock_page_load_timeout`, a long `inner_components` list. `sys_ux_lib_source_script` with a name like `legacy-screen`: 0 rows. The page "Classic" is `1239fbd6070c20105fca5d1aead300ff` with the one element `legacy_screen_1`. [PDI]
- settled: no (the loading code is in the compiled bundle `polaris-app-shell`, not in a row; it needs the DOM)

### U-0438
- Statement in the monograph: `ch11-next-experience.md`, 11.9.3 `sys_polaris_configurable_menu_item`: "The dictionary marks `module_id`, `application_id` and `category` as mandatory. Yet all 10 rows leave `application_id` and `category` empty. So the form must make them mandatory by `type`."
- What the read showed: `sys_dictionary.mandatory=true`: `module_id`, `application_id`, `category`, `menu_id`, `order`. Three `sys_ui_policy` rows, all active, `on_load=true`, `reverse_if_false=true`: `cf8548c45b610110fb2a210bb881c730` "Hide module for non module type" (`type!=module`), `cd2584c45b610110fb2a210bb881c7db` "Hide application for non application type" (`type!=application`), `f4df47b8ff020310c608ffffffffffd6` "Hide category for non category types" (`type!=category`). Each has one `sys_ui_policy_action` on its field with `mandatory=false`, `visible=false`. With the reverse, the field is mandatory and visible only for its own type. No data policy on the table. Rows: 10, all `type=module`, menu "Admin", `module_id` filled, the other two empty. [PDI]
- settled: yes

### U-0440
- Statement in the monograph: `ch11-next-experience.md`, 11.9.4 The All menu: "Our notes hold no record data for these modules." (modules made with "Next Experience All Menu Editing")
- What the read showed: `sys_scope` `cc5d10a4143cc193ed5078d67aadb12f`: `sn_ne_menu_editor`, "Next Experience All Menu Editing", 30.0.1, class `sys_store_app`. The scope owns 250 `sys_metadata` rows and no table (`sys_db_object` 0 rows): 29 `sys_ux_macroponent`, 27 `sys_ux_event`, 19 `sys_ux_lib_component`, 13 `sys_ux_page_property`, 8 `sys_ux_app_route`, 3 `sys_ux_page_registry` (paths `all-menu-editor`, `all-menu-editor-sns`, `platform`; two under the parent app "Unified Navigation app shell"), 3 `sys_ux_interoperable_route`, 3 `sys_ux_dependent_route`, 2 `sys_ui_interaction`, 1 `sys_ux_action_config`, and more. `sys_dictionary` on `sys_app_module` has four experience fields: `route` (reference `sys_ux_app_route`), `screen` (reference `sys_ux_screen`), `ux_list` (reference `sys_ux_list`), `karuna_route` (string). `sys_app_module` with `routeISNOTEMPTY^ORscreenISNOTEMPTY^ORux_listISNOTEMPTY^ORkaruna_routeISNOTEMPTY`: 1 row, "UI interactions" (`9454bbbe4fb13210c2c01cf0b1ce0b7d`, scope `sn_interaction_bui`, menu "Now Experience Framework", `link_type=SEPARATOR`, `screen=b6254dcaff85b2502fdcffffffffff90` "List"). `sys_choice` for `sys_app_module.link_type` has 17 values, all classic; no module row has another value. [PDI]
- settled: partly (the fields that such a module can use are found, with one example row; no module made by the editor exists on the instance, and this case may not create one)

### U-0441
- Statement in the monograph: `ch11-next-experience.md`, 11.9.4: "The package of that property is Connect. The four values are not `sys_polaris_menu_config` rows. They are probably `sys_app_application` sys_ids."
- What the read showed: `sys_properties` `fe8f074ce58a1110f877f82ff66c51f9` `glide.polaris.disabled.menus`, type string, no description, package "Connect". `sys_metadata` for the four values: `3bb69c02d73321002ae9602b6e6103b2` = `sys_app_application` "Connect" (roles `snc_internal`, active, package Connect); `5cb5869d876013002ae97e2526cb0b7f` = `sys_app_application` "Live Feed" (roles `snc_internal`, device type `browser`, package Connect); `614fb7a20a0006b962ac04ee694addcb` = `sys_app_application` "Live Feed" (device type `mobile`, package "Live Feed"); `e6c0a6619f311200d5f9b3e2957fcfcb` = `sys_app_module` "Connect Chat" (menu "Self-Service", `link_type=DIRECT`, `query=/$c.do`). `sys_polaris_menu_config` has 5 rows (All, Favorites, History, Workspaces, Admin); none of the four ids. [PDI]
- settled: yes (three application menus and one module)

### U-0443
- Statement in the monograph: `ch11-next-experience.md`, 11.9.7 Instance tools: "The property is not on the instance ... No written source confirms the exact property name."
- What the read showed: `sys_properties` with `nameLIKEinstance_tools`: 0 rows. Also 0 rows for `nameLIKEinstance.tools^ORnameLIKEtools_disabled^ORnameLIKEinstance_tool^ORnameLIKEinstancetools`. The 4 rows that start with `glide.ui.next_experience.` are `disable_batch_api_list`, `navigate_without_reload_supported`, `seismic_developer_tool_chrome_webstore_url` and `seismic_developer_tool_user_pref_enabled`; none is about instance tools. `sys_user_preference` of `admin` (38 rows): none with `instance` or `tools` in the name. [PDI]
- settled: no (no row can confirm a name that the instance does not hold)

### U-0445
- Statement in the monograph: `ch11-next-experience.md`, 11.10.1 Properties found on the instance: "`glide.product.image.light` ... not read ... No description read. The file name suggests the header logo."
- What the read showed: `sys_properties` `glide.product.image.light` = `now-next-experience-logo.svg`, type `uploaded_image`, description "Banner image for UI16", package "UI16". A sister row, `glide.product.image` = `now-next-experience-logo.svg`, type `uploaded_image`, description "Banner image", package "System (apps/system2)". [PDI] See U-0472 for the reader.
- settled: yes

### U-0446
- Statement in the monograph: `ch11-next-experience.md`, 11.10.3 Properties named only in videos: "`glide.ui.next_experience.instance_tools_disabled` | Value `false` shows the instance tools bar. The name is not certain. | no row"
- What the read showed: the same reads as U-0443: 0 rows for every LIKE pattern. [PDI]
- settled: no ("no row" is confirmed; the name is not)

### U-0447
- Statement in the monograph: `ch11-next-experience.md`, 11.10.3: "The videos describe three more properties, but we could not read their names. One turns on the dark theme on classic lists and forms. ... One turns on guided tours under Next Experience. ... One turns Next Experience off after an upgrade."
- What the read showed: `sys_properties` candidates. Dark theme: only `glide.ui.polaris.dark_themes_enabled` = `true` ("Show dark theme variants in the Unified Navigation theme preferences."); no other property has "dark theme" in its description except `glide.service_portal.dark_theme.allow_list`. Guided tours: `com.snc.guided_tours.standard_ui.enable` = `true` ("Enables Guided Tours Feature For Standard UI"), `com.snc.guided_tours.custom_ui.enable` = `true` ("... For Custom UI pages"), `com.snc.guided_tours.ai_experience.enable` = `true`, `com.snc.guided_tours.sp.enable` = `true`; none names Next Experience. Next Experience on or off: `glide.ui.polaris.experience` = `true`, boolean, "Enables Unified Navigation experience on platform"; plus the system user preference `glide.ui.polaris.use` = `true`. Queries: `nameLIKEdark`, `nameLIKEguided`, `nameLIKEtours`, `descriptionLIKEguided tour`, `descriptionLIKEdark theme`, `descriptionLIKENext Experience`, `nameLIKEglide.ui.polaris` (files `reads/ch11_props1.json`, `reads/u0447_props.json`). [PDI]
- settled: no (the rows give candidates only; the videos would have to be heard again)

### U-0448
- Statement in the monograph: `ch11-next-experience.md`, 11.11 User preferences: "Before the tests the instance had no row with either name. ... The cause was that no user had picked a theme."
- What the read showed: already settled by UIBT-60 and UIBT-61 (cited in the chapter and in `notes/instance/uibt-results-H-shell-themes.md`). Today: `sys_user_preference` with `nameLIKEtheme^ORnameLIKEpolaris^ORname=use.concourse`: 5 rows, all `system=true` with an empty user: `glide.css.theme` (empty), `glide.css.theme.ui16` = `system`, `glide.ui.polaris.landing_page_header_collapsed` = `false`, `glide.ui.polaris.use` = `true`, `use.concourse` = `true`. User `admin` has 38 preference rows, none with `theme` or `polaris` in the name (the tests deleted theirs); the shell-related ones are `workspace.showAgentAssist`, `workspace.showRibbon`, `workspace.wrapListText`, `overview_help.visited.navui`. [PDI]
- settled: yes

### U-0465
- Statement in the monograph: `ch11-next-experience.md`, 11.13.16 The colour model and generators: "`--now-unified-nav_menu--background-image-alpha` = `0` hides the wave image in the menu. ... The spelling comes from captions."
- What the read showed: `sys_ux_style` with `styleLIKEbackground-image-alpha`: 7 rows, each with exactly the key `--now-unified-nav_menu--background-image-alpha`. Value `0`: "Shape and Form" core in `global` (`e7b1fdd6a9d5474ab8e1375605b2909a`), "Shape and Form" core in `sn_themes` (`fad8f120a344121029a4d1aed31e6141`), "Dark" variant in `sn_tls_admin_theme` (`b628a1d278730210f8771243c40be6be`), the deprecated "Dark" variant in `sn_ui_builder` (`1a33c9c29f110210ac000b07e90a1ccc`). Value `1`: "Shape and Form" core in `sn_tls_admin_theme` (`5b65886d479d2910d0a3d4fe536d4328`), `sn_theme_builder` (`8b983fb45f2311101e21a0166173138e`) and `sn_themes` (`fc48238107b03010e03948f78ad30079`). [PDI]
- settled: yes for the spelling (that `0` hides the picture was not looked at in a browser; the dark variants do use `0`)

### U-0472
- Statement in the monograph: `ch11-next-experience.md`, 11.15 Branding: "Three system properties on the instance look related ... We did not confirm which property feeds which data resource."
- What the read showed: the shell root "Unified Navigation App Shell" (`f51912f4c700201072b211d4d8c26010`) has two entries in `data`. (1) `polaris_app_shell_header_company_logo` = `sys_ux_data_broker_rest` `a4367e327782a1108c7921e9ff5a9934` "Get Header logo", `api_url=/api/now/get_core_ui_logo_source/getCoreLogoSrc`, description "Get logo from user's company record". Its `sys_ws_operation` `9f091bc677d801105d57a2059f5a9997` calls `new MyCompany().getBannerSrc()` and returns `{"imgSrc": src}`; it returns null for the old logo `1d9db08653522300dda1ddeeff7b1215.iix`. Script include `MyCompany` (`f75e26d10a0a0bb9004e4e1c45d1f871`): with the user preference `use.concourse` not `false` it reads `core_company.banner_image_light` of the user's company (then parents, then the primary company) and falls back to the property `glide.product.image.light`; with `use.concourse` = `false` it reads `banner_image` and falls back to `glide.product.image`. The system preference `use.concourse` is `true`. (2) `polaris_app_shell_header_logo_target` = `sys_ux_data_broker_graphql` `b67e4b90c7003010099a308dc7c26094` "Polaris_Header_Logo_query", query `GlideHeaderLogo_Query { getLogoURL { external target url type } }`. Its resolver is not a row. No script include contains `glide.banner.image.url` (`sys_script_include.scriptLIKE...`: 0 rows). Property descriptions: `glide.banner.image.url` "URL used when clicking the banner image" (empty), `glide.banner.image.url_target` "Target frame used when clicking the banner image ..." = `gsft_main`, `glide.banner.image.title` "Banner mouse-over text." [PDI]
- settled: partly (logo picture: company record first, then `glide.product.image.light`, proven by the script; logo click target: the GraphQL field names `url` and `target` fit the two banner properties, but no row proves it)

## Monograph statements proven wrong

- `ch11-next-experience.md`, 11.9.4: "They are probably `sys_app_application` sys_ids." Three are; the fourth (`e6c0a6619f311200d5f9b3e2957fcfcb`) is the `sys_app_module` "Connect Chat". (U-0441)
- `ch11-next-experience.md`, 11.10.1, row `glide.product.image.light`: "not read / No description read. The file name suggests the header logo." The row has the description "Banner image for UI16" and the package "UI16"; the header logo reads it only as the fallback after the company record. (U-0445, U-0472)
- `ch10-actions.md`, 10.7: "So the form can enforce the rule only for the component type." True for `action_component`. Not shown for `action_component_tag`: the UI policy action on the tag has `mandatory=ignore`. (U-0399)
- `ch10-actions.md`, 10.4.2: "228 rows leave `client_action` empty." Today 230 of 706 rows. (U-0389; small count drift)
- `ch09-workspaces.md`, 9.4.10, element tree: not wrong but incomplete. It lacks the nodes `wsConditionalChatShellResize` (under `wsResizablePanes`) and `wsConditionalChatShellNonResize` (under `rightContainer`). (U-0364)
- `ch09-workspaces.md`, 9.4.10, state table: "Not shown in the notes" can be replaced for 7 of the 8 values (U-0364, U-0365); only `route` stays unknown.

## Monograph statements confirmed

- `ch09-workspaces.md`, 9.4.7 and 9.4.10: `chrome_notification_uiRoute` exists once, on Service Operations Workspace; `wsLayout` reads the key `chrome_notificationsEnabled`, and no page property has that name. (U-0361, U-0363)
- `ch09-workspaces.md`, 9.4.10: `handled_events` = `6959ff3b43341210db435014cfb8f288`; the internal mapping runs client script `2875ffb743341210db435014cfb8f2dd`; the pane values belong to `wsResizablePanes` and to the chat. (U-0364, U-0365)
- `ch09-workspaces.md`, 9.10.8: `pa_dashboards` extends `analytics_dashboard`; `pa_tabs` extends `sys_metadata`. (U-0379)
- `ch09-workspaces.md`, 9.13.3: the two close matches exist: `glide.next_experience.user_selected_landing_page_enabled` and `glide.ux.user_criteria_enabled`. (U-0381)
- `ch10-actions.md`, 10.4.2: "the form can make each field mandatory only for the matching type" (UI policies `d7b80e1c...` and `2b022704...`). (U-0389)
- `ch10-actions.md`, 10.9.2: "Component properties probably bind them" (22 of the 29 action configurations without a page property). (U-0402)
- `ch10-actions.md`, 10.12.3: 12 `sowformmodalv2` rows, 11 in Service Operations Workspace; three parents use `modal_viewport`; one row has `modalContainerViewport`; no row names "SRP Record" as parent; the optional parameter list. (U-0413)
- `ch10-actions.md`, 10.12.6: the payload `route=record`, `fields.sysId=-1` and the navigation target. (U-0414, by data)
- `ch10-actions.md`, 10.14: the hidden required field is `model`, by data. (U-0418)
- `ch11-next-experience.md`, 11.9.3: "the form must make them mandatory by `type`"; 10 rows, all `type=module`. (U-0438)
- `ch11-next-experience.md`, 11.9.4: the package of `glide.polaris.disabled.menus` is Connect; the values are not `sys_polaris_menu_config` rows. (U-0441)
- `ch11-next-experience.md`, 11.9.7 and 11.10.3: no row `glide.ui.next_experience.instance_tools_disabled`. (U-0443, U-0446)
- `ch11-next-experience.md`, 11.11: no theme preference row for a user who picked none. (U-0448)
- `ch11-next-experience.md`, 11.13.16: the spelling `--now-unified-nav_menu--background-image-alpha`. (U-0465)
- `ch11-next-experience.md`, 11.15: the two data resource names and the three property values. (U-0472)

## Records changed

None. This case wrote nothing to the instance and did not edit `monograph/`.
