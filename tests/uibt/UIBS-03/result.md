# UIBS-03 Create page dialog: responsive choice, page type, URL parameters (sweep S4-settings, 2026-11-28)

Status: **PASS** for two pages (one "Build responsive", one "Build without responsive", one Type, one required and one optional parameter, one component on the responsive page). Not done: the other three Type values (Dashboard, Knowledge base, List) and a template page.

Experience: "UIBM S16 Settings" (`5a0d0d5e83741710d6401665eeaad3ac`). Snapshots are in `../B1-16/` (`01-home-page-created.json`, `06-page-rec-nonresponsive.json`, `07-home-heading-added.json`).

## Dialog steps (UI Builder 30.1.12)
1. Template chooser ("First, select a template") with **Create from scratch instead**.
2. Page details: **Name**, **URL path** (filled from the name: lower case, spaces to `-`; "UIBM S03 Rec" -> `uibm-s03-rec`), **Type** (`--None--`, Dashboard, Knowledge base, List, Record). There is no "Landing" choice.
3. "Review URL parameters": **Required parameters** + Add, **Optional parameters** + Add, with a URL preview.
4. Variant: **Name** (default "<page name> default"), Audiences, Conditions (a condition builder shows only when the page has parameters).
5. "Would you like to build your page across breakpoints...": **Build responsive** (preselected) or **Build without responsive**. Then **Create**.

No step offers page access controls. No ACL row was written for a page.

## Rows per page

| Row | Page A "UIBM S16 Home": path `home`, Type None, no parameters, Build responsive | Page B "UIBM S03 Rec": path `uibm-s03-rec`, Type Record, required `reqParam`, optional `optParam`, Build without responsive |
|---|---|---|
| `sys_ux_screen_type` | `name` only | `name` only |
| `sys_ux_app_route` | `route_type` = `home`, `fields` empty, `optional_parameters` empty, `order` 0, `parent_macroponent` = the app shell `c276387c...`, `interoperable` false | `route_type` = `uibm-s03-rec`, `fields` = `reqParam`, `optional_parameters` = `optParam`, rest the same |
| `sys_ux_screen` | `disable_auto_reflow` = **`true`**, `order` 0, `macroponent_config` with 7 `JSON_LITERAL` keys (`bare` true, `headerLevel` "1", `headingOnlyVisibleToScreenReaders` false, `interceptNotifications` false, `label` "", `propagateNotifications` false, `scrollable` "y") | `disable_auto_reflow` = **`false`**, rest the same |
| `sys_ux_macroponent.form_factors` | `{"custom_ff_1":{"max-width":640,"reference":"macroponent"}}` | `{}` |
| `sys_ux_macroponent.layout` | `version` = **`3.1.0`**; `default` = `{"type":"flex","styles":{"flex-direction":"column"},"items":[],"templateId":"5832fd4d53c31010e6bcddeeff7b12db","children":null,"root":null,"rules":null}`; plus `queries` = `[{"queryId":"custom_ff_1","layout":{"type":"flex","styles":{"flex-direction":"column","height":"auto","min-width":null},"items":[]}}]` | `version` = **`3.0.0`**; the same `default`; no `queries` key |
| `sys_ux_macroponent.props` | `[]` | two entries, one per parameter, both the same shape: `{"name":"reqParam","label":"reqParam","fieldType":"string","valueType":"string","defaultValue":"","description":null,"mandatory":false,"readOnly":true,"disabled":false,"selectable":false,"typeMetadata":null}`. The required parameter also has `mandatory` = false. |
| `sys_ux_macroponent` other | `category` = `page`, `extends` = `19be392623033300f4b4c50947bf65ba`, `disable_auto_reflow` = false, `schema_version` 1.0.0 | the same |
| `sys_uib_screen_test_values` | 1 row (`screen` = the screen, other fields empty) | 1 row, the same |
| Type row | none | **`sys_uib_search_facet_item_m2m_element`**: `element_table` = `sys_ux_app_route`, `target_id` = the route sys_id, `search_facet_item` = `e3e779baffb2e2108437fffffffffff9` |

## Where the page Type is stored
In the link table `sys_uib_search_facet_item_m2m_element`. It joins the `sys_ux_app_route` row to a `sys_uib_search_facet_item` row. The four items of the facet `2ad14165fff662108437ffffffffffb0` are: Record `e3e779baffb2e2108437fffffffffff9` (`api_name` `record`), List `92087dbaffb2e2108437ffffffffffd5` (`List`), Knowledge base `a20812b2ff76e2108437ffffffffff83` (`knowledge_base`), Dashboard `cae7dabeff36e2108437ffffffffffd3` (`dashboard`). No field on the route, screen or macroponent holds the type. Type None writes no link row.

"Landing" is not stored. The overview shows the badge "Landing" for page A, whose `route_type` equals `sys_ux_app_config.landing_path`. Page A has no facet link row.

## After one component on the responsive page (Heading added, Save)
- `layout.default.items` = `[{"element_id":"heading_1"}]`.
- `layout.queries[0].layout.items` stays `[]`. The builder does NOT copy the item into the `custom_ff_1` query.
- `form_factors` unchanged. `composition` has the Heading with `styles` = null.
- The Heading `label` is a `TRANSLATION_LITERAL` with `code` = `global.uxf.<app config sys_id>.<macroponent sys_id>.heading_1.label`; the same object is in `required_translations`.

## Records created
- Page A: route `247d49de83741710d6401665eeaad33f`, screen type `a47d49de83741710d6401665eeaad33a`, screen `647d49de83741710d6401665eeaad365`, macroponent `a07d49de83741710d6401665eeaad35d`, test values `2c7d49de83741710d6401665eeaad377`.
- Page B: route `ebeec19a83b41710d6401665eeaad3fa`, screen type `63eec19a83b41710d6401665eeaad3c4`, screen `27ee059a83b41710d6401665eeaad30d`, macroponent `63ee059a83b41710d6401665eeaad305`, test values `27ee059a83b41710d6401665eeaad313`, facet link `ebeec19a83b41710d6401665eeaad3ff`.
