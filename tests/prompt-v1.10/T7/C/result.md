# T7 path C (Fluent), result

**Status: PASS** (pre-flight, I, Q, R, B pass; S not run; N not run)

Tester run 2026-12-24, 23:08 to 23:34 Denver time. dev435256, UI Builder 30.1.12, now-sdk 4.14.3 (project), always with `-a pdi`.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` and `sys_scope`: empty (scope and name free). Path `uibm-k7`: empty. ACL `x.906694.uibm-k7.*`: empty. `itil` = `282bf1fac6112285017366cb5f867469`. Company code 906694. Log: `tester/preflight.log`. |
| I | PASS | `npm install`; `npm run new-scope-id`: `228a71c8c6e652da3078b4b612cdee1a`; build "completed successfully", no ERROR, no delete, 32 files (answer: 32). `check_page.py --copied 13d11c76...`: RESULT clean. Install 23:12: "Installation completed", rollback context `3d2d787a831ddb50d6401665eeaad39c`. |
| Q | PASS | syslog "Duplicate entry": empty (the first try of this read had a connect timeout; the second try worked). `sys_metadata` in the scope: 32 rows. `verify_readback.py dist/built-records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, role by name, the answer says it is normal), RESULT clean. |
| R | PASS | `/x/906694/uibm-k7/home`: "You don't have any dashboards yet". `/list`: opened on the tab "My Lists" with a list the admin user owns; after a click on "Lists": "UIBM K7 Incidents" > "UIBM K7 Active incidents", columns Number, Short description, Priority, State, 258 rows (a read of `active=true` a few minutes later gave 259; other testers were making incidents). A real click on INC0010834 opened `/x/906694/uibm-k7/record/incident/807e70fe831ddb50d6401665eeaad3c3` in a tab, with the full form and Save. No "+" in the tab bar. Workspaces menu: not there on the first try, there after a reload (the answer says "If not, reload"). Console: see below. |
| B | PASS | The address that the answer's script printed (`.../dc717e0ab9cb40218551e8a47352af04/df907c3346964bbdaa396eddd40d4fc7/91ce58b9ba24413cb442c1a447699567`) opened "Record Default (Record Default)" within 30 s: overlays, body, data resources in the tree, no repair prompt, 2 warnings. Banner "Different application scope. The page is in UIBM K7 Fluent." Not saved. |
| S | not run | |
| N | not run | The access check of the answer needs impersonation. |

Console: one uncaught exception in `ui-core-bundle.jsdbx` (`handshake`) on the first load just after the install. It did not come back on three later loads (home, list, record). Platform script, not the page.

One of my clicks landed on the lower edge of a number cell and only focused the cell. A click on the number itself opened the record. Tester error, no fault.

## The answer's untested points and how they came out
- `tables: []` on install: works. `chrome_tab.newTabMenu` is `[]`, the tab bar has no "+".
- No `unique_name` / `api_name` in the build: no effect seen.

## Hand fixes
None.

## Prompt problems found
1. Small (also in v1.8 and v1.9): the run-time check says "The menu shows UIBM K7 Incidents". When the user owns a list, the page opens on "My Lists"; the check should say to click "Lists".
2. Small (also in v1.9): `cd` and `T=` in APPLY_STEPS hold the generator's own folders. They do not exist for the user; I used the run folder and `prompt/tools`.

## Records left
App "UIBM K7 Fluent" `228a71c8c6e652da3078b4b612cdee1a` (32 rows): registry `dc717e0ab9cb40218551e8a47352af04`, record page `13d11c7691a347ab8011ab442230b60d`. Test incident INC0010834 "UIBM K7 list check" (made by Table API, not changed later). `node_modules/` deleted.
