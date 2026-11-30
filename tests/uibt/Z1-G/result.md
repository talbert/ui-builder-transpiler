# Z1-G: set G (G1 app config theme, G2 shell theme, G3 variant) as Fluent `Record()` rows

**Status: PASS for G1 and G2; PARTIAL for G3** (rows stored, runtime not checked). Letters F, Q, R; B for the G1 experience. 2026-11-28 about 22:49 to 22:52 Denver time.

**Proven template files:** `tests/uibt/Z1-G/src-install-1.now.ts` (with the G2 `m2m_app_theme` row: the theme is applied) and `src-install-2.now.ts` (that one `Record()` removed: the install deletes the row, Coral is back). The G part starts at the comment "set G1 test experience". Same project and generator as `../Z1-F/`.

## Rows
- G1: a test experience on the Portal App Shell (Deprecated) `b66bf1075b31101016fd7c1bf481c7a7` with `parent_app` left out (app config, registry path `uibm-z1g1`, screen type, home route, screen, a one-heading page copied from UIBT-63), `sys_ux_theme` "UIBM Z1 G1 Theme" (`parent` = Default `a309795273230010fd843c78caf6a724`, flat `theme` JSON, `--now-color--primary-1` = `140, 40, 160`, radius `18px`, marker `--uibm-probe-g1`), `m2m_app_config_theme` (`order` 0).
- G2: `sys_ux_theme` "UIBM Z1 G2F Shell Theme", core style (header `150,70,10`, primary-1 `200,110,20`, radius `16px`, `--uibm-probe` = `z1-g2-fluent`), four stock core links at 0, the core link at 100, `m2m_app_theme` (Unified Navigation app shell, `order` -1).
- G3: `sys_ux_style` "UIBM Z1 G3F Variant" (`type` variant) + `m2m_theme_style` to the G2 theme at 200.

## Q
0 differences between the built files and the rows. The install left `sys_ux_page_registry.parent_app` empty (no rule runs), which is exactly what G1 needs.

## R
- G1: `/x/906694/uibm-z1g1/home` is served alone (no Unified Navigation frame), heading "UIBM Z1 G1 themed page". The theme link has an empty `sysparm_app_sys_id`. Computed on the page: `--now-color--primary-1` = `140, 40, 160`, `--now-button--border-radius` = `18px`, `--uibm-probe-g1` = `z1-g1-fluent`. No PATCH was needed (the Table API path of UIBT-63 needed a PATCH of `parent_app`).
- G2, install 1 (ended 05:49:21 UTC = 22:49:21 Denver): theme request at 05:49:29 UTC: 530,528 bytes, `200,110,20`, header `150,70,10`, radius `16px`, `--uibm-probe: z1-g2-fluent`; shell `resolvedThemeId` = `883e1fc37249ccbb123bdbb85bbd1cbc` (our theme).
- G3: not checked at runtime. A variant applies only by a choice in Preferences > Theme (user menu), which this run did not open, to keep the shell change short and to stay out of the user menu. The rows are stored.

## Restore of the shell
Install 2 (05:49:41 to 05:49:48 UTC) with the `m2m_app_theme` `Record()` removed. The build wrote `dist/app/author_elective_update/m2m_app_theme_0738480fe0973d36d978636e26f370cb.xml`; the install deleted the row and wrote `sys_metadata_delete` `1102b24d6ecb493ba1bcb5ccd48e52f9`. Check after a hard reload at 05:50:07 UTC: theme request 530,562 bytes, `0,128,163`, header `3,45,66`, radius `6px`, `resolvedThemeId` = Coral; `m2m_app_theme` = the two stock rows, `sys_mod_count` 0. The shell carried the Fluent theme for about 30 seconds (22:49:21 to 22:49:48 Denver).

## B
`/now/builder/ui/experience/ac1699e0efdc2e98b9f7863d1470cae1` ("UIBM Z1G1 Portal Experience"): no repair prompt; URL `/x/906694/uibm-z1g1/`, scope "UIBM Z1 Fluent", app shell "Portal App Shell (Deprecated)", Roles "No roles found", one page "UIBM Z1G1 Home" (/home/, Landing).

## Deviations from ch18 18.6.7
| Place | Chapter | Seen |
|---|---|---|
| G1 "Where G1 has an effect": G1 shows only with an empty `parent_app` (Table API: by a PATCH after the insert) | rule | Confirmed. On the Fluent path the install leaves `parent_app` empty, so a Portal App Shell experience shows G1 right after the install. |
| G2 rows 1 to 4 | Table API proof (UIBT-61) | Confirmed for Fluent: `m2m_app_theme` in a scoped app applies the theme to the whole shell at once; removing the `Record()` restores the old default at the next install. |
| G3 | two rows are enough (UIBT-60) | Rows stored; runtime not re-tested. |

## Records (scope `x_906694_uibm_z1`)
G1: app config `b43c2ca09453e4ddd730a2e756630b4f`, registry `ac1699e0efdc2e98b9f7863d1470cae1`, page `ace78b2ffb50c77717a99d2ef4a47f86`, theme `e144f8058b8484d46760d7662eb1a278`, link `720319d629ed6033a4349b94fcdbd46e`. G2: theme `883e1fc37249ccbb123bdbb85bbd1cbc`, core style `fc4d507cc5117fdbf93efac06c4dd9d3`, links in `tests/uibt/fluent-z1/ids.json`; `m2m_app_theme` `0738480fe0973d36d978636e26f370cb` deleted. G3: variant `506c41606b5242c75eefd726ae07ed9d`, link `3390cd8d83bf2caedf48e69bedcfb75f`.
