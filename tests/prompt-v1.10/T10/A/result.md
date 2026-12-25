# T10 path A (update set XML, Global), result

**Status: PASS (admin checks only)**. The views of other users are not run yet; they wait for the final N step.

Tester run 2026-12-24, 23:12 to 23:29 Denver. dev435256, admin. No impersonation.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | Roles: one row, `itil` `282bf1fac6112285017366cb5f867469`, no `uibm_k10a_viewer`. Path `uibm-k10`, ACL `now.uibm-k10.*`, app config "UIBM K10 Restricted", audience "UIBM K10 Agents": no rows. |
| I | PASS | Preview "Succeeded in 1 Second", Inserted 15, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second". Local set `261f30f2835ddb50d6401665eeaad304` complete; 15 `sys_update_xml` rows; `sys_update_set_log` 17 rows, all Info. |
| Q | PASS | 12 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R (admin) | PASS (note) | `/now/uibm-k10/home` at 23:25: H1 "Agent view" in the normal navigation frame, as the answer says admin gets. No console error in either of 2 loads (14 warnings from platform modules in the first). Note: the heading touches the left edge of the window (x 0, no padding). |
| B | PASS | Both editor URLs opened at the first load. No repair prompt, no error badge. Tree: Body > Heading 1. Default variant "Viewer view", agent variant "Agent view". Save not pressed. |
| S | not run | |
| N | not run | Final impersonation step. |

## Q details
- `sys_user_role` `546d1143630a41d090fbd73e2e9d4b08`: `uibm_k10a_viewer`, Global.
- `sys_security_acl` `85a04b0a6d204ee886669572c778d627`: `now.uibm-k10.*`, `read`, active, `admin_overrides` true, `advanced` false, `decision_type` allow.
- `sys_security_acl_role` `d933d82d668b4a90a1d0def635d44cd8`: the new role.
- `sys_ux_screen`: agent `cebccad195ae452c9fbd464327b13ca7` order 100; default `c063fb25a59c48f898ad9a85776bced4` order 200.
- `sys_ux_applicability` `9d2803b6aa554e4288c5c03ca2a5a7a0`: `role_names` `itil`, `roles` empty, `api_name` `global.UIBM K10 Agents`.
- `sys_ux_applicability_m2m_screen` `4e8a0338e1c447fe9f44af6fcde3ec5d`: agent variant, order 0, active.

## For the N step
| Item | Value |
|---|---|
| Role | `uibm_k10a_viewer` (`546d1143630a41d090fbd73e2e9d4b08`) |
| Page URL | https://dev435256.service-now.com/now/uibm-k10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | "Access Denied" |
| admin | "Agent view" (seen) |

## Hand fixes
None. I corrected the path to `prompt/tools` for this folder, as the answer tells the user to do.

## Prompt problems found
None that made a letter fail. No page padding by default (see `../../T9/A/result.md`).

## Records left on the instance
The 15 rows of `records.json` (ids as written), retrieved set `46e72989c886485d7339f081b23222cb`, local set `261f30f2835ddb50d6401665eeaad304`. No incident touched.

## Files added in this folder
`readback/` (12 JSON files), `readback_commands.sh`.
