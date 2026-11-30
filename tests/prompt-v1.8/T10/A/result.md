# T10 path A (update set XML), result

**Status: PASS (admin checks).** N runs later in the shared impersonation step.

Tester run 2026-11-30, about 14:29 to 14:40 Denver. dev435256, UI Builder 30.1.12, admin. Path A was applied first (commit about 14:31), path C second (install 14:35).

| Letter | Status | Note |
|---|---|---|
| I | PASS | Upload, Preview "Succeeded", 0 rows in `sys_update_preview_problem`, Collisions 0, Total 15. Commit "Succeeded in 1 Second". Local set `9dbf533683b89b10d6401665eeaad300` complete, 15 `sys_update_xml` rows, `sys_update_set_log` 17 rows, all Info. |
| Q | PASS | `readback_global.sh` (12 commands, each with `-a pdi`), then `verify_readback.py ... --global --alias pdi`: 0 errors, 0 warnings, 0 notes, RESULT clean. Route ACL rows, role row, variants and audience read as written (below). |
| R | PASS (admin) | `/now/uibm-j10/home`: tab title "UIBM J10 Restricted Home", H1 "Agent view" (1512x30 at y 52). No console error (also after a reload). This is the heading the answer says admin gets. |
| B | PASS | Both editor URLs open read-only, no repair prompt, tree Body > Heading 1, Save greyed. Default variant canvas "Viewer view"; Agent variant canvas "Agent view", variant name "UIBM J10 Restricted Home Agent". Save not pressed. |
| S | not run | No natural change. |
| N | later | Shared impersonation step. |

## Pre-flight (answer step 0, run with the global `now-sdk -a pdi` commands)
- 0.1 UI Builder 30.1.12.
- 0.2 path `uibm-j10`: empty. 0.3 ACL `now.uibm-j10.*`: empty. 0.4 role `uibm_j10a_viewer`: empty. 0.5 `itil` = `282bf1fac6112285017366cb5f867469`. 0.6 app config: empty. 0.7 audience "UIBM J10 Agents": empty.
- All as expected. Path C was not yet installed, so this pre-flight had no cross-path rows to judge.

## Q details (CHECKS_AFTER_APPLY 1 to 5)
- `sys_security_acl` `ed86fd0a691a4d0a8d1c280854284c70`: `now.uibm-j10.*`, type `ux_route` (`b9eb8a1b873303002941b53046cb1234`), operation read, active true, admin_overrides true, decision_type allow, scope global.
- `sys_security_acl_role` `26b7c922ff6044caa2564ae6ef7f43b9`: role `95937f58c00b4e72b272d05d62647822` = `uibm_j10a_viewer`.
- `sys_user_role` `95937f58c00b4e72b272d05d62647822` `uibm_j10a_viewer`, global.
- `sys_ux_screen`: `f0436e54ce6649bb92226d4522adf595` "UIBM J10 Restricted Home Agent" order 100 active; `6fa6f4c5fade4024aa7ed542e6a2692b` "UIBM J10 Restricted Home default" order 200 active.
- `sys_ux_applicability` `734fc2ebda0a4b1db097681356b83d5a` "UIBM J10 Agents", `api_name` `global.UIBM J10 Agents`, `role_names` `itil`, `roles` empty, active.
- `sys_ux_applicability_m2m_screen` `74cb2c3321544eb2b99fb7db8e522f48`: screen = Agent variant, order 0, active. No V06 FILLED note.
- The answer checks the route ACL rows (CHECKS 4) and says "Do not judge the ACL by the UI Builder Roles field (ACC-014!)". Good.

## Manifest name
The answer names `uibm_j10_restricted.manifest.json` as "the manifest named on the tool's `manifest:` line"; the file is there. A re-run of `to_update_set.py` on a copy (scratchpad) printed `manifest: .../uibm_j10_restricted.manifest.json`, so the name matches. The answer quotes the `wrote ... 15 rows` line but not the `manifest:` line itself (small; the tool asks to quote both).

## For the N step
| What | Value |
|---|---|
| Role | `uibm_j10a_viewer` (`95937f58c00b4e72b272d05d62647822`) |
| Page URL | `https://dev435256.service-now.com/now/uibm-j10/home` |
| `uibm_j10a_viewer` only | "Viewer view" |
| `uibm_j10a_viewer` + `itil` | "Agent view" |
| `itil` only | Access Denied (tab title "Access Denied", "Security constraints prevent access to requested page") |
| path C role only | Access Denied |
| admin | "Agent view" (seen) |

## The answer's untested guesses and how they came out
- `sys_ux_applicability_m2m_screen` with only `applicability`, `screen`, `order` 0, `active`: imported clean, no V06 note, the variant is chosen for admin. Works.
- `sys_user_role` row copied from PV1-T10: imported and bound to the ACL. Works.
- Admin sees "Agent view": confirmed.

## Hand fixes
None.

## Saved command files
`readback_global.sh`: 12 of 12 `now-sdk` commands hold `-a pdi`; no placeholder, no invented alias. `readback_urls.txt`: 12 URLs, all with the host `dev435256.service-now.com` (v1.7 had `<instance>` here).

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10A-1 | The answer quotes the tool's `wrote` line but not its `manifest:` line; the tool output says "quote this name and the row count". Small. | 14.1 / tool output rules |
| T10A-2 | The read-back default is still the URL file; the answer now says to use the `now-sdk` commands "if `now-sdk --version` answers" (better than v1.7). The tester used the `now-sdk` file. No change needed. | 14.5, 15.1.1 A9 |

## Browser
Own tabs only. The first two tabs I opened (upload/commit, then run time and editor) dropped out of the tool's tab group while other testers worked, so the tool could not close them; they may still be open in Chrome. The last tab was closed. The session's current application (Global) and update set (Default [Global]) were not changed (header seen before and after).

## sys_ids created
The 15 rows of `records.json` (ids as written), plus retrieved set `635030b6f8527dbf44a0f78878d05ad0` and local set `9dbf533683b89b10d6401665eeaad300`. Added folder `readback/`.

## Generator notes, read after the results
- Notes 1 and 2 (no template for `sys_ux_applicability_m2m_screen`; no free-name rule for a new role on path A): the four-field m2m row and the role row both imported clean and work. The answer's extra "role name free" read (0.4) is a good addition; the prompt should add it to 15.3.
- Note 3 (A8/A9/A10): the answer gave both read-back files; the tester used the `now-sdk` file. Fine.
- Note 5 (admin sees the audience variant): confirmed again; the request says "(or admin)" and admin gets "Agent view".
- The generator's tool output shows the `manifest:` line, and the answer names the same file. Matches.
