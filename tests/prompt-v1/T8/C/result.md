# T8 path C (Fluent), result

Tester run 2026-11-29, about 10:35 to 10:55 Denver. dev435256, UI Builder 30.1.12, now-sdk 4.14.3, alias `pdi`.

| Letter | Status | Note |
|---|---|---|
| I | **FAIL** | The first build (the answer's step 1, meant to make `keys.ts`) fails with 4 errors, so no `keys.ts`. Three hand fixes needed (below). After them: build clean, install "Installation completed", no "Duplicate entry" in `syslog`. |
| Q | PASS | `verify_readback.py` on `records.json` (7 action rows): RESULT clean. Assignment: specificity 21, sys_domain global, experience_restricted true, required_user_role_names snc_internal. `actionConfigId` page = registry `819ad977…`, value `1102e1c0…`. ACL active, admin_overrides, allow, read; role `itil`. |
| R | PASS | "UIBM P8 Ping" shows on "UIBM P8 button test" in this workspace; a click shows the info message "Ping". |
| B | PASS (read-only) | Record page opens in the editor, no repair prompt, scope banner "The page is in UIBM P8 Fluent", 2 warnings (stock). |
| S | not run | Needs a change of the current application. |
| N | PASS | No button on INC0010104 (short description not "UIBM P8") in this workspace; no button on the P8 incident in the T7 workspaces and in Service Operations Workspace. Save is present each time. |

## User steps required by the answer
1. `npm install`; first build to make `src/fluent/generated/keys.ts`. **Not possible as written**: the first build fails (below).
2. Put the registry sys_id from `keys.ts` into `FILL_ME_registry_sys_id_from_keys_ts`. After hand fixes 1 and 2 this was easy: `keys.ts` key `uibm_p8_workspace`, table `sys_ux_page_registry`, id `819ad977cd8d428d9d7767b877c61ed5`. Small flaw: the answer's check `grep -rn FILL_ME src/fluent/*.now.ts` "must print nothing" always prints the comment line 61 ("Do not install while this text still says FILL_ME").
3. Create a test incident "UIBM P8 button test" (INC0010107) and pick a non-P8 incident (INC0010104). Easy.

## Hand fixes needed (work done in a scratch copy; the answer's files are unchanged)
First build log (`project/build1.log`):
- `uibm-p8-action.now.ts:11` TS2741 "Missing mandatory sys_declarative_action_assignment field: client_action".
- `uibm-p8-workspace.now.ts:73` TS303 "Failed to parse property" (`unique_name: 'x_906694_uibm_p8.' + UIBM_P8_REGISTRY + '.root.global.actionConfigId'`), and TS303/TS244 on the enclosing `Record()`.

Fixes:
1. Add `client_action: ''` to the assignment `Record()` (the built XML then has `<client_action/>`; the row reads back with it empty).
2. For the first build only, comment out the `actionConfigId` `Record()` and drop the then-unused `Record` import (TS6133 otherwise) so the build can make `keys.ts`.
3. After filling the registry id, the concatenated `unique_name` still fails (TS303): write it as one literal string `'x_906694_uibm_p8.819ad977cd8d428d9d7767b877c61ed5.root.global.actionConfigId'`. `page: UIBM_P8_REGISTRY` (a const identifier) is accepted.
Diff of the final source against the answer: fix 1 and fix 3 plus the filled constant.

## What I saw
- Build after fixes: "Build completed successfully", no `author_elective_update`. Install OK.
- Runtime `/x/906694/uibm-p8/record/incident/5753a9628370d710d6401665eeaad340`: action bar "Save", "UIBM P8 Ping", "...". Click: blue info banner "Ping".
- Negative: `/x/906694/uibm-p8/record/incident/77fdfe56833c5710d6401665eeaad342`: only Save. `/x/906694/uibm-p7/record/incident/5753a96…` and `/now/sow/record/incident/5753a96…`: no "UIBM P8 Ping". (Opening SOW added an INC0010107 tab to admin's SOW tab list.)
- With T8/A also installed, each P8 workspace shows exactly one "UIBM P8 Ping" (its own), so the two action configs keep the two buttons apart.

## sys_ids created
| What | sys_id |
|---|---|
| sys_app "UIBM P8 Fluent" | `efcb068a32f16f258fafc8b7a005aada` |
| sys_ux_page_registry / app config | `819ad977cd8d428d9d7767b877c61ed5` / `5b60838f81964ffab1ba57fd96a1d2a6` |
| record page / screen / route | `afd8cba2f1924ba8b3d0beb74fb8192e` / `09c0785f37554ece925118c7779a2fde` / `222b5674c3284c3db926e6d638f33b81` |
| actionConfigId page property | `b8c70638e126436e8ef20abd4f0def2a` |
| action rows | as in `records.json` (assignment `d3baa0f0…`, config `1102e1c0…`, m2m `3e0fdaa7…`, form action `5655e527…`, layout item `b91b24d5…`, layout `3baa71c3…`, link `daa4ca53…`) |
| sys_security_acl | `fb2a8643c6aa4fedb945ce425d55009a` |
| install rollback context | `9633e1228370d710d6401665eeaad345` |
| test incident INC0010107 (shared with T8/A) | `5753a9628370d710d6401665eeaad340` |

## Files
`project/` holds `node_modules/`, `build1.log`, `npm-install.log` (the failing first build). The fixed copy was built and installed from the tester's scratch folder; its `keys.ts` is not in this folder.
