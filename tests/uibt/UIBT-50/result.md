# UIBT-50 Workspace with standard pages (set E part 1)

Status: **PASS** (Q, B, R ran; I not run; written by Table API, Global scope, 2026-11-27 about 20:10 Denver, UI Builder 30.1.12)

Files: `write.js` (the exact script and bodies; ids in `../ids-D-workspace.json`), `records-readback.json` (rows read back with now-sdk at the end of the batch, so they include the later PATCHes of UIBT-52/53/54/57).

## What was written (23 rows, all HTTP 201)
1 `sys_ux_app_config`, 1 `sys_ux_page_registry` (path `uibm-t50`), 1 `sys_ux_registry_m2m_category`, 1 `sys_ux_macroponent` "UIBM T50 Record Default" (field-for-field copy of the Fluent-made "Record Default" `ce5c008f81314acbadbdf0bf23551c2a`, non-empty non-`sys_` fields only), 4 `sys_ux_screen_type`, 4 `sys_ux_app_route`, 4 `sys_ux_screen`, 7 `sys_ux_page_property`.
No route ACL (brief: not allowed). Runs as admin.

## Runtime (R)
- `/now/uibm-t50/home`: shell with title "UIBM T50 Workspace", toolbar icons Home and List, text "You don't have any dashboards yet" and button "Create new dashboard".
- `/now/uibm-t50/list`: List page with the list menu of UIBT-51.
- `/now/uibm-t50/record/incident/<sys_id>`: record page with form, activity stream, related-list tabs, sidebar (attachments, templates, agent assist), Save button. No console error.
- The "+" menu was first opened after the PATCH of UIBT-53; it then showed "New incident" and "New problem".

## UI Builder (B)
`/now/builder/ui/experience/b1e5b5ed31f047068636b819f3ace6ee` opened with no error and no repair prompt. Pages listed: UIBM T50 Dashboards Default (/home/, Landing), UIBM T50 List Page (/list/, List), UIBM T50 Record Default (/record/{table}/{sysId}, Record), UIBM T50 Simple List (/simplelist/{table}, List). "Roles: No roles found" (no route ACL). The record variant opened in the editor with no repair prompt (2 warnings, content tree and data resources shown). UI Builder wrote nothing on open: no `sys_uib_screen_test_values` row, page property count unchanged, `sys_mod_count` unchanged.
Editor URL form seen: `/now/builder/ui/edit/experience/<sys_ux_page_registry>/<sys_ux_app_route>/<sys_ux_screen>`.

## Fields the instance changed on insert (Q)
- `sys_ux_page_property.unique_name`: sent empty, stored `global.<registry sys_id>.root.global.<name>` on all rows. So the rule that fills it runs on a Table API insert. (The Fluent rows have it empty.)
- `sys_ux_page_property.required_translations`: stored `[ ]` for chrome_header, chrome_footer, chrome_tab; for chrome_toolbar a list of the label messages (`Home`, `List`); empty for the string properties. `sys_domain` = `global`, `sys_domain_path` = `global`.
- `sys_ux_macroponent.required_translations` of the record page: sent empty (the Fluent source row is empty), stored a computed list of about all label messages of the page.
- `sys_ux_screen.macroponent_config`: stored pretty-printed (same content). `required_translations` = `[ ]`, `sys_domain_path` = `/`.
- All rows `sys_scope` = `global`.

## Deviations from the chapter (18.6.5)
- None needed for part 1. The four routes, the three platform page ids and the seven properties work as printed.
- `view` = `workspace-<app config sys_id>` names no `sys_ui_view` row; the record page then shows the default form. `wbApplicabilityConfigId` = app config sys_id works (question 32: this form does no harm; the audience form was not tested).
- The Workspace() record page has NO viewport named `contextual_sidebar` (see UIBT-64).

## sys_ids
app config `62d9c4021ce34ba6aed77d3b4a37052f`; registry `b1e5b5ed31f047068636b819f3ace6ee`; category m2m `4e58f9e93e9f4866b6ffa74e925f62b4`; record macroponent `40489ba3bf854b7f80a5e72f910476ed`; screen types record/list/home/simplelist `c16e5da622384d94bf80e7b5afdd3586`, `875bf402562c4ebf9990a53df13a5fde`, `9d4fe62259cd44ec9e1b58f68037e759`, `1c18a3f21ea8458095ddd612311d1ece`; routes `e03df2ce349c46d6832385468ff5cbf8`, `d35187cf93604f04ad9272af5f923f7b`, `cb9f5b3ba29a4ee2bf56ebc03d759f1f`, `774c6f5d37b94496beb028a24cd13ad0`; screens `e54f8cfc511e40c0853964e8dbb08725`, `78bccabab03742b4b28cb1b2df839f7c`, `2a5c5fcc86db4f26a89c39fc1f250754`, `5d5f2d1482bc4540b03250ea88c42622`; page properties chrome_header `544286683efa4c2abdecf087834fd9e9`, chrome_footer `ecb721a38973413ea2cc9f46d59529d8`, chrome_toolbar `5744936ce7e9413da6ed7b6d8b0af36b`, chrome_tab `f191a3e4198a418cba6e9b6070e5d7cd`, listConfigId `cd66d8e60f5d455ca82248579391cfd9`, view `bdceaa59002448cf8c0f106662f66335`, wbApplicabilityConfigId `6ebe940444c74f37ab4e08cbd9a8e7eb`.
