# UIBT-82: set E with `Workspace()` plus a `Record()` page and a `Record()` page property

Status: **PASS**. Letters run: build, install, Q, B, R. Not run: I, S, N.
Source as installed: `tests/uibt/UIBT-83/src-0-installed/fluent/t82.now.ts`. Install 20:14 MST (same install as UIBT-81).

## What was written
- `Applicability()`, `UxListMenuConfig()` (1 category, 1 list), `Workspace()` with path `uibm-t82`: 23 + 5 rows.
- One more page as `Record()` rows: `sys_ux_screen_type` `99272ecd…`, `sys_ux_app_route` `95bb59e0…` (route type `uibm-extra`),
  `sys_ux_macroponent` `7f8fb8a5…`, `sys_ux_screen` `f86f6289…`, `sys_uib_screen_test_values` `817ab4ce…`.
- One `Record()` page property `edc4505d…` "uibmT82Probe" with
  `unique_name` = `x_906694_uibm_tf.992d070d21ffd84b93965bb1788fe91d.root.global.uibmT82Probe`.
- Full ids: `tests/uibt/UIBT-80/ids.txt` and `fluent-app/src/fluent/generated/keys.ts`.

## Findings
- `Workspace({ $id: Now.ID['992d070d21ffd84b93965bb1788fe91d'] })`: the registry row got that sys_id. The 22 child rows got generated ids under
  keys such as `992d070d…_sys_ux_app_config_workspace`.
- The `sys_ux_app_config` row of `Workspace()` has no constant. Two builds were needed: build, read the sys_id from `keys.ts`
  (`4bacdcc8e8c641e884976d1029f5ebc0`), write it as a string into `app_config` of the route and the screen, build again. This settles
  question 24 of section 13.19: the sys_id string from `keys.ts` works.
- JSON on one line (the `Record()` page here) and pretty JSON (UIBT-80) both render and open in UI Builder. Question 26 of section 13.19: the form does not matter.

## Q (`UIBT-82/q-after-install.json`)
- All 51 built rows are on the instance, scope `x_906694_uibm_tf`, `sys_mod_count` 0. No field of the built XML differs, except the two role lookups.
- `unique_name` of the `Record()` property is kept as written. The 7 properties from `Workspace()` have an empty `unique_name`.
- The instance filled: `sys_ux_applicability.api_name` = `x_906694_uibm_tf.UIBM T82 Audience`; `order` = 1000 on the 7 generated page properties;
  on `sys_ux_list`: `hide_context_actions`, `show_filter_overview`, `enable_related_hierarchy` = false, `enable_column_calculations` = true;
  `keyboard_shortcuts` = `{}` on "Record Default".

## R
- `/x/906694/uibm-t82/uibm-extra`: workspace shell with the tab "UIBM T82 Extra" and the heading from the UIBT-81 broker. No console errors.
- `/x/906694/uibm-t82/list`: list menu "UIBM T82 Incidents" > "Open", 133 rows.
- `/x/906694/uibm-t82/home`: "You don't have any dashboards yet".
- The new page has no icon in the side navigation (expected, section 13.18.6).

## B
- Experience page: 5 pages. Dashboards Default `/home/`, List Page `/list/`, Record Default `/record/{table}/{sysId}`, Simple List
  `/simplelist/{table}`, UIBM T82 Extra `/uibm-extra/` (no type badge). "Roles: No roles found" (no route ACL in this test).
- The editor opens the `Record()` page with no repair prompt. Content tree: Body > Heading 1. Data resource "UIBM T81 Transform 1".
  The Label field of the heading shows the binding pill to the data resource output. Read-only banner "Different application scope".
- UI Builder wrote nothing on open.
