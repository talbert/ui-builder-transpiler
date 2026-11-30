# T10 path C (Fluent), result, prompt v1.4

**Status: PASS (admin checks I, Q, R, B). S not run (banner noted). N waits for the impersonation step.**

Tester run 2026-11-30, about 01:47 to 01:53 Denver. dev435256, UI Builder 30.1.12. In `project/`: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (installed before T10/A was committed). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", `grep ERROR build.log` empty; no `dist/app/author_elective_update/`; 17 files in `dist/app/update/`; `xml_to_records.py` + `check_page.py` on the build: 0/0/0, clean. Install 01:47:36 to 01:47:44: "Installation completed", rollback context `37e0b4f283fc1b10d6401665eeaad331`, app `f73cf554793f9f8c1752e4946714607e`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` for the app: 17 rows, the same as the files, as the answer said. (The generator's build log is kept as `build.gen.log`.) |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: ACL role row under `f84ccc08220d4b188302c584806f6a04`, made by `Acl()`; the answer expected this). RESULT clean. |
| R | PASS | `/x/906694/uibm-x10/home` as admin: H1 **"Agent view"** (1512 x 30 at y 52), tab title "UIBM X10 Restricted Home \| UIBM X10 Restricted \| ServiceNow". No console error (console read during the page load). This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/a2029522a2894760aaaf99c44d40e9a3/37da22de1f1f4cf1bf6c95a2c901ee80/af5bac1861d04304ac4a9270b3eac6f3`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view". Agent variant `.../97263ca6ba0d4be2afb8309957cfcaa6`: canvas "Agent view". Save not pressed. Both took about 20 s to draw the canvas. |
| S | not run | Path C. Editor banner on **both** variants: "Different application scope. The page is in UIBM X10 Fluent." with an "Edit in original scope" button. Same as v1.3. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only, about 01:47), all as expected
| Check | Result |
|---|---|
| 1. scope / app name free (FLU-043) | no `sys_app`, no `sys_scope` row |
| 2. company code | `906694` |
| 3. role `x_906694_uibm_x10.viewer` free | no row |
| 4. `itil` exists | `282bf1fac6112285017366cb5f867469` |
| 5. path `uibm-x10` | no registry row |
| 6. audience "UIBM X10 Agents" | no row in any scope |
| 7. UI Builder version | `30.1.12` |

## Q details (rows the task asks for)
- Role `sys_user_role` `aac594e301f748c2bdd9f02508b47ce4`: name `x_906694_uibm_x10.viewer`, suffix `viewer`, scope the app `f73cf554793f9f8c1752e4946714607e`.
- Route ACL `sys_security_acl` `56ce4346613e480c80b9809fccd245a7`: `x.906694.uibm-x10.*`, operation read, type ux_route (`b9eb8a1b873303002941b53046cb1234`), active true, admin_overrides true, decision_type allow.
- ACL role binding `sys_security_acl_role` `f84ccc08220d4b188302c584806f6a04`: one row, role `aac594e3...` (this path's own role).
- Variants `sys_ux_screen` on screen type `9a2c0666ceb540909b826a6901c75e38`: `97263ca6...` "UIBM X10 Restricted Home agent" order 100, `af5bac18...` "UIBM X10 Restricted Home default" order 200, both active, no condition.
- Audience `sys_ux_applicability` `a3b76f0520534c71a796443f3ed17e40`: "UIBM X10 Agents", role_names `itil`, roles empty, **api_name `x_906694_uibm_x10.UIBM X10 Agents` (stored as written)**, active, app scope.
- Audience link `sys_ux_applicability_m2m_screen` `f761d87bd2124ef1a43ce4202289e293`: screen `97263ca6...`, applicability `a3b76f05...`, order 0, active true.

The answer checks the route ACL **rows** by query and says not to judge by the UI Builder Roles field (ACC-014!). Correct.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `x_906694_uibm_x10.viewer` (sys_id `aac594e301f748c2bdd9f02508b47ce4`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-x10/home` |
| User with only that role (`uibm.x10c.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.x10c.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.x.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.x10a.*` user (path A role only) | should get "Access Denied" here |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- Scoped role name `x_906694_uibm_x10.viewer` with suffix `viewer`, written in full in the `Record()` (the answer says the prompt prints no scoped role row): stored as written; `Acl()` bound to it in the same install. Confirmed (third time: v1.3, v1.4; v1.2 used another name form).
- 17 `sys_metadata` rows: confirmed. So `sys_user_role` and `sys_ux_applicability_m2m_screen` both count as `sys_metadata` here (the generator was not sure, gen-notes problem 5).
- Audience `api_name` stored as written: confirmed.
- Admin gets "Agent view": confirmed.
- Viewer-only and itil-only users: left for the N step.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10C-1 | (Still open from v1.3 T10-2.) The prompt prints no tested scoped `sys_user_role` row. The generator again had to guess `name` `<scope>.viewer` and `suffix` `viewer`. It worked. Print this row as tested. | 3.8, FLU-042 |
| T10C-2 | v1.3 T10-1 is fixed in trap 18 and ID-027, but SCR-012 still says "Do not rely on a stored `api_name` on ... `sys_ux_applicability`; it is a calculated field". That now contradicts trap 18 and ID-027 for a written audience `api_name`. | E (SCR-012), 6.5 trap 18, ID-027 |
| T10C-3 | (From the generator notes.) Section 14.4 counts `sys_metadata` against the files but does not say which tables are `sys_metadata` children. This run shows that `sys_user_role` and `sys_ux_applicability_m2m_screen` are (17 = 17). | 14.4 |
| T10C-4 | (From the generator notes, still open from v1.3 T10-3 and T10-4.) No template for `sys_ux_applicability_m2m_screen`; Section 11.3 still says the non-admin views were not checked. | 3.10, 11.3, 0.3 |

## Records left on the instance
App "UIBM X10 Fluent" `f73cf554793f9f8c1752e4946714607e` (17 rows), rollback context `37e0b4f283fc1b10d6401665eeaad331`. No incident was read or changed. No user was made. Admin's current application and update set preference were not changed. Added `readback/`, `install.log`, `build.gen.log` (generator's log; `build.log` is the tester's build) in this folder and `project/`.
