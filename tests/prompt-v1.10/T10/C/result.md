# T10 path C (Fluent, scope x_906694_uibm_k10), result

**Status: PASS (admin checks only)**. The views of other users are not run yet; they wait for the final N step.

Tester run 2026-12-24, 23:13 to 23:31 Denver. dev435256, admin. No impersonation. Project folder `project/`, SDK 4.14.3.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | `sys_app` and `sys_scope` for `x_906694_uibm_k10` / "UIBM K10 Fluent" empty; path `uibm-k10` empty; ACL `x.906694.uibm-k10.*` empty; roles: only `itil`, no `x_906694_uibm_k10.viewer`. No rename. |
| I | PASS | `npm install`; `npm run new-scope-id` gave `0a7d70e379293b6e7866666aa48e3865`; build "completed successfully", no ERROR line, "the install deletes nothing", 17 files, `check_page.py` RESULT clean. Install at 23:15: "Installation completed", rollback context `02ed383e831ddb50d6401665eeaad3ab`. `syslog` "Duplicate entry": no rows. `sys_metadata` in the app: 17 rows, as the answer says. |
| Q | PASS | 12 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 1 note, RESULT clean. The note is V02 on the ACL role row; the answer says it is normal. The new role has the sys_id that the answer names. |
| R (admin) | PASS (notes) | `/x/906694/uibm-k10/home` at 23:27: H1 "Agent view" in the normal navigation frame, as the answer says admin gets. The first load gave one uncaught exception in the platform's `ui-core-bundle` (`handshake`, the AMB message connection). Two more loads with a cleared console: no error. Note: the heading touches the left edge of the window (x 0, no padding). |
| B | PASS (note) | Both editor URLs open. No repair prompt, no error badge. Tree: Body > Heading 1. Default variant "Viewer view", agent variant "Agent view". Banner "Different application scope. The page is in UIBM K10 Fluent.", Save off, as the answer says. The agent variant's first load stayed on "Loading..." for about 45 s or more; after one reload it opened within 20 s with no console error. |
| S | not run | |
| N | not run | Final impersonation step. |

## The two things that happened once
- **Exception on the first page load:** the stack holds only platform bundles and it did not come back. Cause not proven; no sign that the page is at fault.
- **Editor stayed on "Loading...":** the console then showed 7 platform errors, among them "Failed to load: sn-ui-generation/index" and "not able to fetch the nap status". I had opened four editor pages one after the other while other testers worked in the same session. Most likely the platform; cause not proven. The answer does not say to reload when the editor hangs.

## Q details
- `sys_user_role` `bae75e5ee90d4c0d94a1b3946896d6be`: `x_906694_uibm_k10.viewer`, `suffix` viewer, scope = the app.
- `sys_security_acl` `6a60fc3b75274892a2068699fa2d57e4`: `x.906694.uibm-k10.*`, `read`, active, `admin_overrides` true, `advanced` false, `decision_type` allow.
- `sys_security_acl_role` `49e1ab49b8444154b19878b525006b71` (made by `Acl()`): the new role.
- `sys_ux_screen`: agent `9237cb7ecc1b4b098dfce40c75b5ab1f` order 100; default `895b23a699b54a75bb707a3cc3cf6a83` order 200.
- `sys_ux_applicability` `c3bdeb9ee6414dcfb96cd334225e462d`: `role_names` `itil`, `roles` empty, `api_name` `x_906694_uibm_k10.UIBM K10 Agents`.
- `sys_ux_applicability_m2m_screen` `df5c49b73cb64bae8c3b764cc4523b35`: agent variant, order 0, active.

## For the N step
| Item | Value |
|---|---|
| Role | `x_906694_uibm_k10.viewer` (`bae75e5ee90d4c0d94a1b3946896d6be`) |
| Page URL | https://dev435256.service-now.com/x/906694/uibm-k10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | "Access Denied" |
| admin | "Agent view" (seen) |

## Commands and the alias
Every `now-sdk` command of the answer that reaches the instance has `-a pdi`. The build line has none (offline); I added `-a pdi`, as the test rules say.

## Hand fixes
None. I corrected the path to `prompt/tools` for this folder, as the answer tells the user to do.

## Prompt problems found
None that made a letter fail. No page padding by default (see `../../T9/A/result.md`). The rename branch with the shortened scope `x_906694_uib_k10_2` was not tested (the scope was free).

## Records left on the instance
App "UIBM K10 Fluent" `0a7d70e379293b6e7866666aa48e3865` with 17 rows, and the rollback context. No incident touched.

## Files added
In `project/`: `build.log`, `install.log`, `dist/`, `target/`, `.now/`, `package-lock.json`, `readback/`, `readback_commands.sh`; `now.config.json` now holds the real scopeId. `node_modules` deleted.
