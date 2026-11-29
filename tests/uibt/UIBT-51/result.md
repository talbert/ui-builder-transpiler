# UIBT-51 List menu with audience (set E part 2)

Status: **PASS** (Q, R ran; I not run)

Files: `write.js`, `records-readback.json`. Row 6 of the set (page property `listConfigId`) was written in UIBT-50.

## Written (6 rows, all 201)
`sys_ux_applicability` "UIBM T51 Audience" (`role_names` = `itil,admin`, `api_name` NOT sent), `sys_ux_list_menu_config`, `sys_ux_list_category` "UIBM T51 Incidents", two `sys_ux_list` rows on `incident` ("UIBM T51 Open" with `condition` = `active=true^EQ`, "UIBM T51 All (no audience row)"), ONE `sys_ux_applicability_m2m_list` row (for the first list only). Only the fields of the chapter table were sent; no `hide_*` field.

## Runtime (R)
`/now/uibm-t50/list` shows the category "UIBM T51 Incidents" with both lists. "UIBM T51 Open" showed 132 (later 134) active incidents with the four columns. The list WITHOUT an audience row also shows (as admin).

## Fields the instance changed / filled (Q)
- `sys_ux_applicability.api_name` filled on insert: `global.UIBM T51 Audience`.
- `sys_ux_list`: dictionary defaults applied: 39 `hide_*` = `false`, `hide_checkbox_hover` = `true`, `hide_drag_and_drop` = `true`, `live_updates` = `off`, `max_characters` = `4000`, `enable_column_calculations` = `true`.

## Deviations / answers
- Chapter note "It is not known whether ... fills `api_name`": a Table API insert fills it. (Update set commit still untested.)
- Chapter note "the m2m row may be optional": confirmed for an admin user; a list with no `sys_ux_applicability_m2m_list` row is shown. Not tested with a non-admin user.
- Chapter says Fluent writes 40 `hide_*` as `false`; the dictionary default of two of them is `true` (`hide_checkbox_hover`, `hide_drag_and_drop`). A generator that sends nothing gets those defaults.

## sys_ids
audience `03f63dea3a9f477e8b8e8684315336b2`; list menu config `a01f87938efb4f6885c90476add47521`; category `17e2840486fd4d8b924859a0a4900e38`; lists `3adea1d499e949779b4bdec38ea5037b`, `b31c303ab26f43b2b069c67e4908e28a`; m2m `18ddca967d25424bb9e506cdd64e6187`.
