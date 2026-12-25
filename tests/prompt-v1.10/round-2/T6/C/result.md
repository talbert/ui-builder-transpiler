# T6 path C (Fluent), round 2, result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix. One note on B.

Tester run 2026-12-25, 00:56 to 01:16 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 in the project.

## Pre-flight (answer steps 0 and 1)

`npm install` had no error. As printed, each with `-a pdi`: `sys_app` and `sys_scope` for `x_906694_uibm_l6` / "UIBM L6 Fluent" both empty; company code 906694; path `uibm-l6` 0 rows; ACL `x.906694.uibm-l6.*` 0 rows; `itil` one row.

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | `new-scope-id` gave `91a0f893234be9324210b378932b3c3d`. Build: "Build completed successfully", no ERROR, "the install deletes nothing", 16 files, `check_page.py` 0/0/0 clean. `npx now-sdk install -a pdi`: "Installation completed" (00:59:38 to 00:59:47 Denver), rollback context `d5b5d1be83511f50d6401665eeaad300`. syslog "Duplicate entry": 0 rows. `sys_metadata` of the app: 16 rows, as the answer says. |
| Q | PASS | 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the role row is `e25da0277abe4adcb455e603e735a23e`, role `itil`), RESULT clean. The answer said V02 is normal. |
| R | PASS | `/x/906694/uibm-l6/home`: first load good within 10 s. Tabs Overview (selected) and Details, both switched with real clicks and with keys (arrow, then Enter). "Overview text" shows. Details shows "Active incidents: 270"; the live count at 01:10:35 was 270, and the incident list also said 270. No console error. |
| B | PASS (note) | Home editor: the first open was still "Loading..." after 28 s; the second open was complete within 30 s, with no console error. The answer names this reload. Banner "Different application scope. The page is in UIBM L6 Fluent." Tree: Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. Sub-page: opened first time, Heading 1 and Aggregation Query 1, canvas "Active incidents: 273". No repair prompt. Save disabled, never pressed. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `x.906694.uibm-l6.*` `06ba8630c66344bdad9bc86e51e35543`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

The cause of the slow first open is not proved. Other testers used the instance at the same time, and the same page opened well on the next load.

## Load timing and the count
Before the click: 0 `/api/now/v1/batch` calls and "Active incidents" not in the page. First click on Details: 1 call, HTTP 200. Overview, then Details again: no new call. The number comes from Aggregation Query, so it has no limit of 1000.

## Hand fixes
None. The second load of the editor is a step that the answer names.

## Prompt problems found
T6-1 of `../A/result.md` (the combination can be marked as tested) applies here too. Nothing else.

## Records left on the instance
App `91a0f893234be9324210b378932b3c3d` "UIBM L6 Fluent" (16 rows), rollback context `d5b5d1be83511f50d6401665eeaad300`. No incident made or changed. Added in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `readback/`, `readback.sh`, `package-lock.json`, the real `scopeId`. `node_modules` deleted.
