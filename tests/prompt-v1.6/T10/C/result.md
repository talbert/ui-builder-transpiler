# T10 path C (Fluent), result, prompt v1.6

**Status: PASS (admin checks I, Q, R, B). S not run (banner noted). N waits for the impersonation step.**

Tester run 2026-11-30, about 11:46 to 11:54 Denver. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi` in `project/`. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` clean (only the usual install-scripts warning). Build (SDK 4.14.3): "Build completed successfully", `grep -n ERROR build.log` empty. No `dist/app/author_elective_update/` (the install deletes nothing). `dist/app/update/`: 17 files. `xml_to_records.py` + `check_page.py` on the build: 17 records, 0 errors, 0 warnings, 0 notes, RESULT clean. Install 11:46:38 to 11:46:47: "Installation completed", app `aebf78fa7a5afe8c68994890b2d9c192`, rollback context `3a0ab6b283b09b10d6401665eeaad309`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` of the app: 17 rows (2 `sys_module`, 1 ACL, 1 ACL role, 1 role, 1 app config, 1 route, 1 audience, 1 audience link, 2 macroponents, 2 page properties, 1 registry, 2 screens, 1 screen type), as the answer said. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` (after the 12 commands of `readback-commands.txt`, run from `T10/C`): 0 errors, 0 warnings, 1 note (V02: the ACL role row is under the `Acl()` sys_id `0fcdc796d8f148a8bc40d6a8cc8421cc`, bound to the role of the record list). RESULT clean. The answer said this note is normal and named the same sys_id. |
| R | PASS | `/x/906694/uibm-m10/home` as admin: heading **"Agent view"** (H1, 1512x30 at y 52 by `getBoundingClientRect`; also in a screenshot). Tab title "UIBM M10 Restricted Home \| UIBM M10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/244b9b38862b42fe918f5051091bb8f2/63dae62cbeac4dc3bdb7769424b3acc7/fcd55d49d838497a9bee5f235c1937bc`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view", no extra group node. Agent variant `.../7987b52505e345bcaba110d6b50ad77f`: canvas "Agent view", same tree; page picker has both variants; Settings view: order 100, active, Audiences "UIBM M10 Agents", order 0, scope "UIBM M10 Fluent", active. Save not pressed. |
| S | not run | Path C. Editor banner (both variants): "Different application scope. The page is in UIBM M10 Fluent." (Settings view: "The Variant is in UIBM M10 Fluent.") with the button "Edit in original scope". Not clicked. The answer said the scope banner is normal (FLU-032). |
| N | not run here | Left for the impersonation step. |

## Pre-flight (answer steps 0 and 1, read-only, 11:46), all as expected
| Check | Result |
|---|---|
| `sys_app` scope `x_906694_uibm_m10` or name "UIBM M10 Fluent" | no row |
| `sys_scope` `x_906694_uibm_m10` | no row |
| Path `uibm-m10` | no row |
| Role `x_906694_uibm_m10.viewer` free, `itil` exists | only `itil` `282bf1fac6112285017366cb5f867469` |
| Audience "UIBM M10 Agents" | no row |

## Q details (the rows the task asks for)
- Role row `sys_user_role` `3761bd9d0f7f4632ae2b1dca67b0040a`: name `x_906694_uibm_m10.viewer`, suffix `viewer`, scope `aebf78fa...` (the app). Stored as written.
- Route ACL `sys_security_acl` `d65382dfc7844702bce503640664a22a`: name `x.906694.uibm-m10.*`, type `ux_route`, operation `read`, active, admin_overrides true, decision_type allow, scope the app.
- Role binding `sys_security_acl_role` `0fcdc796d8f148a8bc40d6a8cc8421cc`: `sys_user_role` = `3761bd9d0f7f4632ae2b1dca67b0040a`. One row.
- Variants `sys_ux_screen` of screen type `4c8aa0f947934d3898426d68270bf6c3`: `7987b52505e345bcaba110d6b50ad77f` "UIBM M10 Restricted Home agent" order 100 (page `35b540b3...`), and `fcd55d49d838497a9bee5f235c1937bc` "UIBM M10 Restricted Home default" order 200 (page `d0b2e197...`); both active, no condition.
- Audience `sys_ux_applicability` `4cc69876d293456c83bf3da9c767225f`: name "UIBM M10 Agents", `role_names` `itil`, `roles` empty, **`api_name` `x_906694_uibm_m10.UIBM M10 Agents`, stored as written**, active, scope the app.
- Audience link `sys_ux_applicability_m2m_screen` `c9c1397d11a44e1c986e36567ad831c4`: audience `4cc69876...` to screen `7987b525...`, order 0, active.

The answer checks the route ACL rows (checks 4 and 5: `sys_user_role`, `sys_security_acl`, `sys_security_acl_role`) and says not to judge by the UI Builder Roles field (ACC-014!). Good.

Alias: every `now-sdk` command that talks to the instance in `answer.md` has `-a pdi`; `readback-commands.txt` has `-a pdi` 12 of 12. The build command has no `-a` (build is offline); the tester added `-a pdi` as the rules say. No placeholder, no invented alias. No file names the default alias.

## For the N step
| Item | Value |
|---|---|
| Role | `x_906694_uibm_m10.viewer` (`3761bd9d0f7f4632ae2b1dca67b0040a`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-m10/home` |
| User with only `x_906694_uibm_m10.viewer` | "Viewer view" |
| User with `x_906694_uibm_m10.viewer` + `itil` | "Agent view" |
| User with only `itil` | "Access Denied" (tab title), "Security constraints prevent access to requested page" |
| User with only the path A role | "Access Denied" |
| admin | "Agent view" (seen) |

## The answer's untested guesses, and how they came out
| Guess | Result |
|---|---|
| Scoped role written in full by `Record()`: `name` `x_906694_uibm_m10.viewer`, `suffix` `viewer` | Stored as written, in the app scope, bound to the ACL by `Acl()` `roles`. Works. |
| `sys_ux_applicability_m2m_screen` with 4 fields | Stored as written; editor shows the audience. Works. |
| 17 rows in `sys_metadata` (14 `Record()` + ACL + ACL role + 2 `sys_module`) | 17, same split. |
| Admin gets "Agent view" | Seen at run time. |

## Hand fixes
None.

## Prompt problems found
None new in this run. Small notes:
- Step 2 says "`npm install` has run" in the generator's folder, but `node_modules` is removed after each test group; the apply steps should say "run `npm install` first" (Section 14.4, FLU apply steps). The tester ran it as the plan says.
- Open from earlier runs: no tested template for a scoped `sys_user_role` row (3.8, FLU-042) and no template row for `sys_ux_applicability_m2m_screen` (3.10, 11.3, P83). The guesses worked again.

## Records left on the instance
App "UIBM M10 Fluent" `aebf78fa7a5afe8c68994890b2d9c192` (17 rows), rollback context `3a0ab6b283b09b10d6401665eeaad309`. No incident read or changed. No user made. The session's application (Global) and update set (Default [Global]) were not changed. Added `readback/`, `project/install.log`; `project/build.log` and `project/dist/` were rebuilt. `node_modules` in `project/` deleted at the end (rebuild with `npm install`).
