# UIBT-F1: experience settings Save over a theme link

**Status: PASS. The theme link is NOT lost.** Letters Q, S (settings page). dev435256, UI Builder 30.1.12, user `admin`, 2026-11-28 about 17:20 to 18:00 Denver (2026-11-29 00:20 to 01:00 UTC). Batch S-web-tests.

Experience "UIBM TW10" (`uibm-tw10`, app config `20d542de262649dfa8560ab14de94726`, written by Table API, never saved in the settings page before). It had no `m2m_app_config_theme` row. One row was inserted by Table API with a theme: `0d77fd9683305710d6401665eeaad3f6`, `theme` = `b799392b60c34139843b4a5d3e117e61` ("UIBM T62 Theme"), `order` 0 (`records.json`). The field that links the row to the experience is **`ux_app_configuration`**, not `app_config`.

Settings page `/now/builder/ui/experience-settings/<registry>`: the section "Branding and theming" says "The parent application, Unified Navigation app shell, sets the theme for this experience" and has only a "Theme Builder" button, no theme picker.

| Step | `sys_ux_page_property` | `m2m_app_config_theme` |
|---|---|---|
| tick Auto-dismiss for Info, Save ("All changes saved"), 00:39:33 UTC | 3 new rows (`alert_auto_dismiss_config`, `auto_expand_now_alert_message`, `globalSearchDataConfigId`); `chrome_header` and `chrome_footer` `sys_mod_count` 0 to 1 | **the same row**, same sys_id, `theme` still set, `sys_mod_count` 0; no delete, no new row |
| untick it, Save, 00:39:54 UTC | `alert_auto_dismiss_config` `sys_mod_count` 1 | the same row, unchanged |

`sys_update_xml` has one entry for the row (the insert) and no DELETE.

So the Save rewrites the row only when the row has an empty `theme` (sweep B1-16). A row with a theme is left alone. A second experience, "UIBM S-F3", also got a theme row (`a837719683305710d6401665eeaad3dc`), but its Save did not run: it has no landing page, the Landing path is empty, and the Save button there was not reached.

Notes on the page: the Save button is a `now-button` at the end of the page, with the state text "Unsaved changes" / "All changes saved". A change in the Description field alone did not make it show in my run; a tick did.

| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch03 3.15, ch09 9.3.1, ch18 B1-16: "Every settings Save deletes the `m2m_app_config_theme` row and inserts one with an empty `theme`." | True only for a row with an empty `theme`. A row that links a theme survives the Save unchanged. | yes (one experience, Workspace App Shell, two saves) |
