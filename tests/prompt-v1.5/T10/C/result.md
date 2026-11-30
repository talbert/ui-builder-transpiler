# T10 path C (Fluent), result, prompt v1.5

**Status: PASS (admin checks I, Q, R, B). S not run (banner noted). N waits for the impersonation step.**

Tester run 2026-11-30, about 10:05 to 10:13 Denver. dev435256, UI Builder 30.1.12, admin. `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` in `project/`. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `npm install` clean. Build (SDK 4.14.3): "Build completed successfully", `grep ERROR build.log` empty. No `dist/app/author_elective_update/` folder (the install deletes nothing). `xml_to_records.py` + `check_page.py` on the build: 17 records, 0 errors, 0 warnings, 0 notes, RESULT clean. Install 10:06:40 to 10:06:47: "Installation completed", app `64b7056a8d56be9167ff8f8d484d3f07`, rollback context `5e23ee3a837c5b10d6401665eeaad3df`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` of the app: 17 rows (= 17 files in `dist/app/update/`), as the answer said. |
| Q | PASS | `verify_readback.py ../records.json ../readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02, the ACL role row is under the `Acl()` sys_id `33b689d95fe341ebb43b3645278beeb7`, as the answer said). RESULT clean (12 query files). |
| R | PASS | `/x/906694/uibm-y10/home` as admin: heading **"Agent view"**, tab title "UIBM Y10 Restricted Home \| UIBM Y10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/8dedf23a74c34f04a3e4dbfd08fab3d0/4ec3333fbdf6451abda7a02e433b829f/100e3b21202e469099f47976144aba78`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view", no extra group node. Agent variant `.../7f9c1a46ada94d1898856504fee2bdac`: canvas "Agent view", same tree. Save not pressed. |
| S | not run | Path C. Editor banner (both variants): "Different application scope. The page is in UIBM Y10 Fluent." with the button "Edit in original scope". Not clicked. The answer said a scope banner is normal and not to Save. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only, about 10:05), all as expected
| Answer check | Result |
|---|---|
| 1. UI Builder version | `30.1.12` |
| 2. Company code | `906694` |
| 3. Scope `x_906694_uibm_y10` and name "UIBM Y10 Fluent" free | no `sys_app` row, no `sys_scope` row |
| 4. Role `x_906694_uibm_y10.viewer` free | no row |
| 5. `itil` exists | `282bf1fac6112285017366cb5f867469` |
| 6. Path `uibm-y10` free | no row |
| 7. Audience "UIBM Y10 Agents" free | no row |

Alias: the answer and `verify_commands.txt` use the alias `uibm-pdi`, a real alias form (not a literal `<alias>`), but no alias of that name exists on this machine. The answer says to change it with `sed`; the tester ran `sed -i '' 's/uibm-pdi/pdi/g' verify_commands.txt` as told, so the saved file now holds `pdi`. The pre-flight and check commands in `answer.md` were run with `-a pdi`. No file names the default alias.

## Q details (rows the task asks for)
- Role `sys_user_role` `b74b4101bb2d46a982acf676985cb4e3`: name `x_906694_uibm_y10.viewer`, suffix `viewer`, scope `64b7056a...` (the app). Stored as written.
- Route ACL `sys_security_acl` `a5cc8e7447d24166acafedd0b0621373`: `x.906694.uibm-y10.*`, operation read, type ux_route (`b9eb8a1b873303002941b53046cb1234`), active true, admin_overrides true, decision_type allow.
- ACL role binding `sys_security_acl_role` `33b689d95fe341ebb43b3645278beeb7`: one row, role `b74b4101...` (this app's own role, not a role of another app).
- Variants `sys_ux_screen` on screen type `42aaef93cb7a4f2eb68ea9b890e124c3`: `7f9c1a46...` "UIBM Y10 Restricted Home agent" order 100, `100e3b21...` "UIBM Y10 Restricted Home default" order 200, both active.
- Audience `sys_ux_applicability` `f18a411fa24942cebe680b2edac507ec`: "UIBM Y10 Agents", role_names `itil`, roles empty, active, **api_name `x_906694_uibm_y10.UIBM Y10 Agents` stored as written**.
- Audience link `sys_ux_applicability_m2m_screen` `c18d79da71cf4908b8a291446d2f74f8`: screen `7f9c1a46...`, order 0, active true.

The answer checks the route ACL **rows** (`sys_security_acl` + `sys_security_acl_role`, and says the role must be this app's own role) and says not to judge by the UI Builder Roles field (ACC-014!). Correct.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `x_906694_uibm_y10.viewer` (sys_id `b74b4101bb2d46a982acf676985cb4e3`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-y10/home` |
| User with only that role (`uibm.y10c.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.y10c.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.y.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.y10a.*` user (path A role only) | should get "Access Denied" here |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- Scoped role row with `name` `x_906694_uibm_y10.viewer` and `suffix` `viewer` (written with the prefix, no business rule): stored as written, bound to the ACL by `Acl({roles: [...]})`.
- `sys_ux_applicability_m2m_screen` with 4 fields: stored as written.
- 17 rows in `sys_metadata` (role and audience link count): confirmed.
- Admin gets "Agent view": confirmed.
- "Roles" field in UI Builder may show "No roles found": not looked at (the check is by the ACL rows).
- Viewer-only, agent and itil-only views: left for the N step.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10C-1 | The facts name no alias, so the answer made up `uibm-pdi` and wrote it in the saved file. It is a real alias form (not `<alias>`) and the answer gives a `sed` line, so the rule is met; but an alias that does not exist fails at once. The prompt could say: if no alias is given, ask, and write the alias the user gives. | 14.4 |
| T10C-2 | (Generator guess, still open from v1.3 and v1.4.) No printed tested scoped `sys_user_role` row; the guess worked again. | 3.8, FLU-042 |
| T10C-3 | (Generator guess.) Whether several roles in `role_names` mean "any" or "all" is still not stated; the answer avoided it with the route ACL. | 11.3, ACC-027 |

## Records left on the instance
App "UIBM Y10 Fluent" `64b7056a8d56be9167ff8f8d484d3f07` (17 rows), rollback context `5e23ee3a837c5b10d6401665eeaad3df`. No incident was read or changed. No user was made. Session application (Global) and update set (Default [Global]) not changed. Added `readback/`, `project/install.log`; `project/build.log` and `dist/` rebuilt; `verify_commands.txt` alias changed by the answer's own `sed` line.
