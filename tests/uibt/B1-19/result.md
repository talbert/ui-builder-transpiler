# B1-19 Theme merge: two styles set the same hook

Status: **PASS** (Q, R). I not run. Run: 2026-11-28, about 14:27 to 14:30 Denver time, batch H-shell-themes. Bodies: `records.json`. Image: `images/req-ch11-12.jpg`.

## Rows
`sys_ux_theme` "UIBM B119 Merge Theme" (no `parent`, empty `theme`), four `m2m_theme_style` rows at order 0 to the stock Polaris core styles, and two own core styles:
- "UIBM B119 Style A": header `0,120,60` (green), `--uibm-merge` = `A`, `--uibm-only-a` = `a`.
- "UIBM B119 Style B": header `200,90,0` (orange), `--uibm-merge` = `B`, `--uibm-only-b` = `b`.
The theme was published with an `m2m_app_theme` row (order 3) and chosen in Preferences > Theme.

## Result: `m2m_theme_style.order`
| Order of A | Order of B | Header in the theme request | `--uibm-merge` |
|---|---|---|---|
| 0 | 100 | `200,90,0` | B |
| 100 | 0 | `0,120,60` | A |
| 100 | 100 | `200,90,0` | B |
| 0 | 0 | `200,90,0` | B |
| -5 | 100 | `200,90,0` | B |
| 100 | 0 (final state) | `0,120,60` | A |

- **The highest `order` wins for the same hook.** The swap proves it. Negative values are allowed.
- The styles merge hook by hook: `--uibm-only-a` and `--uibm-only-b` were both in the answer in every row.
- With A and B both at order 0 the header had the value of B, not a stock value. So here an own style also won a tie with the stock styles at order 0. Do not rely on it; give an override a higher order.
- At a tie, B won both times. B has the newer link row. One sample; do not rely on it.
- The change shows in the next theme request, with no reload of anything else.

## Result: an experience inside the shell with its own `m2m_app_config_theme` row
"UIBM T50 Workspace" (`parent_app` = Unified Navigation app shell) has had the row to "UIBM T62 Theme" since test UIBT-62. With B119 as the shell theme, `/now/uibm-t50/home` asked for the theme with `sysparm_app_config_sys_id=62d9c4021ce34ba6aed77d3b4a37052f&sysparm_app_sys_id=c86a62e2c7022010099a308dc7c26022` and got the B119 CSS (header `0,120,60`, `--uibm-merge` = `A`, `--now-color--primary-1` = `79,82,189`). No value of "UIBM T62 Theme" (`200, 30, 120`, 14px) was in it. After the restore the same page got Coral. **The parent app's theme wins, whatever the shell theme is.** The two themes do not merge.

## Records
Theme `499b811a83741710d6401665eeaad3ba`; style A `c59b811a83741710d6401665eeaad354`; style B `019b811a83741710d6401665eeaad35b`; link A `119bc11a83741710d6401665eeaad306` (final order 100); link B `959bc11a83741710d6401665eeaad319` (final order 0); stock links `899b811a...`, `8d9b811a...`, `159b811a...`, `d19b811a...`. The `m2m_app_theme` row `559bc11a83741710d6401665eeaad320` was deleted at the end, so the theme is applied nowhere now.
