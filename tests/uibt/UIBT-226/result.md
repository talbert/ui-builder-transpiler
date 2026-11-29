# UIBT-226: the three write paths, Fluent column of section 18.8.1

**Status: PASS for the Fluent column** (letters F and Q). R, B, S, I and N by browser not run: the Chrome session was signed out, so no browser tool was used. The update set column and the Table API column of the open rows were not written again in this batch (no write path but the SDK).
dev435256, now-sdk 4.14.3, alias `pdi` only, batch W-fluent3, 2026-11-28 about 19:00 to 19:07 Denver time, user `admin`.

Project: `tests/uibt/fluent-app3` (scope `x_906694_uibm_th`, name "UIBM T226 Fluent 3", `sys_app` `c496112afb19dd2d415d85ec1aca0504`, new `keys.ts` made by the build, `node_modules` is a symlink).
Every test row is a `Record()` with a 32-hex `Now.ID` key (one `Acl()` for the route ACL). Ids: `ids.json`.

## How it was run
| Install | Denver time | Source (`src-install-N.now.ts`) | Built files (`build-N/`) | Rollback context |
|---|---|---|---|---|
| 1 | 19:00:56 | 28 rows with fields left out on purpose | 29 in `update`, 0 deletes | `ec4a865683b05710d6401665eeaad3b9` |
| 2 | 19:02:25 | + 5 rows with names that exist; `route_type` `home` -> `start`; new script text on the `sys_policy` row | 34 in `update`, 0 deletes | `ea9a8a9a83f05710d6401665eeaad377` |
| 3 | 19:03:44 | 6 rows removed from the source (the 5 of install 2 and "UIBM T226 Victim"); `specificity` written; one include with a written `api_name` that another row shows | 29 in `update`, 6 `DELETE` files in `author_elective_update` | `f9eaceda83f05710d6401665eeaad35c` |
| 4 | 19:05:11 | + a second include with the same written `api_name` | 30 + 6 deletes | `533b4e5683b05710d6401665eeaad334` |
| 5 | 19:06:38 | that include removed again; `specificity` 20 on the layout (final state) | 29 + 7 deletes | `6c9b0e5e83f05710d6401665eeaad310` |

Before each install the built files were checked: every file holds the scope `c496112afb19dd2d415d85ec1aca0504`, and every `DELETE` file names an id of `ids.json`. No file touched a row outside the scope.
After each install every row of the scope was read with `now-sdk query -a pdi` (`readback.sh`, results in `read-1` to `read-5`) and `syslog` was read for the two minutes after the install.
The install log said the same two lines each time: a rollback link and "Installation completed". It never named a dropped row. `sys_update_xml` has no row for the application, and `sys_update_set_log` and `sys_upgrade_history_log` have no row for the test files.

Build facts met on the way (type check of `Record()`):
- `sys_ux_app_config` without `landing_path`: build error TS2741 "Missing mandatory sys_ux_app_config field: landing_path". The same for `sys_ux_macroponent.schema_version`.
- `order: 'NaN'` on `sys_ux_app_route`: TS2322 (the type wants a number). `decision_type: ''` on `sys_security_acl`: TS2322 (only `allow` and `deny`). Both were forced with `// @ts-expect-error`; the build then writes `<order>NaN</order>` and `<decision_type/>`.
- A placeholder left in an object (a shorthand property) gives TS304 "Only property assignments are allowed".
- Every built element has the attribute `apply_defaults="true"`: `<sys_ux_page_registry action="INSERT_OR_UPDATE" apply_defaults="true">`.
- `Record()` accepts `sys_security_acl`, `sys_metadata_link`, `sys_declarative_action_group` (a table that does not extend `sys_metadata`) and all the action helper tables.
- The build writes `sys_update_name` = `<table>_<sys_id>` into every file, also for `sys_declarative_action_group`, which has no such field.
- The build writes the whole `sys_app` row, with `<license_model>none</license_model>`.
- A row removed from the source becomes a `DELETE` file in `dist/app/author_elective_update/`. The file is written again by every later build (the key stays in `keys.ts` under `deleted`), also for a row that the instance never stored.

## Result table
"Cell text" is the text of the column "Fluent install" in section 18.8.1 of `monograph/ch18-transpiler.md`.

| # | Behaviour | Cell text in the monograph | What the install did | Settled |
|---|---|---|---|---|
| 1 | Business rules of this section | Do not run (test UIBT-80) | Confirmed for 9 more rules or rule groups (rows 3, 4, 5, 17 to 24). No rule that we tested ran. | yes |
| 2 | Dictionary defaults | `Record()` "does not populate fields with their platform default values". [SDK] | **The platform applies them.** The SDK writes no element for a field that the source leaves out, but the install fills the dictionary default. Read back with no element in the file: `sys_ux_page_registry.active` = `true` (a commit gives `false`); `sys_ux_app_config.active` = `true`; `sys_ux_app_route.order` = `0`; `sys_ux_page_property.order` = `1000`; `sys_ux_client_script_include.access` = `package_private`; `sys_ux_macroponent.keyboard_shortcuts`, `form_factors`, `style_config` = `{}`; `sys_declarative_action_assignment.enabled` = `true`, `button_position` = `right`, `field_type` = `glide_date`, `action_type` = `type`; `sys_security_acl` see rows 10 and 11. Fields that a business rule or the editor fills stay empty: `sys_ux_client_script_include.script_api_version` and `required_translations`, `sys_ux_data_broker_transform.schema_version`, `sys_ux_m2m_action_layout_item.display_type`, `sys_declarative_action_assignment.required_user_role_names` (and `read_access` = `false`). | yes |
| 3 | "Enforce unique URL path" on `sys_ux_page_registry` | Not tested [UNSURE] | **Does not run.** "UIBM T226 Path Twin A" and "Twin B", both `path` = `uibm-t226-twin`, both stored in one install. No message. Which row takes the URL: needs a browser. | yes (runtime part: needs a browser) |
| 4 | "Update Ux Route ACLs" on a change of `sys_ux_app_route.route_type` | Not tested [UNSURE] | **Does not run.** Install 2 changed the route from `home` to `start` (row updated, `sys_mod_count` stays 0, `sys_updated_on` stays). The ACL kept the name `x.906694.uibm-t226.home`, `sys_mod_count` 0, `sys_updated_on` of install 1. Note: the ACL is in the same source with the old name, so a renamed ACL would have been written back; the unchanged `sys_mod_count` and time stamp are the proof that no rule wrote the row. | yes |
| 5 | `required_translations` of `sys_ux_macroponent` and `sys_ux_page_property` | Stays as written. Write the full list. | Confirmed. The page "UIBM T226 Page" has a `TRANSLATION_LITERAL` in `composition` and no `required_translations` in the source: the field is empty. Empty on the page property too. | yes |
| 6 | `sys_ux_data_broker.api_name`, `sys_ux_page_property.unique_name` | Stay empty unless the source writes them (tests UIBT-81, UIBT-82) | Confirmed: both empty. | yes |
| 7 | `sys_ux_applicability.api_name` | Filled | **Not stored. Shown.** The read gives `x_906694_uibm_th.UIBM T226 Aud`, but the query `api_nameISEMPTY` finds the row and `api_name=<that value>` does not. The field is a calculated (virtual) field: `sys_dictionary` has `virtual` = `true` with a calculation `scope + "." + name`. The stored column is empty. The same is true for the commit rows of test UIBT-116: `api_name=global.UIBM T116 Aud` finds no row; the Table API row "UIBM T116 AutoAud" is found. | yes (does a page find an audience by a computed name: needs a browser) |
| 8 | `sys_ux_client_script_include.api_name` | Filled | **Not stored. Shown**, as row 7 (`virtual` = `true`, `unique` = `true`; the calculation returns a written value first, else `scope.name`). `api_nameISEMPTY` finds "UIBM T226 Inc" and "UIBM T226 Policy". `api_name=global.UIBM T116 IncAuto` (the commit row of UIBT-116) finds no row. Write `api_name` in the source. | yes (a call of the include by a computed name: needs a browser) |
| 9a | A second row with an `api_name` that exists, `sys_ux_data_broker*` | Not tested [UNSURE] | **The install DROPS the row and still says "Installation completed".** Install 2: "UIBM T226 Broker Clash" with the `api_name` of a broker of another app (`x_906694_uibm_tg.UIBM T133 Transform inline`) was not stored; the other app's row is unchanged. Of two new rows with one `api_name` ("Dup A", "Dup B") only "Dup B" was stored. Every other row of the same install was written. The only trace is in `syslog`, level error, source `com.glide.ui.ServletErrorListener`: "FAILED TRYING TO EXECUTE ON CONNECTION ... Duplicate entry 'x_906694_uibm_th.UIBM T226 Dup' for key 'api_name'". | yes |
| 9b | The same, `sys_ux_client_script_include` | Not tested [UNSURE] | Two cases. (1) Both names written in the source: the second row is **dropped**, same silent way, `syslog` "Duplicate entry 'x_906694_uibm_th.UIBM T226 Inc' for key 'api_name_2'" (install 4, "UIBM T226 Inc Explicit 2"). (2) The first row has no `api_name` in the source: a second row with the same name, or with the same value written, **is stored** (installs 2 and 3), because the first row's stored column is empty (row 8). Then two or three rows show one `api_name`. | yes |
| 9c | A second `sys_ux_applicability` row with an `api_name` that exists | Not tested [UNSURE] | Written. Two rows "UIBM T226 Aud" showed the same `api_name` after install 2. No error. (`sys_dictionary` says `unique` = `true`, but the stored columns are empty.) | yes |
| 10 | `sys_security_acl.decision_type` with no element, or with an empty element | Not tested [UNSURE] | `allow` in both cases at the first read, about 60 seconds after the install; `sys_mod_count` 0, `sys_updated_on` = the insert time. Whether the install default or the script action "Update ACL default decision_type" wrote it cannot be told from a read one minute later. `Acl()` always writes the element (`allow`). | partly (value yes, cause no) |
| 11 | `sys_security_acl.active`, `admin_overrides`, `advanced`, `local_or_existing` with no element | Not tested [UNSURE] | **Defaults applied**: `active` = `true`, `admin_overrides` = `true`, `advanced` = `false`, `local_or_existing` = `Existing`. This differs from a commit (`false`, `false`, empty). A `Record()` on `sys_security_acl` installs with no elevated role. | yes |
| 12 | `sys_app.license_model` with no element | Not tested [UNSURE] | The case does not exist on this path: the build always writes `<license_model>none</license_model>` and `<license_category>none</license_category>` into `sys_app_<id>.xml`. Stored as `none`. | yes |
| 13 | `sys_created_on`, `sys_updated_on`, `sys_name` | Set by the platform | Confirmed. `sys_name` is computed (empty on `sys_metadata_link` and `sys_ux_m2m_action_layout_item`). A later install that changes a row does not change `sys_updated_on` or `sys_mod_count`. | yes |
| 14 | A number field with the text `NaN` | Not tested [UNSURE] | The type check refuses a string (TS2322). When forced, the file holds `<order>NaN</order>` and the row is stored with `order` **empty**, no message. The twin route with no `order` element got the default `0`. | yes |
| 15 | `sys_policy` in the body | Not tested [UNSURE] | **Stored as written**: `sys_policy` = `read` on "UIBM T226 Policy". The next install still updated the row (script `v: 1` -> `v: 2`), so the value does not protect the row from its own app. Do not write it. Read-only form and UI Builder mark: needs a browser. | yes (form part: needs a browser) |
| 16 | `sys_metadata_link.payload` | Not tested [UNSURE] | **Works as on a commit.** The link row is stored with its payload, and the wrapped data row was created: `sys_ux_metrics_app` `e4378a95c02472d29be60e040c446c11` "UIBM T226 linked by Fluent", with the `sys_created_on` of the payload. | yes |
| 17 | "Disallow >1 page registries per UX App" and "Check base url path depth" | Not tested [UNSURE] | **Neither runs.** "UIBM T226 Second Registry" has the same `admin_panel` as "UIBM T226 Defaults": stored. "UIBM T226 Depth 4" has `path` = `uibm-t226d/a/b/c` (4 parts): stored. Which experience the URL opens: needs a browser. | yes |
| 18 | `order`, `variant` and `table` of a new `sys_ux_m2m_action_layout_item` row | Not tested [UNSURE] | **Stay as written**: 777, `primary`, `cmn_building`, while the layout item has 510, `secondary`, `cmn_cost_center`. `display_type` stays empty (the Table API row of UIBT-114 has `0`). | yes |
| 19 | `use_layout_items_only` of a new `sys_ux_form_action_layout` | Not tested [UNSURE] | **Stays as written** (`false`). No link row for a stock item was added (1 link row, ours). `specificity` of the layout stays empty until the source writes it. | yes |
| 20 | `sys_update_name` | Set by the platform | More exact: **the build writes it** into every file as `<table>_<sys_id>`; the instance stores that value. For `sys_declarative_action_group` (no such field) each install logs the warning "Unknown field sys_update_name in table sys_declarative_action_group". | yes |
| 21 | `sys_domain_path` with no element | Not tested [UNSURE] | `/` on `sys_ux_page_property`, `sys_ux_applicability` and `sys_declarative_action_assignment`; `sys_domain` = `global`. The same as a commit, not the `global` that a Table API insert stores on `sys_ux_page_property`. | yes |
| 22 | Text of JSON fields | Stays as written (test UIBT-80) | Confirmed: `layout` = `{"z":1,"a":{"y":2,"b":3}}` and the one-line `composition` are unchanged. | yes |
| 23 | Payload field rows and payload mapping row of a declarative action | Not tested [UNSURE] | **Not made** (0 rows of `sys_declarative_action_payload_field` and `sys_declarative_action_payload_mapping` after five installs). `payload_field_table` of the definition was filled without being written: `var__m_sys_declarative_action_payload_field_<sys_id>`. Whether the action works without the rows on this path: needs a browser (it did on the commit path, UIBT-114). | yes |
| 24 | `sys_ux_form_action` and `sys_ux_form_action_layout_item` of a form action | Not tested [UNSURE] | **Not made.** Only the rows of the source exist (one each). An update of the assignment by install 3 made none either. Write them and the link row. | yes |
| 25 | `sys_declarative_action_assignment.specificity` | Not tested [UNSURE] | **Not computed.** Empty after install 1 on the assignment, on `sys_ux_form_action` and on `sys_ux_form_action_layout`. Install 3 wrote 11 and 10, install 5 wrote 20 on the layout. Always write it. The table was `cmn_cost_center`; the effect of the empty value on a form: needs a browser (not looked at, about three minutes). | yes |
| 26 | `sys_ux_page_registry.parent_app` left empty | Not tested [UNSURE] | **Stays empty** on all five registry rows. "Enforce default parent app on creation" does not run. | yes |
| 27 | A `sys_declarative_action_group` row | Not tested [UNSURE] | **Stored** ("UIBM T226 Group", `786d84b3d55852f4001252d40456be21`). It has no row in `sys_metadata` and no scope field. See row 20 for the warning. Is it removed when the source drops it: not tested. | yes |
| 28 | Route ACL pair | `Acl()` installs it (test UIBT-80) | Confirmed. Also a plain `Record()` on `sys_security_acl` installs. | yes |
| 29 | A row whose sys_id exists | Updated by the next install | Confirmed (route, include, assignment, link row, layout). The update does not raise `sys_mod_count` and does not change `sys_updated_on`. | yes |
| 30 | A row that was changed on the instance | (not in the table; section 13.20 trap 11) | Not run: this batch had no write path but the install. Test UIBT-132 stands: the install overwrites the change. | no |
| 31 | A row removed from the source | (not in the table) | **Deleted from the instance** by the next install. Four rows that existed were deleted, and each got a `sys_metadata_delete` row (`sys_db_object`, `sys_update_name`, `sys_name` filled). A `DELETE` file for a row that never existed gives no error. | yes |
| 32 | Scope of the row | The scope of the project | Confirmed: `sys_scope` and `sys_package` = the app on every row that has the fields. | yes |

## Open points of the backlog entry (Fluent column)
| Tag | Statement in the monograph (ch18-transpiler.md, section 18.8.1, column "Fluent install") | What the test showed | Settled |
|---|---|---|---|
| V-0973 | "Enforce unique URL path": Not tested | Does not run (row 3) | yes for Fluent; Table API cell still open |
| V-0974 | "Update Ux Route ACLs": Not tested | Does not run (row 4) | yes |
| V-0975 | Second `api_name`: Not tested | Dropped without a message in the install log; `syslog` has the error (rows 9a to 9c) | yes |
| V-0976 | `decision_type` with no element: Not tested | `allow` (row 10) | partly |
| V-0977 | ACL flags with no element: Not tested | Dictionary defaults applied (row 11) | yes |
| V-0979 | `sys_app.license_model`: Not tested | The build writes `none` (row 12) | yes for Fluent; the commit cause stays open |
| V-0980 | `NaN`: Not tested | Stored empty (row 14) | yes for Fluent; Table API cell open |
| V-0981 | `sys_policy`: Not tested | Stored as written (row 15) | yes |
| V-0982 | `sys_metadata_link.payload`: Not tested | Creates the data row (row 16) | yes |
| V-0983 | Two guard rules: Not tested | Do not run (row 17) | yes for Fluent; update set cell open |
| V-0984 | Link row fields: Not tested | Stay as written (row 18) | yes |
| V-0985 | `use_layout_items_only`: Not tested | Stays as written (row 19) | yes for Fluent; update set cell open |
| V-0986 | `sys_domain_path`: Not tested | `/` (row 21) | yes |
| V-0987 | Payload field and mapping rows: Not tested | Not made (row 23) | yes |
| V-0988 | Form action rows: Not tested | Not made (row 24) | yes |
| V-0989 | `specificity`: Not tested | Not computed (row 25) | yes |
| V-0990 | `parent_app`: Not tested | Stays empty (row 26) | yes |
| V-0991 | Group row: Not tested | Stored (row 27) | yes for Fluent; Table API cell open |

Cells of the other two columns that this batch did not fill (no browser, no update set upload): Table API for rows 3, 14 and 27; update set commit for rows 17 and 19; "Not compared" Table API cells of rows 10 to 12.

## Records
All in scope `x_906694_uibm_th` unless noted. Ids by key: `ids.json`.
- On the instance at the end (29 files): `sys_ux_app_config` `39947d6f…`; 5 `sys_ux_page_registry` (`a075b416…` Defaults, `96112f6f…` Twin A, `8474d7b4…` Twin B, `cb68e4ef…` Second Registry, `cf213d39…` Depth 4); 2 `sys_ux_app_route` (`f2e7792b…` route type `start`, `b053400b…` NaN); `sys_ux_page_property` `aa432a37…`; `sys_ux_macroponent` `4ffa87af…`; `sys_ux_data_broker_transform` `e870ee3f…`; 3 `sys_ux_client_script_include` (`2429b96c…`, `9328a3d8…` with `sys_policy` = `read`, `970ed6e1…`); `sys_ux_applicability` `5d99c972…`; 3 `sys_security_acl` (`0424e10c…` + role row `8f3a05a3…`, `556101fe…`, `cff83e40…`); `sys_metadata_link` `edf77532…`; `sys_declarative_action_payload_definition` `054e83c7…`; `sys_declarative_action_assignment` `84ba7ba7…` (table `cmn_cost_center`, `specificity` 11); `sys_ux_form_action_layout` `d3b384e5…` (20); `sys_ux_form_action` `1520d482…` (10); `sys_ux_form_action_layout_item` `4c67f7b7…`; `sys_ux_m2m_action_layout_item` `a3711d75…`; 2 `sys_module` rows that the SDK makes (`package.json`, `bom.json`); the `sys_app` row.
- Outside the scope fields: `sys_declarative_action_group` `786d84b3d55852f4001252d40456be21` "UIBM T226 Group"; `sys_ux_metrics_app` `e4378a95c02472d29be60e040c446c11` "UIBM T226 linked by Fluent".
- Created and deleted again by install 3: `sys_ux_data_broker_transform` `1178721a…` (Dup B), `sys_ux_client_script_include` `7e3453b9…`, `sys_ux_applicability` `e6e30c12…`, `sys_ux_screen_type` `4a1510ed…`. Four `sys_metadata_delete` rows remain.
- Never stored (dropped): `2a26598c…` (Broker Clash), `c558682f…` (Dup A), `873a061f…` (Inc Explicit 2).
- No record without the prefix "UIBM" was changed. The broker `20a7789de3737913b27da1caae9f2990` of the app "UIBM T132 Fluent 2" was only named as the clash target; it is unchanged (`sys_mod_count` 0).

## State left behind
- `fluent-app3/src/fluent/t226.now.ts` is the source of install 5 and builds. `render.py <n>` writes the source of install n again.
- Two registry rows share the path `uibm-t226-twin`, one app config has two registry rows, one registry has a path of 4 parts, and one include has `sys_policy` = `read`: all on purpose, all inside the test app.
- The declarative action on `cmn_cost_center` has `specificity` on all three rows now. Between 19:01 and 19:04 Denver time the assignment had an empty `specificity`.
