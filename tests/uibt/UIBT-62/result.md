# UIBT-62 Workspace theme (set G1)

Status: **FAIL at R** (Q passed; I not run)

Files: writes in `../UIBT-52/write-52-53-54-62-64.js`; `records-readback.json`.

## Written
`sys_ux_theme` "UIBM T62 Theme" (`parent` = Default `a309795273230010fd843c78caf6a724`, flat `theme` JSON: four `--now-color--primary-N` values in magenta and two border radius hooks of 14px), `m2m_app_config_theme` (`ux_app_configuration` = the test app config, `order` = 0). Both stored as sent; `sys_domain` = `global`, `sys_domain_path` = `/`.

## Runtime
No effect, after several full reloads of `/now/uibm-t50/...`:
- Computed `--now-color--primary-1` = `0,128,163`, `--now-button--border-radius` = `6px`, `--now-card--border-radius` = `4px` on every element (walk through all shadow roots). Our values appear in no style element and no style attribute.
- The page HTML carries `resolvedThemeId` = `fad87d2ca304121029a4d1aed31e610f`. That is the theme "Coral", the `m2m_app_theme` row with `order` 0 of the parent app "Unified Navigation app shell". The HTML holds neither our theme sys_id nor the Default theme sys_id.

Reading: for an experience whose `parent_app` is the Unified Navigation shell, the theme comes from the shell (`m2m_app_theme`); the `m2m_app_config_theme` row of the experience is not used. Not tested: cache flush or new login (not allowed in this batch), an experience with no parent app, a theme built from `sys_ux_style` rows.

## For the monograph
- 18.6.7 G1 as written gives no visible result inside the Unified Navigation shell on UI Builder 30.1.12.
- Question 36 (which theme wins): the shell theme wins; our row had no effect. PARTLY ANSWERED (one sample, no cache flush).

## sys_ids
theme `b799392b60c34139843b4a5d3e117e61`; m2m `25286c40c85a4c2ab0ce2c306be7db53`.

## Follow-up of batch G-workspace2 (2026-11-28, about 02:46 Denver time)

No row of UIBT-62 was changed. No cache flush was run (`cache.do` is not allowed).

Result: the rows of set G1 are right. The theme is NOT lost by a cache. The page asks for the theme of its parent app, and the parent app wins.

1. Every page of the workspace loads one theme stylesheet:
   `/$uxappimmutables.do?sysparm_request_type=ux_theme&sysparm_app_config_sys_id=<app config>&sysparm_app_sys_id=<parent app>&sysparm_page_registry=<registry>&uxpcb=<cache key>&deviceAdaptiveStyles=true`.
   For `/now/uibm-t50/...` the parent app is `c86a62e2c7022010099a308dc7c26022` (Unified Navigation app shell).
2. That URL as the page sends it returns 530 KB of CSS with `--now-color--primary-1:0,128,163` and `--now-button--border-radius:6px` (Coral).
3. The same URL with `sysparm_app_sys_id=` EMPTY returns 100 KB of CSS with `--now-color--primary-1:200, 30, 120` and `--now-button--border-radius:14px`. These are the values of "UIBM T62 Theme". The result is the same with and without the cache key `uxpcb`.
4. URL forms tried for the page itself: `/now/uibm-t50/home`, `/now/uibm-t50`, `/now/uibm-t50/home/`, and the same with `sysparm_embed=true`, `embed=true`, `sysparm_use_polaris=false`, `sysparm_nostack=true`, `sysparm_app_sys_id=`. All return a page with the parent app `c86a62e2...` in the theme link and `resolvedThemeId` = Coral. `/uxpage.do?sysparm_path=...` and `/now/workspace/uibm-t50/home` give a "not found" shell. No URL form opens the workspace outside the frame.
5. A hard reload (Cmd+Shift+R) of `/now/uibm-t50/list` changes nothing: `--now-color--primary-1` = `0,128,163`, radius `6px`.
6. The stock workspaces behave the same. Service Graph Workspace, CMDB Workspace and Request App Workspace each have an `m2m_app_config_theme` row ("Base Agent Workspace theme"), and their pages also report `resolvedThemeId` = Coral. So this is the normal state of a workspace inside the Unified Navigation shell, not a fault of our rows.
7. Where an `m2m_app_config_theme` row does work: an experience whose page is served with an empty parent app. Stock samples: "Document Permalink" (`/now/documents`, Portal App Shell) and "NOW Form Builder Preview" (`/now/preview/form`). Test UIBT-63 built one: "UIBM T63 Portal Experience" shows its theme colours and its logo.
8. What decides the parent app (see UIBT-63): `sys_ux_page_registry.parent_app`. An insert with no value gets `c4b650c2c702201072b211d4d8c260a4` ("UXR Base Unified App") from the rule "Enforce default parent app on creation"; that app has no theme, so the page has no styles. With `parent_app` emptied afterwards, a Workspace App Shell experience is served inside Unified Navigation (Coral), and a Portal App Shell experience is served alone with its own theme.

Status of UIBT-62 stays FAIL at R for the tested case, but the cause is now known. Question 36: ANSWERED for this instance. Inside the Unified Navigation shell the shell theme wins by design; `m2m_app_config_theme` is read only when the page has no parent app. What `m2m_app_config_theme.order` decides is still open.

## Check in batch H-shell-themes (2026-11-28, about 14:29 Denver time)

No row of UIBT-62 was changed. With a custom theme as the shell theme ("UIBM B119 Merge Theme"), `/now/uibm-t50/home` got that theme and no value of "UIBM T62 Theme". After the restore it got Coral again. So the parent app wins with any shell theme. Details: `../B1-19/result.md`.
