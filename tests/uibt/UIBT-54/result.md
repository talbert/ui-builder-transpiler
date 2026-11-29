# UIBT-54 Record page with a view

Status: **PASS** (R ran; I not run)

Files: writes in `../UIBT-52/write-52-53-54-62-64.js`; `records-readback.json`.

## Written
`sys_ui_view` (`name` = `uibm_t54`, `title` = "UIBM T54 View"), one `sys_ui_section` (`name` = `incident`, `view` = the view), four `sys_ui_element` rows (number, short_description, caller_id, state), PATCH of the page property `view` from `workspace-<app config sys_id>` to `uibm_t54`.

## Runtime
Before: the incident form in the workspace showed the default layout (two columns, many fields). After: the same record shows one section "Incident" with exactly Number, Short description, Caller, State. Related-list tabs and sidebar unchanged.

## Deviations / notes for the monograph
- The page property `view` holds `sys_ui_view.name` (the hand-built form of 18.6.5), and it works. The `Workspace()` value `workspace-<app config sys_id>` names no view row; the form then falls back to the default view. So both values "work", but only a real view name selects a layout.
- A `sys_ui_form` / `sys_ui_form_section` row was not needed for a one-section form.
- Rows without the "UIBM" name prefix: the `sys_ui_section` (name must be the table name) and its four `sys_ui_element` rows. They belong only to the view `uibm_t54`.

## sys_ids
view `b05833552d0645399bbc9350700b84f9`; section `e1c7ec23dfca4424a287c81931b21a50`; property `bdceaa59002448cf8c0f106662f66335`.
