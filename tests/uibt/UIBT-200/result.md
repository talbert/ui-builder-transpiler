# UIBT-200: generated pages and rules as users without the admin role, part 2

**Status: PARTIAL.** Letter R as real logins (no impersonation). No page rows written; two users added. Batch X1-access3, 2026-11-28, dev435256, UI Builder 30.1.12. Method and records: `notes/instance/uibt-results-X1-access3.md`, `tests/uibt/_X1-access3/` (`probe3.js`, `writes.js`, `raw-log.md`).

## Who gets what
| URL | `none` (no role) | `canvas` (`canvas_user`) |
|---|---|---|
| `/x/906694/uibm-t120/home`, `/x/906694/uibm-t120a/home`, `/now/uibm-t120g/home` (UIBT-120) | Access Denied; the brokers still answer in `exec/macroponent` ("TT10 private=true broker ran in scope x_906694_tt10", "incident count 0") | page; the `private` broker of TT10 runs from the other scope and from Global; read brokers: "incident count 0"; on `t120a` the insert broker says "canCreate false, insert returned null" |
| `/now/uibm-t50/record/incident/0c67…` (UIBT-126) | Access Denied (page brokers still run) | page frame "UIBM T50 Record Default", text "Record not found" (no table access to the incident) |
| `/now/uibm-t137/home` | title "Home", text "Security constraints prevent access to requested page" | page "UIBM T52 custom page", menu entry "UIBM T137 P1 list" |
| `/now/uibm-t137/simplelist/incident/params/list-title/UIBM T137 P1/query/priority=1` | Access Denied | list page with the title, "0 UIBM T137 P1 records" |
| `/now/uibm-t50/home/params/sys-id/20f5…/edit/false`, `/now/uibm-t50/uibm-t107a` (dashboards of UIBT-107) | Access Denied | "You do not have permission to access this dashboard at the moment" (`uibm-t107a`: title "Dashboard not found") |
| `/now/uibm-t50/uibm-t107b` | Access Denied | list page, "0 UIBM T107B incidents records" |
| `/now/uibm-t50/uibm-t107c` | Access Denied | page, "UIBM T107C no cards" |
| `/now/uibm-t107d/home` (portal shell) | title "UIBM T107D Portal Experience", no text | page "UIBM T52 custom page" |
| `/now/uibm-t1c-portal/home`, `/now/uibm-t1c-header/home` (Create dialog, empty Roles) | "404: The page you are looking for could not be found." | same |
| `/now/uibm-t1c-bread/home`, `/now/uibm-t1c-uxr2/home` (same) | "Not found" / "Page not found" | same |
| `/now/uibm-t09/home` | Access Denied; look-up answer `{"results":[]}` | Access Denied; `{"results":[]}` |
| `/now/uibm-t128/home` | Access Denied; A 403, D ran, E and F failure result, G and G2 no rows, H 500, H2, H3 ran | page (as in UIBT-128) |
| `/now/uibm-t27/home` | Access Denied; all three brokers 403 | not read |
`aonly` (role `uibm_t1_a`, no `canvas_user`) on `/now/uibm-t128/home`: Access Denied on screen, and brokers A, D, E, H, H3 ran ("T128 broker A ran for the T128 page as uibm.t2.aonly"). `ab` on `/now/uibm-t137/home`: page.
A guest on `/now/uibm-t1c-portal/home` and `/now/uibm-t107d/home`: `/session_timeout.do`.

## Which call carries the refusal
No API call. The HTML document of the URL holds `uxGlobals.experienceConfigs['now/uibm-t09'].appRouteConfiguration` = `{"authRoutes":{"custom404":"custom404","custom403":"custom403"}, "errorPages":{}, "forwardedRoutes":{"home":"custom403"}, "landingPath":"home", "routes":{}, ...}`. The browser then asks `POST /api/now/uxframework/macroponent_drivers` and gets `rootMCPId` `af143fff775330105d57a2059f5a99b3` (page macroponent "custom403", scope `polaris_app_shell`). Every call is HTTP 200; no answer holds the text "Security constraints" or a 403 for the route. The same document has `requests[...] = {"forOffDocumentEvaluation":true,"macroponentSysId":"<the real page>", ...}` and a script tag for the page bundle, which is why the page data is still asked for.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| V-0004 (ch00-front Limits; ch03; ch13; ch14; ch15 15.4; ch18 18.6, 18.12): "No user without the admin role opened these pages, so the access result is not tested." | The pages of UIBT-120, 126, 137 and 107 were opened by a user with `canvas_user` and by a user with no role (table above). Buttons were not clicked. | partly |
| V-0072 (ch02 2.5; ch18 18.12 q147): ACL `now.<path>.*` with no role row when Roles is empty; the access result was open | That ACL is scripted (`isLoggedIn()`). A logged-in user with no role passes the route check; a guest does not. | yes |
| V-0227 (ch06 6.3.11; ch14 Case B; ch18): `package_private` include from another scope, user without admin not tested | The cross-scope pages open and their brokers (also the `private` one) run for `canvas`. The include buttons need a click; not clicked. | partly |
| V-0228 (ch06 6.5.1), V-0936 (ch17c 17c.11): `api.context.session.user` during an impersonation | Not run: this batch may not impersonate. | not run |
| V-0328 (ch09 9.10.4; ch18 18.6.5): imported dashboard rows, "Only `admin`…" | `canvas`: "You do not have permission to access this dashboard at the moment". The imported dashboard has no share for other users. | yes |
| V-0340 (ch09 9.15): audience sys_id in `wbApplicabilityConfigId` changed nothing for admin | `canvas` and `ab` also get the page and the menu entry. The audience has no roles, so no user is outside it. | partly |
| V-0372 (ch10 10.12.9): "No user other than `admin` opened the pages." | `canvas` gets the record page frame, but "Record not found" (no table access). The buttons were not seen. | partly |
| V-0373 (ch10 10.12.10): UXF client action on a list, admin only | `canvas` gets the list page with 0 records; the action needs a selected row. | no |
| V-0587 (ch15 15.4.9) | Same rule again for 11 more pages: own ACL role, else `canvas_user`; no role = refused. | yes |
| V-0607 (ch15 15.17 q27): "Not tested" | See "Which call carries the refusal" and the data finding; table ACLs and broker ACLs hold on a refused page. | partly |

## Records
Users `uibm.t2.aonly` and `uibm.t2.itil` (see the batch file). No other row for this test.
