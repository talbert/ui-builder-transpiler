# T10 path A (update set XML), result, prompt v1.2

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-29, about 19:28 to 19:36 Denver. dev435256, UI Builder 30.1.12, admin session in Chrome (own tab, closed at the end). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload by `upload.do?...&sysparm_target=sys_remote_update_set`. Preview: Succeeded, Inserted 15, Collisions 0, Total 15, 0 rows in `sys_update_preview_problem`. Commit: "Succeeded in 2 Seconds". Local set `057a532a83701b10d6401665eeaad3d5` complete, 15 `sys_update_xml` rows, `sys_update_set_log` 17 rows, all Info. |
| Q | PASS | `verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean (15 rows, 13 tables). Role, ACL, ACL role, variants, audience and audience link checked one by one too (below). |
| R | PASS | `/now/uibm-v10/home` as admin: the heading **"Agent view"**, tab title "UIBM V10 Restricted Home \| UIBM V10 Restricted". No console error. |
| B | PASS | Default variant URL `.../32a65690.../d03384c2.../d847e1ea...`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view". Agent variant URL `.../0a0fa4cb...`: canvas "Agent view". Page menu lists "UIBM V10 Restricted Home (2)": Agent and default. Variant settings of Agent: order 100, active, no conditions, Audiences "UIBM V10 Agents", order 0, Global, active. Experience overview: Global, Workspace App Shell, Roles `uibm_v10a_viewer`. Nothing saved. |
| S | not run | No natural change; the task is admin checks only. |
| N | not run here | Left for the impersonation step (see "For the N step"). |

## Pre-flight (all read-only, `now-sdk query -a pdi`), all as expected
1. `sys_scope` `sn_ui_builder` version `30.1.12`.
2. `sys_ux_page_registry` path `uibm-v10` or `uibm-v10/...`: no row.
3. `sys_user_role` `uibm_v10a_viewer`: no row.
4. `itil`: one row `282bf1fac6112285017366cb5f867469`.
5. `sys_security_acl` `now.uibm-v10.*`: no row.
6. `sys_ux_applicability` "UIBM V10 Agents": no row.

## Q details
- `sys_user_role` `6369678d78a34a7aae1310c5a23e0bd7`: name `uibm_v10a_viewer`, scope global.
- `sys_security_acl` `ece32480ef3a408eb3e023b9726ed52a`: `now.uibm-v10.*`, type `ux_route` (b9eb8a1b...), operation read, active true, admin_overrides true, decision_type allow.
- `sys_security_acl_role` `58abea3826a74cfea51faaa9852d0e8f`: one row, role `6369678d...` (`uibm_v10a_viewer`).
- `sys_ux_screen` for screen type `159c4fcd...`: `0a0fa4cb...` "UIBM V10 Restricted Home Agent" order 100, and `d847e1ea...` "UIBM V10 Restricted Home default" order 200; both active, `screen_condition` empty.
- `sys_ux_applicability` `cbe4b644...`: "UIBM V10 Agents", `role_names` itil, `roles` empty, `api_name` `global.UIBM V10 Agents`, active.
- `sys_ux_applicability_m2m_screen` `d39d1c37...`: audience `cbe4b644...` to screen `0a0fa4cb...`, order 0, active.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `uibm_v10a_viewer` (sys_id `6369678d78a34a7aae1310c5a23e0bd7`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-v10/home` |
| User with only `uibm_v10a_viewer` (`uibm.v10a.viewer`) | heading "Viewer view" |
| User with `uibm_v10a_viewer` + `itil` (`uibm.v10a.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.v.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- `sys_ux_applicability_m2m_screen` written with only `screen`, `applicability`, `order`, `active` and no `sys_domain`: imports clean and reads back as written; UI Builder shows the audience on the variant. Confirmed.
- The `sys_update_xml.type` label for that table: no preview problem. Harmless, as the answer said.
- Empty `<sys_policy/>` on every row: no problem.
- Admin sees "Agent view" (admin passes the audience role check): confirmed.
- The view of a viewer-only user, an agent and an itil-only user: not tested here (N step).

## Hand fixes
None.

## Prompt problems found
None that made a letter fail.
- Note (Section 15.3 / ID-029, cross-run): the audience name "UIBM V10 Agents" is the same in T10/A and T10/C. The path A pre-flight checks the name; the path C pre-flight does not. Applied in the order A then C, both rows now exist (see `T10/C/result.md`).

## Session state
The session's application scope (Global) and update set (Default [Global]) were not changed (seen in the header of the runtime page).

## Records made
The 15 rows of `records.json` (ids as written). Retrieved set `76ecf58363ccfc900653b9d6e90edb3e` (the sys_id comes from the file). Local set `057a532a83701b10d6401665eeaad3d5`. Files added: `readback/`.
