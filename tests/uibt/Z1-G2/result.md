# Z1-G2: set G2 (shell theme) as update set XML

**Status: PASS** for G2 (letters I, Q, R; B does not apply: a theme has no UI Builder page). The G3 variant row in the same file was stored only (R for the variant not run). 2026-11-28, Denver time; the shell carried the test theme from about 22:45:25 to 22:45:46 (about 20 seconds) and is back on Coral.

**Proven template file: `tests/uibt/Z1-G2/out/uibm-z1g2.xml`** (10 rows), made by `gen_z1g2.py` with `../_K-backlog2/klib.py`:
1. `sys_ux_theme` "UIBM Z1 G2 Shell Theme" (`active` = `true`, `parent` and `theme` empty);
2. `sys_ux_style` "UIBM Z1 G2 Core Override" (`type` = `core`; header `20,110,60`, `--now-color--primary-1` = `30,160,90`, radius `12px`, marker hook `--uibm-probe` = `z1-g2-xml`);
3. `sys_ux_style` "UIBM Z1 G2 Variant" (`type` = `variant`, G3 shape, marker `--uibm-probe-variant`);
4. six `m2m_theme_style` rows: the four stock core styles at `order` 0, the core override at 100, the variant at 200;
5. `m2m_app_theme`: `ux_app` = `c86a62e2c7022010099a308dc7c26022`, `theme` = row 1, `order` = `-1`.
All rows carry `sys_domain` = `global`, `sys_domain_path` = `/` (the values of the stock rows).

## I
Preview 0 problems, commit "Succeeded". Retrieved set `9f64bb856f9293f897d28f3cb6b036d0`, local set `0cadbed2833c5710d6401665eeaad326`.

## Q
Read right after the commit: `m2m_app_theme` held Coral 0, Polaris 1 and our row at -1. After the restore, `readback.py` found 0 differences on the other 9 rows; the `m2m_app_theme` row is gone on purpose (see Restore).

## R (theme request of the shell and the shell HTML, as in UIBT-61)
| Moment (UTC) | Theme request answer | `resolvedThemeId` in the shell HTML |
|---|---|---|
| before, 05:44 | 530,562 bytes; `--now-color--primary-1` `0,128,163`; header `3,45,66`; radius `6px` | Coral `fad87d2ca304121029a4d1aed31e610f` |
| after the commit, 05:45:32 | 530,384 bytes; `30,160,90`; header `20,110,60`; radius `12px`; `--uibm-probe: z1-g2-xml` | `786d0413dbf0c911b8acf2bd09932773` (our theme) |
The workspace `/now/uibm-z1e/home` showed the green header. No login, no cache flush, no preference: the commit alone applied it.
The variant marker was not in the default answer (a variant applies only when a user picks it in Preferences > Theme; not done, to keep the shell change short).

## Restore (as UIBT-61 describes)
Table API `DELETE` of `m2m_app_theme` `174a691912cd3bd0bfd77de9bd91eed0` at 05:45:45 UTC (HTTP 204). No preference row was written in this run, so no preference had to be removed (admin holds only `glide.ui.polaris.theme.infodensity`). Check after a hard reload (Cmd+Shift+R) at 05:46:05 UTC: theme request 530,562 bytes, `0,128,163`, header `3,45,66`, radius `6px`; shell HTML `resolvedThemeId` = Coral; the page's computed `--now-color--primary-1` = `0,128,163`; `m2m_app_theme` holds the two stock rows with `sys_mod_count` 0.

## Deviations from ch18 18.6.7 G2
None. Rows 1 to 4 work as printed on the update set path. Test UIBT-61 had shown it for the Table API only.

## Records left (Global)
Theme `786d0413dbf0c911b8acf2bd09932773`, styles `76dd1e532292a8ea2f812d50e11ceb4a`, `7680e7da18db5071e7f6edd579a3417c`, links `b26f75a32dad455af6d6cc054eed0b44`, `415b290c810c4ebaf8a10581cec53206`, `a990cf0e42513f6eeee8d66c98f69d95`, `bfea3a18e91b0f05460e084da7510623`, `cab28e0942e3b22c2740ce476d766491`, `3ac33bd15f7fc8ffe70a0292ef9ff35d`. The theme applies nowhere (no `m2m_app_theme` row). The local update set still lists the deleted `m2m_app_theme` row.
