# UIBT-142: route permissions and public pages

**Status: PASS, with two points only partly settled (`auth_routes`).** Batch N-access2, 2026-11-28.
Rows: `tests/uibt/_N-access2/writes.js` (experience "UIBM T142", path `uibm-t142`, registry `71420070c0de83b0d310d6401665eeaa`) and `gen_t142.py` (`on`, `off`).

## Route permissions (`sys_ux_route_permission`, Table API insert as admin: 201)
| Route | Row | none | canvas | a | b |
|---|---|---|---|---|---|
| `rp0` | no row | denied | page | page | – |
| `rp1` | `read`, no user | denied | page | page | – |
| `rp2` | `read`, users = `uibm.t1.a` | denied | **page** | page | page |
| `rp3` | `write`, users = `uibm.t1.a` | denied | page | page | – |
| `rp4` | `read`, roles = `uibm_t1_b` | denied | **page** | page | page |
The rows change nothing for a normal page route: they neither open a route (user with no role) nor close one. Only the `ux_route` ACL decided.

## `auth_routes`
Value `{"custom404":"notfound","custom403":"denied"}`, later plus `"login":"signin"`; the three routes exist and have pages.
- Unknown URL `/now/uibm-t142/nope`: "Not found | UIBM T142", text "Page not found" for every user. The page of route `notfound` was not shown.
- Refused route `/now/uibm-t142/secret` (ACL `now.uibm-t142.secret`, role `uibm_t1_b`): standard "Access Denied". The page of route `denied` was not shown.
- `login`: a logged-out browser still goes to `/session_timeout.do` ("You are not logged in, or your session has expired. Redirecting to the login page") on `home`, `nope` and `signin`. After the key was set, the public page showed the extra text "Log in" (not seen in the run before). Not looked into further.
So on the Workspace App Shell the three keys did not swap any page.

## Public page (logged out, after `logout.do`)
| Stage | `/now/uibm-t142/pub` (variant with the audience "Public" `7ec133e6…`) | `/now/uibm-t142/pub2` (no audience) |
|---|---|---|
| 1: audience only, no own ACL | `/session_timeout.do` | `/session_timeout.do` |
| 2: + ACL `now.uibm-t142.<route>` (`ux_route`, `read`) with the role `public` | **page**: title "UIBM T142 pub \| UIBM T142 \| ServiceNow", heading "T142-PUBLIC-AUDIENCE clicks: 0"; calls `exec/macroponent`, `databroker/exec`, `graphql` all 200 | shell only: title "UIBM T142 \| ServiceNow", no content, no error text |
| 4: ACLs set to `active=false`, role `uibm_t1_b` | `/session_timeout.do` | `/session_timeout.do` |
Rows that make a page public: (1) a `ux_route` ACL that covers the route (route-level is enough) with a `sys_security_acl_role` row to the role `public` (`b0593b350a0a0aa7001d689e4542dc28`); (2) a `sys_ux_applicability_m2m_screen` row from the variant to an audience that holds the role `public`. Both are needed. Not needed: `sys_ux_page_registry.auth_routes`, any `sys_public` row (the only match is `auth_aiux_redirect`), another app shell. Other routes of the experience stay closed. Logged-in users with `canvas_user` open `pub` and `pub2`.
Stock check: `/now/documents/x` answers a logged-out browser with "Document Permalink | ServiceNow".

**End state: not public.** ACLs `now.uibm-t142.pub` (`41345d90b93a0d594ef46701b4dc54cb`) and `now.uibm-t142.pub2` (`e3f8a78fff5d76f9ad972052eceaf2c1`) are `active=false` and their role rows point at `uibm_t1_b`; checked with now-sdk and in the logged-out browser (all three URLs go to `/session_timeout.do`). The audience link `71420b40…` and `auth_routes` (three keys) are still in place.
Side finding: the "off" file had no `update_guid_history` of the local rows, so the preview gave 4 errors "Found a local update that is newer than this one". A second file with the local pairs (`out/uibm-t142-off2.xml`) committed clean. `sys_update_preview_problem.status` cannot be set through the Table API (200, value unchanged).

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0090 (ch02; ch03 3.10 question 18; ch09; ch15 15.9 question 20; ch17a F-ROUTE-013; ch17c; ch18): "The files do not show if an empty `read` row means all users or no user." | For a normal page route the rows have no effect at all, empty or filled. Dashboard viewport routes (where the ACL scripts call `evaluateRoutePermission`) were not tested. | partly |
| U-0674 (ch15 15.10.2): "Each value looks like a route name of the same experience. No source confirms that." | Routes with these names did not replace the 404 or 403 screen of the Workspace App Shell. | no |
| U-0675 (ch15 15.10.2): "So the notes do not show which exact step makes a route public." | The ACL with the role `public` plus the public audience on the variant. `auth_routes` is not part of it. | yes |
| U-0805 (ch17a F-EXP-024, public routes JSON) | Same as U-0674; only the "Log in" text appeared with the `login` key. | partly |
| U-0849 (ch17a F-VAR-018, public audience): "Not checked by us" | Checked: needed, and not enough alone. | yes |

## Records
Routes of `uibm-t142` (ri 1 to 0xc): home, rp0–rp4, secret, notfound, denied, signin, pub, pub2. Route permissions `714202a0…`, `714203a0…`, `714204a0…`, `714205a0…`. Update sets: "UIBM T142 public on" `78f658fe187f86dbfb8a80cfa1d8e71d` (committed), "UIBM T142 public off" `84bff99de84ecaf4fbd4c699036f9dc9` (previewed, NOT committed; do not commit it), "UIBM T142 public off2" `c15ad0eab77990e84ea76191c2d0f5fd` (committed).
