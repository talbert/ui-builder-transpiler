# T10 path A (update set XML), result, prompt v1.4

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-30, about 01:47 to 01:53 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview and Commit in Chrome, in the tester's own tab (closed at the end). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload of `uibm_x10_restricted.xml`: retrieved set "UIBM X10 Restricted" `e5781aa3e65caf1d34101649e738f71e` (the sys_id comes from the file). Preview: "Succeeded", Collisions 0, Total 15, 0 rows in `sys_update_preview_problem`. Commit 01:49:14: "Update set committed - Succeeded in 1 Second". Local set `5f4134f683fc1b10d6401665eeaad3d6`, state complete, Global. `sys_update_set_log`: 17 rows, all Info, no Error. `sys_update_xml` in the local set: 15 rows, as the answer said. |
| Q | PASS | `verify_readback.py records.json readback --alias pdi` (the answer's now-sdk form): 0 errors, 0 warnings, 0 notes. RESULT clean (12 query files). |
| R | PASS | `/now/uibm-x10/home` as admin: H1 **"Agent view"** (1512 x 30 at y 52), tab title "UIBM X10 Restricted Home \| UIBM X10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. The first look (6 s) was still blank; at about 14 s the page was there. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/97adfc3487524bc5b791da1384bcd7c7/490d89d7d43646548db5ff43e1ba9289/26e8ad9bb8134692a93f622544041f8a`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view", no extra group node. Agent variant `.../b75ee2f151b34ae089feb358abb00133`: canvas "Agent view", same tree. No banner (Global). Save not pressed. The "Did you know? You can tailor for different form factors" tip showed; it was not clicked. |
| S | not run | No natural editor change in this test. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only, about 01:47), all as expected
| Check | Result |
|---|---|
| UI Builder version | `30.1.12` |
| Path `uibm-x10` free | no `sys_ux_page_registry` row |
| Role `uibm_x10a_viewer` free | no row |
| `itil` exists | `282bf1fac6112285017366cb5f867469`, global |
| App config "UIBM X10 Restricted" free | no row |
| Audience "UIBM X10 Agents" free (ID-029) | no row in any scope |

## Q details (rows the task asks for)
- Role `sys_user_role` `58cb9469486a4bbfbb8c15c4a0ce5692`: name `uibm_x10a_viewer`, suffix `uibm_x10a_viewer`, scope global.
- Route ACL `sys_security_acl` `1d4ae065b6124e0b866a3f9c8f4029ea`: `now.uibm-x10.*`, operation read, type ux_route (`b9eb8a1b873303002941b53046cb1234`), active true, admin_overrides true, decision_type allow.
- ACL role binding `sys_security_acl_role` `e3b63204b4954baca0abe3b262a28199`: one row, role `58cb9469...` (this path's own role).
- Variants `sys_ux_screen` on screen type `94e749bcae8143308298a85a687fc890`: `b75ee2f1...` "UIBM X10 Restricted Home Agent" order 100, `26e8ad9b...` "UIBM X10 Restricted Home default" order 200, both active, no condition.
- Audience `sys_ux_applicability` `263fcbfa140b42dfb1f6dfc156095ad8`: "UIBM X10 Agents", role_names `itil`, roles empty, api_name `global.UIBM X10 Agents`, active, global.
- Audience link `sys_ux_applicability_m2m_screen` `1380836277084bce985be1b6021e58d4`: screen `b75ee2f1...`, applicability `263fcbfa...`, order 0, active true.

The answer checks the route ACL **rows** (`sys_security_acl` and `sys_security_acl_role`), and says not to judge by the UI Builder Roles field (ACC-014!). Correct.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `uibm_x10a_viewer` (sys_id `58cb9469486a4bbfbb8c15c4a0ce5692`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-x10/home` |
| User with only that role (`uibm.x10a.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.x10a.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.x.itil`) | "Access Denied" tab title, "Security constraints prevent access to requested page" |
| A `uibm.x10c.*` user (path C role only) | should get "Access Denied" here |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- `sys_ux_applicability_m2m_screen` written with only 4 fields (`screen`, `applicability`, `order` 0, `active`), no template: imported clean and read back as written.
- Default variant order 200, audience variant order 100: stored as written.
- Admin gets "Agent view": confirmed.
- Viewer-only and itil-only users: left for the N step.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10A-1 | Small: the answer names the manifest `uibm_x10_restricted.xml.manifest.json`; the file is `uibm_x10_restricted.manifest.json`. No effect on the apply. | 14 (answer text), tools README |
| T10A-2 | (From the generator notes, still open from v1.3 T10-3.) No template row for `sys_ux_applicability_m2m_screen`; the 4 fields in words worked again. Print it as a tested row in Appendix A. | 3.10, 11.3, P83 |
| T10A-3 | (From the generator notes, still open from v1.3 T10-4.) Section 11.3 still says the views of a user without the audience role and the refusal of a user without the ACL role "were not checked" `[PARTLY_TESTED]`, while Section 0.3 says they passed in PV1, PV12 and PV13 N steps. | 0.3, 11.3 |
| T10A-4 | (From the generator notes.) The prompt does not say whether several roles in `role_names` mean "any" or "all". The answer worked around it with the route ACL. | 11.3, ACC-027 |

## Records left on the instance
The 15 rows of `records.json`. Retrieved set `e5781aa3e65caf1d34101649e738f71e`, local set `5f4134f683fc1b10d6401665eeaad3d6`. No incident was read or changed. No user was made. Admin's current application (`global`, last changed 2026-11-28) and update set preference (last changed before this run) were not changed. Added `readback/` in this folder.
