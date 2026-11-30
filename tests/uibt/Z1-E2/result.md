# Z1-E2: set E part 2 (list menu) as update set XML

**Status: PASS.** Letters I, Q, R ran (B through the Z1-E workspace). 2026-11-28 about 22:38 Denver time.

**Proven template file: `tests/uibt/Z1-E2/out/uibm-z1e2.xml`** (5 rows: `sys_ux_applicability`, `sys_ux_list_menu_config`, `sys_ux_list_category`, `sys_ux_list`, `sys_ux_applicability_m2m_list`). Row 6 of the part (`listConfigId`) is in `../Z1-E/out/uibm-z1e.xml`. Generator: `../Z1-E/gen_z1e.py` (source: the Table API rows of UIBT-51; the list without an audience row was left out, as 18.6.5 says to write one m2m row per list).

## I
Preview 0 problems, commit "Succeeded". Retrieved set `3839d2f98622765e38ca615f4ebb188f`, local set `6bcc7212833c5710d6401665eeaad36f`.

## Q
0 differences from the payload. Every field written from the Table API row, so the commit left nothing empty: `sys_ux_list` with all 81 columns (41 `hide_*`, `hide_checkbox_hover` = `true`, `hide_drag_and_drop` = `true`, `live_updates` = `off`, `max_characters` = `4000`, `enable_column_calculations` = `true`), `sys_ux_applicability.role_names` = `itil,admin`, `sys_ux_applicability.api_name` = `global.UIBM Z1 E2 Audience`.
**`api_name` is stored when the file holds it**: the query `api_name=global.UIBM Z1 E2 Audience` finds the row `1ebc51842093bc388a61bb7344827780`, and `nameSTARTSWITHUIBM Z1^api_nameISEMPTY` finds none.

## R
`/now/uibm-z1e/list`, tab "Lists": category "UIBM Z1 E2 Incidents" > "UIBM Z1 E2 Open" opens the incident list (137 rows, `active=true^EQ`). Only `admin` was used.

## Deviations from ch18 18.6.5 part 2
| Place | Chapter | Seen |
|---|---|---|
| Note 1 "neither an install nor a commit stores it (test UIBT-226) ... Only a Table API insert stores it" | `api_name` not stored on commit | Wrong when the file has an `api_name` element: the commit stores the value. UIBT-104 (shown, not stored) had no element. Write it in the file. |
| Part 2 table | works through the Table API | Works as update set XML too. |

## Records
Audience `1ebc51842093bc388a61bb7344827780`; list menu config `04a7acdb56c61ed73e40c9e0333909f4`; category `7d1ffe8aa2cd09c84498a373e472e864`; list `ef57c4ad60cdbacd6351809307603c5b`; m2m `b4e77f197d3ddbf7b4a70e0cf9785c0d`. All stay, Global.
