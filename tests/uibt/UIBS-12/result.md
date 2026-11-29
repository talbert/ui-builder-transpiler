# UIBS-12 Experience settings sweep: result

Status: **PARTIAL**. Side navigation, notifications, global search, alerts and the app shell attempt are settled by sweep S4-settings (B1-16) and were skipped. Done here: title, description, landing path, URL path (with the route ACL), and a read of the roles, theme and utilities controls. Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Experience "UIBM T1 Clicks" (path `uibm-t1c`, `sys_ux_page_registry` d67cd2beb4b7142e7caa734b2fb8f14f, `sys_ux_app_config` 8fc7bc8bcfda8cb9e075d815ad6ed45b), made with the Table API as a copy of the "UIBM Gen C" rows (`tests/uibt/_experience-uibm-t1c/build-browser.js`, ids in `ids.json`). All steps below were clicks and typing in UI Builder. Rows were read with `now-sdk query -a pdi` (`_experience-uibm-t1c/snapall.py`); all reads are also in `tests/uibt/T1-snaps/`. No runtime check (check R) was run.

| Click (Experience > Experience settings, Save bar at the page bottom) | Rows | Read |
|---|---|---|
| Title "UIBM T1 Clicks" > "UIBM T1 Clicks B" | UPDATE `sys_ux_page_registry.title`. `sys_ux_app_config.name` NOT changed. | 12-01-* |
| Description typed | UPDATE `sys_ux_app_config.description` (same Save). | 12-01-* |
| Landing path (a dropdown of the page names; it was empty because the stored `p15` no longer matched a route) > "UIBM T1C p13 Styles" | UPDATE `sys_ux_app_config.landing_path` = `p13` (the `route_type`). | 12-01-* |
| Same first Save | as S4 saw: INSERT `alert_auto_dismiss_config`, `auto_expand_now_alert_message`, `globalSearchDataConfigId`; UPDATE `chrome_header`, `chrome_footer`. | 12-01-* |
| URL path of the builder-made experience "UIBM T1C UXR Base": `uibm-t1c-uxr` > `uibm-t1c-uxr2`, Save | UPDATE `sys_ux_page_registry.path`. The ACL `now.uibm-t1c-uxr.*` (68f7fd9a83305710d6401665eeaad345) was NOT renamed: same name and `sys_mod_count` 0 at 10 seconds and again 6 minutes later. | 02-*.json, 03-acl-recheck.json |
| Roles | Not editable in settings: shown as text ("No roles found", or a `canvas_user` pill) with the link "Open access controls". | |
| Theme | Not editable: a grey field "Coral", the note "Changing the theme will impact all experiences that share the same app shell. Go to Theme Builder to make changes." and a button Theme Builder. Same on the Workspace shell and on the UXR Base shell. | |
| Utilities | No such section on the settings page of a Workspace App Shell or UXR Base experience. Workspace shell sections: General, Configure alerts, Branding and theming, Side navigation, Notifications, Global search. UXR Base shell: General, Configure alerts, Branding and theming only. | |

| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0813 (F-SET-013) | We expect `sys_ux_page_registry.title`; if `sys_ux_app_config.name` also changes: not yet observed. | Only the registry title changes. | yes |
| U-0814 (F-SET-014) | Which field UI Builder writes: not yet observed. | `sys_ux_app_config.description`. | yes |
| U-0816 (F-SET-016) | We expect `sys_ux_app_config.landing_path`. | Confirmed; the control is a dropdown of pages and stores the `route_type`. A page rename of the landing page does not update it. | yes |
| U-0815 (F-SET-015) | We expect `sys_ux_page_registry.path`. If UI Builder renames the route ACL: not yet observed. | Path written. ACL not renamed in 6 minutes (one case, ACL with one role). This disagrees with the read-only finding of batch M ("Update Ux Route ACLs" renames after update); it needs one more look before the chapter says either. | partly |
| U-0817 (F-SET-017) | We expect `sys_security_acl_role` rows. Not yet observed for a change. | The settings page cannot change roles; it links to the ACL list. | yes (no builder write) |
| U-0818 (F-SET-021) | What UI Builder writes for a picked theme: not yet observed. | No theme can be picked in settings on these two shells; S4 saw the `m2m_app_config_theme` row with an empty `theme` on every Save. Theme Builder was not opened. | partly |
| U-1006 (F-WSP-037) | Utilities settings: likely keys of `chrome_header`. | No Utilities section in 30.1.12 settings for these shells. | partly |
| U-0111, U-0358, U-0804, U-0819, U-0820, U-0821 | (see backlog) | Settled by S4-settings. | skipped |
