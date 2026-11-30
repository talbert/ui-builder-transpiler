# T10 path C (Fluent), result, prompt v1.3

**Status: PASS (admin checks I, Q, R, B). S not run (banner noted). N waits for the impersonation step.**

Tester run 2026-11-30, about 00:36 to 00:45 Denver. dev435256, UI Builder 30.1.12. In `project/`: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi` (installed before T10/A was committed). No hand fix.

| Letter | Status | Note |
|---|---|---|
| I | PASS | Build: "Build completed successfully", `grep ERROR build.log` empty; no `dist/app/author_elective_update/`; 17 files in `dist/app/update/`; `xml_to_records.py` + `check_page.py` on the build: 0/0/0, clean. Install 00:37:38 to 00:37:46: "Installation completed", rollback context `47e02cba83f81b10d6401665eeaad339`, app `fd749aadab08a3cd3903f2dbb5b00481`. syslog "Duplicate entry" in the last 15 minutes: none. `sys_metadata` for the app: 17 rows (2 `sys_module` + 15), as the answer said. (The generator's own build log is kept as `build.gen.log`.) |
| Q | PASS | `verify_readback.py records.json readback --alias pdi`: 0 errors, 0 warnings, 1 note (V02: ACL role row under `e97ce0b624ae4e39a4e4a1f98cfea149`, made by `Acl()`; the answer expected it). RESULT clean. The audience `api_name` read back as written. |
| R | PASS | `/x/906694/uibm-w10/home` as admin: H1 **"Agent view"** (1512 x 30 at y 52), tab title "UIBM W10 Restricted Home \| UIBM W10 Restricted \| ServiceNow". No console error. This is the heading the answer says admin gets. |
| B | PASS | Default variant `/now/builder/ui/edit/experience/43c16216f3bd44e1b265f5e8670f39cc/88cfdd3a560040baada96c032863f7b2/04adc2ee7e5d4ff7bd0fb20e81b63fd5`: opens, no repair prompt, tree Body > Heading 1, canvas "Viewer view". Agent variant `.../77eb4863f91f484583e86f887ccf727f`: canvas "Agent view". Nothing saved. |
| S | not run | Path C. Editor banner on **both** variants: "Different application scope. The page is in UIBM W10 Fluent." with an "Edit in original scope" button (in v1.2 the first open showed "Private application scope ... can't be edited"). |
| N | not run here | Left for the impersonation step. |

## Pre-flight (read-only, about 00:37), all as expected
UI Builder `30.1.12`; company code `906694`; no registry with path `uibm-w10`; no role `x_906694_uibm_w10.viewer`; `itil` exists; no audience "UIBM W10 Agents" (in any scope); no `sys_app` `x_906694_uibm_w10`. The v1.2 problem T10-1 (no audience name check on path C) is fixed: this answer has the check.

## Q details (rows the task asks for)
- Role `sys_user_role` `fd07c67889a549a08aae015f155cb5de`: name `x_906694_uibm_w10.viewer`, suffix `viewer`, scope the app `fd749aadab08a3cd3903f2dbb5b00481`.
- Route ACL `sys_security_acl` `09096dae10d34dd2b3460ad29e30daed`: `x.906694.uibm-w10.*`, operation read, type ux_route (`b9eb8a1b873303002941b53046cb1234`), active true, admin_overrides true, decision_type allow.
- ACL role binding `sys_security_acl_role` `e97ce0b624ae4e39a4e4a1f98cfea149`: one row, role `fd07c678...` (this path's own role).
- Variants `sys_ux_screen` on screen type `b5efc0d2c5d8401b871c906f60dbf3e0`: `77eb4863...` "UIBM W10 Restricted Home Agent default" order 100, `04adc2ee...` "UIBM W10 Restricted Home default" order 200, both active, no condition.
- Audience `sys_ux_applicability` `71b8dbc510a144f889959fb887bd2077`: "UIBM W10 Agents", role_names `itil`, roles empty, api_name `x_906694_uibm_w10.UIBM W10 Agents`, active.
- Audience link `sys_ux_applicability_m2m_screen` `7c48b743c5e64ff883cdaa07ef7cfa97`: screen `77eb4863...`, applicability `71b8dbc5...`, order 0, active true.

## For the N step (impersonation, later)
| What | Value |
|---|---|
| Role of this path | `x_906694_uibm_w10.viewer` (sys_id `fd07c67889a549a08aae015f155cb5de`). Note: the name form changed from v1.2 (`x_906694_uibm_v10.uibm_v10_viewer`). |
| Page URL | `https://dev435256.service-now.com/x/906694/uibm-w10/home` |
| User with only that role (`uibm.w10c.viewer`) | heading "Viewer view" |
| User with that role + `itil` (`uibm.w10c.agent`) | heading "Agent view" |
| User with only `itil` (`uibm.w.itil`) | "Access Denied" tab title, lock picture, "Security constraints prevent access to requested page" |
| A `uibm.w10a.*` user (path A role only) | should get "Access Denied" here |
| admin | "Agent view" (seen here) |

## The answer's untested guesses and how they came out
- Scoped role name `x_906694_uibm_w10.viewer` with suffix `viewer`, written in full by hand (Fluent runs no business rule): stored as written; `Acl()` bound to it in the same install. Confirmed.
- `api_name` on the audience on path C (Section 6.5 trap 18 says "shown, not stored"): read back as written, no CHANGED. It is stored on this path (as in v1.2).
- Admin gets "Agent view": confirmed.
- Viewer-only and itil-only users: left for the N step.

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| T10C-1 | Section 6.5 trap 18 says the audience `api_name` is shown, not stored, and the answer marks it `[PARTLY_TESTED]`. On path C it was stored exactly as written (here and in v1.2). The trap can be narrowed. | 6.5 trap 18, 3.10 |

## Records left on the instance
App "UIBM W10 Fluent" `fd749aadab08a3cd3903f2dbb5b00481` (17 rows), rollback context `47e02cba83f81b10d6401665eeaad339`. No incident was read or changed. No user was made. Session scope and update set not changed. Added `readback/`, `install.log`, `build.gen.log` (generator's log; `build.log` is the tester's build) and `node_modules/` in `project/`.
