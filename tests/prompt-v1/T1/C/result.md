# T1/C result: UIBM P1 Hello, path C (Fluent)

**Status: PASS** (I, Q, R, B pass; S not run; N not run). dev435256, UI Builder 30.1.12, SDK 4.14.3 (project), 2026-11-29 about 10:30 to 10:55 Denver time. Applied exactly as `answer.md` says (alias `pdi`). No hand fix.

| Letter | Status | What I saw |
|---|---|---|
| I | PASS | Pre-flight: company code 906694; scope `x_906694_uibm_p1` free; path `uibm-p1` free at the time of the first query (path A was committed before this install, so the A row was there at install time). `npm run new-scope-id` -> "scopeId is already set"; `npm install` (exit 0; npm warns that it did not run install scripts of `@parcel/watcher`, harmless); `npx now-sdk build -a pdi` -> "Build completed successfully", `grep ERROR build.log` empty; `dist/app/author_elective_update/` does not exist; `npx now-sdk install -a pdi` -> "Installation completed", rollback context `7a40696a83fc9710d6401665eeaad34c`. `syslog` "Duplicate entry" in the last 30 minutes: none. `sys_metadata` of the scope: 13 rows. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 1 note (role row under the `Acl()` sys_id `52362bc98ffc47f5837f4aec77ff25fa`, expected). |
| R | PASS | `/x/906694/uibm-p1/home`: H1 "Hello from P1". The resource URLs name the path C page (`b6283e35...`) and registry, not the Global ones. No console error. |
| B | PASS | Experience page shows URL path `/x/906694/uibm-p1/`, scope "UIBM P1 Fluent". Editor opens with no repair prompt, banner "Different application scope. The page is in UIBM P1 Fluent." with "Edit in original scope"; tree Body > Heading 1; stage "Hello from P1". |
| S | NOT RUN | The page is read-only outside its scope; Save needs "Edit in original scope" or a switch of the current application, which the test rules forbid. |
| N | NOT RUN | Needs a login as a user without `itil`; not done. |

## Hand fixes
None.

## Deviations and notes
- Answer says the experience "may show Roles: No roles found" for an x_ scope (ACC-014). For T2/C the experience page showed **Roles "itil"** (same generator output, so T1/C is expected to be the same). The prompt statement looks out of date.
- Same `path` as T1/A, no clash at runtime (see `../../results-T1-T3.md`).
- Tester files left in the run folder: `../npm-install.log` (this folder's parent `C/`), `project/build.log`, `project/install.log`, `project/node_modules/`, `project/dist/` (the last two are in `.gitignore`).

## sys_ids created
| Table | sys_id |
|---|---|
| `sys_app` / scope `x_906694_uibm_p1` | `17735374217a2fd711556425e3a876d6` |
| `sys_ux_app_config` | `2c3ac1da609f44fca4af51329662c196` |
| `sys_ux_page_registry` | `bffb937e20cb45d6a5bf37ad4cdaf477` |
| `sys_ux_page_property` | `0c40483223104761b4193bc69b7564a0`, `91dd893e8e8c4c72bef4c9b1a21828c8` |
| `sys_ux_screen_type` | `d56937dd57b145ea913d213e970708b7` |
| `sys_ux_app_route` | `526d9efbd4c047e09c5bbc47167dbc0a` |
| `sys_ux_macroponent` | `b6283e35fdbf42fbbd31725372f0373e` |
| `sys_ux_screen` | `734e4ad33e5545bba4dc756a6c1a8c4e` |
| `sys_uib_screen_test_values` | `ff296aed962a40dca427ac2cfc10e069` |
| `sys_security_acl` | `de77f80de0b747478e521bf0bb40e5e5` (`x.906694.uibm-p1.*`) |
| `sys_security_acl_role` | `52362bc98ffc47f5837f4aec77ff25fa` (made by `Acl()`) |
| `sys_rollback_context` | `7a40696a83fc9710d6401665eeaad34c` |
