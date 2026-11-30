# Z1-F: set F (declarative action chain) as Fluent `Record()` rows

**Status: PASS.** Letters F (build + install), Q, R, B and two negative checks (N). dev435256, now-sdk 4.14.3, `-a pdi` only, 2026-11-28 about 22:47 to 22:52 Denver time.

**Proven template file: `tests/uibt/Z1-F/src-install-2.now.ts`** (the final source; the part from the top to the comment "set G1 test experience" is set F). `src-install-1.now.ts` is the same plus the G2 `m2m_app_theme` row. Generator: `render_z1.py` (copy of `tests/uibt/fluent-z1/render_z1.py`). Project: `tests/uibt/fluent-z1` (scope `x_906694_uibm_z1`, "UIBM Z1 Fluent", `sys_app` `df17c1cbce0bc35d2e8a3e235262e393`, new `keys.ts` from the build, `node_modules` a symlink). Install 1 rollback `fc8e7a1a833c5710d6401665eeaad313`, install 2 rollback `779eb25a833c5710d6401665eeaad375`.

## The rows (29 for set F)
- Test workspace "UIBM Z1F Workspace" (path `uibm-z1f`, URL `/x/906694/uibm-z1f/...`): app config, registry (`parent_app` written), category m2m, 7 page properties (`chrome_header`, `chrome_footer`, `chrome_toolbar` = `[]`, `chrome_tab`, `view`, `wbApplicabilityConfigId`, **`actionConfigId`**), one record route with screen type and screen, the record page (copy of the Workspace() page) with the event added to `handled_events` and one `CLIENT_SCRIPT` target under `x_906694_uibm_z1.UIBM_Z1_CLICKED` in `internal_event_mappings`, and the client script "UIBM Z1F handler" (console line + `NOW_UXF_PAGE#ADD_NOTIFICATIONS`).
- Set F rows: `sys_ux_event` (row 1), payload definition (row 3, Form model), 2 payload field rows (rows 4), payload mapping (row 5), assignment (row 6) with **`specificity` 11**, `experience_restricted` = `true`, `record_conditions` = `nameSTARTSWITHUIBM Z1^EQ`, table `cmn_cost_center`; `sys_ux_action_config` + `sys_ux_m2m_action_assignment_action_config`; `sys_ux_form_action` (**`specificity` 10**); `sys_ux_form_action_layout_item`; `sys_ux_form_action_layout` with `action_config` = our config, `use_layout_items_only` = `false`, `order` = `-100`, **`specificity` 20**; link row `sys_ux_m2m_action_layout_item` (`order` 100, `variant` primary, `table`, `display_type` 0); `sys_ux_addon_event_mapping` (row 7, `source_element_id` = `ui_action_bar`, MAP_CONTAINER). Test record `cmn_cost_center` "UIBM Z1 Cost Center" (in the app).

## Build facts (type check of `Record()`)
- `sys_ux_macroponent.schema_version` is mandatory; the Workspace() page row has it empty, so the source writes `1.0.0` (13.20 trap 19).
- `sys_declarative_action_assignment.required_user_role_names` must be an array (`['snc_internal']`), not the comma text a read returns.
- `cmn_cost_center` has no `active` field (TS2353).
- Fields copied from a read must drop every `sys_*` key: `sys_mod_count: "0"` fails TS2322.

## Q
`readback_fluent.py` (in the project) compared every built file with the row: **0 differences** in the 46 data rows (only `sys_module` `package.json` differs by the CDATA wrapper). `specificity` 11 / 10 / 20 stored as written. The install made no extra row (no payload rows of its own, no form action, no link rows for stock items). Dictionary defaults the install filled for fields the source left out (13.20 / 18.8.1 Fluent column): on the assignment `read_access` = `false`, `button_position` = `right`, `client_script` = `function onClick() { }`, `field_type` = `glide_date` and other booleans `false`; on the payload field rows 20 dictionary columns (`virtual` = `false`, `virtual_type` = `script`, a stub `calculation`, ...); `animate_icon` = `false` on the layout item and link row; `order` = `1000` on page properties; `form_factors` and `style_config` = `{}` on the page. `payload_field_table` of the definition is shown as `var__m_sys_declarative_action_payload_field_<definition>` (calculated).

## R
- `/x/906694/uibm-z1f/record/cmn_cost_center/eb9abb33d1f085693cea470279d14639`: the primary button "UIBM Z1F Event" shows left of Save. A click showed the notification "UIBM Z1F event handled: {"sysId":"eb9abb33…","table":"cmn_…" and the console line `UIBM Z1F handler payload {"sysId":"eb9abb33d1f085693cea470279d14639","table":"cmn_cost_center","__uxfCompositionElId":"2290136ca46c2b4e280f3ffe2dec2c57"}`.
- N1: the same workspace, cost center "Sales" (`ACN00007`): no Z1F button (record condition).
- N2: the test record in another workspace (`/now/uibm-z1e/record/cmn_cost_center/<test record>`): no Z1F button (experience restriction and the layout of our action config). That page shows "UIBM T226 Event", the unrestricted action of UIBT-226.

## B
`/now/builder/ui/edit/experience/5ce9cd973d72b095d0f1f90bbcaf6fe8/fd6f0fc58cd2b377178f0c0119a703aa/2290136ca46c2b4e280f3ffe2dec2c57`: no repair prompt; banner "Different application scope. The page is in UIBM Z1 Fluent." (not clicked: it would change the current application); content tree, data resources, client script "UIBM Z1F handler". No Save.

## Deviations from ch18 18.6.6
| Place | Chapter | Seen |
|---|---|---|
| "Whether the action works without them on the Fluent path needs a browser. [UNSURE]" | open | Not settled for "without": this template writes the payload field and mapping rows, and the chain works with them. (UIBT-114 showed they are not needed on the XML path.) |
| "A Fluent install makes none of these rows ... Write the three rows in the source (test UIBT-226)." and the `specificity` warning | rule | Confirmed in a browser: with the three helper rows and `specificity` on assignment, form action and layout, the button shows and runs. |
| "Extra rows for an experience-restricted action" (tested for a List action, UIBT-58) | three rows | Confirmed for a Form action: action config, m2m row, `actionConfigId` page property. The layout carries `action_config` too, so the table's action bar changes only in this workspace. |
| Action bar rules: one layout used, highest `specificity` then lowest `order` | rule | Our layout (20, `order` -100, our config) was used; the UIBT-226 layout on the same table (20, `order` 0, no config) was not. Whether `order` -100 was needed was not tested. |

## Records (scope `x_906694_uibm_z1`; full map in `tests/uibt/fluent-z1/ids.json`)
Registry `5ce9cd973d72b095d0f1f90bbcaf6fe8`, app config `61f82b3db411ae3cb76f023e53ac0ea1`, page `f7acd9e17c2f6b1b0536ce8b8501fdd1`, route `fd6f0fc58cd2b377178f0c0119a703aa`, screen `2290136ca46c2b4e280f3ffe2dec2c57`, event `cd5b792d712f6b73f27b339dd5876139`, client script `92494392458948ab43a3bcc3ef4ec0f7`, payload definition `8f56abcec7a0dadfaf621d26f7a9d7fc`, assignment `7e75bce2794219a3e942ce697c63684b`, action config `319281ab74974a982f8715300738c48e`, form action `8da4f3968b9601eff156af5d48b1965c`, layout `17d5771365accaffc85f7cf4cc35727c`, layout item `ff9586e0d44e8fb5bf4d914989c62541`, link `d192e6baeb48ebb0ef5e10a24ad0a30d`, add-on mapping `115269f35bfcd409936f2c4d8d5c72e1`, test cost center `eb9abb33d1f085693cea470279d14639`. All stay.
