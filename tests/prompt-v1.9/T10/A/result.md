# T10 path A (update set XML, Global), result

Tester run 2026-11-30, about 15:40 to 15:48 Denver. dev435256, UI Builder 30.1.12, admin. Admin checks only (no impersonation; the N step runs later).

**Status: PASS (admin checks).** No hand fix.

| Letter | Status | Note |
|---|---|---|
| Pre-flight | PASS | All 7 reads as the answer expects (see below). |
| I | PASS | Upload, Preview 0 problems, 0 collisions, 15 inserted; Commit "Succeeded in 1 Second". Local set `c650f3f283bc9b10d6401665eeaad303` complete; 15 `sys_update_xml` rows; `sys_update_set_log` 17 rows, all Info. |
| Q | PASS | `verify_readback.py`: 0 errors, 0 warnings, 0 notes, RESULT clean (after the one-minute wait). Role row, route ACL, ACL role binding, two variants, audience and audience link all as written. |
| R (admin) | PASS | `/now/uibm-h10/home` shows "Agent view", as the answer says admin gets. No console error. |
| B | PASS | Both editor URLs open with no repair prompt. Tree: Body > Heading 1, no extra group node. Agent variant shows "Agent view", default variant shows "Viewer view". No Save pressed. |
| S | not run | No natural change. |
| N | later | The final impersonation step. |

## Pre-flight
I used the answer's option (a global `now-sdk`, always with `-a pdi`) in place of the list URLs. Results: `sn_ui_builder` 30.1.12; no registry with path `uibm-h10` or a child path; no ACL `now.uibm-h10.*`; no role `uibm_h10a_viewer`; `itil` = `282bf1fac6112285017366cb5f867469`; no Global app config "UIBM H10 Restricted"; no audience "UIBM H10 Restricted Agents".

## Q details
- `sys_user_role` `0b0b6ebbf82f4e398e70f5a4e6358f56`: `uibm_h10a_viewer`, Global.
- `sys_security_acl` `6f9cb7c7203c412f842ba880218a84ee`: `now.uibm-h10.*`, type `ux_route`, `read`, active, `admin_overrides` true, `advanced` false, `decision_type` allow, Global.
- `sys_security_acl_role` `8a1527a6f3c344dea1f0838f920867d1`: role `uibm_h10a_viewer`.
- `sys_ux_screen`: agent `1dd4080bb4354f9eb8fa10872cf94961` order 100; default `160e042ec4fa4e8fbfca14716bd6152b` order 200.
- `sys_ux_applicability` `2eaa33a7be3446d8b47ac32818acae21`: `role_names` `itil`, `roles` empty, `api_name` `global.UIBM H10 Restricted Agents`.
- `sys_ux_applicability_m2m_screen` `c9969d7025d84e919f0391c149884918`: screen = agent variant, order 0, active.

The answer checks the route ACL rows (`sys_security_acl` and `sys_security_acl_role`), not the UI Builder Roles field (ACC-014!). The answer names the manifest file `uibm_h10_restricted.manifest.json`; that is the file in this folder that the tool wrote. Saved command files: `readback_global.txt` has `-a pdi` in all 12 commands; `readback_urls.txt` has the real host in all 12 URLs. No placeholder, no invented alias.

## For the N step
| Item | Value |
|---|---|
| Role | `uibm_h10a_viewer` (`0b0b6ebbf82f4e398e70f5a4e6358f56`) |
| Page URL | https://dev435256.service-now.com/now/uibm-h10/home |
| Viewer-only user | "Viewer view" |
| Viewer + itil user | "Agent view" |
| itil-only or no-role user | Access Denied (tab title "Access Denied", "Security constraints prevent access to requested page") |
| admin | "Agent view" (seen) |

## The answer's untested guesses and how they came out
- Audience link row (`sys_ux_applicability_m2m_screen`) from Section 11.3 / ACC-026, no Appendix A template: imported clean, read back as written, and admin gets the agent variant. Confirmed for admin; non-admin views wait for N.
- Admin sees "Agent view": confirmed.

## Hand fixes
None.

## Prompt problems found
None.

## Notes
- The retrieved set row keeps the `sys_created_on` of the file (2026-11-30 15:30 Denver), not the upload time. That is how the XML is made, not a fault.
- The session's current application and update set were not changed (header shows Global / Default [Global]).
- Path `uibm-h10` is also used by T10/C (`/x/906694/`); no clash.

## Records left on the instance
The 15 rows of `records.json` (ids as written), retrieved set `5a3d70515fd05035971b5f4b7d9c77b7`, local set `c650f3f283bc9b10d6401665eeaad303`. No incident touched. Added `readback/` in this folder.

## After reading gen-notes.md
The generator listed 8 unclear places. What this run shows about them:
- Item 1 (no Appendix A template for the audience link row): the four fields it wrote (`screen`, `applicability`, `order`, `active`, no `sys_domain`) import clean, read back clean and work for admin. The template gap is still a prompt gap (Section 3.10, 11.3, Appendix A).
- Item 3 (no "new role name is free" read on path A): the generator added it itself; it was empty here, so what a commit does with an existing role name was not tested.
- Item 6 (second run of `verify_readback.py` without `--urls`): the command the answer gives (no `--urls`) worked and gave the result above.
- Items 2, 4, 5, 7, 8: not testable by the admin checks; no effect on this run.
