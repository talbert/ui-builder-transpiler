# T10 path C (Fluent, scope x_906694_uibm_l10), round 2, result

**Status: PASS (admin checks only)**. The views of other users are not run; they wait for the last step.

Tester run 2026-12-25, 00:57 to 01:24 Denver. dev435256, admin. No impersonation. Project folder `project/`, SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Scope, app name, path and ACL `x.906694.uibm-l10.*` free; `itil` one row; company code 906694. No rename. |
| I | PASS | `new-scope-id` gave `a20fde44634d5ef3fc12567d1d33c52e`. Build "completed successfully", no ERROR line, "the install deletes nothing", 17 files, `check_page.py` RESULT clean. Install 01:00 to 01:01: "Installation completed", rollback context `a9d55dbe83511f50d6401665eeaad343`. `syslog` "Duplicate entry": no rows. `sys_metadata` of the app: 17 rows. The new role: one row, in this app. All as the answer says. |
| Q | PASS | 12 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 1 note, RESULT clean. The note is V02 on the ACL role row; the answer says it is normal. |
| R (admin) | PASS | `/x/906694/uibm-l10/home` at 01:16, first load: H1 "Agent view" at x 16, y 68 in the normal platform frame, as the answer says admin gets. No console error. |
| B | PASS | Both editor URLs opened at the first load (20 s each). No repair prompt, no error badge. Tree: Body > Heading 1 in both. The canvas starts with "View" (default variant) and "Agen" (agent variant); a tip of the platform covers the rest. Banner "Different application scope. The page is in UIBM L10 Fluent.", Save off, as the answer says. Editor console not read. |
| S | not run | |
| N | not run | The last step, by impersonation. |

## Q details
- `sys_user_role` `27148c104df0451ca9d4582bd761ef5c`: `x_906694_uibm_l10.viewer`, `suffix` viewer.
- `sys_security_acl` `0ff0f4da1ff4476a9f50d3dbba6f2469`: `x.906694.uibm-l10.*`, active, `admin_overrides` true, `advanced` false, `decision_type` allow; one role row `379807c6f6924a9cbd1c9486e2985fa4` (made by `Acl()`) with the new role.
- `sys_ux_screen`: agent `d6eff57bb6c443d296246d0637539879` order 100; default `7cf787664c064a6ea19f586ad1343db5` order 200.
- `sys_ux_applicability` `d96f8eedf7cb4467a3d6d08bc0f0007a`: `role_names` `itil`, `roles` empty, active.
- `sys_ux_applicability_m2m_screen` `441888bf1fc048bebfd89dfe8dfb3c7f`: active, order 0.

## For the N step
| Item | Value |
|---|---|
| Role | `x_906694_uibm_l10.viewer` (`27148c104df0451ca9d4582bd761ef5c`) |
| Page URL | https://dev435256.service-now.com/x/906694/uibm-l10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | "Access Denied" |
| admin | "Agent view" (seen) |

Step 6 of the answer (give the role to users) was not done here: no user has the role yet.

## Commands and the alias
Every command that reaches the instance ran with `-a pdi`. The build line of the answer has no `-a`, and I ran it as written. That is not what the test rules ask (`-a pdi` on every command). The `build` help of SDK 4.14.3 lists no alias option, and its log shows only a local build.

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Prompt problems found
None. The branch with the shortened scope `x_906694_uib_l10_2` was not needed, so it is still not tested.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
App "UIBM L10 Fluent" `a20fde44634d5ef3fc12567d1d33c52e` with 17 rows, and the rollback context. No incident touched.

## Files added
In `project/`: `preflight.log`, `npm-install.log`, `build.log`, `install.log`, `metadata.json`, `readback.sh`, `readback/`, `dist/`, `target/`, `.now/`, `package-lock.json`; `now.config.json` now holds the real scopeId. `node_modules` deleted.
