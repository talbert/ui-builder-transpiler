# Backlog of open statements, second run

Made on the evening of 2026-11-28 from `monograph/ch*.md` and `monograph/app*.md`. This file does not replace `tests/uibt/UNSURE-BACKLOG.md`. That first file is from the morning of the same day and stays as it is. No test ran for this file, and nobody queried the instance for it.

In this file the word "tag" means one mark `UNSURE` in square brackets in a chapter. The file does not write the mark itself, so a tag count over the project does not count this file.

## What changed since the first run

- The first run counted 1,351 tags. This run counts 1,203 tags in 1,057 distinct items.
- Since the first run about 100 test cases ran: 45 record-write cases, 7 read-only cases, 17 web-report tests, 25 click cases, 4 sweeps, 2 upgrade tests and 4 Share imports. The chapters changed after each batch.
- 671 tags stand in sentences that did not change. They keep their class of the first run. 532 tags stand in new or changed sentences. We classed those by hand, one by one.
- Most new tags are small. A test answered the main question, and the tag now marks the part that the test did not reach. A common form is "not tested for a user without the admin role".

## How to read this file

- A **distinct item** is one open point. One item can have tags in several chapters. Each item has an id (`V-0001` and up). The ids of the first run (`U-...`) do not carry over.
- The file `tests/uibt/unsure-items-2.json` holds every tag with its file, section heading, line and sentence. It also holds every item, every case and the counts.
- A place is written as `file:line`. All files are in `monograph/`. Another edit ran on some chapters at the same time. So a line can be off by a few lines: search for the sentence.
- The script grouped twins by shared key words, like the first run. A few items may still be twins.
- Effort: **S** is under 15 minutes, **M** is 15 to 45 minutes, **L** is longer.

| Class | Meaning |
|---|---|
| A | A test with record writes on dev435256 can settle it: Table API, update set XML or Fluent. Read-only sweeps count too. |
| B | Only clicks in the UI Builder editor or at run time can settle it. |
| C | We cannot test it with what we have. Each group names the missing thing. |
| D | No experiment can settle it. Each group names the kind of source that can. |
| E | A test that ran has settled it. The tag is stale and can go. Each group names the test. |

**A warning on class E.** Class E holds only the items that we checked by hand against a result file. 51 more tags of classes A and B may be stale: a result file gives their old item the verdict "yes", but the item had several places, so the verdict may be for another place. The JSON marks them with `old_item_has_verdict_yes_in`. Check these before you run a new test for them.

## Cases of the first backlog that did not run or ran in part

The first backlog proposed 59 record-write cases (UIBT-100 to UIBT-158) and 28 click cases (UIBS-01 to UIBS-28). The web search added the cases UIBW-01 to UIBW-22. The table lists what is still open and what each case needs.

| Case | Title | State | What it still needs |
|---|---|---|---|
| UIBT-147 | A customer auto reflow rule | NOT RUN | Nothing new for the row. The check needs a browser window that may be resized, and the test component `uibm-hello` on a page. |
| UIBT-152 | Formula operators one by one | NOT RUN | Nothing new. Record writes and a run-time read. Nobody started it. |
| UIBT-155 | Custom component CLI: manifest keys and deploy cases | NOT RUN | The `snc` tool with a working profile, and an empty scope for each deploy. Never `--force` in a scope that holds pages. |
| UIBT-156 | Custom component deploy as a non-admin user | NOT RUN | The `snc` tool, and a second user (`uibm.roletest` or `uibm.t.session`) with a password. |
| UIBT-157 | Property shapes of complex components | NOT RUN | Nothing new. Record writes and a run-time read. Nobody started it. |
| UIBT-158 | Playbook component and card tables | NOT RUN | A record with a running playbook. No test record on dev435256 has one yet. Nobody started the case. |
| UIBS-07 | Data resource sweep | NOT RUN | A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. |
| UIBS-18 | UI Builder with a named global application selected | NOT RUN | A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. Also a change of the session application to "UIBM Scope Test B GlobalApp", and a second user for the access part. |
| UIBS-24 | Two editors on one page | NOT RUN | Two users in two browser sessions: `admin` and `uibm.t.session`. The save conflict part is already tested (section 16.10.2). |
| UIBS-26 | UI interaction builder | NOT RUN | An update of four Store apps (`sn_interaction_bui`, `sn_diagram_builder`, `sn_ui_interaction`, `sn_ui_int_modals`), which needs a go-ahead of the owner, and a browser profile with no extensions. |
| UIBW-12 | Custom component deploy from a scoped project: count the `sys_ux_lib_component_prop` rows | NOT RUN | The `snc` tool. Run it with UIBT-155. |
| UIBW-14 | A non-default `com.glide.script.interpret.short.expressions.threshold`, then open and save a page | NOT RUN | A go-ahead: the property acts on the whole instance. |
| UIBT-151 (one item) | What `glide.login.home` does | NOT RUN | A go-ahead: the property changes the landing page of every user for the time of the test. |
| UIBS-11 and UIBS-15 (the `x_` parts) | Create > Experience and a store variant in an `x_` application | RAN IN PART | A change of the session application. |
| UIBS-13 | Styles and layout panels | RAN IN PART: 1 of 8 steps | The sign-in. The seven steps are now case UIBS-48. |
| UIBS-05, 08, 09, 10, 12, 16, 17, 19, 21, 22, 23, 25, 27, 28 | Click cases with open points | RAN IN PART or SKIPPED as mostly settled | The sign-in. Their open points are in the new cases UIBS-40 to UIBS-56. |
| UIBT-117, 122, 127, 132, 134, 137, 139, 143, 150, 154 | Record-write cases with open points | PARTIAL | Their open points are in the new cases UIBT-200 to UIBT-225. |
| UIBT-130, 145, 146 | Read-only cases with open points | PARTIAL (read-only) | A run in a browser. Their open points are in UIBT-217, UIBT-219 and UIBS-43. |

Three things block most of this list:

1. **A sign-in.** Chrome is signed out of dev435256. Every click case waits for the owner.
2. **A go-ahead.** Four items change the whole instance for a short time: the update of four Store apps, `glide.login.home`, `cache.do` and the property of UIBW-14.
3. **The `snc` tool, a second user or a scope change.** The custom component cases need `snc`. UIBS-24 and the access parts need a second user. UIBS-18 and the `x_` parts need a change of the session application.

## Ranked list of the remaining cases

The list holds the new cases and the cases of the first backlog that did not run. New record-write cases start at UIBT-200. New click cases start at UIBS-40. The order is the value for a UI Builder transpiler and for upgrade safety. First come access, the write paths and the upgrade forms, because every generated page depends on them. Then come shapes that many pages use. Last come rare features and editor comfort.

| Rank | Id | Class | Origin | Title | Effort | Items | Tags | Needs |
|---|---|---|---|---|---|---|---|---|
| 1 | UIBT-200 | A | new | Generated pages and rules as users without the admin role, part 2 | M | 11 | 31 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 2 | UIBT-201 | A | new | Update set commit: the rules and defaults that are still open | M | 13 | 14 | Nothing new |
| 3 | UIBT-226 | A | new | The three write paths: fill the cells of section 18.8.1 that say "Not tested" | M | 18 | 24 | Nothing new |
| 4 | UIBT-202 | A | new | Upgrade forms: "Reapply Changes", a merge saved from the form, a duplicate with add-on event mappings | M | 11 | 11 | A sign-in of the owner to dev435256 in Chrome |
| 5 | UIBS-40 | B | new | What the builder writes for named slots and nested repeaters | M | 8 | 9 | A sign-in of the owner to dev435256 in Chrome |
| 6 | UIBT-203 | A | new | Presets after an update: the run time and an overridden value | S | 4 | 6 | The run-time part needs only a sign-in |
| 7 | UIBT-204 | A | new | Event targets: `null` sysId for more events, repeated ids, the `INTERACTION` target | S | 6 | 7 | Nothing new |
| 8 | UIBT-205 | A | new | Routes into `modalContainerViewport`, linked routes and cross-experience routes | M | 13 | 18 | Nothing new |
| 9 | UIBT-206 | A | new | Variant choice, part 3: condition, audience and tie in one collection | M | 10 | 13 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 10 | UIBT-207 | A | new | Route ACL and public page details | M | 18 | 26 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 11 | UIBT-208 | A | new | Data resources: Create Record output, a call by API name, field ACLs, the unit of `ttl` | M | 9 | 18 | A test user for the field ACL part |
| 12 | UIBS-41 | B | new | Small values that the builder stores | M | 29 | 33 | A sign-in of the owner to dev435256 in Chrome |
| 13 | UIBS-07 | B | first backlog, not run | Data resource sweep | M | 8 | 8 | A sign-in of the owner to dev435256 in Chrome |
| 14 | UIBT-209 | A | new | Responsive rules: split the three flags and try other form factor keys | M | 8 | 13 | A browser window that may be resized |
| 15 | UIBT-210 | A | new | Route-level page properties and a later settings Save | S | 3 | 5 | A sign-in of the owner to dev435256 in Chrome |
| 16 | UIBT-211 | A | new | Exports and second imports: the open parts | M | 13 | 14 | Nothing new |
| 17 | UIBT-152 | A | first backlog, not run | Formula operators one by one | L | 2 | 2 | Nothing new |
| 18 | UIBS-42 | B | new | Experience settings, parameters and variants: the open parts | M | 24 | 27 | A sign-in of the owner to dev435256 in Chrome |
| 19 | UIBS-18 | B | first backlog, not run | UI Builder with a named global application selected | M | 11 | 11 | A sign-in of the owner to dev435256 in Chrome |
| 20 | UIBT-212 | A | new | Fluent SDK: the open parts | L | 32 | 33 | A change of the session application for the classic form part |
| 21 | UIBT-213 | A | new | Declarative actions: the open parts | M | 19 | 19 | Nothing new |
| 22 | UIBT-214 | A | new | Shell and app config keys: the open parts | M | 24 | 27 | Nothing new for a test workspace |
| 23 | UIBT-155 | A | first backlog, not run | Custom component CLI: manifest keys and deploy cases | L | 31 | 31 | The `snc` tool with a working profile, and an empty scope for each deploy |
| 24 | UIBT-156 | A | first backlog, not run | Custom component deploy as a non-admin user | M | 6 | 7 | The `snc` tool, and a second user (`uibm.roletest` or `uibm.t.session`) with a password |
| 25 | UIBS-43 | B | new | Network and DOM reads | S | 9 | 12 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 26 | UIBT-215 | A | new | The Workspaces menu in a running session | S | 7 | 14 | A go-ahead for `cache.do`: it flushes the cache of the whole instance |
| 27 | UIBT-216 | A | new | Workspace lists and wrappers: the open parts | M | 6 | 6 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 28 | UIBT-217 | A | new | Run the script API calls that were only read | S | 6 | 6 | Nothing new |
| 29 | UIBS-44 | B | new | Toolbox rows left: properties, events and presets of single components | L | 19 | 19 | A sign-in of the owner to dev435256 in Chrome |
| 30 | UIBT-157 | A | first backlog, not run | Property shapes of complex components | L | 4 | 4 | Nothing new |
| 31 | UIBS-45 | B | new | Handler forms left | M | 15 | 15 | A sign-in of the owner to dev435256 in Chrome |
| 32 | UIBT-218 | A | new | Themes: audiences, a new login, an empty `m2m_app_theme` | M | 13 | 13 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 33 | UIBT-219 | A | new | Read-only sweep 5 | M | 42 | 46 | Nothing new |
| 34 | UIBS-46 | B | new | Tabs and page collections left | M | 11 | 13 | A sign-in of the owner to dev435256 in Chrome |
| 35 | UIBS-47 | B | new | Formulas, conditions and repeaters left | M | 13 | 13 | A sign-in of the owner to dev435256 in Chrome |
| 36 | UIBT-220 | A | new | Handlers by hand: script mode, shell event names, the sweep pages at run time | M | 3 | 3 | Nothing new |
| 37 | UIBS-48 | B | new | Styles and layout panels: the seven steps that did not run | M | 8 | 8 | A sign-in of the owner to dev435256 in Chrome |
| 38 | UIBT-221 | A | new | Small keys of the page JSON, part 2 | S | 10 | 10 | Nothing new |
| 39 | UIBS-49 | B | new | Open dialogs | S | 6 | 6 | A sign-in of the owner to dev435256 in Chrome |
| 40 | UIBS-50 | B | new | Templates and the create page wizard left | M | 8 | 15 | A sign-in of the owner to dev435256 in Chrome |
| 41 | UIBT-222 | A | new | EVAM cards with an action, by update set and for a second user | S | 2 | 4 | Logins of the test users in the built-in browser (their passwords are in the project, … |
| 42 | UIBT-223 | A | new | Navigation to list pages by path | S | 2 | 3 | Nothing new |
| 43 | UIBS-51 | B | new | Runtime user actions left | M | 14 | 14 | A sign-in of the owner to dev435256 in Chrome |
| 44 | UIBS-52 | B | new | Editor and builder home behaviour left | S | 21 | 21 | A sign-in of the owner to dev435256 in Chrome |
| 45 | UIBS-53 | B | new | Dashboards left | M | 4 | 8 | A sign-in of the owner to dev435256 in Chrome |
| 46 | UIBS-54 | B | new | Platform forms | S | 7 | 7 | A sign-in of the owner to dev435256 in Chrome |
| 47 | UIBT-224 | A | new | A second language | M | 2 | 2 | A go-ahead to activate a language plugin on dev435256 |
| 48 | UIBS-55 | B | new | ATF steps left | M | 3 | 3 | A sign-in of the owner to dev435256 in Chrome |
| 49 | UIBS-56 | B | new | Other builders left | L | 10 | 10 | A sign-in of the owner to dev435256 in Chrome |
| 50 | UIBT-225 | A | new | Small leftovers of the scope tests | S | 1 | 1 | Nothing new |
| 51 | UIBT-158 | A | first backlog, not run | Playbook component and card tables | L | 3 | 10 | A record with a running playbook |
| 52 | UIBT-147 | A | first backlog, not run | A customer auto reflow rule | M | 4 | 4 | Nothing new for the row |
| 53 | UIBT-151 (one item) | A | first backlog, not run | What `glide.login.home` does | S | 1 | 1 | A go-ahead: the property changes the landing page of every user for the time of the test |

## The cases in detail

### 1. UIBT-200: Generated pages and rules as users without the admin role, part 2

- **Class, effort, origin:** A, M, new
- **What to write:** Use the test users of batch N. Add one user with no role and one with `canvas_user` only. Open the pages of batches Q, R and S as these users: the cross-scope pages of UIBT-120, the action bar pages of UIBT-126, the shell pages of UIBT-137, the dashboards of UIBT-107 and an experience that Create made with an empty Roles field. Read `api.context.session.user` during an impersonation too.
- **What to check:** For each page: does it open, what does it show, which data calls answer. Compare with the `admin` result of the first test.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation.
- **Settles 11 items (31 tags):**

  - `V-0004` No user without the admin role opened these pages, so the access result is not tested. (`ch00-front.md:106,110`; `ch03-experience-tables.md:256`; `ch13-fluent-sdk.md:3808`; `ch14-scopes.md:448,1197,1370`; `ch15-security.md:135,389,1722`; `ch18-transpiler.md:2689,2907,3674,3702,3789`; section: Limits; What the create dialog writes …) Was in UIBT-106.
  - `V-0072` 147. **Write the ACL also for "no roles".** The builder makes the ACL `now.<path>.*` with no role row when the Roles field is empty (test UIBS-11). The access result for … (`ch02-architecture.md:216`; `ch18-transpiler.md:3002,3821`; section: 2.5 The access check: the route ACL; 18.12 Open questions …)
  - `V-0227` - ANSWERED [TEST] for `admin`: a `package_private` include is not blocked from another scope (test UIBT-120, section 14.12.3). A user without the admin role was not … (`ch06-scripts-events.md:538`; `ch14-scopes.md:1368,1389`; `ch18-transpiler.md:2994`; section: 6.3.11 Client scripts in a copied page template; Case B …)
  - `V-0228` `api.context.session.user.isImpersonating`, `.impersonatingUserId`, `.canImpersonate`: [TEST] UIBT-122 (`ch06-scripts-events.md:646`; section: 6.5.1 `api.context`)
  - `V-0328` Test UIBT-107 imported copies of the six kinds of `par_dashboard*` row as update set XML. The preview showed 0 problems, and the dashboard shows. [TEST] Only `admin` … (`ch09-workspaces.md:2366`; `ch18-transpiler.md:1420`; section: 9.10.4 Fluent: `Dashboard()`; 18.6.5 Set E: a workspace with a list menu)
  - `V-0340` [TEST] The `view` value names no view, so the form uses the default view. An audience sys_id in `wbApplicabilityConfigId` changed nothing for `admin` (test UIBT-137). … (`ch09-workspaces.md:2956`; section: 9.15 Open points)
  - `V-0372` **What the four tests did not cover.** No user other than `admin` opened the pages. (Context: The button showed with no layout and with no `actionConfigId` (10.10.1). A … (`ch10-actions.md:2310`; section: 10.12.9 Four write tests on dev435256 (UIBT-56 to UIBT-59))
  - `V-0373` [TEST] Test UIBT-107 imported a copy of this chain as update set XML, and it works. It works with no payload field rows and no payload mapping row. Test UIBT-125 … (`ch10-actions.md:2367`; section: 10.12.10 Test UIBT-58b: a UXF client action on a list of a c)
  - `V-0587` Test UIBT-106 repeated the cases with real logins, and it opened the Fluent page `/x/906694/uibm-t80/home` as users without the role `admin` (section 15.4.11). [TEST] … (`ch15-security.md:821`; section: 15.4.9 Who can open a page: the test with six users)
  - `V-0607` 27: Not tested (tests UIBT-128, 109, 115). (`ch15-security.md:1911`; section: 15.17 Open questions)
  - `V-0936` F-WSP-295 / Impersonation: Test UIBT-122 read the keys at run time: `session.user.isImpersonating` (`false`), `session.user.impersonatingUserId` (`null`) and … (`ch17c-features-workspace.md:581`; section: 17c.11 Unified Navigation)

### 2. UIBT-201: Update set commit: the rules and defaults that are still open

- **Class, effort, origin:** A, M, new
- **What to write:** Make update set files with: two page registries for one `sys_ux_app`, a base path with too many parts, a raw role name in `sys_ux_applicability.roles`, a row with `sys_policy` = `read` and then the same row with an empty `sys_policy`. Preview and commit each file.
- **What to check:** Read the stored rows and `sys_update_set_log`. Open the experiences. Try a Table API write on the `sys_policy` row after the second commit.
- **What it needs:** Nothing new. The owner allows imports of generated files on dev435256.
- **Settles 13 items (14 tags):**

  - `V-0093` - An update set commit was not tested for these rules. Other guard rules do not run on a commit (test UIBT-104). So a generator must check both rules itself. (`ch03-experience-tables.md:208`; section: Notes on each field)
  - `V-0109` A raw role name in `roles`, as a Fluent build or an update set can write it, was not tested. (Context: \| `sys_ux_applicability.active` = false \| The audience STILL … (`ch03-experience-tables.md:1462`; section: `sys_ux_applicability` (Audience))
  - `V-0131` 27: ANSWERED [TEST] for a Table API insert: HTTP 403 (test UIBT-138, section 3.4). An update set commit is not tested. (`ch03-experience-tables.md:3335`; section: 3.21 Open questions)
  - `V-0514` That field expects sys_ids. The Table API turns a role name in `roles` into the sys_id, and that works (test UIBT-115). [TEST] A raw name in the field, as a Fluent build … (`ch13-fluent-sdk.md:1465`; `ch15-security.md:1275`; section: 13.6 `Applicability()`; 15.6.6 Audiences in the Fluent SDK)
  - `V-0620` So four of four rules tested do not act on a commit. One field is the exception: the commit filled `sys_ux_applicability.api_name`. [TEST] The other business rules on … (`ch16-lifecycle.md:481`; section: 16.3.6 Install skips some business rules)
  - `V-0648` Limits: the test used the Table API and the classic form. It did not open the row "UIBM W03 policy read xml" in UI Builder, so the banner on a custom row was not seen. A … (`ch16-lifecycle.md:1802`; section: 16.8.3 Read-only pages in UI Builder)
  - `V-0760` 43: ANSWERED [TEST] for the Table API and the classic form (test UIBW-03): the commit stores `read`, and a later Table API write gets HTTP 403. The row was not opened in … (`ch16-lifecycle.md:4863`; section: 16.21 Open questions)
  - `V-0953` Business rules: A commit did not fill `api_name` or `unique_name`. [TEST] It did not run "Enforce unique URL path" or "Update Ux Route ACLs", and it did not fill … (`ch18-transpiler.md:289`; section: 18.3.4 Comparison)
  - `V-0956` - The two rules were tested on the Table API only. Other guard rules do not run on an update set commit (test UIBT-104). So a generator checks both rules itself before … (`ch18-transpiler.md:499`; section: 18.6.1 Set A: an empty experience)
  - `V-0971` - The other rules were not tested for a commit. (Context: - One field is the exception: a commit fills `sys_ux_applicability.api_name`. [TEST]) (`ch18-transpiler.md:2099`; section: 18.8 Business rules that fill fields) Was in UIBT-104.
  - `V-1002` Test UIBT-104 tested two more rules, "Enforce unique URL path" and "Update Ux Route ACLs": neither ran. The commit also filled no `required_translations` and applied no … (`ch18-transpiler.md:2872`; section: 18.12 Open questions)
  - `V-1036` The commit stores `read`. A later Table API write gets HTTP 403. The row was not opened in UI Builder. Open: how to remove the value. Still open: do "Disallow >1 page … (`ch18-transpiler.md:2996`; section: 18.12 Open questions)
  - `V-1042` 94. How can a customer remove `sys_policy` = `read` from a row that a commit made read-only? A second commit with an empty `sys_policy` was not tried (test UIBW-03). (`ch18-transpiler.md:3003`; section: 18.12 Open questions)

### 3. UIBT-226: The three write paths: fill the cells of section 18.8.1 that say "Not tested"

- **Class, effort, origin:** A, M, new
- **What to write:** Take each row of the table in section 18.8.1 that has an open cell. Write the same record three times: as an update set file, by the Table API and as a Fluent `Record()`. The rows are: a clash on the URL path, a change of `route_type`, a second `api_name`, ACL fields with no element, `NaN` in a number field, `sys_policy` in the body, `sys_metadata_link.payload`, the two guard rules on `sys_ux_app`, the layout item fields, `sys_domain_path`, `specificity`, an empty `parent_app` and a group row.
- **What to check:** For each path: is the row stored, which fields does the platform fill, and what does the log say.
- **What it needs:** Nothing new. The Fluent column needs one more build of the test app "UIBM T132 Fluent 2".
- **Settles 18 items (24 tags):**

  - `V-0973` "Enforce unique URL path" on `sys_ux_page_registry`: Not tested (`ch18-transpiler.md:2264`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0974` "Update Ux Route ACLs" on a change of `sys_ux_app_route.route_type`: Not tested (`ch18-transpiler.md:2265`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0975` A second row with an `api_name` that exists, on `sys_ux_data_broker*` or `sys_ux_client_script_include`: Not tested (`ch18-transpiler.md:2270,2271`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0976` `sys_security_acl.decision_type` with no element in the payload, or with an empty element: Not tested (`ch18-transpiler.md:2272`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0977` `sys_security_acl.active`, `admin_overrides`, `advanced`, `local_or_existing` with no element in the payload: Not tested (`ch18-transpiler.md:2273`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0979` `sys_app.license_model` with no element in the payload: Not tested (`ch18-transpiler.md:2274`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0980` A number field with the text `NaN`: Not tested (`ch18-transpiler.md:2276`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0981` `sys_policy` in the body: Not tested (`ch18-transpiler.md:2277`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0982` `sys_metadata_link.payload`: Not tested (`ch18-transpiler.md:2278`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0983` "Disallow >1 page registries per UX App" and "Check base url path depth": Not tested (`ch18-transpiler.md:2279`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0984` `order`, `variant` and `table` of a new `sys_ux_m2m_action_layout_item` row: Not tested (`ch18-transpiler.md:2280`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0985` `use_layout_items_only` of a new `sys_ux_form_action_layout`: Not tested (`ch18-transpiler.md:2281`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0986` `sys_domain_path` with no element in the payload: Not tested (`ch18-transpiler.md:2283`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0987` Payload field rows and payload mapping row of a declarative action: Not tested (`ch18-transpiler.md:2285`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0988` `sys_ux_form_action` and `sys_ux_form_action_layout_item` of a form action: Not tested (`ch18-transpiler.md:2286`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0989` `sys_declarative_action_assignment.specificity`: Not tested (`ch18-transpiler.md:2287`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0990` `sys_ux_page_registry.parent_app` left empty: Not tested (`ch18-transpiler.md:2288`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0991` A `sys_declarative_action_group` row: Not tested (`ch18-transpiler.md:2289`; section: 18.8.1 Three write paths: what the platform does on each)

### 4. UIBT-202: Upgrade forms: "Reapply Changes", a merge saved from the form, a duplicate with add-on event mappings

- **Class, effort, origin:** A, M, new
- **What to write:** On the customized records of UPGRADE-TEST2: press "Reapply Changes" on one reverted record. Save one merge from `merge_form_upgrade.do`. Set "Reviewed and Retained" on the form. Duplicate a stock page variant that has `sys_ux_addon_event_mapping` rows. Import one file that holds a shipped sys_id.
- **What to check:** Read `sys_upgrade_history_log`, `sys_update_xml` and `sys_update_version` after each step. Compare the duplicate with its source, row by row.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 11 items (11 tags):**

  - `V-0651` The UI Builder landing page loads slowly after an upgrade. Our update loaded 90 changed bundle assets and 116 changed components (section 16.9.8). That fits a cold … (`ch16-lifecycle.md:1867`; section: 16.9.1 Two delivery channels)
  - `V-0657` So both sources are too narrow: the step copies the rows that the source page has. The result files name no `sys_ux_addon_event_mapping` row. They do not say if the … (`ch16-lifecycle.md:2019`; section: 16.9.3 Variants: the supported way to change a shipped page)
  - `V-0664` "Reapply Changes" and the plain value "Reviewed" are not tested. (Context: - "Reviewed and Retained", set in the field Resolution, changed only the log row. [TEST]) (`ch16-lifecycle.md:2424`; section: 16.9.10 What the official sources say)
  - `V-0672` The two sources do not agree. Test UIBW-04 lists the records that one duplicate made on UI Builder 30.1.12 (section 16.9.14). [TEST] All new rows were in the session … (`ch16-lifecycle.md:2592`; section: 16.9.11 What the community reports)
  - `V-0676` What does each resolution write?: DONE [TEST] for "Save Merge", "Reviewed and Retained" and "Revert to Base System" (16.9.15). "Reapply Changes" is not tested. (`ch16-lifecycle.md:2700`; section: 16.9.13 Open tests)
  - `V-0677` Can a long text field be merged on the "Resolve Conflicts" form?: PARTLY [TEST]: `script` and `required_translations` of a `sys_ux_client_script` row were read-only … (`ch16-lifecycle.md:2701`; section: 16.9.13 Open tests)
  - `V-0678` Which records does "Duplicate" make on UI Builder 30.1.12? Are `sys_ux_addon_event_mapping` rows among them, and in which scope?: Page 1: a screen, a macroponent, 5 … (`ch16-lifecycle.md:2703`; section: 16.9.13 Open tests)
  - `V-0684` - We saved nothing on this page. So a merge is not tested. (Context: A link there switches the application.) (`ch16-lifecycle.md:2833`; section: 16.9.14 What a real upgrade test showed (app `sn_sow_itsm_ad)
  - `V-0689` - After a revert the buttons are Update, "Reapply Changes" and Delete. We did not press "Reapply Changes". (`ch16-lifecycle.md:3052`; section: 16.9.15 The second upgrade test: skipped and different)
  - `V-0690` - The Table API write of "Reviewed and Retained" made no `sys_update_xml` row. The form may make one, as "Save Merge" did. We did not test it. (`ch16-lifecycle.md:3055`; section: 16.9.15 The second upgrade test: skipped and different)
  - `V-1053` [DOC] Our upgrade test confirms the skip: a Store update gave 3 customized stock records `disposition` 4 and left them as we saved them (Chapter 16, section 16.9.14). … (`ch18-transpiler.md:3752`; section: 18.14 Notes for the prompt)

### 5. UIBS-40: What the builder writes for named slots and nested repeaters

- **Class, effort, origin:** B, M, new
- **What to do:** In UI Builder add a stock component with named slots (Resizable panes, Card base container) and the custom component of the Share Drawer file. Put one child in each slot. Add a repeater inside a repeater and bind the inner one to the outer item. Save.
- **What to check:** Read `composition`: `overrides.composition`, `overrides.layout`, the `slot` key and the inner `repeatWith`. Open the page at run time.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 8 items (9 tags):**

  - `V-0185` Seen on two custom components (Drawer with three slots, Clickable Wrapper with one) on a hand-made page of 2026-11-28. What the builder itself writes for such a parent … (`ch04-macroponent.md:4134`; section: Rules proven by the import tests)
  - `V-0260` - This is a test on a hand-made page. What the builder writes for a custom component with named slots is not tested. Stock components with named slots, such as Resizable … (`ch07-components.md:906`; section: 7.3.4 Slots on a page)
  - `V-0283` UI Builder opened the page with no repair prompt. Its tree showed the outer repeater, the inner repeater and their headings. [TEST] What the builder itself writes for … (`ch07-components.md:2586`; section: 7.11.4 Nested repeaters)
  - `V-0291` - Whether the builder writes `overrides.layout` for a parent with named slots. On a hand-made page it emptied the slots (section 7.3.4). (`ch07-components.md:3324`; `ch18-transpiler.md:2992`; section: 7.16 What a transpiler must know from this chapter; 18.12 Open questions)
  - `V-0632` Every slot was empty at run time. The run time put all children into one `sn-layout` element with no `slot` attribute. After a PATCH that removed `overrides.layout`, … (`ch16-lifecycle.md:1122`; section: 16.4.12 Four Share update sets committed as a learning exerc)
  - `V-0831` F-EDT-146 / Nested repeater: The inner `repeatWith` holds a `REPEATER_ITEM_BINDING` or a script. A hand-written form works (test UIBT-124): … (`ch17b-features-editor.md:397`; section: 17b.10 Repeaters)
  - `V-1000` 115. **`overrides.layout` on a parent with named slots.** The run time wraps all children in one `sn-layout` element, and every slot stays empty. Seen on two custom … (`ch18-transpiler.md:2833`; section: 18.11 What is known to break)
  - `V-1056` 132. **For a parent with named slots, write no `overrides.layout`.** Write `overrides.composition` with a `slot` on each child. With `overrides.layout` every slot stayed … (`ch18-transpiler.md:3806`; section: 18.14 Notes for the prompt)

### 6. UIBT-203: Presets after an update: the run time and an overridden value

- **Class, effort, origin:** A, S, new
- **What to write:** Use the pages of UPGRADE-TEST2 that hold a preset which the vendor changed. Open them at run time. On a test page override one preset value that a later Store update changes. This part waits for the next update of that app.
- **What to check:** Run time: which value shows. Storage: `propertyValues` of the node before and after the update.
- **What it needs:** The run-time part needs only a sign-in. The override part needs one more Store app update with a changed preset, and a go-ahead for that update.
- **Settles 4 items (6 tags):**

  - `V-0301` The test has two limits. We read the records and UI Builder, and we did not open the page at run time. No page overrode a value that the vendor changed, so we did not … (`ch08-templates-controllers.md:2034`; `ch16-lifecycle.md:1897`; section: 8.5.7 Presets in the builder; 16.9.1 Two delivery channels)
  - `V-0658` Do preset values that the customer did not override follow a Store update?: DONE [TEST] at the storage level and in UI Builder: yes (16.9.15). Not opened at run time. No … (`ch16-lifecycle.md:2052,2705`; section: 16.9.4 Templates: reference or copy; 16.9.13 Open tests)
  - `V-0688` We did not open these pages at run time. (Context: The new version of the page "SGW Governance Default" does not use this script. \| Our copy stayed on the instance as a … (`ch16-lifecycle.md:3024`; section: 16.9.15 The second upgrade test: skipped and different)
  - `V-0753` 34: The second part is ANSWERED [TEST] at the storage level and in UI Builder: yes. An update changed 6 presets, and UI Builder showed the new value on a page that did … (`ch16-lifecycle.md:4854`; section: 16.21 Open questions)

### 7. UIBT-204: Event targets: `null` sysId for more events, repeated ids, the `INTERACTION` target

- **Class, effort, origin:** A, S, new
- **What to write:** Write one page with ten buttons. Eight map platform events with `"sysId": null` (alert, modal, navigation, refresh and others). One node holds two handlers with the same `eventMappingId`. One button has an `INTERACTION` target with a real `sys_ui_interaction` sys_id.
- **What to check:** Click each button. Open the Events tab. Save and compare the JSON.
- **What it needs:** Nothing new.
- **Settles 6 items (7 tags):**

  - `V-0156` The builder wrote `"interaction":{"controllerDependencyMap":{},"inputValues":{"type":"JSON_LITERAL","value":{}},"sysId":"<sys_ui_interaction sys_id>"}`. The test did not … (`ch04-macroponent.md:1583`; section: 4.5.2 The target object)
  - `V-0157` So a generator should write the real `sysId`. Only two events were tested, so "`null` always works" is not proven. (`ch04-macroponent.md:1703`; section: EVENT target)
  - `V-0181` Use the known platform ids in 4.5.2. [SHARE] A `null` id works at runtime for the two events tested. But UI Builder then shows one error issue for each such target (test … (`ch04-macroponent.md:3981`; section: References to other records)
  - `V-0187` It looks up each `EVENT` target by `event.sysId` (test UIBT-102). [TEST] So write the real `sysId`. Whether `null` works for every platform event is not proven. (`ch04-macroponent.md:4168`; `ch06-scripts-events.md:1764`; section: 4.18 Open questions; 6.10.5 Target type `EVENT`)
  - `V-0212` [TEST] The ids did not even need to be unique across nodes. Two buttons with the same mapping id and the same target id both worked and gave no issue. [TEST] The same id … (`ch05-data.md:2260`; section: 5.8.4 Calling a data resource from an event handler)
  - `V-1014` 60. What does an `INTERACTION` target do at runtime? Test B1-07 read the target and did not run it. (Context: The tick box was on for an external URL, and no payload key … (`ch18-transpiler.md:2963`; section: 18.12 Open questions)

### 8. UIBT-205: Routes into `modalContainerViewport`, linked routes and cross-experience routes

- **Class, effort, origin:** A, M, new
- **What to write:** Write a page with a plain route and a route with `parent_macroponent_composition_element_id` = `modalContainerViewport`. Also a route with an empty parent and that element id. Add a `sys_ux_dependent_route` row and a `sys_ux_interoperable_route` row with an empty `alias_route`. Add buttons that open each one.
- **What to check:** Which route the runtime uses for the modal open. Whether the linked page opens from the shared page. What the empty alias does.
- **What it needs:** Nothing new.
- **Settles 13 items (18 tags):**

  - `V-0077` So there is no app-level rule. A nested route must name its parent page. [TEST] The viewport `modalContainerViewport` was not tested. (`ch02-architecture.md:611`; `ch04-macroponent.md:3208`; section: 2.10.2 Top-level routes and nested routes; 4.14.1 The link)
  - `V-0085` How does a route with an empty `parent_macroponent` and a set element id resolve?: ANSWERED [TEST] for `contextual_sidebar`: it does not resolve. Such a route shows … (`ch02-architecture.md:1414`; section: 2.20 Open questions)
  - `V-0103` Test UIBT-117 disproved it for `contextual_sidebar`. [TEST] A route with an empty parent added no tab. A route with a parent sys_id that no row has added no tab. So a … (`ch03-experience-tables.md:673`; section: Nested routes in viewports)
  - `V-0104` - **Rule for a generator:** a page that must open in the modal viewport needs a plain route too. Without it UI Builder cannot list the page. Which of the two routes the … (`ch03-experience-tables.md:682`; section: Nested routes in viewports)
  - `V-0105` The URL `/now/uibm-t137/t150linked` gave "Not found". So a `sys_ux_dependent_route` row alone does not make the linked page reachable in the target experience. … (`ch03-experience-tables.md:796`; section: Rows on the instance)
  - `V-0106` - The UI Builder dialog was not opened. A row with an empty `alias_route` was not tested. (Context: - `/now/uibm-t137/t143`, the `route_type` of the source, gave "Not … (`ch03-experience-tables.md:835`; section: `sys_ux_interoperable_route` (UX Cross-experience route))
  - `V-0127` 7: The two SOW routes name a parent sys_id that no row has. For `modalContainerViewport`, test UIBW-10 showed one thing: a page whose only route has this element id … (`ch03-experience-tables.md:3315`; section: 3.21 Open questions)
  - `V-0128` 8: PARTLY ANSWERED [TEST]: a row alone does not make the linked page reachable in the target experience (test UIBT-150, section 3.9). Navigation from the shared page to … (`ch03-experience-tables.md:3316`; section: 3.21 Open questions)
  - `V-0295` - The viewport of the copied list page has the `defaultRoute` `list_modal_page`. The app has no route with that `route_type`. (`ch08-templates-controllers.md:436`; `ch09-workspaces.md:229`; `ch16-lifecycle.md:1395`; `ch18-transpiler.md:2755,2935`; section: 8.2.11 Records that result from a template page; 9.3.1 UI Builder: Create > Experience …) Was in UIBT-117.
  - `V-0297` The two statements may describe different kinds of sub page: a plain viewport sub page and a page collection page. No source resolves it. (`ch08-templates-controllers.md:729`; section: 8.3.6 What a sub page can reach) Was in UIBT-117.
  - `V-0958` - A route with an empty `parent_macroponent`, or with a sys_id that no `sys_ux_macroponent` row has, shows nothing in the viewport `contextual_sidebar`. [TEST] The … (`ch18-transpiler.md:751`; section: 18.6.2 Set B: a page with one variant)
  - `V-1024` 70. Does a route with an empty or missing parent show in the viewport `modalContainerViewport`? Test UIBT-117 tested `contextual_sidebar` only. (`ch18-transpiler.md:2976`; section: 18.12 Open questions)
  - `V-1043` 95. Which route does the runtime use for a modal open when a page has a plain route and a `modalContainerViewport` route (test UIBW-10)? (`ch18-transpiler.md:3004`; section: 18.12 Open questions)

### 9. UIBT-206: Variant choice, part 3: condition, audience and tie in one collection

- **Class, effort, origin:** A, M, new
- **What to write:** Write one screen collection with five screens: a matching `screen_condition`, an audience, a tie on `order`, and mixes of them. Write a second collection inside a viewport with two `sys_ux_screen_condition` rows.
- **What to check:** Open the page as three test users. Note which screen wins in each case.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation.
- **Settles 10 items (13 tags):**

  - `V-0006` Drop screens whose audience the user is not in. Take the lowest `sys_ux_screen.order`, and in a tie the lowest `sys_ux_screen.sys_id` (test UIBT-109). [TEST] An audience … (`ch00-front.md:186`; section: The ten most important findings)
  - `V-0078` The rule above is for screens with no `sys_ux_screen.screen_condition`. The earlier test shows how that string fits in: a matching condition ranks above `order`. Test … (`ch02-architecture.md:770`; section: 2.11.4 Which variant wins)
  - `V-0079` How does the platform join two `sys_ux_screen_condition` rows of one screen?: "Playbook SNC" has two rows. See 2.14.6. PARTLY ANSWERED [TEST] by test UIBT-109: the shape … (`ch02-architecture.md:1041,1419`; section: 2.14.6 Tabs and sidebars on the record page; 2.20 Open questions) Was in UIBT-109.
  - `V-0596` The test did not try a condition inside a viewport, where the business rule allows the rows. (Context: - An update set commit lets the rows in. The run time then ignores … (`ch15-security.md:1360`; section: 15.6.8 The complete variant rule and the audience fields: te)
  - `V-0794` [TEST] The rule is: drop inactive screens, drop screens whose audience the user is not in, take the lowest `sys_ux_screen.order`, then the lowest `sys_ux_screen.sys_id`. … (`ch17a-features-experience.md:702,731`; section: 8. Variants) Was in UIBT-109.
  - `V-0795` F-VAR-013 / Condition script for a whole page: Its comment says the params are the required parameters of the route. The SOW row has `namespace_key` = `record` and … (`ch17a-features-experience.md:718`; section: 8. Variants) Was in UIBT-109.
  - `V-0801` Write tests settled most of it. A matching condition ranks above `order` (tests B1-12 and UIBT-06). The rule for `order`, audiences and ties is tested too (test … (`ch17a-features-experience.md:770`; section: 8.1 Note on the variant order)
  - `V-0959` - Two live variants of one screen collection both have `order` = `0`. Only their audiences tell them apart. The files cannot show which variant a user with both roles … (`ch18-transpiler.md:768`; section: 18.6.2 Set B: a page with one variant) Was in UIBT-109.
  - `V-0970` - The test did not mix in `sys_ux_screen.screen_condition`. The table above gives its rule. (`ch18-transpiler.md:2079`; section: 18.7.9 The direction of `order`)
  - `V-1029` 77. Does a scripted `sys_ux_screen_condition` row work for a variant inside a viewport? How does `sys_ux_screen.screen_condition` mix with audiences and ties? Test … (`ch18-transpiler.md:2986`; section: 18.12 Open questions)

### 10. UIBT-207: Route ACL and public page details

- **Class, effort, origin:** A, M, new
- **What to write:** Write: a route ACL with `advanced` = true and a script; a portal shell experience with the keys `custom404`, `custom403` and `login`; a public page that holds a data resource; a dashboard viewport route with `sys_ux_route_permission` rows.
- **What to check:** Open each as a guest, as a user with the role and as a user without it. Read the data calls of the public page.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation. The "Dashboard viewport" component is not in the toolbox, so that node is written by hand.
- **Settles 18 items (26 tags):**

  - `V-0090` The files do not show if an empty `read` row means all users or no user. (Context: A share writes no `sys_ux_route_permission` row. The reading stays untested for the … (`ch02-architecture.md:1424`; `ch03-experience-tables.md:924`; `ch09-workspaces.md:2485`; `ch15-security.md:1534`; `ch17a-features-experience.md:792`; `ch17c-features-workspace.md:227`; `ch18-transpiler.md:1769`; section: 2.20 Open questions; Rows in an exported app …) Was in UIBT-142.
  - `V-0108` The rows changed nothing. They did not open a route for a user with no role, and they did not close a route for other users. Only the `ux_route` ACL decided. So route … (`ch03-experience-tables.md:925`; `ch15-security.md:1535`; section: Rows in an exported app; 15.8.1 Two small permission tables)
  - `V-0129` 18: One export has such a row. [GH] PARTLY ANSWERED [TEST] by test UIBT-142: on a normal page route the rows have no effect, empty or filled. A dashboard viewport route … (`ch03-experience-tables.md:3326`; section: 3.21 Open questions)
  - `V-0330` On a normal page route such rows have no effect at all, empty or filled (test UIBT-142). [TEST] A dashboard viewport route like this one was not tested. (`ch09-workspaces.md:2485`; `ch15-security.md:1905`; section: 9.10.9 A dashboard that a user saved as a route; 15.17 Open questions)
  - `V-0584` A user with only the role of the route ACL opens that route. A user with only the role of the wide ACL is refused there. Other routes use the wide ACL (section 15.4.11). … (`ch15-security.md:452`; section: 15.4.2 `ux_route` ACLs)
  - `V-0590` **Not tested.** The scripted form of a route ACL (`advanced` = true). Which call carries the access decision. (`ch15-security.md:943`; section: 15.4.11 One access rule for every scope case: tests UIBT-106)
  - `V-0600` A logged-out browser still went to `/session_timeout.do`. So the three keys did not swap any page on that shell. The only change was the extra text "Log in" on the … (`ch15-security.md:1627`; section: 15.10.2 The records on the PDI)
  - `V-0601` The test page is switched off again. Its two ACLs are inactive, and their role rows point to a test role. Chapter 0 lists the rows. A public page with data resources was … (`ch15-security.md:1678`; section: 15.10.3 The two rows that make a page public: test UIBT-142)
  - `V-0605` 10: PARTLY ANSWERED [TEST] by test UIBT-142. A route is public by a `ux_route` ACL with the role `public` plus a variant audience with the role `public` (15.10.3). The … (`ch15-security.md:1895`; section: 15.17 Open questions)
  - `V-0773` F-EXP-024 / Public routes JSON: Samples: `{"custom404": "404", "custom403": "403"}` (Creator Studio), `{"custom404": "page-not-found"}` (Asset Workspace) and … (`ch17a-features-experience.md:384`; section: 4.1 App shell choices) Was in UIBT-142.
  - `V-0774` F-EXP-024 / Public routes JSON: No page was swapped: the standard "Page not found", "Access Denied" and login redirect stayed. Only the text "Log in" appeared on the … (`ch17a-features-experience.md:384`; section: 4.1 App shell choices)
  - `V-0802` F-ROUTE-012 / Route ACL for one page: `now.sow.teams` and `now.sow.schedules` have `advanced` = true and `admin_overrides` = false. Their script checks that the plugin … (`ch17a-features-experience.md:791`; section: 9. Routes) Was in UIBT-112.
  - `V-0803` F-ROUTE-012 / Route ACL for one page: . Test UIBT-112: a route ACL `now.<path>.<route>` with a plain role works, and it decides alone for its route. The wide ACL … (`ch17a-features-experience.md:791`; section: 9. Routes)
  - `V-0804` F-ROUTE-015 / Route of a dashboard that a user made: Test UIBS-21 could not make such a route by clicks. A dashboard that a user creates today writes `par_dashboard*` … (`ch17a-features-experience.md:794`; section: 9. Routes)
  - `V-0807` F-PRV-010 / Preview does not follow impersonation: Not checked by us (`ch17a-features-experience.md:907`; section: 12. Preview and test values) Was in UIBT-142.
  - `V-0967` Chapter 15, section 15.4.11, has the tables. Not tested: a scripted route ACL, and which call carries the decision. (`ch18-transpiler.md:2025`; section: 18.7.8 URL prefix and route ACL name by scope)
  - `V-1028` 76. Does a scripted route ACL (`advanced` = true) follow the same name rule? Not tested. (Context: 75. Which call carries the access decision for a refused page? Tests … (`ch18-transpiler.md:2985`; section: 18.12 Open questions)
  - `V-1031` 79. What do the `auth_routes` keys `custom404`, `custom403` and `login` do? They swapped no page on the Workspace App Shell (test UIBT-142). A portal shell, a route … (`ch18-transpiler.md:2988`; section: 18.12 Open questions)

### 11. UIBT-208: Data resources: Create Record output, a call by API name, field ACLs, the unit of `ttl`

- **Class, effort, origin:** A, M, new
- **What to write:** Write a page with: Create Record and a handler on `DATA_OP_SUCCEEDED`; a client script that calls a broker with an empty `api_name` by name; a GraphQL data broker on a table with a field ACL; a look-up with `cachePolicy` `CACHE_ONLY` and `ttl` values of 5, 5000 and 300000.
- **What to check:** The path `data.output.data.GlideRecord_Mutation`. The script error or result. The fields that a user without the role gets. The time after which the look-up asks the server again.
- **What it needs:** A test user for the field ACL part.
- **Settles 9 items (18 tags):**

  - `V-0161` A `REFRESH` inside the `ttl` sent no server call for that entry. The other two look-ups of the same click were asked again. [TEST] The unit of `ttl` was not measured. It … (`ch04-macroponent.md:1987`; section: 4.6.6 cachePolicy)
  - `V-0196` The business rule above does not add such an ending. We do not know what added it. The test instance has no `api_name` that ends in `_2` or `_3`. [GH] [PDI] (`ch05-data.md:295,304,3492`; `ch14-scopes.md:1393`; `ch16-lifecycle.md:483,4825`; `ch18-transpiler.md:215,2762,2905`; section: 5.3.3 Business rules on `sys_ux_data_broker`; 5.15.6 The Fluent way …) Was in UIBT-108.
  - `V-0204` Table ACLs protect the data of GraphQL data brokers. Test UIBT-128 proved it. [TEST] A GraphQL data broker on `incident` gave an empty list to users without `itil`, and … (`ch05-data.md:1304`; `ch15-security.md:561`; section: 5.5.2 Which data brokers have an ACL; 15.4.4 `ux_data_broker` ACLs)
  - `V-0210` - The test used transform data brokers. Create Record was not tested, so the deeper path `data.output.data.GlideRecord_Mutation` was not seen. (`ch05-data.md:2195`; section: 5.8.3 The events of a data resource)
  - `V-0213` Rows 4 to 7 are not tested: a sub-page with new route parameters, the cache after a hard reload and the live demo. (`ch05-data.md:2329`; section: 5.8.7 When the automatic refresh does not happen)
  - `V-0243` Test UIBT-111 confirms the link for a transform. [TEST] `EXECUTE` on a mutating transform fires `DATA_OP_SUCCEEDED`, and the payload has the result at `data.output`. The … (`ch06-scripts-events.md:3074`; section: 6.19.4 After a create, read the new sys_id and refresh)
  - `V-0591` - The table ACLs cut the data of a GraphQL data broker. Field ACLs were not tested. (Context: - GraphQL and composite data brokers need no `ux_data_broker` ACL. An ACL … (`ch15-security.md:969`; section: 15.4.12 Data broker ACL variants: test UIBT-128)
  - `V-1023` 69. What is the unit of `cachePolicy.ttl`? `CACHE_ONLY` works, and the unit was not measured (test UIBT-134). (`ch18-transpiler.md:2975`; section: 18.12 Open questions)
  - `V-1044` 96. What is the stored word of the cache policy "Network"? What is the runtime effect of `renderStrategy` = `priority` and of `data[].headers` (test UIBS-19)? (`ch18-transpiler.md:3005`; section: 18.12 Open questions)

### 12. UIBS-41: Small values that the builder stores

- **Class, effort, origin:** B, M, new
- **What to do:** In UI Builder: untick "Open in new tab" on "Open page or URL"; pick the cache policy "Network"; tick "Screen is dirty"; upload an image and give an image URL; click "Save Filter"; type an emoji in a Heading and save; add a property script at a custom breakpoint; pick a dot-walked field in the field picker of a look-up; open and save the page of section 4.19; save an alert with a translatable `content`.
- **What to check:** Read the changed keys in `composition` and `data` after each Save.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 29 items (33 tags):**

  - `V-0102` After **Continue** the builder writes `sys_ux_app_route.fields` only. `sys_ux_macroponent.props` of the variants does not change at that Save. The dialog says that each … (`ch03-experience-tables.md:515`; section: `fields` and `optional_parameters`)
  - `V-0162` The builder stores the typed number as it is. It does not convert a unit. The policy "Network" was in the list; it was not saved, so its stored word is not known. (`ch04-macroponent.md:1996`; section: 4.6.6 cachePolicy)
  - `V-0179` - No `align` key was added in the saves of tests UIBT-40 and UIBT-41. So `align` likely came from selecting the heading, not from the Save. (`ch04-macroponent.md:3659,4173`; `ch18-transpiler.md:177`; section: 4.15.2 The minimal page that we imported; 4.18 Open questions …) Was in UIBS-09.
  - `V-0182` The issues badge said only: "Buttons need at least one event to work." So for 30.1.12 the builder cleans up on this path. The forum report may be out of date. Limit: an … (`ch04-macroponent.md:3981`; section: References to other records)
  - `V-0184` - Which form of a translatable alert `content` survives a UI Builder Save. A plain string does not (test UIBT-101). (`ch04-macroponent.md:4118,4181`; `ch18-transpiler.md:3745`; section: Rules proven by the import tests; 4.18 Open questions …)
  - `V-0194` The test pressed no Save in UI Builder. So we do not know what UI Builder itself would write for this page. (`ch04-macroponent.md:4196`; section: 4.19.1 What the page does and how sure we are)
  - `V-0202` Its `root_component_config` maps each one to `@context/<name>`. [PDI] "Glide Form" points to "Component Data Broker for Form" (`d8df214579298b9e2b995730cb53b9e3`), which … (`ch05-data.md:1186`; section: 5.4.6 Proxy (the "Client state" type))
  - `V-0205` A hand-written `returnFields` value with `caller_id.name` gave no key for that field. [TEST] The test wrote the value by hand in one form only. The field picker of the … (`ch05-data.md:1519`; section: 5.6.2 Look up multiple records)
  - `V-0208` The editor does not convert a unit. The same tab has **+ Add header** (Name, Value). It writes the key `headers` on the same entry: … (`ch05-data.md:1949`; section: 5.7.1 The `data` field)
  - `V-0221` 26: [VID cdXXnohwDyY 19:44] [TEST] (`ch05-data.md:3559`; section: 5.16 Starting points for test cases) Was in UIBS-19.
  - `V-0223` - The builder removed an underscore that a speaker typed in a name. [VID EkVXnbJxhko 24:52] Other videos and platform pages do use names with an underscore, such as … (`ch06-scripts-events.md:202`; section: 6.2.7 Behaviour that affects tests) Was in UIBS-09.
  - `V-0238` After the Save the alert showed that text, with the word `translate`. [TEST] So a plain string in this translatable key does not survive a UI Builder Save. Write the … (`ch06-scripts-events.md:2228`; section: 6.11.5 Add, remove and clear alert notifications)
  - `V-0241` - "Open page or URL" with a page of the experience writes `route`, such as `"b108"`. With an external URL it writes `external` = `{"url":"..."}` and `route` = `null`. … (`ch06-scripts-events.md:2419`; section: The list "Add event handler")
  - `V-0262` The row read back with every emoji intact. The runtime showed both texts. The editor opened with no repair prompt, and the stage showed the emoji. Limit: we typed no … (`ch07-components.md:1102`; section: 7.4.2 Text and headings)
  - `V-0264` The editor opened the page with no repair prompt and no warning at page level. The tree showed "List 1". Limit: the node was not selected, so its configuration panel was … (`ch07-components.md:1260`; section: 7.4.9 Lists)
  - `V-0305` The Settings view of a controller has a field "Input Property Defaults" that showed `{"propMapping":{}}`. It was not changed, so its field is not proven. (`ch08-templates-controllers.md:2254`; section: 8.7.2 What each item writes)
  - `V-0588` UI Builder did not open this page in the test. (Context: - A copy of the page with a broker that returns the server time showed a new text after each click. [TEST]) (`ch15-security.md:874`; section: 15.4.10 Three transform data brokers: the test of the execut)
  - `V-0649` The thread gives no cause. [COMM] … (`ch16-lifecycle.md:1806`; section: 16.8.3 Read-only pages in UI Builder)
  - `V-0815` F-EDT-051 / Duplicate a component: A second node with a new `elementId`. It keeps children, `propertyValues`, `eventMappings` and `styles`. The exact new ids were not … (`ch17b-features-editor.md:204`; section: 17b.4 Add, rename, move, duplicate and delete) Was in UIBS-09.
  - `V-0827` F-EDT-125 / Saved filter: Picking a saved filter copies its conditions. The stored value is the encoded query, not a reference to the filter row: … (`ch17b-features-editor.md:339`; section: 17b.8.2 The rows)
  - `V-0828` F-EDT-126 / Icon picker and custom icon: A custom image picked for an icon is stored as the image name: Button > Icon > Choose a custom image > `10on.png` wrote … (`ch17b-features-editor.md:340`; section: 17b.8.2 The rows)
  - `V-0829` F-EDT-127 / Image from `db_image`, a URL or an upload: The default of a new Image is `/now-image-placeholder.jpg`. The dialog has the tabs "Browse images" and "Upload … (`ch17b-features-editor.md:341`; section: 17b.8.2 The rows)
  - `V-0875` F-EDT-348 / Link to destination: new tab and sub-navigation: Test B1-07: an external URL sets `external` = `{"url":"https://example.com/uibm"}` and `route` = `null`. The … (`ch17b-features-editor.md:844`; section: 17b.17.2 The standard handlers)
  - `V-0876` F-EDT-356 / Screen status changed to dirty: All are `null` with defaults. `primaryItem`, `screenParams` and `secondaryItems` are not among them. The test did not set the … (`ch17b-features-editor.md:852`; section: 17b.17.2 The standard handlers)
  - `V-1013` 59. Where does the builder store "Open in new tab" of the handler "Open page or URL"? The tick box was on for an external URL, and no payload key showed it (test B1-07). (`ch18-transpiler.md:2962`; section: 18.12 Open questions)
  - `V-1015` 61. What does the "Screen is dirty" tick box write? Test B1-07 added "Screen Status Changed" with defaults only. (`ch18-transpiler.md:2964`; section: 18.12 Open questions)
  - `V-1016` 62. What name does the builder give a property script at a custom breakpoint? Test B1-13 covered the default breakpoint only. (`ch18-transpiler.md:2965`; section: 18.12 Open questions)
  - `V-1018` 64. What does the row of `sys_uib_screen_test_values` with `macroponent` set hold? It was `{}` on 7 pages (test B1-14). (`ch18-transpiler.md:2967`; section: 18.12 Open questions)
  - `V-1046` 98. Does an emoji survive a Save in UI Builder? The Table API path, the editor stage and the runtime are fine (test UIBW-09). (`ch18-transpiler.md:3007`; section: 18.12 Open questions)

### 13. UIBS-07: Data resource sweep

- **Class, effort, origin:** B, M, first backlog, not run
- **What to do:** In UI Builder add each stock data resource once: update and delete multiple records, the EVAM three, Multi-table data, the look-up helpers, date helpers, data-driven tabs, route maps, the proxy brokers and a data visualization data resource. Save.
- **What to check:** Read each entry of `sys_ux_macroponent.data`: `definition.id`, `definition.type` and the `inputValues` keys.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 8 items (8 tags):**

  - `V-0859` F-EDT-282 / Update or delete multiple records: The broker inputs are `table`, `query` and `templateFields`. `mutates_server_data` is true. Delete Multiple Records is the … (`ch17b-features-editor.md:709`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0860` F-EDT-290 / Fetch EVAM metadata, Fetch EVAM data, Bind data to component properties: The third broker has the name "Bind data to component prop" on the instance: … (`ch17b-features-editor.md:717`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0861` F-EDT-291 / Multi-table data: The broker is `9d736b7b776031104b5497228a1061e8`, a `sys_ux_data_broker_graphql` row. Inputs: `dataSources` (mandatory), `sort_order`, … (`ch17b-features-editor.md:718`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0864` F-EDT-468 / Look Up Properties, Look Up Scope, Look Up Table Extensions, Look Up Regex: The page entries were not sampled (`ch17b-features-editor.md:725`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0865` F-EDT-469 / Now DateTime, DateConverter: Broker sys_ids: `5d46138853231010c495ddeeff7b121d` (transform; inputs `days`, `months`, `weeks`, `years`, `seconds`) and … (`ch17b-features-editor.md:726`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0866` F-EDT-470 / Data Driven Items, Data Driven Tabs Transform: Broker sys_ids: `8e8b6d6353211010cbc2ddeeff7b12cc` (transform; inputs `table`, `element`, `dependentValue`) … (`ch17b-features-editor.md:727`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0867` F-EDT-473 / Table route map, Build route map: Broker sys_ids: `9d1e7b7db7531010fddc6c91de11a973` (GraphQL; input `routeConfigId`) and `d050b527b7131010fddc6c91de11a9bb` … (`ch17b-features-editor.md:730`; section: 17b.14.2 Each data resource) Was in UIBS-07.
  - `V-0868` F-EDT-474 / Proxy brokers: Service Catalog Glide Form, Client Information, AMB Watcher: Rows of `sys_ux_data_broker_proxy` with empty `props`: … (`ch17b-features-editor.md:731`; section: 17b.14.2 Each data resource) Was in UIBS-07.

### 14. UIBT-209: Responsive rules: split the three flags and try other form factor keys

- **Class, effort, origin:** A, M, new
- **What to write:** Write eight copies of the UIBT-118 page, one for each mix of the page field, the screen field and the node layout key. Write `form_factors` entries with `min-width` and `max-width` together, and with `orientation`. Write one page that does not extend the Page Template defaults.
- **What to check:** Resize is not allowed in the shared window, so open each page in a narrow second window. Note rows or columns at 640 px.
- **What it needs:** A browser window that may be resized.
- **Settles 8 items (13 tags):**

  - `V-0139` No source says which screen width `now_medium` means. (Context: [TEST] The builder writes `isHidden` at a breakpoint with the same token: the default is `null` and the … (`ch04-macroponent.md:668`; section: 4.3.5 CLIENT_RESPONSIVE_QUERY) Was in UIBT-118.
  - `V-0150` The test covered the two column forms. It did not cover the other forms of this section. (Context: The builder writes `scratchPad` on column layouts only. A Flexbox … (`ch04-macroponent.md:1458`; section: 4.4.14 scratchPad)
  - `V-0170` - `max-width` is the only condition that works. Other keys than `min-width` were not tried. (Context: - When `now_medium` and `now_small` both match, `now_small` wins. … (`ch04-macroponent.md:2792`; `ch07-components.md:1838`; `ch16-lifecycle.md:4504`; section: 4.12.4 form_factors; 7.6.7 Responsive pages and breakpoints …)
  - `V-0172` [TEST] Auto reflow applies: flex rows become columns at 640 px and below. With the flags `true` the rows stay rows. The test set three flags together: the page field, … (`ch04-macroponent.md:2881`; `ch16-lifecycle.md:4514`; section: 4.12.4 form_factors; 16.17.1 Form factors and breakpoints)
  - `V-0175` - The test did not isolate the default of the Page Template. (Context: - A plain value and a typed value both work in `root_component_config`. [TEST]) (`ch04-macroponent.md:3156`; section: 4.13.2 What the page gets from the parent)
  - `V-0186` - What `reference` in `form_factors` means, and whether it has a value other than `macroponent` there. Auto reflow rules use `page`. [PDI] (`ch04-macroponent.md:4162`; `ch07-components.md:2085`; `ch18-transpiler.md:680`; section: 4.18 Open questions; The key `reference` …) Was in UIBT-118.
  - `V-0191` - How the platform joins `root_component_config` of the page, `sys_ux_screen.macroponent_config` and the Page Template defaults. PARTLY ANSWERED [TEST]: the page value … (`ch04-macroponent.md:4176`; section: 4.18 Open questions)
  - `V-1025` 71. Which of the three auto reflow flags makes rows into columns at 640 px? Test UIBT-118 did not split them. (`ch18-transpiler.md:2977`; section: 18.12 Open questions)

### 15. UIBT-210: Route-level page properties and a later settings Save

- **Class, effort, origin:** A, S, new
- **What to write:** Write `sys_ux_page_property` rows with `route` set and an empty `unique_name`. Then save the settings page of that experience in UI Builder.
- **What to check:** Does the route-level value win on that route. What the Save writes to `unique_name`.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. The first half needs no sign-in.
- **Settles 3 items (5 tags):**

  - `V-0110` Route-level properties and a later Save of the settings page are not tested. (Context: The business rule gives the same value to two rows with one `name` on one … (`ch03-experience-tables.md:1641`; `ch14-scopes.md:593`; `ch18-transpiler.md:1352`; section: `unique_name`; 14.6.3 unique_name details …)
  - `V-0126` 5: Rows from the Fluent SDK have none and work. Imported rows with none work too. [TEST] PARTLY ANSWERED [TEST]: rows with an empty value gave the menu, the search box … (`ch03-experience-tables.md:3313`; section: 3.21 Open questions)
  - `V-0313` [TEST] The field is also not unique: two rows with one name got the same value. [TEST] Route-level properties with an empty value are not tested. (`ch09-workspaces.md:400`; section: 9.3.3 Fluent SDK: `Workspace()`)

### 16. UIBT-211: Exports and second imports: the open parts

- **Class, effort, origin:** A, M, new
- **What to write:** Export a `sys_declarative_action_group` row and one row of each of the 13 "not applicable" tables from a form. Import a history pair with a wrong hash. Change a record whose `sys_update_name` differs from `sys_update_xml.name`. Import the list menu rows of set E and the themes G2 and G3 as files.
- **What to check:** Read `sys_update_xml` after each step, and the preview result of each import.
- **What it needs:** Nothing new.
- **Settles 13 items (14 tags):**

  - `V-0379` - `sys_declarative_action_group` has no parent table. [PDI] An update set file can carry a group row all the same: it previews clean and commits, and the local update … (`ch10-actions.md:2588`; section: 10.18 Notes for a transpiler)
  - `V-0608` Its payload has no `sys_scope`, no `sys_update_name` and no trailing child. [PDI] That row is the commit copy of the file of test UIBT-114. A change made on the instance … (`ch16-lifecycle.md:87`; section: 16.2.2 The 13 tables that are not application files)
  - `V-0621` - The parent element appears more than once in all three files. The reason is not known. (Context: - The rows of one child stand together in the file. [SHARE]) (`ch16-lifecycle.md:561`; section: 16.4.3 Batch files: one file for two scopes) Was in UIBT-130.
  - `V-0622` `sys_ux_data_broker_rest`: No platform-written row here. Yes by the rule below (same ancestor `sys_ux_data_broker`). (`ch16-lifecycle.md:644`; section: 16.4.5 The payload)
  - `V-0628` - A wrong hash inside a history pair is not tested. (Context: - A commit of a second import replaces the whole row. It removes hand edits with no warning when the … (`ch16-lifecycle.md:1002`; `ch18-transpiler.md:2574`; section: 16.4.10 A second import of the same rows (tests UIBT-23-XML ; 18.9.7 A second import of the same rows)
  - `V-0629` Not tested: what a later change writes for a record whose `sys_update_name` differs from `sys_update_xml.name`. (`ch16-lifecycle.md:1051`; section: 16.4.11 What a commit does and does not do (tests UIBT-104 a)
  - `V-0727` The data arrives in batches, "maybe once or twice a day".: (`ch16-lifecycle.md:4376`; section: 16.15.9 User Experience Analytics) Was in UIBT-130.
  - `V-0740` 15: The recorded name is `sys_declarative_action_group_<sys_id>` and the type is "Declarative Action Group"; the table has `update_synch=true` (read-only case UIBT-130). … (`ch16-lifecycle.md:4835`; section: 16.21 Open questions)
  - `V-0742` 17: Not known. (`ch16-lifecycle.md:4837`; section: 16.21 Open questions) Was in UIBT-130.
  - `V-0744` 19: Not known. (`ch16-lifecycle.md:4839`; section: 16.21 Open questions) Was in UIBT-130.
  - `V-0745` 26: Not known. (`ch16-lifecycle.md:4846`; section: 16.21 Open questions) Was in UIBT-130.
  - `V-0754` 36: Not known (16.9.8). (`ch16-lifecycle.md:4856`; section: 16.21 Open questions) Was in UIBT-130.
  - `V-0955` Not imported as files: the list menu rows of set E and the themes of set G other than G1. (Context: A commit makes none of the helper rows of an action (section 18.8.1). … (`ch18-transpiler.md:442`; section: 18.6 Minimal record sets)

### 17. UIBT-152: Formula operators one by one

- **Class, effort, origin:** A, L, first backlog, not run
- **What to write:** Write one page with one label for each of the stored operators of section 4.3.3, and `TRANSLATE`.
- **What to check:** The result of each operator for fixed inputs.
- **What it needs:** Nothing new. Record writes and a run-time read. Nobody started it.
- **Settles 2 items (2 tags):**

  - `V-0137` The table gives the number of operands and the uses. We did not test what each operator does. (Context: The later count of 1780 instance rows found 20 more operators. No … (`ch04-macroponent.md:527`; section: 4.3.3 Formulas: BINARY, UNARY and CLIENT_TRANSFORM) Was in UIBT-152.
  - `V-0215` The description of `TRANSLATE` in the source document is wrong. It describes a function that replaces characters. Treat the description as not confirmed. (`ch05-data.md:2594`; section: 5.10.2 The documented functions) Was in UIBT-152.

### 18. UIBS-42: Experience settings, parameters and variants: the open parts

- **Class, effort, origin:** B, M, new
- **What to do:** Change the URL path of an experience that has a route ACL and watch `sys_security_acl` for 10 minutes. Add a parameter on the settings page, then open and save each variant. Duplicate a variant that has data resources, client scripts and a sub-page. Save the settings of a portal shell experience. Run Create > Experience in an `x_` application.
- **What to check:** Read the ACL name, `sys_ux_macroponent.props` of the variants, the rows of the duplicate and the footer keys.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. The `x_` run also needs a change of the session application.
- **Settles 24 items (27 tags):**

  - `V-0089` Which Portal app shell record does the Create experience dialog write today?: dev435256 has two records. See 2.8.2. (`ch02-architecture.md:1423`; section: 2.20 Open questions) Was in UIBS-11.
  - `V-0121` The row is in scope `global`. Its fields name the scope `sn_uibtk_api` and a `sysevent_script_action` as the initiator. [TEST] The Global run has no such entry. [TEST] … (`ch03-experience-tables.md:2689`; section: What UI Builder wrote) Was in UIBS-11.
  - `V-0394` So the two findings come from two shells. On the portal shell the settings page shows the two footer switches. On the workspace shell a settings Save drops the two … (`ch11-next-experience.md:412`; section: 11.4.3 Chrome properties from other scopes)
  - `V-0557` Other speakers give the opposite advice for locked variants: duplicate them "into your own scope". [VID 5fvAfQ3E8dg 48:29] The sources disagree here. No test of ours … (`ch14-scopes.md:974`; section: 14.10.3 Adding to a shipped experience from your own scope) Was in UIBS-15.
  - `V-0574` - Which scope the rows land in when a developer duplicates a store variant with an `x_` application selected. (`ch14-scopes.md:1385`; section: Case C) Was in UIBS-15.
  - `V-0582` So the builder case left an ACL that no longer matches the path. The cause is not proven. (Context: … experience ACL `now.uibm-t1c-uxr.*`, made by the builder, one role … (`ch15-security.md:389`; section: 15.4.2 `ux_route` ACLs)
  - `V-0613` The Global run shows no such row. We did not find the reason. (Context: So one Create > Experience step in a scoped app can leave a row in a Global update set. [TEST]) (`ch16-lifecycle.md:263`; section: 16.3.1 Records by step) Was in UIBS-11.
  - `V-0639` The last row is an inference from one shared second in the time stamps. (Context: `chrome_header` and `chrome_footer` change. \| [GH] \|) (`ch16-lifecycle.md:1417`; `ch17c-features-workspace.md:202`; section: 16.6.7 Records by builder step, from a repository; 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBS-12.
  - `V-0730` 130. **A changed URL path of an experience.** In one builder test the ACL `now.<old path>.*` kept its old name (test UIBS-12). The cause is not proven. (`ch16-lifecycle.md:4734`; `ch18-transpiler.md:2848,3817`; section: 16.19.4 Risks from tools outside UI Builder; 18.11 What is known to break …)
  - `V-0772` F-EXP-017 / Empty roles: If UI Builder still writes an ACL: not yet observed (`ch17a-features-experience.md:377`; section: 4.1 App shell choices) Was in UIBS-11.
  - `V-0779` F-SET-015 / General: URL path: The read of the rule "Update Ux Route ACLs" and test UIBT-104 show a rename for another case: a Table API `PATCH` of … (`ch17a-features-experience.md:416`; section: 5. Experience overview and experience settings)
  - `V-0783` F-PAGE-015 / Page settings: General: `sys_ux_macroponent.props` of the variants stays as it was; the dialog "Page parameters will be synced" says each variant gets the … (`ch17a-features-experience.md:553`; section: 6. Pages)
  - `V-0785` F-PAGE-028 / Update layout: Not yet observed (`ch17a-features-experience.md:566`; section: 6. Pages) Was in UIBS-12.
  - `V-0786` F-PAGE-029 / Page vanishes from the list: Not checked on a current release (`ch17a-features-experience.md:567`; section: 6. Pages) Was in UIBS-12.
  - `V-0789` F-PAR-002 / Required parameter becomes a page property: The page reads it as `@context.props.<name>`. The SOW sample has `"mandatory": false`. A copy of Standard record … (`ch17a-features-experience.md:657`; section: 7. URL parameters) Was in UIBS-14.
  - `V-0790` F-PAR-006 / Optional parameter: A copy of Standard record in a public repository has a `props` entry for each optional parameter, with `"mandatory": false`. If UI … (`ch17a-features-experience.md:661`; section: 7. URL parameters) Was in UIBS-14.
  - `V-0792` F-PAR-008 / Parameters apply to all variants: Test UIBS-14: the settings Save writes `sys_ux_app_route.fields` only. `props` of the two variants stayed `[]`. The dialog … (`ch17a-features-experience.md:663`; section: 7. URL parameters)
  - `V-0793` F-PAR-009 / Access controls step: Not yet observed (`ch17a-features-experience.md:664`; section: 7. URL parameters) Was in UIBS-12.
  - `V-0796` F-VAR-022 / Warning on duplicate: Duplicate the SOW record variant "SRP Record". The stored message says that duplicated variants do not get upgrades. We did not click … (`ch17a-features-experience.md:727`; section: 8. Variants) Was in UIBS-15.
  - `V-0797` F-VAR-023 / Duplicate lost content: Compare the copy with the original. Test UIBS-15 on UI Builder 30.1.12: no loss on a page with 2 nodes; every content field was … (`ch17a-features-experience.md:728`; section: 8. Variants)
  - `V-0806` F-PRV-009 / Open needs a test value: Not checked on a current release (`ch17a-features-experience.md:906`; section: 12. Preview and test values) Was in UIBS-12.
  - `V-0808` F-SCOPE-010 / Delegated developers: Not yet observed (`ch17a-features-experience.md:952`; section: 14. Editing in another scope) Was in UIBS-12.
  - `V-0810` F-EDT-011 / URL parameter test values: Its keys are the names in `sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters` of that page. The files do not show … (`ch17b-features-editor.md:106`; section: 17b.2 The editor frame and the stage tools) Was in UIBS-14.
  - `V-1041` The rule "Update Ux Route ACLs" renamed a route-level ACL after a Table API `PATCH` of `sys_ux_app_route.route_type` (test UIBT-104). The two cases change different … (`ch18-transpiler.md:3001`; section: 18.12 Open questions)

### 19. UIBS-18: UI Builder with a named global application selected

- **Class, effort, origin:** B, M, first backlog, not run
- **What to do:** Select the application of test UIBT-03 in UI Builder. Create an experience, a page and a data broker. Use "Edit in original scope" once. Repeat one step as a delegated developer.
- **What to check:** Route ACL name, `sys_package`, `api_name`, the update set, and the current application of the session after each Save.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. Also a change of the session application to "UIBM Scope Test B GlobalApp", and a second user for the access part.
- **Settles 11 items (11 tags):**

  - `V-0531` The Save still landed in the application scope. This is one observation. The official document says that a scope change in UI Builder changes the scope in the platform. … (`ch13-fluent-sdk.md:3751`; section: 13.18.10 Results of the tests UIBT-80 to UIBT-83) Was in UIBS-18.
  - `V-0546` The file proves that a case B application can own a `now.<path>.*` ACL. It does not prove what UI Builder writes with a case B application selected. (`ch14-scopes.md:520`; section: 14.5.2 The route ACL rule) Was in UIBS-18.
  - `V-0548` [TEST] The stored value was `global.33b6ec87bea0475f0188cd6d9f0db68e.root.global.uibmT116Prop`. So the business rule uses the scope string `global` in case B. The sys_id … (`ch14-scopes.md:586`; section: 14.6.3 unique_name details) Was in UIBS-18.
  - `V-0551` [PDI] So in this one run the button did not leave the platform session in the application scope. The Save still landed in the application scope. It does not fit the … (`ch14-scopes.md:722`; section: 14.8.2 Records in a different scope) Was in UIBS-18.
  - `V-0552` No UI Builder test ran with a case B application selected. (Context: [TEST] Both use the same `parent_app`, `c86a62e2c7022010099a308dc7c26022`. [TEST]) (`ch14-scopes.md:787`; section: 14.9.1 Edits in UI Builder) Was in UIBS-18.
  - `V-0560` Update set for UI Builder edits: not tested (`ch14-scopes.md:1274`; section: 14.14 Comparison of the three cases) Was in UIBS-18.
  - `V-0564` - Whether UI Builder edits the experiences of the named application. (Context: - ANSWERED [PDI]: the application picker lists the named application apart from Global … (`ch14-scopes.md:1362`; section: Case B) Was in UIBS-18.
  - `V-0565` - What UI Builder writes with a case B application selected: the route ACL name, the `sys_package` value and the update set. One repository shows `now.demo.*`, but its … (`ch14-scopes.md:1363`; section: Case B) Was in UIBS-18.
  - `V-0566` A commit leaves an omitted `unique_name` empty (test UIBT-116, section 14.6.3). Which writer made the sys_id form is not known. UI Builder with a case B application … (`ch14-scopes.md:1364`; section: Case B) Was in UIBS-18.
  - `V-0568` - Whether a data broker made in UI Builder gets `api_name` `global.<name>`. A Table API insert in case B gets `global.<name>` (test UIBT-116). [TEST] UI Builder itself … (`ch14-scopes.md:1366`; section: Case B) Was in UIBS-18.
  - `V-0576` - Why the current application of the session was `global` after "Edit in original scope" and Save in test UIBT-83. The documentation says the platform scope changes too. (`ch14-scopes.md:1399`; section: All cases) Was in UIBS-18.

### 20. UIBT-212: Fluent SDK: the open parts

- **Class, effort, origin:** A, L, new
- **What to write:** Install an app with: a `Record()` for `sys_ux_client_script_include`; a dashboard widget with the component name `filter` and a pivot table; a data broker with an empty `api_name`; two experiences on one `path`; an `Acl()` on a UX table. Change one installed row on a classic form. Download the app. Add `@servicenow/react-components` to the UiPage.
- **What to check:** Read the installed rows. Run the broker. Open the pages as a test user. Read `sys_update_xml` after the form change.
- **What it needs:** A change of the session application for the classic form part. The npm package `@servicenow/react-components` for the React part.
- **Settles 32 items (33 tags):**

  - `V-0327` - The name `filter` was not tested. (Context: - `transform` drops the editor keys of a widget row. The next install then removes them from the row. [TEST]) (`ch09-workspaces.md:2355`; section: 9.10.4 Fluent: `Dashboard()`)
  - `V-0331` - Not tested: a UI Page as the landing page, a user without `admin`, and the React component library. (`ch09-workspaces.md:2507`; section: 9.10.10 A UI Page inside a workspace (test UIBT-154))
  - `V-0513` The row builds and installs. The instance keeps `hide_context_actions` = true and fills the other `hide_*` fields with false. The list shows in the list menu of the … (`ch13-fluent-sdk.md:1315`; section: 13.5.3 List: `sys_ux_list`)
  - `V-0515` [SDK] The name `list-simple` goes into `par_dashboard_widget.component` as written and does not work (test UIBT-153). [TEST] The macroponent "List - Simple" has the … (`ch13-fluent-sdk.md:1618`; section: 13.7.3 Widget: `par_dashboard_widget`)
  - `V-0516` So `component_props` keys that `transform` removes are lost at the next install. [TEST] For this single-score widget the loss did not change what the user sees. The test … (`ch13-fluent-sdk.md:1661`; section: 13.7.3 Widget: `par_dashboard_widget`)
  - `V-0518` [TEST] A file name `*.server.js` and a plain `*.js` both work with `Now.include`. In the page `data` field, the type of a scriptlet is `"type":"SCRIPTLET"`. [TEST] Test … (`ch13-fluent-sdk.md:2236`; section: 13.10.3 Typed and untyped tables)
  - `V-0522` Fonts, colours, margins and the theme variables were the same on both. No loaded stylesheet has a rule with `-polaris` in a selector. The theme variables come from … (`ch13-fluent-sdk.md:2463`; section: 13.12.6 Examples)
  - `V-0523` The example code reads `e.detail.payload`. The example README reads `e.detail` directly. The two do not agree. [GH] (`ch13-fluent-sdk.md:2542`; section: 13.12.7 The React recipe from the guides) Was in UIBT-154.
  - `V-0524` The test did not open this page in the UI Builder editor. (Context: A click opens a tab at `/x/906694/uibm-t132/uibm-uipage`. The UI Page shows inside the frame, below … (`ch13-fluent-sdk.md:2654`; section: 13.12.9 How a UiPage differs from a UI Builder page)
  - `V-0527` - We did not put that data broker on a page, and we did not run it. Test UIBT-108 later ran a broker with an empty `api_name` that came in by update set. A page that … (`ch13-fluent-sdk.md:3086`; section: 13.16.4 Finding 1: fields left empty after the install)
  - `V-0528` A real Save in UI Builder gives the same result (test UIBT-83, section 13.18.10). [TEST] A second Table API test made one `sys_update_xml` row per changed row (test … (`ch13-fluent-sdk.md:3121`; section: 13.16.5 Finding 2: no update set rows)
  - `V-0532` 4: PARTLY ANSWERED [TEST] (test UIBT-153, 13.7.3). `list-simple` does not work. The sys_id `2b1c080881e05dc63b917044290b233f` works. `filter` is not tested. (`ch13-fluent-sdk.md:3798`; section: 13.19 Open questions)
  - `V-0533` 17: [TEST] A later install overwrites the changed field and keeps the `sys_update_xml` row (test UIBT-132, 13.3). [TEST] A change in a form is not tested. The test … (`ch13-fluent-sdk.md:3811`; section: 13.19 Open questions)
  - `V-0534` 18: PARTLY ANSWERED [TEST] (test UIBT-154, 13.12.6). Nothing that we could measure on a page of plain HTML. With `@servicenow/react-components` it is not tested. (`ch13-fluent-sdk.md:3812`; section: 13.19 Open questions)
  - `V-0535` 22: The guide, the official reference and one public project use it. The build code warns against it. ANSWERED [TEST]: yes, it works (test UIBT-133). The effect of the … (`ch13-fluent-sdk.md:3816`; section: 13.19 Open questions)
  - `V-0536` 36: Not tested (test UIBT-132). The form opens read-only outside the application scope. The test session could not use the link "To edit this record click here". (`ch13-fluent-sdk.md:3830`; section: 13.19 Open questions)
  - `V-0537` 37: Not tested (test UIBT-154). The library was not in `node_modules`. (`ch13-fluent-sdk.md:3831`; section: 13.19 Open questions)
  - `V-0538` 38: Not tested (test UIBT-153). (`ch13-fluent-sdk.md:3832`; section: 13.19 Open questions)
  - `V-0539` 39: Not tested. Only `admin` opened the pages (tests UIBT-132 and UIBT-133). (`ch13-fluent-sdk.md:3833`; section: 13.19 Open questions)
  - `V-0540` 40: Not tested. The test batch could not use a Global application (test UIBT-132). (`ch13-fluent-sdk.md:3834`; section: 13.19 Open questions)
  - `V-0549` So a generator must check the path itself before it writes an update set. Whether a Fluent install runs the rule is not tested. (`ch14-scopes.md:644,1396`; section: 14.7 Name collisions; All cases) Was in UIBT-132.
  - `V-0554` [TEST] So update sets capture such later changes. A real Save in UI Builder on such a page made three `sys_update_xml` rows in the same update set (test UIBT-83, section … (`ch14-scopes.md:808`; section: 14.9.2 A Fluent install) Was in UIBT-132.
  - `V-0570` - The three owner's notes points (literal `scopeId` `"global"`, skipped non-`u_` columns, `require` failures) on the current SDK and release. (`ch14-scopes.md:1374`; section: Case B) Was in UIBT-132.
  - `V-0575` Two experiences then share one `path`, and the row with the higher sys_id took the URL (test UIBT-104, section 14.7). The form and UI Builder cannot save two experiences … (`ch14-scopes.md:1395`; section: All cases)
  - `V-0586` The name is the same in the built XML and in `sys_security_acl.name` on the instance. So with no `name`, the ACL name is `<table>.<field>`. The test did not check the … (`ch15-security.md:719`; section: 15.4.7 UX ACLs in the Fluent SDK)
  - `V-0614` A change on a classic form is not tested. The form opens read-only outside the application scope, and the test session could not change the scope. (`ch16-lifecycle.md:344`; section: 16.3.5 What an app install records)
  - `V-0647` - We did not test a download of the app. (Context: …est UIBT-83 later ran it on another Fluent app. A row that was added on the instance became a new `Record()` file … (`ch16-lifecycle.md:1681`; section: 16.7.5 The Fluent SDK path)
  - `V-0735` 6: PARTLY ANSWERED [TEST]: yes for a Table API write and for a Save in UI Builder (tests UIBT-83 and UIBT-132, 16.3.5). A later install overwrites the changed field and … (`ch16-lifecycle.md:4826`; section: 16.21 Open questions)
  - `V-0739` 14: Not tested. (`ch16-lifecycle.md:4834`; section: 16.21 Open questions) Was in UIBT-132.
  - `V-0747` 28: Not tested. (`ch16-lifecycle.md:4848`; section: 16.21 Open questions) Was in UIBT-132.
  - `V-0757` 40: Not tested (16.9.15). (`ch16-lifecycle.md:4860`; section: 16.21 Open questions) Was in UIBT-132.
  - `V-0759` 42: Not tested (16.9.16). (`ch16-lifecycle.md:4862`; section: 16.21 Open questions) Was in UIBT-132.

### 21. UIBT-213: Declarative actions: the open parts

- **Class, effort, origin:** A, M, new
- **What to write:** Write two `sys_ux_addon_event_mapping` rows for one action. Write a list action with `experience_restricted` = false. Assign an action to a new `sys_declarative_action_group`. Write a Global workspace client script that calls a scoped script include with `GlideAjax`. Read the 13 `global` and 21 `incident` layout items against the 5 and 3 that a new layout took.
- **What to check:** Which mapping fires. Whether the list action shows in Core UI. The export of the group row. The answer of the `GlideAjax` call.
- **What it needs:** Nothing new.
- **Settles 19 items (19 tags):**

  - `V-0325` Second, a `sys_ux_form_action` row with `action_type` = `ui_action` and a layout item can set its order, overflow and group in the action bar. The second step is … (`ch09-workspaces.md:1976`; section: 9.7 UI actions on the workspace form) Was in UIBT-126.
  - `V-0343` Some had `experience_restricted` = `false`. The classic form showed none of them. It showed only the two UI actions of the record. So a Form-model declarative action … (`ch10-actions.md:19`; section: 10.1 The idea)
  - `V-0344` The Evam model defines no model fields. But real Evam payloads use the tokens `{{table}}`, `{{sys_id}}` and `{{sysId}}`. [GH] [SHARE] So a token may work without a model … (`ch10-actions.md:129`; section: 10.3.3 The 15 models on the instance) Was in UIBT-127.
  - `V-0347` - Two add-on event mappings for one action were not tested. (Context: - An assignment inserted with `active` = `false` does not show. The platform still makes an active … (`ch10-actions.md:363`; section: 10.4.6 Specificity)
  - `V-0351` [PDI] No global declarative client script uses this syntax. No `sys_ui_action.client_script_v2` does (0 of 967). [PDI] The rows cannot show that the syntax fails in the … (`ch10-actions.md:494`; section: 10.5.3 Client Script)
  - `V-0355` It is a glide_list of `sys_declarative_action_model_definition`. A macroponent with this field relays client actions of the listed models as its own dispatched events … (`ch10-actions.md:1056`; section: 10.8.7 A relay field on the macroponent) Was in UIBT-127.
  - `V-0363` The group form has a button **Upgrade Group**. It swaps the glide list for a many-to-many related list named **Form actions in group**. "This upgrade can't be undone". … (`ch10-actions.md:1339`; section: 10.9.8 `sys_ux_form_action_layout_group`) Was in UIBT-126.
  - `V-0369` Note the two colours. The layout item says `color=secondary`. The link row says `variant=primary-positive`. Which one the button shows is not tested. (`ch10-actions.md:1827`; section: 10.12.1 A form button that runs server code (declarative act) Was in UIBT-126.
  - `V-0375` A workspace client script in a scoped app calls `GlideAjax` on a scoped script include and gets "Unhandled exception in GlideAjax".: Limits: only `admin` ran it, so the … (`ch10-actions.md:2481`; section: 10.16 Known problems and their fixes)
  - `V-0376` A workspace client script in a scoped app calls `GlideAjax` on a scoped script include and gets "Unhandled exception in GlideAjax".: [TEST] UIBW-20 [COMM] ([Stack … (`ch10-actions.md:2481`; section: 10.16 Known problems and their fixes)
  - `V-0377` - `gs.setRedirect(current)` was not run. (Context: In the test, a request for `upload.do` landed on `/now/uibm-t50/home`. So do not call `gs.setRedirect` in a … (`ch10-actions.md:2504`; section: 10.16 Known problems and their fixes)
  - `V-0380` Assigning an action to the new group is not tested either. (`ch10-actions.md:2588`; section: 10.18 Notes for a transpiler)
  - `V-0381` ANSWERED in part by test UIBT-126 [TEST]: assignments with one `action_name`, the highest `specificity` wins; layouts, the highest `specificity` and then the lowest … (`ch10-actions.md:2601`; section: 10.19 Open points)
  - `V-0382` - How the relay field `da_relay_models` names its event (10.8.7). Test UIBT-127 read the data only. (Context: ANSWERED by test UIBT-127 [TEST]: a record argument gives … (`ch10-actions.md:2606`; section: 10.19 Open points)
  - `V-0384` - Whether a list action with `experience_restricted` = `false` shows in Core UI. Form actions do not (test UIBT-127). (`ch10-actions.md:2608`; section: 10.19 Open points)
  - `V-0961` - Other workspaces were not checked in those minutes. The query is by table, so expect the fault on every form of the table. (`ch18-transpiler.md:1530`; section: 18.6.6 Set F: a declarative action with payload and add-on e)
  - `V-1035` 86. How does the platform pick the stock link rows of a new `sys_ux_form_action_layout`? It took 5 of 13 `global` items and 3 of 21 `incident` items (test UIBT-126). … (`ch18-transpiler.md:2995`; section: 18.12 Open questions)
  - `V-1040` 91. How does the relay field `sys_ux_macroponent.da_relay_models` name its event? What does "Upgrade Group" on a layout group do? Does a list action that is not … (`ch18-transpiler.md:3000`; section: 18.12 Open questions)
  - `V-1045` 97. Does a `GlideAjax` call from a Global client script reach a scoped script include on a workspace form? The same-scope case works with and without the prefix (test … (`ch18-transpiler.md:3006`; section: 18.12 Open questions)

### 22. UIBT-214: Shell and app config keys: the open parts

- **Class, effort, origin:** A, M, new
- **What to write:** On a test workspace set `maxActivePageCount` and `timeLeftWarning` in `chrome_main`, a `custom` utility menu row with `custom_element_name`, a shortcut on the deny list, the shortcut popup property with `off`, and `auto_expand_now_alert_message` with a read of the value before.
- **What to check:** Read the prop `mainConfig`, the header icons, the shortcut and the alerts at run time.
- **What it needs:** Nothing new for a test workspace. All rows stay on "UIBM" experiences.
- **Settles 24 items (27 tags):**

  - `V-0082` F-WSP-035 / Main area cache: With 5, earlier pages stay in the DOM. With 1, only one hidden page is kept. The value reaches the prop `mainConfig` of the element … (`ch02-architecture.md:1402`; `ch17c-features-workspace.md:187`; section: 2.19 Notes on the run-time engine; 17c.2 Workspace shell: side navigation, tabs, header)
  - `V-0096` F-SET-034 / Other app configuration fields: `sys_ux_app_config.icon`, `.custom_icon`, `.default_route_type`, `.prefetch_limits` and `.encode_query_string` exist. We know … (`ch03-experience-tables.md:320,323`; `ch17a-features-experience.md:435`; section: Fields; 5. Experience overview and experience settings) Was in UIBT-138.
  - `V-0114` `privatePage.globalTools.collapsingMenuId`: [TEST] (`ch03-experience-tables.md:1943`; section: JSON shape: `chrome_header`) Was in UIBT-137.
  - `V-0115` `currentScreenLinkConfiguration` and `contextualConfigurationItems` with `{_roles:["admin"], enabled:true, position:150}` showed nothing visible. [TEST] So these three … (`ch03-experience-tables.md:1958`; section: JSON shape: `chrome_header`)
  - `V-0117` `maxActivePageCount`: (`ch03-experience-tables.md:2185`; section: JSON shape: `chrome_main`)
  - `V-0118` `timeLeftWarning`: (`ch03-experience-tables.md:2186`; section: JSON shape: `chrome_main`)
  - `V-0314` On the Workspace App Shell, inside Unified Navigation, nothing of these values was visible. The instance stored the values as sent in both cases. So in this test the … (`ch09-workspaces.md:506`; section: 9.4.3 `chrome_header`) Was in UIBT-137.
  - `V-0315` The key name `params` comes from a spoken description in a video. No stored sample in the notes shows it. (`ch09-workspaces.md:638`; section: 9.4.5 `chrome_tab`: tabs, sub-tabs and the "+" menu) Was in UIBT-137.
  - `V-0316` [TEST] It is the number of pages that are not shown and are kept alive in the DOM. With 5, the page elements of earlier pages stay in the DOM. With 1, only one hidden … (`ch09-workspaces.md:687`; section: 9.4.6 `chrome_main`)
  - `V-0392` The shell reads this value together with the page property `featureRoutes` of the chosen experience. Section 11.4 shows that pairing. No record states the exact run-time … (`ch11-next-experience.md:246`; section: 11.3.5 The parent app property: `sys_ux_app_property`) Was in UIBT-151.
  - `V-0395` The video states that `glide.login.home` must point into `now/nav/ui/`. The last segment can be any page path that you create. [VID 5fvAfQ3E8dg 45:16] The value on the … (`ch11-next-experience.md:557`; section: 11.7 The `home` route: landing pages) Was in UIBT-151.
  - `V-0396` Our notes hold no test of how the shell picks between the priority list and the active experience. (Context: Asset Workspace has a `featureRoutes` value that starts … (`ch11-next-experience.md:648`; section: 11.8.3 Features and priority lists) Was in UIBT-151.
  - `V-0400` The insert worked (201). After a reload the header showed the same utility icons as before. The custom item did not show. [TEST] `custom_element_name` and `lit_widget` … (`ch11-next-experience.md:902`; section: 11.9.6 `sys_polaris_utility_menu_config` (Utility Menu Confi)
  - `V-0427` The shell shortcuts write them in lower case, such as `"key": "g"`. [PDI] Test UIBT-151 shows that the save rule itself writes upper case for a new shortcut row, and … (`ch11-next-experience.md:2993`; section: 11.16.4 `sys_ux_keyboard_shortcut_applicability` and `sys_ux)
  - `V-0903` F-WSP-009 / Navigation type: tabbed or breadcrumb: Test UIBT-137 wrote `ws_navigation_mode` = `breadcrumb` (type `choicelist`) on a Workspace App Shell experience. … (`ch17c-features-workspace.md:112`; section: 17c.1 Workspace creation paths)
  - `V-0906` F-WSP-038 / Alert behaviour: A positive alert, not enabled, stayed. With `auto_expand_now_alert_message` = true the alerts had `expanded` = true, but the value before … (`ch17c-features-workspace.md:190`; section: 17c.2 Workspace shell: side navigation, tabs, header)
  - `V-0907` F-WSP-039 / Other shell page properties: What each one does: not yet observed (`ch17c-features-workspace.md:191`; section: 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBT-137.
  - `V-0908` F-WSP-044 / Keyboard shortcuts: One source says a property can turn the popup off; it did not name the property. No other workspace shortcut property exists, so the only … (`ch17c-features-workspace.md:196`; section: 17c.2 Workspace shell: side navigation, tabs, header)
  - `V-0910` F-WSP-047 / Portal header, menu and footer: `sys_ux_page_property` rows with JSON; `sys_ux_page_property.route` limits a row to one route. The portal shell reads the … (`ch17c-features-workspace.md:199`; section: 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBT-137.
  - `V-0928` F-WSP-153 / Notifications in the header: The instance has one row, on Service Operations Workspace (read-only case UIBT-149) [PDI]. Its value is the sys_id of the … (`ch17c-features-workspace.md:346`; section: 17c.6 Search, notifications, inbox and chat)
  - `V-0937` F-WSP-441 / Default page after login: Set the system property `glide.login.home`. The video gives `/now/nav/ui/home` as the value for the Next Experience home. The … (`ch17c-features-workspace.md:586`; section: 17c.11 Unified Navigation) Was in UIBT-151.
  - `V-0960` - The app config sys_id in `wbApplicabilityConfigId` does no harm (test UIBT-50). Whether an audience sys_id changes anything was not tested. (`ch18-transpiler.md:1348`; section: 18.6.5 Set E: a workspace with a list menu) Was in UIBT-137.
  - `V-1007` [PDI] **PARTLY ANSWERED [TEST]**: the app config sys_id does no harm (test UIBT-50). The other property that `Workspace()` fills this way is `view`. There the value must … (`ch18-transpiler.md:2914`; section: 18.12 Open questions) Was in UIBT-137.
  - `V-1039` `maxActivePageCount`, `timeLeftWarning` and `sys_ux_page_property.route` were not tested (test UIBT-137). (`ch18-transpiler.md:2999`; section: 18.12 Open questions)

### 23. UIBT-155: Custom component CLI: manifest keys and deploy cases

- **Class, effort, origin:** A, L, first backlog, not run
- **What to write:** Extend the project `tests/custom-component/uibm-hello`: add `slots`, `innerComponents`, `interfaceApiName`, `requiredSysProps`, `glideUserPreferences`, the lifecycle actions and an event. Deploy. Deploy a second project with the same tag from another scope. Run `generate-update-set` with and without `-fa`. Run `sync`.
- **What to check:** The rows and fields that each manifest key fills. The scope part of the page event key. What the second deploy overwrites. The toolbox flag on `sys_uib_toolbox_component`.
- **What it needs:** The `snc` tool with a working profile, and an empty scope for each deploy. Never `--force` in a scope that holds pages.
- **Settles 31 items (31 tags):**

  - `V-0256` A custom component property can name an interface. The `now-ui.json` property key is `interfaceApiName`. [NPM] No sample in our sources uses the key. (`ch07-components.md:764`; section: 7.2.12 Tables that shape the configuration panel) Was in UIBT-155.
  - `V-0441` No source in this project shows `COMPONENT_RENDERED`, `COMPONENT_DISCONNECTED`, `COMPONENT_DOM_READY` or `COMPONENT_ERROR_THROWN`. (`ch12-custom-components.md:553`; section: 12.4.6 Lifecycle actions) Was in UIBT-155.
  - `V-0442` This book has no evidence for its options. (Context: One speaker said in 2020 that `createGraphQLEffect` was for internal use only. [VID 6MbgVMrB8vo 30:31]) (`ch12-custom-components.md:596`; section: 12.4.8 Effects: GraphQL) Was in UIBT-155.
  - `V-0443` Whether a slotted component can send an action to the component that holds the slot is not sure. [VID 6MbgVMrB8vo 57:42] (`ch12-custom-components.md:672`; section: 12.4.10 Slots) Was in UIBT-155.
  - `V-0444` No manifest in the sources uses the key. So this book has no example of it. (Context: The manifest schema in the CLI package has the key `slots` for a component. It is a … (`ch12-custom-components.md:674`; section: 12.4.10 Slots) Was in UIBT-155.
  - `V-0445` **Properties.** This example reads two properties and changes one. A digest writer rebuilt it from a video. [VID dPYGhL41I7s 5:24] (`ch12-custom-components.md:704`; section: 12.4.11 Full examples) Was in UIBT-155.
  - `V-0446` **Search with debounce.** A digest writer rebuilt this from a video. The action names are examples. [VID CdFnaYehZPQ 35:55] (`ch12-custom-components.md:793`; section: 12.4.11 Full examples) Was in UIBT-155.
  - `V-0447` What the list does at run time is not sure. (Context: The events demo has `[]` although it renders `now-button`. So the build does not enforce the list. [GH]) (`ch12-custom-components.md:908`; section: 12.5.2 components.&lt;tag&gt;) Was in UIBT-155.
  - `V-0459` No source pair proves the mapping. (Context: The fields are `internal_component`, `config_layout`, `external_configuration_sources` and `scripted_config_policy`.) (`ch12-custom-components.md:1274`; section: 12.5.7 The manifest schema in the CLI package) Was in UIBT-155.
  - `V-0467` Whether `now-cli` 30.2.0 works with these options and without `snc` is not tested. (Context: The `develop` command builds its request header from them: `Bearer` … (`ch12-custom-components.md:1570`; section: 12.7.4 Login and where the password goes) Was in UIBT-155.
  - `V-0471` Whether `sync` works through `snc ui-component` is not sure. (Context: \| `sync` \| Internal. It syncs npm dependency versions from the instance. \| [NPM] \|) (`ch12-custom-components.md:1727`; section: 12.7.7 The command set of version 30.2.0) Was in UIBT-155.
  - `V-0472` Which component features make the CLI write them is not sure. (Context: The test deploy of a small component wrote no row in these three tables. [TEST]) (`ch12-custom-components.md:1906`; section: 12.7.9 What deploy does) Was in UIBT-155.
  - `V-0474` The package does not explain the option beyond its name. (Context: Its default is `false`. [NPM]) (`ch12-custom-components.md:1963`; section: 12.7.10 generate-update-set and the -fa option) Was in UIBT-155.
  - `V-0476` The lowest Node.js version that works with 30.2.0 is not known. (Context: So version 30.2.0 does not need Node 22 exactly. It also does not need npm 8.5.5. [TEST]) (`ch12-custom-components.md:2028`; section: 12.7.12 Node.js versions) Was in UIBT-155.
  - `V-0479` An administrator could move the component with that `Default` update set. The test did not try this. (Context: This differs from `now-sdk install`. That command wrote no … (`ch12-custom-components.md:2281`; section: 12.7.14 Deploy test on dev435256: what is now proven) Was in UIBT-155.
  - `V-0502` Whether they deliver these plans is not sure. (Context: They are `--type-check` and `--fetch-assets-from-instance` (section 12.7.7). [NPM]) (`ch12-custom-components.md:3808`; section: 12.13 Limits) Was in UIBT-155.
  - `V-0504` - Write a page event mapping key as `<scope>.<event_name>`. Which scope goes there needs a test. [GH] (`ch12-custom-components.md:3857`; section: 12.15 What this means for a transpiler) Was in UIBT-155.
  - `V-0505` The last point is a deduction from the rule. No test in this project proves it. (Context: - When the transpiler writes the wrapper records itself, the same ids keep a … (`ch12-custom-components.md:3875`; section: 12.15 What this means for a transpiler) Was in UIBT-155.
  - `V-0508` The file `example/element.js` holds one guess. (Context: \| DOM events use `on-<event name>` \| `on-click` \| 12.4.2 \|) (`ch12-custom-components.md:4135`; section: 12.17.2 The files) Was in UIBT-155.
  - `V-0509` B: Not sure that it works. Not run. (`ch12-custom-components.md:4147`; section: 12.17.3 The three routes in the README) Was in UIBT-155.
  - `V-0550` The deploy computes each `sys_id` from the component tag (section 14.3.5). [NPM] Two projects with the same tag address the same rows, even from different scopes. [NPM] … (`ch14-scopes.md:646`; section: 14.7 Name collisions) Was in UIBT-155.
  - `V-0571` - Whether two component projects with one tag in two scopes overwrite each other. (Context: A test deleted a decoy row of category `page`, and later a live page variant. … (`ch14-scopes.md:1382`; section: Case C) Was in UIBT-155.
  - `V-0616` `--fetch-assets-from-instance`: The package gives no more detail than the option name. (`ch16-lifecycle.md:405`; section: 16.3.5 What an app install records) Was in UIBT-155.
  - `V-0617` The `Default` update set may be a third way to move the component. We did not test that move. (Context: This differs from `now-sdk install`, which wrote no … (`ch16-lifecycle.md:433`; section: 16.3.5 What an app install records) Was in UIBT-155.
  - `V-0618` We did not test what UI Builder shows for such a variant. (Context: So a forced deploy can leave orphan `sys_ux_screen` rows on an instance. [TEST]) (`ch16-lifecycle.md:455`; section: 16.3.5 What an app install records) Was in UIBT-155.
  - `V-0619` We did not test controllers, sub pages or the pages of a Fluent application. (Context: We did not test what UI Builder shows for such a variant.) (`ch16-lifecycle.md:456`; section: 16.3.5 What an app install records) Was in UIBT-155.
  - `V-0702` So the forum note is true: UI Builder caches component definitions in the browser. [COMM] [TEST] Not run: a new deploy of a component, a clear of the database, and the … (`ch16-lifecycle.md:3419`; section: 16.11.5 The browser databases of UI Builder and of the shell) Was in UIBT-155.
  - `V-0731` Nobody in this project saw the first three items on an instance. (Context: …sition_element_id` = `modalContainerViewport` as the only route hides its page in the page` … (`ch16-lifecycle.md:4740`; section: 16.19.4 Risks from tools outside UI Builder) Was in UIBT-155.
  - `V-0947` F-WSP-438 / Validation and more keys of `now-ui.json`: Version 30.2.0 adds `entryPoint` and `suspendOnViewChange`. `slots` is a list of strings. It feeds the … (`ch17c-features-workspace.md:703`; section: 17c.13 Custom components) Was in UIBT-155.
  - `V-0948` F-WSP-439 / Node.js version of the tool: Local set-up only. The 24.0.x README says it supports Node version 14. The project template of 30.2.0 has `engines.node >=22` … (`ch17c-features-workspace.md:704`; section: 17c.13 Custom components) Was in UIBT-155.
  - `V-0996` [TEST] The command that writes such a file is `generate-update-set` of the package `@servicenow/cli` (section 18.3.1). [NPM] We did not run that command, so we did not … (`ch18-transpiler.md:2536`; section: 18.9.5 The smallest wrapper seen) Was in UIBT-155.

### 24. UIBT-156: Custom component deploy as a non-admin user

- **Class, effort, origin:** A, M, first backlog, not run
- **What to write:** Run a real `snc ui-component deploy` as a user with `sn_g_app_creator.app_creator`, as an app creator who is a delegated developer, and as a user with the two read rules on `sys_app`.
- **What to check:** Which deploy works for an existing scope and for a new scope, and the error text.
- **What it needs:** The `snc` tool, and a second user (`uibm.roletest` or `uibm.t.session`) with a password.
- **Settles 6 items (7 tags):**

  - `V-0468` - Round 4 used impersonation, not a real `snc` login. If a full deploy works for such a user is not known. (`ch12-custom-components.md:1599,4256`; section: 12.7.4 Login and where the password goes; 12.17.5 The checks after the deploy) Was in UIBT-156.
  - `V-0480` This is also likely for a deploy into a scope that exists. (Context: A real `snc ui-component deploy` as that user fails (section 12.7.18). [TEST]) (`ch12-custom-components.md:2494`; section: 12.7.16 Round 3 of the test: the role for a full deploy, and) Was in UIBT-156.
  - `V-0481` We do not know if that user passes `isScopeAdmin` for the app. (Context: One case is not tested. The app creator makes the creator of an app a delegated developer … (`ch12-custom-components.md:2532`; section: 12.7.16 Round 3 of the test: the role for a full deploy, and) Was in UIBT-156.
  - `V-0482` A first try with `app_engine_admin` and the scope `x_906694_uibm_r4` returned 400 "Scope name invalid". The cause is not known. [TEST] (`ch12-custom-components.md:2600`; section: 12.7.17 Round 4 of the test: which role passes the app creat) Was in UIBT-156.
  - `V-0483` - We did not test if the creator of an app passes as its scope administrator. A real login test must decide this. (`ch12-custom-components.md:2611`; section: 12.7.17 Round 4 of the test: which role passes the app creat) Was in UIBT-156.
  - `V-0484` - Our best guess for the reason behind it is about the current application. The app creator must set the current application and the update set of the session. That step … (`ch12-custom-components.md:2684`; section: 12.7.19 Round 6 of the test: the ACLs that make the role-onl) Was in UIBT-156.

### 25. UIBS-43: Network and DOM reads

- **Class, effort, origin:** B, S, new
- **What to do:** With the browser tools open: load a page as a refused user and find the call that holds the access decision. Open a classic page in the shell and find the place of `<iframe id="gsft_main">`. Press "Clear UI Builder cache" and read the requests. Click a button that opens a modal through the Form controller.
- **What to check:** Name the call, the DOM path and the requests.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation. For the cache part also the admin sign-in.
- **Settles 9 items (12 tags):**

  - `V-0068` [TEST] The access check does not stop the load. For a refused user the shell, the shell calls and the data call of the page all answer HTTP 200, with data. The refusal … (`ch02-architecture.md:59`; section: 2.2 The chain of records)
  - `V-0071` Does `sn-legacy-screen` use an iframe?: PARTLY ANSWERED [PDI] (UIBT-135): the component draws nothing; the app shell code makes `<iframe id="gsft_main">`. See 2.3.3. The … (`ch02-architecture.md:150,1415`; `ch11-next-experience.md:505`; section: 2.3.3 Classic pages inside the Next Experience frame; 2.20 Open questions …)
  - `V-0087` In what order does the platform check the route ACL and load the frames?: PARTLY ANSWERED [TEST] by tests UIBT-106 and UIBT-112: the check does not stop the load. The … (`ch02-architecture.md:1417`; section: 2.20 Open questions)
  - `V-0370` [PDI] The handler is read: the key `sn_sow_record.SOW_RECORD#OPEN_FORM_MODAL_V2` of "SRP Record" has one `DATABROKER_OP` target, the controller "Form" with the operation … (`ch10-actions.md:1927`; section: 10.12.3 A button that opens a modal (UXF client action))
  - `V-0589` - The refusal is drawn in the content area afterwards. We did not find the call that carries the decision. (`ch15-security.md:938`; section: 15.4.11 One access rule for every scope case: tests UIBT-106)
  - `V-0606` 26: Not found and not tested (tests UIBT-106 and UIBT-112, 15.4.11). (`ch15-security.md:1910`; section: 15.17 Open questions)
  - `V-0703` F-SAVE-014 / Clear the UI Builder cache: Test UIBS-23: a message only: "UI Builder cache has been cleared. Refresh your web browser for these changes to take effect." No … (`ch16-lifecycle.md:3421`; `ch17a-features-experience.md:933`; section: 16.11.5 The browser databases of UI Builder and of the shell; 13. Save, undo, redo and shared editing)
  - `V-0712` Log state: …xpand `[[Target]]`. The runtime code agrees: `api.state` is a `new Proxy(...)` around a plain copy of the state (read-only case UIBT-145, section 6.5.8). … (`ch16-lifecycle.md:3888`; section: 16.14.2 Script techniques)
  - `V-1027` 75. Which call carries the access decision for a refused page? Tests UIBT-106 and UIBT-112 did not find it. (`ch18-transpiler.md:2984`; section: 18.12 Open questions)

### 26. UIBT-215: The Workspaces menu in a running session

- **Class, effort, origin:** A, S, new
- **What to write:** Insert a workspace row. Reload the running session each minute for 10 minutes. Then run `cache.do`.
- **What to check:** Note when the entry shows. Note what `cache.do` changes.
- **What it needs:** A go-ahead for `cache.do`: it flushes the cache of the whole instance.
- **Settles 7 items (14 tags):**

  - `V-0098` The change always shows in a new session. In a running session, a reload was enough in one test and not in another. The cause is not known. (`ch03-experience-tables.md:441`; `ch09-workspaces.md:2556,2973`; `ch11-next-experience.md:856`; `ch16-lifecycle.md:3297`; section: Behaviour; 9.11 The Workspaces menu …)
  - `V-0099` The menu also filters by route access: a user with fewer roles saw fewer workspaces. A cache flush for a running session is not tested. (`ch03-experience-tables.md:441`; `ch11-next-experience.md:862`; `ch18-transpiler.md:585,2941`; section: Behaviour; 11.9.5 The Workspaces menu …)
  - `V-0100` No row was changed. So the one `sys_ux_registry_m2m_category` row is enough. [TEST] Later on the same day the running `admin` session listed that entry too, and two new … (`ch03-experience-tables.md:442`; section: Behaviour)
  - `V-0332` So a reload was enough in one test and not in another. The cause is not known. (Context: No cache flush and no new login was needed.) (`ch09-workspaces.md:2564`; section: 9.11 The Workspaces menu)
  - `V-0957` So the one `sys_ux_registry_m2m_category` row is enough. Test UIBT-143 saw another result: a new row showed after one page reload in the running session, twice. [TEST] … (`ch18-transpiler.md:585`; section: 18.6.1 Set A: an empty experience)
  - `V-1049` UIBT-11: A new session (impersonated `uibm.roletest`) lists it. No row was changed. Test UIBT-143 later saw a new entry after one page reload. So a reload was enough in … (`ch18-transpiler.md:3326`; section: 18.13.6 Phase 1: experience, pages and variants (catalogue p)
  - `V-1055` 129. **Tell the user about the Workspaces menu.** A new entry always shows in a new session. In a running session a reload was enough in one test and not in another; the … (`ch18-transpiler.md:3803`; section: 18.14 Notes for the prompt)

### 27. UIBT-216: Workspace lists and wrappers: the open parts

- **Class, effort, origin:** A, M, new
- **What to write:** Write `sys_ux_list` rows with `roles` and with `groups`. Write two record header wrappers with the same `order` and different `specificity`. Write ribbon settings and one `sys_aw_ribbon_setting` row.
- **What to check:** Open the list menu and a record as two test users.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation.
- **Settles 6 items (6 tags):**

  - `V-0319` - `sys_ux_list` also has its own fields `roles` and `groups`. They were not tested. (Context: … So the link row is not optional. Write one for every list that a normal … (`ch09-workspaces.md:1088`; section: 9.5.6 Audiences for lists: `sys_ux_applicability` and `sys_u)
  - `V-0320` The pattern works. An experience with no configuration property falls back as sections 9.6.4 and 9.6.6 describe. Among headers the lowest `order` wins. Not tested: … (`ch09-workspaces.md:1657`; section: 9.6.9 The four wrappers follow one pattern)
  - `V-0326` A row with an empty `workspace` and `experience_restricted` = `false` is tied to no experience. [PDI] For `sysrule_view_workspace`, every configurable workspace applies … (`ch09-workspaces.md:2032`; section: 9.8.2 What configurable workspaces still read)
  - `V-0341` - Who sees a `sys_ux_list` row that has no `sys_ux_applicability_m2m_list` row: `admin` sees it (test UIBT-51). [TEST] ANSWERED [TEST] by test UIBT-115: no other user … (`ch09-workspaces.md:2972`; section: 9.15 Open points)
  - `V-0597` So for normal users a list needs an audience link row. `sys_ux_list` also has its own fields `roles` and `groups`. They were not tested. (`ch15-security.md:1384`; section: 15.6.8 The complete variant rule and the audience fields: te)
  - `V-1030` 78. Does a raw role name in `sys_ux_applicability.roles` work? Do `sys_ux_list.roles` and `sys_ux_list.groups` filter a list? Do field ACLs cut the data of a GraphQL … (`ch18-transpiler.md:2987`; section: 18.12 Open questions)

### 28. UIBT-217: Run the script API calls that were only read

- **Class, effort, origin:** A, S, new
- **What to write:** On a test page add client scripts that call `api.setStates`, `helpers.translateSync` inside a `function handler`, and `helpers.navigate.to` with `passiveNavigation` in both positions. Log the callback value of a workspace UI action.
- **What to check:** Read the console and the state after each click.
- **What it needs:** Nothing new.
- **Settles 6 items (6 tags):**

  - `V-0229` `api.setStates`: Sets more than one state value in one call. No call was run. (`ch06-scripts-events.md:929`; section: 6.5.8 The script API, read from the runtime code)
  - `V-0230` **`helpers.translateSync` is not a member of this object.** It is not a client script helper. [PDI] On the instance, 11 scripts with `function handler` call … (`ch06-scripts-events.md:1001`; section: 6.5.8 The script API, read from the runtime code)
  - `V-0231` Nothing in the three assets reads `params.passiveNavigation`. [PDI] A click with the meta key or the control key also gives a passive navigation. [PDI] The call was not … (`ch06-scripts-events.md:1022`; section: 6.5.8 The script API, read from the runtime code)
  - `V-0232` The `helpers` object of a client script (function `handler`) has no `translateSync`. [PDI] The count of 1,094 scripts in the table below is mostly transform scripts. 11 … (`ch06-scripts-events.md:1030`; section: 6.6 The `helpers` object)
  - `V-0233` [PDI] The fifth argument becomes the top-level payload key `passiveNavigation`, and the shell reads that key. A value inside the third argument is passed on as a plain … (`ch06-scripts-events.md:1086`; section: 6.6.1 `helpers.navigate`)
  - `V-0350` [VID ktoBZ_GBg3I 74:15] (Context: ```) (`ch10-actions.md:492`; section: 10.5.3 Client Script) Was in UIBT-146.

### 29. UIBS-44: Toolbox rows left: properties, events and presets of single components

- **Class, effort, origin:** B, L, new
- **What to do:** For the component rows that still carry an open tag: add the component, set each property that the row names, and save.
- **What to check:** Read the node in `composition` and compare with the row.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 19 items (19 tags):**

  - `V-0144` The name `disabledEventTargetIds` fits a list of preset handlers that the page turns off. No source confirms that. (`ch04-macroponent.md:1132`; section: 4.4.8 preset) Was in UIBS-06.
  - `V-0299` These are the required URL fields. `valueType` = `param` appears on the optional ones. [PDI] This matches the "Form bundle" behaviour in a video: UI Builder asks to add … (`ch08-templates-controllers.md:1216`; section: 8.4.6 `controller_config_guidance`) Was in UIBS-06.
  - `V-0830` F-EDT-140 / Preset menu on a repeater: No source pairs the menu with a saved node (`ch17b-features-editor.md:384`; section: 17b.9 Presets and bundles) Was in UIBS-06.
  - `V-0844` F-EDT-219 / Button stateful: `definition.id` `0313682da64ddc3cca24c56f639e409d`. Seven nodes, all in the repository `dalestubblefield/next-cool-themes`. No stored … (`ch17b-features-editor.md:502`; section: 17b.13.3 Buttons and inputs) Was in UIBS-01.
  - `V-0845` F-EDT-229 / Date-Time-Interval, Date interval: Not sampled (`ch17b-features-editor.md:512`; section: 17b.13.3 Buttons and inputs) Was in UIBS-01.
  - `V-0846` F-EDT-238 / List: column dot-walk: The columns value holds the dot-walked name (`ch17b-features-editor.md:526`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0847` F-EDT-246 / Action bar: UI action selected (`ch17b-features-editor.md:534`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0848` F-EDT-427 / Activity stream: `definition.id` `821dfc11da1d0fb007579ccb53738fd5`. The node `activity_stream` of the Standard record template has the preset … (`ch17b-features-editor.md:536`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0849` F-EDT-250 / Playbook: `definition.id` `ed99051389038d7a6d57069eecc5a122` (2 nodes, 2 repositories). No stored event mapping was sampled (`ch17b-features-editor.md:540`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0850` F-EDT-429 / List - Related: The instance row has the name "List - Related" and `category` `component` [PDI]. The Standard record template uses it two times: as … (`ch17b-features-editor.md:542`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0851` F-EDT-430 / Stackable Side By Side Panel: `definition.id` `6eabdb67867c8c8d73f82c4d4b79954b`, `category` `component` [PDI]. In the Standard record template it holds … (`ch17b-features-editor.md:543`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0852` F-EDT-431 / Display only form: The instance row has the name "Display only form" and `category` `component` [PDI]. In the Standard record template it is the node … (`ch17b-features-editor.md:544`; section: 17b.13.4 Lists, records and forms) Was in UIBS-01.
  - `V-0853` F-EDT-252 / Data visualization: A change of type replaces the component. The instance also has a row "Data Visualization", `category` `component`, sys_id … (`ch17b-features-editor.md:550`; section: 17b.13.5 Data visualization and complex components) Was in UIBS-01.
  - `V-0854` F-EDT-463 / Data visualization: the 20 chart types: The toolbox row names the group in `sys_uib_toolbox_component.group` and the category in … (`ch17b-features-editor.md:551`; section: 17b.13.5 Data visualization and complex components) Was in UIBS-01.
  - `V-0855` F-EDT-253 / Data visualization with manual data: Not sampled (`ch17b-features-editor.md:552`; section: 17b.13.5 Data visualization and complex components) Was in UIBS-01.
  - `V-0856` F-EDT-460 / Accordion, Accordion Item: `definition.id` `82706d443c30909f8c994c09af16214f` (accordion) and `314aa7dd747d12938bb84b08191b4b30` (item). One node each, in … (`ch17b-features-editor.md:649`; section: 17b.13.7 More toolbox components) Was in UIBS-01.
  - `V-0857` F-EDT-464 / Other toolbox components with no page sample: The ids come from `sys_uib_toolbox_component.macroponent`. Properties and events are not yet observed (`ch17b-features-editor.md:652`; section: 17b.13.7 More toolbox components) Was in UIBS-01.
  - `V-0922` F-WSP-132 / Activity stream tags: A property of the component node in `sys_ux_macroponent.composition`. Agents can tag entries but cannot create tags. The JSON shape is … (`ch17c-features-workspace.md:316`; section: 17c.5 Record page) Was in UIBS-01.
  - `V-0925` F-WSP-427 / Reference popover (record preview): The standard record page has the parts "Reference Info Content" and "Reference Info Popover". The shipped field decorator … (`ch17c-features-workspace.md:329`; section: 17c.5 Record page) Was in UIBS-01.

### 30. UIBT-157: Property shapes of complex components

- **Class, effort, origin:** A, L, first backlog, not run
- **What to write:** Write a page with a Stepper, a Kanban board and Nested comments. Use the item shapes that the videos give.
- **What to check:** Which keys each component needs to render.
- **What it needs:** Nothing new. Record writes and a run-time read. Nobody started it.
- **Settles 4 items (4 tags):**

  - `V-0263` Typical Stepper items, reconstructed from a video: `[{"id":"1","label":"New"},...]`. [VID wdnDuwHvdak 0:50] (`ch07-components.md:1219`; section: 7.4.7 Indicators and messages) Was in UIBT-157.
  - `V-0267` - A Kanban lane object has `id`, `title`, `name`, `styles` and `options`. A card object has `id`, `title`, `order`, a lane ID and a `record`. The exact key spellings are … (`ch07-components.md:1383`; section: 7.4.13 Calendar, board, playbook and other complex component) Was in UIBT-157.
  - `V-0268` - Other card keys named in the videos are `options`, `labels`, `users`, `dueDate` and `dueDateDisplayValue`. Speakers disagree on how many keys a card needs. One says … (`ch07-components.md:1384`; section: 7.4.13 Calendar, board, playbook and other complex component) Was in UIBT-157.
  - `V-0269` - Nested comments takes `comments` and `actions` as JSON arrays. A comment carries a sys_id, a date, a text, user details, a reaction flag and `children`. The exact keys … (`ch07-components.md:1385`; section: 7.4.13 Calendar, board, playbook and other complex component) Was in UIBT-157.

### 31. UIBS-45: Handler forms left

- **Class, effort, origin:** B, M, new
- **What to do:** For the handler rows that still carry an open tag: add the handler with non-default values and save.
- **What to check:** Read the `eventMappings` entry.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 15 items (15 tags):**

  - `V-0209` These labels support the match between each builder name and each stored name. We did not see the builder write each one. [PDI] (`ch05-data.md:2152`; section: 5.8.3 The events of a data resource) Was in UIBS-02.
  - `V-0224` - One stream could not set a Boolean parameter to false with the no-code handler. The speaker suspected a string value against a Boolean type. [VID 0e8Xkr5okbM 48:35] (`ch06-scripts-events.md:206`; section: 6.2.7 Behaviour that affects tests) Was in UIBS-02.
  - `V-0234` [PDI] Their effect on the handler dialog is an inference from the labels. (Context: [PDI] [GH] [SHARE]) (`ch06-scripts-events.md:1483`; section: 6.8.4 The payload schema: `sys_ux_event.props`) Was in UIBS-02.
  - `V-0235` The docs also name "Breadcrumb URL changed" as an inherited handler, with no description. [DOC] One video names an "Open record" handler. [VID yZVH38ikxcg 8:47] Neither … (`ch06-scripts-events.md:2020`; section: 6.11 The standard event handlers) Was in UIBS-02.
  - `V-0236` [VID m2b6L9BL5ns 10:30] (route and key names (Context: ```) (`ch06-scripts-events.md:2121`; section: 6.11.2 Open page or URL (Link to destination)) Was in UIBS-02.
  - `V-0872` F-EDT-485 / Handler configuration panels: That each row drives one handler form is read from the names (`ch17b-features-editor.md:823`; section: 17b.17.1 Mapping features) Was in UIBS-02.
  - `V-0873` F-EDT-338 / Event mapping on a declarative action: One row holds `"multiInstField":"sysId"` as a bare string, not as a typed value. The rows that the editor button … (`ch17b-features-editor.md:829`; section: 17b.17.1 Mapping features) Was in UIBS-02.
  - `V-0877` F-EDT-358 / Breadcrumb URL changed: The `sys_ux_event` row `BREADCRUMB_DATA_URL_UPDATED` in scope `sn_shell_utils` has the label "Breadcrumb url changed" and the sys_id … (`ch17b-features-editor.md:854`; section: 17b.17.2 The standard handlers) Was in UIBS-02.
  - `V-0878` F-EDT-360 / User preference updated: The `sys_ux_event` row `USER_PREF_UPDATED` in scope `sn_canvas_core` has the sys_id `ad55cc4c536910105a20ddeeff7b12bb` [PDI]. No … (`ch17b-features-editor.md:856`; section: 17b.17.2 The standard handlers) Was in UIBS-02.
  - `V-0879` F-EDT-361 / Call a handled event of the page: The `apiName` is `<scope>.<EVENT_NAME>` with no relay suffix. The `sysId` should be the `sys_ux_event` row of the handled … (`ch17b-features-editor.md:857`; section: 17b.17.2 The standard handlers) Was in UIBS-02.
  - `V-0881` F-EDT-477 / Inside a dialog: Close dialog, Set dirty state, Set heading: Three `sys_ux_event` rows in scope `sn_uxf`: `UXF#CLOSE_DIALOG_REQUEST` … (`ch17b-features-editor.md:862`; section: 17b.17.2 The standard handlers) Was in UIBS-02.
  - `V-0882` F-EDT-479 / Shell handlers: Page title update requested, Open Utility Menu, Add History Entry, Viewport selected, Screen Close Confirmed: One stored target has … (`ch17b-features-editor.md:864`; section: 17b.17.2 The standard handlers) Was in UIBS-02.
  - `V-0885` F-EDT-481 / Other page-level source events: Which of them the tab lists is not yet observed (`ch17b-features-editor.md:890`; section: 17b.18 Page events, handled events, dispatched events and pa) Was in UIBS-02.
  - `V-0895` F-EDT-419 / Visualization drill-down: The relay records of row F-EDT-345. The payload holds `EVENT_PAYLOAD_BINDING` values with the addresses `["params","table"]` and … (`ch17b-features-editor.md:961`; section: 17b.21.1 Wiring patterns from the videos and from the templa) Was in UIBS-02.
  - `V-0896` F-EDT-420 / Hidden filter that follows the record: A `sys_ux_client_script` row, a `CLIENT_SCRIPT` target under `MACROPONENT_READY`, and a JSON client state parameter. … (`ch17b-features-editor.md:962`; section: 17b.21.1 Wiring patterns from the videos and from the templa) Was in UIBS-02.

### 32. UIBT-218: Themes: audiences, a new login, an empty `m2m_app_theme`

- **Class, effort, origin:** A, M, new
- **What to write:** Put an audience on `m2m_app_theme`, `m2m_theme_style` and `m2m_app_config_theme` rows of the UIBM themes. Write a theme preference row by the Table API and log in again. Import a theme as an update set.
- **What to check:** Which theme shows for two test users. Whether the new login reads the preference.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation. The case of an empty `m2m_app_theme` needs a delete of two stock rows and so a go-ahead of the owner.
- **Settles 13 items (13 tags):**

  - `V-0005` - The shell theme tests (UIBT-60, UIBT-61 and B1-19) ran as `admin` only. They set no audience on a theme row and ran no update set import. The property … (`ch00-front.md:112`; section: Limits)
  - `V-0407` The platform does not validate the Style field. Empty or invalid JSON gives a white screen in the shell. The smallest safe value is `{}`. JSON comments are not allowed. … (`ch11-next-experience.md:1539`; section: 11.13.4 `sys_ux_style` (UX Style)) Was in UIBT-140.
  - `V-0408` The Sand "Dark" variant (`576e40fb`) has no `isDark` key and 5682 hooks. So it is a full palette, not a difference layer. [PDI] No source says how the platform treats a … (`ch11-next-experience.md:1828`; section: 11.13.6 Variants and dark mode) Was in UIBT-140.
  - `V-0410` The look did not change, because `m2m_app_theme` has rows. [TEST] One video says that the look changes as soon as the property exists, even with an empty value. [VID … (`ch11-next-experience.md:2106`; section: 11.13.11 Applying a theme to the shell: `sys_ux_app.theme`, )
  - `V-0411` The result is not a cache effect. [TEST] The paragraphs after the JSON give the detail. Tests UIBT-61 and B1-19 later covered themes built from `sys_ux_style` rows, as … (`ch11-next-experience.md:2217`; section: 11.13.13 Which theme wins inside the shell) Was in UIBT-140.
  - `V-0412` Vega does not link Spacing, Motion, the UI16 compatibility style or Mobile Colors Default. Those probably come from the parent chain. No record states the merge order. (`ch11-next-experience.md:2291`; section: 11.13.14 Walk-through: how Vega extends Polaris) Was in UIBT-140.
  - `V-0413` It sits above the stock styles at order 0. That fits the rule that a higher order wins. [SHARE] One video says that order on variant rows "doesn't matter". [VID … (`ch11-next-experience.md:2370`; section: 11.13.15 Real themes from Share) Was in UIBT-140.
  - `V-0414` No source says whether the platform ignores the misspelled keys. (Context: \| Free white space \| Tabs, blank lines and spaced triplets such as `"136, 0, 115"` all ship … (`ch11-next-experience.md:2413`; section: 11.13.15 Real themes from Share) Was in UIBT-140.
  - `V-0962` [SHARE] Test UIBT-61 wrote that property on dev435256, and nothing changed. [TEST] The property is the old way. The documents say that the instance reads it only when … (`ch18-transpiler.md:1697`; section: 18.6.7 Set G: a custom theme)
  - `V-1009` 55. Does `glide.ui.polaris.theme.custom` apply a theme when `m2m_app_theme` has no rows? The documents say yes. The test needs a delete of the stock rows, so it did not … (`ch18-transpiler.md:2955`; section: 18.12 Open questions)
  - `V-1010` 56. Does a new login read a theme preference row that the Table API wrote? In test UIBT-61 the running session did not read it. (`ch18-transpiler.md:2956`; section: 18.12 Open questions)
  - `V-1011` 57. How does an audience on `m2m_app_theme`, `m2m_theme_style` or `m2m_app_config_theme` change the result? Batch H set no audience. (`ch18-transpiler.md:2957`; section: 18.12 Open questions)
  - `V-1012` 58. Does the Theme tab of Preferences go away with exactly one published theme and no variant? A video says so. Batch H had four published themes. (`ch18-transpiler.md:2958`; section: 18.12 Open questions)

### 33. UIBT-219: Read-only sweep 5

- **Class, effort, origin:** A, M, new
- **What to write:** Read: the 39 hidden toolbox rows; the code that resolves a `$ref`; the 17 template slugs against `sys_uib_template`; the old chart tag; `sys_app.license_model` and its default; the 7 layout rows that nothing points to; the versions of the 11 dependencies; `sys_update_version` rows of unchanged files; the rule rows that "Scan all issues" runs.
- **What to check:** One answer for each point, with the query.
- **What it needs:** Nothing new. Reads only.
- **Settles 42 items (46 tags):**

  - `V-0081` The app shell called the plain `/exec` path for the page properties (section 15.4.10). [TEST] The table label says that the rows serve "embeddables". The notes do not … (`ch02-architecture.md:1400,1426`; section: 2.19 Notes on the run-time engine; 2.20 Open questions) Was in UIBT-135.
  - `V-0101` The menu also filters by route access. [TEST] `uibm.roletest` did not see Asset Workspace, CMDB Workspace, Request App Workspace and Service Operations Workspace. … (`ch03-experience-tables.md:444`; `ch09-workspaces.md:2566`; `ch11-next-experience.md:864`; section: Behaviour; 9.11 The Workspaces menu …) Was in UIBT-143.
  - `V-0253` [PDI] UI Builder hides every `true` row from the toolbox. Test B1-06 showed this for all 241 rows. [TEST] The toolbox also hides 39 rows with `false` (section 7.1.2). So … (`ch07-components.md:586`; section: 7.2.10 `sys_uib_toolbox_component` (Builder Component))
  - `V-0255` The instance has 3 distinct `$ref` values: `now#/sn_nxui_framework/query`, `now#/sn_nxui_framework/table` and `now#/sn_nxui_framework/sys-id`. Each one matches a … (`ch07-components.md:736`; section: 7.2.12 Tables that shape the configuration panel)
  - `V-0265` [DOC] ([Horizon](https://horizon.servicenow.com/workspace/components)) So a generator should write the Pie chart of the Data visualization group, not the old tag. We did … (`ch07-components.md:1342`; section: 7.4.12 Data visualization, filters and dashboards)
  - `V-0289` **The Viewport Modal.** UI Builder 30.1.12 does not write the id `61c315e9ccb8970546c30f3e2da41a32` of section 7.14.4. It writes a Custom modal that holds a headless … (`ch07-components.md:3206`; section: 7.14.8 What the builder writes for each overlay (test B1-08))
  - `V-0292` - We did not match the 17 slugs with the template rows of dev435256. (Context: [DOC] ([Horizon, Record page … (`ch08-templates-controllers.md:136`; section: 8.2.4 The templates on the instance)
  - `V-0306` The new macroponent has `category` = `component` and an empty `root_component`. The blog also says that a macroponent with a root component is a code component and one … (`ch08-templates-controllers.md:2264`; section: 8.7.3 Component Builder)
  - `V-0334` [VID 74_UkoNGIfE 7:30] A second video describes the user criteria property. The value `false` gives one landing page for all users. The value `true` lets user criteria … (`ch09-workspaces.md:2727`; section: 9.13.3 Search, menu and banners) Was in UIBT-148.
  - `V-0346` - The 13 odd rows of the instance can come from a later change of `view` or `workspace`, or from a commit. A commit stores the file value (test UIBT-114). The test did … (`ch10-actions.md:353`; section: 10.4.6 Specificity)
  - `V-0357` Of the other 29, 22 are a literal `actionConfigId` in at least one macroponent. Example: the macroponent "Catalog items" (`ccccb74573021010e12d1e3014f6a7ca`). [PDI] 7 … (`ch10-actions.md:1125`; section: 10.9.2 How an experience points to its action configuration)
  - `V-0388` - Which `sowformmodalv2` route row the "SRP Record" page uses. (Context: - Why 4 action rows point to `sys_ui_interaction` sys_ids that have no row on the instance.) (`ch10-actions.md:2612`; section: 10.19 Open points) Was in UIBT-148.
  - `V-0401` The property is not on the instance, and the figure in section 11.2 shows the scope and update set text in the header. No written source confirms the exact property name. (`ch11-next-experience.md:914`; section: 11.9.7 Instance tools) Was in UIBT-148.
  - `V-0403` `glide.ui.next_experience.instance_tools_disabled`: [VID GfCCcR7gVoI 11:25] (`ch11-next-experience.md:1067`; section: 11.10.3 Properties named only in videos) Was in UIBT-148.
  - `V-0404` One turns on the dark theme on classic lists and forms. [VID enjB3abGMjs 49:25] One turns on guided tours under Next Experience. [VID K9jJ3SybEoA 29:00] One turns Next … (`ch11-next-experience.md:1071`; section: 11.10.3 Properties named only in videos) Was in UIBT-148.
  - `V-0406` `colorGenerationVersion`: [SHARE] (`ch11-next-experience.md:1520`; section: 11.13.4 `sys_ux_style` (UX Style)) Was in UIBT-148.
  - `V-0418` `sys_ux_theme_customization` rows, probably: [PDI] (`ch11-next-experience.md:2687`; section: 11.13.17 Theme Builder) Was in UIBT-148.
  - `V-0558` The test did not touch the Service Operations Workspace rows. Compare the two sys_ids to know which `chrome_footer` row is live there. (`ch14-scopes.md:1048`; section: 14.11 The side effect of opening an experience)
  - `V-0573` - ANSWERED [TEST]: of two page properties with one name, the row with the higher sys_id wins. Scope and `order` do not decide (test UIBT-103). Whether the `x_` … (`ch14-scopes.md:1384`; section: Case C)
  - `V-0612` So the table may be an allow list for embedded pages only. We did not test this. (Context: The label says "Embeddables". An embeddable is a UX page that another web site … (`ch16-lifecycle.md:232`; section: 16.2.6 `sys_ux_libuxf_endpoint`: the endpoint list of the fr) Was in UIBT-136.
  - `V-0630` `sys_app.license_model` = `none` was stored on the application row of a Share file. The payload has no such element. Test UIBT-F2 did not look into this field. One read: … (`ch16-lifecycle.md:1059`; section: 16.4.11 What a commit does and does not do (tests UIBT-104 a)
  - `V-0631` `sys_app.license_model` = `none` was not looked into. One read: the dictionary default `none` is on `sys_package.license_model`. The cause stays open. (`ch16-lifecycle.md:1074`; section: 16.4.11 What a commit does and does not do (tests UIBT-104 a)
  - `V-0633` ANSWERED [TEST] for `decision_type` (test UIBT-F2): the commit applies no default. The script action "Update ACL default decision_type" sets `allow` about 10 seconds … (`ch16-lifecycle.md:1128`; `ch18-transpiler.md:2990`; section: 16.4.12 Four Share update sets committed as a learning exerc; 18.12 Open questions)
  - `V-0659` So a Store update writes a `sys_update_version` row for a record that it skips. We did not check the unchanged files of that update. (`ch16-lifecycle.md:2107`; section: 16.9.6 Other upgrade notes)
  - `V-0660` The Store listing of UI Builder 30.1.12 counts 73 dependencies. [DOC] Our 63 packages are UI Builder itself and 62 of these dependencies. So 11 dependencies were not in … (`ch16-lifecycle.md:2115`; section: 16.9.7 A Store update of UI Builder by one REST call)
  - `V-0665` - We did not read the versions of these 11 apps on dev435256 before or after the update. (Context: …_builder`, `sn_ui_interaction`, `sn_ui_int_modals`,` … (`ch16-lifecycle.md:2450`; section: 16.9.10 What the official sources say)
  - `V-0669` Test UIBW-18: the three old list components are internal, so the toolbox does not offer them; a hand-made node still renders, and the editor shows no warning at page … (`ch16-lifecycle.md:2503`; section: 16.9.10 What the official sources say)
  - `V-0686` [TEST] Each has `state` = `history`, `source_table` = `sys_store_app` and `sys_created_by` = `system`. The customer version stayed `current`. We did not check if … (`ch16-lifecycle.md:2853`; section: 16.9.14 What a real upgrade test showed (app `sn_sow_itsm_ad)
  - `V-0710` The scan and the editor panel did not agree in this test. The scan left out the Performance warning of a data resource. It listed the alt text warning that the editor … (`ch16-lifecycle.md:3848`; section: 16.14.1 Tools inside UI Builder)
  - `V-0758` 41: The script action "Update ACL default decision_type" (event `loader.tables.processed`) sets `allow` about 10 seconds later with `GlideMultipleUpdate`. Open for … (`ch16-lifecycle.md:4861`; section: 16.21 Open questions)
  - `V-0777` F-SET-004 / Scan all issues: The checks are diagnostic rules. See F-SET-035 to F-SET-037 and section 5.1. The scan result was not the same as the editor panel: it left … (`ch17a-features-experience.md:405`; section: 5. Experience overview and experience settings)
  - `V-0782` [TEST] The name "Builder Assistant" is not on the screens of 30.1.12. The page is called "Find and fix issues", and its route is `experience-assistant`. Which rule rows … (`ch17a-features-experience.md:460`; section: 5.1 Diagnostic rules on the PDI)
  - `V-0840` F-EDT-177 / Viewport modal: That id may be the legacy viewport modal of row F-EDT-187 (`ch17b-features-editor.md:438`; section: 17b.12 Overlays: modals, modeless dialogs and popovers)
  - `V-0918` F-WSP-084 / List attributes: `sys_ux_list.list_attributes`. Its format is not yet observed (`ch17c-features-workspace.md:256`; section: 17c.4 Lists, list menu, categories and "My lists") Was in UIBT-149.
  - `V-0924` F-WSP-144 / Record tabs change by state: The record shows four to six tabs, by state. Records: not yet observed (`ch17c-features-workspace.md:328`; section: 17c.5 Record page) Was in UIBT-149.
  - `V-0930` F-WSP-160 / Work assignment set-up: Advanced Work Assignment records. Table names: not yet observed (`ch17c-features-workspace.md:353`; section: 17c.6 Search, notifications, inbox and chat) Was in UIBT-149.
  - `V-0935` F-WSP-291 / Instance tools bar: One source dictated the name `glide.ui.next_experience.instance_tools_disabled` with the value `false`. The name is not confirmed (`ch17c-features-workspace.md:577`; section: 17c.11 Unified Navigation) Was in UIBT-149.
  - `V-0954` [TEST] So always write `decision_type`, `active` and `admin_overrides` on an ACL row. `sys_app.license_model` = `none` also came with no element. Nobody has looked into … (`ch18-transpiler.md:434`; section: 18.6 Minimal record sets)
  - `V-0978` `sys_app.license_model` with no element in the payload: **Got a value**: `none` (Share imports of 2026-11-28). Not looked into. The dictionary default `none` is on … (`ch18-transpiler.md:2274`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0992` `sys_security_acl.decision_type` gets `allow` some seconds after a commit, from a script action and not from the commit (test UIBT-F2). [TEST] `sys_app.license_model` … (`ch18-transpiler.md:2297`; section: 18.8.1 Three write paths: what the platform does on each)
  - `V-0999` `sys_app.license_model`: got `none`. Cause not looked into. (`ch18-transpiler.md:2638`; section: 18.9.9 Deletes, data rows, preview errors and what a commit )
  - `V-1057` So an ACL meant as "Deny Unless" (`deny`) that arrives with an empty value becomes "Allow If". Do not rely on the script action. `sys_app.license_model` = `none` on the … (`ch18-transpiler.md:3810`; section: 18.14 Notes for the prompt)

### 34. UIBS-46: Tabs and page collections left

- **Class, effort, origin:** B, M, new
- **What to do:** In UI Builder: add a page collection to the contextual side panel of a record page; make data driven tabs; hide a tab; use "Replace with viewport tabs".
- **What to check:** Read `items[]`, `extensionPoints[]` and the route rows.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 11 items (13 tags):**

  - `V-0177` We do not know what writes the six extra keys. A generator should leave them out. (Context: ```) (`ch04-macroponent.md:3301`; section: 4.14.3 Tab viewports and items) Was in UIBS-05.
  - `V-0286` [PDI] Its `action_key` is `ACTIVE_RECORD_PAGE_TAB_FOCUSED`. [PDI] Chapter 4 (4.4.13) describes keyboard shortcut triggers and their tables. The `conditional` key matches … (`ch07-components.md:2883`; section: 7.13.2 The `items` key) Was in UIBS-05.
  - `V-0805` F-WSP-117 / Contextual side panel tab from a page collection: The host node gets an `items[]` entry of `type` `extension_point`, an `extensionPoints[]` entry and a … (`ch17a-features-experience.md:826,831`; `ch17c-features-workspace.md:301`; section: 11. Page collections; 17c.5 Record page) Was in UIBS-16.
  - `V-0833` F-EDT-155 / Sub page properties: An entry in `sys_ux_macroponent.props` of the sub page. Where the parent stores the bound value is not yet observed (`ch17b-features-editor.md:411`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0834` F-EDT-157 / Headless viewport: A node with `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`. No source shows how to add one … (`ch17b-features-editor.md:413`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0835` F-EDT-161 / Hide a tab: The link to **Hide tab** is an inference (`ch17b-features-editor.md:417`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0836` F-EDT-165 / Tab set properties: `selectedTab` is bound to the page property `selectedTab`. `propertyValues.items` is `{"container":[],"type":"LIST_CONTAINER"}`; the tabs … (`ch17b-features-editor.md:421`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0837` F-EDT-166 / Replace with viewport tabs: The change is one-way. The old tab content is lost. Each tab becomes a sub page. The JSON was not sampled (`ch17b-features-editor.md:422`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0839` F-EDT-170 / Add a contextual sidebar tab: Each tab has a Container child in the slot of the tab id. Its events are `now_uxf_tab_set.UXF_TAB_SET#TAB_SELECTED`, … (`ch17b-features-editor.md:426`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-05.
  - `V-0889` F-EDT-482 / Other controllers in the picker: The page is in the repository `ServiceNowDevProgram/UI-Builder-Conference-Notes-App`. Which controllers the picker offers … (`ch17b-features-editor.md:925`; section: 17b.19 Controllers on a page) Was in UIBS-16.
  - `V-1017` 63. What `items[]` entry does a page collection tab get from the builder, and how are data driven tabs made? Test B1-15 did not reach either. (`ch18-transpiler.md:2966`; section: 18.12 Open questions)

### 35. UIBS-47: Formulas, conditions and repeaters left

- **Class, effort, origin:** B, M, new
- **What to do:** In the formula editor use PICK, RANGE, SUM, TRANSLATE and an array condition. Add a condition with an Always branch. Turn on "Enable styles" on a repeater.
- **What to check:** Read the stored formula and the node keys.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 13 items (13 tags):**

  - `V-0145` We did not make a `CONDITIONAL` node in a test, and no exported app has one. (Context: A reader must walk `conditionals[].item` as well as `overrides.composition`.) (`ch04-macroponent.md:1258`; section: 4.4.10 CONDITIONAL nodes) Was in UIBS-10.
  - `V-0146` The feature is a test case for the feature catalogue: add the conditional feature in UI Builder and read the saved node. (`ch04-macroponent.md:1260`; section: 4.4.10 CONDITIONAL nodes) Was in UIBS-10.
  - `V-0147` So a page gives content, and the app shell shows it in its utility panel. That reading fits the names and the "Utility panel" root in the content tree. [PDI] (`ch04-macroponent.md:1347`; section: 4.4.12 hoistedContent) Was in UIBS-10.
  - `V-0216` We did not find `PICK`, `RANGE`, `SUM`, `TRANSLATE` or the array operators in stored pages. We could not confirm their stored names. (`ch05-data.md:2666`; section: 5.10.3 How the page stores a formula) Was in UIBS-08.
  - `V-0226` `now_default` is the id for the default case, with no breakpoint. The row has `type=transform`, `target=macroponent` and `script_api_version=2.0.0`. [GH] Chapter 7 … (`ch06-scripts-events.md:376`; section: 6.3.4 The transform script) Was in UIBS-08.
  - `V-0280` No entry in that read has a literal condition. So the samples do not show how the page stores an **Always** condition. (`ch07-components.md:2340`; section: 7.9 The conditional renderer) Was in UIBS-10.
  - `V-0282` `overrides.layout` is `null` on the two repeater nodes read from our instance and on one repository sample. [PDI] [GH] It holds a flex layout on the Share sample above. … (`ch07-components.md:2534`; section: 7.11.2 The repeater node) Was in UIBS-10.
  - `V-0728` A breakpoint override mark vanished when the same value was set on desktop. It is not known whether that is intended. (`ch16-lifecycle.md:4525`; section: 16.17.1 Form factors and breakpoints) Was in UIBS-08.
  - `V-0824` F-EDT-094 / Conditional renderer: Older pages have `{"id":null,"type":"CONDITIONAL"}`. `conditionals[]` holds `{"condition":<typed value>,"item":<node>}`. `overrides` is … (`ch17b-features-editor.md:274`; section: 17b.7 Component visibility) Was in UIBS-10.
  - `V-0825` F-EDT-115 / Formula: PICK, RANGE, SUM, TRANSLATE: Not yet observed in stored JSON (`ch17b-features-editor.md:329`; section: 17b.8.2 The rows) Was in UIBS-08.
  - `V-0826` F-EDT-116 / Formula: array conditions: Not yet observed in stored JSON (`ch17b-features-editor.md:330`; section: 17b.8.2 The rows) Was in UIBS-08.
  - `V-0832` F-EDT-147 / Enable styles on a repeater: `overrides.layout` of the repeater holds a layout, such as `type` `flex` with `gap`. Without it the sample has `"layout":null`. … (`ch17b-features-editor.md:398`; section: 17b.10 Repeaters) Was in UIBS-10.
  - `V-0890` F-EDT-402 / Translation in a formula: Not yet observed in stored JSON (`ch17b-features-editor.md:933`; section: 17b.20 Translations) Was in UIBS-08.

### 36. UIBT-220: Handlers by hand: script mode, shell event names, the sweep pages at run time

- **Class, effort, origin:** A, M, new
- **What to write:** Write "Add event tracking" in script mode. Emit the shell events `CONTENT_UPDATED`, `SCREEN_STATUS_CHANGED` and `MODAL_SELECTED` from a page, also on a Portal App Shell. Open the 12 pages of sweep S1 and the pages of S2 and S3 at run time.
- **What to check:** Which events reach the shell. Which sweep pages render with no console error.
- **What it needs:** Nothing new.
- **Settles 3 items (3 tags):**

  - `V-0239` The page dispatched the event with `event`, `value` and `__uxfCompositionElId` (the screen sys_id). Nothing visible happened, and no network request left the browser in … (`ch06-scripts-events.md:2343`; section: 6.11.10 Add event tracking and Measure interaction time)
  - `V-0242` Not tested: other plain shell names such as `CONTENT_UPDATED`, `SCREEN_STATUS_CHANGED` and `MODAL_SELECTED`, and the Portal App Shell. (`ch06-scripts-events.md:2677`; section: 6.12.6 A page that reaches the shell with no variant mapping)
  - `V-1019` 65. Do the pages of the sweeps run? No sweep ran check R. The rules of the sweeps say what the builder writes. (`ch18-transpiler.md:2968`; section: 18.12 Open questions)

### 37. UIBS-48: Styles and layout panels: the seven steps that did not run

- **Class, effort, origin:** B, M, new
- **What to do:** Run steps 2 to 8 of UIBS-13.
- **What to check:** Read `styles`, `layout` and `style_config` after each step.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 8 items (8 tags):**

  - `V-0277` [TEST] **Flex item** and **Sizing** write to the node `styles.default`: Grow and Width 200 gave `{"default":{"flex":"1 0 auto","width":"200px"}}`. They did not write to … (`ch07-components.md:2161`; section: 7.7.3 Where the page stores styles)
  - `V-0278` `rules`: An array. Empty in every sample. (`ch07-components.md:2225`; section: 7.7.5 Style classes: `sys_ux_macroponent.style_config`) Was in UIBS-13.
  - `V-0279` The words `default` and `base` suggest other keys for breakpoints and states. No sample shows one. (Context: Its classes are `display-chat-shell` and `hide-chat-shell`. … (`ch07-components.md:2242`; section: 7.7.5 Style classes: `sys_ux_macroponent.style_config`) Was in UIBS-13.
  - `V-0816` F-EDT-059 / Distribute columns evenly: Equal `width` values. The stored result was not sampled (`ch17b-features-editor.md:227`; section: 17b.5 Layouts) Was in UIBS-13.
  - `V-0817` F-EDT-063 / Advanced layout options: CSS keys in the `styles` of the layout part. The exact key for wrap was not sampled (`ch17b-features-editor.md:231`; section: 17b.5 Layouts) Was in UIBS-13.
  - `V-0819` F-EDT-069 / Update layout wizard: The page moves from the old slot layout to flex or grid. The speaker guesses at the rule (`ch17b-features-editor.md:237`; section: 17b.5 Layouts) Was in UIBS-13.
  - `V-0820` F-EDT-070 / CSS grid areas: A template grid stores `grid-template-areas` and items with `"styles":{"grid-area":"column1"}`. The link to this option is not confirmed (`ch17b-features-editor.md:238`; section: 17b.5 Layouts) Was in UIBS-13.
  - `V-0822` F-EDT-082 / Style class: `sys_ux_macroponent.style_config` holds `{"classes":[{"name":"background-light-blue","default":{"base":{...}}}]}`. How a node names its class … (`ch17b-features-editor.md:255`; section: 17b.6 Styles) Was in UIBS-13.

### 38. UIBT-221: Small keys of the page JSON, part 2

- **Class, effort, origin:** A, S, new
- **What to write:** Write nodes and entries with `useByReference` = true, `stopPropagation`, `deferred`, `delegateToComponent` and a `sys_ux_app_route.order` on tab routes.
- **What to check:** Run time and UI Builder: any change against the default.
- **What it needs:** Nothing new.
- **Settles 10 items (10 tags):**

  - `V-0136` Either the value is unset there or the app shell supplies it. (Context: They are `appId`, `headerConfigId`, `highlightedValueConfigId` and `routeParentTables`. [GH]) (`ch04-macroponent.md:437`; section: 4.3.2 CONTEXT_BINDING categories) Was in UIBT-122.
  - `V-0154` `stopPropagation`: 165 mappings in 55 instance rows: `null` on 155, a boolean on 10 [PDI] [TEST] (`ch04-macroponent.md:1511`; section: 4.5.1 The mapping object) Was in UIBT-134.
  - `V-0160` `deferred`: 7 entries in 7 instance rows. One more entry spells it `defer` [PDI] [TEST] (`ch04-macroponent.md:1797`; section: 4.6.1 Entry keys) Was in UIBT-134.
  - `V-0169` `useByReference`: `false` in every example. [GH] [SHARE] [PDI] The builder writes `false` (test B1-10). [TEST] What `true` does is not known. (`ch04-macroponent.md:2743`; section: 4.12.3 bundles)
  - `V-0173` `delegateToComponent`: [TEST] (`ch04-macroponent.md:2986`; section: 4.12.8 state_persistence_config)
  - `V-0174` `stateMapping`: (`ch04-macroponent.md:2987`; section: 4.12.8 state_persistence_config)
  - `V-0225` - `delegateToComponent` made no difference on a page. `stateMapping` was always equal to `name`. (Context: - A plain URL parameter of the same name does not set the … (`ch06-scripts-events.md:236`; section: 6.2.8 State persistence)
  - `V-0869` F-EDT-313 / State persistence: Test UIBT-134 wrote it by hand: an entry with `name` and `persistTo` = `URL` keeps the client state parameter in the URL parameter … (`ch17b-features-editor.md:773`; section: 17b.15 Client state parameters)
  - `V-0968` `sys_ux_app_route.order`: It breaks no tie between two routes of one `route_type` on one app configuration. The help text names tab lists as its use; that use is not … (`ch18-transpiler.md:2044`; section: 18.7.9 The direction of `order`)
  - `V-1022` 68. What do `stopPropagation` on an event mapping and `deferred` on a data entry do? Test UIBT-134 found no effect. (`ch18-transpiler.md:2974`; section: 18.12 Open questions)

### 39. UIBS-49: Open dialogs

- **Class, effort, origin:** B, S, new
- **What to do:** Open a modeless dialog on a record page and measure the tabs. Set non-default values for resizable, padding and the close button.
- **What to check:** Sizes at run time and the stored keys.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 6 items (6 tags):**

  - `V-0176` Viewport modal (definition "Viewport Modal"): A payload with `viewportRoute` and its fields. (`ch04-macroponent.md:3261`; section: 4.14.2 Viewport node kinds) Was in UIBS-04.
  - `V-0288` With the dialog closed, the page showed no extra space, and a switch of the related-list tabs changed nothing. The dialog was not opened, and the reported fault may need … (`ch07-components.md:3181`; section: 7.14.7 Modeless dialogs)
  - `V-0290` The page did not scroll. The tabs "Task SLAs", "Child Incidents" and "Details" gave the same sizes each time. So a closed dialog takes no space on 30.1.12. Limit: the … (`ch07-components.md:3261`; section: 7.14.8 What the builder writes for each overlay (test B1-08))
  - `V-0841` F-EDT-180 / Resizable modal: `propertyValues.enableResizable`. The keys for the sizes were not sampled (`ch17b-features-editor.md:441`; section: 17b.12 Overlays: modals, modeless dialogs and popovers) Was in UIBS-04.
  - `V-0842` F-EDT-181 / Prevent default button action: A Confirm modal node has the keys `propertyValues.preventDefaultPrimaryAction` and … (`ch17b-features-editor.md:442`; section: 17b.12 Overlays: modals, modeless dialogs and popovers) Was in UIBS-04.
  - `V-0843` F-EDT-182 / Hide padding, hide close button: Likely `bare` and `disableDismiss` (`ch17b-features-editor.md:443`; section: 17b.12 Overlays: modals, modeless dialogs and popovers) Was in UIBS-04.

### 40. UIBS-50: Templates and the create page wizard left

- **Class, effort, origin:** B, M, new
- **What to do:** Create pages from Analytics center, KPI Details and Dashboard library. Try the other Type values. Try a wrong parameter name in the wizard.
- **What to check:** Count the rows by table for each template.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 8 items (15 tags):**

  - `V-0140` So UI Builder seems to copy the rule values into the node when the page is responsive. No source states that. (`ch04-macroponent.md:719`; section: 4.3.5 CLIENT_RESPONSIVE_QUERY) Was in UIBS-03.
  - `V-0171` 12: Two pages seen, both with "Build responsive". No page with the other answer. (`ch04-macroponent.md:2859,4164`; `ch07-components.md:2031`; `ch16-lifecycle.md:760,4832`; `ch17a-features-experience.md:279`; `ch18-transpiler.md:669,692`; section: 4.12.4 form_factors; 4.18 Open questions …) Was in UIBS-03.
  - `V-0275` That page defines `custom_ff_1` as 640 pixels and `custom_ff_2` as 320 pixels. [GH] These are the widths and the values of the two Tabs rules. [PDI] So on a responsive … (`ch07-components.md:2081`; section: The `property_values` JSON) Was in UIBS-03.
  - `V-0294` The row ties a message to one screen record. The two hook types suggest when UI Builder shows it: as a banner or as a pop-up when an author duplicates that variant. We … (`ch08-templates-controllers.md:359`; section: 8.2.9 A template is not a duplicate variant) Was in UIBS-17.
  - `V-0784` F-PAGE-020 / Platform Analytics pages: Analytics center, KPI Details and Dashboard library exist as templates and were not created (`ch17a-features-experience.md:558`; section: 6. Pages)
  - `V-0791` F-PAR-007 / Parameter name rule: Tests UIBS-14 and UIBS-15, in page settings: `my param` and `my_param` are both refused at Save, not while typing. The Save bar shows … (`ch17a-features-experience.md:662`; section: 7. URL parameters)
  - `V-0915` F-WSP-060 / Platform Analytics pages in a workspace: The pages move to each other by route name. Test UIBS-17 made one of the pages, from the template Dashboards: … (`ch17c-features-workspace.md:222`; section: 17c.3 Landing page and dashboards)
  - `V-1004` Test: B1-11. **PARTLY ANSWERED [TEST]** (section 18.2.1): The platform treats a layout with no `version` as the old layout form. The page is blank at runtime, and the … (`ch18-transpiler.md:2887`; section: 18.12 Open questions) Was in UIBS-03.

### 41. UIBT-222: EVAM cards with an action, by update set and for a second user

- **Class, effort, origin:** A, S, new
- **What to write:** Write an EVAM view with a card action. Import the seven rows as an update set. Open the page as a test user.
- **What to check:** The button label, the click and the rows.
- **What it needs:** Logins of the test users in the built-in browser (their passwords are in the project, not in this file). No impersonation.
- **Settles 2 items (4 tags):**

  - `V-0218` - Only the user `admin` opened the page. An update set import and a second user were not run. (Context: - With `sort_by` = `number` the cards came in number order, … (`ch05-data.md:2925,3241`; `ch18-transpiler.md:2951`; section: 5.13.3 `sys_ux_composite_datasource` (EVAM Datasource); 5.13.11 Test UIBT-65: a card list from new rows …) Was in UIBT-139.
  - `V-0220` - `staticValues.buttonLabel` = `{translatable:true, key:"UIBM T139 Open"}` is stored. No element and no attribute shows the text on a card with no action. So … (`ch05-data.md:3059`; section: 5.13.6 `sys_ux_composite_data_template` (View Template))

### 42. UIBT-223: Navigation to list pages by path

- **Class, effort, origin:** A, S, new
- **What to write:** Copy the simple list template under another path. Click a dashboard widget that drills down.
- **What to check:** Does the click find the page only under `simple-list`.
- **What it needs:** Nothing new.
- **Settles 2 items (3 tags):**

  - `V-0237` Without it, the target opens in a new workspace tab. The notes do not give the key name. [VID D_1qP3bbP34 52:24] Test UIBT-121 did not find such a key. `redirect`, … (`ch06-scripts-events.md:2131`; section: 6.11.2 Open page or URL (Link to destination)) Was in UIBT-121.
  - `V-0296` The Simple List dialog proposes the path `simple-list-page-template` and takes any path. The template gives no URL parameters. If a dashboard click finds the page only … (`ch08-templates-controllers.md:466`; `ch17a-features-experience.md:557`; section: 8.2.12 What "Use template" writes in UI Builder 30.1.12 (tes; 6. Pages)

### 43. UIBS-51: Runtime user actions left

- **Class, effort, origin:** B, M, new
- **What to do:** At run time: tab hover, the dashboard preference, activity stream tags, the search scope, a card move on the Share Kanban page, a stock action with an empty implementation.
- **What to check:** Stored preferences and rows after each action.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. A card move changes `incident.state`, so use a test incident.
- **Settles 14 items (14 tags):**

  - `V-0348` [PDI] No declarative client script on the instance calls `g_form.setValue` or `g_form.save` (0 of 438). All such calls are in `sys_ui_action.client_script_v2`. [PDI] One … (`ch10-actions.md:457`; section: 10.5.3 Client Script)
  - `V-0364` The UI action "Close" (`4d5a4a29873013002ae97e2526cb0b18`) uses three arguments, with no options object. [PDI] The scripts treat the callback value as true or false. … (`ch10-actions.md:1499`; section: 10.10.2 Workspace client code)
  - `V-0371` The target passes on nine payload keys, among them `route`, `fields`, `params` and `passiveNavigation`. [PDI] So the chain from the action to the shell navigation event … (`ch10-actions.md:2180`; section: 10.12.6 A list action that fires a page event)
  - `V-0405` Date format, time format and time zone are not on the Display page of this release. They are under Language & Region. Not mapped: Accessibility, Notifications, … (`ch11-next-experience.md:1159`; section: 11.11 User preferences)
  - `V-0432` 13: PARTLY ANSWERED [PDI] (UIBT-148, section 11.15): the logo picture comes from `core_company.banner_image_light`, with the fallback `glide.product.image.light`. The … (`ch11-next-experience.md:3253`; section: 11.21 Open questions)
  - `V-0634` Not tested, so not known: a card move on the Kanban page; a Save in UI Builder on the Kanban page; the theme linked to the shell; any second release. (`ch16-lifecycle.md:1136`; section: 16.4.12 Four Share update sets committed as a learning exerc)
  - `V-0694` - Not tested: whether the old mapping still fires at run time, and what a Save does to it. A card move writes to `incident`, so no card was moved. (`ch16-lifecycle.md:3135`; section: 16.9.16 What an old page looks like after years of component)
  - `V-0905` F-WSP-032 / Tab hover details: The tab shows details. One source says the tab label is configurable. Records: not yet observed (`ch17c-features-workspace.md:184`; section: 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBS-22.
  - `V-0913` F-WSP-052 / Dashboard as landing variant: A new `sys_ux_screen` in the Home screen collection. One source says a preference stores the user's dashboard choice. The … (`ch17c-features-workspace.md:214`; section: 17c.3 Landing page and dashboards) Was in UIBS-22.
  - `V-0919` F-WSP-096 / Pin columns, visualization and gallery view: User actions. Stored records: not yet observed (`ch17c-features-workspace.md:268`; section: 17c.4 Lists, list menu, categories and "My lists") Was in UIBS-22.
  - `V-0923` F-WSP-133 / Activity stream filters and email tab: User actions. The role `workspace.activity_stream_restrict_create_filter_set` exists. Stored records: not yet observed (`ch17c-features-workspace.md:317`; section: 17c.5 Record page) Was in UIBS-22.
  - `V-0927` F-WSP-150 / Search scope choice: The record opens in the workspace or in the classic frame. Records: not yet observed (`ch17c-features-workspace.md:343`; section: 17c.6 Search, notifications, inbox and chat) Was in UIBS-22.
  - `V-0933` F-WSP-191 / Empty implementation type: All are List or Related List actions. On a form, an empty type shows no button (test UIBT-127). A Table API POST cannot store the … (`ch17c-features-workspace.md:410`; section: One row for each implementation type)
  - `V-1033` 82. Does an old event mapping to a "[Deprecated]" event row still fire at run time? What does a UI Builder Save do to a mapping that the Events tab hides? (Chapter 16, … (`ch18-transpiler.md:2991`; section: 18.12 Open questions)

### 44. UIBS-52: Editor and builder home behaviour left

- **Class, effort, origin:** B, S, new
- **What to do:** Check the home at other window widths, the Usage tab of a bound data resource, the other Developer menu entries, a hidden component on the stage.
- **What to check:** What the editor shows.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28. A window that may be resized.
- **Settles 21 items (21 tags):**

  - `V-0254` The server code `sn_uibtk_api.SearchFacetItemMappings` reads the join table only. [PDI] Over all 473 rows, `group` is filled on 20 rows and `group_category` on 21, all … (`ch07-components.md:653`; section: 7.2.11 Toolbox groups and categories)
  - `V-0765` F-HOME-008 / Which experiences the list shows: Whether the rule still holds today: not yet observed (`ch17a-features-experience.md:315`; section: 3. Builder home) Was in UIBS-23.
  - `V-0766` F-HOME-013 / More menu: [PDI] In another capture it held "Presets" and "UI interactions". [PDI] Test UIBS-23: at a window width of 1512 px the tabs were Home, Recents, … (`ch17a-features-experience.md:320`; section: 3. Builder home)
  - `V-0767` F-HOME-014 / Global search: No record changes. The table `sys_uib_search_facet` has one row, "Categories", with 14 items in `sys_uib_search_facet_item`. If the home … (`ch17a-features-experience.md:321`; section: 3. Builder home) Was in UIBS-23.
  - `V-0768` F-HOME-022 / Update notice: No record changes seen. What **Update** opens: not yet observed (`ch17a-features-experience.md:329`; section: 3. Builder home) Was in UIBS-23.
  - `V-0769` F-HOME-026 / Create an application from the home: A scoped application that stays selected in the picker. Records: not yet observed (`ch17a-features-experience.md:333`; section: 3. Builder home) Was in UIBS-23.
  - `V-0771` F-HOME-029 / Open UI Builder from a running page: No record change by the link itself. The builder has a route `redirect` with the optional parameters `baseId`, … (`ch17a-features-experience.md:336`; section: 3. Builder home) Was in UIBS-23.
  - `V-0811` F-EDT-016 / Show hidden components on the stage: No source names a separate "show hidden" switch. Test UIBS-23 saw no such switch in the editor menu or in Stage controls … (`ch17b-features-editor.md:111`; section: 17b.2 The editor frame and the stage tools)
  - `V-0812` F-EDT-029 / Developer menu: **Open variant collection record** opened `sys_ux_screen_type.do?sys_id=<screen type>` in a new browser tab. The other two were not clicked (`ch17b-features-editor.md:124`; section: 17b.2 The editor frame and the stage tools)
  - `V-0813` F-EDT-031 / Edit page from the runtime: No record changes. The editor opens that page or page collection. A second video says that a Chrome browser extension adds this … (`ch17b-features-editor.md:126`; section: 17b.2 The editor frame and the stage tools) Was in UIBS-23.
  - `V-0818` F-EDT-066 / Free layout and 12-column layout: Not yet observed (`ch17b-features-editor.md:234`; section: 17b.5 Layouts) Was in UIBS-23.
  - `V-0821` F-EDT-071 / Body scroll: Not yet observed (`ch17b-features-editor.md:239`; section: 17b.5 Layouts) Was in UIBS-23.
  - `V-0838` F-EDT-167 / Data driven tabs: Not yet observed (`ch17b-features-editor.md:423`; section: 17b.11 Viewports, sub pages and tabs) Was in UIBS-23.
  - `V-0858` F-EDT-269 / Usage tab of a data resource: No record changes. Test UIBS-23: for a resource with no binding the tab says "This resource has no usage yet". With bindings it … (`ch17b-features-editor.md:691`; section: 17b.14.1 Add and configure)
  - `V-0862` F-EDT-294 / Now Assist skill: Not yet observed (`ch17b-features-editor.md:721`; section: 17b.14.2 Each data resource) Was in UIBS-23.
  - `V-0863` F-EDT-295 / Data visualization data resource: Not yet observed (`ch17b-features-editor.md:722`; section: 17b.14.2 Each data resource) Was in UIBS-23.
  - `V-0880` F-EDT-364 / Apply PAR filters: Not yet observed (`ch17b-features-editor.md:860`; section: 17b.17.2 The standard handlers) Was in UIBS-23.
  - `V-0883` F-EDT-368 / Viewport route initialization: At runtime it fires once at page load, after `MACROPONENT_READY`. `MACROPONENT_VIEWPORT_LOAD_COMPLETED` fires after each … (`ch17b-features-editor.md:887`; section: 17b.18 Page events, handled events, dispatched events and pa)
  - `V-0884` F-EDT-370 / Page handler on a page-level event: A key in `internal_event_mappings`. The key is the scoped API name, for example … (`ch17b-features-editor.md:889`; section: 17b.18 Page events, handled events, dispatched events and pa)
  - `V-0886` F-EDT-382 / Input parameters of an embedded page: Not yet observed (`ch17b-features-editor.md:902`; section: 17b.18 Page events, handled events, dispatched events and pa) Was in UIBS-23.
  - `V-0894` F-EDT-416 / Page collection test values: Not yet observed (`ch17b-features-editor.md:952`; section: 17b.21 Keyboard, code views and other tools) Was in UIBS-23.

### 45. UIBS-53: Dashboards left

- **Class, effort, origin:** B, M, new
- **What to do:** Convert a dashboard to a page. Run the dashboard migration. Save a dashboard as a user and read the share rows.
- **What to check:** Rows written by each step.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 4 items (8 tags):**

  - `V-0076` F-WSP-425 / Share list of a user-made dashboard route: Its `route_type` is a generated ID, not a readable name. One permission row has `type=write` and one user. A … (`ch02-architecture.md:606`; `ch03-experience-tables.md:922`; `ch09-workspaces.md:2485`; `ch17a-features-experience.md:794`; `ch17c-features-workspace.md:227`; section: 2.10.2 Top-level routes and nested routes; Rows in an exported app …) Was in UIBS-21.
  - `V-0598` This reading comes from the names only. (Context: So the rows look like the share list of a dashboard that a user made. The owner has `write`. [GH]) (`ch15-security.md:1533`; section: 15.8.1 Two small permission tables) Was in UIBS-21.
  - `V-0914` F-WSP-057 / Convert a dashboard to a page: The dashboard becomes a UI Builder page. Records: not yet observed (`ch17c-features-workspace.md:219`; section: 17c.3 Landing page and dashboards) Was in UIBS-28.
  - `V-0916` F-WSP-063 / Dashboard migration: Classic dashboards move to Platform Analytics. Some content runs in compatibility mode. Records: not yet observed (`ch17c-features-workspace.md:225`; section: 17c.3 Landing page and dashboards) Was in UIBS-28.

### 46. UIBS-54: Platform forms

- **Class, effort, origin:** B, S, new
- **What to do:** Press "Upgrade Group" on a layout group. Add modules in the All menu editor. Add a menu item from the related list of a `sys_polaris_menu_config` row. Open the action forms that were only read.
- **What to check:** Rows written by each step.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 7 items (7 tags):**

  - `V-0354` [PDI] So the form rule is shown for `action_component`. It is not shown for `action_component_tag`: the policy action on the tag has `mandatory=ignore` and only shows or … (`ch10-actions.md:872`; section: 10.7 `sys_declarative_action_definition`)
  - `V-0374` Every active list module carries the model in its filter, for example `sysparm_fixed_query=model%3D...`. The one module without a filter, "Action Assignments", is … (`ch10-actions.md:2443`; section: 10.14 Menu paths)
  - `V-0383` - What the button "Upgrade Group" on a `sys_ux_form_action_layout_group` does (10.9.8). Not run. (Context: - How the relay field `da_relay_models` names its event … (`ch10-actions.md:2607`; section: 10.19 Open points)
  - `V-0397` A Table API call has no parent record. [TEST] With no item the menu did not show in the header. The classic form from the related list of the menu was not tried. (`ch11-next-experience.md:753`; section: 11.9.2 `sys_polaris_menu_config` (Unified Navigation Menu))
  - `V-0399` [PDI] The scope `sn_ne_menu_editor` owns 250 `sys_metadata` rows and no table. No module made by the editor exists on the instance. So the record data of such a module … (`ch11-next-experience.md:824`; section: 11.9.4 The All menu: `sys_app_application` and `sys_app_modu)
  - `V-0926` F-WSP-429 / Legacy Configure page menu: The application "Agent Workspace" has the modules "Form Headers" and "Ribbon Settings". That the menu items open these tables … (`ch17c-features-workspace.md:331`; section: 17c.5 Record page)
  - `V-0934` F-WSP-286 / Edit the All menu in place: One source calls this "Build Anywhere". Test UIBS-22: the plus opens a separate experience at `/now/all-menu-editor/create`. … (`ch17c-features-workspace.md:572`; section: 17c.11 Unified Navigation)

### 47. UIBT-224: A second language

- **Class, effort, origin:** A, M, new
- **What to write:** Activate one language plugin. Translate one page string. Open the page in that language.
- **What to check:** `sys_ui_message` rows and what the page shows.
- **What it needs:** A go-ahead to activate a language plugin on dev435256.
- **Settles 2 items (2 tags):**

  - `V-0135` - The test ran in English only. (Context: - UI Builder shows the stored text with `${x}` in the Label field. [TEST]) (`ch04-macroponent.md:386`; section: 4.3.1 Every type token seen)
  - `V-0891` F-EDT-404 / Where the translated strings live: Its entry keys `message`, `code` and `comment` match the columns `key`/`message`, `code` and `commented_message` of … (`ch17b-features-editor.md:935`; section: 17b.20 Translations)

### 48. UIBS-55: ATF steps left

- **Class, effort, origin:** B, M, new
- **What to do:** Find why the "Test Page" step cannot be saved. Run "Open Workspace Page".
- **What to check:** The stored step variables and the test result.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 3 items (3 tags):**

  - `V-0706` So a "Test Page" step picks one component and one `sys_ux_atf_action` function. This link is an inference from the names. (`ch16-lifecycle.md:3600`; section: 16.13.3 `sys_ux_atf_action`: what a component lets a test do) Was in UIBS-27.
  - `V-0707` - So by the variable definitions a "Test Page" step stores strings in `sys_variable_value`, not a reference field. On the direct form both choice lists held only "-- … (`ch16-lifecycle.md:3607`; section: 16.13.3 `sys_ux_atf_action`: what a component lets a test do)
  - `V-0738` 13: PARTLY [TEST] (test UIBS-27, 16.13.3): by its variable definitions the step stores strings in `sys_variable_value` (`component`, `function_to_call`, … (`ch16-lifecycle.md:4833`; section: 16.21 Open questions)

### 49. UIBS-56: Other builders left

- **Class, effort, origin:** B, L, new
- **What to do:** Open App Engine Studio, Workspace Builder, a guided tour and the SOW Admin Center on test records.
- **What to check:** Rows written by each builder.
- **What it needs:** A sign-in of the owner to dev435256 in Chrome. The shared admin session was logged out at 18:12 Denver time on 2026-11-28.
- **Settles 10 items (10 tags):**

  - `V-0257` The field `sys_ux_macroponent.output_prop_mapping` "maps internal binding values to external API". [PDI] The toolbox list has a part of UI Builder named "Builder … (`ch07-components.md:787`; section: 7.2.13 Components built in UI Builder) Was in UIBS-25.
  - `V-0775` F-EXP-027 / Workspace from App Engine Studio: A landing page, a list page and record pages. Records: see catalogue C. Not yet observed (`ch17a-features-experience.md:387`; section: 4.1 App shell choices) Was in UIBS-25.
  - `V-0776` F-EXP-028 / Portal from App Engine Studio: About ten wired pages, as one video says. Records: not yet observed (`ch17a-features-experience.md:388`; section: 4.1 App shell choices) Was in UIBS-25.
  - `V-0870` F-EDT-325 / Script for a preset: The choices of `sys_ux_client_script.target` are `macroponent`, `preset` and `controller_preset`. The choices of … (`ch17b-features-editor.md:790`; section: 17b.16 Client scripts and client script includes) Was in UIBS-25.
  - `V-0888` F-EDT-399 / Custom controller: The macroponent has `category` `controller` or `ui_controller`. A controller made with Create > Controller in UI Builder 30.1.12 has … (`ch17b-features-editor.md:924`; section: 17b.19 Controllers on a page) Was in UIBS-25.
  - `V-0900` F-WSP-006 / Workspace from App Engine Studio or Workspace Builder: The documents name the default pages: Home, List, Record, Search and Analytics Overview. The wizard … (`ch17c-features-workspace.md:109`; section: 17c.1 Workspace creation paths) Was in UIBS-25.
  - `V-0901` F-WSP-007 / Lists made by the wizard: The wizard makes several lists, such as Open with `active=true`. A table that does not extend `task` gets only "All". Records: not … (`ch17c-features-workspace.md:110`; section: 17c.1 Workspace creation paths) Was in UIBS-25.
  - `V-0902` F-WSP-008 / Edit a workspace in Workspace Builder: You edit the home page, the list pages and the record page contextual side panel in a preview canvas. Settings hold … (`ch17c-features-workspace.md:111`; section: 17c.1 Workspace creation paths) Was in UIBS-25.
  - `V-0909` F-WSP-045 / Guided tour on a workspace page: The tour binds to component IDs. It is not supported on the Portal app shell, on custom app shells or in workspace modals. … (`ch17c-features-workspace.md:197`; section: 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBS-25.
  - `V-0917` F-WSP-064 / Service Operations Workspace Admin Center: One reviewer found that it mostly links to platform records. Records: not yet observed (`ch17c-features-workspace.md:226`; section: 17c.3 Landing page and dashboards) Was in UIBS-25.

### 50. UIBT-225: Small leftovers of the scope tests

- **Class, effort, origin:** A, S, new
- **What to write:** Create a custom `x_` table and write to it from another scope. Repeat the name clash cases of UIBT-116 that stayed open.
- **What to check:** Refusals and stored rows.
- **What it needs:** Nothing new.
- **Settles 1 items (1 tags):**

  - `V-0562` ANSWERED in part [TEST]: a Global broker read `sys_ux_list`, a table of the scope `sn_rec_list_menu_c`, with no check and no `sys_scope_privilege` row (test UIBT-120). … (`ch14-scopes.md:1356`; section: Case A)

### 51. UIBT-158: Playbook component and card tables

- **Class, effort, origin:** A, L, first backlog, not run
- **What to write:** Write a record page with the Playbook component by `sys_declarative_action_assignment` (`form_position` = `related_item`), in Table API and in Fluent. Write one custom activity card: a macroponent, a screen and a `sys_playbook_experience_activity_ui` row.
- **What to check:** Whether the playbook and the card show on a record with a running playbook.
- **What it needs:** A record with a running playbook. No test record on dev435256 has one yet. Nobody started the case.
- **Settles 3 items (10 tags):**

  - `V-0324` [PDI] The rows change a panel of the playbook designer. They do not change the workspace card. (Context: The default of `default_activity_ui` is … (`ch09-workspaces.md:1872`; `ch10-actions.md:1760,1764,2566,2613,2615`; `ch13-fluent-sdk.md:3215`; `ch17c-features-workspace.md:332`; section: 9.6.15 Playbook tables behind the Playbook component; 10.11.5 Playbook tables behind the Playbook component …) Was in UIBT-158.
  - `V-0366` How the platform uses the two directions at run time was not tested. (Context: [PDI]) (`ch10-actions.md:1758`; section: 10.11.5 Playbook tables behind the Playbook component) Was in UIBT-158.
  - `V-0378` On the instance, a Form action with `form_position=related_item` does this (10.5.4). A writer makes that action with `Record()` on `sys_declarative_action_assignment`. … (`ch10-actions.md:2566`; section: 10.17 Fluent SDK support) Was in UIBT-158.

### 52. UIBT-147: A customer auto reflow rule

- **Class, effort, origin:** A, M, first backlog, not run
- **What to write:** Write one `sys_ux_auto_reflow_rule` row for the custom component `uibm-hello` with `max_width` 640 and a `css` value that holds `null` for one style.
- **What to check:** The style of the component at 641 px and at 640 px.
- **What it needs:** Nothing new for the row. The check needs a browser window that may be resized, and the test component `uibm-hello` on a page.
- **Settles 4 items (4 tags):**

  - `V-0272` The label of `max_width` is "Maximum Width". A custom breakpoint in `form_factors` uses the same key name, `max-width`, and applies at that width and below. [DOC] So a … (`ch07-components.md:1959`; section: `sys_ux_auto_reflow_rule` (UX Auto Reflow Rule)) Was in UIBT-147.
  - `V-0274` So the default rule turns a container into a flex column. It removes the minimum width and the fixed height of the container and of each child. A value of `null` appears … (`ch07-components.md:2029`; section: The `css` JSON) Was in UIBT-147.
  - `V-0276` - A custom component can ship its own rule. The rule needs `reflow_engine` = `3509a3597711211007e85e4aef5a993c`, `component` = the wrapper macroponent, `max_width`, and … (`ch07-components.md:2092`; section: What this means for a transpiler) Was in UIBT-147.
  - `V-0912` F-WSP-424 / Auto reflow engine and rules: Example: "Default rule for Toolbar" with `max_width=640`. A rule changes one component below a width. How F-WSP-046 switches … (`ch17c-features-workspace.md:205`; section: 17c.2 Workspace shell: side navigation, tabs, header) Was in UIBT-147.

### 53. UIBT-151 (one item): What `glide.login.home` does

- **Class, effort, origin:** A, S, first backlog, not run
- **What to write:** Set `glide.login.home` to a test page for some minutes. Log in as a test user. Set the old value back.
- **What to check:** Where the user lands after the login.
- **What it needs:** A go-ahead: the property changes the landing page of every user for the time of the test.
- **Settles 1 items (1 tags):**

  - `V-1038` `icon` and `uri` were not enough. How does a customer menu get its first item, when the Table API insert of `sys_polaris_configurable_menu_item` fails with 403? What … (`ch18-transpiler.md:2998`; section: 18.12 Open questions)

## Class C: testable only with something we do not have

Each group names what is missing.

### An instance with another company code, or one where an `x_snc_` or `x_sn_` scope can be made (a ServiceNow internal instance), or the instance that made the exported app.

10 items, 22 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0070` | - Why one route ACL has the number `447499`, which is not in its scope string. (Context: - Which route ACL prefix an `x_snc_` scope gets on a current release. The … | `ch02-architecture.md:128`; `ch14-scopes.md:508,1380` | 2.3.2 The `/now/` and `/x/<vendor>/` prefixes; 14.5.2 The route ACL rule … |
| `V-0080` | The user opens the record route for a new contact. This chapter infers the `/now/` prefix from the ACL name. | `ch02-architecture.md:1139` | 2.15.6 The trace |
| `V-0084` | Why do some ACL names carry a number that is not in the scope name?: The note writer reads it as the code of the creating instance. | `ch02-architecture.md:1413` | 2.20 Open questions |
| `V-0123` | - An `x_sn_` or `x_snc_` scope may get a `now.` route ACL name (section 14.5.2). [PDI] (Context: - Custom components need a second scope. `deploy --force` can delete … | `ch03-experience-tables.md:3271`; `ch09-workspaces.md:134`; `ch14-scopes.md:508,1268,1313,1379`; `ch15-security.md:370,1824`; `ch16-lifecycle.md:1174`; `ch17c-features-workspace.md:105` | Scope rules; 9.3.1 UI Builder: Create > Experience … |
| `V-0133` | The 5 `DELETE` rows have it too. [PDI] In the shared files the element goes by file: all payloads of one file have it, or none has it. [SHARE] So the source instance … | `ch04-macroponent.md:260` | 4.2.1 Column order in the update XML |
| `V-0189` | - ANSWERED [PDI]: a field of type `translated_text` or `translated_html` on the table or an ancestor decides the trailing `sys_translated_text` element (read-only case … | `ch04-macroponent.md:4170` | 4.18 Open questions |
| `V-0544` | The Share notes list `/now/dev-base` and `/now/agent-scratchpad` for two `x_` applications. [SHARE] Our test contradicts that form for `x_` scopes. Nobody loaded those … | `ch14-scopes.md:409`; `ch17a-features-experience.md:376` | 14.5.1 The URL rule; 4.1 App shell choices |
| `V-0623` | There the element goes by file. In the 12 shared files with macroponent payloads, every payload of one file has it or every payload lacks it. [SHARE] So the source … | `ch16-lifecycle.md:685` | 16.4.5 The payload |
| `V-0734` | 3: PARTLY ANSWERED [PDI] (read-only case UIBT-130, 16.4.5): the field type. A table with a `translated_text` or `translated_html` field gets it, so 154 of 154 payloads … | `ch16-lifecycle.md:4823` | 16.21 Open questions |
| `V-0995` | [PDI] A table with a field of type `translated_text` or `translated_html`, own or inherited, gets the element. A field of type `translated_field` alone does not. Section … | `ch18-transpiler.md:2517` | 18.9.4 The payload |

### A second release to compare: older Share files, SDK 4.7.1, older rule scripts.

15 items, 21 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0074` | The import notes do not say that its bare URL was opened. [TEST] So the full-path form may have worked on the release of 2023, and it does not work for a new experience … | `ch02-architecture.md:292` | 2.7 The app configuration, `sys_ux_app_config` |
| `V-0086` | Does a full path in `sys_ux_app_config.landing_path` work?: One Share project of 2023 stores `now/kanban-board-project/home`. ANSWERED [TEST] for UI Builder 30.1.12: no. … | `ch02-architecture.md:1416`; `ch16-lifecycle.md:2714`; `ch18-transpiler.md:468,2823` | 2.20 Open questions; 16.9.13 Open tests … |
| `V-0097` | So that import does not prove that the full-path form lands. Test UIBT-138 opened the bare URL, and the full-path form failed there. The form may have worked on the … | `ch03-experience-tables.md:335` | Notes |
| `V-0166` | The first is the default of a container. The second is the default of a page. [PDI] The other ids of the table are in no asset. They most likely come from other releases … | `ch04-macroponent.md:2158`; `ch07-components.md:1599` | 4.7.4 templateId; Template IDs |
| `V-0431` | The videos name features that did not work in Next Experience at the time of each video. The list changed by release. Check each item on the target release. | `ch11-next-experience.md:3169` | 11.19 Features that Next Experience does not support |
| `V-0491` | So this table does not exist on every release. No source states the release. (Context: The instance dev435256 has no table with this name. The Table API answers "Invalid … | `ch12-custom-components.md:2988` | 12.8.7 sys_ux_lib_component_slot (Component Slot) |
| `V-0553` | - Whether a Fluent install creates an update set. Our test and the owner's notes disagree. (Context: - Why `sys_app.source` is `global` in the Fluent application and a … | `ch14-scopes.md:806,1373` | 14.9.2 A Fluent install; Case B |
| `V-0626` | The shared files are older than the PDI release. So the label probably changed between releases. (Context: `sys_db_object.label` for this table is "UIB Test Values" on … | `ch16-lifecycle.md:858` | 16.4.6 `sys_update_xml.type` values for UX tables |
| `V-0662` | So a minor update of UI Builder is a code update. It changes the editor, its bundles, its server code, its ACLs and its labels. [PDI] This holds for one update from … | `ch16-lifecycle.md:2230` | 16.9.8 What the update of UI Builder 30.0.31 to 30.1.12 did  |
| `V-0682` | 37: No data. dev435256 has no family upgrade in its history (16.9). | `ch16-lifecycle.md:2711,4857` | 16.9.13 Open tests; 16.21 Open questions |
| `V-0683` | Does an old event mapping to a "[Deprecated]" event row still fire at run time? What does a UI Builder Save do to the hidden mapping?: Open | `ch16-lifecycle.md:2713` | 16.9.13 Open tests |
| `V-0965` | [GH] 5 start with `x.snc.`, for example `x.snc.agent-scratchpad.*` in scope `x_snc_agentpad`. [SHARE] [GH] All 5 are from 2022. The script of rule 1 on our PDI gives … | `ch18-transpiler.md:1990` | 18.7.8 URL prefix and route ACL name by scope |
| `V-0994` | They are equal. [PDI] One differs. The label on our PDI for `sys_uib_screen_test_values` is "UIB Test Values". [TEST] The Share files say "UIB Screen Test Values". … | `ch18-transpiler.md:2500` | 18.9.3 The row element |
| `V-1006` | The value is appended to the experience path as a route, and the bare URL shows "Page not found". A Share page of 2023 has the full path; it rendered at its full URL, … | `ch18-transpiler.md:2898` | 18.12 Open questions |
| `V-1054` | Brazil has 30.0.37 and 30.1.12. [DOC] [COMM] A minor Store update changed editor code and no page record in our read (Chapter 16, section 16.9.8). [PDI] So generated … | `ch18-transpiler.md:3756` | 18.14 Notes for the prompt |

### A Store update in which the vendor changes a page that we customized (the changed pages were read-only), or the next update of an app

11 items, 12 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0650` | [TEST] The vendor had changed two of these records too. So the case "skipped and different" is now exercised, for two `sys_ux_client_script` rows. It is not exercised … | `ch16-lifecycle.md:1834` | 16.9 Upgrades |
| `V-0671` | [TEST] So the report may be out of date. Our test covers one row whose vendor file did not change. The second test opened the form for a `sys_ux_client_script` row that … | `ch16-lifecycle.md:2580` | 16.9.11 What the community reports |
| `V-0675` | The same for a PAGE (`sys_ux_macroponent`) that the customer and the vendor both changed. What does the "Resolve Conflicts" form show for `composition`?: NOT REACHED | `ch16-lifecycle.md:2699` | 16.9.13 Open tests |
| `V-0681` | 73. Does the next update see a record as customized again after "Revert to Base System"? The revert left a second `sys_update_xml` row. | `ch16-lifecycle.md:2710`; `ch18-transpiler.md:2979` | 16.9.13 Open tests; 18.12 Open questions |
| `V-0685` | We did not test if the next update sees this record as customized again. (Context: - `sys_upgrade_history.skipped` still shows 3 after the revert.) | `ch16-lifecycle.md:2849` | 16.9.14 What a real upgrade test showed (app `sn_sow_itsm_ad |
| `V-0692` | **What the test did not reach.** A `sys_ux_macroponent` PAGE that is "skipped and different". (Context: After the update and before any resolution, all 22 customized … | `ch16-lifecycle.md:3098` | 16.9.15 The second upgrade test: skipped and different |
| `V-0752` | 33: Open: the same case for a page. The pages that the vendor changed were read-only. | `ch16-lifecycle.md:4853` | 16.21 Open questions |
| `V-0755` | 38: Not reached (16.9.15). | `ch16-lifecycle.md:4858` | 16.21 Open questions |
| `V-0787` | The gallery text has no record behind it for these copies. Only the legacy option "Use the original page" keeps a reference. No upgrade was run, so the upgrade result … | `ch17a-features-experience.md:613` | 6.1 Page templates on the PDI |
| `V-1026` | A PAGE that is skipped and different was not reached: the pages that the vendor changed were read-only. | `ch18-transpiler.md:2978` | 18.12 Open questions |
| `V-1032` | 80. What does the "Resolve Conflicts" form show for a page that the customer and the vendor both changed? Why did one update write two `application` history rows for one … | `ch18-transpiler.md:2989` | 18.12 Open questions |

### A store app or plugin that is not installed on dev435256 (and the rule: do not install).

9 items, 9 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0240` | It has 0 rows on the instance. [PDI] After the tracked event of test UIBT-144 the table still had 0 rows, 4 minutes later and again about 10 minutes later. [TEST] So the … | `ch06-scripts-events.md:2345` | 6.11.10 Add event tracking and Measure interaction time |
| `V-0556` | Why those 13 ids have no row is not shown. A plugin that is not installed is likely. (Context: …6 entries (13 ids) match no row in `sys_ux_data_broker`, … | `ch14-scopes.md:920` | 14.10.2 How out-of-box experiences mix scopes |
| `V-0637` | The notes do not show the preview error for these cases. (Context: \| Forge IDE \| `sn_codesearch_table` rows, a REST path, privileges on `sn_aia_agent` \| Code Search … | `ch16-lifecycle.md:1329` | 16.6.2 References that need a store app or plugin |
| `V-0736` | 9: No source. | `ch16-lifecycle.md:4829` | 16.21 Open questions |
| `V-0741` | 16: No source. | `ch16-lifecycle.md:4836` | 16.21 Open questions |
| `V-0751` | 32: No source. | `ch16-lifecycle.md:4852` | 16.21 Open questions |
| `V-0904` | F-WSP-020 / Move Agent Workspace changes to Service Operations Workspace: The utility copies customizations and makes update sets. Records: not yet observed | `ch17c-features-workspace.md:123` | 17c.1 Workspace creation paths |
| `V-0929` | F-WSP-158 / Inbox and chat pages in a custom workspace: Advanced Work Assignment was not set up, so a working inbox is not yet observed | `ch17c-features-workspace.md:351` | 17c.6 Search, notifications, inbox and chat |
| `V-1037` | 88. Where does the platform store a tracked event? `sys_uxa_event` stayed at 0 rows after test UIBT-144. | `ch18-transpiler.md:2997` | 18.12 Open questions |

### An application linked to a source control repository.

7 items, 9 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0624` | We did not see this form on the PDI. The cause is not known. (Context: All 31 records of that GitLab repository have this form, and each has a `sys_claim` sibling. … | `ch16-lifecycle.md:716` | 16.4.5 The payload |
| `V-0636` | - An app publish and a source control export with the link row were not run. (Context: The platform does not build the snapshot on a plain insert. Such a row would carry … | `ch16-lifecycle.md:1250` | 16.5.2 Present when a feature is used |
| `V-0640` | We did not test which setting gives a branch this name. (Context: So a reader of a source control repository should list all branches before a search for app files.) | `ch16-lifecycle.md:1465` | 16.7.1 The source control layout |
| `V-0642` | The rule that puts a live file in this folder is not known. (Context: So the safe test for a tombstone is the `sys_metadata_delete` child, not the folder name. [GH]) | `ch16-lifecycle.md:1584` | 16.7.2 Deleted records in source control |
| `V-0645` | So the notes do not show which action writes a `sys_claim` row on an instance. (Context: The table has 0 rows on the PDI. [PDI]) | `ch16-lifecycle.md:1647,4845`; `ch17a-features-experience.md:950` | 16.7.2 Deleted records in source control; 16.21 Open questions … |
| `V-0646` | The link between the two facts is not confirmed. (Context: The same records have `sys_package` = `global` and `sys_scope` = the app. Section 16.4.5 shows that form. [GH]) | `ch16-lifecycle.md:1650` | 16.7.2 Deleted records in source control |
| `V-0750` | 31: ANSWERED [TEST] for `sys_ux_metrics_app` by update set commit: yes. The commit creates the wrapped data row (test UIBT-131, section 16.5.2). An app publish or export … | `ch16-lifecycle.md:4851` | 16.21 Open questions |

### A scope whose vendor prefix is not `x_<company code>_` or `sn_`. A PDI cannot create one.

4 items, 7 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0069` | The rule for vendor prefixes other than `x_` and `sn_` is not confirmed. (Context: [VID Y8gfGxmj-zM 2:25] [VID 2gp_fgKEWcc 2:00] Those videos do not say which scope the … | `ch02-architecture.md:126`; `ch03-experience-tables.md:140`; `ch14-scopes.md:399,1378` | 2.3.2 The `/now/` and `/x/<vendor>/` prefixes; Notes on each field … |
| `V-0083` | What is the URL prefix for a vendor scope that is not `x_` or `sn_`?: Not tested. | `ch02-architecture.md:1412` | 2.20 Open questions |
| `V-0529` | Store applications with an `sn_` scope use `/now/`. Service Operations Workspace is an example: its scope is `sn_sow` and its URL is `/now/sow/`. [PDI] We do not know … | `ch13-fluent-sdk.md:3140` | 13.16.6 Finding 3: the URL prefix |
| `V-0966` | [TEST] A wrong prefix does not close the page. It opens the page to every user with `canvas_user`. [TEST] No test shows which name the runtime reads when the two rules … | `ch18-transpiler.md:1992` | 18.7.8 URL prefix and route ACL name by scope |

### The Theme Builder application.

7 items, 7 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0409` | The row looks like saved state of a theme editor. No source confirms which tool writes it. (Context: ```) | `ch11-next-experience.md:2043` | 11.13.10 `sys_ux_theme_customization` |
| `V-0416` | - One speaker gives logo limits: PNG or JPG, at most 400 by 50 pixels, less than 120 KB. We did not check them. [VID 1yGPjoN4_6o 0:47] | `ch11-next-experience.md:2639` | 11.13.17 Theme Builder |
| `V-0417` | The videos tie features to Theme Builder versions. We give them as the speakers state them. (Context: - An alternate palette changes colours only. It takes the logo, the … | `ch11-next-experience.md:2659` | 11.13.17 Theme Builder |
| `V-0940` | F-WSP-335 / Theme Builder: create a theme: A theme with Core styles, not published. Up to 10 custom font families. Theme Builder can edit only the themes that it made. … | `ch17c-features-workspace.md:651` | 17c.12 Theming |
| `V-0941` | F-WSP-337 / Theme Builder: component styles: Hook values in the theme's styles. The exact style row is not yet observed | `ch17c-features-workspace.md:653` | 17c.12 Theming |
| `V-0942` | F-WSP-338 / Theme Builder: Unified Navigation styling: Hook values for the header and menus. Records: not yet observed | `ch17c-features-workspace.md:654` | 17c.12 Theming |
| `V-0943` | F-WSP-343 / Theme customization record: `sys_ux_theme_customization` (`name`, `theme`, `customization`). 1 row on dev435256, with empty JSON. How Theme Builder uses it: … | `ch17c-features-workspace.md:659` | 17c.12 Theming |

### An upgrade between two checks, with tables that extend Case (Customer Service Management)

3 items, 5 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0362` | Limits: a new-record form only, no existing record, no upgrade in between, `admin` only. The reports are about tables that extend Case after an upgrade; they may be out … | `ch10-actions.md:1249`; `ch16-lifecycle.md:2600` | 10.9.5 `sys_ux_form_action_layout`; 16.9.11 What the community reports |
| `V-0680` | Do form actions vanish on a custom table whose parent is not Task, with no `sys_ux_form_action_layout` row?: PARTLY [TEST]: no, on a new-record form. Save shows without … | `ch16-lifecycle.md:2708` | 16.9.13 Open tests |
| `V-0733` | Test UIBW-13 did not see the fault on UI Builder 30.1.12: a custom non-Task table with no layout row kept Save on a new-record form. [TEST] The test covered a new record … | `ch16-lifecycle.md:4792`; `ch18-transpiler.md:3755` | 16.20 Rules for a transpiler; 18.14 Notes for the prompt |

### An update of four Store apps for the UI interaction builder (it needs a go-ahead of the owner)

4 items, 4 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0307` | The proposed fix is to update these four apps and then to repair them if the row is still missing. The fix is not done. We asked the owner first. Which app ships the row … | `ch08-templates-controllers.md:2338` | 8.8.1 What a UI interaction is |
| `V-0352` | 1. Update the four store apps that are behind. Then check that the `sn_diagram_builder_instance` row exists. Which app ships the row is not known. | `ch10-actions.md:600` | 10.5.6 UI interaction |
| `V-0353` | How the platform runs the steps was not tested. (Context: [PDI] The choice lists also hold `toolbox_category=flow_action` and `step_type=flow`. No step definition row … | `ch10-actions.md:713` | 10.5.6 UI interaction |
| `V-0385` | - How the platform runs the `steps` of a `sys_ui_interaction` row, and what the UI interaction builder writes on a save. | `ch10-actions.md:2609` | 10.19 Open points |

### A Now Assist licence (AI features of UI Builder).

3 items, 4 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0770` | F-WSP-011 / Experience from an AI prompt: A tabbed experience with a landing page, a filtered list and a simple record page. The pages carry an "AI" tag. Records: not … | `ch17a-features-experience.md:334`; `ch17c-features-workspace.md:114` | 3. Builder home; 17c.1 Workspace creation paths |
| `V-0871` | F-EDT-328 / AI summary of a client script: No record changes are known | `ch17b-features-editor.md:793` | 17b.16 Client scripts and client script includes |
| `V-0874` | F-EDT-340 / AI event configuration: The same JSON as a manual handler | `ch17b-features-editor.md:831` | 17b.17.1 Mapping features |

### An instance with domain separation turned on.

3 items, 3 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0092` | A variant in another domain is read only. The action **Create Override** makes a deep copy of the page definition for the current domain. The copy does not take the … | `ch03-experience-tables.md:97` | 3.3 Columns that every table shares |
| `V-0705` | We did not test domain separation on the PDI. (Context: The two theme statements disagree. The dictionary shows `sys_domain` and `sys_overrides` on `sys_ux_theme` and … | `ch16-lifecycle.md:3502` | 16.12.3 What the videos add |
| `V-0799` | F-VAR-032 / Override in a domain: `sys_ux_screen.sys_overrides` and `.sys_domain` exist. `sys_overrides` is empty on all 1936 screens of the PDI. Not yet observed | `ch17a-features-experience.md:737` | 8. Variants |

### A second instance as the target of a move.

3 items, 3 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0500` | An administrator could export that set and import it on another instance. This project did not test that move. | `ch12-custom-components.md:3752` | 12.12 Moving a component between instances |
| `V-0501` | Whether the platform checks the tag prefix is not sure. (Context: The tag `x-758728-tui` inside the bundle stays the same. [SHARE]) | `ch12-custom-components.md:3758` | 12.12 Moving a component between instances |
| `V-0638` | - One presenter thinks normal scoped-app migration moves custom components. He did not test it. (Context: - Third-party components arrive by update set with the usual … | `ch16-lifecycle.md:1355` | 16.6.4 Failures that speakers report |

### An older release (legacy Agent Workspace tables, older component storage).

2 items, 2 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0120` | The field list comes from the XML files of that app and not from a dictionary. So it may not be complete. [GH] | `ch03-experience-tables.md:2647` | Agent Workspace tables in old exports |
| `V-0248` | [SHARE] The dictionary of our instance has 13 fields on this table and has neither field. [PDI] So the two sources disagree. The meaning of `specialized` is not known. | `ch07-components.md:136` | 7.2.1 `sys_ux_lib_component` (UX Component Definition) |

## Class D: not testable by experiment

Each group names the kind of source that can settle its items.

### Official product documentation or field help that defines the field, key or feature.

136 items, 138 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0007` | No single record on the PDI states the release family name. (Context: All UIBT write tests ran on 30.1.12. [TEST]) | `ch01-names.md:19` | 1.1 Why this chapter exists |
| `V-0022` | The two pages disagree. The first sentence may be older text. (Context: Another page says new customers get Next Experience by default. [DOC]) | `ch01-names.md:620` | 1.5.3 Classic environment |
| `V-0034` | One more claim is reported by a search summary. It says that customers on the older Portal App Shell must move to a new Portal App Shell. We did not find this text on a … | `ch01-names.md:1048` | 1.10.2 App shell |
| `V-0067` | 14: Store versions are 30.x. No record states the family. | `ch01-names.md:1376` | 1.15 Open questions |
| `V-0112` | [VID vAF0j2it14U 5:41] [VID YKHqQ7Rm-Wo 6:01] UI Builder left `suffix` empty in our test. [TEST] The Fluent `Workspace()` function sets `suffix` to the same text as … | `ch03-experience-tables.md:1665` | `suffix` |
| `V-0119` | [PDI] The default of `tree_root` and of `picker` is a script that starts `javascript:(new UxPageElementInvariants(`. Our notes cut the rest. [PDI] The meaning of … | `ch03-experience-tables.md:2560` | `sys_ux_page_element` (UX Page Element) |
| `V-0138` | `controllerElementId`: `null` in every example. [SHARE] | `ch04-macroponent.md:631,632` | 4.3.4 CLIENT_TRANSFORM_SCRIPT |
| `V-0141` | Its meaning is not stated in any source. (Context: It is `true` on eight nodes of the "Workspace App Shell" record: four viewport nodes and four `MACROPONENT` nodes. … | `ch04-macroponent.md:814` | 4.4.1 Node keys |
| `V-0142` | The meaning of the key is not stated in any source. (Context: Each one is the Record List Header node of the list bundle, for example `record_list_header_1`. [GH] [PDI]) | `ch04-macroponent.md:837` | 4.4.1 Node keys |
| `V-0143` | The name comes from the idea that the page overrides the empty content of the component. That reading is ours. | `ch04-macroponent.md:993` | 4.4.4 overrides: children and their layout |
| `V-0148` | So the shape of an event object in that field is not known. (Context: No macroponent on the instance fills `keyboard_shortcuts`. A read-only query for a value other than … | `ch04-macroponent.md:1414` | 4.4.13 triggers |
| `V-0151` | `sourceEventCorrelationId`: `null` everywhere [GH] [SHARE] | `ch04-macroponent.md:1508` | 4.5.1 The mapping object |
| `V-0152` | `isConfiguration`: `false` everywhere in the files [GH] [SHARE]. `true` on 1 instance mapping [PDI] | `ch04-macroponent.md:1509` | 4.5.1 The mapping object |
| `V-0153` | `offRowStorageId`: `null` everywhere [GH] [SHARE] | `ch04-macroponent.md:1510` | 4.5.1 The mapping object |
| `V-0155` | `sysId`: Optional. A string on 40 instance targets in 21 rows. No file record has the key. [PDI] | `ch04-macroponent.md:1572` | 4.5.2 The target object |
| `V-0159` | `requireExplicitEventMapping`: 83 entries in 45 instance rows, always `null`. No file record has it [PDI] | `ch04-macroponent.md:1795,1796` | 4.6.1 Entry keys |
| `V-0163` | `children`: [GH] [SHARE] | `ch04-macroponent.md:2084` | 4.7.2 Keys of a layout part |
| `V-0164` | `root`: [GH] [SHARE] | `ch04-macroponent.md:2085` | 4.7.2 Keys of a layout part |
| `V-0165` | `isInline`: [GH] [SHARE] | `ch04-macroponent.md:2086` | 4.7.2 Keys of a layout part |
| `V-0167` | `selectable`: A boolean. `false` in every example. | `ch04-macroponent.md:2288` | 4.8.1 Entry keys |
| `V-0168` | `shape`: `""` in every entry. | `ch04-macroponent.md:2385` | 4.9.1 Entry keys |
| `V-0188` | - What `isHero`, `isNonDestructive`, `isConfiguration`, `offRowStorageId`, `sourceEventCorrelationId`, `shape`, `selectable`, `children`, `root` and `isInline` do. | `ch04-macroponent.md:4169` | 4.18 Open questions |
| `V-0192` | - What the fields `interfaces` and `interactions` hold. They are empty on all 3732 rows. [PDI] (Context: PARTLY ANSWERED [TEST]: the page value wins over the screen … | `ch04-macroponent.md:4177` | 4.18 Open questions |
| `V-0193` | - What the non-empty form of `keyboard_shortcuts` looks like. No row has one. Section 4.4.13 has the tables on the other side of that link. [PDI] | `ch04-macroponent.md:4178` | 4.18 Open questions |
| `V-0195` | `sys_ux_data_broker.batch_exclude`: No help text. `true` on 7 rows. | `ch05-data.md:224` | 5.3.2 `sys_ux_data_broker` (all kinds) |
| `V-0198` | `selectable`: Seen on one input of "Multi-table data". | `ch05-data.md:328` | 5.3.4 The `props` JSON |
| `V-0199` | We do not know how the builder uses this table. (Context: The table has no rows on the test instance. No other source in our notes shows a row. [PDI]) | `ch05-data.md:445` | 5.3.9 `sys_ux_data_broker_rest_external` |
| `V-0200` | We do not know what "early evaluation" does. (Context: \| `sys_ux_macroponent_data_element_attribute.active` \| boolean, default `true` \| Turns the row on or off. \| … | `ch05-data.md:488` | 5.3.13 `sys_ux_macroponent_data_element_attribute` |
| `V-0201` | We did not test that claim. The table `sys_ux_data_broker_rest_external` exists but has no rows. (Context: They use a transform for outside endpoints. [VID 3SgY8E6T7oA … | `ch05-data.md:888` | 5.4.3 REST |
| `V-0206` | `requireExplicitEventMapping`: `null` on all 62 entries that have the key. | `ch05-data.md:1912` | 5.7.1 The `data` field |
| `V-0207` | `deferred`: Seen on 7 controller entries, always `false`. | `ch05-data.md:1913` | 5.7.1 The `data` field |
| `V-0247` | `sys_ux_lib_component.suspend_on_view_change`: Not explained in the notes. | `ch07-components.md:122` | 7.2.1 `sys_ux_lib_component` (UX Component Definition) |
| `V-0249` | `sys_ux_lib_asset.bundled_asset`: Not explained in the notes. | `ch07-components.md:228` | 7.2.5 `sys_ux_lib_asset` and `sys_ux_lib_component_m2m_asset |
| `V-0251` | `selectable`: Not explained in the notes. | `ch07-components.md:393` | Property objects in `sys_ux_macroponent.props` |
| `V-0258` | `isHero`: `false` in every sample. The meaning is not known. | `ch07-components.md:838` | 7.3.1 Node keys |
| `V-0259` | `isNonDestructive`: `false` on every page node in the repository and Share samples. `true` on eight nodes of the app shell "Workspace App Shell". The meaning is not … | `ch07-components.md:839` | 7.3.1 Node keys |
| `V-0261` | - A `manage<Name>` property sits next to a state property. Examples are `manageValue` with `value`, `manageChecked` with `checked` and `manageSelectedItems` with … | `ch07-components.md:1054` | 7.4 The out-of-box components by family |
| `V-0271` | The table allows more than one engine. No field on `sys_ux_app_config`, `sys_ux_screen` or `sys_ux_macroponent` has "reflow" in its name except `disable_auto_reflow`. … | `ch07-components.md:1941` | `sys_ux_auto_reflow_engine` (UX Auto Reflow Engine) |
| `V-0281` | `sys_ux_component_preset.allow_extended_component`: `false` in the samples. Not explained. | `ch07-components.md:2382` | 7.10.2 `sys_ux_component_preset` (UX Component Preset) |
| `V-0293` | ServiceNow can change those records in an upgrade. Speakers say that controller changes reach every page that uses the controller. [VID QjHOqdHRybk 56:18] Presets are … | `ch08-templates-controllers.md:329` | 8.2.8 Reference or copy, and what an upgrade does |
| `V-0300` | [PDI] The exact run-time effect is not documented. A fair reading is this. With the flag on, the page must map controller events by itself. Then two forms do not both … | `ch08-templates-controllers.md:1966` | 8.5.5 `sys_ux_controller_preset`, field by field |
| `V-0302` | The Horizon sentence "Preset values won't upgrade with updates" is a [DOC] statement. It may mean the overridden values, which is what Horizon's next sentence says. That … | `ch08-templates-controllers.md:2035` | 8.5.7 Presets in the builder |
| `V-0303` | `sys_uib_bundle_extension.modifications`: The changes to the bundle. No sample exists. | `ch08-templates-controllers.md:2060` | 8.5.8 Bundles add components, a controller and presets in on |
| `V-0304` | The table name and the field names suggest a way to change a shipped bundle without a copy. No source describes it. | `ch08-templates-controllers.md:2062` | 8.5.8 Bundles add components, a controller and presets in on |
| `V-0311` | Both rows have `sys_ux_page_property.suffix` equal to `name`. The four rows that UI Builder wrote have an empty `suffix`. All six rows have the same `unique_name` … | `ch09-workspaces.md:222` | 9.3.1 UI Builder: Create > Experience |
| `V-0323` | The notes do not show which field on a client script or a UI policy turns it on for a workspace. (Context: It has the fields `api`, `public_api` and `component`. The PDI … | `ch09-workspaces.md:1767` | 9.6.13 UI policies and client scripts |
| `V-0333` | The property descriptions name Agent Workspace. The notes do not show whether a configurable workspace reads the properties. | `ch09-workspaces.md:2698` | 9.13.1 Workspace behaviour |
| `V-0336` | The meaning column is a reading of the field names. The notes hold no hint text for this table. (Context: \| `active` \| boolean \| Whether the button is in use \|) | `ch09-workspaces.md:2755` | 9.13.4 Small related tables |
| `V-0337` | - The suffix of `glide.uxf.doc.ext.scripted.supported_scopes.*` is a scope name. The PDI has one such row. The notes do not show what the property allows. | `ch09-workspaces.md:2802` | 9.13.6 UX Framework properties (`glide.uxf.*` and `glide.uxr |
| `V-0338` | - The two `glide.uxr.prefetch.limit.*` properties pair with the field `sys_ux_app_config.prefetch_limits`. This link is a reading of the names. | `ch09-workspaces.md:2803` | 9.13.6 UX Framework properties (`glide.uxf.*` and `glide.uxr |
| `V-0339` | - `glide.par.export.use_uxf_renderer` belongs to the package "WebKit HTML to PDF". The name suggests the export of Platform Analytics dashboards. [PDI] | `ch09-workspaces.md:2804` | 9.13.6 UX Framework properties (`glide.uxf.*` and `glide.uxr |
| `V-0345` | The hint of `button_position` names "the activity". An activity is a playbook card. So this field belongs to the Playbook Card model. [PDI] | `ch10-actions.md:249` | 10.4.3 Presentation |
| `V-0367` | The default of `action_handler` is `(function(data) { })(data);`. [PDI] A read of the rows through the Table API returned no row. So this chapter has no sample value. | `ch10-actions.md:1779` | 10.11.6 Action tables that are not declarative actions |
| `V-0368` | Which builder uses these rows is not known. | `ch10-actions.md:1779` | 10.11.6 Action tables that are not declarative actions |
| `V-0389` | - What `sys_ux_widget_action` rows hold and which builder uses them. (Context: - How the platform uses the three playbook status tables, and what `sys_pd_panel_override` … | `ch10-actions.md:2614` | 10.19 Open points |
| `V-0390` | All row counts come from the instance dev435256 on 2026-11-26. [PDI] The scope `polaris_app_shell` had version 30.1.2 on that day. The scope `sn_themes` had version … | `ch11-next-experience.md:41` | 11.1 Scope of this chapter |
| `V-0391` | Two tables hold reflow rules: `sys_ux_auto_reflow_engine` and `sys_ux_auto_reflow_rule`. Appendix A lists their fields. No source links these rows to the header. [PDI] | `ch11-next-experience.md:90` | 11.2 The shell at a glance |
| `V-0415` | **The scale algorithm.** The function is `generateColorScale` in `lib/generate-colors-s/index.js`. The site names it "Color Generator Algo V1". [GH] The Share style key … | `ch11-next-experience.md:2472` | 11.13.16 The colour model and generators |
| `V-0419` | A "branding editor" by that name is not in the documents that we read. [DOC] (Context: It does not theme Service Portal. [VID LoPLYSLVquM 37:40] The local component … | `ch11-next-experience.md:2705` | 11.13.17 Theme Builder |
| `V-0420` | The names suggest that the shell loads the theme, and that each component package ships its own copy of the theme behaviour. No record states this. | `ch11-next-experience.md:2720` | 11.13.18 Theme delivery at run time |
| `V-0421` | The label suggests that the table decides which classic pages get Polaris styles. No record describes the exact effect of `allow` and `deny`. | `ch11-next-experience.md:2796` | 11.14.3 `sys_page_theme` (Page theme support) |
| `V-0425` | All 19 shell shortcuts have an empty `type` and `active` = `true`. No record states how the platform reads an empty `type`. [PDI] | `ch11-next-experience.md:2916` | 11.16.3 `sys_ux_keyboard_shortcut` |
| `V-0430` | The Follow button on a classic form also gives in-product notifications. [VID TFMVBPjsj_g 0:14] The property `glide.polaris.follow.table_denylist` = `vtb_board` probably … | `ch11-next-experience.md:3163` | 11.18 Notifications in the shell |
| `V-0434` | `events`: [GH] | `ch12-custom-components.md:343` | 12.4.1 Config keys |
| `V-0436` | `reflect`: [GH] | `ch12-custom-components.md:438` | 12.4.4 Properties |
| `V-0437` | `NOW_INPUT#INVALID_SET`: [VID ydtlrsFjwBA 33:11] | `ch12-custom-components.md:522` | 12.4.5 Actions, dispatch and action handlers |
| `V-0438` | `NOW_DROPDOWN#SELECTED_ITEMS_SET`: [VID qVzkxmm22x0 41:13] | `ch12-custom-components.md:523` | 12.4.5 Actions, dispatch and action handlers |
| `V-0440` | `COMPONENT_CONNECTED`: [VID CdFnaYehZPQ 35:55] | `ch12-custom-components.md:550` | 12.4.6 Lifecycle actions |
| `V-0450` | `selectable`: [GH] | `ch12-custom-components.md:1016` | 12.5.4 The properties list |
| `V-0455` | `requiredSysProps`: [NPM] [PDI] | `ch12-custom-components.md:1232` | 12.5.7 The manifest schema in the CLI package |
| `V-0456` | `glideUserPreferences`: [NPM] [PDI] | `ch12-custom-components.md:1233` | 12.5.7 The manifest schema in the CLI package |
| `V-0457` | `requiredTranslationKeys`: [NPM] [PDI] | `ch12-custom-components.md:1234` | 12.5.7 The manifest schema in the CLI package |
| `V-0458` | `suspendOnViewChange`: [NPM] [PDI] | `ch12-custom-components.md:1235` | 12.5.7 The manifest schema in the CLI package |
| `V-0460` | - The page lists these `category` values: Component, Page, Data Broker Proxy, App Shell UI, Controller, Modal, Viewport, UI Controller, Primitive and Sub Page. We saw … | `ch12-custom-components.md:1280` | 12.5.7 The manifest schema in the CLI package |
| `V-0461` | - The reference has no page on UI Builder pages, variants, upgrades or Store updates. This one page is its UI Builder content. This is reported by a search summary. | `ch12-custom-components.md:1283` | 12.5.7 The manifest schema in the CLI package |
| `V-0464` | Whether the `ui-component` extension needs that application on the instance is not sure. (Context: The README also links a second Store application, "CLI Metadata app". … | `ch12-custom-components.md:1492` | 12.7.3 Installing snc and the extension |
| `V-0470` | `sync`: [NPM] | `ch12-custom-components.md:1725` | 12.7.7 The command set of version 30.2.0 |
| `V-0475` | One speaker names "now-cli 18" for the Paris release.: [VID ydtlrsFjwBA 6:06] | `ch12-custom-components.md:1973` | 12.7.11 CLI history |
| `V-0478` | Apple silicon: [VID QjUk1HnZwp4 0:58] | `ch12-custom-components.md:2126` | 12.7.13 Known problems |
| `V-0489` | What `specialized` does is not sure. (Context: The dictionary dump of dev435256 does not list these two fields. [PDI]) | `ch12-custom-components.md:2820` | 12.8.3 sys_ux_lib_component (UX Component Definition) |
| `V-0492` | The sources do not explain the difference. The `sys_ux_event` rows of that component are not in the sources. | `ch12-custom-components.md:3036` | 12.8.8 sys_ux_event and sys_ux_lib_component_action |
| `V-0494` | `innerComponents`: [GH] | `ch12-custom-components.md:3194` | 12.8.11 From now-ui.json to records |
| `V-0495` | `properties[].required`: [SHARE] | `ch12-custom-components.md:3204` | 12.8.11 From now-ui.json to records |
| `V-0499` | So the option is real. The rest of the setup has no ServiceNow source in this book. (Context: The CLI package of version 30.2.0 has the option on `develop`, `deploy` and … | `ch12-custom-components.md:3709` | 12.11.3 Shipped components as dependencies |
| `V-0510` | - One guide example passes `tables: ['alm_asset', 'cmdb_ci', 'user']`. `user` is not a platform table name. It may be an error in the document. | `ch13-fluent-sdk.md:580` | 13.4.1 Properties |
| `V-0511` | Both forms of `suffix` exist on working experiences. We do not know what `suffix` does at run time. (Context: \| `view` and `wbApplicabilityConfigId` \| always written … | `ch13-fluent-sdk.md:770` | 13.4.6 The seven `sys_ux_page_property` rows |
| `V-0520` | - The list control guide describes classic lists. It does not say if workspace lists use `sys_ui_list_control`. | `ch13-fluent-sdk.md:2275` | 13.11 Classic layout records that a workspace reads |
| `V-0559` | - `access` is empty on every table. Neither `public` nor `package_private` is stored. How the platform reads an empty value is not proven. | `ch14-scopes.md:1079` | 14.12.1 sys_db_object flags on UX tables |
| `V-0563` | - How the platform reads an empty `sys_db_object.access`. (Context: No custom `x_` table exists on the instance, and no write was tried.) | `ch14-scopes.md:1357` | Case A |
| `V-0579` | The repository is from October 2024, so the release may explain the difference. (Context: One value differs from our test. That ACL holds `local_or_existing` = `Local`, … | `ch15-security.md:254` | 15.3.3 What UI Builder writes on Create experience |
| `V-0585` | So `ux_page` may be the ACL type of the older model. The notes do not prove this. (Context: A macroponent is the record that holds a page or a component … | `ch15-security.md:509` | 15.4.3 `ux_page` ACLs |
| `V-0592` | The notes do not settle the rule. (Context: - A SOW engineering speaker describes tier 1 as "`itil` + member of Service Desk group". That reading needs both to apply. … | `ch15-security.md:1168` | 15.6.3 User criteria: include and exclude |
| `V-0593` | - The same speaker said: "the user criteria plugin must be enabled by support". [VID sOQzachwvCc 38:56] This is older than the property documents. The sources disagree. | `ch15-security.md:1176` | 15.6.3 User criteria: include and exclude |
| `V-0602` | - `sys_claim` is ownership data of the file. The notes show no use of it as an access control. (Context: [GH] It names the scope that owns the record, in … | `ch15-security.md:1758` | 15.14 Scope, protection policy and domain |
| `V-0603` | One repository from late 2025 has it on all 31 records. [GH] It seems that the instance writes it when it saves an application to source control. No source states when. | `ch15-security.md:1758` | 15.14 Scope, protection policy and domain |
| `V-0604` | 8. UI Builder wrote `local_or_existing` = `Existing` on its route ACLs. [TEST] A community repository from 2024 holds `Local` on the route ACL that UI Builder made. [GH] … | `ch15-security.md:1830` | 15.16.2 Rules |
| `V-0609` | The meaning of `domain_master` is not confirmed. (Context: The payloads of `sys_ux_theme_asset` in the shared files carry `sys_attachment` children. Section 16.4.5 shows … | `ch16-lifecycle.md:121` | 16.2.3 The `update_synch` attribute |
| `V-0641` | `sys_metadata_delete.sys_scope_delete`: Filled in the sample. Its meaning is not confirmed. [PDI] | `ch16-lifecycle.md:1564` | 16.7.2 Deleted records in source control |
| `V-0653` | The Horizon sentence "Preset values won't upgrade with updates" stays a [DOC] statement. It may mean the values that the customer overrode. That reading is ours. … | `ch16-lifecycle.md:1898` | 16.9.1 Two delivery channels |
| `V-0656` | [COMM] ([thread](https://www.servicenow.com/community/service-operations-workspace/duplicate-variant-record-snc/td-p/3036579)) This does not fit the general advice to … | `ch16-lifecycle.md:2017` | 16.9.3 Variants: the supported way to change a shipped page |
| `V-0666` | Named for Yokohama: Pill, Modeless dialog, Stepper, Form, Form controller and Attachments. We confirmed the names on the page. We did not read the wording of each change … | `ch16-lifecycle.md:2471` | 16.9.10 What the official sources say |
| `V-0667` | - One more change is reported by a search summary. In Australia the display setting "Height" left one component and is now on the Styles tab. | `ch16-lifecycle.md:2475` | 16.9.10 What the official sources say |
| `V-0668` | [TEST] On UI Builder 30.1.12, a preset value that the customer did not override followed a Store update, at the storage level and in UI Builder. An overridden value … | `ch16-lifecycle.md:2490` | 16.9.10 What the official sources say |
| `V-0670` | A "Find and fix issue" alert for too many controllers or data brokers on a page, from version 29.4.29. This is reported by a search summary. dev435256 does hold a rule … | `ch16-lifecycle.md:2539` | 16.9.10 What the official sources say |
| `V-0673` | **10. Breakages by release.** Each row is a report from one or more customers. [COMM] "Search" means that the row is reported by a search summary: we did not read the … | `ch16-lifecycle.md:2623` | 16.9.11 What the community reports |
| `V-0696` | The notes do not show what changes these values. (Context: `sys_ux_unified_cache_version` extends `sys_metadata`, so it is an application file. [PDI]) | `ch16-lifecycle.md:3318` | 16.11.3 Cache records |
| `V-0697` | The notes do not show what the "minimum content client cache" holds. (Context: …t starts with `sn-tinymce-20.0.4` \| "Comma separated asset names to exclude from UXF … | `ch16-lifecycle.md:3331` | 16.11.3 Cache records |
| `V-0698` | `sys_ux_managed_service_worker.universal`: `false` on all 8 rows. Its meaning is not confirmed. | `ch16-lifecycle.md:3348` | 16.11.4 Managed service workers |
| `V-0699` | The names suggest what three workers do. (Context: - No shared file and no community repository holds a row of this table. [SHARE] [GH]) | `ch16-lifecycle.md:3376` | 16.11.4 Managed service workers |
| `V-0701` | For a transpiler, these rows may be a second reason for old content after a commit. (Context: The Next Experience Developer Tools have a tab for service workers. Section … | `ch16-lifecycle.md:3396` | 16.11.4 Managed service workers |
| `V-0711` | `sys_ux_diagnostic_rule_m2m_document` has the fields `diagnostic_rule`, `subscribed_table` and `subscribed_id`. It is empty on the PDI, so its use is not known. [PDI] | `ch16-lifecycle.md:3877` | 16.14.1 Tools inside UI Builder |
| `V-0713` | The rest of the matrix (traces and the Profiler) is reported by a search summary: Traceability from Xanadu, Profiler from Rome. | `ch16-lifecycle.md:4012` | 16.14.4 Next Experience Developer Tools |
| `V-0714` | So this monograph cannot confirm any `sn_debug` tool for UX pages. (Context: The PDI has no `sys_properties` row whose name holds `uxf.debug` or `ux.debug`. [PDI]) | `ch16-lifecycle.md:4025` | 16.14.6 What the sources do not show |
| `V-0716` | `sys_ux_macroponent_data_element_attribute.exclude_from_early_evaluation`: One row on the PDI sets it to `true` for a data element of the Workspace App Shell. What … | `ch16-lifecycle.md:4141` | 16.15.3 Loading less content |
| `V-0717` | `sys_ux_app_config.prefetch_limits`: A JSON field. It is empty on Service Operations Workspace and in all shared files. Its schema is not known. | `ch16-lifecycle.md:4142` | 16.15.3 Loading less content |
| `V-0718` | The meaning of that key is not confirmed. (Context: The key is `true` on eight nodes of the Workspace App Shell: four viewport nodes and four `MACROPONENT` nodes. [PDI]) | `ch16-lifecycle.md:4149` | 16.15.3 Loading less content |
| `V-0719` | The notes do not give the unit of `15000`. (Context: The description of `glide.uxf.lib.performance.monitoring.interval` links that property to the table in 16.15.6. … | `ch16-lifecycle.md:4202` | 16.15.5 Batching properties |
| `V-0720` | The name suggests that the client sends those brokers outside the batched request. This is not confirmed. | `ch16-lifecycle.md:4205` | 16.15.5 Batching properties |
| `V-0721` | - The two `glide.uxr.prefetch.limit.*` properties probably pair with `sys_ux_app_config.prefetch_limits`. The names are the only evidence. | `ch16-lifecycle.md:4224` | 16.15.5 Batching properties |
| `V-0722` | - The name `glide.uxf.doc.ext.scripted.supported_scopes.<scope>` suggests one property per scope. The PDI has one such row. Its use is not known. | `ch16-lifecycle.md:4226` | 16.15.5 Batching properties |
| `V-0723` | - The use of `allow_compat_mode` and of `glide.par.export.use_uxf_renderer` is not known. (Context: - The name `glide.uxf.doc.ext.scripted.supported_scopes.<scope>` … | `ch16-lifecycle.md:4227` | 16.15.5 Batching properties |
| `V-0724` | The notes do not explain "UC". It may relate to `sys_ux_unified_cache_version`. (Context: These fields give a test a direct count of data broker calls and client scripts … | `ch16-lifecycle.md:4311` | 16.15.6 Client Interactions |
| `V-0737` | 11: Not confirmed. | `ch16-lifecycle.md:4831` | 16.21 Open questions |
| `V-0762` | 33: Names and values only. | `ch16-lifecycle.md:4865` | 16.21 Open questions |
| `V-0780` | F-SET-031 / Suffix on a page property: All six have the same `unique_name` pattern, so the suffix did not change `unique_name`. Another repository has a builder row with … | `ch17a-features-experience.md:432` | 5. Experience overview and experience settings |
| `V-0781` | F-SET-037 / Diagnostic rule subscription: `sys_ux_diagnostic_rule_m2m_document`: `diagnostic_rule`, `subscribed_table`, `subscribed_id`. The label is "UX Diagnostic Rule … | `ch17a-features-experience.md:438` | 5. Experience overview and experience settings |
| `V-0800` | F-VAR-034 / Rollback screen: `sys_ux_screen.rollback_screen` exists. It is empty on all screens of the PDI. Its use: not yet observed | `ch17a-features-experience.md:739` | 8. Variants |
| `V-0887` | F-EDT-384 / Required system properties: The field `sys_ux_macroponent.required_sys_props` exists. It is empty in the samples. Not yet observed | `ch17b-features-editor.md:904` | 17b.18 Page events, handled events, dispatched events and pa |
| `V-0892` | F-EDT-410 / Keyboard shortcuts of a page: The field `sys_ux_macroponent.keyboard_shortcuts` is a JSON object. Its keys are shortcut sys_ids. Its values are arrays of … | `ch17b-features-editor.md:946` | 17b.21 Keyboard, code views and other tools |
| `V-0893` | F-EDT-410 / Keyboard shortcuts of a page: The id is a `sys_ux_keyboard_shortcut_definition` row on the instance. Its `name` is "Go to Record Tab". Its `action_key` is … | `ch17b-features-editor.md:946` | 17b.21 Keyboard, code views and other tools |
| `V-0897` | `sys_ux_macroponent.interactions`: Empty in the samples. UI interactions may use it | `ch17b-features-editor.md:976` | 17b.22 Fields of the page record that no editor feature expl |
| `V-0911` | F-WSP-422 / Suffix and unique name of a page property: Another export has `suffix=chrome_toolbar` on a builder-made row. So both forms are valid. … | `ch17c-features-workspace.md:203` | 17c.2 Workspace shell: side navigation, tabs, header |
| `V-0932` | F-WSP-179 / Model: Catalog variable: `model` = `80dd9c0577113110121e8f1a5b5a99f0`. Model fields: `additional_properties`, `displayValue`, `name`, `value`, `variables`. 0 … | `ch17c-features-workspace.md:393` | One row for each action model |
| `V-0939` | F-WSP-308 / Pages that get the new style: `sys_page_theme` (`name`, `type` `page` or `plugin`, `action` `allow` or `deny`, `customer`). 27 rows. The exact effect is not … | `ch17c-features-workspace.md:595` | 17c.11 Unified Navigation |
| `V-0944` | F-WSP-350 / Legacy workspace branding: `sys_aw_master_config.primary_color`, `sys_aw_master_config.brand_color` and `sys_aw_master_config.workspace_logo`. The source … | `ch17c-features-workspace.md:666` | 17c.12 Theming |
| `V-1005` | The smallest builder-made node has neither `isHero` nor `isNonDestructive`. [GH] Test: B1-03. **PARTLY ANSWERED [TEST]** (section 18.2.1): A page node may leave out … | `ch18-transpiler.md:2890` | 18.12 Open questions |

### A ServiceNow statement on history, naming or intent (release notes, blog, vendor answer), or the author of the exported app.

89 items, 92 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0009` | The speaker says ServiceNow introduced the framework in 2017 to power Agent Workspace. [VID 4DcI7rAA3ls 0:05] | `ch01-names.md:121` | 1.3.1 Now Experience UI Framework |
| `V-0010` | No official announcement of the rename is in the sources. (Context: A ServiceNow speaker says both names mean the same thing. [VID svsT5rco43Q 6:30]) | `ch01-names.md:139` | 1.3.2 Next Experience UI Framework |
| `V-0011` | A ServiceNow speaker says the extension was first listed as "DEX Developer Tools". [VID LQ55UUudd24 4:10] | `ch01-names.md:194` | 1.3.3 Seismic |
| `V-0013` | No source spells out "UXR". (Context: "UXR" also shows in names such as "UXR Base Experience Shell". [PDI]) | `ch01-names.md:234` | 1.3.4 UXF and UX Framework |
| `V-0014` | No ServiceNow document or speaker states this meaning in words. (Context: \| Rule for the sys_id of each record (version 24.0.1) \| `md5("tectonic-mvp:" + parts)` \| … | `ch01-names.md:253` | 1.3.5 Tectonic |
| `V-0018` | The sources do not state when the documentation changed from "UI16" to "Core UI". (Context: Core UI loads a new page for each click, and Next Experience is a single-page … | `ch01-names.md:561` | 1.5.1 UI16 and Core UI |
| `V-0019` | The sources do not give an official first release for UI16. (Context: The sources do not state when the documentation changed from "UI16" to "Core UI".) | `ch01-names.md:562` | 1.5.1 UI16 and Core UI |
| `V-0020` | One speaker recalls that UI16 arrived with the Geneva release in 2015. [VID LIOyt2rbQHo 2:00] (Context: The sources do not give an official first release for UI16.) | `ch01-names.md:563` | 1.5.1 UI16 and Core UI |
| `V-0021` | No source defines the word. (Context: Two properties start with `glide.ui.concourse.`. [PDI]) | `ch01-names.md:584` | 1.5.2 Concourse and older UI numbers |
| `V-0023` | This chapter does not choose one release. (Context: \| "around London/Madrid" \| [VID 5fvAfQ3E8dg 7:26] \|) | `ch01-names.md:651` | 1.6.1 Agent Workspace |
| `V-0024` | [DOC] The employee post of April 2026 gives no date. [COMM] So the video is the only source for an end date. | `ch01-names.md:671` | 1.6.1 Agent Workspace |
| `V-0025` | The notes hold no official documentation page with one end date for all Agent Workspace products. (Context: - A ServiceNow speaker says most Agent Workspace products end … | `ch01-names.md:677` | 1.6.1 Agent Workspace |
| `V-0026` | The sources do not state the release of this rename. (Context: Compare the sys_id of the app shell, not its name. [GH] [PDI]) | `ch01-names.md:782` | 1.6.3 Where the two names cross |
| `V-0027` | The notes read that name as "Landing Page Editor". (Context: The PDI still has a Store application `sn_lp_editor` with the name "sn-lp-editor". [PDI]) | `ch01-names.md:830` | 1.7.2 Two generations |
| `V-0030` | - **App Engine Studio.** A community article says the Quebec release introduced it. [COMM] No official first-release statement is in the notes. | `ch01-names.md:928` | 1.8 The builder tools around UI Builder |
| `V-0031` | No source states that these names became Horizon in one line of renames. (Context: The documentation sentence is: "Theming is the ability to customize the Next … | `ch01-names.md:974` | 1.9.2 Older design system names |
| `V-0032` | The speakers may count different sets of components. (Context: The counts for 2023 are higher than the counts for Washington DC, which is a later release.) | `ch01-names.md:994` | 1.9.3 Next Experience Components |
| `V-0035` | No other source defines "canvas" as a product name. (Context: Chapter 15 covers this ACL.) | `ch01-names.md:1089` | 1.10.3 Chrome |
| `V-0042` | No source says that Lux replaces the Next Experience UI Framework. (Context: The Lux pages in the notes do not mention UI Builder, Seismic, Polaris or Next Experience. … | `ch01-names.md:1190` | 1.11 The newest names |
| `V-0043` | So the tool may have had that name first. No source states the rename. (Context: A video also says "ServiceNow AI Experience Lab". [VID vCVSGu9SQ2E 0:01]) | `ch01-names.md:1195` | 1.11 The newest names |
| `V-0045` | No source states that the `sys_aix_*` tables are the record model of Lux in these words. (Context: An "AI Experience" row is a `sys_aix_experience` row. An experience … | `ch01-names.md:1236` | 1.11.1 The `sys_aix_*` tables |
| `V-0046` | No source states that these tables will replace the `sys_ux_*` tables. (Context: The link comes from the menu title "Lux Framework" and from the `/aiux/` prefix. [PDI] … | `ch01-names.md:1238` | 1.11.1 The `sys_aix_*` tables |
| `V-0047` | Madrid or New York: see 1.6.1 | `ch01-names.md:1255` | 1.12 Timeline by release |
| `V-0048` | - The notes hold no source for the first release of UI16. (Context: Notes on the timeline:) | `ch01-names.md:1274` | 1.12 Timeline by release |
| `V-0049` | - One speaker says workspaces have been "out since Rome". [VID sWBpJKOoWrs 3:04] Other sources date configurable workspaces to Quebec. | `ch01-names.md:1275` | 1.12 Timeline by release |
| `V-0050` | - A community index places configurable workspaces at San Diego. [COMM] Other sources say Quebec. The likely reading is: the first ones in Quebec, most product … | `ch01-names.md:1276` | 1.12 Timeline by release |
| `V-0051` | Legacy UI Builder: Store application `sn_lp_editor` "sn-lp-editor" [PDI] | `ch01-names.md:1312` | 1.13 Where you still see the old names |
| `V-0052` | 1: Madrid, New York and London are all named. | `ch01-names.md:1359` | 1.15 Open questions |
| `V-0053` | 2: Only per-product statements. | `ch01-names.md:1360` | 1.15 Open questions |
| `V-0054` | 3: Not found. | `ch01-names.md:1361` | 1.15 Open questions |
| `V-0055` | 4: Only community posts and videos. | `ch01-names.md:1362` | 1.15 Open questions |
| `V-0056` | 6: Not defined in any source. | `ch01-names.md:1364` | 1.15 Open questions |
| `V-0057` | 6a: The npm package points at the build tool. No ServiceNow text states it. | `ch01-names.md:1365` | 1.15 Open questions |
| `V-0059` | 6c: Exports from 2022 have the old name. An export from December 2025 has the new name. | `ch01-names.md:1367` | 1.15 Open questions |
| `V-0060` | 7: Quebec in most sources; San Diego in one. | `ch01-names.md:1368` | 1.15 Open questions |
| `V-0061` | 8: Zurich in the notes; older notes not checked. | `ch01-names.md:1369` | 1.15 Open questions |
| `V-0062` | 9: The documentation gives both answers. | `ch01-names.md:1370` | 1.15 Open questions |
| `V-0063` | 10: The two sets of notes disagree. The PDI has "Portal App Shell (Deprecated)". | `ch01-names.md:1371` | 1.15 Open questions |
| `V-0064` | 11: Not stated by a source. | `ch01-names.md:1372,1373` | 1.15 Open questions |
| `V-0065` | 12a: The menu "Lux Framework" and the SDK plugin `AiuxPlugin` point that way. No source states it. | `ch01-names.md:1374` | 1.15 Open questions |
| `V-0066` | 13: The PDI property links the first label to a URL with the second name. No source says so in words. | `ch01-names.md:1375` | 1.15 Open questions |
| `V-0073` | Test UIBT-138 wrote both fields. The instance stored them and sent them to the client in the page HTML. No effect showed in five cases. [TEST] So what … | `ch02-architecture.md:277` | 2.7 The app configuration, `sys_ux_app_config` |
| `V-0088` | What do `sys_ux_app_config.default_route_type` and `sys_ux_app_config.prefetch_limits` do?: Both are empty on the Service Operations Workspace row. Both are stored and … | `ch02-architecture.md:1420` | 2.20 Open questions |
| `V-0107` | The two users are the demo users `abel.tuter` and `abraham.lincoln`. [PDI] No `sys_ux_app_route` row on the instance has the sys_id in `route`. [PDI] So the row points … | `ch03-experience-tables.md:887` | The row on the instance |
| `V-0125` | 3: Empty or `false` on every row read. PARTLY ANSWERED [TEST]: `default_route_type` and `prefetch_limits` are stored and sent to the client, and showed no effect in five … | `ch03-experience-tables.md:3311` | 3.21 Open questions |
| `V-0158` | Treat that as a fault in one record. (Context: One shipped record breaks the array rule. The `data` field of "WDF Unified Hub App Shell" holds an object that looks like … | `ch04-macroponent.md:1777` | 4.6 data |
| `V-0178` | So the author of that app did not pick "Build responsive", or that release had no such choice. We cannot tell which. | `ch04-macroponent.md:3503` | 4.15 The minimal page that UI Builder wrote |
| `V-0203` | The first has `props` but no script. We do not know why these rows are in the base table. (Context: Two rows have the class `sys_ux_data_broker` itself. They are "SOW - … | `ch05-data.md:1250` | 5.4.7 Rows in the base table |
| `V-0270` | One row has the label "My Component" and the tag `sn-window-manager`. [PDI] "My Component" is the default label of a new `now-ui.json`. [VID ydtlrsFjwBA 57:12] [NPM] So … | `ch07-components.md:1437` | 7.4.16 Other toolbox rows |
| `V-0298` | [PDI] The UI controller logic appears to have moved into the Form controller. The system property in 8.4.11 supports this reading: it maps "UI Controller Record Page" to … | `ch08-templates-controllers.md:1125` | 8.4.4 How a controller appears in the page `data` array |
| `V-0312` | One GitHub repository holds a generated workspace with 16 page properties. The notes do not say which wizard generated it. [GH] | `ch09-workspaces.md:286` | 9.3.2 App Engine Studio and Workspace Builder |
| `V-0321` | One route had an empty parent. One had a parent sys_id that no `sys_ux_macroponent` row has. Neither added a tab. So a route with a missing parent shows nothing. Why the … | `ch09-workspaces.md:1670` | 9.6.10 Contextual side panel |
| `V-0358` | Deeper tables have 30 and 40. Test UIBT-126 confirms the rule on insert: the platform stored 0 (`global`), 10 (`task`), 20 (`incident`) and 50 (`cmdb_ci_server`). A row … | `ch10-actions.md:1180` | 10.9.4 `sys_ux_form_action` |
| `V-0360` | A `task` layout got 20 and an `incident` layout got 30. A later PATCH of `use_layout_items_only` does not change the value. [TEST] The stock rows with other values, such … | `ch10-actions.md:1236` | 10.9.5 `sys_ux_form_action_layout` |
| `V-0361` | - No post states the cause in one sentence. Our reading: a shipped layout row for Case now also applies to tables that extend Case. | `ch10-actions.md:1246`; `ch16-lifecycle.md:2598` | 10.9.5 `sys_ux_form_action_layout`; 16.9.11 What the community reports |
| `V-0386` | - The rule behind `sys_ux_form_action_layout.specificity`. ANSWERED for an insert by test UIBT-126 [TEST]: ten times (table depth + 1). A `task` layout got 20 and an … | `ch10-actions.md:2610` | 10.19 Open points |
| `V-0387` | - Why 4 action rows point to `sys_ui_interaction` sys_ids that have no row on the instance. (Context: A `task` layout got 20 and an `incident` layout got 30. The stock … | `ch10-actions.md:2611` | 10.19 Open points |
| `V-0393` | These three rows belong to the store apps `sn_upgrade_mgmt` and `sn_notif_dashboard`. They still have `page` = Unified Navigation App. The values look like builder … | `ch11-next-experience.md:391` | 11.4.3 Chrome properties from other scopes |
| `V-0398` | The hint of `karuna_route` reads: "Path to this module's Karuna replacement experience, offered alongside the module's own link. Clients that render Karuna experiences … | `ch11-next-experience.md:804` | 11.9.4 The All menu: `sys_app_application` and `sys_app_modu |
| `V-0426` | [PDI] So the same keys start the same action in two components. Each component has its own definition row. The applicability row lets the second component reuse the keys … | `ch11-next-experience.md:2965` | 11.16.4 `sys_ux_keyboard_shortcut_applicability` and `sys_ux |
| `V-0439` | No handler for it is in the repository. What handles it is not sure. (Context: The customer 360 sample sends `PREVIEW_RECORD` with the payload `{table: 'sys_user',` … | `ch12-custom-components.md:540` | 12.4.5 Actions, dispatch and action handlers |
| `V-0477` | The deploy reports success and the component renders, but the properties of `now-ui.json` are missing in UI Builder.: [TEST] The step "clear it after a new deploy" was … | `ch12-custom-components.md:2077` | 12.7.13 Known problems |
| `V-0485` | `admin` passes in both kinds of session. [TEST] The browser call also set the current application of the user to the new application, "UIBM S3". [TEST] This is the same … | `ch12-custom-components.md:2702` | 12.7.19 Round 6 of the test: the ACLs that make the role-onl |
| `V-0497` | One forum post of 2026 does not fit this statement. Its deploy tried to create `sys_ux_lib_component_prop` rows, and the instance refused the create (section 12.7.13). … | `ch12-custom-components.md:3354` | 12.8.14 Three more tables of the component family |
| `V-0503` | The speaker guessed that authors would write components in the platform. That is a guess, not a fact. | `ch12-custom-components.md:3811` | 12.13 Limits |
| `V-0506` | 23: So the `snc` tool is not at fault, and an administrator must create the scope first (section 12.7.19). [TEST] Why the platform refuses the REST session is not known. | `ch12-custom-components.md:3928`; `ch15-security.md:1767` | 12.16 Open questions; 15.14 Scope, protection policy and domain |
| `V-0507` | One part stays open: why the platform refuses the REST session. (Context: An administrator must create the scope first (section 12.7.19).) | `ch12-custom-components.md:3938` | 12.16 Open questions |
| `V-0530` | These tables are not `sys_ux_*` tables. So this is another framework. It is not UI Builder. We do not know which ServiceNow tool writes these tables on an instance. We … | `ch13-fluent-sdk.md:3228` | 13.17.2 The `AiuxPlugin` and the `sys_aix_*` tables |
| `V-0541` | The Fluent application has `source` = `global`. [TEST] The Share application and the GitLab application have `source` = their own `sys_id`. [SHARE] [GH] The cause is not … | `ch14-scopes.md:189` | 14.3.3 Case B: a named application in global scope |
| `V-0542` | The `sys_app` row has `sys_created_on` = 2025-12-05. [GH] So the records are three days older than the application row. The author may have built the experience in … | `ch14-scopes.md:198` | 14.3.3 Case B: a named application in global scope |
| `V-0543` | That reading would explain `sys_package` = `global`. | `ch14-scopes.md:198` | 14.3.3 Case B: a named application in global scope |
| `V-0545` | One limit applies. The ACL row is from 2025-12-02, and the application row is from 2025-12-05. [GH] So UI Builder may have written the ACL while Global was selected. | `ch14-scopes.md:520` | 14.5.2 The route ACL rule |
| `V-0561` | For case B, prefer `sys_package` = the application `sys_id`. The Fluent test and CodeNow use that value. [TEST] [SHARE] The `global` value comes from one repository … | `ch14-scopes.md:1346` | 14.16 What a record writer must set per case |
| `V-0567` | - Why one case B repository has `sys_package` = `global` on every record. A move of the records from Global is one reading. | `ch14-scopes.md:1365` | Case B |
| `V-0569` | - Why `sys_app.source` is `global` in the Fluent application and a `sys_id` in the Share and GitLab applications. | `ch14-scopes.md:1372` | Case B |
| `V-0583` | All steps are [PDI]. The insert in step 6 goes through `global.BuilderToolkitAPIGlobal.createGlobalRecord`. That script include is protected, so its script was not read. | `ch15-security.md:403` | 15.4.2 `ux_route` ACLs |
| `V-0643` | - `sys_scope_delete` was left empty in the file and stayed empty. Its meaning is still open. (Context: A generator that deletes rows meets the same history rule as for … | `ch16-lifecycle.md:1607` | 16.7.2 Deleted records in source control |
| `V-0661` | The second row of an app holds almost only "Unchanged" log rows. We do not know why the installer loads 15 apps twice. | `ch16-lifecycle.md:2166` | 16.9.8 What the update of UI Builder 30.0.31 to 30.1.12 did  |
| `V-0663` | [PDI] The installer loads the file again, and the content is the same. So count rows with `changed` = true, not rows with the label "Updated". We could not prove what … | `ch16-lifecycle.md:2232` | 16.9.8 What the update of UI Builder 30.0.31 to 30.1.12 did  |
| `V-0674` | 21: [TEST] (16.9.15) | `ch16-lifecycle.md:2682` | 16.9.12 A check list for after an upgrade |
| `V-0679` | Why did one update write two `application` history rows for one app, and log rows with the `plugin` of another app? How does the platform set `change_type`?: Open | `ch16-lifecycle.md:2706` | 16.9.13 Open tests |
| `V-0687` | - Both different rows have `change_type` = `no_code`, although the `script` field differs. We do not know how the platform sets this field. | `ch16-lifecycle.md:3012` | 16.9.15 The second upgrade test: skipped and different |
| `V-0693` | **Two odd things.** We only report them. [TEST] Their cause is not known. (Context: So the "Resolve Conflicts" form of a page with a real difference in `composition` is … | `ch16-lifecycle.md:3106` | 16.9.15 The second upgrade test: skipped and different |
| `V-0746` | 27: PARTLY ANSWERED [TEST]: no. An imported `sys_metadata_delete` row deletes nothing. Only a `sys_update_xml` row with `action` = `DELETE` deletes (test UIBT-131, … | `ch16-lifecycle.md:4847` | 16.21 Open questions |
| `V-0756` | 39: Seen, not explained (16.9.15). | `ch16-lifecycle.md:4859` | 16.21 Open questions |
| `V-0761` | 44: Cause not known. | `ch16-lifecycle.md:4864` | 16.21 Open questions |
| `V-0931` | F-WSP-170 / Model: Form, contextual side bar: `form_position` is a string with three choices and no default. A row of another model holds nothing or `contexual_sidebar`, … | `ch17c-features-workspace.md:384` | One row for each action model |
| `V-0993` | 3. Two script includes are protected and were not read: `global.BuilderToolkitAPIGlobal` and `global.UXStarterExperiencePostOperation`. | `ch18-transpiler.md:2346` | 18.8.2 The 57 business rules read in UIBT-136 |
| `V-1034` | 84. What do `sys_ux_app_config.default_route_type` and `prefetch_limits` do? Both are stored and sent to the client, and showed no effect (test UIBT-138). | `ch18-transpiler.md:2993` | 18.12 Open questions |

### ServiceNow internal code that is not readable on the instance. Needs a vendor answer.

54 items, 55 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0015` | The notes did not open the `snc` program, so the exact hand-over from `snc` to the Node.js code is not confirmed. | `ch01-names.md:316` | 1.3.6 Now CLI, ServiceNow CLI and the ui-component extension |
| `V-0044` | The notes do not show how a developer writes these records. (Context: It is not an API that you call in a Fluent source file. [SDK]) | `ch01-names.md:1231` | 1.11.1 The `sys_aix_*` tables |
| `V-0058` | 6b: The notes did not open the `snc` program. | `ch01-names.md:1366` | 1.15 Open questions |
| `V-0095` | So an empty Roles field does not mean "no ACL". On one of the three (Portal App Shell) the platform then set `advanced` = `true` on the ACL, with a script that tests for … | `ch03-experience-tables.md:256` | What the create dialog writes |
| `V-0111` | [TEST] So the help text of `order` ("Lower values are processed first") does not decide the winner. The scope does not decide it. The likely cause is a read in sys_id … | `ch03-experience-tables.md:1655` | Two rows with one name |
| `V-0113` | So the Fluent SDK stores an app configuration sys_id under a name that points to an audience. What the platform does with the value is not known. | `ch03-experience-tables.md:1852` | The `*ConfigId` properties and other pointers |
| `V-0116` | So the platform does not enforce this schema on save. Treat the schema as a list of key names and types from 2020. Copy the real shape from a value that UI Builder … | `ch03-experience-tables.md:2010` | The schema record for `chrome_header` |
| `V-0130` | 26: Test UIBT-63 saw it, and one stock experience shows the same. No record gives the reason. | `ch03-experience-tables.md:3334` | 3.21 Open questions |
| `V-0149` | [PDI] The code of UI Builder names the pages List, Record and New record as one constant list. So these are the platform's own pages. [PDI] What the editor does with the … | `ch04-macroponent.md:1453` | 4.4.14 scratchPad |
| `V-0197` | So the writer of `_2` is not the business rule, not the Table API, not the form and not a commit. It is still not known. | `ch05-data.md:303` | 5.3.3 Business rules on `sys_ux_data_broker` |
| `V-0252` | The fields are `required_sys_props`, `required_translation_keys`, `required_user_prefs` and `suspend_on_view_change`. The notes did not trace the code that copies each … | `ch07-components.md:513` | 7.2.8 From `now-ui.json` to records |
| `V-0266` | It has 103 props, among them `dataSources`, `metrics` and `groupBy`. [PDI] `chartSize` is different. No `sys_ux_macroponent.props` field on the instance declares it. … | `ch07-components.md:1346` | 7.4.12 Data visualization, filters and dashboards |
| `V-0273` | So by reference, no rule covers the newer Contextual sidebar. [PDI] Tabs and the newer Contextual sidebar share one `root_component`, with the tag `now-uxf-tab-set`. If … | `ch07-components.md:1994` | The 18 rules |
| `V-0308` | The List steps match List controller operations such as `LIST_CTRL#SET_QUERY` and `LIST_CTRL#GROUP_BY_COLUMN`. That explains why a Form interaction needs a form … | `ch08-templates-controllers.md:2478` | 8.8.2 The tables |
| `V-0309` | [PDI] So on this instance the field does not hold UI interaction links. A page that calls a UI interaction stores an event-mapping target of type `INTERACTION` with … | `ch08-templates-controllers.md:2495` | 8.8.3 Where a UI interaction is used |
| `V-0310` | - **A component deploy can also write presets.** Version 30.2.0 of the package names `sys_ux_component_preset` and `sys_ux_client_script` among its tables. [NPM] Which … | `ch08-templates-controllers.md:2539` | 8.9 Points for a transpiler |
| `V-0318` | `route`: No state binding in `composition` or `data`. Use not known. | `ch09-workspaces.md:815` | 9.4.10 Inside the shell macroponent |
| `V-0329` | The notes do not show how the Next Experience frame finds the "Unified Navigation" configuration row. | `ch09-workspaces.md:2434` | 9.10.7 Banner announcements |
| `V-0359` | A new `incident` layout got 8: the same 5 plus "Create incident task", "Create outage" and "Close Incident". The instance has 13 active layout items on `global` and 21 … | `ch10-actions.md:1234` | 10.9.5 `sys_ux_form_action_layout` |
| `V-0402` | Its scope is `polaris_app_shell`. Its fields are `status` (choices `ready_to_install`, `ready_to_update`) and `status_count`. It has 2 rows: "Ready to update" 175 and … | `ch11-next-experience.md:963` | 11.9.10 `polaris_app_shell_app_counts` |
| `V-0422` | Its resolver is not a row. The field names `url` and `target` fit `glide.banner.image.url` and `glide.banner.image.url_target`. No row proves that link. | `ch11-next-experience.md:2833` | 11.15 Branding |
| `V-0423` | The `action_key` is a name inside the code of the component. So a record alone probably cannot add a new action to a component. It can start an action that the component … | `ch11-next-experience.md:2871` | 11.16.2 `sys_ux_keyboard_shortcut_definition` |
| `V-0424` | `TRIGGER_ACTION` is the generic action of the Action bar component. The payload key `actionName` names the action to run. The three values above look like names of … | `ch11-next-experience.md:2889` | 11.16.2 `sys_ux_keyboard_shortcut_definition` |
| `V-0429` | We found no page property that tells the shell to use the "Unified Navigation" config row. (Context: … second row has a `link_url` that starts … | `ch11-next-experience.md:3116` | 11.17 Banner announcements in the shell |
| `V-0473` | Its error text names the "Ux Development plugin". It looks like an internal path, not the public deploy. | `ch12-custom-components.md:1911` | 12.7.9 What deploy does |
| `V-0525` | `scripts/polaris_theme_refresh_observer.js`: By its name, a script for theme changes. We do not know its behaviour. | `ch13-fluent-sdk.md:2711` | 13.13.1 `<sdk:now-ux-globals>` |
| `V-0547` | [PDI] The other 68 have a prefix that names another scope. [PDI] For example, `global.Data Driven Tabs` sits in scope `now_uxf_tab_set`. [PDI] Three of 216 client script … | `ch14-scopes.md:558` | 14.6.2 api_name details |
| `V-0578` | The two other ACLs stayed plain, also 6 minutes later. Why only one changed is not known. (Context: [VID O9wzfnGujvY 8:05] Test UIBT-09 saw both parts on dev435256 … | `ch15-security.md:135` | 15.3.1 The Roles field in the create dialog |
| `V-0610` | App Immutables processor: Cached application data. The exact content is not confirmed. | `ch16-lifecycle.md:223` | 16.2.6 `sys_ux_libuxf_endpoint`: the endpoint list of the fr |
| `V-0611` | The topic column is our reading of the names. (Context: The `http_method` values in this table come from the rows on the PDI. [PDI]) | `ch16-lifecycle.md:229` | 16.2.6 `sys_ux_libuxf_endpoint`: the endpoint list of the fr |
| `V-0625` | - Why those 28 rows and the 6 shared rows hold `/` is not known. (Context: - On the instance, 419 `sys_ux_page_property` rows hold `global` and 28 hold `/`. [PDI]) | `ch16-lifecycle.md:782,3486` | 16.4.5 The payload; 16.12.2 What the instance shows |
| `V-0627` | **The formula of `payload_hash`** is still not known. (Context: - The platform stored the cut text as it was. The runtime showed "No content available." The editor … | `ch16-lifecycle.md:941` | 16.4.9 What our import tests prove |
| `V-0700` | The direction of `order` is still not proven. One fact speaks against "low first": the workers of order 100 to 400 call `self.handleFallbackResponse` at load, and the … | `ch16-lifecycle.md:3393` | 16.11.4 Managed service workers |
| `V-0708` | - The loop over the nodes is client code. It was not read. (Context: On 1 rule it is the `sys_ux_controller` row "Form". On 1 rule it is the text `earlyEvalId`. 21 rules … | `ch16-lifecycle.md:3806` | 16.14.1 Tools inside UI Builder |
| `V-0709` | - The grammar of `tests` is now read from all 46 values (see the table below). [PDI] The engine is client code, so types that no rule uses are not known. | `ch16-lifecycle.md:3807` | 16.14.1 Tools inside UI Builder |
| `V-0715` | Other stored items may play a part at run time. These links are not confirmed. (Context: The row was the first row of `sys_ux_screen_attrs` on the instance. It is in the … | `ch16-lifecycle.md:4104` | 16.15.2 Performance settings in UI Builder |
| `V-0743` | 18: The dictionary default of this field is `global`. The default on `sys_ux_screen` is `/`. [PDI] PARTLY ANSWERED [TEST]: a commit of a payload with no … | `ch16-lifecycle.md:4838` | 16.21 Open questions |
| `V-0748` | 29: PARTLY ANSWERED [PDI] (UIBT-136, 16.11.4): what each worker caches is read. The direction of `order` and the effect of `universal` = `true` are not proven. | `ch16-lifecycle.md:4849` | 16.21 Open questions |
| `V-0749` | 30: PARTLY ANSWERED [PDI] (UIBT-136, 16.14.1): `target_id` is read on all 61 rules, and the grammar of all 46 `tests` values is listed. Types that no rule uses are not … | `ch16-lifecycle.md:4850` | 16.21 Open questions |
| `V-0788` | [TEST] It does not hold for the template Dashboards: that copy made one relay event row, `NAV_ITEM_SELECTED_RELAY_<new macroponent sys_id>`. Two event names in the list … | `ch17a-features-experience.md:632` | 6.2 A template copy in a public repository |
| `V-0798` | F-VAR-030 / Scope, protection policy and last change: Test UIBS-15: the header showed Global, None and the time of the last update of the screen row; the time changed to … | `ch17a-features-experience.md:735` | 8. Variants |
| `V-0921` | F-WSP-426 / Fuzzy record count: . Keys other than `default` are not yet observed | `ch17c-features-workspace.md:273` | 17c.4 Lists, list menu, categories and "My lists" |
| `V-0938` | F-WSP-304 / Banner in the shell: `sys_ux_banner_announcement_config` row `36aefd8153223010f296ddeeff7b12e9`. `sys_ux_m2m_banner_announcement`. How the shell finds this … | `ch17c-features-workspace.md:591` | 17c.11 Unified Navigation |
| `V-0946` | F-WSP-351 / Set up the command-line tool: The documents list three sign-in methods for a profile: basic, OAuth, and OAuth with multi-factor authentication. The package … | `ch17c-features-workspace.md:681` | 17c.13 Custom components |
| `V-0950` | F-WSP-409 / ATF marker on an experience: So the row marks a separate copy of the Unified Navigation shell for the Automated Test Framework. No stored script reads … | `ch17c-features-workspace.md:761` | 17c.15 Automated Test Framework and debugging |
| `V-0964` | The rule writes `<scope>.<name>` with no number, so the second row would get the same value. A commit does not run the rule. So a file can hold two brokers with an empty … | `ch18-transpiler.md:1864` | 18.7.4 `api_name` |
| `V-0969` | The same pattern showed in test UIBT-104: of two experiences on one path, the row with the higher sys_id took the URL. The likely cause is a read in sys_id order, where … | `ch18-transpiler.md:2046` | 18.7.9 The direction of `order` |
| `V-0972` | The validator reported one of the four faults: the missing form factor. It stopped no save. [TEST] So a form save with no message does not prove that `composition` is … | `ch18-transpiler.md:2240` | 18.8 Business rules that fill fields |
| `V-0997` | One more fact about `payload_hash` comes from our own generator. We computed the Java `String.hashCode` of a real payload from a Share file. The result was `601936097`. … | `ch18-transpiler.md:2538` | 18.9.5 The smallest wrapper seen |
| `V-1001` | It never stopped the save. `UxFrameworkScriptables` has no `sys_script_include` row, so nobody can read the checks on the instance. [PDI] The full list of checks is … | `ch18-transpiler.md:2871` | 18.12 Open questions |
| `V-1003` | Test: B1-04. **PARTLY ANSWERED [TEST]** (section 18.2.1): None of the three fields is needed. The platform accepts and keeps a wrong `payload_hash`. The formula is still … | `ch18-transpiler.md:2875` | 18.12 Open questions |
| `V-1008` | 53. Why is a Workspace App Shell experience with an empty `parent_app` still served inside the Unified Navigation frame? Test UIBT-63 saw it. | `ch18-transpiler.md:2950` | 18.12 Open questions |
| `V-1020` | 66. What writes the `_2` ending of a data broker `api_name`? It is not the business rule, the Table API, the form or a commit (test UIBT-108). | `ch18-transpiler.md:2972` | 18.12 Open questions |
| `V-1021` | 67. Why does one refresh go to `/api/now/uxf/databroker/exec` and another to `/api/now/v1/batch`? Test UIBT-111 saw both. | `ch18-transpiler.md:2973` | 18.12 Open questions |

### The video itself: watch it again, or ask the speaker. The claim is a spoken detail.

36 items, 36 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0012` | The speaker does not give the exact property name. (Context: One speaker says a search for "seismic email client" finds a property for the classic email client. [VID … | `ch01-names.md:201` | 1.3.3 Seismic |
| `V-0040` | The time stamps for these three rows are therefore not certain. (Context: The notes give three videos for "stage 3.0", "visual data binding" and "L1" as one group.) | `ch01-names.md:1142` | 1.10.6 Informal names from ServiceNow speakers |
| `V-0094` | One video types a third key for "forgot password"; the captions do not show the exact key. [VID i6YusOVasao 4:00] | `ch03-experience-tables.md:216` | Notes on each field |
| `V-0132` | [PDI] The nearest module is "UX Component Definitions", with the filter `category=component^ORcategory=`. A third module, "App Shell UIs", lists the rows with … | `ch04-macroponent.md:67` | 4.1.2 How to open the record |
| `V-0211` | One speaker reports that the data is sometimes not ready in the success event. He gives no cause. (Context: A success handler runs each time the data resource runs, for … | `ch05-data.md:2201` | 5.8.3 The events of a data resource |
| `V-0222` | - One speaker says the docs describe a synchronous way to set state. The speaker could not make it work. The notes do not name the API. [VID Pp3uUdTHtQ0 31:20] | `ch06-scripts-events.md:195` | 6.2.7 Behaviour that affects tests |
| `V-0244` | The body of the video's own script "Apply PAR filters" is still not a source. (Context: ```) | `ch06-scripts-events.md:3134` | 6.19.8 Filter, script, then refresh |
| `V-0284` | [VID Y8gfGxmj-zM 238:07] (Context: ```) | `ch07-components.md:2631` | 7.12.1 What the builder does |
| `V-0287` | [VID 42ZmioVMfzA 41:00] (Context: ```) | `ch07-components.md:2896` | 7.13.2 The `items` key |
| `V-0317` | The author adds a content record and chooses "Next Experience". The notification then shows under the bell in the header and links to the record. [VID jK1PO0mlar4 14:30] … | `ch09-workspaces.md:714` | 9.4.7 Other shell properties |
| `V-0322` | The legacy Agent Workspace stores side panel tabs as records. One video shows the fields Name, Implemented as, UI component, Icon, Table, Workspace, View and Component … | `ch09-workspaces.md:1720` | 9.6.10 Contextual side panel |
| `V-0335` | The second has the value `false`. Its description is "Enable use of User Criteria records instead of Roles fields for UX Framework variants." That fits what the second … | `ch09-workspaces.md:2727` | 9.13.3 Search, menu and banners |
| `V-0356` | All 12 have 0 `sys_ux_addon_event_mapping` rows. [PDI] The other 18 are `uxf_client_action` rows. 15 have 1 to 5 mappings. 3 have none, one of them in the scope … | `ch10-actions.md:1060` | 10.8.8 Out-of-box actions with no mapping |
| `V-0365` | [PDI] Examples: "Reopen" calls `g_form.reload(); g_form.addInfoMessage(responseObj.message);`. "Merge with similar licenses" calls `g_form.addInfoMessage('License` … | `ch10-actions.md:1522` | 10.10.2 Workspace client code |
| `V-0435` | A video also names a `transformState` key. The line as typed in that video is not sure. [VID kr-9imEmOpo 18:04] | `ch12-custom-components.md:345` | 12.4.1 Config keys |
| `V-0448` | One video says there are three type values for a manifest. The sources name only two. [VID YO-mKqtfmQA 7:24] | `ch12-custom-components.md:984` | 12.5.3 The uiBuilder block |
| `V-0452` | The sources do not show the key name. (Context: The speaker says to turn that on for every label and help text that users see. [VID ak2cGXClaJ0 23:44]) | `ch12-custom-components.md:1084` | 12.5.4 The properties list |
| `V-0453` | The component level has the key `requiredTranslationKeys`. Whether the speaker means that key is not sure. [NPM] | `ch12-custom-components.md:1086` | 12.5.4 The properties list |
| `V-0469` | One video uses `snc configure profile set --profile <name>` because the default profile failed. [VID QjUk1HnZwp4 0:58] | `ch12-custom-components.md:1684` | 12.7.6 snc ui-component commands |
| `V-0498` | The answer was that a developer can use them through a CLI component. The answer was not exact. (Context: One speaker got a question about the libraries Shoelace and … | `ch12-custom-components.md:3580` | 12.11.1 Examples in the sources |
| `V-0580` | GRC roles heard as "corporate compliance manager" and "corporate compliance analyst": [VID MLkK8OM-DIA 3:58] | `ch15-security.md:277` | 15.3.4 Roles that open product workspaces |
| `V-0581` | Application with an `x_sn_` or `x_snc_` scope, all routes: [PDI] [GH] [SHARE] | `ch15-security.md:342` | 15.4.2 `ux_route` ACLs |
| `V-0594` | - A video description lists these audience condition types: role, group, "User Criteria (if using Adaptive Experiences)" and custom conditions. No other source confirms … | `ch15-security.md:1181` | 15.6.3 User criteria: include and exclude |
| `V-0595` | - The SOW setting for the Overview tab works by user criteria. It did not work in one demo. [VID w-TPY5-C0uw 53:10] | `ch15-security.md:1182` | 15.6.3 User criteria: include and exclude |
| `V-0599` | A component can hide itself with a script on its hidden property. One video gives this example. The digest marks it as not seen on screen. [VID MM24xvPPTD8 2:30] | `ch15-security.md:1559` | 15.8.2 Role data in the browser |
| `V-0652` | Its scope is `sn_ui_builder`, and a sister listing calls it "UI Builder (sn-ui-builder)". [DOC] Section 16.9.10, point 5, has the listing facts. The employee articles … | `ch16-lifecycle.md:1869` | 16.9.1 Two delivery channels |
| `V-0654` | Two changes that look small also make a record customer-owned. These come from digest notes, not from spoken words. | `ch16-lifecycle.md:1960` | 16.9.2 The ownership rule |
| `V-0655` | Pasting shipped code into an override of the Service Operations Workspace "Utils" client script include hides later store updates. This is an inference by a note writer. | `ch16-lifecycle.md:1965` | 16.9.2 The ownership rule |
| `V-0704` | - Another speaker believes theming by domain is not officially supported. (Context: - The theme and style forms show a Domain field with the value `global`. [VID … | `ch16-lifecycle.md:3497` | 16.12.3 What the videos add |
| `V-0725` | The direction of the subtraction is not confirmed. (Context: In the compare view "a positive number indicates degraded performance". [VID lEFDtAxnUQY 7:17]) | `ch16-lifecycle.md:4347` | 16.15.7 The Profiler |
| `V-0726` | The browser reduces the precision of timestamps. A system property raises it, but the speaker does not name it. | `ch16-lifecycle.md:4348` | 16.15.7 The Profiler |
| `V-0729` | One unverified report says the "List" component was not found on Zurich. (Context: \| The Quebec CLI did not create event records from `now-ui.json`. \| [VID fyBVjuAY1wo … | `ch16-lifecycle.md:4717` | 16.19.3 Run-time problems |
| `V-0778` | F-SET-010 / Page collections on the overview: Not seen on our screenshot. Test UIBS-16: the overview of one Workspace App Shell experience has the block "Pages" only, … | `ch17a-features-experience.md:411` | 5. Experience overview and experience settings |
| `V-0814` | It also wrote `sys_ux_macroponent.required_translations` = `[ {"message": "Managers View", "comment": ""} ]`. The video does not say whether the author picked the tag … | `ch17b-features-editor.md:190` | 17b.4 Add, rename, move, duplicate and delete |
| `V-0920` | F-WSP-426 / Fuzzy record count: It belongs to Service Operations Workspace. Test UIBT-137 wrote `{"default":5}` on a test workspace. No effect was seen: the stock List … | `ch17c-features-workspace.md:273` | 17c.4 Lists, list menu, categories and "My lists" |
| `V-0945` | F-WSP-434 / Header logo for one experience by records (older path): The source shows no table names. By the labels, the rows are the same as in F-WSP-327 and F-WSP-329 | `ch17c-features-workspace.md:667` | 17c.12 Theming |

### Not a claim. The line explains the UNSURE tag or sums up other items.

32 items, 32 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0001` | The tags for our own work are not sources, but they show the weight of each kind of evidence: [TEST] 3921, [PDI] 5841, | `appD-sources.md:37` | Summary |
| `V-0002` |  | `ch00-front.md:69` | The evidence tags |
| `V-0003` | - Behaviour that needs a write test stays (Context: - Checkers verified a sample of claims in each chapter. They did not verify every sentence.) | `ch00-front.md:104` | Limits |
| `V-0008` |  | `ch01-names.md:38` | Evidence tags in this chapter |
| `V-0017` | `sys_app_module.karuna_route`: [PDI] | `ch01-names.md:545` | 1.4.6 Unified Navigation |
| `V-0029` | Theme Builder: [DOC] [VID svsT5rco43Q 23:31] | `ch01-names.md:919` | 1.8 The builder tools around UI Builder |
| `V-0033` | Portal App Shell: [DOC] | `ch01-names.md:1037` | 1.10.2 App shell |
| `V-0036` | "stage 3.0": [VID m0IgJA-F8ew 18:29] | `ch01-names.md:1133` | 1.10.6 Informal names from ServiceNow speakers |
| `V-0037` | "visual data binding": [VID m0IgJA-F8ew 18:29] | `ch01-names.md:1135` | 1.10.6 Informal names from ServiceNow speakers |
| `V-0038` | "L1": [VID OwlxigbrcMU 27:17] | `ch01-names.md:1136` | 1.10.6 Informal names from ServiceNow speakers |
| `V-0039` | "UXR blank app shell": [VID IWpuwOT2IMk 4:37] | `ch01-names.md:1139` | 1.10.6 Informal names from ServiceNow speakers |
| `V-0041` | "BYOUI Files": [GH] | `ch01-names.md:1167` | 1.10.8 Neighbour products with their own names |
| `V-0180` | Each rule names its evidence. A rule with (Context: ## 4.17 Rules a generator must follow) | `ch04-macroponent.md:3926` | 4.17 Rules a generator must follow |
| `V-0246` | Open points, all (Context: - Platform event sys_ids are stable across the sources: the same ids appear on the instance, in the GitHub apps and in the Share files. [PDI] … | `ch06-scripts-events.md:3162` | 6.20 Points a transpiler must get right |
| `V-0342` | Counts marked [PDI] come from the instance dev435256. This chapter marks runtime behaviour (Context: The action bar is the row of buttons at the top of a workspace form. … | `ch10-actions.md:11` | Chapter 10. Declarative actions and UX actions |
| `V-0462` | Two points stay open. (Context: In version 30.2.0, the commands `login` and `logout` only print a deprecation message (section 12.7.4). [NPM]) | `ch12-custom-components.md:1398` | 12.7.1 One tool with two ways to start it |
| `V-0493` | This table joins the two. Rows with (Context: The QuizNow repository has the manifest and the deployed records side by side. [GH]) | `ch12-custom-components.md:3188` | 12.8.11 From now-ui.json to records |
| `V-0496` | The rule has limits in this book. (Context: The test proved the first result with two deploys (section 12.7.14). [TEST]) | `ch12-custom-components.md:3304` | 12.8.13 Record ids: the md5 rule |
| `V-0691` | The limits are these. (Context: - The two presets that we customized were skipped like any other record. They are "skipped and not different".) | `ch16-lifecycle.md:3092` | 16.9.15 The second upgrade test: skipped and different |
| `V-0763` | The text "not yet observed (Context: \| Evidence \| The source of the row. \|) | `ch17a-features-experience.md:20` | 1.1 How to read a row |
| `V-0764` |  | `ch17a-features-experience.md:51` | 1.3 Evidence tags |
| `V-0809` | - **Records and JSON that result**: the table, the field and the JSON keys that change. A result that no source shows is written as "not yet observed | `ch17b-features-editor.md:32` | 17b.1.2 Columns |
| `V-0898` | When no source shows the records, the cell says "not yet observed (Context: \| Evidence \| The evidence tags. \|) | `ch17c-features-workspace.md:59` | Columns |
| `V-0899` |  | `ch17c-features-workspace.md:75` | Evidence tags |
| `V-0951` | Other rows mix video evidence with instance or document evidence. In those rows, a cell that says "not yet observed | `ch17c-features-workspace.md:825` | 17c.16 Features seen only in videos, not yet verified |
| `V-0952` | **What these tests did not cover.** Later tests closed the first and the third point. The other points are still | `ch18-transpiler.md:229` | 18.2.1 Import tests: what is now proven |
| `V-0998` | Still open after this read: (Context: [SHARE] [PDI] A local row has the reverse: `update_set` filled and `remote_update_set` empty (2,552 of 2,552 rows). [PDI]) | `ch18-transpiler.md:2606` | 18.9.8 What an export writes, read from the recorded rows |
| `V-1047` | (Context: 98. Does an emoji survive a Save in UI Builder? The Table API path, the editor stage and the runtime are fine (test UIBW-09).) | `ch18-transpiler.md:3008` | 18.12 Open questions |
| `V-1048` | The audience part and the "delete the default variant" part of B1-12 did not run either. (Context: \| Critic 12 \| B1-12, UIBT-08 \| UIBM IT 12A to 12H \|) | `ch18-transpiler.md:3238` | 18.13.4 Batch 1: the 20 follow-up tests |
| `V-1050` | The file `tests/uibt/UNSURE-BACKLOG.md` lists every ` (Context: ### 18.13.12 The backlog of open points) | `ch18-transpiler.md:3445` | 18.13.12 The backlog of open points |
| `V-1051` | ` tag of this book. It was made on 2026-11-28 from the chapter files. No test ran for it. A tag is one ` | `ch18-transpiler.md:3445` | 18.13.12 The backlog of open points |
| `V-1052` | A read of a row or a script shows what is stored. It does not show a run. So a point that asks what the browser shows is "partly" or "no" here. These points stay open: | `ch18-transpiler.md:3597` | 18.13.12 The backlog of open points |

### Release notes that name the release of a change.

13 items, 13 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0016` | The notes did not check older release notes for Coral, so the first release is not certain. (Context: A video also says the Coral theme is new in Zurich. [VID … | `ch01-names.md:393` | 1.4.4 Polaris, meaning 2: the theme |
| `V-0028` | - So the base version has the form `<family>.0.x`. It comes with the family upgrade, not from the Store. This is why the Store history starts at 26.1.66. The pattern is … | `ch01-names.md:870` | 1.7.3 UI Builder as a Store application |
| `V-0122` | [GH] Its fields are `claim_owner_scope`, `claim_timestamp`, `metadata_update_name`, `previous_claim_app_version`, `previous_claim_name` and `previous_claim_scope`. [GH] … | `ch03-experience-tables.md:2877` | The update XML form |
| `V-0217` | We do not know which release changed the pattern. (Context: `now_default` is the `queryId` of the default breakpoint. Both rows have `type` `transform`, `target` … | `ch05-data.md:2813` | 5.11.3 How the page stores a script |
| `V-0250` | All rows in this table come from Share update sets and community repositories. [SHARE] [GH] No source states which release changed the storage. | `ch07-components.md:263` | 7.2.5 `sys_ux_lib_asset` and `sys_ux_lib_component_m2m_asset |
| `V-0486` | No source states which release made the change. (Context: The newer set keeps the code in `sys_ux_lib_asset.content`. [SHARE]) | `ch12-custom-components.md:2759` | 12.8.1 Overview |
| `V-0487` | One repository has file names for both tables. Whether both can exist for one component is not sure. [GH] | `ch12-custom-components.md:2760` | 12.8.1 Overview |
| `V-0488` | So the asset-only set exists by version 27.4.1 at the latest. The exact version is not known. (Context: - The test deploy with version 30.2.0 wrote assets only. It wrote … | `ch12-custom-components.md:2768` | 12.8.1 Overview |
| `V-0555` | [GH] In that case B application, `previous_claim_scope` holds the application `sys_id`, not the text `global`. [GH] The Cafeteria Management files from 2024 have no … | `ch14-scopes.md:829` | 14.9.3 Update set XML for each case |
| `V-0577` | - Which release adds the `sys_claim` element to repository files. (Context: It does not use the four steps of "Update Ux Route ACLs". Section 15.4.2 has the detail.) | `ch14-scopes.md:1404` | All cases |
| `V-0644` | The release that adds these parts is not known. (Context: One `claim_timestamp` value is the hexadecimal text `19aeeff90a30000001`. [GH]) | `ch16-lifecycle.md:1616` | 16.7.2 Deleted records in source control |
| `V-0695` | One names Xanadu. [VID m8g-rq7ycQs 17:43] One names the fourth store release of 2024. [VID 0BHBzarHrT8 18:22] One names Yokohama. [VID nJF6zyjL0M0 39:25] A second list … | `ch16-lifecycle.md:3250` | 16.10.2 Concurrent editing |
| `V-0963` | `sys_claim`: The platform writes it. All 31 records of one late-2025 app carry it. The release that added it is not stated. | `ch18-transpiler.md:1770` | 18.6.8 Rows that a generator can skip |

### A desk read of the npm package or SDK source files. No instance needed.

13 items, 13 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0428` | In the npm package `@servicenow/cli` version 30.2.0, the template of the file `now-ui.json` has a part named `shortcuts`. The generator leaves that part out when it runs … | `ch11-next-experience.md:3061` | 11.16.6 Rules and related settings |
| `V-0433` | This project did not trace the full file list of a 30.2.0 `project` run. (Context: `example/element.js` is the same file in both templates. [NPM]) | `ch12-custom-components.md:180` | 12.3.1 Files |
| `V-0449` | This project did not read the list for version 30.2.0. (Context: The name `global.shared-page` is on dev435256 but not in the CLI list. [PDI] [NPM]) | `ch12-custom-components.md:992` | 12.5.3 The uiBuilder block |
| `V-0451` | No source gives a complete list of `fieldType` values. (Context: \| `table_name` \| Name of a table \| [GH] \|) | `ch12-custom-components.md:1033` | 12.5.4 The properties list |
| `V-0454` | A second rule set is in `@servicenow/component-schema-validation`. This project did not read it. (Context: Version 30.2.0 has the same shapes with slightly looser rules. … | `ch12-custom-components.md:1189` | 12.5.7 The manifest schema in the CLI package |
| `V-0463` | Which version made the change to one bundle is not known. (Context: They hold only build script tables and no templates. [NPM]) | `ch12-custom-components.md:1464` | 12.7.2 Versions and release tags |
| `V-0465` | This project did not list what the download holds. (Context: The test installed `snc` 1.1.3 with the macOS installer from the official GitHub release. [TEST]) | `ch12-custom-components.md:1501` | 12.7.3 Installing snc and the extension |
| `V-0466` | `now-cli login` is deprecated from this version, as read in the package. The exact first version is not known. [NPM] | `ch12-custom-components.md:1556` | 12.7.4 Login and where the password goes |
| `V-0517` | [SDK] We did not check this list for 4.14.3. (Context: ### 13.10.3 Typed and untyped tables) | `ch13-fluent-sdk.md:2220` | 13.10.3 Typed and untyped tables |
| `V-0519` | - The 4.13.3 type files hold a table `sysrule_view_workspace`. The 4.14.3 documents do not name it. The text is not in the 4.14.3 build code. So the SDK gives no help … | `ch13-fluent-sdk.md:2274` | 13.11 Classic layout records that a workspace reads |
| `V-0521` | `protectionPolicy`: The UI Page plugin does not list it. The mapping comes from the UI Macro plugin. | `ch13-fluent-sdk.md:2345` | 13.12.2 Properties |
| `V-0526` | The package `@servicenow/isomorphic-rollup` was not in our sources. So we do not know how it rewrites `<script src="./main.tsx">` to its final URL. | `ch13-fluent-sdk.md:2842` | 13.14.1 The client build |
| `V-0615` | The table describes version 24.0.1. We did not trace these cases in the 30.2.0 bundle. (Context: \| The row is only in the new build \| The deploy creates it. \| The … | `ch16-lifecycle.md:385` | 16.3.5 What an app install records |

### A recount or compare of files in `sources/`. No instance needed.

9 items, 9 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0091` | - All 23 names stand in Appendix A. [PDI] So the blog list names no table of these 23 that our dictionary read lacks. We did not compare the other 94 names. | `ch03-experience-tables.md:43` | 3.1 Scope of this chapter |
| `V-0134` | The chapter writer counted the instance dump from the files in `sources/instance`. No note file holds these counts, and the checker did not count them again. | `ch04-macroponent.md:363` | 4.3.1 Every type token seen |
| `V-0214` | The left column pairs each text form with a stored type. The pairing follows from the meaning of each type in our notes. The `@` texts for `record.acl`, `bare`, … | `ch05-data.md:2435` | 5.9.3 How the page stores a binding |
| `V-0219` | In one ServiceNow Share application, `predicate_bundle` and `order` are empty on the view configs. We did not trace how those view configs reach their definition. [SHARE] | `ch05-data.md:3001` | 5.13.5 View config bundles and view configs |
| `V-0349` | The sample below has the same form as the shipped scripts. Its field type `string` is in no record. (Context: \| Field `type` values \| `textarea`, `reference`, … | `ch10-actions.md:482` | 10.5.3 Client Script |
| `V-0490` | The values are likely the `sys_ux_lib_component` rows of those components. (Context: The QuizNow manifest lists 3 `innerComponents`. The counts match. [GH]) | `ch12-custom-components.md:2849` | 12.8.4 sys_ux_lib_source_script (UX Source Code), older set |
| `V-0512` | That page has the same 10 properties, the same 2 data resources, the same 8 top-level nodes and the same 46 nodes. [GH] So the SDK template is very likely a copy of that … | `ch13-fluent-sdk.md:950` | 13.4.9 The generated record page macroponent |
| `V-0635` | No source in the notes shows a UI Builder page that points to a `pa_dashboards` row. (Context: One shared app holds `sys_scope_privilege` rows for `pa_dashboards`, … | `ch16-lifecycle.md:1207` | 16.5.2 Present when a feature is used |
| `V-0823` | F-EDT-087 / Hide component with a fixed value: `isHidden` is a `JSON_LITERAL` with the value `true`. The sample count does not split the values | `ch17b-features-editor.md:267` | 17b.7 Component visibility |

## Class E: already settled, the tag is stale

Each group names the test that settles its items. The tags at these places can go. Some lines hold a second, open tag: remove only the tag of the settled sentence.

### Settled by UIBS-11. Sweep T1 read the shell that the dialog writes: section 18.5 has the table of the five shells.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0075` | [TEST] The tests did not record the full list of the dialog on dev435256. So the list rests on the documents and on videos. dev435256 has two records for the Portal app … | `ch02-architecture.md:351` | 2.8.2 Experience kinds by app shell |

### Settled by UIBT-109. Test UIBT-109 tested audiences, `order` and ties.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0124` | 1: PARTLY ANSWERED [TEST]: a matching condition ranks above `order`, and the lowest order wins inside each group. See section 3.12. Audiences are not tested. | `ch03-experience-tables.md:3309` | 3.21 Open questions |

### Settled by UIBT-119. Test UIBT-119 ran pages with extra and missing `required_translations` entries.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0183` | 67. When a property stops being a `TRANSLATION_LITERAL`, remove its message from `required_translations`, unless another value still uses it. [GH] | `ch04-macroponent.md:4050` | Rules added in the revision |

### Settled by UIBS-09. Sweep T1: the value comes from the select, not from the Save.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0190` | - Whether `"align"` in `propertyValues` of a Heading comes from the Save or from selecting the component. [TEST] | `ch04-macroponent.md:4173` | 4.18 Open questions |

### Settled by UIBT-110. Test UIBT-110 ran nine `api.emit` cases: the event row and its id in `dispatched_events` are both needed.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0245` | - `api.emit` needs the event in `dispatched_events`. [DOC] One platform script does not fit this rule (section 6.12.6). | `ch06-scripts-events.md:3156` | 6.20 Points a transpiler must get right |

### Settled by UIBS-16. Sweep T2: the item type is `extension_point` (section 7.13.4).

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0285` | Test B1-15 read both kinds as the builder writes them. [TEST] Both have `type` `template`. Only the child `REPEATER` node differs. Section 7.13.4 shows it. The notes … | `ch07-components.md:2877` | 7.13.2 The `items` key |

### Settled by UIBT-106, UIBT-112. Batch N opened case B and case C experiences as users without the admin role.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0572` | A user without the admin role needs `canvas_user` or one of three App Engine Studio roles to open it. The two `ux_route` ACLs named `*` decide (test UIBT-09, section … | `ch14-scopes.md:1383` | Case C |

### Settled by UIBT-131. Test UIBT-131: only a `sys_update_xml` row with `action` = `DELETE` deletes.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0732` | 21. Ship a delete in an update set as a `sys_update_xml` row with `action` = `DELETE`. Do not write a `sys_metadata_delete` row by hand. [SHARE] | `ch16-lifecycle.md:4766` | 16.20 Rules for a transpiler |

### Settled by UIBT-112, UIBT-F3. The cause is known: the Roles label reads the ACL once, and the ACL pair comes 8 to 11 seconds later; in an `x_` scope the label reads another name.

1 items, 1 tags.

| Item | Statement | Places | Section |
|---|---|---|---|
| `V-0949` | F-WSP-393 / `Acl()` for a route: Query `sys_security_acl` with `name=now.<path>.*`. Test UIBT-80 used `name: 'x.906694.uibm-t80.*'` with `roles: ['canvas_user']` in an … | `ch17c-features-workspace.md:736` | 17c.14 Fluent SDK 4.14.3 |

## Summary

| Class | Tags, first backlog | Tags now | Distinct items, first backlog | Distinct items now |
|---|---|---|---|---|
| A | 628 | 446 | 473 | 357 |
| B | 334 | 252 | 292 | 228 |
| C | 65 | 108 | 45 | 81 |
| D | 306 | 388 | 302 | 382 |
| E | 18 | 9 | 14 | 9 |
| Total | 1351 | 1203 | 1126 | 1057 |

Notes on the table:

- Class A fell by 182 tags and class B by 82. The tests of 2026-11-28 removed more than that, but the folds also wrote new tags for the parts that a test did not reach.
- Classes C and D grew. The upgrade tests and the web search added points that need another release, a vendor change or a vendor answer.
- Class E is small. The folds removed the stale tags of the first run, and this run puts a tag in class E only after a check by hand.
- Class D holds 32 tags that are not claims: lines that explain the tag or sum up other items.
- This file proposes 44 new cases: 27 record-write cases (UIBT-200 to UIBT-226) and 17 click cases (UIBS-40 to UIBS-56). With the 9 cases of the first backlog that did not run, the ranked list has 53 cases.
