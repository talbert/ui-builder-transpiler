# UIBT-61 Whole shell theme (set G2)

Status: **PARTIAL** (rows 1 to 3 only, Q; R not run on purpose; I not run)

Written (Table API, 201): `sys_ux_theme` "UIBM T61 Shell Theme" `26ade7a0767644bcb72483114e046833` (no `parent`, no `theme`), the variant style of UIBT-60 linked with `m2m_theme_style` order 100, and four `m2m_theme_style` rows at order 0 to the stock core styles (Colors, Typography, Shape and Form, Imagery).
NOT written: row 4 (`sys_properties` `glide.ui.polaris.theme.custom`) and no `m2m_app_theme` row. So the theme is applied nowhere.

Note from UIBT-62: on this instance `m2m_app_theme` has two rows for the Unified Navigation app shell (Coral order 0, Polaris order 1) and the runtime page reports `resolvedThemeId` = Coral. So a G2 theme would need an `m2m_app_theme` row, not only the property (as ch11 says for a non-empty table).

## Run of batch H-shell-themes (2026-11-28, about 14:24 to 14:32 Denver time)

Status: **PASS** (Q, R). I not run. The owner allowed a change of the shell look for this run. State before: `state-before.json`. Bodies: `records-H.json`. Image: `images/req-ch11-10.jpg`.

The theme "UIBM T61 Shell Theme" got one more core style, "UIBM T61 Core Override" (`m2m_theme_style.order` = 100), so that the theme is easy to see: header `120,20,110`, `--now-color--primary-1` = `200,30,120`, button radius 14px, and a marker hook `--uibm-probe`. A custom hook name is served as it is.

Each step changed one thing. The check was the shell HTML (`/now/nav/ui/classic/params/target/...`) and the answer of the theme request `/$uxappimmutables.do?sysparm_request_type=ux_theme&sysparm_app_config_sys_id=e42a5af4c700201072b211d4d8c2607c&sysparm_app_sys_id=c86a62e2c7022010099a308dc7c26022&sysparm_page_registry=a84adaf4c700201072b211d4d8c260b7&uxpcb=<key>&deviceAdaptiveStyles=true`.

| Step | Only change | Theme request answer | Theme id in the shell HTML |
|---|---|---|---|
| 0 | none (state before) | 530,562 bytes; `--now-color--primary-1:0,128,163`; header `3,45,66`; radius `6px` | Coral |
| 1 | `sys_properties` `glide.ui.polaris.theme.custom` = our theme (the two stock `m2m_app_theme` rows stay) | the same as step 0 | Coral |
| 2 | property deleted; `sys_user_preference` `glide.ui.polaris.theme` = our theme for admin, written by Table API; theme not published | the same as step 0 | Coral |
| 3 | preference deleted; `m2m_app_theme` row for our theme, `order` = 2 (after Coral 0 and Polaris 1) | the same as step 0 | Coral |
| 4 | step 3 plus the preference by Table API again | the same as step 0 | Coral |
| 5 | preference deleted; `m2m_app_theme.order` = 0 (a tie with Coral) | 530,526 bytes; `--now-color--primary-1:200,30,120`; header `120,20,110`; radius `14px`; `--uibm-probe:t61-core` | UIBM T61 Shell Theme |
| 6 | `m2m_app_theme.order` = -1 | the same as step 5 | UIBM T61 Shell Theme |
| 7 | order back to 2, but the theme chosen in Preferences > Theme (the dialog wrote the preference) | our theme (with the variant of UIBT-60) | UIBM T61 Shell Theme |

What this proves:
- **What is needed:** one `m2m_app_theme` row (`ux_app` = the Unified Navigation app shell, `theme`, `order`). Nothing else. No property and no preference.
- **The property** `glide.ui.polaris.theme.custom` has no effect while `m2m_app_theme` has rows. This confirms 11.13.11. The case "table empty" was NOT tested, because that needs a delete of the stock rows.
- **`m2m_app_theme.order`:** the lowest value is the default theme for every user with no preference. It is also the order of the tiles in Preferences > Theme (seen: Coral 0, Polaris 1, T61 2, B119 3; and T61 first at -1). At a tie of 0 with Coral, our newer row won. Do not rely on the tie.
- **The preference** `glide.ui.polaris.theme` beats `order`, but only for a published theme (step 2 against step 7).
- **A preference row written by the Table API is not read by the running session.** Steps 2 and 4 had no effect. Later a PATCH of the existing row from B119 to T61 also had no effect. A choice in the dialog works at once. So the session keeps the preference in a cache. A new login was not tried (not allowed).
- **No new login, no hard reload, no cache flush.** The answer of the theme request changed with the next request after the PATCH of `m2m_app_theme`. An open tab keeps its look until its next navigation or reload. A normal navigation was enough (image `req-ch11-10.jpg`).
- The cache key `uxpcb` in the theme link was different on every fetch of the shell HTML, also with no change.
- The whole shell changed: header, classic list buttons (the "New" button turned magenta), and every experience with this parent app (`/now/uibm-t50/home` showed the same theme).

Restore: both `m2m_app_theme` rows of this batch deleted, Coral chosen in the dialog, then the two preference rows of admin deleted. Check after a hard reload (Cmd+Shift+R): header `3,45,66`, `--now-color--primary-1` = `0,128,163`, radius `6px`; theme request 530,562 bytes, the same as before. `m2m_app_theme` holds the two stock rows with `sys_mod_count` 0.

sys_ids of this run: core style `6e1b0d5683741710d6401665eeaad33f`; its link `221b0d5683741710d6401665eeaad347`. Deleted again: property `261b895683741710d6401665eeaad38f`; `m2m_app_theme` `062b819683741710d6401665eeaad397`; preference rows.
