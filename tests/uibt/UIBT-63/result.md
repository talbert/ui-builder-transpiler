# UIBT-63 Theme logo (`sys_ux_theme_asset` with an attachment)

Status: **PASS** (R and Q ran; I not run), after two changes to the plan

Run: 2026-11-28, about 02:45 to 02:50 Denver time. Global scope, Table API and Attachment API, user admin.
Files: `write.js` (step A), `write-stepB.js` (step B), `records-readback.json`. Ids: `../ids-G-workspace2.json`.

## Written
Theme and logo (5 rows):
1. `sys_ux_theme` "UIBM T63 Theme": `parent` = Default (`a309795273230010fd843c78caf6a724`), `active`, flat `theme` JSON (green `--now-color--primary-0..3`, two border radius hooks of 14px).
2. `sys_ux_theme_asset` "UIBM T63 Logo": `name`, `category` = `image`.
3. One attachment on row 2: `POST /api/now/attachment/file?table_name=sys_ux_theme_asset&table_sys_id=<row 2>&file_name=uibm-t63-logo.svg`, content type `image/svg+xml`, body = a 296-byte SVG with the text "UIBM T63 LOGO".
4. `sys_ux_theme_m2m_asset`: `theme` = row 1, `asset` = row 2, `properties` = `{"position": "header_logo"}`.
5. `m2m_app_config_theme`: `ux_app_configuration` = the test experience, `theme` = row 1, `order` = `0`.

The theme is linked to two NEW experiences only (never to the Unified Navigation shell, no `m2m_app_theme` row, no property):
- "UIBM T63 Experience", path `uibm-t63`, Workspace App Shell (`c276387cc331101080d6d3658940ddd2`), one route `home` that reuses the page "UIBM T52 Page".
- "UIBM T63 Portal Experience", path `uibm-t63p`, Portal App Shell (Deprecated) (`b66bf1075b31101016fd7c1bf481c7a7`), same route and page.

## Runtime
| Step | Experience state | What the page showed |
|---|---|---|
| 1 | `uibm-t63`, Workspace App Shell, `parent_app` as stored by the insert | Page OUTSIDE the Unified Navigation frame, with no styles at all. Theme link in the HTML: `sysparm_app_sys_id=c4b650c2c702201072b211d4d8c260a4`. `uxGlobals.theme` = `{"assets":[],"images":[],"name":"","theme":{}}`. No logo. |
| 2 | `uibm-t63`, `parent_app` emptied by PATCH | Page INSIDE the Unified Navigation frame. `resolvedThemeId` = Coral, `--now-color--primary-1` = `0,128,163`. No logo. |
| 3 | `uibm-t63p`, Portal App Shell, `parent_app` as stored by the insert | Same as step 1: empty theme, `sysparm_app_sys_id=c4b650c2...`. |
| 4 | `uibm-t63p`, `parent_app` emptied by PATCH | **Logo shows** at the top left: `<img src="/uxta/2a92e43516af47cf98a79380e9d55e07.assetx?uxpcb=...">`, natural width 220, drawn 147x32. `uxGlobals.theme.name` = "UIBM T63 Theme". Computed `--now-color--primary-1` = `0, 130, 60`, `--now-button--border-radius` = `14px`. Theme link: `sysparm_app_sys_id=` (empty). |

So the logo URL is `/uxta/<sys_ux_theme_asset sys_id>.assetx`. The asset row, one attachment and the link row are all that a logo needs.

## Read back (Q)
- `sys_ux_theme_asset`, `sys_ux_theme_m2m_asset`, `m2m_app_config_theme`, `sys_ux_theme`: stored as sent.
- `sys_attachment` `5b1b26ce83b0d310d6401665eeaad378`: `table_name` = `sys_ux_theme_asset`, `table_sys_id` = the asset, `content_type` = `image/svg+xml`, `size_bytes` 296, `size_compressed` 227, `compressed` = `true`, `state` = `available`, `chunk_size_bytes` 700000, `hash` set. Two `sys_attachment_doc` rows (`position` 0 length 16, `position` 1 length 292). These are the "attachment parts" that an update set XML must carry inside the `record_update` element of the asset.
- `sys_ux_page_registry.parent_app`: NOT sent, but stored as `c4b650c2c702201072b211d4d8c260a4` ("UXR Base Unified App", a `sys_ux_app` row) on both inserts. The before-insert business rule "Enforce default parent app on creation" (`350a519277231110c9d933c1fa5a9988`) sets it when the root macroponent extends "UXR Base Experience Shell UI" (`76a83a645b122010b913030a1d81c780`) and `parent_app` is empty. The rule runs on insert only, so a PATCH to empty stays.
- PATCH of `sys_ux_page_registry.root_macroponent` is refused (HTTP 403): business rule "Prevent app shell ui update", message `Cannot update field "App Shell UI" when "Admin panel" contains a UX App Configuration`.

## Deviations from the chapter
- 18.6.7 G1, logo paragraph: right about the two rows and the attachment. It must add WHERE a logo can show: only in an experience that resolves its theme from `m2m_app_config_theme`. That is an experience whose page is served with an empty parent app (see the UIBT-62 follow-up). In the test this was the Portal App Shell with `parent_app` empty. On the Workspace App Shell the logo never showed.
- 18.6.1 set A / 18.8: `sys_ux_page_registry.parent_app` is filled on a Table API insert when it is not sent. The chapter does not list this rule.
- New rule: the shell of an experience (`root_macroponent`) cannot be changed after the insert.
- Stock rows write `properties` with line breaks (`{\n"position": "header_logo"\n}`); other stock positions seen: `favicon`. Font assets use `{"font-style":..., "font-weight":...}`.

## Records left on the instance
Both experiences stay, with `parent_app` empty. `uibm-t63` shows inside the Unified Navigation frame; it is in no menu category (no `sys_ux_registry_m2m_category` row was written).

## sys_ids
theme `120f06e4e4ef4aae91ebbaf149a4e8cc`; asset `2a92e43516af47cf98a79380e9d55e07`; attachment `5b1b26ce83b0d310d6401665eeaad378`; m2m asset `db8bd82557b54fb0a286582996aa2907`.
Experience 1: app config `ee1ba14bb6554524a6ca53eaa0a96afd`; registry `342bad54122b4f559ac1c89c8e542fc3`; screen type `4bbdb477b18d4ba495ae2c3a9db7b69c`; route `92cf3fe34b114a52abb7b6cf7943531e`; screen `8b932fcbe4fc45128d2f1751c5ffb196`; page properties `f1f869c787b64df9ab539d00165b1c68`, `18f7b67b089b4d6eaa76c261abdd41f7`, `6ab443fda26d42a881190fd2d02e76dc`; theme link `32c9e2216c1246d7827426e712383d40`.
Experience 2: app config `be225497435940cb9df96d9d0d256dc0`; registry `227b79c1a5154798a346f39af72f6d76`; screen type `311a9a75ef274f17855b805ad350600d`; route `dc23073a66204b2f975aedd2e82af13a`; screen `a335296e523043c8ade0a4567c0c7abb`; theme link `0b8014005a4040ce90ed0c8aec9cd2ea`.

## Follow-up in batch H-shell-themes (2026-11-28, about 14:28 Denver time): what `m2m_app_config_theme.order` decides

A second theme row was put on "UIBM T63 Portal Experience" (app config `be225497435940cb9df96d9d0d256dc0`, empty `parent_app`): `sys_ux_theme` "UIBM H4 Second Theme" `43cb491a83741710d6401665eeaad3f8` (`parent` = Default, `theme` = `{"--now-color--primary-1":"10, 20, 200","--uibm-h4":"yes"}`) with the link `87cb491a83741710d6401665eeaad3ff`. Check: the theme request of `/now/uibm-t63p/home` (empty `sysparm_app_sys_id`).

| `order` of the T63 row | `order` of the H4 row | Theme request answer |
|---|---|---|
| 0 | (no row) | 100,433 bytes; `--now-color--primary-1:0, 130, 60`; radius 14px |
| 0 | 100 | the same: T63 only, no `--uibm-h4` |
| 100 | 0 | 100,276 bytes; `--now-color--primary-1:10, 20, 200`; `--uibm-h4:yes`; radius `0`; `--now-color--primary-0:221,237,233` (the Default value) |
| 0 | 0 | T63 (the older row) |
| 0 | -10 | H4 |
| 0 | 100 (final state) | T63 |

**The row with the lowest `order` gives the theme. The other row is not used at all: the two themes do not merge.** With H4 in front, the radius of T63 (14px) and its `--now-color--primary-0` were gone. This is the opposite direction of `m2m_theme_style.order` and the same direction as `m2m_app_theme.order`. No audience was set on the rows, so "lowest that applies to the user" is not tested. The row `0b8014005a4040ce90ed0c8aec9cd2ea` of this test is back at order 0; the page shows "UIBM T63 Theme" as before.
