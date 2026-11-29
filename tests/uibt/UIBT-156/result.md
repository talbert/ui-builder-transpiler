# UIBT-156: custom component deploy as a non-admin user

Status: **PARTIAL**. Only the open part was run: a real `snc ui-component deploy --profile uibmrole` (user `uibm.roletest`: `ui_builder_admin`, `snc_basic_auth_api_access`, plus the roles left from rounds 4 to 8) into the scope `x_906694_uibm_ka`, which an admin deploy had created. Rounds 5 to 9 are in `notes/instance/component-deploy-test.md`.

| Run | Folder | Result |
|---|---|---|
| no `--force` | `01-roleuser-noforce/` | "Found existing scope", updates pass, one new attr "Creating"; `sys_uib_search_facet_item_m2m_element` update 403; "Finished deploying!" |
| `--force` | `02-roleuser-force/` (with `rows/`) | deletes and creates pass; `sys_attachment` delete 403; facet update 403; "Finished deploying!"; all 21 `sys_ux_lib_component_attr` rows have EMPTY `element`, `label`, `internal_type`, `model`, `default_value` and `name` = `var__m_sys_ux_lib_component_attr_` |

Cause of the empty rows (ACL tables read): row rules `sys_ux_lib_component_attr` create/write carry `ui_builder_admin`; the field rules are the parent rules `var_dictionary.*` create/write (`atf_test_admin`, `workflow_creator`, `connection_admin`) and `sys_dictionary.*` write (`personalize_dictionary`, `admin`, ...). The Table API saves the row and drops the fields, with HTTP success. In `x_906694_uibm_rf` (round 7, a scope the user made in a browser session) the same user wrote good attr rows.

The component still rendered and UI Builder still showed its properties, because both read `sys_ux_macroponent.props`.

## Open points
- "Statement": ch12 section 12.7.19 / limit 26, a non-admin user with the two read rules can deploy into an existing scope. "What the test showed": the run ends with the success text, but in an admin-made scope the attr rows are empty, the facet row is not updated and old attachments are not deleted. "Settled": partly; the statement needs this limit.
- U-0528 / U-0530 (does the app creator pass `isScopeAdmin`): not run; it needs the two read ACLs removed. Settled: no.
- U-0529 ("Scope name invalid" for `x_906694_uibm_r4`): not run. Settled: no.
- U-0531 / U-0532 (why the app creator refuses a REST session): not run; round 9 stands. Settled: no.

Repair: an admin `--force` deploy (UIBT-155 variant 11) made the rows good again.
