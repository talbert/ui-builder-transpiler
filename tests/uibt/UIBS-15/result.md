# UIBS-15 Page settings, variants and delete: result

Status: **PARTIAL** (7 of 9 steps done). Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Experience "UIBM T1 Clicks" (path `uibm-t1c`, `sys_ux_page_registry` d67cd2beb4b7142e7caa734b2fb8f14f, `sys_ux_app_config` 8fc7bc8bcfda8cb9e075d815ad6ed45b), made with the Table API as a copy of the "UIBM Gen C" rows (`tests/uibt/_experience-uibm-t1c/build-browser.js`, ids in `ids.json`). All steps below were clicks and typing in UI Builder. Rows were read with `now-sdk query -a pdi` (`_experience-uibm-t1c/snapall.py`); all reads are also in `tests/uibt/T1-snaps/`. No runtime check (check R) was run.

Page: "UIBM T1C p15 Variants", route `sys_ux_app_route` 23f24b7c48c6c7a03c21357ad9ac3d47, screen type 5189638e48825e7dfb89388b0098175f. Delete test page: "UIBM T1C p15d Delete Me".
Where: editor header > **Settings** (URL `/now/builder/ui/page-settings/experience/<registry>/<route>`). Left tree: **General** and **Page variants (n)**. A **Save** bar sits at the bottom of the page; it is hidden until you scroll down.

## Steps and rows
| # | Click | Rows inserted, updated or deleted (all scope Global) | JSON read |
|---|---|---|---|
| 1 | Variant settings: Name changed, Save | UPDATE `sys_ux_screen.name`; UPDATE `sys_ux_macroponent.name` (same new text). Nothing else. | 15-02-* |
| 2 | Variant > **Duplicate** > dialog (Name default "<name> copy", Audiences, Conditions) > Create | INSERT 1 `sys_ux_screen` (same `screen_type`, `order` 0, same `macroponent_config`, `event_mappings` `[]`), INSERT 1 `sys_ux_macroponent` (all content fields equal to the original, also the flat `styles` map), INSERT 1 `sys_uib_screen_test_values` (`screen` set, config empty). No route or screen type row. | 15-03-* |
| 3 | Variant > Manage audiences > Add audience "UIBM T51 Audience" > Save | INSERT 1 `sys_ux_applicability_m2m_screen` (ffd5f11283305710d6401665eeaad308, `order` 0, `active` true) | 15-04-audience-m2m.json |
| 4 | Same dialog: audience changed to "UIBM T82 Audience" > Save | UPDATE of the SAME link row (`applicability` changed, `sys_mod_count` 1). No second row. `sys_ux_screen` not touched. | 15-05-* |
| 5 | General: Page name, URL path (p15 > p15r), required parameter `myParam`, Save, dialog "Page parameters will be synced" > Continue | UPDATE `sys_ux_app_route` only: `name`, `route_type`, `fields` = `myParam`. NOT changed: `sys_ux_screen_type.name` (still the old page name), `sys_ux_app_config.landing_path` (still `p15`, so the experience then had no valid landing page and the settings picker showed an empty Landing path), `sys_ux_macroponent.props` of both variants (still `[]`). | 15-07-*, 15-08-* |
| 6 | General > Create variant > Add variant > template gallery > "Standard record" > Use template > name > Create | INSERT 1 `sys_ux_screen`, 1 `sys_ux_macroponent` (a copy of the template: 8 root nodes, 10 `props`, 2 `data` entries, `handled_events`, layout with no `queries`, `disable_auto_reflow` false), 3 `sys_ux_client_script` (`form_ai_record_indicator_1/infoText`, `.../label`, `viewport_gph/initiallyCollapsed`), 1 `sys_uib_screen_test_values`. The route was NOT changed (`fields` stays `myParam`; the template parameters `table`, `sysId` are not added). | 15-09-* |
| 7 | Variant "… renamed 2" (the first, default variant, order 0) > Delete > confirm | DELETE `sys_ux_screen` and, 3 seconds later, its `sys_ux_macroponent`; 2 `sys_metadata_delete` rows. The builder did not refuse or warn that it was the default variant. | 15-10-* |
| 8 | Page "UIBM T1C p15d Delete Me" > General > Delete page > confirm ("This will delete all of the variants associated with the page, too") | DELETE `sys_ux_app_route` only (1 `sys_metadata_delete` row). `sys_ux_screen_type` 4286d0231d4044cc168d0fe1107ab150, `sys_ux_screen` 4821f00ff2f209cb04a8d1ab4ee498a2 and `sys_ux_macroponent` 35d98c7f1b5dff60af9527587aa15590 still existed 9 minutes later. The page is gone from the builder's page list. | 15-11-*, 15-12-* |
| 9 | Duplicate a store variant with an `x_` application selected | NOT RUN (needs a change of the session application, which the brief forbids) | |
| 10 | "Update layout" on an old page | NOT RUN (no page with the old slot layout in this experience; no time) | |

## Open points
| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0102, U-0830 (ch03 "four rows with no route"; ch17a F-PAGE-016) | A repository shows a deleted route whose screen collection, screen and macroponent stayed. | Same on 30.1.12: Delete page removes only `sys_ux_app_route`; the three other rows stay as orphans, although the dialog says the variants are deleted too. | yes |
| U-0829 (F-PAGE-016) | Which rows UI Builder deletes: not yet observed. | One row: `sys_ux_app_route`. | yes |
| U-0828 (F-PAGE-015) | We expect `sys_ux_app_route.name`, `.route_type`, `.fields`, `.optional_parameters`. | Confirmed for name, path and a required parameter. New: the screen type is not renamed, the landing path is not followed, variant `props` are not written by this Save. Type and optional parameter not changed in this run. | partly |
| U-0847 (F-VAR-005) | `sys_ux_screen.name`; we expect `sys_ux_macroponent.name` to follow. | Both changed in the same Save. | yes |
| U-0850 (F-VAR-020) | One new screen row and one new macroponent row; the copy keeps the order. | Confirmed, plus one `sys_uib_screen_test_values` row. `order` 0 = 0. | yes |
| U-0852 (F-VAR-023) | Duplicate lost content: not checked on a current release. | No loss on a 2-node page: every content field equal. A page with data, scripts or sub-pages was not tried. | partly |
| U-0846, U-0853 (F-VAR-003, F-VAR-024) | Add a variant from a template: not yet observed. | Observed, row 6 above. "Create a variant page from a source page" is the Duplicate button of the same dialog ("Add variant to an existing page": per variant a Duplicate button, plus "+ Add variant"). | yes |
| U-0669 (ch15) | A changed audience gave one update and no second row. | Confirmed: the m2m row is updated in place. | yes |
| U-0854 (F-VAR-030) | `sys_ux_screen.sys_scope`, `.sys_policy`, `.sys_updated_on` are the likely sources. | The header showed Global / None / the time of the screen row's last update (it changed to the Save time after step 1). Consistent; the macroponent has the same time, so the source row is not proven. | partly |
| U-0836 (F-PAGE-029) | Page vanishes from the list: not checked. | Not tested as stated. Side fact: after Delete page the page is not in the list while 3 of its rows still exist. | no |
| U-0612, U-0638 (ch14), U-0851 (F-VAR-022) | Scope of a duplicated store variant; warning on duplicate. | Not run. The duplicate dialog of an own Global variant showed no warning. | no |
| U-0835 (F-PAGE-028) | Update layout: not yet observed. | Not run. | no |

Other facts: the browser asked "Leave site?" when leaving the settings page with "All changes saved" shown. The variant dialogs need two clicks on Create after typing (the first only leaves the field).
