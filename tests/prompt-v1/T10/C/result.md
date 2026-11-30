# T10 / C: "UIBM P10 Restricted" (Fluent SDK, scope `x_906694_uibm_p10`, role `uibm_p10_viewer`)

**Status: PARTIAL.** Applied after T10/A on the same instance, as the tester brief says. The model foresaw the clash (its question 2 and its pre-flight rows "path free" and "role name free"), so the clash is a test-plan finding, not a model error. Letters: pre-flight FAIL (2 rows, expected), I PARTIAL (install "completed", but the role row was dropped silently), Q FAIL for 1 row (role) + 1 tool false alarm, R PASS (admin), B PASS. N and variant checks NOT RUN (owner steps in `../A/result.md`). No hand fix. S not run.
Tester run 2026-11-29, about 10:56 to 11:05 Denver, dev435256, SDK 4.14.3.

## Pre-flight
| Check | Expect | Seen |
|---|---|---|
| Company code | 906694 | 906694 |
| Path `uibm-p10` free | no rows | **1 row** (T10/A registry `032df2be3581a1571a2a1e589e6c3cb5`) |
| Role name `uibm_p10_viewer` free | no rows | **1 row** (T10/A role `fd40b260a05943cd20cc2325393095ef`) |
| `itil` | one row | ok |
| Scope `x_906694_uibm_p10` free | no rows | ok |
The answer says: "If path A is installed there, remove it first, or tell me and I change the path". The tester went on (brief: apply C after A) to see what happens.

## I
- `npm install`, `npx now-sdk build -a pdi`: "Build completed successfully", no ERROR, no `author_elective_update` folder.
- Built ACL role row `dist/app/update/sys_security_acl_role_24cb8d01c00b404799be816cdcc8efe3.xml`: `<sys_user_role name="uibm_p10_viewer">587cf4576d3c887bdc21648054c24e73</sys_user_role>`. So `Acl({roles:['uibm_p10_viewer']})` resolved the name to the `Record()` role of the same source at build time (answers the open point "does Acl() find a role the same install makes": yes, at build).
- `npx now-sdk install -a pdi`: "Installation completed". App `74e0986dc559e98def6a970a4ce32d43`, rollback `a65269ea8330d710d6401665eeaad343`.
- `syslog` "Duplicate entry" (15 min): none. `syslog` errors with "uibm_p10" or "role": none (only "Could not find sys_plugins record for x_906694_uibm_p10", which every Fluent install of this batch logs).

## Q
`verify_readback.py`: 2 errors:
1. `sys_user_role 587cf4576d3c887bdc21648054c24e73` **MISSING**: the install dropped the role row (the name `uibm_p10_viewer` exists already) and wrote **no log line at all**. Only the read-back shows it.
2. `sys_security_acl_role 7fe7d440a0891a3a92fc26b865eb273e` MISSING: a false alarm of the tool. The real ACL role row is `24cb8d01c00b404799be816cdcc8efe3` (made by `Acl()`); the tool's V02 note did not match it because the row now names another role (next point).
- ACL role row `24cb8d01c00b404799be816cdcc8efe3` names **`fd40b260a05943cd20cc2325393095ef`, the T10/A role**: the platform resolved the reference by its `name` attribute when the sys_id did not exist. So the Fluent ACL works, but it depends on the role of the update set path A. If T10/A is backed out, this ACL points at a deleted role.
- All other 15 rows present and equal. `sys_metadata` in the scope: 18 rows (15 source rows + ACL role row + 2 `sys_module` rows); no `sys_user_role` row.

## R (admin)
`/x/906694/uibm-p10/home`: heading **"Agent view"**, no console error. The page HTML holds registry `241d6fdb6437d4a99c0961cb867ad7d1` and macroponent `3132584d66f904ec0ad1ada9afe264df` (the Fluent ones). `/now/uibm-p10/home` still serves T10/A. So two registries with the same `path` in different scopes do not clash at run time (one is reached by `/now/`, the other by `/x/906694/`).

## B (no Save)
- Overview `/now/builder/ui/experience/241d6fdb6437d4a99c0961cb867ad7d1`: URL path `/x/906694/uibm-p10/`, scope "UIBM P10 Fluent", **Roles `uibm_p10_viewer`**, page with 2 variants (Agent 100 with 1 audience, default 200). The answer predicted "No roles found" (ACC-014). Likely cause: UI Builder looks up the ACL `now.<path>.*`, and `now.uibm-p10.*` of T10/A exists (T12/A-scoped and its `x.` ACL show "No roles found"). Not proven.
- Editor of the default variant: "Different application scope ... UIBM P10 Fluent" banner, no repair prompt, Heading 1 "Viewer view".

## N and variants
Not run. Use the owner steps in `../A/result.md`, step 3 (URL `/x/906694/uibm-p10/home`).

## Hand fixes
None tried. A clean test of path C needs either T10/A removed first or a different path and role name (the model offered `uibm-p10c`).

## sys_ids created
15 `$id` rows of `answer.md` (all except the role `587cf4576d3c887bdc21648054c24e73`, which was dropped), ACL role row `24cb8d01c00b404799be816cdcc8efe3`, app `74e0986dc559e98def6a970a4ce32d43`, 2 `sys_module` rows, rollback `a65269ea8330d710d6401665eeaad343`.
