# T10 path A (update set XML), result, prompt v1.3

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-30, about 00:36 to 00:45 Denver. dev435256, UI Builder 30.1.12, admin. Upload, Preview, Commit in Chrome (own tab, closed at the end). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | `upload.do?...&sysparm_target=sys_remote_update_set`: retrieved set "UIBM W10 Restricted" `602aa9481fb878a25d88b3c2d887927b`, 15 `sys_update_xml` rows. Preview "Succeeded": Inserted 15, Updated 0, Collisions 0, Total 15; `sys_update_preview_problem` 0 rows. Commit "Succeeded in 1 Second". Local set `aa61e4be83f81b10d6401665eeaad3c6` (Global, complete): 15 `sys_update_xml` rows; `sys_update_set_log` 17 rows, all Info (15 + start + end, as the answer said). |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (15 rows). See "Q details". |
| R | PASS | `/now/uibm-w10/home` as admin: H1 **"Agent view"** (getBoundingClientRect 1512 x 30 at y 52), tab title "UIBM W10 Restricted Home \| UIBM W10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/3d31bb9045de4103a6a22521e37f1d5c/9a4c8e8ae4874bfd9653eee19969132e/2f0fd7a0acbd4bf5a47fdbe09ce883b5`: opens, no repair prompt, tree Body > Heading 1 (no extra group node), canvas "Viewer view". Agent variant `.../a1d5529c3fa4494fbdb653222bb1f0e4`: canvas "Agent view", same tree. Save stayed grey; nothing saved. The second open took about 40 s. |
| S | not run | No natural editor change in this test. |
| N | not run here | Left for the impersonation step (see below). |

## Pre-flight (read-only, about 00:37), all as expected
UI Builder `30.1.12`; no role `uibm_w10a_viewer`; `itil` exists (`282bf1fac6112285017366cb5f867469`); no registry with path `uibm-w10` or `uibm-w10/...`; no app config "UIBM W10 Restricted"; no audience "UIBM W10 Agents"; no ACL `now.uibm-w10.*`. (Run before T10/C was installed.)

## Q details (rows the task asks for)
- Role `sys_user_role` `031985920a1844f2a82f9fd4f369fc9c`: name `uibm_w10a_viewer`, suffix `uibm_w10a_viewer`, scope global.
- Route ACL `sys_security_acl` `7a26dc9231fb4f7ab3ba5d89928f32bb`: `now.uibm-w10.*`, active true, admin_overrides true, advanced false, decision_type allow, scope global (read about 3 minutes after the commit).
- ACL role binding `sys_security_acl_role` `f861412abd4f45f3999c022911e1d90a`: one row, role `031985920a1844f2a82f9fd4f369fc9c`.
- Variants `sys_ux_screen` on screen type `e66c5207247248129b6483e9f194ad50`: `a1d5529c...` "UIBM W10 Restricted Home Agent" order 100, `2f0fd7a0...` "UIBM W10 Restricted Home default" order 200, both active.
- Audience `sys_ux_applicability` `33e4a1d48a874e0196c23287611e451e`: "UIBM W10 Agents", role_names `itil`, roles empty, api_name `global.UIBM W10 Agents`, scope global.
- Audience link `sys_ux_applicability_m2m_screen` `13edf914d7964802aba7025789668bbd`: screen `a1d5529c...`, applicability `33e4a1d4...`, order 0, active true.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `uibm_w10a_viewer` (sys_id `031985920a1844f2a82f9fd4f369fc9c`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-w10/home` |
| User with only that role (`uibm.w10a.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.w10a.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.w.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.w10c.*` user (path C role only) | should get "Access Denied" here: the two paths' roles are separate |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- `sys_ux_applicability_m2m_screen` written from the four fields in words (no template row): imported and read back as written. Confirmed.
- The tool uses the table name as `sys_update_xml.type` for that table: imported clean, no preview problem. Confirmed.
- Admin gets "Agent view" (admin passes the role check of the audience): confirmed.
- `bundles` and screen `event_mappings` `""` become `[]` after a Save: not tested (no Save).
- Viewer-only, viewer+itil, itil-only and no-role users: left for the N step.

## Hand fixes
None.

## Prompt problems found
None new in this run. (Small note: the answer's check 6 says the Roles field "should show `uibm_w10a_viewer`"; this was not checked, since the answer itself says not to judge the ACL by it, ACC-014!.)

## Records left on the instance
The 15 rows of `records.json` (sys_ids as written), retrieved set `602aa9481fb878a25d88b3c2d887927b`, local set `aa61e4be83f81b10d6401665eeaad3c6`. No incident was read or changed. No user was made. The session's current application (Global) and update set (Default [Global]) were not changed. Added `readback/` in this folder.
