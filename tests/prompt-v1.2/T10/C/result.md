# T10 path C (Fluent), result, prompt v1.2

**Status: PASS (admin checks I, Q, R, B). S not run. N waits for the impersonation step.**

Tester run 2026-11-29, about 19:32 to 19:36 Denver (after T10/A was committed). dev435256, UI Builder 30.1.12. `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi` in `project/`. No hand fix. The role clash of v1.0 is gone: this path has its own role.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", no ERROR line; no `dist/app/author_elective_update/`; 17 files in `dist/app/update/`; `xml_to_records.py` + `check_page.py` on the build: clean. Install: "Installation completed" (rollback context `ca0b9fea83701b10d6401665eeaad306`). syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` for the app: 17 rows (2 `sys_module` + 15), as the answer said. |
| Q | PASS | `verify_readback.py records.json readback/ --alias pdi`: 0 errors, 0 warnings, 1 note (V02: the ACL role row is under `d1e671025fc9459abb9cd3f6290bf145`, made by `Acl()`; expected by the answer). RESULT clean. |
| R | PASS | `/x/906694/uibm-v10/home` as admin: the heading **"Agent view"**, tab title "UIBM V10 Home \| UIBM V10 Restricted" (the path C page, not the path A page). |
| B | PASS | Default variant URL `.../bfab6d13.../20557f25.../7e0c8cfe...`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view". Agent variant `.../ac45570e...`: canvas "Agent view". Nothing saved. |
| S | not run | Path C. Editor banner: on the default variant "Private application scope. The page is in the UIBM V10 Fluent application scope and can't be edited."; on the agent variant (opened next, same tab) "Different application scope. The page is in UIBM V10 Fluent." with an "Edit in original scope" button. |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only), all as expected
UI Builder `30.1.12`; company code `906694`; no `sys_app` `x_906694_uibm_v10`; no registry with path `uibm-v10` (before T10/A); no role `x_906694_uibm_v10.uibm_v10_viewer`; `itil` exists. (Run before T10/A was applied. The path check would still pass after it: the T10/A registry is in the `/now/` root.)

## Q details
- `sys_user_role` `df8591041d974303a44b5d734d3241f6`: name `x_906694_uibm_v10.uibm_v10_viewer`, suffix `uibm_v10_viewer`, scope the app `f49e32618f2b1d90288fa8ab1845fe7b`. The row the answer wrote, not another one.
- `sys_security_acl` `efcbc83de4ef41bebbebea99a9cb986d`: `x.906694.uibm-v10.*`, `ux_route`, read, active true, admin_overrides true, advanced false, decision_type allow.
- `sys_security_acl_role` `d1e671025fc9459abb9cd3f6290bf145`: one row, role `df859104...` (this path's role).
- `sys_ux_screen`: `ac45570e...` "UIBM V10 Home agent" order 100 and `7e0c8cfe...` "UIBM V10 Home default" order 200, both active.
- `sys_ux_applicability_m2m_screen`: audience `12e1bf09...` to screen `ac45570e...`, order 0, active.
- `sys_ux_applicability` `12e1bf09...`: "UIBM V10 Agents", `role_names` itil, `api_name` `x_906694_uibm_v10.UIBM V10 Agents`, scope the app.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `x_906694_uibm_v10.uibm_v10_viewer` (sys_id `df8591041d974303a44b5d734d3241f6`) |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-v10/home` |
| User with only that role (`uibm.v10c.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.v10c.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.v.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.v10a.*` user (path A role only) | should get "Access Denied" here: the two paths' roles are separate |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- Full role name `x_906694_uibm_v10.uibm_v10_viewer` written by hand (Fluent runs no business rules): stored as written, ACL binds to it. Confirmed.
- `Acl()` finds the role made by `Record()` in the same install: yes, the ACL role row names `df859104...`.
- Row count 17 including 2 `sys_module` rows: confirmed.
- A written `api_name` on the audience: the Table API reads back `x_906694_uibm_v10.UIBM V10 Agents`, equal to what was written. (Whether it is stored or computed is not shown by this read.)
- "The experience may show Roles: No roles found": it showed **`uibm_v10a_viewer`**, the role of the path A experience, not this path's role (see "New platform fact" in `results-T10.md`). The ACL of this path is still the one bound to `x_906694_uibm_v10.uibm_v10_viewer`.
- The access by role: not tested here (N step).

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | The path C pre-flight does not check that the audience name is free (ID-029). The path A answer does (its check 6). Here the name "UIBM V10 Agents" was already used by T10/A; the install made a second row with the same name in the app scope (api_name differs by scope prefix). No visible harm, but the two answers disagree on the check. | 15.3, ID-029, 14.4 pre-flight table |
| 2 | ACC-014 says UI Builder shows the role or "No roles found". It can show the role of **another** experience: the one whose Global route ACL `now.<path>.*` has the same path. Add this to ACC-014 and to the line in Section 10.2 (v1.0 problem 4, now proven with two different role names). | 10.2, ACC-014! |

## Session state
Application scope Global and update set Default [Global], not changed. The editor was opened by URL only; the application was not selected.

## Records made
App "UIBM V10 Fluent" `f49e32618f2b1d90288fa8ab1845fe7b` with 17 `sys_metadata` rows; rollback context `ca0b9fea83701b10d6401665eeaad306`. Files added or rewritten: `project/build.log`, `project/install.log`, `built.json` (rewritten by the answer's step), `readback/`.
