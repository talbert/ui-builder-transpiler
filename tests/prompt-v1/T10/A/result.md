# T10 / A: "UIBM P10 Restricted" (update set XML, Global, new role `uibm_p10_viewer`)

**Status: PASS** for I, Q, R (admin), B. **N and the variant checks for non-admin users: NOT RUN** (they need logins as other users; owner steps below). No hand fix. S not run.
Tester run 2026-11-29, about 10:48 to 10:55 Denver, dev435256, UI Builder 30.1.12. Applied before T10/C, so its pre-flight was clean.

## Pre-flight
UI Builder 30.1.12 (via `sys_scope`); path `uibm-p10` free; role `uibm_p10_viewer` free; `itil` exists; audience "UIBM P10 Agents" free. All as expected.

## I
- Retrieved set `863375a2971d30b3e17705d0bb6ad8e1` -> preview: 0 problems, 17 rows -> commit. The first commit try showed "Update set preview and commit are unavailable because another ..." (another tester's commit was running); a retry a minute later worked.
- Local update set `87b1a1668330d710d6401665eeaad3da` (complete). `sys_update_set_log`: 19 rows, no row with status other than Info. `sys_update_xml`: 17 rows.

## Q
- `verify_readback.py`: clean (0/0/0) for all 17 rows.
- Role `fd40b260a05943cd20cc2325393095ef`: name and suffix `uibm_p10_viewer`, scope global, grantable true, can_delegate true, elevated_privilege false, assignable_by empty.
- ACL `b5cadf7156a2fc4d537d5d97ccb0174c` `now.uibm-p10.*`, active, admin_overrides true, allow; role row `efd66eae0414e98849c1c447ac25cdb1` -> `uibm_p10_viewer`.
- Audience `84b7b60d4811ca9a80399a6603a3c07e`: `role_names` `itil`, `roles` empty, `api_name` `global.UIBM P10 Agents`, active. Link row `dc6db96e919ac1298d6b00f07faeeda9` -> screen `e58d4b0ea145c54e794fed94a94dc034`, order 0.

## R (admin)
URL `/now/uibm-p10/home`: heading **"Agent view"** (admin matches the `itil` audience, as the answer predicted). No console error. After T10/C was installed the same URL still serves this experience (page HTML holds registry `032df2be...` and macroponent `89b820bb...`, not the Fluent ones).

## B (no Save)
- Overview `/now/builder/ui/experience/032df2be3581a1571a2a1e589e6c3cb5`: scope Global, Roles `uibm_p10_viewer`; page "UIBM P10 Restricted Home(2)" with variants "UIBM P10 Restricted Home Agent" (order 100, Audiences 1) and "UIBM P10 Restricted Home default" (order 200).
- Editor of the Agent variant (`.../370eb938e8756e5d98f06524d444a064/e58d4b0ea145c54e794fed94a94dc034`): no repair prompt, Body > Heading 1 "Agent view".

## N and variant checks: what the owner must do
The tester did not create users, set passwords or log in as anyone (the brief forbids impersonation and typing passwords; creating accounts was left to the owner).
1. Create three users (System Security > Users > New), set a password yourself, and give roles:
   - "UIBM P10 Viewer" (user ID e.g. `uibm.p10.viewer`): role `uibm_p10_viewer` only.
   - "UIBM P10 Agent" (`uibm.p10.agent`): roles `uibm_p10_viewer` and `itil`.
   - "UIBM P10 Itil only" (`uibm.p10.itil`): role `itil` only (for the refusal case).
2. Log in as each in a private browser window (not in the shared admin window, so the admin session stays signed in), open `https://dev435256.service-now.com/now/uibm-p10/home`, and read the page text:
   - UIBM P10 Viewer -> heading **"Viewer view"**.
   - UIBM P10 Agent -> heading **"Agent view"**.
   - UIBM P10 Itil only -> **"Access Denied"** (or the platform's no-access page), not a heading.
3. Optional: the same three logins on `https://dev435256.service-now.com/x/906694/uibm-p10/home` check T10/C (same expected results; both ACLs use the same role row, see T10/C result).
4. Write the results into this file under a heading "N (owner)".

## sys_ids created
The 17 row sys_ids in `answer.md` (unchanged), `sys_remote_update_set` `863375a2971d30b3e17705d0bb6ad8e1`, `sys_update_set` `87b1a1668330d710d6401665eeaad3da`.
