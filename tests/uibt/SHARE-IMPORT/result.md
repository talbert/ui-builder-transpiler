# SHARE-IMPORT: four ServiceNow Share update sets committed on dev435256

**Status: PASS (4 of 4 files committed; 3 work fully, 1 is stored but has no effect).** Batch "P-share". dev435256, UI Builder 30.1.12, family release Brazil. 2026-11-28, about 16:40 to 17:10 Denver time. The commits ran from 16:50 to 16:52 Denver time.

The owner allowed preview and commit of Share files on this instance on 2026-11-28 (BRIEF.md, last section). Each file was read as text first (`python3 -I`, scripts outside `sources/`). Nothing from a file was executed on the computer.

## Summary

| # | Kind | Share project (file under `sources/share/files/`) | Retrieved set (`sys_remote_update_set`) | Local set (`sys_update_set`) | Preview | Commit | Works on this release |
|---|---|---|---|---|---|---|---|
| 1 | Custom component, made by the CLI in 2025 | Next Experience - Drawer Component (`3451236-next-experience-drawer-component/sys_remote_update_set_e43ea3a086fe4062b3b72101ed6d2589.xml`) | `e43ea3a086fe4062b3b72101ed6d2589` | `047ca51283bc1710d6401665eeaad337` | 3 errors, all skipped | 17 of 20 rows | Yes. Renders, opens, closes, shows 3 slots in UI Builder |
| 2 | Page with data resources and a client script, exported 2023 | Configure Kanban UI component with dynamic cards and lanes (`4047086-…/sys_remote_update_set_2305cb5f97f43110059cbfb3f153afee.xml`) | `2305cb5f97f43110059cbfb3f153afee` | `98ec219283bc1710d6401665eeaad3a9` | 0 problems | 21 inserts, 1 delete of a row that is not here | Renders and opens in UI Builder. The card-moved handler is not shown in the editor; drag not tested |
| 3 | Custom component, old build model, exported 2023 | Clickable Wrapper Component for UI Builder (`5976514-…/clickable-wrapper-component_v1.0.0.xml`) | `b3e37a9897c3751055cbb8d0f053afcc` | `9ddc6d5283bc1710d6401665eeaad3c6` | 0 problems | 10 rows | Yes. Click event runs a client script |
| 4 | Theme, exported 2022 | Servicenow Next Experience themes (`9845223-…/sys_remote_update_set_f3ac717107ae9110443df1e08c1ed090 (1).xml`) | `f3ac717107ae9110443df1e08c1ed090` | `3eec259283bc1710d6401665eeaad359` | 0 problems | 23 inserts, 1 delete of a row that is not here | Stored only. Nothing links the theme to the shell, so nothing changes |

Files looked at and not chosen:

| File | Why not |
|---|---|
| UI Builder REST API Integration (`8972467-…`) | Holds `sys_rest_message`, `sys_rest_message_fn` and `sys_rest_message_fn_headers`: an outbound REST configuration. Forbidden by the batch rules. |
| Next Experience UI (Polaris) Theme Pack (`4142867-…`) | Holds two `sys_properties` rows that change instance-wide behaviour: `glide.ui.polaris.theme.custom` and `glide.ui.polaris.dark_themes_enabled`. |
| Next Experience / Polaris - Red Dark Mode (`5121264-…`) | Two rows only, but its `m2m_theme_style` row adds a style to the stock theme "Polaris" (`31bf91ae07203010e03948f78ad30095`). File 4 makes its own theme and touches no stock theme. |
| Switch to Service Operation Workspace from Incident (`3044252-…`) | One `sys_ui_action` on the task table `incident`, in the scope of a store application (`sn_sow_inc`). |
| Esignature Approvals for Workspaces (`2421893-…`) | A client-callable script include with access `public`, a UI page with the stock name `form_login_validate_dialog`, and an ACL. Not small and not UI Builder centred. |
| Domain hierarchy view in Workspace (`1577509-…`) | No server script, but its route needs Service Operations Workspace, and it is from 2026, so it teaches less about upgrades than the 2023 Kanban file. |

## How each file was imported

As in `../UIBT-23-XML/result.md`: `/upload.do?sysparm_referring_url=sys_remote_update_set_list.do&sysparm_target=sys_remote_update_set`, attach the file, **Upload**; open the retrieved set; **Preview Update Set**; **Commit Update Set**. No file was changed before the upload.

Two facts about the form that the older result did not have:

- The retrieved set keeps the `sys_id` of the file (`sys_remote_update_set` element), and its "Loaded" date is the date in the file (2025-11-04, 2023-12-07, 2023-08-27, 2022-10-15), not the day of the upload.
- The button "Commit Update Set" has no fixed element id on this release. Its id is the `sys_id` of the UI action (`c38b2cab0a0a0b5000470398d9e60c36`). The preview button has the id `preview_update_set`. After a preview it is replaced by "Run Preview Again".

Stored rows for each file: `<key>-rows-after-commit.json` in this folder (`drawer`, `clickable`, `kanban`, `themes`). Each file also has the local `sys_update_xml` rows under the key `_local_sys_update_xml`. The comparison of stored rows against the payloads was done by script (parsed JSON, not text).

---

## File 1: UIB Drawer (custom component, CLI build)

### Pre-check (read as text)
- Envelope: `sys_remote_update_set.name` "uib-drawer_2025-11-04 23:50:55", `sys_created_by` "CLI", description "Automatically created by the CLI". No `remote_sys_id`. The `sys_update_xml` rows have no `action`.
- Creates the scoped application `sys_app` "uib-drawer", scope `x_363288_uib_drawr`, version 1.0.0 (`8189b82dc39472102d6db90ed4013137`).
- 20 rows: `sys_ux_lib_component_attr` 7, `sys_ux_lib_component_slot` 3, `sys_ux_lib_asset` 2, `sys_ux_event` 2, and 1 each of `sys_app`, `sys_ux_lib_component`, `sys_ux_macroponent`, `sys_uib_toolbox_component`, `sys_ux_lib_component_m2m_asset`, `db_image` (with one `sys_attachment` and one `sys_attachment_doc` in the same `record_update`: an SVG icon of 398 bytes).
- Server-side script: **none**. No business rule, script include, scheduled job, REST message, ACL, property, UI action or fix script. The only code is browser code in `sys_ux_lib_asset.content` (an ES module of about 7 KB, and its source map).
- Build marks: `content_meta` says `tectonicVersion` 27.4.1; `sys_ux_lib_asset.engine` = 21. The XML names no release.

### Preview
- State `previewed`. 3 problems, all type `error`, all with the text "Could not find a table sys_ux_lib_component_slot this update requires". They are the three Component Slot rows (`header`, `content`, `footer`). In `sys_update_preview_xml` these rows have `proposed_action` `skip`, `disposition` `table_not_found`; the other 17 have `commit` / `insert`.
- The table `sys_ux_lib_component_slot` does not exist on this instance (Table API: "Invalid table"). The tables with this name prefix here are `sys_ux_lib_component`, `…_attr`, `…_prop`, `…_action`, `…_endpoint` and `…_m2m_asset`.
- **How to resolve.** For this kind of error the list "Update Set Preview Problems" offers one action only: the link **Skip remote update** in the column "Available Actions". "Accept remote update" is not offered. I clicked the link on each of the 3 rows. Each row then has `status` `skipped`. The form of the retrieved set then shows "Commit Update Set" and "Collisions 3".
- While a problem is open, the form has no commit button at all.

### Commit
- "Update set committed - Succeeded in 2 Seconds". State `committed`; Inserted 17, Updated 0, Deleted 0, Collisions 3, Total 20.
- Local update set `047ca51283bc1710d6401665eeaad337`, state `complete`, application `8189b82dc39472102d6db90ed4013137`, 17 `sys_update_xml` rows (created by `admin`; `action` is empty on all 17, as in the file).
- Created: the application `sys_app` `8189b82dc39472102d6db90ed4013137` (class `sys_app`, so a custom application, not a store application) and 18 more records.

| Table | Rows | sys_id |
|---|---|---|
| `sys_app` | 1 | `8189b82dc39472102d6db90ed4013137` |
| `sys_ux_lib_component` | 1 | `c63cfe44572f659374a0d69b3dc44499` (tag `x-363288-uib-drawer`) |
| `sys_ux_macroponent` | 1 | `2a9c8d4b9389534fb650fbd30beea33d` ("Drawer", category `primitives`) |
| `sys_uib_toolbox_component` | 1 | `9011ec452c8bab2a25b06ba5a0c05284` |
| `sys_ux_lib_asset` | 2 | `3cee89130df738d2f21ee2b7e133d83d`, `ade92b2540846d35272459855ebdccf1` |
| `sys_ux_lib_component_m2m_asset` | 1 | `918a1bedf2b2bbad4f7ee470654b947e` |
| `sys_ux_lib_component_attr` | 7 | `1c4a022eb3aa4190f5bc2c467bc964a9`, `2105f691e5cdd95a60045bed5d132729`, `7ed7c6c5408dfa8bd0c6ce9a3f035cee`, `81cef8cc66c5fa826e432cb592ebdafd`, `a9341d9ec57d2b74f9803268bb4eeec7`, `b2ff85bcccc3a13ee11f511971acd9d0`, `bacde9cffb102e093990cb3294a4e30c` |
| `sys_ux_event` | 2 | `2497ce12db5727d358e3839af04bc143` (DRAWER_CLOSED), `6d7b66431e984a31bf85e6ac4fea5ca1` (DRAWER_OPENED) |
| `db_image` | 1 | `13bbe87adc08158dd061306e01e26584` |
| `sys_attachment` | 1 | `d18b7ba9ed53ee6af4a1857f8922aec7` |
| `sys_attachment_doc` | 1 | `3e3e15190f804f827731a4feaabcf798` |
| not created | 3 | `sys_ux_lib_component_slot` `7e8cf80b7afdf05bdf9a4ae3003b94d4`, `c5ee14aab33d65f65c22a739c89061c4`, `721ef53b8ea3471533a3cdda5680d374` |

What the commit changed against the payloads:
- The payloads have no `sys_created_on` and no `sys_updated_on`. The commit wrote the commit time (2026-11-28 23:50:39 UTC, which is 16:50:39 Denver time) in both.
- `sys_created_by` and `sys_updated_by` are `tectonic` on the component rows and `CLI` on the `sys_app` row, as the payloads say.
- `sys_name` is empty or absent in several payloads (`sys_ux_event`, `sys_ux_lib_asset`). The stored rows have a `sys_name` ("Drawer closed", "uib-drawer/index").
- `sys_ux_lib_component_attr.order` is the text `NaN` in all 7 payloads. The stored value is empty. No preview problem named it.
- `sys_app.license_model` is `none` on the stored row and is not in the payload.

### Does it work
A test page was made for files 1 and 3 with the Table API, with the "UIBM" prefix: experience "UIBM TSHARE", path `uibm-tshare` (rows in `uibm-tshare-rows.txt`; sys_ids at the end of this file). It has a Heading bound to a state `clickCount`, a Clickable Wrapper with one Heading in the slot `content`, and a Drawer with one Heading in each of the slots `header`, `content` and `footer`. The Drawer node has `isOpen` true, `position` right, `width` 320px.

- **Runtime `/now/uibm-tshare/home`.** The custom element `x-363288-uib-drawer` is defined. The grey backdrop and the white panel of 320 pixels show on the right, with the three slot texts. A click on the backdrop closes the drawer (`closeOnBackdropClick`). No console error that names the component. The drawer covers the right end of the Unified Navigation header: it is laid over the whole window, not over the page body.
- **UI Builder.** The page opens with no repair prompt and no issues badge. The component picker ("Add content") finds "Drawer" with its own tile icon (filter group "Others"). The content tree shows "Drawer 1" with the three slots `header`, `content`, `footer` and the heading in each one.
- **The skipped slot rows are not missed.** UI Builder 30.1.12 shows the slots although the three `sys_ux_lib_component_slot` rows were not committed. The slot names also stand in `sys_ux_macroponent.root_component_definition` = `{"availableSlots":["header","content","footer"]}`, and that row was committed.
- **First try failed, by my own page shape.** I first wrote the child headings with `overrides.composition` and an `overrides.layout` on the Drawer node and on the Clickable Wrapper node. Then every slot was empty at runtime. The DOM showed why: the runtime put all children into one `sn-layout` element, and that element was the only child of the component, with no `slot` attribute. The headings kept their `slot` attribute inside `sn-layout`, where the component cannot see them. After a PATCH that removed `overrides.layout` from both nodes, the headings were direct children and every slot filled.

### Row shape against what the builder and our tests write
- The macroponent id follows rule 72 of section 4.17: `md5("tectonic-mvp:x-363288-uib-drawer:macroponent")` = `2a9c8d4b9389534fb650fbd30beea33d`.
- The component macroponent has `category` `primitives`, `composition` `[]`, `layout` `{}`, `root_component` set, `root_component_config` with one `@context/<prop>` string for each property, and `associated_types` with two ids. This is the code-component form of rule 5 (a macroponent with a root component).
- Wrapper: no `action`, no `payload_hash`, no `update_guid`, no `sys_recorded_at` on the `sys_update_xml` rows; the `db_image` row has an empty `type`. The platform filled what it needs (UIBT-105, file s).

### Upgrade angle
- This file is **newer than the instance**: the CLI build of November 2025 writes a table (`sys_ux_lib_component_slot`) that this instance does not have. The preview stops it with a hard error for each row, and the only way on is "Skip remote update". A component built with a current CLI cannot be installed on this instance as a clean update set.
- Nothing visible broke after the skip, because the slot list is stored twice. On a release that has the slot table, the three rows would be missing if someone moved the committed local set on.
- `order` = `NaN` is a defect of the build tool. It is silently stored as empty.

---

## File 2: Kanban Board Project (page with two data resources and a client script)

### Pre-check (read as text)
- Envelope: "Kanban Board component", application Global, created 2023-08-27 by `admin`. No application is created. All 22 rows are in Global.
- 22 rows: `sys_security_acl_role` 6 (5 INSERT_OR_UPDATE, 1 DELETE), `sys_security_acl` 3, `sys_ux_page_property` 2, `sys_ux_data_broker_transform` 2, and 1 each of `sys_ux_app_config`, `sys_ux_page_registry`, `sys_ux_registry_m2m_category`, `sys_ux_screen_type`, `sys_ux_app_route`, `sys_ux_screen`, `sys_ux_macroponent`, `sys_ux_client_script`, `sys_uib_screen_test_values`.
- Server-side script: **yes, two transform data brokers.** No business rule, script include, scheduled job, REST message, property, UI action or fix script.
  - "Cards" (`3f20b25797b43110059cbfb3f153afef`, 5587 characters): reads `sys_choice` (incident state) and every `incident` row. Read only.
  - "Lanes" (`b43faa5797b43110059cbfb3f153af73`, 2770 characters): reads `sys_choice` and counts incidents for each state. **It also writes**: when its inputs `id` and `choice` are filled, it loads that incident, sets `incident.state` to the choice (and `close_code` / `close_notes` for state 6) and calls `update()`. The row says `mutates_server_data` = `false`, which is wrong.
  - The inputs are bound to page state that the client script fills when a card is moved. So the write happens only when a person drags a card on this page. It is not a business rule, and nothing runs it on its own.
- ACLs: `now.kanban-board-project.*` (type `ux_route`, read; roles `canvas_user` and `itil`; the DELETE row removes the role `admin` from this ACL) and one execute ACL of type `ux_data_broker` for each transform (roles `canvas_user`; `itil` on one). All three ACLs belong to this set. No ACL on a platform table.
- Decision: allowed by the batch rules (no scheduled job, fix script, outbound call, property or business rule). The write path was not exercised: I dragged no card.
- The XML names no release.

### Preview
0 problems. 21 rows `commit` / `insert`, 1 row `commit` / `delete` (`sys_security_acl_role_c61d7ed397f43110059cbfb3f153af14`; no such row exists here, so the delete does nothing). The preview did not look into the `composition` JSON: it does not check that the Kanban Board component (`4e24b0556fdcf0a629b41408a5b98d86`) or the app shell exists.

### Commit
"Succeeded in 2 Seconds". Inserted 21, Deleted 1, Collisions 0. Local set `98ec219283bc1710d6401665eeaad3a9`, 22 `sys_update_xml` rows (21 INSERT_OR_UPDATE, 1 DELETE with type "Access Roles"). All 21 records exist with the payload values. The three ACLs and five role rows went in with no elevated role.

| Table | Rows | sys_id |
|---|---|---|
| `sys_ux_page_registry` | 1 | `229caa1397b43110059cbfb3f153afaf` (path `kanban-board-project`) |
| `sys_ux_app_config` | 1 | `ae9caa1397b43110059cbfb3f153afac` |
| `sys_ux_page_property` | 2 | `2facaa1397b43110059cbfb3f153affb` (chrome_footer), `97acaa1397b43110059cbfb3f153aff9` (chrome_header) |
| `sys_ux_registry_m2m_category` | 1 | `a08a7e5397f43110059cbfb3f153af6c` |
| `sys_ux_screen_type` | 1 | `d7fc6e1397b43110059cbfb3f153afb9` |
| `sys_ux_app_route` | 1 | `93fcaa5397b43110059cbfb3f153af76` |
| `sys_ux_screen` | 1 | `dffcaa5397b43110059cbfb3f153af6b` |
| `sys_ux_macroponent` | 1 | `1ffcaa5397b43110059cbfb3f153af69` ("Landing page") |
| `sys_ux_client_script` | 1 | `21b2b61b97b43110059cbfb3f153af34` |
| `sys_uib_screen_test_values` | 1 | `d7fcaa5397b43110059cbfb3f153af6e` |
| `sys_ux_data_broker_transform` | 2 | `3f20b25797b43110059cbfb3f153afef` (Cards), `b43faa5797b43110059cbfb3f153af73` (Lanes) |
| `sys_security_acl` | 3 | `e69caa1397b43110059cbfb3f153afb1` (route), `6a50b69797b43110059cbfb3f153afd0`, `adafe29797b43110059cbfb3f153af3e` (brokers) |
| `sys_security_acl_role` | 5 | `0f3dfe1797f43110059cbfb3f153af9c`, `17cfa29797b43110059cbfb3f153af9e`, `629caa1397b43110059cbfb3f153afb4`, `7f5dbe1797f43110059cbfb3f153afda`, `ee50b69797b43110059cbfb3f153afd0` |

One stored value is not in the payload: `sys_security_acl.decision_type` = `allow` on all three ACLs.

### Does it work
- **Runtime `/now/kanban-board-project/home`.** Works. Title "Kanban landing page | Kanban Board Project | ServiceNow". Five lanes from the incident states (New 102, In Progress 26, On Hold 7, Resolved 0, Closed 27) with incident cards. The page sits in the Unified Navigation frame. The console has only the warnings that every page of this instance has (module loader warnings from `/uxasset/externals/…`).
- **UI Builder.** Opens with no repair prompt. Tree: Body > "Kanban Board 1". Data resources "Cards 1" and "Lanes 1". Client state parameters and the client script "Update Card details when it moved" show.
  - **Issues badge: 1 warning** on "Lanes 1", group "Performance": "This data broker is not eligible for early evaluation with its current configuration. Review the data binding configuration to ensure performance and functionality." The entry has `readEvaluationMode` `EAGER` and two inputs with `STATE_BINDING`.
  - **The toolbar has no breakpoint picker** ("Default (Primary)"); it shows the width "1366px" only. The page has layout `version` `3.0.0`. The test page "UIBM TSHARE" with `3.1.0` shows the picker. No "Update layout" button.
  - **The Events tab of "Kanban Board 1" is empty** ("Make this component interactive"), although the node has one event mapping to the client script. See "Upgrade angle".
- **Not tested: moving a card.** It would change an incident through the "Lanes" script, and incidents are not test records of this batch. So it is not known whether the card-moved handler still runs on this release.

### Row shape against the tested rules (ch04 section 4.17, ch18 section 18.6)
Compared with the proven page "UIBM T23X" (set C, built by our generator from a page that UI Builder 30.1.12 saved).

| Row / field | Share export of 2023-08 | What the builder and our tests write today | Effect seen |
|---|---|---|---|
| `sys_ux_macroponent.layout.version` | `3.0.0` | `3.1.0` (rules 56, 77) | Renders. Editor has no breakpoint picker |
| `layout.default` keys | `children`, `isInline`, `items`, `root`, `rules`, `styles`, `templateId`, `type`; no `queries` | no `isInline`; `queries` with `custom_ff_1` on a responsive page | none |
| `form_factors`, `keyboard_shortcuts`, `style_config` | columns not in the payload; stored empty | `{"custom_ff_1":…}`, `{}`, `{}` (rules 8, 63, 64, 68) | none. Rule 8 holds |
| `root_component_config` | `{ }` | empty | none. Rule 5 holds |
| Old columns in the payload | `component_dependencies`, `macroponent_dependencies`, `da_relay_models`, `interactions`, `interfaces`, `output_prop_mapping`, `ext_controller_dep`, `extension_point` (all empty) | not written by our generator | none |
| Composition node keys | 13 keys: `definition`, `elementId`, `elementLabel`, `eventMappings`, `extensionPoints`, `isHero`, `isHidden`, `isNonDestructive`, `items`, `overrides` (`null`), `propertyValues`, `slot`, `styles` (`null`) | the 9 keys of rule 70; `preset` on a selected node | none. The "13 keys of the older exports" of rule 70 is confirmed |
| Event mapping | 8 mapping keys, 8 target keys, `null` in the unused ones; `sourceEventSysId` `null`, `sourceEventDefinition.id` `null`; target `clientScript` has `sysId` only, no `payload` | same 8 + 8 (rule 52); our pages also write `clientScript.payload` | Runtime not tested. Editor does not show the mapping |
| `sourceEventApiName` | `now-visual-board.NOW_VISUAL_BOARD#CARD_MOVED` | (component event names are data of the component) | see "Upgrade angle" |
| `data[]` entry keys | `cachePolicy` (`null`), `definition`, `dependencies` (`{ }`), `elementId`, `elementLabel`, `eventMappings`, `inputValues`, `readEvaluationMode` `EAGER` | no `cachePolicy`, no `dependencies` on our set C entry | Works. Editor warns about `EAGER` with state inputs |
| `state_properties[]` | two entries with empty `fieldType` and `valueType` | typed entries | none seen |
| JSON text style | Java style: `"key" : value`, `[ ]`, `{ }`, two spaces | sorted keys, four spaces (after a Table API write) | none. Rule 10 holds |
| `sys_ux_screen.macroponent_config.label` | `TRANSLATION_LITERAL` with `code` `null` and an empty message | `JSON_LITERAL` `""` | none |
| `sys_ux_screen.disable_auto_reflow` | `false` (element not in the payload) | `true` | none seen |
| `sys_ux_screen.event_mappings` | `[ ]` | `[]` or empty | none |
| `sys_ux_app_config.landing_path` | `now/kanban-board-project/home` | `home` | none seen: the experience opens at `/now/kanban-board-project/home` |
| `sys_ux_page_property.unique_name` | `global.<registry>.root.chrome_header` | `global.<registry>.root.global.chrome_header` | none |
| `sys_ux_page_property.order` | empty | `1000` | none |
| `sys_ux_app_route` | `route_type` `home`, `fields` empty, no `interoperable` element | same; `interoperable` `false` | none |
| `sys_ux_page_registry` | `parent_app` = Unified Navigation app shell, `root_macroponent` = Workspace App Shell, `admin_panel_table` set | same as set A | none |
| Route ACL pair, broker ACLs | no `decision_type` | (stored: `allow`) | none |
| `sys_uib_screen_test_values.macroponent_config` | `{ }` | empty | none |

### Upgrade angle
- **The component moved on, the page did not.** The Kanban Board macroponent on this instance (`4e24b0556fdcf0a629b41408a5b98d86`, last updated 2026-10-05) dispatches 7 events. The event row that matches the page's mapping in 2023 is now `97303d5bfdc43110f87716a79533320f`, label "[Deprecated] - Now Visual Board - Card Moved", and it is no longer in the component's `dispatched_events`. A new row with the same event name `NOW_VISUAL_BOARD#CARD_MOVED` (label "Now Visual Board - Card Moved") is in the list, with "Card(S) Moved", "Lane Moved", "Swimlane Moved" and three more. The page's mapping names the event by API name with a `null` sys_id. **UI Builder shows no handler for it.** A person who opens the Events tab sees an empty tab and may add a second handler, and a Save may write the node again. Not tested: whether the old mapping still fires at runtime, and what a Save does to it.
- **Properties drifted.** The page sets 2 properties that the component no longer has (`useArrowNavigation`, `arrowNavigableElements`). The component has 9 properties that the page does not set (`cellHeaderTag`, `showSwimlaneAsRow`, `rowLaneHeaderTag`, `rowLaneConfig`, `cellHeaders`, `cardDragOverlayTag`, `enableDependencyLines`, `dependencyLines`, `selectedCards`). Nothing reports either case: no preview problem, no editor issue, no console error.
- **A new editor check.** The "early evaluation" warning for an `EAGER` data resource with state-bound inputs is an issue that this 2023 page gets on UI Builder 30.1.12.
- **Old layout version.** `3.0.0` renders, but the editor hides the breakpoint picker.
- **Hard-coded server data.** The "Lanes" script returns a fixed `board_id` and a table name of another product (`sn_compliance_r_projects`) in each lane; "Cards" reads `project.name` on `incident`, which has no such field. These are defects of the source, not of the release. The cards still render.
- **Old ACL shape.** The ACLs carry no `decision_type`; the instance stores `allow`.

---

## File 3: Clickable Wrapper (custom component, older build model)

### Pre-check (read as text)
- Envelope: "clickable-wrapper-component v1.0.0", created 2023-12-07 by `admin`, with `remote_sys_id` and a normal export wrapper (`action` INSERT_OR_UPDATE on every row).
- Creates the scoped application `sys_app` "clickable-wrapper-component", scope `x_827743_clickab_0`, version 1.0.0 (`5bab16c897cbf11055cbb8d0f053aff4`).
- 10 rows: `sys_ux_lib_source_script` 2, and 1 each of `sys_app`, `sys_ux_lib_component`, `sys_ux_macroponent`, `sys_uib_toolbox_component`, `sys_ux_lib_component_attr`, `sys_ux_lib_component_action`, `sys_ux_event`, `sys_documentation`.
- Server-side script: **none**. The only code is browser code in `sys_ux_lib_source_script.script` (two bundles of 2911 and 1500 characters, `engine` 18, global variables `__TECTONIC__clickable_wrapper_component…`). The `calculation` text in the attribute row is the unused dictionary template.
- The XML names no release.

### Preview and commit
- Preview: 0 problems, 10 rows `commit` / `insert`.
- Commit: "Succeeded in 1 Second". Inserted 10. Local set `9ddc6d5283bc1710d6401665eeaad3c6`, 10 rows. Every stored field equals its payload (dates and users too: created 2023-12-06 by `aylee.andersen`).

| Table | Rows | sys_id |
|---|---|---|
| `sys_app` | 1 | `5bab16c897cbf11055cbb8d0f053aff4` |
| `sys_ux_lib_component` | 1 | `810bc40ac0bda1bf22f1b9a6beb7a985` (tag `x-827743-clickable-wrapper`) |
| `sys_ux_lib_source_script` | 2 | `06376cd3d3bf16bae29ff1c64c401cbd`, `dcfa48eedeebdb12ec6d71a37de4735d` |
| `sys_ux_macroponent` | 1 | `65bc727f51747010480aae5d0b3aeb38` ("Clickable Wrapper (Yansa Labs)") |
| `sys_uib_toolbox_component` | 1 | `b85edf4be04ad4c44b3962fffdc4ad89` |
| `sys_ux_lib_component_attr` | 1 | `4633252cbf9663a3983401b2ffe12f74` |
| `sys_ux_lib_component_action` | 1 | `6b5d33b7eab73b7dfab64fb757b0ecd9` |
| `sys_ux_event` | 1 | `675b7001ad45b9a70f49deed524518a5` (CLICKABLE_WRAPPER#CLICKED) |
| `sys_documentation` | 1 | `6efee29497c3751055cbb8d0f053afca` (name `var__m_sys_ux_lib_component_attr_810bc40ac0bda1bf22f1b9a6beb7a985`, element `disabled`, language `en`) |

### Does it work
- **Runtime** (page "UIBM TSHARE"): the element `x-827743-clickable-wrapper` is defined and renders its slot `content`. Two clicks on the wrapped heading changed "Clicks: 0" to "Clicks: 2": the event `CLICKABLE_WRAPPER#CLICKED` ran the client script.
- **UI Builder**: the component picker finds "Clickable Wrapper (Yansa Labs)". It has the generic puzzle icon. The tree shows "Clickable Wrapper 1" with the slot `content`. The Events tab shows "Clicked" with "Execute - Client script: UIBM TSHARE Count click". No issues badge.
- The mapping that worked, written by hand: `sourceEventApiName` = `x_827743_clickab_0.CLICKABLE_WRAPPER#CLICKED` (scope name, a dot, the `sys_ux_event.event_name`), with `sourceEventSysId` and `sourceEventDefinition.id` = the `sys_ux_event` sys_id.

### Row shape
- Rule 72 holds for this 2023 file too: `md5("tectonic-mvp:x-827743-clickable-wrapper:macroponent")` = `65bc727f51747010480aae5d0b3aeb38`.
- Older component model: the code is in `sys_ux_lib_source_script` rows that `sys_ux_lib_component.source_script_name` names. File 1 (2025) keeps the code in `sys_ux_lib_asset` rows, linked by `sys_ux_lib_component_m2m_asset`, as an ES module. This file has a `sys_ux_lib_component_action` row and no slot rows. Both files keep the slot names in `root_component_definition.availableSlots`.
- `sys_uib_toolbox_component.icon` = `document-outline` in the file; the picker shows a puzzle icon. File 1 uses `image_icon` with a `db_image` row, and that icon shows.

### Upgrade angle
- A component built in 2023 with the older script model (`engine` 18) still loads and runs on this release. No flag, no warning.
- Its toolbox icon is not shown as the file says.

---

## File 4: "Servicenow default themes" (theme)

### Pre-check (read as text)
- Envelope: "Servicenow default themes", application Global, created 2022-10-15 by `admin`. No application is created.
- 24 rows: `m2m_theme_style` 15 (14 INSERT_OR_UPDATE, 1 DELETE), `sys_ux_style` 8, `sys_ux_theme` 1.
- Server-side script: **none**. No property. (The Theme Pack file was rejected because it has two properties.)
- The `sys_ux_theme` row is new ("Servicenow UI16 Themes", `f58a2971076e9110443df1e08c1ed0d4`). The 8 `sys_ux_style` rows are new variants. 6 of the 14 links point to stock styles ("Dark", "Typography", "Imagery", "Colors", "Shape and Form", "UI16 Dashboard Visualization Compatibility"); the links are new rows, the stock styles are not changed. All 6 stock styles exist here.

### Preview and commit
- Preview: 0 problems. 23 `commit` / `insert`, 1 `commit` / `delete` (`m2m_theme_style_e6bda9f1076e9110443df1e08c1ed06e`; no such row exists here).
- Commit: "Succeeded in 1 Second". Inserted 23, Deleted 1. Local set `3eec259283bc1710d6401665eeaad359`, 24 rows. Every stored field equals its payload.

| Table | Rows | sys_id |
|---|---|---|
| `sys_ux_theme` | 1 | `f58a2971076e9110443df1e08c1ed0d4` |
| `sys_ux_style` | 8 | `02587d7d076e9110443df1e08c1ed0d7` (DarkNOW), `2477b17d076e9110443df1e08c1ed05a` (Cobalt), `527c25f1076e9110443df1e08c1ed04e` (Black and White), `9cf1f5f5076e9110443df1e08c1ed04f` (Blues), `9f5afdfd076e9110443df1e08c1ed08d` (Terminal), `b429b1fd076e9110443df1e08c1ed061` (Rose), `e101fd75076e9110443df1e08c1ed08c` (Blimey), `fe4431b9076e9110443df1e08c1ed0ac` (Cobalt Contrast UI) |
| `m2m_theme_style` | 14 | `0aec2931076e9110443df1e08c1ed085`, `325d2931076e9110443df1e08c1ed089`, `447de1f1076e9110443df1e08c1ed046`, `44f239f5076e9110443df1e08c1ed0f5`, `5a29b1fd076e9110443df1e08c1ed087`, `6bfde935076e9110443df1e08c1ed071`, `704d6571076e9110443df1e08c1ed004`, `7ea7f97d076e9110443df1e08c1ed0b3`, `a2e77d7d076e9110443df1e08c1ed04e`, `a9c371b9076e9110443df1e08c1ed025`, `c041b9f5076e9110443df1e08c1ed03c`, `c96af5fd076e9110443df1e08c1ed0fe`, `ed31f9f5076e9110443df1e08c1ed0bd`, `f19d2535076e9110443df1e08c1ed0d6` |

### Does it work
- **It has no effect, and that is expected.** The file is rows 1 to 3 of set G2 (section 18.6.7). It has no row 4 (`m2m_app_theme`) and no property. On this instance `m2m_app_theme` has two stock rows for the Unified Navigation app shell (order 0: theme `fad87d2ca304121029a4d1aed31e610f`; order 1: "Polaris" `31bf91ae07203010e03948f78ad30095`), and the property `glide.ui.polaris.theme.custom` does not exist. Nothing points to the new theme.
- I did not add an `m2m_app_theme` row and did not make the property: both change the look of the whole instance for every user. Test UIBT-61 already proved row 4 with its own theme.
- Not checked in the browser: the theme picker of the user preferences. No page was opened for this file.

### Row shape against set G2
- `sys_ux_theme`: `name`, `description`, `active` `true`, `sys_domain` `global`; `parent` and `theme` empty. As set G2.
- `sys_ux_style`: `type` `variant`; `style` is JSON with one top key `properties` and 217 values in it (colours as "R,G,B"). The Red Dark Mode file of the same year uses another shape (`isDark`, `base`, …), so two shapes of `sys_ux_style.style` exist in the Share files.
- `m2m_theme_style`: `order` `0` on all 14 rows; `sys_domain_path` `/`.

### Upgrade angle
- A theme set of 2022 imports clean and then does nothing on a release where the shell theme comes from `m2m_app_theme`. The author's instructions (set a property) no longer apply; test UIBT-61 showed that the property has no effect here.
- The variants are complete copies of 217 values each. Tokens added to the stock styles after 2022 are not in them. Not tested here, because the theme was not linked.

---

## Deviations and new facts for the monograph

| Where | Chapter text | What was seen |
|---|---|---|
| ch16 16.4.7; UIBT-105 "partly" | "We did not load that Share file." / commit not run | The Drawer file commits after "Skip remote update" on its 3 slot rows. 17 of 20 rows are created and the component works. |
| ch18 18.9 (wrapper), preview problems | (not described) | A `table_not_found` error offers only "Skip remote update". With an open error the form has no commit button; after all are skipped it has one. The retrieved set then counts the skipped rows as "Collisions". |
| ch18 18.6 intro, mark D | "an update set commit applies no dictionary default (test UIBT-104)" | Three fields got a value that the payload does not have: `sys_security_acl.decision_type` = `allow`, `sys_app.license_model` = `none`, and `sys_created_on` / `sys_updated_on` = commit time when the payload has neither. `sys_name` is also computed. So the statement holds for the fields UIBT-104 tested, not for every field. |
| ch04 4.17 rule 72 | macroponent sys_id = `md5("tectonic-mvp:<tag>:macroponent")` | True for a 2023 build and a 2025 build. |
| ch04 4.17 rule 77 | `3.0.0`: renders, no "Update layout" button, no breakpoint picker | Same on a real 2023 export. |
| ch04 4.17 rules 5, 8, 10, 52, 63, 70 | accepted forms | All confirmed by the Kanban page (see its table). |
| ch04 4.17 rule 57 | "Give each data entry a `readEvaluationMode`." | `EAGER` on a resource with `STATE_BINDING` inputs gives an editor warning ("not eligible for early evaluation"). |
| ch04 4.17 rule 30 / rule 69 | child `slot` = a slot name; children go in `overrides.composition` | Add: for a parent with named slots, do not write `overrides.layout`. With it the children land in one `sn-layout` element and every slot stays empty. Seen with two custom components. Not tested: what the builder writes for such a parent, and stock components. |
| ch04 4.5 / rule 43 (event names) | (component event mapping) | A mapping whose event is no longer in the component's `dispatched_events` is not shown in the Events tab. No issue is raised. |
| ch07 / ch12 (custom components) | slot records | UI Builder 30.1.12 reads the slots of a custom component from `root_component_definition.availableSlots`. The table `sys_ux_lib_component_slot` does not exist here. |
| ch18 18.6.7 set G2 | rows 1 to 3 plus row 4 | A Share theme with rows 1 to 3 only imports clean and has no effect. |
| ch18 18.6.4 set D | transform data broker with its ACL | Two more brokers with execute ACLs of type `ux_data_broker` committed and ran (the page shows their data). |

## Records created outside the four sets (test page, "UIBM" prefix, Table API)

| Table | sys_id |
|---|---|
| `sys_ux_app_config` "UIBM TSHARE" | `47eda59683bc1710d6401665eeaad33a` |
| `sys_ux_page_registry` (path `uibm-tshare`) | `0bede59683bc1710d6401665eeaad377` |
| `sys_ux_screen_type` "UIBM TSHARE Home" | `cbede59683bc1710d6401665eeaad37e` |
| `sys_ux_macroponent` "UIBM TSHARE Home default" | `87ede59683bc1710d6401665eeaad385` |
| `sys_ux_client_script` "UIBM TSHARE Count click" | `4fede59683bc1710d6401665eeaad38e` |
| `sys_ux_app_route` "UIBM TSHARE Home" | `8fede59683bc1710d6401665eeaad39f` |
| `sys_ux_screen` "UIBM TSHARE Home default" | `dfede59683bc1710d6401665eeaad3a6` |
| `sys_ux_page_property` (made by the platform on the registry insert) | `b32e611a83bc1710d6401665eeaad34a` (chrome_header), `bf2e611a83bc1710d6401665eeaad34e` (chrome_footer) |

No Save was pressed in UI Builder on any page. No card was moved on the Kanban page. No record without the "UIBM" prefix was changed, other than the records the four commits created.

## Not done
- No back-out was run. The four local update sets can be backed out from their forms; the list is in `notes/instance/share-import-2026-11-28.md`.
- Letters S and F: not run. A second instance or a newer release was not used, so every "upgrade" statement is what this one release shows for files of 2022 to 2025.
