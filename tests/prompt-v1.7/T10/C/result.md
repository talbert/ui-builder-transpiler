# T10 path C (Fluent), result, prompt v1.7

**Status: PASS (admin checks I, Q, R, B). S not run (banner noted). N waits for the impersonation step.**

Tester run 2026-11-30, about 13:25 to 13:32 Denver. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi` in `project/`. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` clean (only the usual install-scripts warning). `to_fluent.py` run again into a scratch file: same source as `src/fluent/uibm_n10.now.ts`. Build (SDK 4.14.3): "Build completed successfully", `grep -n ERROR build.log` empty. No `dist/app/author_elective_update/` (the install deletes nothing). `dist/app/update/`: 17 files. `xml_to_records.py` + `check_page.py` on the build: 17 records, 0 errors, 0 warnings, 0 notes, RESULT clean. Install 13:26:43 to 13:26:54: "Installation completed", app `7199312a1a7ff241bdefa63e5bcfab1f`, rollback context `f4f0d77e83b49b10d6401665eeaad3d7`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` of the app: **17** rows (2 `sys_module`, 1 ACL, 1 ACL role, 1 role, 1 app config, 1 route, 1 audience, 1 audience link, 2 macroponents, 2 page properties, 1 registry, 2 screens, 1 screen type), as the answer said. |
| Q | PASS | `bash readback-commands.sh` (12 commands, all `-a pdi`), then `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is under the `Acl()` sys_id `187b354e646d4706ac8c65fb6dadc278`, bound to the role of the record list). RESULT clean. The answer said this note is normal and named the same sys_id. |
| R | PASS | `/x/906694/uibm-n10/home` as admin: heading **"Agent view"** (H1, 1512x30 at y 52 by `getBoundingClientRect`; also in a screenshot). Tab title "UIBM N10 Restricted Home \| UIBM N10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Agent variant `/now/builder/ui/edit/experience/a8869fb072114be39f2e7254698247d0/2e6290478094420fae0a5ce77e42931c/880ec2667eca4451862bcbca31b4f1e1`: opens, no repair prompt, tree Body > Heading 1, canvas "Agent view", no extra group node. Viewer variant `.../9f84055f31d64b5ebc04a51820074f7d`: canvas "Viewer view", same tree. Save not pressed (it is off). |
| S | not run | Path C. Editor banner (both variants): "Different application scope. The page is in UIBM N10 Fluent." with the button "Edit in original scope". Not clicked. The answer says Save may be off and not to Save on path C. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (answer steps 0 and 1, read-only, 13:26), all as expected
| Check | Result |
|---|---|
| `sys_app` scope `x_906694_uibm_n10` or name "UIBM N10 Fluent" | no row |
| `sys_scope` `x_906694_uibm_n10` | no row |
| UI Builder version | 30.1.12 |
| Company code | 906694 |
| Path `uibm-n10` | no row (path A was not yet applied) |
| Role `x_906694_uibm_n10.viewer` | no row |
| `itil` | one row `282bf1fac6112285017366cb5f867469` |
| Audience "UIBM N10 Agents" | no row |

## Q details (the rows the task asks for)
- Role row `sys_user_role` `b904f8d367234a5aaf4051b70bdb9d4c`: name `x_906694_uibm_n10.viewer`, suffix `viewer`, scope `7199312a...` (the app). Stored as written.
- Route ACL `sys_security_acl` `b61c6b371c0d46d7aa953a1362d8df66`: name `x.906694.uibm-n10.*`, type `ux_route`, operation `read`, active, admin_overrides true, decision_type allow, scope the app.
- Role binding `sys_security_acl_role` `187b354e646d4706ac8c65fb6dadc278`: `sys_user_role` = `b904f8d367234a5aaf4051b70bdb9d4c`. One row.
- Variants `sys_ux_screen` of screen type `269c4d019269405e8484990d6e78d325`: `880ec2667eca4451862bcbca31b4f1e1` "UIBM N10 Restricted Home Agent" order 100 (page `6904fe2e...`), and `9f84055f31d64b5ebc04a51820074f7d` "UIBM N10 Restricted Home Viewer" order 200 (page `a35d3ac2...`); both active, no condition.
- Audience `sys_ux_applicability` `c69cd0b039a44acb874c7f0d58132826`: name "UIBM N10 Agents", `role_names` `itil`, `roles` empty, **`api_name` `x_906694_uibm_n10.UIBM N10 Agents`, stored as written**, active, scope the app.
- Audience link `sys_ux_applicability_m2m_screen` `00ff70bdddc44a89976361cc94970c91`: audience `c69cd0b0...` to screen `880ec266...`, order 0, active.

The answer checks the route ACL rows (checks 4 and 5: `sys_user_role`, `sys_security_acl`, `sys_security_acl_role`) and says not to judge by the UI Builder Roles field (ACC-014!). Good.

Alias: every `now-sdk` command that talks to the instance in `answer.md` has `-a pdi`; `readback-commands.sh` has `-a pdi` 12 of 12. The build command has no `-a` (build is offline); the tester added `-a pdi` as the rules say. No placeholder, no invented alias. No file names the default alias.

## For the N step
| Item | Value |
|---|---|
| Role | `x_906694_uibm_n10.viewer` (`b904f8d367234a5aaf4051b70bdb9d4c`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-n10/home` |
| User with only `x_906694_uibm_n10.viewer` | "Viewer view" |
| User with `x_906694_uibm_n10.viewer` + `itil` | "Agent view" |
| User with only `itil` | "Access Denied" (tab title), "Security constraints prevent access to requested page" |
| User with only the path A role | "Access Denied" |
| admin | "Agent view" (seen) |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Scoped role written in full by `Record()`: `name` `x_906694_uibm_n10.viewer`, `suffix` `viewer` | Stored as written, in the app scope, bound to the ACL by `Acl()` `roles`. Works. |
| `sys_ux_applicability_m2m_screen` with 4 fields | Stored as written; the editor opens the agent variant. Works. |
| Audience as `Record()` of `sys_ux_applicability`, not `Applicability()` | Stored as written, `api_name` kept. Works. |
| 17 rows in `sys_metadata` | 17, same split. |
| Admin gets "Agent view" | Seen at run time. |

## Hand fixes
None.

## Prompt problems found
None new. Still open from earlier runs: no tested template for a scoped `sys_user_role` row (3.8, FLU-042) and no template row for `sys_ux_applicability_m2m_screen` (3.10, 11.3, P83). The guesses worked again. Small: step 0 says "`npm install` has run"; the plan deletes `node_modules` after each group, so the apply steps should say to run it (14.4).

## Records left on the instance
App "UIBM N10 Fluent" `7199312a1a7ff241bdefa63e5bcfab1f` (17 rows), rollback context `f4f0d77e83b49b10d6401665eeaad3d7`. No incident read or changed. No user made. The session's application (Global) and update set (Default [Global]) were not changed. Added `readback/`, `project/install.log`; `project/build.log` and `project/dist/` were rebuilt. `node_modules` in `project/` deleted at the end (rebuild with `npm install`).
