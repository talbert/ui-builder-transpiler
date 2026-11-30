# T12 / A-scoped: "UIBM P12 Scoped" (update set XML, scoped app "UIBM Scope Test A", `x_906694_uibm_a`)

**Status: PASS** for I, Q, R, B (no hand fix). **Pre-flight: 1 mismatch** (app version 0.0.1, the answer expected 1.0.0); no visible effect. S not run. N not run (owner step).
Tester run 2026-11-29, about 10:35 to 10:50 Denver, dev435256, UI Builder 30.1.12.

## Pre-flight
| Check | Expect | Seen |
|---|---|---|
| UI Builder version | 30.1.12 | 30.1.12 (via `sys_scope`) |
| Path `uibm-p12a` free | no rows | no rows |
| `itil` sys_id | `282bf1fac6112285017366cb5f867469` | same |
| App `6388e0404f5e45199962da3ba184869c` | "UIBM Scope Test A", `x_906694_uibm_a`, version 1.0.0 | name and scope ok, **version 0.0.1**; `source` = `x_906694_uibm_a` (matches the file's `unique_name` prefix) |
| Company code | 906694 | 906694 |

## I
Retrieved set `e845d84dcbc9bf806be4661ec429a6d6` (application_version 1.0.0 as written) -> preview 0 problems, 12 rows -> committed. Local update set `3e00e1aa83fc9710d6401665eeaad301` (application = the app, complete). Log "in scope UIBM Scope Test A", 12 loads, no Error.

## Q
`verify_readback.py`: clean (0/0/0). All rows in scope `6388e0404f5e45199962da3ba184869c`. ACL `cd010264e20a55da36c3a87ac801167a` `x.906694.uibm-p12a.*`, active, admin_overrides true, allow; role row `138a7ec54f0b14fc965c9c2dc69ca1c0` -> `itil` (a Global role, as the answer said).

## R (admin)
URL: `/x/906694/uibm-p12a/home`. Heading "Scope test P12", button "Say hello"; click shows info banner "Hello". No console error. The header showed the platform's "Application scope: Global / Update set: Default [Global]" picker banner (the page is in another scope than the session; the tester did not change either).

## B (no Save)
- Overview `/now/builder/ui/experience/f8af3744361821c5ade8ff68db426661`: URL path `/x/906694/uibm-p12a/`, scope "UIBM Scope Test A", **Roles "No roles found"** (as the answer predicted, ACC-014).
- Editor by URL: "Different application scope. The page is in UIBM Scope Test A." banner (read-only), no repair prompt, Heading 1 + Button 1, client script "UIBM P12 Scoped Show Hello", Button clicked -> Execute - Client script "UIBM P12 Scoped Show Hello".

## N (owner step)
As a user with `itil`: `/x/906694/uibm-p12a/home` opens. As a user without `itil`: "Access Denied".

## sys_ids created
The 12 row sys_ids in `answer.md`, unchanged. `sys_remote_update_set` `e845d84dcbc9bf806be4661ec429a6d6`, `sys_update_set` `3e00e1aa83fc9710d6401665eeaad301`.
