# T10 path A (update set XML, Global), round 2, result

**Status: PASS (admin checks only)**. The views of other users are not run; they wait for the last step.

Tester run 2026-12-25, 00:56 to 01:24 Denver. dev435256, admin. No impersonation.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 6 reads of step 1 as the answer expects: path `uibm-l10`, ACL `now.uibm-l10.*`, role `uibm_l10a_viewer`, audience and experience name free; `itil` one row. No rebuild. |
| I | PASS | Retrieved set `d0801cfdbdc6e407f373288298a8df07`: Preview "Succeeded in 3 Seconds", Inserted 15, Updated 0, Deleted 0, Collisions 0, 0 rows in `sys_update_preview_problem`. Commit "Succeeded in 1 Second" (01:07). Local set `ac9791ba83911f50d6401665eeaad3ff` complete, 15 `sys_update_xml` rows, `sys_update_set_log` 17 rows, all Info, 0 Error. |
| Q | PASS | 12 read-back commands, all with `-a pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. |
| R (admin) | PASS | `/now/uibm-l10/home` at 01:16, first load: H1 "Agent view" at x 16, y 68 in the normal platform frame, as the answer says admin gets. No console error. |
| B | PASS | Both editor URLs opened at the first load (20 s each). No repair prompt, no error badge. Tree: Body > Heading 1 in both. The canvas starts with "View" (default variant) and "Agen" (agent variant); a tip of the platform covers the rest. Body padding 16px. Save disabled, not pressed. Editor console not read. |
| S | not run | |
| N | not run | The last step, by impersonation. |

## Q details
- `sys_user_role` `0fabd42eb8684dc7bc00a1ee236a24db`: `uibm_l10a_viewer`, Global.
- `sys_security_acl` `098349f6952447f89f830ba2679bb190`: `now.uibm-l10.*`, active, `admin_overrides` true, `advanced` false, `decision_type` allow; one role row `f0d57245e63c46c58f5115aebd56c24b` with the new role.
- `sys_ux_screen`: agent `7df1e524d53e411685e9234da1e6f37b` order 100; default `874f8a153795448d8ee263728c8d5739` order 200.
- `sys_ux_applicability` `7fffe9903ab843a292a858383bb22850`: `role_names` `itil`, `roles` empty, active.
- `sys_ux_applicability_m2m_screen` `d6016d973f904a74bd227ffe3c65b5dc`: active, order 0.

## For the N step
| Item | Value |
|---|---|
| Role | `uibm_l10a_viewer` (`0fabd42eb8684dc7bc00a1ee236a24db`) |
| Page URL | https://dev435256.service-now.com/now/uibm-l10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | "Access Denied" |
| admin | "Agent view" (seen) |

Step 6 of the answer (give the role to users) was not done here: no user has the role yet.

## Hand fixes
None. I filled in the two paths (`cd` and `T`), as the answer tells the user to do.

## Prompt problems found
None.

Not checked: a phone width (the Chrome window is shared with other testers, 1070 x 798).

## Left on the instance
The 15 rows of `records.json` (ids as written), the retrieved set and the local set above. No incident touched.

## Files added
`readback/`, `readback.sh`, `result.md`.
