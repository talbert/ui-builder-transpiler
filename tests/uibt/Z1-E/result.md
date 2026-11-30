# Z1-E: set E part 1 (workspace, 23 rows) as update set XML

**Status: PASS.** Letters I, Q, R, B ran. S, F, N not run. dev435256, UI Builder 30.1.12, batch Z1-templates, 2026-11-28 about 22:35 to 22:42 Denver time, user `admin`.

**Proven template file: `tests/uibt/Z1-E/out/uibm-z1e.xml`** (25 rows: the 23 rows of 18.6.5 part 1 plus the route ACL pair `now.uibm-z1e.*` / `canvas_user`).

## How the file was made
- `gen_z1e.py` reads the live Table API rows of UIBT-50 (`src.json`, now-sdk `-a pdi`) and clones them with `../_K-backlog2/klib.py` (new sys_ids in every field, also inside `unique_name`; names "UIBM T50" -> "UIBM Z1", path `uibm-t50` -> `uibm-z1e`).
- The record page is the clean Fluent-made "Record Default" (`ce5c008f81314acbadbdf0bf23551c2a`), as UIBT-50 copied it, not the T50 page that later tests changed.
- Later test edits reset to the 18.6.5 text: `chrome_toolbar` two items (`home`, `list`), `chrome_tab` one "New incident" entry, `view` = `workspace-<app config>`, no `actionConfigId` row.
- Every column of the read rows is written (`unique_name`, `required_translations`, `sys_domain`/`sys_domain_path`, all JSON). A commit applies no dictionary default and runs no business rule, so nothing is left for the instance to fill.
- The same run writes set E2 (`../Z1-E2/`); one id map covers both files (`ids.json`), so `listConfigId` here points at the E2 list menu config.

## I
Upload (`upload.do`), Preview: 0 rows in `sys_update_preview_problem`, Total 25, Collisions 0. Commit: "Succeeded in 2 Seconds". Retrieved set `0777e098e36dfe5a136026fe1b3e5782`, local set `07acf6de83f85710d6401665eeaad3b7`.

## Q
`readback.py out/uibm-z1e.xml rows-after-commit.json`: all 25 rows exist; **0 field differences** from the payload (JSON compared by value). Fields that a Table API insert fills and a commit would leave empty were all written in the file, so none is empty: `sys_ux_page_property.unique_name` (`global.<registry>.root.global.<name>`; empty on the `listConfigId`, `view` and `wbApplicabilityConfigId` rows, as in the source), `sys_ux_page_property.required_translations`, `sys_ux_macroponent.required_translations` (empty, as on the Fluent source page), `sys_ux_screen.required_translations` = `[ ]`, `sys_ux_page_registry.parent_app` = Unified Navigation app shell (the Table API rule "Enforce default parent app on creation" does not run on a commit; the file must hold it).

## R
- `/now/uibm-z1e/home`: shell title "UIBM Z1 Workspace", toolbar Home and List, "You don't have any dashboards yet".
- `/now/uibm-z1e/list`: tab "Lists" shows the category "UIBM Z1 E2 Incidents" with list "UIBM Z1 E2 Open" (137 rows). (The page first opened the tab "My Lists" from the user's last visit.)
- `/now/uibm-z1e/record/incident/0c67638008004b1ea9921d75c2d0e855`: record page with form, activity, attachments sidebar, Save. No console error.

## B
`/now/builder/ui/experience/282691306ed65b582631da78cae430a7`: no repair prompt; 4 pages (Dashboards Default /home/ Landing, List Page /list/, Record Default /record/{table}/{sysId}, Simple List /simplelist/{table}); Roles "canvas_user" (from the ACL pair). The record variant opened in the editor with no repair prompt (2 warnings, content tree, data resources). No Save. No `sys_uib_screen_test_values` row was written for the screen.

## Deviations from ch18 18.6.5
| Place | Chapter | Seen |
|---|---|---|
| 18.6.5 intro "The same rows can go into update set XML" | claim (G14: never imported) | True: 0 preview problems, runs, opens in UI Builder. |
| 18.6.5 part 3 "A `ux_route` ACL. `Workspace()` creates none." | missing item | The pair `now.<path>.*` + `canvas_user` in the same file commits with no elevated role; UI Builder then shows the role. |
| 18.6.5 `parent_app` | set A row 2 | On the XML path the file must hold `parent_app` = `c86a62e2c7022010099a308dc7c26022`; nothing fills it. |

## Records
App config `a1c4d36e974b883b6c0656072a8c0a43`; registry `282691306ed65b582631da78cae430a7` (path `uibm-z1e`); category m2m `30c1313a65962cbf84469c9eb51d2319`; record page `b5c4b1e58bc49509570a72dd0121a549`; route record `87637be7d708cd4c4f731ac493eb7c2a`, screen record `2d6466dffe49cceeb54a9d01051e93dc`; ACL `2daab71d5e43d11ff956b8e2ed2af2fe`, ACL role `122b49a0b5e05d6d83937b0896563eff`; all others in `out/uibm-z1e.manifest.json`. All stay in place, Global scope.
