# UIBT-114: declarative action chain by update set XML

**Status: PASS, with one harmful finding** (an empty `specificity` broke the action bar of every incident form for about three minutes; fixed). Letters I, Q, R. B, S, F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:49 to 15:54 Denver (22:49 to 22:54 UTC), batch K-backlog2, user `admin`.

## What was written
`gen_t114.py` clones the rows of UIBT-56 (form button, type `client_script`) and UIBT-57 (form button, type `uxf_client_action`, to a page event) under new sys_ids. Rows read live: `src.json`. The record page "UIBM T50 Record Default", its handled event `UIBM_T57_CLICKED`, the form action layout "UIBM T56 Incident Layout" and the test incident INC0010094 are reused, not copied.

| File | Rows |
|---|---|
| `out/uibm-t114w.xml` (W, 14 rows) | Button: `sys_declarative_action_assignment`, `sys_ux_form_action`, `sys_ux_form_action_layout_item`, `sys_ux_m2m_action_layout_item`. Event: `sys_declarative_action_payload_definition`, 2 `sys_declarative_action_payload_field`, `sys_declarative_action_payload_mapping`, `sys_declarative_action_assignment`, `sys_ux_addon_event_mapping`, `sys_ux_form_action`, `sys_ux_form_action_layout_item`, `sys_ux_m2m_action_layout_item`. Plus one `sys_declarative_action_group` row "UIBM T114 Group" (payload with the real columns only: `active`, `group`, `order`, `sys_id`, and the four created/updated fields, `sys_mod_count`, `sys_tags`). `specificity` written: 21 on the assignments, 20 on the form actions. |
| `out/uibm-t114o.xml` (O, 4 rows) | Only what a person writes: the two assignments, the payload definition, the add-on event mapping. **`specificity` left empty.** |
| `out/uibm-t114p.xml` (P, 6 rows) | The event chain with form action, layout item and link row, but with NO payload field rows and NO payload mapping row. `specificity` written. |

## I
All three: preview 0 problems, committed. Retrieved sets W `72500aa7b9d989993a2ad1a269bea6a5`, O `ab6246199fb18db7cafbac13f96a7f02`, P `ad2339777dd4a5fbd54af00f51e6d195`.

## Q after the commit
- Every row equals its payload. The platform changed nothing and added nothing.
- O: no `sys_ux_form_action`, no `sys_ux_form_action_layout_item`, no payload field rows, no payload mapping row were made. `specificity` stayed EMPTY on both assignments.
- P: no payload field rows and no payload mapping row were made.
- The group row exists (`sys_declarative_action_group` `f723938f7a1dcf64880f51f2c00087b4`, `group` = "UIBM T114 Group"). The local update set holds it as `sys_update_xml.name` = `sys_declarative_action_group_f723938f7a1dcf64880f51f2c00087b4`, `type` = "Declarative Action Group", `target_name` = "UIBM T114 Group" (the values of the file). So an update set can carry a group row, although the table does not extend `sys_metadata`.

## R: `/now/uibm-t50/record/incident/0c67638008004b1ea9921d75c2d0e855`
**Right after the commit the action bar was empty: no Save, no button at all** (`now-record-common-uiactionbar` 8 px wide). `syslog` had, from 22:50:01 UTC: "GraphQL API - GlideGraphQL : Exception encountered processing path: /GlideViewQuery_Query/uiView/glideLayoutItem/_query/GlideDeclarativeActions_Query/GlideDeclarativeActions_formQuery/formDeclarativeActions - For input string: \"\"" and "Instance creation failure for: com.glide.ux.runtime.event.declarative_action.gql.ActionLayoutQuery". The empty `specificity` of the two O assignments is the empty string that the query could not read as a number. The O assignments are for the table `incident`, so the form action query for incident forms failed as a whole (seen on this page; other workspaces were not opened in those minutes).

Fix, at about 22:51:39 UTC: Table API `PATCH` of `order` (520 -> 521, 620 -> 621) on the two O assignments. The answer already showed `specificity` = `21`: **the platform computes it on a Table API update.** The same update also made the platform insert `sys_ux_form_action` (`3bee515e…375`, `7fee515e…386`, `specificity` 20) and `sys_ux_form_action_layout_item` rows for the two O assignments. It still made no payload field or payload mapping rows.

After the fix:
| Button | Where | Result |
|---|---|---|
| "UIBM T114W Button" | action bar | Info message "UIBM T56 clicked on INC0010094" (the copied script text). Works. |
| "UIBM T114W Event" | "More Actions" | Alert "UIBM T57 event handled: {"sysId":"0c67638008004b1ea9921d75c2d0e855","table":"incident",...}" and the console line of the handler. Works. |
| "UIBM T114P Event" (no payload field rows, no payload mapping row) | "More Actions" | The handler ran again (console line "UIBM T57 handler payload {"sysId":...,"table":"incident",...}" at 15:52:49). Works. The page shows no second alert because the text is the same. |
| "UIBM T114O Button", "UIBM T114O Event" | - | Not shown. They have form action and layout item rows now, but no `sys_ux_m2m_action_layout_item` link row to the layout. |

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch10 10.9.x ("The platform added the records in each case. The fifth step was different. The platform made no link row for a declarative form action ... A writer of update set XML must write every record itself.") U-0417 | as quoted | True for XML: a commit makes none of the helper rows. Needed in the file for a form button: `sys_ux_form_action`, `sys_ux_form_action_layout_item`, the link row. NOT needed: payload field rows and payload mapping row (the event action works without them). | yes |
| ch10 10.14 ("Whether the platform sets it again on an update set import is not known.") U-0421 | as quoted | It does not. An empty `specificity` stays empty after a commit, and it then breaks the form action query for the whole table (empty action bar, server error "For input string: \"\""). A Table API update sets it. Always write `specificity` in the file. | yes |
| ch10 10.14 ("`sys_declarative_action_group` has no parent table. So an update set may not carry a group row as an application file. A writer should point `group` to a group that exists on the target instance.") U-0422 | as quoted | An update set file can carry the row: it previews clean, commits, and the local set records it as `sys_declarative_action_group_<sys_id>`. Whether UI Builder or an export from a form captures such a row was not tested. | partly |
| ch18 18.8.1 table, row "Payload field rows and payload mapping row of a declarative action / update set commit: Not tested" U-1105 | as quoted | A commit does not make them. They are not needed at runtime (Form model here, List model in UIBT-107 file b). "Write them" is optional. | yes |
| ch18 18.8.1 table, row "`sys_ux_form_action` and `sys_ux_form_action_layout_item` of a form action / update set commit: Not tested" U-1106 | as quoted | A commit does not make them. Write them, and the link row. A later Table API update of the assignment makes the first two. | yes |

## Records
Old-to-new id maps: `ids.json`. Rows as sent: `rows-w.json`, `rows-o.json`, `rows-p.json`. Made by the platform after the PATCH: form actions `3bee515e83b81710d6401665eeaad375`, `7fee515e83b81710d6401665eeaad386`; layout items `3bee515e83b81710d6401665eeaad37a`, `f3ee515e83b81710d6401665eeaad38b`.
Left on the instance: three more buttons on INC0010094 in "UIBM T50 Workspace" ("UIBM T114W Button", "UIBM T114W Event", "UIBM T114P Event"). All new assignments keep the record condition `short_descriptionSTARTSWITHUIBM T56`, so they show on the test incident only.
