# UIBT-207: route ACL and public page details

**Status: PASS.** I (ACLs by update set), Q by HTTP 201, R as 5 users and as a guest. Batch X1-access3, 2026-11-28. Rows: `tests/uibt/_X1-access3/writes.js` (experiences "UIBM T207" `uibm-t207`, Workspace App Shell, and "UIBM T207P" `uibm-t207p`, Portal App Shell) and `gen_t207.py` (`on`, `off`; `out/`).

## 1. Scripted route ACL (`ux_route`, read, `advanced` = true, name `now.uibm-t207.<route>`)
| Route | Script | Role row | `canvas` | `a` | `ab` | `aonly` (no `canvas_user`) |
|---|---|---|---|---|---|---|
| `scr1` | `answer = gs.hasRole('uibm_t1_a');` | none | denied | page | page | **page** |
| `scr2` | `answer = false;` | `canvas_user` | denied | denied | denied | – |
| `scr3` | `answer = true;` | `uibm_t1_b` | denied | denied | page | – |
| `scr4` | `gs.hasRole('uibm_t1_a');` (no `answer =`) | none | denied | page | – | – |
| `scr5` | `answer = (gs.getUserName() == 'uibm.t1.a');`, `admin_overrides` false | none | denied | page | denied | – |
| `scr6` | same, `admin_overrides` true | none | denied | page | – | – |
`home` (no own ACL): `canvas`, `a` page; `aonly` denied. So: the route-level name rule is the same for a scripted ACL; it decides alone for its route (the `*` ACL with `canvas_user` is not asked); role row and script are joined with AND; a script without `answer =` counts by the value of its last expression. `admin` was not tried on `scr5`.

## 2. Portal App Shell and `auth_routes` = `{"custom404":"notfound","custom403":"denied","login":"signin"}`
| URL | guest | `canvas`, `a` | `ab` (has `uibm_t1_b`) |
|---|---|---|---|
| `/now/uibm-t207p/home` | lands on `/now/uibm-t207p/signin` (title "UIBM T207P", no content: the route is not public) | page | – |
| `/now/uibm-t207p/secret` (ACL role `uibm_t1_b`) | `/now/uibm-t207p/signin` | **heading "T207P-DENIED"** (page of route `denied`; URL stays) | page "T207P-SECRET" |
| `/now/uibm-t207p/nope` (no such route) | `/now/uibm-t207p/signin` | **heading "T207P-NOTFOUND"** (page of route `notfound`) | – |
All three keys work on this shell. On the Workspace App Shell they do nothing (UIBT-142); the document there always has `authRoutes` `custom403` / `custom404` of the parent app.

## 3. Public page with data (public ACL + audience "Public" on the variant)
| URL | guest sees | data calls of the guest |
|---|---|---|
| `/now/uibm-t207/pub` (Gen C copy, look-up on `incident`) | heading "T207-PUBLIC-LOOKUP clicks: 0" and "Log in" | `exec/macroponent` 200: `look_up_records_1` status 200, `{"results":[]}` (table ACL holds); `graphql` 200; `databroker/exec` 200 |
| `/now/uibm-t207/pubb` (page of UIBT-128, 9 brokers) | shell, "Log in"; headings empty | A 403; **D (ACL with no role) 403**; E and F: failure result; G, G2: `_results: []`; H, H3: 500; H2: failure result |
| `/now/uibm-t207p/pub` (portal shell) | heading "T207P-PUBLIC clicks: 0" | look-up `{"results":[]}`; `portal_appshell_menu_provider` 403 |
| `/now/uibm-t207/home`, `scr1` | `/session_timeout.do` | – |
The document of a public page lists only the public routes in `routes`, but names every other route of the experience in `forwardedRoutes` (`"scr1":"custom403"`, …).
**Switched off:** (1) the three links to the audience "Public" were deleted (guest then got the shell with no content); (2) update set "UIBM T207 acl off": the three ACLs are `active=false` with the role `uibm_t1_b`. Checked logged out: `/now/uibm-t207/pub`, `pubb`, `home` go to `/session_timeout.do`; `/now/uibm-t207p/pub` and `home` go to the route `signin` (not public, no content).

## 4. Dashboard viewport routes and `sys_ux_route_permission`
Six `sys_ux_app_route` rows with `parent_macroponent` = "Dashboard viewport" `3119f143532510102b54ddeeff7b126e`, element id `PGx19X02X1991xXimVEbm9pPYokBTAyq5`, no `app_config` (Table API insert as admin: 201). The rows are used by the record ACLs of `sys_ux_app_route` (read, write, delete) and `sys_ux_route_permission` (read, write), which call `UxFrameworkScriptables.evaluateRoutePermission(<route>, <parent_macroponent>, "read"|"write")`. Test: `GET` and `PATCH` of the route row with the Table API as each user.
| Route | Permission rows | `canvas` | `a` | `ab` |
|---|---|---|---|---|
| `dv0` | none | read 200, write 403 | 200 / 403 | 200 / 403 |
| `dv1` | `read`, all fields empty | **404** | **404** | **404** |
| `dv2` | `read`, users = `uibm.t1.a` | 404 | 200 / 403 | 404 |
| `dv3` | `write`, users = `uibm.t1.a` | 404 | 200 / **200** | 404 |
| `dv4` | `read`, roles = `uibm_t1_b` | 404 | 404 | 200 / 403 |
| `dv5` | empty `read` + `write` users = `uibm.t1.a` | 404 | 200 / 200 | 404 |
| normal route `uibm-t142` `rp2` (row `read`, users a) and `uibm-t207` `home` (no row) | | 404 | 404 | 404 |
A user sees a permission row only when the row gives that user access. So: the table is the share list of a saved dashboard route, as chapter 9 guessed; an empty `read` row means nobody (and it closes a route that was readable with no row at all); `write` includes read; roles work. The rows decide record access, not who can open a page. No page was rendered through the "Dashboard viewport" component.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| V-0090 (ch02 2.20; ch03; ch09; ch15; ch17a; ch17c; ch18): "The files do not show if an empty `read` row means all users or no user." | No user (`dv1`). | yes |
| V-0108 (ch03; ch15 15.8.1): "The rows changed nothing… Only the `ux_route` ACL decided." | Still true for page access. The rows act in the record ACLs of the route tables, and only for routes under "Dashboard viewport". | partly |
| V-0129 (ch03 3.21 q18), V-0330 (ch09 9.10.9; ch15 15.17): dashboard viewport route not tested | Tested by record access (table above). | yes |
| V-0584 (ch15 15.4.2) | A script-only route ACL opens its route for a user without `canvas_user` (`aonly` on `scr1`); other routes still need the wide ACL. | partly |
| V-0590 (ch15 15.4.11), V-0967 (ch18 18.7.8), V-1028 (ch18 18.12 q76): scripted route ACL; which call carries the decision | Section 1. The decision is in the HTML document (`forwardedRoutes`), see UIBT-200. | yes |
| V-0600 (ch15 15.10.2), V-0773, V-0774 (ch17a F-EXP-024), V-1031 (ch18 18.12 q79): the three `auth_routes` keys | Each value is a route name of the same experience, and each works on the Portal App Shell; not on the Workspace App Shell. | yes |
| V-0601 (ch15 15.10.3), V-0605 (ch15 15.17 q10): public page with data resources not tested | Section 3. Table ACLs and broker ACLs hold for the guest; a broker ACL with no role is closed for a guest. | yes |
| V-0802, V-0803 (ch17a F-ROUTE-012) | Section 1; a script with no `answer =` (as `now.sow.teams`) works by its last expression. | yes |
| V-0804 (ch17a F-ROUTE-015): route of a dashboard that a user made | Such a route row can be written by the Table API and its share rows work; the page side was not rendered. | partly |
| V-0807 (ch17a F-PRV-010): preview and impersonation | Not run (no impersonation in this batch). | not run |

## Records
See the batch file. `uibm-t207` routes by `ri`: 1 home, 2–7 scr1–scr6, 8 pub, 9 pubb, 0xa–0xf dv0–dv5. `uibm-t207p` (test code `27f`): 1 home, 2 notfound, 3 denied, 4 signin, 5 secret, 6 pub.
