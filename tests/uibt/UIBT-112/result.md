# UIBT-112: route ACL details

**Status: PASS (I, Q, R as 5 users, B read only).** Batch N-access2, 2026-11-28.
Files: `gen_t112.py` (writes `out/uibm-t112-global.xml`, 49 rows, with the UIBT-128 rows, and `out/uibm-t112-tt10.xml`, 20 rows). Both: preview 0 problems, committed.

## What was written
| Experience | Scope | ACL (`ux_route`, `read`) | Role |
|---|---|---|---|
| UIBM T112W `/now/uibm-t112w` (routes `home`, `other`) | Global | `now.uibm-t112w.*` and the route-level `now.uibm-t112w.home` | `uibm_t1_a` / `uibm_t1_b` |
| UIBM T112X `/x/906694/uibm-t112x` | `x_906694_tt10` | `x.906694.uibm-t112x.*` | `uibm_t1_a` |
| UIBM T112Y `/x/906694/uibm-t112y` | `x_906694_tt10` | `now.uibm-t112y.*` (wrong prefix) | `uibm_t1_a` |
| (UIBT-142) | Global | `now.uibm-t142.secret` | `uibm_t1_b` |
Global case with one ACL: UIBT-09 (`now.uibm-t09.*`), not repeated.

## R
| URL | none | canvas | a (+canvas) | b (+canvas) | ab |
|---|---|---|---|---|---|
| `/now/uibm-t112w/home` (wide a, route b) | denied | denied | **denied** | **page** | page |
| `/now/uibm-t112w/other` (wide a) | denied | denied | page | denied | page |
| `/x/906694/uibm-t112x/home` | denied | **denied** | page | denied | page |
| `/x/906694/uibm-t112y/home` | denied | **page** | page | page | page |
| `/now/uibm-t142/secret` (route-level b, no wide ACL) | denied | denied | denied | page | page |
- The most specific name decides alone: `now.<path>.<route_type>` beats `now.<path>.*`, which beats `*`. The ACLs are not combined: user b opens `home` without the role of the wide ACL; user a has the wide role and is refused.
- `x_` scope: the name must be `x.<company code>.<path>.*`. A `now.<path>.*` ACL on such an experience is not used; the page then falls under `*` (`canvas_user`).
- Order of access check and data load: on a refused page the shell and the page data still load. All calls are HTTP 200; `POST /api/now/uxf/databroker/exec/macroponent` returned the rows of the page's data resource to a user who was refused (see UIBT-106). The refusal is drawn in the content area afterwards. Which call carries the refusal was not found (not in the HTML, not in the calls the probe recorded).

## B: Roles text in UI Builder (`/now/builder/ui/experience/<registry sys_id>`, as admin, nothing saved)
| Experience | Roles text | Runtime |
|---|---|---|
| T112X (ACL `x.906694.uibm-t112x.*`) | "No roles found" | the ACL decides |
| T112Y (ACL `now.uibm-t112y.*`) | "uibm_t1_a" | the ACL is ignored |
| T112W | "uibm_t1_a" (wide ACL only) | route-level ACL also decides |
So UI Builder 30.1.12 builds the name as `now.<path>.*` for every scope. That is why scoped experiences show "No roles found" though the working ACL exists, and the text is wrong in both directions.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0063 / U-0088 (ch02-architecture 2.x flow and question "In what order does the platform check the route ACL and load the frames?") | The check does not stop the load: shell, page data broker call and shell calls all answer 200 with data for a refused user. The exact call that holds the decision was not found. | partly |
| U-0094, U-0590, U-0595, U-0596, U-0647 (ch03 3.x; ch13; ch14 14.x; ch15 15.x; ch17a; ch17c; ch18): "Why UI Builder shows 'Roles: No roles found' although the `ux_route` ACL exists." | UI Builder looks for `now.<path>.*`. An `x_` experience with that (non-working) name shows the role; with the working name `x.<code>.<path>.*` it shows "No roles found". | yes |
| U-0651 (ch15-security): "The notes do not say how the wide ACL and a route ACL combine." | They do not combine. The route-level ACL alone decides for its route; other routes use the wide ACL. | yes |
| U-0859 (ch17a F-ROUTE-012, route ACL for one page) | Name form `now.<path>.<route_type>` works with a plain role (no script). Scripted form not tested. | partly |
| U-1092 (ch18 18.7.x "What a generator writes. Take the prefix from the scope name …") | Confirmed for `x_906694_tt10`: prefix `x.906694`. A wrong prefix opens the page to every `canvas_user`. | yes |

## Records
See `out/*.manifest.json`. Retrieved sets `9e8169bda398d959030ebcdb062c16fe`, `c86d419b985a4308d3db88ada90d2188`; local `3943215e83f81710d6401665eeaad3e2`, `e273695e83f81710d6401665eeaad3c6`.
ACLs: `now.uibm-t112w.*` `3c98a77d…`, `now.uibm-t112w.home` `6400ff95…`, `x.906694.uibm-t112x.*` `1850d6e0…`, `now.uibm-t112y.*` `68fa6c1b…`, `now.uibm-t142.secret` `f2cb4112…`.
