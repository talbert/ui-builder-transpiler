# T7 path C (Fluent), result

Tester run 2026-11-29, about 10:35 to 10:45 Denver. dev435256, UI Builder 30.1.12 (store app list), now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install`, `now-sdk build` (no ERROR, no `author_elective_update`, registry row in the package), `now-sdk install` "Installation completed". No hand fix. |
| Q | PASS | No `records.json` for this run; checked by the answer's queries. 32 `sys_metadata` rows in the scope, no "Duplicate entry" in `syslog`. |
| R | PASS | Workspace opens, list shows active incidents, row click opens the record page. |
| B | PASS (read-only) | Record page opens in the editor, no repair prompt, 2 warnings (the same as every `Workspace()` record page). |
| S | not run | S ran on one run per path; for path C a Save needs "Edit in original scope", which changes the session's current application (forbidden by the brief). |
| N | not run | not asked for T7. |

## User steps required by the answer
None besides `npm install` (allowed). The answer's checks say `-a <alias>`; I used `pdi`.

## Hand fixes needed
None.

## What I saw
- Pre-flight: UI Builder 30.1.12; no registry with path `uibm-p7*`; company code 906694; no app `x_906694_uibm_p7`.
- Build: "Build completed successfully", no ERROR line. `dist/app/update` holds 32 files (sys_app, 2 sys_module, ACL + role, app config, 4 routes, 4 screen types, 4 screens, 7 page properties, record page, registry, Workspaces menu row, audience, list menu config, category, list, list audience link).
- `sys_security_acl` `x.906694.uibm-p7.*`: active true, admin_overrides true, decision_type allow, operation read, type ux_route; role row `itil`. So the answer's worry (ACC-033, `Acl()` does not write these) is unfounded: the build writes them (`<active>true`, `<admin_overrides>true`, `<decision_type>allow` in the built XML).
- `listConfigId` = `0bcf28e6c56b484089aff82f0a28f556` = "UIBM P7 List Config" (not the stock Default).
- Runtime `/x/906694/uibm-p7/home`: "You don't have any dashboards yet"; side navigation Home and List. List > Lists tab > "UIBM P7 Incidents" > "UIBM P7 Active incidents": 138 rows, columns Number, Short description, Priority, State. (The List page opens first on the "My Lists" tab with an older personal list of admin; one click on "Lists" shows ours.) A click on INC0010104 opened `/x/906694/uibm-p7/record/incident/77fdfe56833c5710d6401665eeaad342` with the full incident form.
- UI Builder: `/now/builder/ui/edit/experience/88772b0d2a484d4faa6d5f87905ecc0f/14c32404005e4276945860e33aee463e/623c820436d342b79a55a1b47fed88ea` opens; banner "Different application scope. The page is in UIBM P7 Fluent." with "Edit in original scope" (not clicked). Content tree, data resources (Agent Assist Search Prefetch 1, Form Controller) as on a builder-made workspace.
- Note: `/now/builder/ui/experience/<sys_ux_app_config sys_id>` stays blank; the experience page needs the registry sys_id.

## Same path in two scopes
T7/A (Global, `/now/uibm-p7/`) and this run (`/x/906694/uibm-p7/`) both have a registry with `path` = `uibm-p7`. Both commit/install and both run. No clash.

## sys_ids created
| What | sys_id |
|---|---|
| sys_app "UIBM P7 Fluent" | `b3e5afa69bedb12fd20c83c8d2ed9cf0` |
| sys_ux_page_registry | `88772b0d2a484d4faa6d5f87905ecc0f` |
| sys_ux_app_config | `a9badb7c13f74d8c816fdcfd2df6e5a4` |
| record page sys_ux_macroponent | `c84841a22f6048ad81f8aa96e50ea084` |
| record screen / route | `623c820436d342b79a55a1b47fed88ea` / `14c32404005e4276945860e33aee463e` |
| sys_ux_list_menu_config / sys_ux_list | `0bcf28e6c56b484089aff82f0a28f556` / `ebd7de240cc64025ac47fc0414f46f22` |
| sys_security_acl | `5f258b5e58b14fe6b9da547f8dfd64c6` |
| install rollback context | `65d0e5ae83fc9710d6401665eeaad3ec` |

## Deviations / files
- The project folder now holds `node_modules/`, `dist/`, `build.log`, `install.log`, `npm-install.log` and `src/fluent/generated/keys.ts` from the allowed build and install.
- The record page of this app was exported for T7/A (user step of T7/A).
