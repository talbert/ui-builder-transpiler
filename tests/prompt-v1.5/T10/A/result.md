# T10 path A (update set XML), result, prompt v1.5

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-30, about 10:05 to 10:13 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in Chrome, in the tester's own tab. No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload of `uibm_y10_restricted.xml` (45905 bytes): retrieved set "UIBM Y10 Restricted" `c5b32ceaf612592a491fb8e50a6d74ee` (the sys_id comes from the file). Preview: "Succeeded in 1 Second", Collisions 0, Total 15, 0 rows in `sys_update_preview_problem`. Commit about 10:08:51: "Update set committed - Succeeded in 1 Second". Local set `3da3a27e837c5b10d6401665eeaad353`, state complete, application global. `sys_update_set_log`: 17 rows, all Info (the answer said 15 + 2). `sys_update_xml` in the local set: 15 rows, as the answer said. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (12 query files). Role, route ACL, ACL role binding, two variants, audience and audience link read back as written (details below). |
| R | PASS | `/now/uibm-y10/home` as admin: heading **"Agent view"**, tab title "UIBM Y10 Restricted Home \| UIBM Y10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets (CHECKS 6). |
| B | PASS | Default variant `/now/builder/ui/edit/experience/2370ae62230d4fd6a3748ae960ede650/49a594fe719c44a9b2ee9d39f5da71e6/65a8b59112164722af0ecf87bff155a6`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view", no extra group node, no banner (Global). Agent variant `.../4460ceb34d274fce9dd2f5d62e8217d2`: canvas "Agent view", same tree. Save not pressed. The "Did you know? You can tailor for different form factors" tip showed; not clicked. |
| S | not run | No natural editor change in this test. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only, about 10:05), all as expected
| Answer check | Result |
|---|---|
| 1. Role `uibm_y10a_viewer` free | no row |
| 2. `itil` exists | `282bf1fac6112285017366cb5f867469` |
| 3. Path `uibm-y10` free | no `sys_ux_page_registry` row (also none of path C yet; path C was installed one minute later and is under `/x/906694/`, no clash) |
| 4. App config "UIBM Y10 Restricted" free in Global | no row |
| 5. Audience "UIBM Y10 Agents" free | no row in any scope |
| 6. ACL `now.uibm-y10.*` free | no row |
| 7. UI Builder version | `30.1.12` |

## Q details (rows the task asks for)
- Role `sys_user_role` `37f77cfe69e141bca1d543377688126c`: name `uibm_y10a_viewer`, suffix `uibm_y10a_viewer`, scope global.
- Route ACL `sys_security_acl` `4669e10b15f44becaf436c91c9b17aee`: `now.uibm-y10.*`, operation read, type ux_route (`b9eb8a1b873303002941b53046cb1234`), active true, admin_overrides true, decision_type allow.
- ACL role binding `sys_security_acl_role` `54c6d98f41e04e0e91d79981166dcc49`: one row, role `37f77cfe...` (this path's own role).
- Variants `sys_ux_screen` on screen type `3abebb9bb76c4ec882d8e490455ed4b1`: `4460ceb3...` "UIBM Y10 Restricted Home Agent" order 100, `65a8b591...` "UIBM Y10 Restricted Home default" order 200, both active, no condition.
- Audience `sys_ux_applicability` `a7abc86a2512492c84aa11504481c040`: "UIBM Y10 Agents", role_names `itil`, roles empty, api_name `global.UIBM Y10 Agents`, active, global.
- Audience link `sys_ux_applicability_m2m_screen` `b2069379306c4335a1720eacdce5932e`: screen `4460ceb3...`, applicability `a7abc86a...`, order 0, active true.

The answer checks the route ACL **rows** (`sys_security_acl` and `sys_security_acl_role`) and says "Do not judge by the UI Builder Roles field (ACC-014!)". Correct.
The answer names the manifest file the tool printed: `uibm_y10_restricted.manifest.json`. The file exists with that name. Correct (the v1.4 name slip T10A-1 is fixed).

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `uibm_y10a_viewer` (sys_id `37f77cfe69e141bca1d543377688126c`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-y10/home` |
| User with only that role (`uibm.y10a.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.y10a.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.y.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.y10c.*` user (path C role only) | should get "Access Denied" here |
| admin | "Agent view" (seen here) |

The answer's own test user names (`uibm.y10.viewer`, ...) differ from the plan's names; the N step uses the plan's names. The answer says to ask before making users; correct under the facts.

## The answer's untested guesses and how they came out
- `sys_ux_applicability_m2m_screen` written with only 4 fields, no template: imported clean, read back as written.
- `sys_update_xml.type` of that row given as the table name: no preview problem, no log warning.
- Role row with no `contains_roles`: stored; whether a viewer-only user can open a `/now/` page is left for the N step.
- Admin gets "Agent view": confirmed.
- Viewer-only, agent and itil-only views: left for the N step.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10A-1 | Small: the pre-flight text says "Replace `<alias>` with your alias" and CHECKS 3 shows `--alias <your alias>`. No saved command file holds a literal `<alias>` (path A saves none), so this is fine. | 14 |
| T10A-2 | (Generator guess, still open from v1.3 and v1.4.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields worked again. | 3.10, 11.3, Appendix A |
| T10A-3 | (Generator guess.) The answer still says the non-admin views are only "partly tested" for PV1-T10 and points to Section 0.3 for later passes. Section 11.3 and 0.3 should say the same thing. | 0.3, 11.3 |

## Records left on the instance
The 15 rows of `records.json`. Retrieved set `c5b32ceaf612592a491fb8e50a6d74ee`, local set `3da3a27e837c5b10d6401665eeaad353`. No incident was read or changed. No user was made. The session header showed "Application scope: Global" and "Update set: Default [Global]" before and after; neither was changed. Added `readback/` in this folder.

Browser note: the tester's first tab (1788568979) left the tester's tab group in the middle of the run (the group was reset from outside), so the tool could not close it. A second own tab (1788568987) was used for the agent variant and the path C editor checks and was closed at the end.
