# UIBT-60 Variant added to the theme of the shell (set G3)

Status: **PARTIAL** (rows only, Q; R not run on purpose; I not run)

The batch rules forbid a change of the shell theme for all users. So the variant style was NOT linked to the stock theme `31bf91ae07203010e03948f78ad30095` or to "Coral". It is linked to our own unused theme of UIBT-61.

Written (Table API, 201): `sys_ux_style` "UIBM T60 Variant" (`type` = `variant`, `style` = the JSON of 18.6.7 G2 with `isDark` as the string `"false"`) `49244ef422744cf3bae785b9e8b37149`; `m2m_theme_style` `03effc36f0f14835ab31c806a61ed2a3` (`theme` = `26ade7a0767644bcb72483114e046833`, `order` = 100). Rows read back as sent (`records-readback.json`). Whether the variant shows in the theme preferences is NOT tested.

## Run of batch H-shell-themes (2026-11-28, about 14:26 Denver time)

Status: **PASS** (R). No new row. Image: `images/req-ch11-11.jpg`.

The theme "UIBM T61 Shell Theme" was published to the Unified Navigation shell with an `m2m_app_theme` row (see `../UIBT-61/result.md`). The variant "UIBM T60 Variant" was already linked to it (`m2m_theme_style.order` = 100, `sys_ux_style.type` = `variant`).

- User menu > Preferences > Theme shows a tile "UIBM T61 Shell Theme" with two round swatches: "Default" and "UIBM T60 Variant" (the tooltip is `sys_ux_style.name`).
- A click on the variant applied it at once, with no reload. The dialog wrote two `sys_user_preference` rows for admin: `glide.ui.polaris.theme` = `26ade7a0767644bcb72483114e046833` (the theme) and `glide.ui.polaris.theme.variant` = `49244ef422744cf3bae785b9e8b37149` (the style). Type `string`. On each later choice the dialog deleted both rows and inserted new ones; with a default variant the variant row has an empty value.
- Computed values with the variant: `--now-color_brand--primary` = `0,53,168`, `--now-color_brand--neutral` = `0,177,46` (text turned green), and `--now-color--primary-0` = `189,202,232`, `-1` = `0,53,168`, `-2` = `0,36,113`, `-3` = `0,19,59`. So the `base` seed `--now-color--primary` of the style JSON is turned into the numbered shades on the server. Shape (c) of 11.13.4 works.
- The variant beat the core style "UIBM T61 Core Override" for `--now-color--primary-1` (both links have order 100). Hooks that only the core style sets stayed (header `120,20,110`, radius 14px).
- The theme request has the same URL for every variant. The server reads the preference and answers with the merged CSS (528,308 bytes with the variant, 530,526 without).
- A theme with core styles only ("UIBM B119 Merge Theme") still got a tile with one swatch, and the Theme tab stayed, because four themes were published.

The variant was added to our own published theme, not to Coral or Polaris, so no stock row was touched. Restore: see `../UIBT-61/result.md`.
