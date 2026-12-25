# T6 path C (Fluent), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N: admin reads only). No hand fix.

Tester run 2026-12-24, 23:07 to 23:27 Denver. dev435256, UI Builder 30.1.12, admin. now-sdk 4.14.3 in the project.

## Pre-flight (answer steps 1 to 3)

`npm install` had no error. As printed, each with `-a pdi`: `sys_app` and `sys_scope` for `x_906694_uibm_k6` / "UIBM K6 Fluent" both empty; path `uibm-k6` 0 rows; ACL `x.906694.uibm-k6.*` 0 rows; `itil` one row; company code 906694.

## Checks

| Letter | Status | Note |
|---|---|---|
| I | PASS | `new-scope-id` gave `3b1492c49bae36c33f0724157b9b16fa`. Build: "Build completed successfully", no ERROR, "the install deletes nothing", 16 files, `check_page.py` 0/0/0 clean. `npx now-sdk install -a pdi`: "Installation completed" (23:11:15 to 23:11:28 Denver), rollback context `6aecf83a831ddb50d6401665eeaad345`. syslog "Duplicate entry": 0 rows. `sys_metadata` of the app: 16 rows, as the answer says. |
| Q | PASS | 9 commands, all `-a pdi`; `verify_readback.py`: 0 errors, 0 warnings, 1 note V02 (the role row is `fb6433f912044f23bbb1ec5f97fb866d`, role `itil`), RESULT clean. The answer said V02 would show. |
| R | PASS | `/x/906694/uibm-k6/home`: first load good within 10 s. Tabs Overview (selected) and Details, both switched with real clicks. "Overview text" shows. Details shows "Active incidents: 258"; live count at 23:20:50 was 258. No console error. |
| B | PASS | Both editor URLs opened first time, no repair prompt. Banner "Different application scope. The page is in UIBM K6 Fluent." Home tree: Tabs 1 > Container 1 > Stylized text 1, Container 2 > Viewport 1. Sub-page: Heading 1, Look Up Records 1, canvas "Active incidents: 258". Save disabled, never pressed. |
| S | not run | Read only by the rules of this round. |
| N | admin reads only | ACL `x.906694.uibm-k6.*` `77bf3b5cc3a8450b97e73bdb2c43c141`: active, read, allow, admin_overrides true, advanced false; one role row, `itil`. Impersonation: not run. |

## Load timing and the count
Before the click: 0 `/api/now/v1/batch` calls and "Active incidents" not in the page. First click on Details: 1 call. Overview, then Details again: no new call. The number stops at 1000 (`limit` 1000); the answer says so.

## Hand fixes
None. I used the real path of the prompt's tools in place of `../../../prompt/tools/`; the answer says to change it when the project is moved.

## Prompt problems found
T6-2 and T6-3 of `../A/result.md` (the limit of 1000 is called "not tested"; no full input form for Aggregation Query) apply here too. Nothing else.

## Records left on the instance
App `3b1492c49bae36c33f0724157b9b16fa` "UIBM K6 Fluent" (16 rows), rollback context `6aecf83a831ddb50d6401665eeaad345`. No incident made or changed. Added in `project/`: `build.log`, `install.log`, `dist/`, `target/`, `readback/`, `readback.sh`, `package-lock.json`, the real `scopeId`. `node_modules` deleted.
