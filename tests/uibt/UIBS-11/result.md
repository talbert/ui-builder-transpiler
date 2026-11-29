# UIBS-11 Create experience dialog: result

Status: **PARTIAL** (4 experiences made in Global; the `x_` scope run was not done because it needs a change of the session application). The Workspace App Shell run is in sweep S4-settings (B1-16). Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Clicks and typing in UI Builder; rows read with `now-sdk query -a pdi`. No runtime check (check R).

Dialog (builder home > Create > Experience): Name, App shell UI (list: Breadcrumb App Shell, Header App Shell, Portal App Shell, UXR Base Experience Shell, Workspace App Shell), URL path, Landing path (default `home`), Roles (the first open had a `canvas_user` pill; after I removed it once, the next opens of the dialog started with an empty Roles field). A used URL path shows at once: "Another experience is using this URL path. Use a different URL path to proceed." and Create stays disabled.

| Experience (title = app config name) | Shell | `sys_ux_page_registry` | `root_macroponent` | `parent_app` | Roles typed | ACL `now.<path>.*` (type `ux_route`, read, by `system`) | `sys_security_acl_role` |
|---|---|---|---|---|---|---|---|
| UIBM T1C Portal NoRoles, `uibm-t1c-portal` | Portal App Shell | 94a77dd683305710d6401665eeaad3de | `1e3d29d9ff9c321033b2ffffffffffa2` | `c4b650c2c702201072b211d4d8c260a4` | none | 99a7fdd683305710d6401665eeaad3e5, made 4 s later; `advanced` true with the script `answer = gs.getSession().isLoggedIn(); if (!answer) { answer = gs.getProperty('glide.security.allow_unauth_roleless_acl', false); }`, `sys_mod_count` 1 | none |
| UIBM T1C Breadcrumb, `uibm-t1c-bread` | Breadcrumb App Shell | 54c7391a83305710d6401665eeaad36a | `e341e22cc32e2010ea04a5a1d840dd02` | `c86a62e2c7022010099a308dc7c26022` | none | 24c7f91a83305710d6401665eeaad3ec; `advanced` false, no script, `sys_mod_count` 0 (also 6 minutes later) | none |
| UIBM T1C Header, `uibm-t1c-header` | Header App Shell | f9d7bd5a83305710d6401665eeaad3bf | `9d9670b0c30320109fe6a0f89d40dd97` | `c4b650c2c702201072b211d4d8c260a4` | none | b7d7759a83305710d6401665eeaad3b8; `advanced` false, no script | none |
| UIBM T1C UXR Base, `uibm-t1c-uxr` (later `uibm-t1c-uxr2`) | UXR Base Experience Shell | e6e7b99a83305710d6401665eeaad30f | `76a83a645b122010b913030a1d81c780` | `c86a62e2c7022010099a308dc7c26022` | `canvas_user` | 68f7fd9a83305710d6401665eeaad345, made 9 s later | 78f7b1da83305710d6401665eeaad311 (role 8536f54bc713330072b211d4d8c26080) |

For all four: one `sys_ux_app_config` (`landing_path` `home`), one registry row (`admin_panel_table` `sys_ux_app_config`), one ACL. No `sys_ux_app_route`, no page, no `sys_ux_page_property` at Create (the page properties come at the first open, as S4 saw). No `ecc_queue_authorization_policy` row from these Global runs (the only row of the day is from 15:05 Denver, before this sweep).
Reads: 01-*.json, 02-acl-detail.json.

| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0800 (F-EXP-005) | What the dialog shows for a used path: not yet observed. | The message above, inline, Create disabled; no row. | yes |
| U-0801 (F-EXP-007) | Breadcrumb: we expect `root_macroponent` e341e22c…; other rows not observed. | Confirmed; `parent_app` c86a62e2…; ACL; nothing else. | yes |
| U-0802 (F-EXP-008) | Header: we expect 9d9670b0…. | Confirmed; `parent_app` c4b650c2…. | yes |
| U-0071 (F-EXP-009) | Portal: on a Table API insert the instance filled `parent_app` with "UXR Base Unified App". | The dialog writes `root_macroponent` 1e3d29d9ff9c321033b2ffffffffffa2 and `parent_app` c4b650c2… (the same value). Compare the sys_id with the one the chapter names. | yes |
| U-0803 (F-EXP-010) | UXR Base: `root_macroponent` 76a83a64…. | Confirmed; `parent_app` c86a62e2…. | yes |
| U-0068, U-0658 | Empty Roles: do the two `*` ACLs then decide? | With an empty Roles field the dialog STILL makes the ACL `now.<path>.*`, with no role row. On one of three (the first, Portal) the platform then set `advanced` true and the logged-in script; on the two others not (6 minutes later). No non-admin user opened the page. | partly |
| U-0121, U-0685, U-0772 | The Global run has no `ecc_queue_authorization_policy` row; reason unknown. | Confirmed again for four Global runs. The scoped run was not repeated, so the reason is still open. | partly |
| U-0808 (F-EXP-030) | Other `chrome` rows are shells of single products. | The dialog lists exactly five shells (above). | yes |
