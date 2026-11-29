# UIBT-106: generated pages as users without the admin role

**Status: PASS.** Letter R as real logins of three test users (no impersonation). No new page rows. Batch N-access2, 2026-11-28, dev435256, UI Builder 30.1.12.
Method: built-in browser, `logout.do`, `login.do` as the test user, then `tests/uibt/_N-access2/probe.js` (each URL in a same-origin iframe; title, text and the data broker answers are read). Raw output: `tests/uibt/_N-access2/raw-log.md`.

## Who gets what
| URL | Scope of the experience, route ACL | `uibm.t02.none` (no role) | `uibm.t02.canvas` (`canvas_user`) | `uibm.t1.a` (`canvas_user` + `uibm_t1_a`) |
|---|---|---|---|---|
| `/now/uibm-gen-c/home` | Global, no own ACL | Access Denied | page "Clicks: 0" | page |
| `/now/uibm-t23x/home` | Global, `now.uibm-t23x.*` `canvas_user` | Access Denied | page (title "UIBM T23X Home") | not run |
| `/now/uibm-t03/home` | named app in global scope (`e50fc91a…`), no ACL, no page | "Not found" / "Page not found" | same | not run |
| `/now/uibm-globalapp/home` | named app in global scope, workspace, no own ACL | Access Denied | page "You don't have any dashboards yet" | not run |
| `/x/906694/uibm-t80/home` | `x_906694_uibm_tf` (Fluent), `x.906694.uibm-t80.*` `canvas_user` | Access Denied | page "T83 saved clicks: 0" | page |
| `/x/906694/uibm-t82/home` | Fluent workspace, no own ACL | Access Denied | page "You don't have any dashboards yet" | not run |
| `/x/906694/uibm-t82/list` | same | Access Denied | page, "No lists available / You can request list access from your admin." | not run |
| `/x/906694/uibm-t82/uibm-extra` | same | Access Denied | page "T81 says hello to T82 page from x_906694_uibm_tf \| 27" (the UIBT-81 broker ran) | not run |
| `/x/906694/uibm-it-1s/home` | `x_906694_tt10`, `x.906694.uibm-it-1s.*` `canvas_user` | Access Denied | page "UIBM IT 1S works" | not run |
| `/now/uibm-t09/home` | Global, `now.uibm-t09.*` `uibm_t09_role` | Access Denied | Access Denied | Access Denied |
Refusal: title "Access Denied | <experience> | ServiceNow", text "Security constraints prevent access to requested page". API calls on a refused page are all HTTP 200 (`POST /api/now/uxf/databroker/exec/macroponent`, `/api/now/graphql`, `/api/now/uxf/databroker/exec`).
The Fluent `Acl()` route ACL (`x.906694.uibm-t80.*`): a user with `canvas_user` gets the page, a user without gets "Access Denied". That this name form really decides is proven in UIBT-112 (`x.906694.uibm-t112x.*` with a custom role: `canvas_user` alone is refused).
Extra finding: on a page refused by the route ACL, the data resources of the page still run. User `uibm.t1.ab` (has `itil`) on `/now/uibm-t09/home`: "Access Denied" on screen, and the `exec/macroponent` answer holds the incident rows of the page's look-up data resource.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0003 (ch00-front; ch13 13.x; ch14; ch15; ch18 18.6.3, 18.12): "The test used a Global experience. No non-admin user opened a page of an `x_` scope." | Non-admin users opened three `x_` scope experiences (two Fluent, one update set). Same rule as Global: own ACL role, else the `*` ACL (`canvas_user`). | yes |
| U-0570 (ch13-fluent-sdk, UIBT-80 note): "Only `admin` opened this page. So the effect of this ACL for another user is not tested." | Tested: `canvas_user` opens it, a user with no role does not. | yes |
| U-0657 (ch15-security 15.4.x): "Test UIBT-80 wrote one with the name `x.906694.uibm-t80.*` … The test does not prove that the form is needed." | The form is needed: an ACL `now.<path>.*` on an `x_` scope experience is ignored at runtime (UIBT-112, experience T112Y); `x.<code>.<path>.*` decides (T112X). | yes |

## Records
None created for this test. Passwords were set on `uibm.t02.none`, `uibm.t02.canvas`, `uibm.t09.with` (see the batch file).
