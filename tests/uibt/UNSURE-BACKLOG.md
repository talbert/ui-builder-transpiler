# Backlog of [UNSURE] statements

Made on 2026-11-28 from `monograph/ch*.md` and `monograph/app*.md`. Nothing in `monograph/` was changed. No test ran for this file, and nobody queried the instance for it.

## How to read this file

- A **tag** is one `[UNSURE]` mark in a chapter. A **distinct item** is one open point. The same open point is often in several chapters, so one item can have many tags.
- Each item has an id (`U-0001` and up). The file `tests/uibt/unsure-items.json` holds every item with its full text, all its places and its class.
- A place is written as `file:line`. All files are in `monograph/`.
- The script grouped the duplicates by shared key words. So a few items may still be twins, and a few groups may hold two close points. Check the JSON before you remove a tag.
- Effort: **S** is under 15 minutes, **M** is 15 to 45 minutes, **L** is longer.

The classes:

| Class | Meaning |
|---|---|
| A | We can test it on dev435256 with record writes (Table API, update set XML or Fluent) and a check at runtime or in UI Builder. Read-only sweeps of the instance are in this class too. |
| B | We can test it on dev435256, but only with clicks in the UI Builder editor or as a user at runtime. These tests are named "sweeps". |
| C | We cannot test it with what we have. Each group names the missing thing. |
| D | No experiment can settle it. Only a document, a vendor answer or a desk read can. Each group names the kind of source. |
| E | A test that ran has settled it. The tag is stale and can go. |

## Summary

| Class | Tags | Distinct items | Proposed test cases |
|---|---|---|---|
| A | 628 | 473 | 59 (UIBT-100 to UIBT-158) |
| B | 334 | 292 | 28 (UIBS-01 to UIBS-28) |
| C | 65 | 45 | none |
| D | 306 | 302 | none |
| E | 18 | 14 | none |
| Total | 1351 | 1126 | 87 |

The count of tags is higher than the count of lines with a tag, because some lines carry two tags.

Class D holds 17 tags that are not claims: lines that explain the tag or sum up other items. They are in the group "Not a claim".

## Ranked list of proposed test cases

The order is the value for a UI Builder transpiler. A transpiler is a tool that writes pages as records. First come the shapes and rules that every generated page depends on. Then come features that many pages use. Last come rare features, editor comfort and other tools.

| Rank | Id | Class | Title | Effort | Items | Tags |
|---|---|---|---|---|---|---|
| 1 | UIBT-100 | A | The worked example page of chapter 4, section 4.19 | M | 2 | 4 |
| 2 | UIBT-101 | A | Event identity: `event.sysId` = `null` and free mapping ids | S | 3 | 6 |
| 3 | UIBT-102 | A | Edge cases of the page JSON | M | 6 | 13 |
| 4 | UIBT-103 | A | Page property rows: the smallest set and name clashes | S | 8 | 10 |
| 5 | UIBT-104 | A | Which business rules and defaults act on an update set commit | M | 11 | 11 |
| 6 | UIBT-105 | A | Update set XML wrapper: the parts that B1-04 left out | S | 6 | 10 |
| 7 | UIBS-01 | B | Toolbox sweep (planned as B1-06) | L | 23 | 24 |
| 8 | UIBS-02 | B | Handler sweep (planned as B1-07) | M | 24 | 24 |
| 9 | UIBT-106 | A | Generated pages as users without the admin role | M | 3 | 14 |
| 10 | UIBT-107 | A | Sets D to G and the theme logo as update set XML | M | 7 | 7 |
| 11 | UIBT-108 | A | Transform data broker: empty `api_name`, the `_2` ending and empty `props` | S | 3 | 13 |
| 12 | UIBS-03 | B | Create page dialog: responsive choice, page type, parameters | M | 8 | 18 |
| 13 | UIBT-109 | A | Variant choice, part 2: ties, audiences, inactive screens | M | 9 | 34 |
| 14 | UIBT-110 | A | Relay events: `api.emit`, no screen mapping, names, undeclared events | M | 2 | 6 |
| 15 | UIBT-111 | A | Data resource events and refresh | M | 4 | 6 |
| 16 | UIBS-04 | B | Overlay sweep (planned as B1-08) | M | 11 | 11 |
| 17 | UIBS-05 | B | Viewports, sub pages and tabs sweep (planned as B1-15) | M | 14 | 14 |
| 18 | UIBT-112 | A | Route ACL details | M | 10 | 21 |
| 19 | UIBT-113 | A | Second import of changed rows | M | 4 | 4 |
| 20 | UIBS-06 | B | Presets and bundles sweep (planned as B1-10) | M | 11 | 11 |
| 21 | UIBS-07 | B | Data resource sweep | M | 9 | 9 |
| 22 | UIBT-114 | A | Declarative action chain by update set XML | M | 5 | 5 |
| 23 | UIBT-115 | A | Audience fields | M | 11 | 12 |
| 24 | UIBS-08 | B | Scripted values, formulas and breakpoint values (planned as B1-13) | M | 8 | 8 |
| 25 | UIBT-116 | A | A named application in global scope (case B) and name clashes | M | 11 | 11 |
| 26 | UIBT-117 | A | Viewports, sub pages and app-level routes | M | 11 | 14 |
| 27 | UIBT-118 | A | Responsive rules by hand | M | 6 | 14 |
| 28 | UIBS-09 | B | What a select, a Save, a duplicate and a delete write | S | 4 | 11 |
| 29 | UIBS-10 | B | Conditional renderer, repeater styles, Utility panel and Dock (B1-09) | S | 7 | 7 |
| 30 | UIBT-119 | A | `TRANSLATION_LITERAL` and `required_translations` | S | 2 | 3 |
| 31 | UIBS-11 | B | Create experience dialog | M | 11 | 17 |
| 32 | UIBS-12 | B | Experience settings sweep (planned as B1-16) | M | 13 | 22 |
| 33 | UIBT-120 | A | Cross-scope rules | M | 12 | 16 |
| 34 | UIBT-121 | A | Navigation payloads and URL parameter forms | S | 3 | 3 |
| 35 | UIBT-122 | A | Context values and root component config | S | 4 | 4 |
| 36 | UIBT-123 | A | Presets written by hand | M | 3 | 3 |
| 37 | UIBS-13 | B | Styles and layout panels | M | 11 | 11 |
| 38 | UIBS-14 | B | Test values and URL parameters (planned as B1-14) | S | 12 | 12 |
| 39 | UIBT-124 | A | Nested repeaters | S | 3 | 3 |
| 40 | UIBT-125 | A | `{{sysIds}}` with more than one selected row | S | 2 | 5 |
| 41 | UIBT-126 | A | Action bar rules: specificity, layouts and UI actions | M | 10 | 23 |
| 42 | UIBT-127 | A | Declarative actions at runtime: odd cases | M | 8 | 8 |
| 43 | UIBT-128 | A | Data broker ACL variants | M | 6 | 6 |
| 44 | UIBT-129 | A | Stock data resources written by hand | M | 5 | 5 |
| 45 | UIBT-130 | A | What an export writes | S | 10 | 11 |
| 46 | UIBT-131 | A | Deletes and data rows in an update set | S | 5 | 6 |
| 47 | UIBS-15 | B | Page settings, variants and delete | M | 16 | 16 |
| 48 | UIBS-16 | B | Page collections and controllers | M | 9 | 11 |
| 49 | UIBS-17 | B | Page templates | M | 13 | 13 |
| 50 | UIBT-132 | A | Fluent SDK: small open points | M | 18 | 18 |
| 51 | UIBT-133 | A | Fluent SDK: `Acl()` without `name` and broker script fields | S | 4 | 4 |
| 52 | UIBT-134 | A | Small keys of the page JSON | M | 11 | 12 |
| 53 | UIBT-135 | A | Read-only sweep 1: page JSON, data and scripts | M | 32 | 36 |
| 54 | UIBT-136 | A | Read-only sweep 2: business rule scripts and lifecycle tables | M | 20 | 21 |
| 55 | UIBT-137 | A | Shell page property JSON keys | M | 16 | 19 |
| 56 | UIBT-138 | A | App config fields and guard rules | S | 6 | 13 |
| 57 | UIBT-139 | A | EVAM cards: order and template keys | S | 2 | 4 |
| 58 | UIBT-140 | A | Theme merge rules (planned as B1-19) | M | 12 | 12 |
| 59 | UIBT-141 | A | Workspace configuration ties | M | 5 | 5 |
| 60 | UIBT-142 | A | Route permissions and public pages | M | 5 | 11 |
| 61 | UIBT-143 | A | Small runtime checks | S | 3 | 7 |
| 62 | UIBT-144 | A | Standard handlers written by hand | M | 5 | 5 |
| 63 | UIBT-145 | A | The script API surface | S | 8 | 8 |
| 64 | UIBT-146 | A | Workspace client script API | M | 7 | 7 |
| 65 | UIBS-18 | B | UI Builder with a named global application selected | M | 10 | 10 |
| 66 | UIBS-19 | B | Performance settings and property editors | S | 10 | 10 |
| 67 | UIBS-20 | B | Issues panel and Scan all issues | S | 5 | 5 |
| 68 | UIBT-147 | A | A customer auto reflow rule | M | 4 | 4 |
| 69 | UIBT-148 | A | Read-only sweep 3: workspaces, actions and the shell | M | 25 | 25 |
| 70 | UIBT-149 | A | Read-only sweep 4: catalogue rows | M | 17 | 17 |
| 71 | UIBT-150 | A | Rare route tables | M | 4 | 4 |
| 72 | UIBT-151 | A | Shell menus, shortcuts and landing | M | 8 | 8 |
| 73 | UIBT-152 | A | Formula operators one by one | L | 2 | 2 |
| 74 | UIBS-21 | B | A dashboard that a user saves in a workspace | S | 2 | 7 |
| 75 | UIBS-22 | B | Runtime user actions and their stored preferences | M | 14 | 14 |
| 76 | UIBS-23 | B | Editor and builder home behaviour | M | 22 | 22 |
| 77 | UIBS-24 | B | Two editors on one page | S | 1 | 1 |
| 78 | UIBT-153 | A | Fluent SDK: `Dashboard()` | M | 4 | 4 |
| 79 | UIBT-154 | A | Fluent SDK: `UiPage()` | M | 4 | 4 |
| 80 | UIBT-155 | A | Custom component CLI: manifest keys and deploy cases | L | 42 | 42 |
| 81 | UIBT-156 | A | Custom component deploy as a non-admin user | M | 7 | 11 |
| 82 | UIBT-157 | A | Property shapes of complex components | L | 4 | 4 |
| 83 | UIBT-158 | A | Playbook component and card tables | L | 3 | 10 |
| 84 | UIBS-25 | B | Other builders | L | 13 | 13 |
| 85 | UIBS-26 | B | UI interaction builder | M | 4 | 6 |
| 86 | UIBS-27 | B | ATF steps for UI Builder pages | M | 3 | 3 |
| 87 | UIBS-28 | B | Platform Analytics dashboards in a workspace | L | 4 | 4 |

## The test cases in detail

### 1. UIBT-100: The worked example page of chapter 4, section 4.19

- **Class and effort:** A, M
- **What to write:** Write the full page of section 4.19 as rows: one `sys_ux_macroponent` with heading, button, data resource, formula and client script, plus its `sys_ux_screen`, `sys_ux_screen_type` and `sys_ux_app_route`. Use the Table API first, then the same rows as update set XML.
- **What to check:** Open the runtime URL and follow the steps of section 4.19.11. Open the page in UI Builder. Check that there is no repair prompt.
- **Settles 2 items (4 tags):**

  - `U-0200` - Whether the page of section 4.19 imports and opens as written. The import tests on dev435256 covered a page with one Heading only. (`ch04-macroponent.md:3895,3900,3922`)
  - `U-0208` We put this page together from real pieces. We did not get it from UI Builder as one record. (Context: While the data loads, the button is disabled.) (`ch04-macroponent.md:3921`)

### 2. UIBT-101: Event identity: `event.sysId` = `null` and free mapping ids

- **Class and effort:** A, S
- **What to write:** Write one page with four buttons. Each button has an `EVENT` target. Vary the target: real `event.sysId`, `"sysId": null` with only `apiName`, a short hand-made `eventMappingId`, a short hand-made `targetId`.
- **What to check:** Click each button at runtime. Open the Events tab in UI Builder for each button. Press Save and compare the JSON.
- **Settles 3 items (6 tags):**

  - `U-0164` - Whether `event.sysId` can always be `null` when `event.apiName` is set. (Context: - Closed: a deployed custom component gets the md5 `sys_id` of … (`ch04-macroponent.md:1645,3785,3897`; `ch06-scripts-events.md:1571`)
  - `U-0231` So `eventMappingId` and `targetId` are free texts. They do not need the generated form of the other examples. We think that they only need to be … (`ch05-data.md:2165`)
  - `U-0267` [SHARE] A copy of the Standard record page has the mapping id `srp_related_list_tab_selected` and the target id … (`ch06-scripts-events.md:1504`)

### 3. UIBT-102: Edge cases of the page JSON

- **Class and effort:** A, M
- **What to write:** Write five small pages: (1) a `CONTEXT_BINDING` to a property that `sys_ux_macroponent.props` does not declare, (2) a body node that `layout` does not name, (3) `"version": "3.0.0"` in `layout`, (4) a column layout with no `scratchPad` key, (5) the smallest node, then Save in UI Builder.
- **What to check:** Runtime: what each page shows. UI Builder: column controls for page 4, console errors for page 5, and the JSON diff after Save. Read the rule row `b9411a0efff82210763dffffffffff70` in `sys_ux_macroponent_rule` to find the key it expects.
- **Settles 6 items (13 tags):**

  - `U-0157` - Whether the runtime reads `scratchPad`. The import tests did not cover this key. (Context: - Whether a sub page needs … (`ch04-macroponent.md:1409,3430,3909`; `ch07-components.md:1547`; `ch17b-features-editor.md:224,1083`; `ch18-transpiler.md:190,2432`)
  - `U-0193` So a binding to an undeclared property does not stop the page. What value it gives is not tested. (Context: It binds `props` addresses `sysId` and … (`ch04-macroponent.md:3673`)
  - `U-0196` 22. A `CONTEXT_BINDING` with category `props` should name a `props[].name`, or a property of Page Template. [GH] [PDI] (`ch04-macroponent.md:3761`)
  - `U-0198` 77. Write `"version": "3.1.0"` in `layout`. Without the key `version` the page is blank at runtime. The editor then opens in the old layout mode and … (`ch04-macroponent.md:3869`)
  - `U-0326` A Custom modal was a root node that `layout.default.items` did not name. UI Builder listed it under Overlays > Modals. The runtime kept it hidden … (`ch07-components.md:2582`)
  - `U-1081` It holds the column model of the editor. [GH] It reads as editor memory, not as runtime layout. A generator can likely leave it out. Then UI Builder … (`ch18-transpiler.md:987`)

### 4. UIBT-103: Page property rows: the smallest set and name clashes

- **Class and effort:** A, S
- **What to write:** Write set A and set B with no `sys_ux_page_property` rows at all. Then add rows with an empty `sys_ux_page_property.unique_name`. Then add two rows with the same `name` and different `order`, and two rows with the same `name` in two scopes.
- **What to check:** Does the experience run and open in UI Builder with no page properties. Which of two rows with one name wins (`chrome_footer` text is easy to see). Does an empty `unique_name` change any result.
- **Settles 8 items (10 tags):**

  - `U-0124` A smaller set works. We imported 10 hand-made rows: the 11 rows without the test values row. The experience ran and opened in UI Builder. [TEST] … (`ch03-experience-tables.md:2857`)
  - `U-0127` 5: Rows from the Fluent SDK have none and work. Imported rows with none work too. [TEST] No harm seen; not proven for every use. (`ch03-experience-tables.md:2963`)
  - `U-0128` 14: PARTLY ANSWERED [TEST]: it opens without the test values row. Without the two page properties: not tested. (`ch03-experience-tables.md:2972`)
  - `U-0356` All eight page property rows of our Fluent test had an empty `unique_name`. [TEST] The workspace still opened. [TEST] Whether an empty `unique_name` … (`ch09-workspaces.md:379`; `ch14-scopes.md:576`; `ch18-transpiler.md:1245`)
  - `U-0613` No test checked whether the `x_` `chrome_footer` row changes what the workspace shows. No source shows how the platform orders two page properties … (`ch14-scopes.md:998`)
  - `U-0637` - Whether the `x_` `chrome_footer` row on Service Operations Workspace takes effect, and how the platform orders two properties with one name. (`ch14-scopes.md:1296`)
  - `U-1094` `sys_ux_page_property.order`: [TEST] (`ch18-transpiler.md:1816`)
  - `U-1095` `sys_ux_app_route.order`: [TEST] (`ch18-transpiler.md:1817`)

### 5. UIBT-104: Which business rules and defaults act on an update set commit

- **Class and effort:** A, M
- **What to write:** Build one update set XML file with rows that leave out fields the platform fills on a form save: `sys_ux_applicability.api_name`, `sys_ux_macroponent.required_translations`, a non-empty dictionary default, and a second experience with a `sys_ux_page_registry.path` that exists. Add one `sys_ux_app_route` rename for a page that has a route-level ACL.
- **What to check:** Preview and commit. Read each row back and note which fields the commit filled. Check if the rule "Enforce unique URL path" stopped the second experience, and if the route ACL was renamed.
- **Settles 11 items (11 tags):**

  - `U-0110` The entries are in alphabetical order, not in the order of the JSON. The author made that row on the classic form, so the fill does not depend on UI … (`ch03-experience-tables.md:1439`)
  - `U-0642` - Whether an update set commit or a Fluent install runs the business rule "Enforce unique URL path". The form and UI Builder cannot save two … (`ch14-scopes.md:1307`)
  - `U-0679` 14. When a tool renames a route type by a direct write, it must rename the route-level ACL too. The business rule "Update Ux Route ACLs" does this on … (`ch15-security.md:1572`)
  - `U-0692` So these two before-insert business rules did not act on the commit. We did not test other business rules. (`ch16-lifecycle.md:469`)
  - `U-1075` Default values: A set that left out every empty element imported and rendered (section 18.2.1). [TEST] Whether a commit fills a default that is not … (`ch18-transpiler.md:284`)
  - `U-1076` Business rules: A commit did not fill `api_name` or `unique_name`. [TEST] Other rules were not tested. (`ch18-transpiler.md:285`)
  - `U-1078` - **D** = the dictionary default is the same value. Write it anyway. The import tests did not check which non-empty defaults an XML commit fills. (`ch18-transpiler.md:418`)
  - `U-1083` - The instance filled `sys_ux_applicability.api_name` at install: `x_906694_uibm_a.UIBM Scoped Audience`. [TEST] A Table API insert fills it too … (`ch18-transpiler.md:1264`)
  - `U-1096` - The other rules were not tested for a commit. (Context: - A commit showed no message for a page row with broken JSON in `composition`. [TEST]) (`ch18-transpiler.md:1851`)
  - `U-1104` `sys_ux_applicability.api_name`: Not tested. Write it. (`ch18-transpiler.md:1998`)
  - `U-1116` Test with a broker row that has no `api_name`. Test: B1-05. **ANSWERED [TEST]** (section 18.2.1): No, at least not for two rules. `api_name` and … (`ch18-transpiler.md:2371`)

### 6. UIBT-105: Update set XML wrapper: the parts that B1-04 left out

- **Class and effort:** A, S
- **What to write:** Import the 12 rows of test UIBT-23-XML again under new sys_ids, in four files: a wrong `display_value`, a wrong `sys_update_xml.type` label, payload fields not in alphabetical order, and a payload with a `sys_update_name` that differs from `sys_update_xml.name`. Also load the smallest Share envelope as it is.
- **What to check:** The preview problems and the commit result of each file. Which `sys_update_name` the committed row holds.
- **Settles 6 items (10 tags):**

  - `U-0699` It is not known whether a wrong `type` text causes harm. The import tests did not cover it. (`ch16-lifecycle.md:811`; `ch18-transpiler.md:2163`)
  - `U-0700` We did not load that Share file. (Context: This is the smallest envelope in the 27 files.) (`ch16-lifecycle.md:829`)
  - `U-0701` - With no `sys_update_name` in the payload, the committed rows had `<table>_<sys_id>` in that field. Whether the platform computed it or copied … (`ch16-lifecycle.md:874`; `ch18-transpiler.md:2189`)
  - `U-0703` **Not tested.** A wrong `display_value`. A wrong `sys_update_xml.type`. (Context: So the hash ignores at least those two fields. [TEST]) (`ch16-lifecycle.md:885`; `ch18-transpiler.md:2193,2375`)
  - `U-0773` 20: Not tested. The import tests did not cover it. (`ch16-lifecycle.md:3155`)
  - `U-0774` 22: Not tested. (`ch16-lifecycle.md:3157`)

### 7. UIBS-01: Toolbox sweep (planned as B1-06)

- **Class and effort:** B, L
- **What to do:** In UI Builder add every toolbox component once to a test page, with default settings. Save.
- **What to check:** Read `sys_ux_macroponent.composition`. Record `definition.id`, the default `propertyValues` keys and the event names of each node. Note the components that the toolbox does not offer.
- **Settles 23 items (24 tags):**

  - `U-0927` F-EDT-204 / Document display: Not sampled (`ch17b-features-editor.md:481`)
  - `U-0928` F-EDT-207 / Avatar: Not sampled (`ch17b-features-editor.md:484`)
  - `U-0929` F-EDT-219 / Button stateful: `definition.id` `0313682da64ddc3cca24c56f639e409d`. Seven nodes, all in the repository … (`ch17b-features-editor.md:502`)
  - `U-0930` F-EDT-228 / Date-Time: Not sampled (`ch17b-features-editor.md:511,512`)
  - `U-0931` F-EDT-230 / Checklist: Not sampled (`ch17b-features-editor.md:513`)
  - `U-0932` F-EDT-238 / List: column dot-walk: The columns value holds the dot-walked name (`ch17b-features-editor.md:526`)
  - `U-0933` F-EDT-246 / Action bar: UI action selected (`ch17b-features-editor.md:534`)
  - `U-0934` F-EDT-427 / Activity stream: `definition.id` `821dfc11da1d0fb007579ccb53738fd5`. The node `activity_stream` of the Standard record template has the … (`ch17b-features-editor.md:536`)
  - `U-0935` F-EDT-250 / Playbook: `definition.id` `ed99051389038d7a6d57069eecc5a122` (2 nodes, 2 repositories). No stored event mapping was sampled (`ch17b-features-editor.md:540`)
  - `U-0936` F-EDT-251 / Catalog item: Not sampled (`ch17b-features-editor.md:541`)
  - `U-0937` F-EDT-429 / List - Related: The instance row has the name "List - Related" and `category` `component` [PDI]. The Standard record template uses it two … (`ch17b-features-editor.md:542`)
  - `U-0938` F-EDT-430 / Stackable Side By Side Panel: `definition.id` `6eabdb67867c8c8d73f82c4d4b79954b`, `category` `component` [PDI]. In the Standard record … (`ch17b-features-editor.md:543`)
  - `U-0939` F-EDT-431 / Display only form: The instance row has the name "Display only form" and `category` `component` [PDI]. In the Standard record template it … (`ch17b-features-editor.md:544`)
  - `U-0940` F-EDT-252 / Data visualization: A change of type replaces the component. The instance also has a row "Data Visualization", `category` `component`, … (`ch17b-features-editor.md:550`)
  - `U-0941` F-EDT-463 / Data visualization: the 20 chart types: The toolbox row names the group in `sys_uib_toolbox_component.group` and the category in … (`ch17b-features-editor.md:551`)
  - `U-0942` F-EDT-253 / Data visualization with manual data: Not sampled (`ch17b-features-editor.md:552`)
  - `U-0943` F-EDT-255 / Filter: Not sampled (`ch17b-features-editor.md:554`)
  - `U-0944` F-EDT-257 / Calendar: Not sampled (`ch17b-features-editor.md:556`)
  - `U-0945` Page samples in the public repositories and in the Share files confirm 34 of the 41 ids. [GH] [SHARE] Seven ids have no page sample: Contextual … (`ch17b-features-editor.md:562`)
  - `U-0946` F-EDT-460 / Accordion, Accordion Item: `definition.id` `82706d443c30909f8c994c09af16214f` (accordion) and `314aa7dd747d12938bb84b08191b4b30` (item). … (`ch17b-features-editor.md:649`)
  - `U-0947` F-EDT-464 / Other toolbox components with no page sample: The ids come from `sys_uib_toolbox_component.macroponent`. Properties and events are not … (`ch17b-features-editor.md:652`)
  - `U-1028` F-WSP-132 / Activity stream tags: A property of the component node in `sys_ux_macroponent.composition`. Agents can tag entries but cannot create … (`ch17c-features-workspace.md:316`)
  - `U-1033` F-WSP-427 / Reference popover (record preview): The standard record page has the parts "Reference Info Content" and "Reference Info Popover". The … (`ch17c-features-workspace.md:329`)

### 8. UIBS-02: Handler sweep (planned as B1-07)

- **Class and effort:** B, M
- **What to do:** On one Button add each standard handler once, also the data resource events, the modeless dialog handlers and the shell handlers. Use the no-code form. Save.
- **What to check:** Read the `eventMappings` target JSON of each handler. Note which handlers the picker lists on a normal page, and what the handler dialog shows for each `sys_ux_event.props` entry.
- **Settles 24 items (24 tags):**

  - `U-0229` These labels support the match between each builder name and each stored name. We did not see the builder write each one. [PDI] (`ch05-data.md:2085`)
  - `U-0254` - One stream could not set a Boolean parameter to false with the no-code handler. The speaker suspected a string value against a Boolean type. [VID … (`ch06-scripts-events.md:199`)
  - `U-0266` [PDI] Their effect on the handler dialog is an inference from the labels. (Context: [PDI] [GH] [SHARE]) (`ch06-scripts-events.md:1299`)
  - `U-0268` A row in `sys_ux_event` proves that the event exists. It does not prove that the picker shows it on every page. The picker contents for a given page … (`ch06-scripts-events.md:1825`)
  - `U-0269` The docs also name "Breadcrumb URL changed" as an inherited handler, with no description. [DOC] One video names an "Open record" handler. [VID … (`ch06-scripts-events.md:1827`)
  - `U-0270` [VID m2b6L9BL5ns 10:30] (route and key names (Context: ```) (`ch06-scripts-events.md:1928`)
  - `U-0963` F-EDT-485 / Handler configuration panels: That each row drives one handler form is read from the names (`ch17b-features-editor.md:823`)
  - `U-0964` F-EDT-338 / Event mapping on a declarative action: One row holds `"multiInstField":"sysId"` as a bare string, not as a typed value. The rows that the … (`ch17b-features-editor.md:829`)
  - `U-0966` F-EDT-348 / Link to destination: new tab and sub-navigation: Likely `external` and `targetRoute` (`ch17b-features-editor.md:844`)
  - `U-0967` F-EDT-354 / UXF Macroponent Viewport Load Requested: Give the viewport element ID, the route and the parameters. In script mode a speaker returns … (`ch17b-features-editor.md:850`)
  - `U-0968` F-EDT-355 / Add parameters to URL: So this handler uses a relay event and a screen mapping, like Link to destination. … (`ch17b-features-editor.md:851`)
  - `U-0969` F-EDT-356 / Screen status changed to dirty: The dirty flag is `isDirty`. The Form bundle writes the target with a `conditional`: a `BINARY` `EQUAL` … (`ch17b-features-editor.md:852`)
  - `U-0970` F-EDT-357 / Set focus on, Focus parent page: Both are in scope `sn_uxf` [PDI]. No stored target was sampled (`ch17b-features-editor.md:853`)
  - `U-0971` F-EDT-358 / Breadcrumb URL changed: The `sys_ux_event` row `BREADCRUMB_DATA_URL_UPDATED` in scope `sn_shell_utils` has the label "Breadcrumb url … (`ch17b-features-editor.md:854`)
  - `U-0972` F-EDT-360 / User preference updated: The `sys_ux_event` row `USER_PREF_UPDATED` in scope `sn_canvas_core` has the sys_id … (`ch17b-features-editor.md:856`)
  - `U-0973` F-EDT-361 / Call a handled event of the page: The `apiName` is `<scope>.<EVENT_NAME>` with no relay suffix. The `sysId` should be the `sys_ux_event` … (`ch17b-features-editor.md:857`)
  - `U-0974` F-EDT-364 / Apply PAR filters: Not yet observed (`ch17b-features-editor.md:860`)
  - `U-0975` F-EDT-476 / Open, Update, Minimize, Close and Dirty modeless dialog: The `sys_uib_config_component` row "Modeless dialog open Event Interface" gives … (`ch17b-features-editor.md:861`)
  - `U-0976` F-EDT-477 / Inside a dialog: Close dialog, Set dirty state, Set heading: Three `sys_ux_event` rows in scope `sn_uxf`: `UXF#CLOSE_DIALOG_REQUEST` … (`ch17b-features-editor.md:862`)
  - `U-0977` F-EDT-478 / Measure interaction time: The `sys_ux_event` row `MACROPONENT_TIME_TO_IDLE_MEASUREMENT_REQUESTED` in scope `sn_uxf` has the label … (`ch17b-features-editor.md:863`)
  - `U-0978` F-EDT-479 / Shell handlers: Page title update requested, Open Utility Menu, Add History Entry, Viewport selected, Screen Close Confirmed: One stored … (`ch17b-features-editor.md:864`)
  - `U-0981` F-EDT-481 / Other page-level source events: Which of them the tab lists is not yet observed (`ch17b-features-editor.md:890`)
  - `U-0992` F-EDT-419 / Visualization drill-down: The relay records of row F-EDT-345. The payload holds `EVENT_PAYLOAD_BINDING` values with the addresses … (`ch17b-features-editor.md:961`)
  - `U-0993` F-EDT-420 / Hidden filter that follows the record: A `sys_ux_client_script` row, a `CLIENT_SCRIPT` target under `MACROPONENT_READY`, and a JSON … (`ch17b-features-editor.md:962`)

### 9. UIBT-106: Generated pages as users without the admin role

- **Class and effort:** A, M
- **What to write:** No new page rows. Use the pages of tests UIBT-23, UIBT-50, UIBT-55, UIBT-58b, UIBT-65, UIBT-80 and UIBT-82. Use the test users of batch F-access (no role, `canvas_user` only, custom role).
- **What to check:** Impersonate each user and open each page: a Global page, a case B page, an `x_` scope page and the Fluent workspace. Record who gets the page and who gets "Access Denied".
- **Settles 3 items (14 tags):**

  - `U-0003` The test used a Global experience. No non-admin user opened a page of an `x_` scope. (Context: - A custom role can travel in the same update set. The … (`ch00-front.md:58`; `ch13-fluent-sdk.md:1854,3666`; `ch14-scopes.md:517,1295`; `ch15-security.md:708`; `ch18-transpiler.md:1276,1798,2412,2771,2799`)
  - `U-0570` Only `admin` opened this page. So the effect of this ACL for another user is not tested. (`ch13-fluent-sdk.md:1852`)
  - `U-0657` Test UIBT-80 wrote one with the name `x.906694.uibm-t80.*`. [TEST] It built and installed. The test does not prove that the form is needed. Only … (`ch15-security.md:676,1621`)

### 10. UIBT-107: Sets D to G and the theme logo as update set XML

- **Class and effort:** A, M
- **What to write:** Export the working rows of tests UIBT-55, UIBT-57, UIBT-58b, UIBT-63 and UIBT-65 as update set XML under new sys_ids. Include the `sys_ux_theme_asset` row with its `sys_attachment` children. Import each file. Also run check S and check N for set C.
- **What to check:** Preview problems, commit result, then the same runtime check as the first test. Check that the logo still loads from `/uxta/<sys_id>.assetx`.
- **Settles 7 items (7 tags):**

  - `U-0377` The test did not import the rows as an update set. Only `admin` viewed the dashboard. (Context: - A page view updated the user preference … (`ch09-workspaces.md:2262`)
  - `U-0455` The content type was `image/svg+xml`. The result was one `sys_attachment` row with `table_name` = `sys_ux_theme_asset` and `table_sys_id` = the … (`ch11-next-experience.md:1788`)
  - `U-1079` [TEST] Sets E and F work when the rows go in through the Table API (tests UIBT-50 to UIBT-58 and UIBT-58b). [TEST] Set G1 with a logo works through … (`ch18-transpiler.md:423`)
  - `U-1080` - Set C as an update set file. The test wrote rows through the Table API, so check I did not run. **Closed.** The notes still record no Save in UI … (`ch18-transpiler.md:767`)
  - `U-1085` - Check I did not run, and only `admin` viewed the dashboard. (Context: It lists the dashboards viewed last. [TEST]) (`ch18-transpiler.md:1313`)
  - `U-1087` The image of 296 bytes had two `sys_attachment_doc` rows. The page loaded the image from `/uxta/<sys_ux_theme_asset sys_id>.assetx`. [TEST] The test … (`ch18-transpiler.md:1492`)
  - `U-1124` 52. Does a theme logo import as update set XML with its attachment parts? Test UIBT-63 used the Attachment API. (`ch18-transpiler.md:2448`)

### 11. UIBT-108: Transform data broker: empty `api_name`, the `_2` ending and empty `props`

- **Class and effort:** A, S
- **What to write:** Write three `sys_ux_data_broker_transform` rows by update set XML: one with an empty `api_name`, two with the same `name` in one scope. Write one more on the classic form with an empty `props` field. Bind the first broker on a page.
- **What to check:** Does the page get the output of the broker with the empty `api_name`. Does the second row with the same name get an `api_name` that ends in `_2`. Does the form save with empty `props` fail.
- **Settles 3 items (13 tags):**

  - `U-0211` No page called the broker, so the runtime effect of an empty `api_name` is not known. (Context: The page rendered with the empty `unique_name` … (`ch05-data.md:295,3364`; `ch13-fluent-sdk.md:2953`; `ch14-scopes.md:1305`; `ch16-lifecycle.md:471,3140`; `ch18-transpiler.md:211,2331,2404`)
  - `U-0242` Our write test used `props` `[]`, not an empty field. One business rule parses `props` with no check for an empty value. We did not test an empty … (`ch05-data.md:3238`)
  - `U-1089` One example is `x_895127_freelance.Get approver sysId_2`. [GH] 114 of 229 exported broker rows have such a suffix. The business rule does not add it. … (`ch18-transpiler.md:1659`)

### 12. UIBS-03: Create page dialog: responsive choice, page type, parameters

- **Class and effort:** B, M
- **What to do:** In UI Builder create one page with "Build responsive" and one with "Build without responsive". Pick a page Type in the dialog. Add one required and one optional URL parameter. Add one component to the responsive page.
- **What to check:** Read `sys_ux_macroponent.form_factors`, `.layout` (the `queries` part), `.props`, `sys_ux_screen.disable_auto_reflow` and all `sys_ux_app_route` fields. Find the field that stores the Type.
- **Settles 8 items (18 tags):**

  - `U-0096` A `/` or a `-` separates words. [DOC] The create page dialog also has a Type input with the values None, Dashboard, Knowledge base, List and Record. … (`ch03-experience-tables.md:438`)
  - `U-0103` 12: Two pages seen, both with "Build responsive". No page with the other answer. (`ch03-experience-tables.md:903`; `ch04-macroponent.md:2744,3893`; `ch07-components.md:1776`; `ch16-lifecycle.md:711,3147`; `ch17a-features-experience.md:279,551`; `ch18-transpiler.md:636,659`)
  - `U-0142` So UI Builder seems to copy the rule values into the node when the page is responsive. No source states that. (`ch04-macroponent.md:702`)
  - `U-0310` That page defines `custom_ff_1` as 640 pixels and `custom_ff_2` as 320 pixels. [GH] These are the widths and the values of the two Tabs rules. [PDI] … (`ch07-components.md:1826`)
  - `U-0587` We do not know what UI Builder writes into the `queries` part of a responsive page after the author adds a component. Our UI Builder test page was … (`ch13-fluent-sdk.md:3412`)
  - `U-0673` The notes do not say which records that option writes. A route-level `ux_route` ACL, like `now.sow.home`, is a likely result. (`ch15-security.md:1339`)
  - `U-0827` F-PAGE-010 / Page type: Where UI Builder stores the type: not yet observed (`ch17a-features-experience.md:548`)
  - `U-1118` Test: B1-11. **PARTLY ANSWERED [TEST]** (section 18.2.1): The platform treats a layout with no `version` as the old layout form. The page is blank at … (`ch18-transpiler.md:2386`)

### 13. UIBT-109: Variant choice, part 2: ties, audiences, inactive screens

- **Class and effort:** A, M
- **What to write:** Write one screen collection with these variant pairs in turn: equal `sys_ux_screen.order` and no condition (five times, with new sys_ids), equal order and two different audiences, one inactive screen, no default variant, two `sys_ux_screen_condition` rows on one screen.
- **What to check:** Open the runtime URL as a user with both roles, with one role and with no role. Record which variant shows in each case.
- **Settles 9 items (34 tags):**

  - `U-0075` Which variant wins when two variants share one order and differ only by audience?: The Cafeteria Management app has two Home variants at order 0. See … (`ch02-architecture.md:683,714,716,1363`; `ch03-experience-tables.md:1075,2959`; `ch15-security.md:1068`; `ch17a-features-experience.md:713,741`; `ch18-transpiler.md:715,1821`)
  - `U-0076` 6. With equal order and no condition, the screen with the lower `sys_ux_screen.sys_id` was shown. We have two samples only. Treat this as likely and … (`ch02-architecture.md:706,1353,1370`; `ch03-experience-tables.md:1062,1074`; `ch17a-features-experience.md:753`; `ch18-transpiler.md:223,1835,2303,2395`)
  - `U-0077` The test did not use audiences. So the case of the Cafeteria app is still open. (Context: [TEST] The page showed no error. [TEST] So a screen with no … (`ch02-architecture.md:712`)
  - `U-0078` Audiences, inactive variants and a deleted default variant are not tested. (Context: We have two samples only. Treat this as likely and not as … (`ch02-architecture.md:712,1370`; `ch03-experience-tables.md:1066`; `ch17a-features-experience.md:731,755`; `ch18-transpiler.md:1835`)
  - `U-0080` The screen "Playbook SNC" has a second `sys_ux_screen_condition` row. That row has no mapping and `is_result_memoizable` = true. Its script checks … (`ch02-architecture.md:983,1361`)
  - `U-0129` 20: One export has this set-up. [GH] Still open: the run of follow-up test 12 used no audiences. (`ch03-experience-tables.md:2978`)
  - `U-0845` The figure shows the rule as the videos give it. No test has proven the order of the checks. (Context: ![How the platform picks a variant, as the … (`ch17a-features-experience.md:702`)
  - `U-0848` F-VAR-013 / Condition script for a whole page: Its comment says the params are the required parameters of the route. The SOW row has `namespace_key` … (`ch17a-features-experience.md:718`)
  - `U-0858` With "lowest first, first match wins" the two email variants would never show. [PDI] So do not state a full rule from the data alone. A write test … (`ch17a-features-experience.md:763`)

### 14. UIBT-110: Relay events: `api.emit`, no screen mapping, names, undeclared events

- **Class and effort:** A, M
- **What to write:** Write a page whose client script calls `api.emit` for (1) a relay event with no mapping in `sys_ux_screen.event_mappings`, (2) an event that is not in `sys_ux_macroponent.dispatched_events`, (3) a relay event row whose name has no relay suffix.
- **What to check:** Watch the console and the navigation for each case. Read the platform List page script to see how `api.emit('NAV_ITEM_SELECTED')` reaches the key `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED`.
- **Settles 2 items (6 tags):**

  - `U-0177` So the suffix of a relay name is a naming habit. The runtime finds the event by its `sys_ux_event` row. That reading is ours. (`ch04-macroponent.md:2543`)
  - `U-0277` The `api.emit` path of the platform List page is still open. What a relay does when no variant maps it is still open. (`ch06-scripts-events.md:2265,2285,2728`; `ch18-transpiler.md:1055,2433`)

### 15. UIBT-111: Data resource events and refresh

- **Class and effort:** A, M
- **What to write:** Copy the page of test UIBT-27. Add mappings on `sn_uxf.DATA_FETCH_SUCCEEDED` and `sn_uxf.DATA_OP_SUCCEEDED` that count in client state. Add one `REFRESH` target on a transform data resource and one on a look-up. Add the cases of section 5.8.7.
- **What to check:** Network requests after each click. Which event fires after `REFRESH` and after `EXECUTE`. Find why the "Refresh" button of UIBT-27 sent no request.
- **Settles 4 items (6 tags):**

  - `U-0209` Steps 5 and 6 rest on one point that we did not test. We expect `sn_uxf.DATA_FETCH_SUCCEEDED` after a `REFRESH`. (`ch04-macroponent.md:4494`)
  - `U-0232` We did not test these cases. A transpiler test should cover each one. (Context: After a hard reload it worked with no Refresh handler. The speaker … (`ch05-data.md:2226`)
  - `U-0278` The script runs on the data resource's `sn_uxf.DATA_OP_SUCCEEDED` event. That link is an inference from the payload path. (`ch06-scripts-events.md:2662`)
  - `U-0659` **Not tested.** The test page has a "Refresh" button with three `DATABROKER_OP` `REFRESH` targets. A click sent no request. The cause is not known. (`ch15-security.md:797`; `ch18-transpiler.md:1166,2442`)

### 16. UIBS-04: Overlay sweep (planned as B1-08)

- **Class and effort:** B, M
- **What to do:** In UI Builder add an alert modal, a confirm modal, a confirm and destroy modal, an iframe modal, a viewport modal, a popover and a modeless dialog. Set resizable, hide padding and hide close button once. Save.
- **What to check:** Read `definition.id`, the property keys and the event names of each overlay node, and the payload keys of the viewport modal.
- **Settles 11 items (11 tags):**

  - `U-0187` Viewport modal (definition "Viewport Modal"): A payload with `viewportRoute` and its fields. (`ch04-macroponent.md:3110`)
  - `U-0917` F-EDT-173 / Alert modal: A modal node. No page sample was read. The instance has the `sys_ux_macroponent` row "Alert Modal", `category` `modal`, … (`ch17b-features-editor.md:434`)
  - `U-0918` F-EDT-174 / Confirm modal: Its `eventMappings` is `[]`. The event API names were not sampled (`ch17b-features-editor.md:435`)
  - `U-0919` F-EDT-175 / Confirm and destroy modal: No page sample was read (`ch17b-features-editor.md:436`)
  - `U-0920` F-EDT-176 / iframe modal: No page sample was read (`ch17b-features-editor.md:437`)
  - `U-0921` F-EDT-180 / Resizable modal: `propertyValues.enableResizable`. The keys for the sizes were not sampled (`ch17b-features-editor.md:441`)
  - `U-0922` F-EDT-181 / Prevent default button action: A Confirm modal node has the keys `propertyValues.preventDefaultPrimaryAction` and … (`ch17b-features-editor.md:442`)
  - `U-0923` F-EDT-182 / Hide padding, hide close button: Likely `bare` and `disableDismiss` (`ch17b-features-editor.md:443`)
  - `U-0924` F-EDT-185 / Add a popover: The node `reference_info_popover` of the Standard record template has the property keys `configAria` and `positions`. Its … (`ch17b-features-editor.md:446`)
  - `U-0925` F-EDT-186 / Add a modeless dialog: A root node. The node JSON was not sampled (`ch17b-features-editor.md:447`)
  - `U-0926` F-EDT-186 / Add a modeless dialog: . The instance has the row "Modeless Dialog", `category` `modeless_dialog`, sys_id … (`ch17b-features-editor.md:447`)

### 17. UIBS-05: Viewports, sub pages and tabs sweep (planned as B1-15)

- **Class and effort:** B, M
- **What to do:** In UI Builder add a viewport with two sub pages, a headless viewport if the editor offers one, repeater tabs, related list tabs, data-driven tabs and a contextual sidebar tab. Hide one tab. Run "Replace with viewport tabs" once. Save.
- **What to check:** Read the node key `items[]` (the `type` of each tab kind), the six extra keys of 4.14.3, `sys_ux_macroponent.extension_point` and `sys_ux_app_route.extension_point`, and where the parent stores a bound sub page property.
- **Settles 14 items (14 tags):**

  - `U-0188` We do not know what writes the six extra keys. A generator should leave them out. (Context: ```) (`ch04-macroponent.md:3150`)
  - `U-0322` The repeater draws one tab per related list. [GH] So `template` marks a tab that a repeater fills. This matches the repeater kind and the related … (`ch07-components.md:2534`)
  - `U-0323` The notes also hold no `type` value for a page collection tab. (`ch07-components.md:2534`)
  - `U-0324` [PDI] Its `action_key` is `ACTIVE_RECORD_PAGE_TAB_FOCUSED`. [PDI] Chapter 4 (4.4.13) describes keyboard shortcut triggers and their tables. The … (`ch07-components.md:2540`)
  - `U-0908` F-EDT-155 / Sub page properties: An entry in `sys_ux_macroponent.props` of the sub page. Where the parent stores the bound value is not yet observed (`ch17b-features-editor.md:411`)
  - `U-0909` F-EDT-157 / Headless viewport: A node with `definition` `{"id":"MACROPONENT_VIEWPORT_HEADLESS","type":"MACROPONENT_VIEWPORT_HEADLESS"}`. No source … (`ch17b-features-editor.md:413`)
  - `U-0910` F-EDT-161 / Hide a tab: The link to **Hide tab** is an inference (`ch17b-features-editor.md:417`)
  - `U-0911` F-EDT-163 / Repeater tabs: Not yet observed (`ch17b-features-editor.md:419`)
  - `U-0912` F-EDT-164 / Related list tabs: No source pairs this click with a saved node (`ch17b-features-editor.md:420`)
  - `U-0913` F-EDT-165 / Tab set properties: `selectedTab` is bound to the page property `selectedTab`. `propertyValues.items` is … (`ch17b-features-editor.md:421`)
  - `U-0914` F-EDT-166 / Replace with viewport tabs: The change is one-way. The old tab content is lost. Each tab becomes a sub page. The JSON was not sampled (`ch17b-features-editor.md:422`)
  - `U-0915` F-EDT-167 / Data driven tabs: Not yet observed (`ch17b-features-editor.md:423`)
  - `U-0916` F-EDT-170 / Add a contextual sidebar tab: Each tab has a Container child in the slot of the tab id. Its events are … (`ch17b-features-editor.md:426`)
  - `U-0982` F-EDT-382 / Input parameters of an embedded page: Not yet observed (`ch17b-features-editor.md:902`)

### 18. UIBT-112: Route ACL details

- **Class and effort:** A, M
- **What to write:** Write experiences with these ACL pairs by update set XML: Global `now.<path>.*`, `x_` scope `x.<code>.<path>.*`, an `x_` scope with the wrong prefix, and a page with a wide ACL plus a route-level ACL.
- **What to check:** UI Builder overview: the Roles text for each case (find why scoped experiences show "No roles found"). Runtime as a user with the role: which ACL name decides. Network order: the access check against the frame load.
- **Settles 10 items (21 tags):**

  - `U-0063` The flow diagram shows a logical order. The notes do not prove the exact order of the access check and the frame load. (`ch02-architecture.md:59`)
  - `U-0088` In what order does the platform check the route ACL and load the frames?: The notes do not show it. (`ch02-architecture.md:1359`)
  - `U-0094` - Why UI Builder shows "Roles: No roles found" although the `ux_route` ACL exists. (Context: Two points are still open.) (`ch03-experience-tables.md:240`; `ch13-fluent-sdk.md:1852,3370,3646`; `ch14-scopes.md:1314`; `ch15-security.md:215,686,706`; `ch17a-features-experience.md:404`; `ch17c-features-workspace.md:119,735`; `ch18-transpiler.md:2270`)
  - `U-0590` 33: Not known (test UIBT-80). (`ch13-fluent-sdk.md:3685`)
  - `U-0595` …TEST] The scoped experience that UI Builder made itself, `uibm-uib-scoped`, shows the same text. [TEST] A hand-made Global experience showed its … (`ch14-scopes.md:419`)
  - `U-0596` - **The experience is in an `x_` scope and the ACL pair exists.** Then the text is wrong. Three experiences show this now: `uibm-it-1s`, … (`ch14-scopes.md:433`)
  - `U-0647` The cause is not known. (Context: The ACL role row existed at that time. [TEST]) (`ch15-security.md:208`)
  - `U-0651` The notes do not say how the wide ACL and a route ACL combine. (Context: \| `now.sow.schedules` \| `sn_sow` \| `sn_sow.sow_user` \| `new` … (`ch15-security.md:389`)
  - `U-0859` F-ROUTE-012 / Route ACL for one page: `now.sow.teams` and `now.sow.schedules` have `advanced` = true and `admin_overrides` = false. Their script … (`ch17a-features-experience.md:784`)
  - `U-1092` **What a generator writes.** Take the prefix from the scope name by rule 2. Then the ACL name fits the URL and the rename rule. Turn every `/` in the … (`ch18-transpiler.md:1783`)

### 19. UIBT-113: Second import of changed rows

- **Class and effort:** A, M
- **What to write:** Use the file pair of test UIBT-00e. (1) Import the changed file with no `update_guid_history` and press "Accept remote update". (2) Swap the order of the pairs in `update_guid_history`. (3) Save the page in UI Builder, then import a changed file again.
- **What to check:** Preview result, commit result and the final row for each case.
- **Settles 4 items (4 tags):**

  - `U-0704` Not tested: the button "Accept remote update" on the problem of file 2. The order of the pairs inside `update_guid_history`. A second import after a … (`ch16-lifecycle.md:919`)
  - `U-0783` Tests UIBT-23-XML and UIBT-00e ran later on the same day. Their files are in `tests/uibt/`. [TEST] They add the rules of section 16.4.10. A second … (`ch16-lifecycle.md:3173`)
  - `U-1110` So a transpiler must keep the `update_guid` and the `payload_hash` of each row that it wrote. It needs them for the next file. Without the history, a … (`ch18-transpiler.md:2225`)
  - `U-1111` The order of the entries was not varied. (`ch18-transpiler.md:2225`)

### 20. UIBS-06: Presets and bundles sweep (planned as B1-10)

- **Class and effort:** B, M
- **What to do:** In UI Builder add a Form with the record preset. Override one locked property. Disable one preset event mapping. Reset the component. Add a Record list bundle and unbind one part.
- **What to check:** Read the node keys `preset`, `preset.disabledEventTargetIds`, `propertyValues`, `bundleLink` and `sys_ux_macroponent.bundles` after each step.
- **Settles 11 items (11 tags):**

  - `U-0151` The name `disabledEventTargetIds` fits a list of preset handlers that the page turns off. No source confirms that. (`ch04-macroponent.md:1098`)
  - `U-0178` `useByReference`: `false` in every example. [GH] [SHARE] [PDI] (`ch04-macroponent.md:2645`)
  - `U-0179` `originalElementId` is the id of the element inside the bundle definition. That reading comes from the name. (`ch04-macroponent.md:2668`)
  - `U-0339` These are the required URL fields. `valueType` = `param` appears on the optional ones. [PDI] This matches the "Form bundle" behaviour in a video: UI … (`ch08-templates-controllers.md:1136`)
  - `U-0341` `disabledEventTargetIds` matches a rule in the documents: "A preset's event mappings are read-only but can be set to **Disabled**." [DOC] We base the … (`ch08-templates-controllers.md:1798`)
  - `U-0900` F-EDT-133 / Override a preset property: The page record stores the override. No source pairs the lock click with the JSON (`ch17b-features-editor.md:377`)
  - `U-0901` F-EDT-133 / Override a preset property: The node `ribbon` of the Cafeteria record page has a `preset` and the keys `collapsed`, `orientation` and … (`ch17b-features-editor.md:377`)
  - `U-0902` F-EDT-134 / Reset component: The builder removes the overrides. The JSON was not sampled (`ch17b-features-editor.md:378`)
  - `U-0903` F-EDT-136 / Disable an event mapping of a preset: The key `preset.disabledEventTargetIds[]` exists on the node. It is `[]` on every preset node of … (`ch17b-features-editor.md:380`)
  - `U-0904` F-EDT-139 / Unbind one part of a bundle: Not yet observed (`ch17b-features-editor.md:383`)
  - `U-0905` F-EDT-140 / Preset menu on a repeater: No source pairs the menu with a saved node (`ch17b-features-editor.md:384`)

### 21. UIBS-07: Data resource sweep

- **Class and effort:** B, M
- **What to do:** In UI Builder add each stock data resource once: update and delete multiple records, the EVAM three, Multi-table data, the look-up helpers, date helpers, data-driven tabs, route maps, the proxy brokers and a data visualization data resource. Save.
- **What to check:** Read each entry of `sys_ux_macroponent.data`: `definition.id`, `definition.type` and the `inputValues` keys.
- **Settles 9 items (9 tags):**

  - `U-0950` F-EDT-282 / Update or delete multiple records: The broker inputs are `table`, `query` and `templateFields`. `mutates_server_data` is true. Delete … (`ch17b-features-editor.md:709`)
  - `U-0951` F-EDT-290 / Fetch EVAM metadata, Fetch EVAM data, Bind data to component properties: The third broker has the name "Bind data to component prop" on … (`ch17b-features-editor.md:717`)
  - `U-0952` F-EDT-291 / Multi-table data: The broker is `9d736b7b776031104b5497228a1061e8`, a `sys_ux_data_broker_graphql` row. Inputs: `dataSources` … (`ch17b-features-editor.md:718`)
  - `U-0954` F-EDT-295 / Data visualization data resource: Not yet observed (`ch17b-features-editor.md:722`)
  - `U-0955` F-EDT-468 / Look Up Properties, Look Up Scope, Look Up Table Extensions, Look Up Regex: The page entries were not sampled (`ch17b-features-editor.md:725`)
  - `U-0956` F-EDT-469 / Now DateTime, DateConverter: Broker sys_ids: `5d46138853231010c495ddeeff7b121d` (transform; inputs `days`, `months`, `weeks`, `years`, … (`ch17b-features-editor.md:726`)
  - `U-0957` F-EDT-470 / Data Driven Items, Data Driven Tabs Transform: Broker sys_ids: `8e8b6d6353211010cbc2ddeeff7b12cc` (transform; inputs `table`, `element`, … (`ch17b-features-editor.md:727`)
  - `U-0958` F-EDT-473 / Table route map, Build route map: Broker sys_ids: `9d1e7b7db7531010fddc6c91de11a973` (GraphQL; input `routeConfigId`) and … (`ch17b-features-editor.md:730`)
  - `U-0959` F-EDT-474 / Proxy brokers: Service Catalog Glide Form, Client Information, AMB Watcher: Rows of `sys_ux_data_broker_proxy` with empty `props`: … (`ch17b-features-editor.md:731`)

### 22. UIBT-114: Declarative action chain by update set XML

- **Class and effort:** A, M
- **What to write:** Export the rows of tests UIBT-56 and UIBT-57 as XML under new sys_ids, with and without the rows that the platform made on a Table API insert. Add one `sys_declarative_action_group` row.
- **What to check:** After the commit: does the platform make the payload field rows, the mapping row, `sys_ux_form_action` and the layout item. Is `specificity` set. How does the update set name the group row. Does the button work.
- **Settles 5 items (5 tags):**

  - `U-0417` [TEST] The platform added the records in each case. The fifth step was different. The platform made no link row for a declarative form action … (`ch10-actions.md:2173`)
  - `U-0421` - The platform sets `specificity` on a form save. Exports carry the value. A writer should compute it by the pattern in 10.4.6 and 10.9.4. The … (`ch10-actions.md:2312`)
  - `U-0422` - `sys_declarative_action_group` has no parent table. So an update set may not carry a group row as an application file. A writer should point … (`ch10-actions.md:2318`)
  - `U-1105` Payload field rows and payload mapping row of a declarative action: Not tested (`ch18-transpiler.md:2000`)
  - `U-1106` `sys_ux_form_action` and `sys_ux_form_action_layout_item` of a form action: Not tested (`ch18-transpiler.md:2001`)

### 23. UIBT-115: Audience fields

- **Class and effort:** A, M
- **What to write:** Write audiences that differ in one field each: `sys_ux_applicability.roles` only (sys_id), `roles` with a role name, `role_names` in upper case, two audiences on one screen, and two `sys_ux_applicability_m2m_screen.order` values. Add one `sys_ux_list` with no `sys_ux_applicability_m2m_list` row.
- **What to check:** Open the page and the list menu as users with and without each role.
- **Settles 11 items (12 tags):**

  - `U-0106` So the instance still reads `roles` when `role_names` is empty. The help text implies this, and no test proves it. (`ch03-experience-tables.md:1258`; `ch15-security.md:921`)
  - `U-0107` [DOC] The audience row itself, `sys_ux_applicability`, has `active` and no `order`. This link table has both. [PDI] So `order` here is most likely … (`ch03-experience-tables.md:1299`)
  - `U-0108` A user outside the audience fell through to the default variant. `admin` got the audience variant without the role. So the lowest … (`ch03-experience-tables.md:1305`)
  - `U-0366` [GH] A second repository ships six lists and no m2m row at all. [GH] Test UIBT-51 shows one case. [TEST] The user `admin` sees a list that has no … (`ch09-workspaces.md:1036`)
  - `U-0565` - The document says `roles` holds "Role references or sys_id strings". One example in the same document uses `roles: ['admin']`, a role name. The … (`ch13-fluent-sdk.md:1398`)
  - `U-0660` So an audience with `roles` only worked on that instance. This supports the reading above, and it is not our own test. [GH] (`ch15-security.md:936`)
  - `U-0661` The speaker called it a defect of one patch. Its state today is not known. (Context: An older video reports a defect: "Audiences are currently case … (`ch15-security.md:944`)
  - `U-0667` A variant with several audiences fits if the user is in any one of them. The data suggests this, because "Service desk landing page PAR SNC" lists … (`ch15-security.md:1060`)
  - `U-0668` The role of `sys_ux_applicability_m2m_screen.order` in the choice is also not stated. (Context: The data suggests this, because "Service desk landing … (`ch15-security.md:1061`)
  - `U-0670` That field expects sys_ids, so a name there may not work. (Context: One document example writes `roles: ['admin']`, a role name. The build writes … (`ch15-security.md:1102`)
  - `U-1084` - In one real app, only one of two lists has an audience row. [GH] So the m2m row may be optional. Test UIBT-51 confirms it for `admin`: a list with … (`ch18-transpiler.md:1270`)

### 24. UIBS-08: Scripted values, formulas and breakpoint values (planned as B1-13)

- **Class and effort:** B, M
- **What to do:** In UI Builder add a scripted property, a formula with `PICK`, `RANGE`, `SUM`, `TRANSLATE` and one array condition, a translated text inside a formula, and a script for a handler payload. Set one property and Hide component for one breakpoint. Then delete the component.
- **What to check:** When the builder writes `inlineScript` and when `scriptSysId`. The stored operator names. The script row name `<elementId>/<queryId>/<property>`. Whether the `sys_ux_client_script` row stays after the delete.
- **Settles 8 items (8 tags):**

  - `U-0237` We did not find `PICK`, `RANGE`, `SUM`, `TRANSLATE` or the array operators in stored pages. We could not confirm their stored names. (`ch05-data.md:2563`)
  - `U-0257` `now_default` is the id for the default case, with no breakpoint. The row has `type=transform`, `target=macroponent` and `script_api_version=2.0.0`. … (`ch06-scripts-events.md:355`)
  - `U-0756` A breakpoint override mark vanished when the same value was set on desktop. It is not known whether that is intended. (`ch16-lifecycle.md:2888`)
  - `U-0892` F-EDT-092 / Visibility for one breakpoint: No sample shows `isHidden` with a breakpoint value. A property value per breakpoint uses the type … (`ch17b-features-editor.md:272`)
  - `U-0894` F-EDT-115 / Formula: PICK, RANGE, SUM, TRANSLATE: Not yet observed in stored JSON (`ch17b-features-editor.md:329`)
  - `U-0895` F-EDT-116 / Formula: array conditions: Not yet observed in stored JSON (`ch17b-features-editor.md:330`)
  - `U-0899` In the GitHub sample 63 scripted values use `scriptSysId` and 19 are inline. Of the 19 inline values, 10 have `apiVersion` `2.0.0` and 9 have … (`ch17b-features-editor.md:366`)
  - `U-0987` F-EDT-402 / Translation in a formula: Not yet observed in stored JSON (`ch17b-features-editor.md:933`)

### 25. UIBT-116: A named application in global scope (case B) and name clashes

- **Class and effort:** A, M
- **What to write:** Import set C and one transform data broker into the named global application of test UIBT-03, by update set XML. Write a true Global broker and client script include with the same `api_name`.
- **What to check:** `sys_package`, `api_name` and `unique_name` after the commit. The Roles text in UI Builder. Which of the two rows with one `api_name` a page gets.
- **Settles 11 items (11 tags):**

  - `U-0583` - In application B the `api_name` starts with `global.`. A row of true Global with the same name would have the same `api_name`. We did not test such … (`ch13-fluent-sdk.md:2956`)
  - `U-0597` No test shows a case B experience that has a route ACL. So we do not know the Roles text for that case. (`ch14-scopes.md:435`)
  - `U-0601` `sys_ux_client_script_include.api_name` in case A and case B: [TEST] (`ch14-scopes.md:600`)
  - `U-0602` `sys_ux_applicability.api_name` in case A and case B: [TEST] (`ch14-scopes.md:601`)
  - `U-0603` [PDI] One pair of rows on the instance still shares `mobile_card_builder/patterns`, so some load path does not run the rule. [PDI] No test created … (`ch14-scopes.md:609`)
  - `U-0610` The application record already existed on the instance. The case A column is proven the same way, with 29 Global sets. [TEST] Case B was not imported. (`ch14-scopes.md:796`)
  - `U-0623` `api_name` on brokers: `global.<name>` expected (`ch14-scopes.md:1248`)
  - `U-0629` - Whether `unique_name` always starts with the application `sys_id`. One Share file and one GitLab repository show it. (`ch14-scopes.md:1278`)
  - `U-0632` - What happens when a case B row and a true Global row have the same `api_name`. (Context: - Whether a data broker made in UI Builder gets `api_name` … (`ch14-scopes.md:1281`)
  - `U-1112` - Names can collide with true Global rows. A broker `global.Lanes` in the app and a broker `global.Lanes` in Global would share one api name. Nobody … (`ch18-transpiler.md:2258`)
  - `U-1113` …he create script of 18.7.8 would write `x.<company code>.<path>.*`, because the selected application is not Global. [PDI] The rename rule of 18.7.8 … (`ch18-transpiler.md:2260`)

### 26. UIBT-117: Viewports, sub pages and app-level routes

- **Class and effort:** A, M
- **What to write:** Write (1) a sub page with only `sys_ux_macroponent.extension_point`, (2) one with only `sys_ux_app_route.extension_point`, (3) a viewport inside a sub page, (4) a modal viewport with a `defaultRoute` that no route has, (5) a route with an empty `parent_macroponent` and `parent_macroponent_composition_element_id` = `contextual_sidebar`, (6) a sub page route with `optional_parameters`.
- **What to check:** Which sub pages load. What the missing default route shows. On which record pages the app-level tab shows.
- **Settles 11 items (14 tags):**

  - `U-0073` Some routes have an empty `parent_macroponent` and a set element id. [PDI] Examples are `collaborate` and `requestor-info` with the element … (`ch02-architecture.md:575`)
  - `U-0087` How does a route with an empty `parent_macroponent` and a set element id resolve?: Read as an app-level addition to a named viewport. (`ch02-architecture.md:1356`)
  - `U-0098` These rows seem to feed a named viewport that any page may have. The exact rule is not confirmed. [PDI] (`ch03-experience-tables.md:582`)
  - `U-0186` The rule that resolves those routes is not known. (Context: Five of these routes have no parent macroponent and still name an element id. The ids are … (`ch04-macroponent.md:3057`)
  - `U-0189` Whether both fields are needed together is not tested. (Context: Examples are "share-list" and "new-list-modal" in the collection "List page modals". … (`ch04-macroponent.md:3236`)
  - `U-0207` - Whether a sub page needs `sys_ux_macroponent.extension_point`, `sys_ux_app_route.extension_point`, or both. (`ch04-macroponent.md:3908`)
  - `U-0321` Whether viewports nest is not known. [VID PwZLd2phUZQ 57:47] (Context: Page collections are reusable. [VID 2EV9klT590g 26:56] Sub-pages are bound to … (`ch07-components.md:2485`)
  - `U-0332` - The viewport of the copied list page has the `defaultRoute` `list_modal_page`. The app has no route with that `route_type`. (`ch08-templates-controllers.md:415`; `ch09-workspaces.md:208`; `ch16-lifecycle.md:1174`; `ch18-transpiler.md:2324`)
  - `U-0335` The two statements may describe different kinds of sub page: a plain viewport sub page and a page collection page. No source resolves it. (`ch08-templates-controllers.md:683`)
  - `U-0370` A query on `sys_ux_macroponent` finds no row with that sys_id on the PDI. [PDI] The rows seem to add a tab to any page that has a viewport with that … (`ch09-workspaces.md:1589`)
  - `U-0860` F-SUB-005 / Sub-page parameters: We expect `sys_ux_app_route.optional_parameters` of the sub-page route. No sample shows it (`ch17a-features-experience.md:802`)

### 27. UIBT-118: Responsive rules by hand

- **Class and effort:** A, M
- **What to write:** Write one page that uses the query ids `now_medium` and `now_small` with an empty `form_factors`. Write one with `"reference": "page"` in a custom form factor. Write one with `disableAutoReflow` = `false` and no `queries`. Put a binding inside a `CLIENT_RESPONSIVE_QUERY` value.
- **What to check:** Resize the window from 1800 px down to 400 px. Record the width where each value switches.
- **Settles 6 items (14 tags):**

  - `U-0141` We did not prove that Medium and Small are the query ids `now_medium` and `now_small`. (Context: \| Small (500px) \| 500 px and below \|) (`ch04-macroponent.md:651,2757,3892`; `ch07-components.md:1637`)
  - `U-0180` The GitLab note reads that value as "measure the width of the page, not of the browser window". No source confirms it. [GH] (`ch04-macroponent.md:2688`)
  - `U-0181` What the runtime does when the flag is `false` and the page has no `queries` is not tested. (Context: A node layout can carry its own flag … (`ch04-macroponent.md:2766`)
  - `U-0199` F-EDT-013 / Custom breakpoint: The key is the `queryId` that `queries[]` entries use. No other value of `reference` is in the page samples (`ch04-macroponent.md:3891`; `ch07-components.md:1639,1830`; `ch16-lifecycle.md:2877`; `ch17b-features-editor.md:108`; `ch18-transpiler.md:647`)
  - `U-0233` Both inner values in the example are `JSON_LITERAL`. We did not see a binding inside a `CLIENT_RESPONSIVE_QUERY`. (`ch05-data.md:2328`)
  - `U-0755` - It is not known whether `max-width` is the only condition. (Context: - The meaning of `"reference": "macroponent"` is not confirmed.) (`ch16-lifecycle.md:2878`)

### 28. UIBS-09: What a select, a Save, a duplicate and a delete write

- **Class and effort:** B, S
- **What to do:** Open the page of test UIBT-20. (1) Select the Heading and Save. (2) Change a Heading that was never selected by Table API, then Save without a select. (3) Duplicate a component. (4) Delete a component that has a script. (5) Type a name with an underscore for a client state parameter.
- **What to check:** JSON diff after each step: the origin of `align`, the new `elementId` values, the fate of the `sys_ux_client_script` row, the stored name.
- **Settles 4 items (11 tags):**

  - `U-0192` Whether `align` came from the Save or from selecting the component is not known. (Context: We pressed Save with no property changed. [TEST]) (`ch04-macroponent.md:3458,3474,3902`; `ch17a-features-experience.md:913`; `ch17b-features-editor.md:475`; `ch18-transpiler.md:171,177`)
  - `U-0253` - The builder removed an underscore that a speaker typed in a name. [VID EkVXnbJxhko 24:52] Other videos and platform pages do use names with an … (`ch06-scripts-events.md:195`)
  - `U-0881` F-EDT-051 / Duplicate a component: A second node with a new `elementId`. It keeps children, `propertyValues`, `eventMappings` and `styles`. The exact … (`ch17b-features-editor.md:204`)
  - `U-0882` F-EDT-052 / Delete a component: The node and its entry in `items[]` leave the JSON. No source shows what happens to its `sys_ux_client_script` rows (`ch17b-features-editor.md:205`)

### 29. UIBS-10: Conditional renderer, repeater styles, Utility panel and Dock (B1-09)

- **Class and effort:** B, S
- **What to do:** In UI Builder add a conditional renderer with one condition and one **Always** branch. Turn on **Enable styles** on a repeater. Add one component to the Utility panel root and one to the Dock root.
- **What to check:** Read the `CONDITIONAL` node and `conditionals[]`, the repeater `overrides.layout`, and the key that holds the two roots (`hoistedContent`).
- **Settles 7 items (7 tags):**

  - `U-0152` We did not make a `CONDITIONAL` node in a test, and no exported app has one. (Context: A reader must walk `conditionals[].item` as well as … (`ch04-macroponent.md:1224`)
  - `U-0153` The feature is a test case for the feature catalogue: add the conditional feature in UI Builder and read the saved node. (`ch04-macroponent.md:1226`)
  - `U-0154` So a page gives content, and the app shell shows it in its utility panel. That reading fits the names and the "Utility panel" root in the content … (`ch04-macroponent.md:1310`)
  - `U-0315` No entry in that read has a literal condition. So the samples do not show how the page stores an **Always** condition. (`ch07-components.md:2085`)
  - `U-0318` `overrides.layout` is `null` on the two repeater nodes read from our instance and on one repository sample. [PDI] [GH] It holds a flex layout on the … (`ch07-components.md:2279`)
  - `U-0893` F-EDT-094 / Conditional renderer: A node with `definition` `{"id":null,"type":"CONDITIONAL"}`. `conditionals[]` holds `{"condition":<typed` … (`ch17b-features-editor.md:274`)
  - `U-0907` F-EDT-147 / Enable styles on a repeater: `overrides.layout` of the repeater holds a layout, such as `type` `flex` with `gap`. Without it the sample … (`ch17b-features-editor.md:398`)

### 30. UIBT-119: `TRANSLATION_LITERAL` and `required_translations`

- **Class and effort:** A, S
- **What to write:** Write a page with a message that holds `${x}`, with one extra entry in `sys_ux_macroponent.required_translations` and with one message missing from it. Write it by Table API and by update set XML.
- **What to check:** What the runtime shows for `${x}`. Whether the extra or the missing entry changes the page or the editor.
- **Settles 2 items (3 tags):**

  - `U-0136` The runtime does not show the text `${x}` inside a `TRANSLATION_LITERAL` message. Test UIBT-83 saw this by chance. The message seems to treat … (`ch04-macroponent.md:369`)
  - `U-0197` - `required_translations` should lose "Open incidents". The text is now a `JSON_LITERAL` inside the formula. We did not watch UI Builder remove an … (`ch04-macroponent.md:3854,4108`)

### 31. UIBS-11: Create experience dialog

- **Class and effort:** B, M
- **What to do:** In UI Builder create experiences: with an empty Roles field, with each app shell in the list, in Global and in an `x_` scope.
- **What to check:** Which rows the dialog writes for each shell. Which Portal app shell sys_id it uses. Whether an ACL exists for empty Roles. Whether the scoped run again writes an `ecc_queue_authorization_policy` row to a Global update set.
- **Settles 11 items (17 tags):**

  - `U-0068` Two `ux_route` ACLs with the name `*` then decide, and the user needs `canvas_user` or one of three App Engine Studio roles (section 15.4.9). [TEST] … (`ch02-architecture.md:215`; `ch03-experience-tables.md:237`; `ch15-security.md:128`; `ch17a-features-experience.md:377`)
  - `U-0071` F-EXP-009 / App shell: Portal App Shell: On a Table API insert the instance filled `parent_app` with "UXR Base Unified App" … (`ch02-architecture.md:338,1365`; `ch03-experience-tables.md:149`; `ch17a-features-experience.md:369`)
  - `U-0121` The row is in scope `global`. Its fields name the scope `sn_uibtk_api` and a `sysevent_script_action` as the initiator. [TEST] The Global run has no … (`ch03-experience-tables.md:2358`)
  - `U-0658` **Limits of this test.** It ran on one PDI. No non-admin user opened the Fluent page `/x/906694/uibm-t80/home`. The empty **Roles** field of the … (`ch15-security.md:751`)
  - `U-0685` The Global run shows no such row. We did not find the reason. (Context: So one Create > Experience step in a scoped app can leave a row in a Global … (`ch16-lifecycle.md:263`)
  - `U-0772` 19: Not known. (`ch16-lifecycle.md:3154`)
  - `U-0800` F-EXP-005 / URL path must be unique: No new row. What the UI Builder dialog shows: not yet observed (`ch17a-features-experience.md:365`)
  - `U-0801` F-EXP-007 / App shell: Breadcrumb App Shell: We expect `root_macroponent` = `e341e22cc32e2010ea04a5a1d840dd02`. Other rows that UI Builder writes for … (`ch17a-features-experience.md:367`)
  - `U-0802` F-EXP-008 / App shell: Header App Shell: We expect `root_macroponent` = `9d9670b0c30320109fe6a0f89d40dd97`. Other rows: not yet observed (`ch17a-features-experience.md:368`)
  - `U-0803` F-EXP-010 / App shell: UXR Base Experience Shell: `root_macroponent` = `76a83a645b122010b913030a1d81c780`. Test UIBT-13 wrote this value. The … (`ch17a-features-experience.md:370`)
  - `U-0808` F-EXP-030 / Other app shell rows: The other `chrome` rows are shells of single products, such as Form Builder App Shell and Workflow Studio Appshell. … (`ch17a-features-experience.md:390`)

### 32. UIBS-12: Experience settings sweep (planned as B1-16)

- **Class and effort:** B, M
- **What to do:** On one test experience change each setting once and save after each: title, description, URL path, landing path, roles, theme, side navigation, notifications, global search, alerts, utilities. Try to change the app shell.
- **What to check:** The rows that each save touches. `sys_ux_page_property.type` of `chrome_toolbar`. Whether the route ACL is renamed with the path.
- **Settles 13 items (22 tags):**

  - `U-0111` The last row is an inference from one shared second in the time stamps. (Context: `chrome_header` and `chrome_footer` change. \| [GH] \|) (`ch03-experience-tables.md:1486,2876`; `ch09-workspaces.md:145`; `ch11-next-experience.md:2068`; `ch16-lifecycle.md:1196`; `ch17a-features-experience.md:423,440`; `ch17c-features-workspace.md:202`)
  - `U-0358` F-SET-023 / `chrome_toolbar` must have the type `json`: `sys_ux_page_property.type` = `json`. A 2024 repository shows that UI Builder wrote `json` … (`ch09-workspaces.md:551`; `ch17a-features-experience.md:424`; `ch17c-features-workspace.md:177`)
  - `U-0804` F-EXP-012 / App shell cannot change later: Not checked on a current release (`ch17a-features-experience.md:372`)
  - `U-0813` F-SET-013 / General: title: We expect `sys_ux_page_registry.title`. If `sys_ux_app_config.name` also changes: not yet observed (`ch17a-features-experience.md:414`)
  - `U-0814` F-SET-014 / General: description: `sys_ux_app_config.description` exists. Which field UI Builder writes: not yet observed (`ch17a-features-experience.md:415`)
  - `U-0815` F-SET-015 / General: URL path: We expect `sys_ux_page_registry.path`. If UI Builder renames the route ACL: not yet observed (`ch17a-features-experience.md:416`)
  - `U-0816` F-SET-016 / Landing path: We expect `sys_ux_app_config.landing_path`. Not yet observed for a change (`ch17a-features-experience.md:417`)
  - `U-0817` F-SET-017 / Roles and access controls: We expect `sys_security_acl_role` rows. Not yet observed for a change (`ch17a-features-experience.md:418`)
  - `U-0818` F-SET-021 / Branding and theming: Theme records: see Chapter 11. What UI Builder writes for a picked theme: not yet observed (`ch17a-features-experience.md:422`)
  - `U-0819` F-SET-025 / Notifications: Not yet observed (`ch17a-features-experience.md:426`)
  - `U-0820` F-SET-026 / Global search: Not yet observed (`ch17a-features-experience.md:427`)
  - `U-0821` F-SET-027 / Configure alerts: Not yet observed for UI Builder (`ch17a-features-experience.md:428`)
  - `U-1006` F-WSP-037 / Utilities settings: The demo did not show the records. They are likely keys of `chrome_header` (`ch17c-features-workspace.md:189`)

### 33. UIBT-120: Cross-scope rules

- **Class and effort:** A, M
- **What to write:** In scope `x_906694_tt10` write a `package_private` client script include, a `private` = `true` transform broker, and a broker script that reads a Global table. Use them from a Global page and from a page of a second `x_` scope. Run a scoped script that inserts into a UX table with `create_access` = `false`.
- **What to check:** Which import and which binding the platform refuses. Whether `sys_scope_privilege` rows appear.
- **Settles 12 items (16 tags):**

  - `U-0258` [PDI] A scoped app can import a platform include only when its `access` is `public`. That rule follows from the choice label "All application … (`ch06-scripts-events.md:515`)
  - `U-0615` No test ran a scoped server script that inserts into a closed table. The expected result is a refusal. (`ch14-scopes.md:1048`)
  - `U-0616` No test ran the broker scripts, so no test exercised runtime tracking. (Context: \| C \| 0 \| `permissive` \|) (`ch14-scopes.md:1089`)
  - `U-0617` For case B, the expected number of rows is zero, because the scope string is `global`. (`ch14-scopes.md:1089`)
  - `U-0618` - Whether `package_private` on a client script include separates the application from true Global. (Context: - What happens when a case B row and a … (`ch14-scopes.md:1122,1282,1301`; `ch15-security.md:1459`; `ch18-transpiler.md:2406`)
  - `U-0619` - In case B the include has the prefix `global.` but belongs to the application id. The check could use the scope string or the scope id. If it uses … (`ch14-scopes.md:1123`)
  - `U-0620` `sys_ux_data_broker.private` is a boolean. Its hint says: "Mark private to keep hidden from selection menus". [PDI] 79 of 1,765 brokers are private. … (`ch14-scopes.md:1127`)
  - `U-0625` - Whether a Global client script or broker script meets any cross-scope check when it touches scoped tables. (`ch14-scopes.md:1270`)
  - `U-0633` - Whether runtime tracking ever creates `sys_scope_privilege` rows for it. (Context: - Whether `package_private` on a client script include separates … (`ch14-scopes.md:1283`)
  - `U-0639` - Whether a scoped server script can insert into a table with `create_access=false`. (Context: - Which scope the rows land in when a developer … (`ch14-scopes.md:1298`)
  - `U-0640` - Whether an `x_` broker script that reads a Global table creates `sys_scope_privilege` rows. (Context: - Whether a scoped server script can insert … (`ch14-scopes.md:1299`)
  - `U-0641` - Whether a page in one scope can bind a `private=true` broker of another scope. (Context: - Whether an `x_` broker script that reads a Global table … (`ch14-scopes.md:1300`)

### 34. UIBT-121: Navigation payloads and URL parameter forms

- **Class and effort:** A, S
- **What to write:** Use the page of test UIBT-34. Send payloads with a required field under `params`, with `navigationOptions`, and with `external`. Open one page with `/params/selectedTabIndex/4` and with `/params/selected-tab-index/4`.
- **What to check:** Which payload replaces the current tab and which opens a new one. Which URL form the page reads.
- **Settles 3 items (3 tags):**

  - `U-0097` - Another page of the documentation gives `/record/incident/12345/params/selectedTabIndex/4`. That example keeps the camelCase name. [DOC] So the … (`ch03-experience-tables.md:459`)
  - `U-0271` - One video filled a required `table` parameter under `params`, and the navigation still worked. This goes against the rule above. [VID 4RE0EzG6bjk … (`ch06-scripts-events.md:1937`)
  - `U-0272` - One speaker says a key in the payload makes the target replace the current page. Without it, the target opens in a new workspace tab. The notes do … (`ch06-scripts-events.md:1938`)

### 35. UIBT-122: Context values and root component config

- **Class and effort:** A, S
- **What to write:** Write a page that shows `appId`, `headerConfigId`, `highlightedValueConfigId`, `routeParentTables` and the `session` values. Set `root_component_config` on the page and a different `sys_ux_screen.macroponent_config`.
- **What to check:** Which values the shell supplies. Which of the two config values wins. What `session` shows during impersonation.
- **Settles 4 items (4 tags):**

  - `U-0138` Either the value is unset there or the app shell supplies it. (Context: They are `appId`, `headerConfigId`, `highlightedValueConfigId` and … (`ch04-macroponent.md:420`)
  - `U-0184` How the platform joins the page value, the screen value and the template default is not stated. (Context: A page can also set a root property in its … (`ch04-macroponent.md:3014`)
  - `U-0204` - How the platform joins `root_component_config` of the page, `sys_ux_screen.macroponent_config` and the Page Template defaults. (`ch04-macroponent.md:3905`)
  - `U-1050` F-WSP-295 / Impersonation: The header border and the avatar change colour and show an icon. The page context value `session` tells a page that … (`ch17c-features-workspace.md:581`)

### 36. UIBT-123: Presets written by hand

- **Class and effort:** A, M
- **What to write:** Extend the page of test UIBT-44: a preset node with a value in `propertyValues` that the preset also sets, a preset that names two controllers in `controller_dependencies`, and one id in `preset.disabledEventTargetIds`.
- **What to check:** Which value shows. How the node finds each controller. Whether the disabled mapping stops.
- **Settles 3 items (3 tags):**

  - `U-0317` A node with a preset usually has `"propertyValues":{}`. [GH] One node on our instance has a preset and also two values in `propertyValues`: … (`ch07-components.md:2185`)
  - `U-0340` Every preset on the instance names at least one controller, in `controller` or in `controller_dependencies`. [PDI] How a composition node maps each … (`ch08-templates-controllers.md:1584`)
  - `U-0863` The scripted condition sample in F-VAR-012 reads the address `sowrecordctrl`, `inputs`, `inputTable`. Its first part equals the `depKey` above. [PDI] … (`ch17a-features-experience.md:858`)

### 37. UIBS-13: Styles and layout panels

- **Class and effort:** B, M
- **What to do:** In UI Builder set one style in each part of the Styles tab, add a style class, distribute columns evenly, set wrap in the advanced layout options, pick a free layout, pick CSS grid areas, set body scroll. Edit the Styles panel of a node that has a flat `styles` map.
- **What to check:** Which of the three style places each control writes. `sys_ux_macroponent.style_config`. How a node names its class. Whether the flat map is dropped.
- **Settles 11 items (11 tags):**

  - `U-0203` - Whether an edit in the Styles panel drops a flat `styles` map (test UIBT-41 did not try it). (Context: Test UIBT-32 showed that selecting a node … (`ch04-macroponent.md:3903`)
  - `U-0312` The notes do not show which control of the Styles tab writes to which of the three places. (Context: The values are strings. [SHARE] On our instance … (`ch07-components.md:1906`)
  - `U-0313` `rules`: An array. Empty in every sample. (`ch07-components.md:1970`)
  - `U-0314` The words `default` and `base` suggest other keys for breakpoints and states. No sample shows one. (Context: Its classes are `display-chat-shell` and … (`ch07-components.md:1987`)
  - `U-0883` F-EDT-059 / Distribute columns evenly: Equal `width` values. The stored result was not sampled (`ch17b-features-editor.md:227`)
  - `U-0884` F-EDT-063 / Advanced layout options: CSS keys in the `styles` of the layout part. The exact key for wrap was not sampled (`ch17b-features-editor.md:231`)
  - `U-0885` F-EDT-066 / Free layout and 12-column layout: Not yet observed (`ch17b-features-editor.md:234`)
  - `U-0886` F-EDT-069 / Update layout wizard: The page moves from the old slot layout to flex or grid. The speaker guesses at the rule (`ch17b-features-editor.md:237`)
  - `U-0887` F-EDT-070 / CSS grid areas: A template grid stores `grid-template-areas` and items with `"styles":{"grid-area":"column1"}`. The link to this option … (`ch17b-features-editor.md:238`)
  - `U-0888` F-EDT-071 / Body scroll: Not yet observed (`ch17b-features-editor.md:239`)
  - `U-0889` F-EDT-082 / Style class: `sys_ux_macroponent.style_config` holds `{"classes":[{"name":"background-light-blue","default":{"base":{...}}}]}`. How a … (`ch17b-features-editor.md:255`)

### 38. UIBS-14: Test values and URL parameters (planned as B1-14)

- **Class and effort:** B, S
- **What to do:** In UI Builder set a test value for a URL parameter and for Hide component. Press Apply, then Save. Add a parameter named `my param`. Delete the `sys_uib_screen_test_values` row and open the page again.
- **What to check:** `sys_uib_screen_test_values.macroponent_config` after Apply and after Save. The `mandatory` flag in `props`. Whether the editor needs the row.
- **Settles 12 items (12 tags):**

  - `U-0840` F-PAR-002 / Required parameter becomes a page property: The page reads it as `@context.props.<name>`. The SOW sample has `"mandatory": false`. A copy … (`ch17a-features-experience.md:657`)
  - `U-0841` F-PAR-006 / Optional parameter: A copy of Standard record in a public repository has a `props` entry for each optional parameter, with `"mandatory":` … (`ch17a-features-experience.md:661`)
  - `U-0842` F-PAR-007 / Parameter name rule: Type `my param` in the wizard. Not checked by us (`ch17a-features-experience.md:662`)
  - `U-0843` F-PAR-008 / Parameters apply to all variants: We expect the same `props` entries on each variant macroponent. Not yet observed (`ch17a-features-experience.md:663`)
  - `U-0844` F-PAR-009 / Access controls step: Not yet observed (`ch17a-features-experience.md:664`)
  - `U-0864` F-PRV-002 / Set test values for parameters: In one public repository the keys of the map are exactly the names in `sys_ux_app_route.fields` and … (`ch17a-features-experience.md:892`)
  - `U-0865` F-PRV-009 / Open needs a test value: Not checked on a current release (`ch17a-features-experience.md:899`)
  - `U-0866` F-PRV-010 / Preview does not follow impersonation: Not checked by us (`ch17a-features-experience.md:900`)
  - `U-0874` F-EDT-011 / URL parameter test values: Its keys are the names in `sys_ux_app_route.fields` and `sys_ux_app_route.optional_parameters` of that page. … (`ch17b-features-editor.md:106`)
  - `U-0875` F-EDT-011 / URL parameter test values: . No write test links a row to the **Apply** click yet (`ch17b-features-editor.md:106`)
  - `U-0891` F-EDT-091 / Test value for visibility: The test value changes only the stage. Where it is stored is not yet observed (`ch17b-features-editor.md:271`)
  - `U-0991` F-EDT-416 / Page collection test values: Not yet observed (`ch17b-features-editor.md:952`)

### 39. UIBT-124: Nested repeaters

- **Class and effort:** A, S
- **What to write:** Write a page with a repeater inside a repeater. Bind an inner label to the outer item with a `CONTEXT_BINDING` of category `parent`, and to the inner item with `REPEATER_ITEM_BINDING`.
- **What to check:** The text of each inner row.
- **Settles 3 items (3 tags):**

  - `U-0137` `parent` seems to read the item of the outer repeater when repeaters nest. No source states that. (Context: Instance rows add `parent` (10 uses in 2 … (`ch04-macroponent.md:408`)
  - `U-0319` [VID cXkMWtMmHL8 14:00] The inner array must use `@item`, not `results[0]`. [VID EkVXnbJxhko 47:13] One video reports that the picker of an inner … (`ch07-components.md:2309`)
  - `U-0906` F-EDT-146 / Nested repeater: The inner `repeatWith` holds a `REPEATER_ITEM_BINDING` or a script. The stored inner value was not sampled (`ch17b-features-editor.md:397`)

### 40. UIBT-125: `{{sysIds}}` with more than one selected row

- **Class and effort:** A, S
- **What to write:** No new rows. Use the page of test UIBT-58b.
- **What to check:** Select two and three list rows and click the action. Log the type and the value of `sysIds` in the handler.
- **Settles 2 items (5 tags):**

  - `U-0415` 51. What does `{{sysIds}}` hold when a user selects more than one list row? Test UIBT-58b selected one row. (`ch10-actions.md:2003,2326`; `ch18-transpiler.md:1451,2447`)
  - `U-0416` Not covered: an update set import, a user other than `admin`, and a selection of more than one row. (Context: The test also confirms one point of … (`ch10-actions.md:2161`)

### 41. UIBT-126: Action bar rules: specificity, layouts and UI actions

- **Class and effort:** A, M
- **What to write:** Insert declarative action assignments and `sys_ux_form_action_layout` rows for a base table, a child table, a view and a workspace. Set `color` on the layout item and another `variant` on the link row, and two different `order` values. Set `use_layout_items_only` both ways. Add a UI action with and without `format_for_configurable_workspace`.
- **What to check:** The `specificity` that the platform stores for each row. Which row, which colour and which order the action bar uses. Whether actions outside the layout show.
- **Settles 10 items (23 tags):**

  - `U-0374` `client`: With `true`, the workspace runs `client_script_v2` where the classic form runs `onclick`. This is a reading of the samples. (`ch09-workspaces.md:1864`; `ch10-actions.md:1242`)
  - `U-0375` - Whether `format_for_configurable_workspace` is needed for a UI action in a layout. (Context: - The effect of `use_layout_items_only`. The platform … (`ch09-workspaces.md:1895`; `ch10-actions.md:1281,2330`; `ch17c-features-workspace.md:492`)
  - `U-0391` F-WSP-208 / Specificity: `specificity`. The values on dev435256 fit one pattern. The tens digit is the depth of the table. The units digit is 1, plus … (`ch10-actions.md:287,1036,2333`; `ch17c-features-workspace.md:442`)
  - `U-0392` 688 of the 701 rows fit the units digit rule. 6 rows have a view or a workspace and still end in 1. 7 rows have neither and end in 2. [PDI] So the … (`ch10-actions.md:307`)
  - `U-0393` The rule that picks the winning row at run time is not tested. (Context: [PDI] So the rule is a close guess, not a proven formula.) (`ch10-actions.md:309`)
  - `U-0403` `use_layout_items_only` has no hint. By its name, a true value shows only the listed items. Other actions that apply to the table do not join the bar. (`ch10-actions.md:1059,1076,2329`; `ch17c-features-workspace.md:485`)
  - `U-0404` When an author saves a new layout, the platform adds layout items for the default buttons. Two videos count 11 items, such as Save, Delete and … (`ch10-actions.md:1074`)
  - `U-0405` - Which of `color` and `variant`, and of the two `order` fields, the action bar uses. (Context: - Which row wins when several assignments, layouts or … (`ch10-actions.md:1128,1621,2328`; `ch17c-features-workspace.md:480`)
  - `U-0406` The group form has a button **Upgrade Group**. It swaps the glide list for a many-to-many related list named **Form actions in group**. "This upgrade … (`ch10-actions.md:1156`)
  - `U-0424` - Which row wins when several assignments, layouts or mappings match. (Context: - What `{{sysIds}}` holds when a user selects more than one list row. … (`ch10-actions.md:2327`)

### 42. UIBT-127: Declarative actions at runtime: odd cases

- **Class and effort:** A, M
- **What to write:** Write actions that (1) are not experience restricted, (2) use a token with no model field row, (3) have an empty implementation type, (4) call `action.setRedirectURL` in a server script, (5) sit on a page whose `handled_events` lacks the target event, (6) use the macroponent relay field of section 10.8.7.
- **What to check:** Whether each button shows in a workspace and in Core UI, and what a click does.
- **Settles 8 items (8 tags):**

  - `U-0387` Declarative actions work only in UI Builder experiences. They do not work in the core UI or in Service Portal. [VID Nk7iHn38AD0 2:27] One video … (`ch10-actions.md:19`)
  - `U-0388` The Evam model defines no model fields. But real Evam payloads use the tokens `{{table}}`, `{{sys_id}}` and `{{sysId}}`. [GH] [SHARE] So a token can … (`ch10-actions.md:129`)
  - `U-0400` It is a glide_list of `sys_declarative_action_model_definition`. A macroponent with this field relays client actions of the listed models as its own … (`ch10-actions.md:912`)
  - `U-0419` [PDI] So the object `action` exists in a declarative server script. A related list script on the instance uses `gs.setRedirect(current);`. [PDI] What … (`ch10-actions.md:2238`)
  - `U-0423` The target event must be in `handled_events` of the new page. UI Builder writes the rows this way on a template copy. [GH] A writer needs only the … (`ch10-actions.md:2319`)
  - `U-0425` - The exact effect of `action.setRedirectURL` in a declarative server script. (Context: Test UIBT-59 set the flag and needed no layout. The test did … (`ch10-actions.md:2331`)
  - `U-1044` F-WSP-191 / Empty implementation type: 33 rows on dev435256 have an empty `declarative_action_type`. All are List or Related List actions. What they … (`ch17c-features-workspace.md:410`)
  - `U-1045` F-WSP-431 / Pre-filled new record from a list button: That template has two `query` keys: `params.query` and `additional_data.query` (see the JSON … (`ch17c-features-workspace.md:455`)

### 43. UIBT-128: Data broker ACL variants

- **Class and effort:** A, M
- **What to write:** Write `ux_data_broker` ACLs with no role, with a filled failure result field, and none at all for a GraphQL broker and a composite broker.
- **What to check:** Call each broker from a page as `admin`, as a role holder and as a user with no role. Record the status and the output.
- **Settles 6 items (6 tags):**

  - `U-0219` We think that table ACLs and field ACLs protect the data of GraphQL data brokers. We did not prove it. (`ch05-data.md:1279`)
  - `U-0220` So application authors ship GraphQL and composite data brokers with no execute ACL. We did not run those applications. [GH] (`ch05-data.md:1293`)
  - `U-0221` That is what the help text of the field says. [PDI] With an empty field the output is empty, and the error is "ACL failed for data_broker with no … (`ch05-data.md:1324`)
  - `U-0653` For GraphQL and composite data brokers, the table and field ACLs may be the only gate. The GraphQL layer for records applies them. This is a reading … (`ch15-security.md:497`)
  - `U-0654` The notes do not say how the platform decides for that row. (Context: One row has no role, no security attribute, no script and no condition. Its … (`ch15-security.md:535`)
  - `U-0655` - It is not sure that the ACL needs a role. One presenter added none. [VID KhySvnQ0j28 19:12] (Context: - To make the next ACL, copy the first one … (`ch15-security.md:566`)

### 44. UIBT-129: Stock data resources written by hand

- **Class and effort:** A, M
- **What to write:** Write `data` entries for Look up multiple records with a dot-walked order field, Aggregation Query, Glide Form with `forcedViewName`, a scriptlet broker, and a look-up whose `encodedQuery` holds a `CONTEXT_BINDING`.
- **What to check:** The output address of each (`@data.<id>...`). Where the scriptlet runs (network tab). Whether the forced view shows.
- **Settles 5 items (5 tags):**

  - `U-0216` We did not test where a scriptlet runs. (Context: - The platform scriptlets use no server API. [PDI]) (`ch05-data.md:957`)
  - `U-0222` One speaker could not order by a dot-walked field. He did not say what failed. (Context: To page through rows, bind **Pagination offset** and **Max … (`ch05-data.md:1483`)
  - `U-0223` The count is under `@data.<id>.output.data`. We did not capture the full path. (Context: The usual use is a total row count for pagination. The … (`ch05-data.md:1670`)
  - `U-0224` One speaker says that you set a forced form view on the "Glide Form" data resource, not on the Form component. The stored input key `forcedViewName` … (`ch05-data.md:1815`)
  - `U-0250` 26: [VID cdXXnohwDyY 19:44] (`ch05-data.md:3431`)

### 45. UIBT-130: What an export writes

- **Class and effort:** A, S
- **What to write:** No new rows. Export one row of each UX table as XML from the instance, and one update set with a `sys_declarative_action_group` change.
- **What to check:** Which payloads carry the trailing `sys_translated_text` child or a `sys_es_latest_script` child, how often the parent element repeats, and whether `sys_update_xml.update_set` is empty in a retrieved file.
- **Settles 10 items (11 tags):**

  - `U-0123` [SHARE] The tables with the child are the ones with a translated field, except `sys_ux_page_registry`, which has a translated `title` and no child. … (`ch03-experience-tables.md:2845`)
  - `U-0134` We do not know what decides whether this element is present. (Context: The query names the `sys_id` of the macroponent. [TEST]) (`ch04-macroponent.md:260`)
  - `U-0202` - What decides the trailing `sys_translated_text` element in the update XML. (Context:) (`ch04-macroponent.md:3899`; `ch18-transpiler.md:2180`)
  - `U-0244` Four of the 19 transform payloads carry a second child element, `<sys_es_latest_script action="INSERT_OR_UPDATE">`. We do not know what decides that. … (`ch05-data.md:3288`)
  - `U-0680` We did not test how an update set names a change to this table. (Context: So a row of this table has no `sys_scope`, no `sys_package` and no … (`ch16-lifecycle.md:87`)
  - `U-0693` - The parent element appears more than once in all three files. The reason is not known. (Context: - The rows of one child stand together in the … (`ch16-lifecycle.md:548`)
  - `U-0694` `sys_update_xml.update_set`: (`ch16-lifecycle.md:565`)
  - `U-0695` It is not known what decides this element on a macroponent payload. (Context: \| `sys_security_acl`, `sys_security_acl_role` \| Not counted in the … (`ch16-lifecycle.md:639`)
  - `U-0760` 3: Not known. (`ch16-lifecycle.md:3138`)
  - `U-0768` 15: Not tested. (`ch16-lifecycle.md:3150`)

### 46. UIBT-131: Deletes and data rows in an update set

- **Class and effort:** A, S
- **What to write:** Import a `sys_update_xml` row with `action` = `DELETE` for one UIBM page. Import a `sys_metadata_delete` row for a second one. Wrap one row of a UX data table in `sys_metadata_link` inside a scoped app.
- **What to check:** Whether each target row is gone after the commit. Whether the linked data row travels with the app.
- **Settles 5 items (6 tags):**

  - `U-0706` We did not test it with a UX data table. (Context: So this table could ship rows of the 12 data tables in 16.2.2 with an app.) (`ch16-lifecycle.md:1029`)
  - `U-0712` We did not test whether an import of a `sys_metadata_delete` row by update set deletes the target record. (`ch16-lifecycle.md:1376,3116`)
  - `U-0759` 27. Wrap a data row in a `sys_metadata_link` row when it must travel with the app. Treat this as not tested for UX data tables. [GH] (`ch16-lifecycle.md:3122`)
  - `U-0776` 27: Not tested. (`ch16-lifecycle.md:3162`)
  - `U-0780` 31: Not tested. (`ch16-lifecycle.md:3166`)

### 47. UIBS-15: Page settings, variants and delete

- **Class and effort:** B, M
- **What to do:** In UI Builder rename a page and a variant, duplicate a variant (also a store variant with an `x_` application selected), add a variant from a template, change an audience, delete a page, delete the default variant, press "Update layout" on an old page.
- **What to check:** The rows that each step inserts, updates or deletes, and their scope.
- **Settles 16 items (16 tags):**

  - `U-0102` The same export holds four rows with no route. A first page "home" was made. Its route was deleted four minutes later. The screen collection, the … (`ch03-experience-tables.md:897`)
  - `U-0612` Other speakers give the opposite advice for locked variants: duplicate them "into your own scope". [VID 5fvAfQ3E8dg 48:29] The sources disagree here. … (`ch14-scopes.md:925`)
  - `U-0638` - Which scope the rows land in when a developer duplicates a store variant with an `x_` application selected. (`ch14-scopes.md:1297`)
  - `U-0669` - In that repository, the developer first picked the wrong audience and then corrected it. The row has one update and no second row. [GH] [VID … (`ch15-security.md:1082`)
  - `U-0828` F-PAGE-015 / Page settings: General: We expect `sys_ux_app_route.name`, `.route_type`, `.fields` and `.optional_parameters`. Not yet observed for a … (`ch17a-features-experience.md:553`)
  - `U-0829` F-PAGE-016 / Delete a page: Which rows UI Builder deletes: not yet observed (`ch17a-features-experience.md:554`)
  - `U-0830` F-PAGE-016 / Delete a page: . One public repository has a deleted `sys_ux_app_route` for a first page "Home". Its screen collection, screen, … (`ch17a-features-experience.md:554`)
  - `U-0835` F-PAGE-028 / Update layout: Not yet observed (`ch17a-features-experience.md:566`)
  - `U-0836` F-PAGE-029 / Page vanishes from the list: Not checked on a current release (`ch17a-features-experience.md:567`)
  - `U-0846` F-VAR-003 / Add a variant from a template: Not yet observed (`ch17a-features-experience.md:708`)
  - `U-0847` F-VAR-005 / Name: `sys_ux_screen.name`. We expect `sys_ux_macroponent.name` to follow. Not yet observed for a rename (`ch17a-features-experience.md:710`)
  - `U-0850` F-VAR-020 / Duplicate: One new `sys_ux_screen` row and one new `sys_ux_macroponent` row, as one video says. The copy keeps the order of the original, … (`ch17a-features-experience.md:725`)
  - `U-0851` F-VAR-022 / Warning on duplicate: Duplicate the SOW record variant "SRP Record". The stored message says that duplicated variants do not get … (`ch17a-features-experience.md:727`)
  - `U-0852` F-VAR-023 / Duplicate lost content: Compare the copy with the original. Not checked on a current release (`ch17a-features-experience.md:728`)
  - `U-0853` F-VAR-024 / Create a variant page from a source page: Not yet observed (`ch17a-features-experience.md:729`)
  - `U-0854` F-VAR-030 / Scope, protection policy and last change: `sys_ux_screen.sys_scope`, `.sys_policy` and `.sys_updated_on` are the likely sources (`ch17a-features-experience.md:735`)

### 48. UIBS-16: Page collections and controllers

- **Class and effort:** B, M
- **What to do:** In UI Builder create a page collection for Tabs with one controller. Add two pages. Set a tab label. Add the collection as a sidebar tab. On a form controller flip each switch once.
- **What to check:** `sys_ux_extension_point` fields, the extra keys of section 8.3.5, `controller_dependencies[]`, and the `inputValues` keys of the controller.
- **Settles 9 items (11 tags):**

  - `U-0334` A Share update set holds a longer form with more keys: `appShell`, `controller`, `controllerName`, `inUse`, `isControllerPresent`, `subroutes`, … (`ch08-templates-controllers.md:613`)
  - `U-0336` A video shows the same form with other words. It asks what the collection works with: component = Tabs, then "viewport", then "no controller" or a … (`ch08-templates-controllers.md:729`)
  - `U-0337` The mapping of Label and Id rests on the JSON shape. We did not run a write test. (Context: \| Controllers (several), with Label and Id \| … (`ch08-templates-controllers.md:748`)
  - `U-0812` F-SET-010 / Page collections on the overview: Not seen on our screenshot (`ch17a-features-experience.md:411`)
  - `U-0861` F-WSP-117 / Contextual side panel tab from a page collection: A sub page for each tab. A page collection is a `sys_ux_extension_point` row. The rows … (`ch17a-features-experience.md:819,824`; `ch17c-features-workspace.md:301`)
  - `U-0862` F-PC-008 / Tab label: `sys_ux_app_route.name` is the likely field (`ch17a-features-experience.md:826`)
  - `U-0984` F-EDT-391 / Other form controller switches: `inputValues` keys: `overrideAppContextConfigIds`, `shouldSuppressGlobalEvents`, … (`ch17b-features-editor.md:916`)
  - `U-0986` F-EDT-482 / Other controllers in the picker: The page is in the repository `ServiceNowDevProgram/UI-Builder-Conference-Notes-App`. Which controllers … (`ch17b-features-editor.md:925`)
  - `U-1026` F-WSP-098 / Record count limit: The List controller entries of one export hold `inputValues.rowLimit` and `inputValues.childrenRowLimit`. Both are … (`ch17c-features-workspace.md:270`)

### 49. UIBS-17: Page templates

- **Class and effort:** B, M
- **What to do:** In UI Builder create one page from the Standard record template with "Use template", one simple list page, one Platform Analytics page and one theming preview page.
- **What to check:** Which rows are copies and which are references. The test values that the generator `gr:task` writes. Whether the copy brings rows of other apps.
- **Settles 13 items (13 tags):**

  - `U-0327` The generator value `gr:task` appears next to a `null` test value. It probably tells UI Builder to pick a sample record from the table `task`. No … (`ch08-templates-controllers.md:155`)
  - `U-0328` The keys are the required and the optional properties of the template, in one flat object. The value `task` equals the `testValue` in the template … (`ch08-templates-controllers.md:183`)
  - `U-0330` The row ties a message to one screen record. The two hook types suggest when UI Builder shows it: as a banner or as a pop-up when an author … (`ch08-templates-controllers.md:338`)
  - `U-0331` The reference column rests on the Share evidence in 8.2.8. We did not run a write test for the reference mode. (`ch08-templates-controllers.md:387`)
  - `U-0333` The evidence covers the older dialog with the two options. The current button "Use template" may work in the same way. We did not test it. (`ch08-templates-controllers.md:420`)
  - `U-0825` F-PAGE-003 / Create from a template: A page with the content, the controllers and the URL parameters of the template. The exact rows: not yet observed (`ch17a-features-experience.md:541`)
  - `U-0826` F-PAGE-005 / Template: reference or copy: The copy choice: see F-PAGE-030. The reference choice: not yet observed (`ch17a-features-experience.md:543`)
  - `U-0831` F-PAGE-019 / Simple list page must use the path `simple-list`: Not yet observed (`ch17a-features-experience.md:557`)
  - `U-0832` F-PAGE-020 / Platform Analytics pages: Not yet observed (`ch17a-features-experience.md:558`)
  - `U-0833` F-PAGE-021 / Theming preview page: Not yet observed (`ch17a-features-experience.md:559`)
  - `U-0837` [PDI] One video says a page from a template is a copy that you own and that does not change with the template. [VID UdicyG8LdyY 39:40] The docs … (`ch17a-features-experience.md:613`)
  - `U-0838` `sys_ux_macroponent.handled_events` and `dispatched_events` name shipped `sys_ux_event` rows. The copy made no `sys_ux_event` row. [GH] Two event … (`ch17a-features-experience.md:632`)
  - `U-0839` The value `task` matches `testValue` of the template row in section 6.1. The template gives a `generator` for `sysId`. So UI Builder probably filled … (`ch17a-features-experience.md:642`)

### 50. UIBT-132: Fluent SDK: small open points

- **Class and effort:** A, M
- **What to write:** In a test Fluent app: run `now-sdk deploy`; build `Workspace()` with no `tables`; give `defaultRecordOverrides` a partial entry; write a `sys_ux_list` row with `Record()`; keep the key `override_word_wrap_user_pref`; put page XML in the `metadata` folder; install the transformed source of test UIBT-83 again; change an installed row on a form.
- **What to check:** Build and install result of each. The `sys_update_xml` rows after the form change. Whether `required_translations` is filled.
- **Settles 18 items (18 tags):**

  - `U-0555` The documents name `now-sdk deploy` once in running text. In all other places `deploy` is only the name of an npm script. We do not know if `deploy` … (`ch13-fluent-sdk.md:478`)
  - `U-0556` - The build reads `tables` as an array and has no default for it. Every example in the documents passes `tables`. We do not know what happens with no … (`ch13-fluent-sdk.md:550`)
  - `U-0560` The code reads every field of the generated record from the entry. So an entry should hold every field of that record, not only the changed ones. … (`ch13-fluent-sdk.md:951`)
  - `U-0563` That field hides the row-level declarative actions of a list. Chapter 10 covers it. So `UxListMenuConfig()` cannot set it. An author who needs it … (`ch13-fluent-sdk.md:1262`)
  - `U-0564` The path from the instance back to Fluent writes the key `override_word_wrap_user_pref`. The path from Fluent to the record reads … (`ch13-fluent-sdk.md:1266`)
  - `U-0584` The instance made 4 `sys_update_xml` rows in the update set "Default" of the application. [TEST] So a later change on the instance is a recorded … (`ch13-fluent-sdk.md:2983`)
  - `U-0589` - A second install of the transformed source. We built it but did not install it again. (Context: - Why UI Builder shows "Roles: No roles found" … (`ch13-fluent-sdk.md:3647`)
  - `U-0608` [TEST] So update sets capture such later changes. A real Save in UI Builder on such a page made three `sys_update_xml` rows in the same update set … (`ch14-scopes.md:764`)
  - `U-0635` - The three owner's notes points (literal `scopeId` `"global"`, skipped non-`u_` columns, `require` failures) on the current SDK and release. (`ch14-scopes.md:1286`)
  - `U-0643` - ANSWERED in part [TEST]: update sets capture a later Table API change of a row that a Fluent install created (test UIBT-83, section 14.9.2). A real … (`ch14-scopes.md:1308`)
  - `U-0686` We did not test what happens when a developer later edits those rows by hand. (Context: The result is the same for a scoped app and for a named app … (`ch16-lifecycle.md:334`)
  - `U-0761` 6: Not tested. (`ch16-lifecycle.md:3141`)
  - `U-1013` F-WSP-423 / Translations of a page property: Example: `[ {"message":"Add New Dish","comment":""}, {"message":"Order Food","comment":""} ]`. The … (`ch17c-features-workspace.md:204`)
  - `U-1066` F-WSP-378 / `defaultRecordOverrides`: The generated record takes every field from the override. Whether a partial override works: not confirmed (`ch17c-features-workspace.md:720`)
  - `U-1067` F-WSP-384 / Word wrap key defect: The transform writes the key `override_word_wrap_user_pref`. The build reads `overrideWordWrapUserPref`. The build … (`ch17c-features-workspace.md:726`)
  - `U-1068` F-WSP-401 / `ApplicationMenu()` and modules: `sys_app_application`, `sys_app_module` (`link_type` such as `LIST` or `DIRECT`). A module that opens a … (`ch17c-features-workspace.md:743`)
  - `U-1074` The model writes Fluent for the parts that Fluent has functions for. It writes page content as `Record()` rows in the same project. Or it writes page … (`ch18-transpiler.md:272`)
  - `U-1121` It wrote the new `sys_uib_screen_test_values` row as a `generated/other` file. After the Save the current application of the session was `global`. … (`ch18-transpiler.md:2422`)

### 51. UIBT-133: Fluent SDK: `Acl()` without `name` and broker script fields

- **Class and effort:** A, S
- **What to write:** Write an `Acl()` of type `ux_route` with `table` and `field` and no `name`. Write a transform broker and a scriptlet with inline script text and with `Now.include()`.
- **What to check:** The ACL name on the instance. The script field text on the instance.
- **Settles 4 items (4 tags):**

  - `U-0247` The SDK has script handling for `sys_ux_data_broker_transform` and `sys_ux_data_broker_scriptlet` in its generic record plugin. We do not know the … (`ch05-data.md:3368`)
  - `U-0569` The API document also treats these two types as types with a `name`. [SDK] The SDK documents give no `name:` example for `ux_route`. The naming code … (`ch13-fluent-sdk.md:1824`)
  - `U-0573` [SDK] So the plugin handles script fields of four UX tables in a special way. We do not know the exact effect. (`ch13-fluent-sdk.md:2120`)
  - `U-0656` - The naming code still reads `table` and `field` when `name` is absent. So "will be ignored" may not be exact. (`ch15-security.md:655`)

### 52. UIBT-134: Small keys of the page JSON

- **Class and effort:** A, M
- **What to write:** Write one page that uses `stopPropagation` = `true` on a nested mapping, a client script with an empty `type`, two components bound to one state parameter, `deferred` = `true` and a `cachePolicy` on a data entry, the two viewport keys in `internal_event_mappings`, and a `state_persistence_config` with `persistTo` = `URL`.
- **What to check:** The effect of each key at runtime.
- **Settles 11 items (12 tags):**

  - `U-0161` `stopPropagation`: 165 mappings in 55 instance rows: `null` on 155, a boolean on 10 [PDI] (`ch04-macroponent.md:1462`)
  - `U-0167` `deferred`: 7 entries in 7 instance rows. One more entry spells it `defer` [PDI] (`ch04-macroponent.md:1737`)
  - `U-0168` `CACHE_ONLY` is the only `policy` value seen. The unit of `ttl` is not stated. [PDI] (Context: ```) (`ch04-macroponent.md:1927`)
  - `U-0176` `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED`: [SHARE] 1. At least 20 macroponents on the instance [PDI] (`ch04-macroponent.md:2383,2384`)
  - `U-0183` The exact effect of each key is not stated in a source. (Context: `URL` is the only target value seen in `persistTo`. [PDI]) (`ch04-macroponent.md:2865`)
  - `U-0252` - One stream bound an Input and a Stylized text to one parameter. The editor showed it working, but the runtime page did not load. The speaker did … (`ch06-scripts-events.md:191`)
  - `U-0255` `sys_ux_macroponent.state_persistence_config` has the type `json`. Its help text is "JSON Object, specifying the configuration of the state … (`ch06-scripts-events.md:215`)
  - `U-0256` An empty `type` behaves like `default`. All 38 Share rows with an empty `type` hold a `handler` function. They come from pages copied from older … (`ch06-scripts-events.md:272`)
  - `U-0960` F-EDT-313 / State persistence: The field `sys_ux_macroponent.state_persistence_config` exists. It is empty in every sample. Not yet observed (`ch17b-features-editor.md:773`)
  - `U-0979` F-EDT-368 / Viewport route initialization: The key `MACROPONENT_VIEWPORT_ROUTE_INITIALIZATION_COMPLETED` is in one sample. Not yet observed in the … (`ch17b-features-editor.md:887`)
  - `U-0980` F-EDT-370 / Page handler on a page-level event: A key in `internal_event_mappings`. The exact key was not read for this page (`ch17b-features-editor.md:889`)

### 53. UIBT-135: Read-only sweep 1: page JSON, data and scripts

- **Class and effort:** A, M
- **What to write:** No writes. Read rows on dev435256 that the chapters did not read: node keys marked "Not studied", layout template ids, `parFilters`, `sys_ux_macroponent_rule`, `ext_controller_dep`, the toolbox category, `sys_ux_type` schemas, script bodies, `sn-legacy-screen` in the DOM, `sys_ux_libuxf_endpoint` calls in the network tab.
- **What to check:** Write down each value and close the open point or move it to class D.
- **Settles 32 items (36 tags):**

  - `U-0066` [PDI] Its composition has one element, `legacy_screen_1`. [PDI] That element uses the component `sn-legacy-screen`. [PDI] The component has a prop … (`ch02-architecture.md:149,1357`)
  - `U-0083` The app shell called the plain `/exec` path for the page properties (section 15.4.10). [TEST] The table label says that the rows serve "embeddables". … (`ch02-architecture.md:1342,1368`)
  - `U-0125` Our notes give only the sys_id and the display value of the `ux_route` record. They do not name its table. (`ch03-experience-tables.md:2916`)
  - `U-0131` One video names a module "UX Page Definition" under "Now Experience Framework". [VID d7mRHjudA7w 4:02] (`ch04-macroponent.md:66`)
  - `U-0132` Another video names the module "Macroponent Definitions". [VID sU6qnKndb0o 3:23] (Context: One video names a module "UX Page Definition" under "Now … (`ch04-macroponent.md:67`)
  - `U-0133` We did not read its rows. Chapter 16 covers the check. (Context: `sys_ux_macroponent_rule` has the fields `target_table`, `target_id`, `target_type`, … (`ch04-macroponent.md:132`)
  - `U-0145` `renderStrategy`: Not studied. [PDI] (`ch04-macroponent.md:813`)
  - `U-0146` `addonExtensionPoints`: Not studied. [PDI] (`ch04-macroponent.md:816`)
  - `U-0147` `category`: Not studied. [PDI] (`ch04-macroponent.md:817`)
  - `U-0148` `controllerDependencyMap`: Not studied. [PDI] (`ch04-macroponent.md:818`)
  - `U-0149` `metadata`: Not studied. [PDI] (`ch04-macroponent.md:819`)
  - `U-0156` We did not study the values of the last three forms. (Context: The `conditional` form marks the item of a `CONDITIONAL` node. See 4.4.10. [PDI]) (`ch04-macroponent.md:1407`)
  - `U-0172` - Which table holds layout templates such as `5832fd4d53c31010e6bcddeeff7b12db`. (Context: ## 4.18 Open questions) (`ch04-macroponent.md:2081,3890`)
  - `U-0175` We do not know which record defines `parFilters`. (Context: None of those pages declares `parFilters`. "Page Template" has an empty … (`ch04-macroponent.md:2325`)
  - `U-0182` We have one pair as evidence for the match between `name` and the `dependencies` key. A page has the key `getMapDataController`, and this field uses … (`ch04-macroponent.md:2818`)
  - `U-0185` No file in our evidence has an entry with `"inherited": true`. [GH] [SHARE] (Context: A page's own `props` entries carry `"inherited": false` in … (`ch04-macroponent.md:3017`)
  - `U-0191` A UI Builder assistant rule expects a key that the node lacks. Which key is not known. (Context: Form c gave one console error in the editor: … (`ch04-macroponent.md:3428,3901`)
  - `U-0194` Step 6 names the script target only. We did not read the script body. (Context: 6. The state `hideAISpecialist` starts as `true` and hides … (`ch04-macroponent.md:3726`)
  - `U-0217` We did not trace where the builder reads those inputs from. The macroponent is the likely place. (Context: Pages still store inputs for them. For … (`ch05-data.md:1161`)
  - `U-0225` The picker also has data resources for data visualizations. One speaker names four kinds: indicator, metric-based, table and multi. We could not … (`ch05-data.md:1821`)
  - `U-0279` The script imports the include `global.mergePARFilters`. [PDI] The script body is not in the sources. (`ch06-scripts-events.md:2709`)
  - `U-0289` Only 15 join rows exist for 471 toolbox rows. [PDI] So this table does not hold the category of most components. The notes do not show where UI … (`ch07-components.md:638`)
  - `U-0290` [PDI] By its name, the type "Chrome Header Schema" describes the JSON of the page property `chrome_header`. The notes hold only the start of its … (`ch07-components.md:695`)
  - `U-0291` [PDI] Only `sn_canvas_chrome.chromeHeader` fills `from_type`. It points to "Chrome Header Schema". [PDI] The `$ref` in the sample schema starts with … (`ch07-components.md:721`)
  - `U-0292` An eighth row has the name "Add Alert Notifications Event Interface". The `config_macroponent` names of these eight rows start with … (`ch07-components.md:734`)
  - `U-0300` They use `d24d53f60350de7a652caf3188a46ed2` with the properties `dataSources`, `metrics`, `groupBy` and `chartSize`. [SHARE] These four names are not … (`ch07-components.md:1212`)
  - `U-0305` The template records are not in any update set. [SHARE] On our instance a query of `sys_ux_macroponent` by these sys_ids returns no row. A query of … (`ch07-components.md:1430`)
  - `U-0308` The two sidebar rules point to "Legacy Contextual sidebar" (`5eaab08d6314088e41409c303674622a`). [PDI] The notes do not show whether the Tabs rules … (`ch07-components.md:1739`)
  - `U-0346` Five of the 14 rows belong to the scope `sn_uibtk_events_pa`. That scope is the events pane of the builder. [PDI] The sample row gives the modal … (`ch08-templates-controllers.md:2121`)
  - `U-0347` [PDI] A macroponent lists the interfaces that it implements in `sys_ux_macroponent.interfaces`. The help text reads "Interfaces implemented by this … (`ch08-templates-controllers.md:2123`)
  - `U-0350` We did not decode the rest of a step, such as how one step names the next. (Context: ```) (`ch08-templates-controllers.md:2230`)
  - `U-0352` The field is empty on all 65 Service Operations Workspace pages that we sampled. [PDI] Whether this field holds UI interaction links is not known. (`ch08-templates-controllers.md:2282`)

### 54. UIBT-136: Read-only sweep 2: business rule scripts and lifecycle tables

- **Class and effort:** A, M
- **What to write:** No writes. Read the business rule scripts and script includes that chapter 18 marks "Script not read", the service worker scripts, `sys_ux_macroponent_rule.tests`, and the code that writes the route ACL at create time.
- **What to check:** Write down what each script fills and when it runs.
- **Settles 20 items (21 tags):**

  - `U-0611` 48 `definition.id` values in the `data` JSON did not match a broker or a macroponent. [PDI] No source shows what they point at. (`ch14-scopes.md:871`)
  - `U-0645` - Which code writes the route ACL at create time, and whether it uses the four steps of "Update Ux Route ACLs". (`ch14-scopes.md:1315`)
  - `U-0650` So this rule is not the code that writes the ACL on Create experience. That code is not in the notes. (`ch15-security.md:361`)
  - `U-0684` So the table may be an allow list for embedded pages only. We did not test this. (Context: The label says "Embeddables". An embeddable is a UX page … (`ch16-lifecycle.md:232`)
  - `U-0727` We did not read the scripts, so these three points are not confirmed. (Context: - `polaris-sw-prefetch-iframe` and `polaris-sw-prefetch-form-gql` … (`ch16-lifecycle.md:1900`)
  - `U-0734` `sys_ux_diagnostic_rule.test_script`: Not read. (`ch16-lifecycle.md:2232`)
  - `U-0735` - So the rule tests each node of the kind in `target_id`. That reading of `target_id` is not confirmed. (`ch16-lifecycle.md:2270`)
  - `U-0736` - The grammar of `tests` beyond this sample is not in the notes. (Context: - So the rule tests each node of the kind in `target_id`. That reading of … (`ch16-lifecycle.md:2271`)
  - `U-0777` 28: Not tested. (`ch16-lifecycle.md:3163`)
  - `U-0778` 29: Scripts not read. (`ch16-lifecycle.md:3164`)
  - `U-0779` 30: One sample read. (`ch16-lifecycle.md:3165`)
  - `U-1077` `5832fd4d53c31010e6bcddeeff7b12db`: [TEST] (`ch18-transpiler.md:375`)
  - `U-1086` `sys_declarative_action_payload_definition.payload_field_table`: G. Who fills it on a form save is not known. (`ch18-transpiler.md:1348`)
  - `U-1097` `sys_ux_screen`, `sys_ux_page_property`, `sys_ux_client_script`, `sys_ux_client_script_include`, `sys_declarative_action_payload_mapping`: By their … (`ch18-transpiler.md:1868`)
  - `U-1098` `sys_ux_macroponent`, `sys_ux_screen`, `sys_ux_addon_event_mapping`, `sys_ux_controller`, `sys_ux_extension_point`, `sys_uib_toolbox_component` and … (`ch18-transpiler.md:1869`)
  - `U-1099` `sys_ux_macroponent`: Scripts not read. (`ch18-transpiler.md:1906`)
  - `U-1100` `sys_ux_app_route`: Script not read. (`ch18-transpiler.md:1913,1985`)
  - `U-1101` `sys_declarative_action_assignment`: Scripts not read. (`ch18-transpiler.md:1914`)
  - `U-1103` `sys_ux_app_config`: Script not read. (`ch18-transpiler.md:1984`)
  - `U-1114` 45. **A very small node in the editor.** The smallest node gave one console error from a UI Builder assistant rule: "Scripted Rule unexpectedly … (`ch18-transpiler.md:2332`)

### 55. UIBT-137: Shell page property JSON keys

- **Class and effort:** A, M
- **What to write:** On a Portal App Shell test experience and on a workspace, write `chrome_header`, `chrome_toolbar`, `chrome_tab` and `chrome_main` values that change one key each: nav item types `email`, `phone`, `modal`; `group`, `badge`, `presence`, `show`; `newTabMenu[].routeInfo.params`; `maxCachedPageCount` = 1; `ws_navigation_mode`; the alert properties; `wbApplicabilityConfigId` with an audience sys_id.
- **What to check:** What changes on the screen for each key.
- **Settles 16 items (19 tags):**

  - `U-0084` The shell passes it to the element `wsContent` as the prop `mainConfig`. [PDI] The documents say only "Main configuration." [DOC] The meaning of each … (`ch02-architecture.md:1344`; `ch03-experience-tables.md:1905`; `ch09-workspaces.md:650`; `ch17c-features-workspace.md:187`)
  - `U-0113` `privatePage.globalTools.collapsingMenuId`: (`ch03-experience-tables.md:1690`)
  - `U-0114` The Meaning column gives our reading of the key names for the boolean keys and for `currentScreenLinkConfiguration`. No source defines them. (`ch03-experience-tables.md:1704`)
  - `U-0116` We did not see them in a stored value. (Context: - The nav item types `email`, `phone` and `modal`.) (`ch03-experience-tables.md:1764`)
  - `U-0117` The meanings of `group`, `badge`, `presence` and `show` are our reading of the key names. (Context: \| `availability` \| `{}` or `{roles: [...],` … (`ch03-experience-tables.md:1834`)
  - `U-0357` On the Workspace App Shell, inside Unified Navigation, nothing of these values was visible. The instance stored the values as sent in both cases. So … (`ch09-workspaces.md:483`)
  - `U-0359` `newTabMenu[].routeInfo.params`: [VID ahSTqx3AMTM 0:52] (`ch09-workspaces.md:595`)
  - `U-0360` The key name `params` comes from a spoken description in a video. No stored sample in the notes shows it. (`ch09-workspaces.md:603`)
  - `U-1001` F-WSP-009 / Navigation type: tabbed or breadcrumb: You must create the workspace in UI Builder to get breadcrumb navigation. … (`ch17c-features-workspace.md:112`)
  - `U-1003` F-WSP-023 / Side navigation group and order: `group` (the SDK writes `top`) and `order` in each `chrome_toolbar` object. The value for the bottom … (`ch17c-features-workspace.md:175`)
  - `U-1007` F-WSP-038 / Alert behaviour: The instance has page properties named `alert_auto_dismiss_config` and `auto_expand_now_alert_message` (3 rows each). … (`ch17c-features-workspace.md:190`)
  - `U-1008` F-WSP-039 / Other shell page properties: What each one does: not yet observed (`ch17c-features-workspace.md:191`)
  - `U-1011` F-WSP-047 / Portal header, menu and footer: `sys_ux_page_property` rows with JSON; `sys_ux_page_property.route` limits a row to one route. The portal … (`ch17c-features-workspace.md:199`)
  - `U-1027` F-WSP-426 / Fuzzy record count: The value `-1` gives an exact record count on lists. A number N makes a list show "N+" for larger counts. dev435256 … (`ch17c-features-workspace.md:273`)
  - `U-1082` - The app config sys_id in `wbApplicabilityConfigId` does no harm (test UIBT-50). Whether an audience sys_id changes anything was not tested. (`ch18-transpiler.md:1241`)
  - `U-1120` [PDI] **PARTLY ANSWERED [TEST]**: the app config sys_id does no harm (test UIBT-50). The other property that `Workspace()` fills this way is `view`. … (`ch18-transpiler.md:2413`)

### 56. UIBT-138: App config fields and guard rules

- **Class and effort:** A, S
- **What to write:** Write `sys_ux_app_config.landing_path` as a full path, `default_route_type`, a `prefetch_limits` value, a second `sys_ux_page_registry` for one app config, a registry row with both `root_macroponent` and `page`, and a `path` with three parts.
- **What to check:** Which row the instance refuses and with which message. Where the experience lands.
- **Settles 6 items (13 tags):**

  - `U-0069` The notes do not show what `default_route_type` and `prefetch_limits` do. (Context: \| `sys_ux_app_config.prefetch_limits` \| JSON with the label … (`ch02-architecture.md:266,1362`; `ch03-experience-tables.md:276,279`; `ch17a-features-experience.md:435`)
  - `U-0070` The landing path is a `sys_ux_app_route.route_type` value. [GH] One Share file stores a full path there, `now/kanban-board-project/home`. Nobody … (`ch02-architecture.md:279,1358`; `ch03-experience-tables.md:283`; `ch18-transpiler.md:449`)
  - `U-0079` [PDI] Their paths are `role_builder`, `creatorstudio`, `sn-spoke-builder`, `workflow-studio`, `wdf-home`, `servicenow-studio`, `appenginestudio` and … (`ch02-architecture.md:768`)
  - `U-0089` Which shell does the platform use when a row has both `root_macroponent` and `page`?: Eight rows on dev435256 have both. See 2.12. (`ch02-architecture.md:1360`)
  - `U-0092` [VID xEb6-E0Xk1w 16:23] [VID D_zDqGQEJLY 1:30] A business rule named "Disallow >1 page registries per UX App" exists on the table. By its name, it … (`ch03-experience-tables.md:189`)
  - `U-1090` `sys_ux_page_registry.path`: [PDI] business rule "Check base url path depth"; number (`ch18-transpiler.md:1707`)

### 57. UIBT-139: EVAM cards: order and template keys

- **Class and effort:** A, S
- **What to write:** Change the rows of test UIBT-65: set `sys_ux_composite_datasource.sort_by`, then empty it; add `cardLabel` and `buttonLabel` to the view template.
- **What to check:** The order of the cards and the two labels. Open the page as a non-admin user.
- **Settles 2 items (4 tags):**

  - `U-0239` The test did not run an update set import. Only `admin` opened the page. The order of the cards was not checked. (`ch05-data.md:2817,3130`; `ch18-transpiler.md:2450`)
  - `U-0241` The instance still stored the row, and the cards rendered. A generator should add `cardLabel` and `buttonLabel` to `mappings` or to `staticValues`. … (`ch05-data.md:2948`)

### 58. UIBT-140: Theme merge rules (planned as B1-19)

- **Class and effort:** A, M
- **What to write:** Write one custom theme with two `sys_ux_style` rows that set the same hook at `m2m_theme_style.order` 0 and 100, then swap. Add a dark variant with no `isDark` key, a style with a misspelled key and one with broken JSON (on an unused theme only). Give one experience two `m2m_app_config_theme` rows.
- **What to check:** The computed CSS value in the browser for each case. Use a Portal App Shell experience with an empty `parent_app`, as in test UIBT-63.
- **Settles 12 items (12 tags):**

  - `U-0451` The platform does not validate the Style field. Empty or invalid JSON gives a white screen in the shell. The smallest safe value is `{}`. JSON … (`ch11-next-experience.md:1506`)
  - `U-0452` Experience theme: (`ch11-next-experience.md:1693`)
  - `U-0453` The theme style rule comes from the documents and from the shipped Vega rows. We did not prove it by a write test. A test is planned: one custom … (`ch11-next-experience.md:1701`)
  - `U-0454` The Sand "Dark" variant (`576e40fb`) has no `isDark` key and 5682 hooks. So it is a full palette, not a difference layer. [PDI] No source says how … (`ch11-next-experience.md:1754`)
  - `U-0457` One video says that the look changes as soon as the property exists, even with an empty value. [VID M1IT2sMRcYE 0:00] We did not test this. (`ch11-next-experience.md:2030`)
  - `U-0459` A follow-up on 2026-11-28 and test UIBT-63 found the cause. The result is not a cache effect. [TEST] The paragraphs after the JSON give the detail. … (`ch11-next-experience.md:2107`)
  - `U-0460` The Service Operations Workspace Theme holds only spacing hooks. The Polaris and Coral styles do not need those 16 hooks to draw colours. No source … (`ch11-next-experience.md:2122`)
  - `U-0461` Vega does not link Spacing, Motion, the UI16 compatibility style or Mobile Colors Default. Those probably come from the parent chain. No record … (`ch11-next-experience.md:2179`)
  - `U-0462` It sits above the stock styles at order 0. That fits the rule that a higher order wins. [SHARE] One video says that order on variant rows "doesn't … (`ch11-next-experience.md:2258`)
  - `U-0463` No source says whether the platform ignores the misspelled keys. (Context: \| Free white space \| Tabs, blank lines and spaced triplets such as … (`ch11-next-experience.md:2301`)
  - `U-1093` `m2m_app_config_theme.order`: (`ch18-transpiler.md:1810`)
  - `U-1123` 50. What does `m2m_app_config_theme.order` decide among two theme rows of one experience? Tests UIBT-62 and UIBT-63 wrote one row each. Test: B1-19. (`ch18-transpiler.md:2446`)

### 59. UIBT-141: Workspace configuration ties

- **Class and effort:** A, M
- **What to write:** Write two view rules, two form headers and two list configurations for one table: one tied to the test workspace and one with no workspace and `experience_restricted` = `false`.
- **What to check:** Which one the test workspace uses, and whether a second workspace uses the open one.
- **Settles 5 items (5 tags):**

  - `U-0367` Two rules in scope `sn_sla` have no link row to a configuration. They have `experience_restricted` = `false`. They map `task_sla` and `contract_sla` … (`ch09-workspaces.md:1366`)
  - `U-0368` Headers with no `workspace` and no link row also exist, for example in scope `sn_itsm_workspace`. The notes do not show whether they act as a … (`ch09-workspaces.md:1447`)
  - `U-0369` The run-time rule for ties is not tested. This covers `specificity`, `order`, and what happens when an experience has no configuration property. (`ch09-workspaces.md:1576`)
  - `U-0376` A row with an empty `workspace` and `experience_restricted` = `false` is tied to no experience. The notes do not show whether every configurable … (`ch09-workspaces.md:1951`)
  - `U-1046` F-WSP-256 / Experience restricted view rule: `sysrule_view_workspace.experience_restricted` (default true). A rule with no workspace and … (`ch17c-features-workspace.md:532`)

### 60. UIBT-142: Route permissions and public pages

- **Class and effort:** A, M
- **What to write:** Write `sys_ux_route_permission` rows for a test route: `read` with no user, `read` with one user, `write` with one user. Write one experience with `auth_routes` keys `custom404`, `custom403`, `login`, and one page with a public audience.
- **What to check:** Who can open the route. What an unknown URL shows. What a logged-out browser shows.
- **Settles 5 items (11 tags):**

  - `U-0090` The files do not show if an empty `read` row means all users or no user. (Context: This reading comes from the names only.) (`ch02-architecture.md:1366`; `ch03-experience-tables.md:797`; `ch09-workspaces.md:2373`; `ch15-security.md:1297`; `ch17a-features-experience.md:785`; `ch17c-features-workspace.md:227`; `ch18-transpiler.md:1564`)
  - `U-0674` Each value looks like a route name of the same experience. No source confirms that. (Context: Three keys appear: `custom404`, `custom403` and … (`ch15-security.md:1388`)
  - `U-0675` So the notes do not show which exact step makes a route public. (Context: The experience `documents` leaves `auth_routes` empty and is still public … (`ch15-security.md:1390`)
  - `U-0805` F-EXP-024 / Public routes JSON: Samples: `{"custom404": "404", "custom403": "403"}` (Creator Studio), `{"custom404": "page-not-found"}` (Asset … (`ch17a-features-experience.md:384`)
  - `U-0849` F-VAR-018 / Public audience: Not checked by us (`ch17a-features-experience.md:723`)

### 61. UIBT-143: Small runtime checks

- **Class and effort:** A, S
- **What to write:** Set `sys_policy` = `read` on one UIBM page row. Add a `sys_ux_registry_m2m_category` row and run `cache.do` in the same session.
- **What to check:** Whether UI Builder shows the page as read-only. Whether the Workspaces menu of the running session lists the new entry.
- **Settles 3 items (7 tags):**

  - `U-0095` 47. Does a cache flush refresh the Workspaces menu of a running session? Test UIBT-11 showed that a new session lists a new entry. A flush was not … (`ch03-experience-tables.md:392`; `ch09-workspaces.md:2405`; `ch11-next-experience.md:849`; `ch18-transpiler.md:552,2440`)
  - `U-0717` The notes do not show which field makes UI Builder mark a page read-only. (Context: 3169 of 3732 `sys_ux_macroponent` rows have an empty … (`ch16-lifecycle.md:1536`)
  - `U-0762` 8: Not found. (`ch16-lifecycle.md:3143`)

### 62. UIBT-144: Standard handlers written by hand

- **Class and effort:** A, M
- **What to write:** Write `EVENT` targets for add alert notification (both payload shapes), set loading state, add event tracking and measure interaction time.
- **What to check:** What shows on the page. Whether `sys_uxa_event` gets a row.
- **Settles 5 items (5 tags):**

  - `U-0273` [VID lWDXcAZCqfM 2:00] The event schema and platform scripts use `status` and `content`. [PDI] A later video names `id`, `status`, `icon` and … (`ch06-scripts-events.md:2025`)
  - `U-0274` A usual pair: set `loading` to true on the click, and to false on the data resource's "Operation succeeded" event. [VID 9pZ3WQDjwVs 10:57] When the … (`ch06-scripts-events.md:2048`)
  - `U-0275` In form mode the handler takes static values only. Script mode builds the data from the event payload. [VID nJF6zyjL0M0 25:55] One video's … (`ch06-scripts-events.md:2113`)
  - `U-0276` The sources do not show where the platform stores a tracked event. The table `sys_uxa_event` has the label "Usage Insights Event". It has 0 rows on … (`ch06-scripts-events.md:2115`)
  - `U-0754` We did not capture that handler in a page on the PDI. (Context: None of these tables holds page content. The "Add event tracking" handler stores its … (`ch16-lifecycle.md:2773`)

### 63. UIBT-145: The script API surface

- **Class and effort:** A, S
- **What to write:** Write one client script and one transform script that log the keys of `api.context`, `api.item`, `api.elements`, `api.viewports`, `api.state` and `helpers`, and call `helpers.navigate` with `passiveNavigation` in both positions.
- **What to check:** The console output on a page with a repeater and a viewport.
- **Settles 8 items (8 tags):**

  - `U-0259` `api.context.session.user.userName`: [PDI] (`ch06-scripts-events.md:616`)
  - `U-0260` `api.item` is not in the official reference that the notes cover. (Context: The matching binding is `REPEATER_ITEM_BINDING`. Its `category` is … (`ch06-scripts-events.md:825`)
  - `U-0261` The matching binding type is `ELEMENT_BINDING`. It occurs once in the GitHub apps and never in the Share files. [GH] [SHARE] `api.elements` is not in … (`ch06-scripts-events.md:838`)
  - `U-0262` The script shows two members: `api.viewports.isRouteInitializationCompleted` and `api.viewports.<viewportElementId>.hasRoutes`. `api.viewports` is … (`ch06-scripts-events.md:857`)
  - `U-0263` [DOC] On the instance, 4,917 transform scripts take `{api, helpers}`. Their JSDoc type is `TransformApiHelpers`, and they call … (`ch06-scripts-events.md:863`)
  - `U-0264` The sources disagree on `passiveNavigation`. The docs give it as the fifth argument. [DOC] One video description puts `passiveNavigation: true` … (`ch06-scripts-events.md:919`)
  - `U-0265` These members occur in platform scripts. The official reference that the notes cover does not list them. Their full contracts are (`ch06-scripts-events.md:1091`)
  - `U-0738` Log state: `console.log(api.state)`. It prints a Proxy. Expand `[[Target]]`. The exact code is not confirmed. (`ch16-lifecycle.md:2323`)

### 64. UIBT-146: Workspace client script API

- **Class and effort:** A, M
- **What to write:** Write one declarative client script action and one UI action with `client_script_v2` that call `g_modal.showFields`, `g_modal.confirm`, `g_form.setValue`, `g_form.addInfoMessage` and use modern JavaScript syntax in a scoped app.
- **What to check:** The object that each callback gets, and which calls work.
- **Settles 7 items (7 tags):**

  - `U-0394` `alert()` works in a client script action. `g_form.setValue(...)` and `g_form.save()` work too. One speaker saw no mark for unsaved changes after … (`ch10-actions.md:401`)
  - `U-0395` Two videos show how the script reads the answer of `g_modal.showFields`. The `.then` function gets an object. The value of the first field is in … (`ch10-actions.md:403`)
  - `U-0396` [VID ktoBZ_GBg3I 74:15] (Context: ```) (`ch10-actions.md:413`)
  - `U-0397` In a scoped application, modern JavaScript syntax works in these scripts. [VID ktoBZ_GBg3I 77:41] (Context: [VID ktoBZ_GBg3I 74:15]) (`ch10-actions.md:415`)
  - `U-0407` Two videos narrate `g_modal.confirm(title, message, callback, {cancelTitle, confirmTitle})`. The callback gets true or false. [VID LdqBgEBhq_o 1:03] … (`ch10-actions.md:1295`)
  - `U-0408` [VID Y8gfGxmj-zM 158:12] (Context: ```) (`ch10-actions.md:1312`)
  - `U-0409` The form style of a classic button did not carry over to the workspace in one video. [VID saUyNAe2eYs 2:28] On one stream `g_form.addInfoMessage` did … (`ch10-actions.md:1316`)

### 65. UIBS-18: UI Builder with a named global application selected

- **Class and effort:** B, M
- **What to do:** Select the application of test UIBT-03 in UI Builder. Create an experience, a page and a data broker. Use "Edit in original scope" once. Repeat one step as a delegated developer.
- **What to check:** Route ACL name, `sys_package`, `api_name`, the update set, and the current application of the session after each Save.
- **Settles 10 items (10 tags):**

  - `U-0588` The Save still landed in the application scope. This is one observation. The official document says that a scope change in UI Builder changes the … (`ch13-fluent-sdk.md:3609`)
  - `U-0599` The file proves that a case B application can own a `now.<path>.*` ACL. It does not prove what UI Builder writes with a case B application selected. (`ch14-scopes.md:507`)
  - `U-0605` [PDI] So in this one run the button did not leave the platform session in the application scope. The Save still landed in the application scope. This … (`ch14-scopes.md:687`)
  - `U-0606` No UI Builder test ran with a case B application selected. (Context: [TEST] Both use the same `parent_app`, `c86a62e2c7022010099a308dc7c26022`. … (`ch14-scopes.md:743`)
  - `U-0621` Update set for UI Builder edits: not tested (`ch14-scopes.md:1194`)
  - `U-0627` - Whether UI Builder edits the experiences of the named application. (Context: - ANSWERED [PDI]: the application picker lists the named application … (`ch14-scopes.md:1276`)
  - `U-0628` - What UI Builder writes with a case B application selected: the route ACL name, the `sys_package` value and the update set. One repository shows … (`ch14-scopes.md:1277`)
  - `U-0631` - Whether a data broker made in UI Builder gets `api_name` `global.<name>`. (Context: - Why one case B repository has `sys_package` = `global` on … (`ch14-scopes.md:1280`)
  - `U-0644` - Why the current application of the session was `global` after "Edit in original scope" and Save in test UIBT-83. The documentation says the … (`ch14-scopes.md:1311`)
  - `U-0871` F-SCOPE-010 / Delegated developers: Not yet observed (`ch17a-features-experience.md:945`)

### 66. UIBS-19: Performance settings and property editors

- **Class and effort:** B, S
- **What to do:** In UI Builder open **Manage performance settings**: set a cache policy, progressive loading, the loader threshold and high priority. Pick a saved filter, a custom icon and an uploaded image on a component.
- **What to check:** The fields and keys that store each setting (`cachePolicy` and others).
- **Settles 10 items (10 tags):**

  - `U-0228` We think that this setting writes `cachePolicy`. We did not test it. (Context: The builder sets the cache per data resource in **Manage performance … (`ch05-data.md:1882`)
  - `U-0249` 23: [PDI] (`ch05-data.md:3428`)
  - `U-0740` The notes do not show which fields store the first two settings. (Context: \| **Activate data policy** \| **Cache and headers** tab, per data … (`ch16-lifecycle.md:2478`)
  - `U-0741` Three stored items are probably linked to them. None of the links is confirmed. (Context: The notes do not show which fields store the first two … (`ch16-lifecycle.md:2479`)
  - `U-0764` 10: Not found. (`ch16-lifecycle.md:3145`)
  - `U-0834` F-PAGE-027 / Performance settings: Not yet observed (`ch17a-features-experience.md:565`)
  - `U-0896` F-EDT-125 / Saved filter: Not yet observed (`ch17b-features-editor.md:339`)
  - `U-0897` F-EDT-126 / Icon picker and custom icon: `propertyValues.icon` holds the icon name, such as `"hammer-payload-outline"`. Where an uploaded icon is … (`ch17b-features-editor.md:340`)
  - `U-0898` F-EDT-127 / Image from `db_image`, a URL or an upload: The property holds the image name or the URL. The exact key was not sampled (`ch17b-features-editor.md:341`)
  - `U-0949` F-EDT-276 / Cache per data resource: `cachePolicy` of the entry. One value on the instance: `{"active": true, "policy": "CACHE_ONLY", "ttl":` … (`ch17b-features-editor.md:698`)

### 67. UIBS-20: Issues panel and Scan all issues

- **Class and effort:** B, S
- **What to do:** In UI Builder click **Scan all issues**. Dismiss one issue card. Save.
- **What to check:** What the scan opens, which `sys_ux_diagnostic_rule` rows it runs, and where the dismissal is stored.
- **Settles 5 items (5 tags):**

  - `U-0733` An issue does not stop a Save. [TEST] The X on an issue card dismisses the issue. This counts as an edit, so it turns Save on. Where UI Builder … (`ch16-lifecycle.md:2193`)
  - `U-0809` F-SET-004 / Scan all issues: Result of the click: not yet observed (`ch17a-features-experience.md:405`)
  - `U-0810` F-SET-004 / Scan all issues: . The builder has a route `experience-assistant`. If the button opens it: not yet observed (`ch17a-features-experience.md:405`)
  - `U-0811` F-SET-004 / Scan all issues: . The checks are diagnostic rules. See F-SET-035 to F-SET-037 and section 5.1. If the scan runs exactly those rules: not … (`ch17a-features-experience.md:405`)
  - `U-0824` The rule "button event empty" fits the issue that videos show for the Builder Assistant. See F-SAVE-015. No source states that the Builder Assistant … (`ch17a-features-experience.md:460`)

### 68. UIBT-147: A customer auto reflow rule

- **Class and effort:** A, M
- **What to write:** Write one `sys_ux_auto_reflow_rule` row for the custom component `uibm-hello` with `max_width` 640 and a `css` value that holds `null` for one style.
- **What to check:** The style of the component at 641 px and at 640 px.
- **Settles 4 items (4 tags):**

  - `U-0307` The label of `max_width` is "Maximum Width". A custom breakpoint in `form_factors` uses the same key name, `max-width`, and applies at that width and … (`ch07-components.md:1704`)
  - `U-0309` So the default rule turns a container into a flex column. It removes the minimum width and the fixed height of the container and of each child. A … (`ch07-components.md:1774`)
  - `U-0311` - A custom component can ship its own rule. The rule needs `reflow_engine` = `3509a3597711211007e85e4aef5a993c`, `component` = the wrapper … (`ch07-components.md:1837`)
  - `U-1014` F-WSP-424 / Auto reflow engine and rules: Example: "Default rule for Toolbar" with `max_width=640`. A rule changes one component below a width. How … (`ch17c-features-workspace.md:205`)

### 69. UIBT-148: Read-only sweep 3: workspaces, actions and the shell

- **Class and effort:** A, M
- **What to write:** No writes. Read the rows and properties that chapters 9 to 11 name but did not read: `chrome_notification_uiRoute` target, the shell bindings, `pa_dashboards` fields, UI policies on the action forms, the `sowformmodalv2` routes, the Polaris menu rows, system properties named in videos, user preference rows of a test user.
- **What to check:** Write down each value.
- **Settles 25 items (25 tags):**

  - `U-0361` `chrome_notification_uiRoute`: A sys_id for the notification tray. The documents leave the description unfinished. The target table is not confirmed. … (`ch09-workspaces.md:659`)
  - `U-0363` `wsLayout` also reads `notificationsEnabled` from a key named `chrome_notificationsEnabled`. No page property with that name is in the notes. [PDI] (`ch09-workspaces.md:752`)
  - `U-0364` The names suggest that the pane values belong to `wsResizablePanes` and to the agent chat. The notes do not show the bindings. (`ch09-workspaces.md:779`)
  - `U-0365` The field `handled_events` holds one `sys_ux_event` sys_id, `6959ff3b43341210db435014cfb8f288`. [PDI] So a page inside the shell can send a chat … (`ch09-workspaces.md:781`)
  - `U-0379` The notes hold no field list for `pa_dashboards` and `pa_tabs`. (Context: [SHARE] A second Share app ships `sys_scope_privilege` rows that let it … (`ch09-workspaces.md:2347`)
  - `U-0381` [VID 74_UkoNGIfE 7:30] A second video describes the user criteria property. The value `false` gives one landing page for all users. The value `true` … (`ch09-workspaces.md:2566`)
  - `U-0389` `client_action` and `interaction` both show as mandatory in the dictionary. But 228 rows leave `client_action` empty. So the form can make each field … (`ch10-actions.md:208`)
  - `U-0399` The dictionary marks `action_component` and `action_component_tag` as mandatory. The dispatch rows and the server script rows leave the tag empty. So … (`ch10-actions.md:730`)
  - `U-0401` One speaker looked at the out-of-box related list action "Add" in SOW. He found no event mapping row in its related list. [VID OzUPW2h_PSo 20:28] The … (`ch10-actions.md:916`)
  - `U-0402` Many action configurations have no page property that points to them. Component properties probably bind them. (`ch10-actions.md:981`)
  - `U-0413` The optional parameters include `saveLabel`, `cancelLabel`, `parentFormFields`, `setFieldOnSave`, `setFieldOnLoad`, `isGFormSave`, … (`ch10-actions.md:1721`)
  - `U-0414` The payload gives `route=record` with `fields.table` and `fields.sysId=-1`. The target event is a navigation event. So the click opens the record … (`ch10-actions.md:1974`)
  - `U-0418` A new form has a hidden required field. Open the filtered module list and select New. The filter then fills the field. [VID gIePb4VuGaY 15:05] The … (`ch10-actions.md:2196`)
  - `U-0428` - Which `sowformmodalv2` route row the "SRP Record" page uses. (Context: - Why 4 action rows point to `sys_ui_interaction` sys_ids that have no row … (`ch10-actions.md:2335`)
  - `U-0434` No record says how `sn-legacy-screen` loads the classic URL. An inline frame is the likely way. (Context: \| `userSettings` \| json \| yes \| "User … (`ch11-next-experience.md:501`)
  - `U-0438` The dictionary marks `module_id`, `application_id` and `category` as mandatory. Yet all 10 rows leave `application_id` and `category` empty. So the … (`ch11-next-experience.md:768`)
  - `U-0440` Our notes hold no record data for these modules. (Context: An author can reorder or add classic modules there, but cannot configure them. [VID … (`ch11-next-experience.md:820`)
  - `U-0441` The package of that property is Connect. The four values are not `sys_polaris_menu_config` rows. They are probably `sys_app_application` sys_ids. (`ch11-next-experience.md:828`)
  - `U-0443` The property is not on the instance, and the figure in section 11.2 shows the scope and update set text in the header. No written source confirms the … (`ch11-next-experience.md:899`)
  - `U-0445` `glide.product.image.light`: No description read. The file name suggests the header logo. [PDI] (`ch11-next-experience.md:991`)
  - `U-0446` `glide.ui.next_experience.instance_tools_disabled`: [VID GfCCcR7gVoI 11:25] (`ch11-next-experience.md:1052`)
  - `U-0447` One turns on the dark theme on classic lists and forms. [VID enjB3abGMjs 49:25] One turns on guided tours under Next Experience. [VID K9jJ3SybEoA … (`ch11-next-experience.md:1056`)
  - `U-0448` The instance has no row with either name. A query for names that contain `theme.variant` or `.theme.` returned only `glide.css.theme.ui16`. Either no … (`ch11-next-experience.md:1116`)
  - `U-0465` `--now-unified-nav_menu--background-image-alpha` = `0` hides the wave image in the menu. [VID zuITYAOBlUU 22:15] The spelling comes from captions. (`ch11-next-experience.md:2480`)
  - `U-0472` Three system properties on the instance look related: `glide.product.image.light` = `now-next-experience-logo.svg` (type `uploaded_image`), … (`ch11-next-experience.md:2706`)

### 70. UIBT-149: Read-only sweep 4: catalogue rows

- **Class and effort:** A, M
- **What to write:** No writes. Read the rows that the feature catalogues mark "not confirmed": translation tables, `sys_ux_list.list_attributes`, the record controller override property, search tables, the notification trigger table, `isATF`, the Client Interactions table.
- **What to check:** Write down each value.
- **Settles 17 items (17 tags):**

  - `U-0988` F-EDT-404 / Where the translated strings live: No `sys_ux_i18n` table exists on the instance. The table that holds the translated strings was not … (`ch17b-features-editor.md:935`)
  - `U-0994` F-EDT-432 / Overview tile: a click sets state, and the content below follows: The speaker shows the Service Operations Workspace landing page. The … (`ch17b-features-editor.md:966`)
  - `U-1009` F-WSP-044 / Keyboard shortcuts: `sys_properties` `glide.uxf.lib.sn_workspace_kbs_suggestions` (`on`) controls error messages when a remap fails. One … (`ch17c-features-workspace.md:196`)
  - `U-1021` F-WSP-084 / List attributes: `sys_ux_list.list_attributes`. Its format is not yet observed (`ch17c-features-workspace.md:256`)
  - `U-1030` F-WSP-134 / Email composer: `sys_properties` `sn_agent_workspace.email_client.version` (2 on dev435256). Other records: not yet observed (`ch17c-features-workspace.md:318`)
  - `U-1031` F-WSP-142 / Record controller override: `sys_properties` `glide.uxf.ux_controller.override.mapping` (JSON; scope `sn_record_page`). It maps the … (`ch17c-features-workspace.md:326`)
  - `U-1032` F-WSP-144 / Record tabs change by state: The record shows four to six tabs, by state. Records: not yet observed (`ch17c-features-workspace.md:328`)
  - `U-1035` F-WSP-429 / Legacy Configure page menu: Form layout and Related list edit the view named Workspace, in the `sys_ui_*` layout tables. UI actions opens … (`ch17c-features-workspace.md:331`)
  - `U-1036` F-WSP-148 / Search application and sources: A search application record with a search engine, and many-to-many rows to search sources. The table … (`ch17c-features-workspace.md:341`)
  - `U-1038` F-WSP-153 / Notifications in the header: `chrome_header.privatePage.notificationsEnabled`. The page property `chrome_notification_uiRoute` also … (`ch17c-features-workspace.md:346`)
  - `U-1039` F-WSP-154 / In-product notification: A notification with a `sys_notification_next_experience_content` row (`notification`, `message_heading`, … (`ch17c-features-workspace.md:347`)
  - `U-1041` F-WSP-160 / Work assignment set-up: Advanced Work Assignment records. Table names: not yet observed (`ch17c-features-workspace.md:353`)
  - `U-1042` F-WSP-170 / Model: Form, contextual side bar: `form_position=contexual_sidebar` (94 rows). Only 16 rows use the Form model. The other 78 rows use the … (`ch17c-features-workspace.md:384`)
  - `U-1047` F-WSP-282 / Hide application menus: `sys_properties` `glide.polaris.disabled.menus` (four sys_ids; package Connect). What the sys_ids name: not … (`ch17c-features-workspace.md:568`)
  - `U-1049` F-WSP-291 / Instance tools bar: One source dictated the name `glide.ui.next_experience.instance_tools_disabled` with the value `false`. The name is … (`ch17c-features-workspace.md:577`)
  - `U-1070` F-WSP-409 / ATF marker on an experience: One `sys_ux_page_property` named `isATF` exists on dev435256. Its use is not yet observed (`ch17c-features-workspace.md:758`)
  - `U-1071` F-WSP-416 / Client Interactions log: Rows with Total UI Time, UXF Screen Route, Type (`PAGE_LOAD`, `NAVIGATION`, `IN-PAGE`) and … (`ch17c-features-workspace.md:765`)

### 71. UIBT-150: Rare route tables

- **Class and effort:** A, M
- **What to write:** Write one `sys_ux_dynamic_route_mapping` row with `param_payload`, one `sys_ux_interoperable_route` row with a linked route, and routes that point to the shipped inbox and chat macroponents.
- **What to check:** Whether each route opens and what the payload holds.
- **Settles 4 items (4 tags):**

  - `U-0099` When an experience shares a page, "you must specify all the linked pages associated with it". [DOC] So a linked route names a page that the primary … (`ch03-experience-tables.md:674`)
  - `U-0100` [PDI] The documentation also notes that shared pages are configured only in the platform. [DOC] Our notes do not show how that limit fits with the UI … (`ch03-experience-tables.md:708`)
  - `U-0118` The function has the same argument names as the payload keys. The documentation does not describe `param_payload` itself, so the match is our reading. (`ch03-experience-tables.md:2146`)
  - `U-1040` F-WSP-158 / Inbox and chat pages in a custom workspace: `sys_ux_app_route`, `sys_ux_screen_type` and `sys_ux_screen` rows that point to shipped … (`ch17c-features-workspace.md:351`)

### 72. UIBT-151: Shell menus, shortcuts and landing

- **Class and effort:** A, M
- **What to write:** Write a `sys_polaris_menu_config` row of type `snc_external`, a `custom` row in `sys_polaris_utility_menu_config`, and a second `sys_ux_keyboard_shortcut` with a higher `order` and an upper-case key. Do not change `glide.login.home` without a go-ahead: it changes the instance for all users.
- **What to check:** Whether the menu, the utility item and the shortcut show and work.
- **Settles 8 items (8 tags):**

  - `U-0432` The shell reads this value together with the page property `featureRoutes` of the chosen experience. Section 11.4 shows that pairing. No record … (`ch11-next-experience.md:246`)
  - `U-0435` The video states that `glide.login.home` must point into `now/nav/ui/`. The last segment can be any page path that you create. [VID 5fvAfQ3E8dg … (`ch11-next-experience.md:553`)
  - `U-0436` Our notes hold no test of how the shell picks between the priority list and the active experience. (Context: Asset Workspace has a `featureRoutes` … (`ch11-next-experience.md:644`)
  - `U-0437` The default `type` is `snc_external`. So a menu that a customer creates should get `snc_external`. No such row exists on the instance. (`ch11-next-experience.md:749`)
  - `U-0442` The fields `uri`, `icon`, `custom_element_name` and `lit_widget` suggest that a `custom` row can add an own utility item. No such row exists on the … (`ch11-next-experience.md:887`)
  - `U-0477` The deny list writes letters in upper case, such as `"key": "A"`. The shell shortcuts write them in lower case, such as `"key": "g"`. [PDI] No source … (`ch11-next-experience.md:2852`)
  - `U-0478` The field help of `order` reads: "Allows for overridden shortcuts and shortcut preference during shortcut collisions. Highest value wins." [PDI] So a … (`ch11-next-experience.md:2918`)
  - `U-1053` F-WSP-441 / Default page after login: Set the system property `glide.login.home`. The video gives `/now/nav/ui/home` as the value for the Next … (`ch17c-features-workspace.md:586`)

### 73. UIBT-152: Formula operators one by one

- **Class and effort:** A, L
- **What to write:** Write one page with one label for each of the stored operators of section 4.3.3, and `TRANSLATE`.
- **What to check:** The result of each operator for fixed inputs.
- **Settles 2 items (2 tags):**

  - `U-0139` The table gives the number of operands and the uses. We did not test what each operator does. (Context: The later count of 1780 instance rows found … (`ch04-macroponent.md:510`)
  - `U-0236` The description of `TRANSLATE` in the source document is wrong. It describes a function that replaces characters. Treat the description as not … (`ch05-data.md:2491`)

### 74. UIBS-21: A dashboard that a user saves in a workspace

- **Class and effort:** B, S
- **What to do:** As a test user, create and share a dashboard at runtime in a workspace.
- **What to check:** The new `sys_ux_app_route` row and the `sys_ux_route_permission` rows.
- **Settles 2 items (7 tags):**

  - `U-0072` F-ROUTE-015 / Route of a dashboard that a user made: We know no UI Builder step for this. The rows seem to come from a dashboard that a user saved at … (`ch02-architecture.md:573`; `ch03-experience-tables.md:795`; `ch09-workspaces.md:2373`; `ch17a-features-experience.md:787`; `ch17c-features-workspace.md:227`)
  - `U-0671` This reading comes from the names only. (Context: So the rows look like the share list of a dashboard that a user made. The owner has `write`. [GH]) (`ch15-security.md:1296`)

### 75. UIBS-22: Runtime user actions and their stored preferences

- **Class and effort:** B, M
- **What to do:** As a test user: move tabs, sort and pin list columns, save "My list", personalize a form, set display preferences and the landing page choice, edit the All menu in place.
- **What to check:** The `sys_user_preference` rows and other rows that each action writes.
- **Settles 14 items (14 tags):**

  - `U-0449` Our notes do not map each dialog setting to a preference name. (Context: \| Debugging \| Script Debugger, ATF page inspector \| [VID 5IPB9g8aDjk … (`ch11-next-experience.md:1128`)
  - `U-1004` F-WSP-030 / Move tabs: The tab order changes for the session. Records: not yet observed (`ch17c-features-workspace.md:182`)
  - `U-1005` F-WSP-032 / Tab hover details: The tab shows details. One source says the tab label is configurable. Records: not yet observed (`ch17c-features-workspace.md:184`)
  - `U-1015` F-WSP-052 / Dashboard as landing variant: A new `sys_ux_screen` in the Home screen collection. One source says a preference stores the user's … (`ch17c-features-workspace.md:214`)
  - `U-1022` F-WSP-090 / My lists: One `sys_ux_my_list` row for the user. dev435256 has 0 rows, so the written fields are not yet observed (`ch17c-features-workspace.md:262`)
  - `U-1023` F-WSP-094 / Runtime list tools: User actions. One source says a column sort writes two user preference rows: the sort field and the direction. The … (`ch17c-features-workspace.md:266`)
  - `U-1024` F-WSP-095 / Header search and right-click filters: User actions. A blue dot shows on the personalize icon after a change. Stored records: not yet … (`ch17c-features-workspace.md:267`)
  - `U-1025` F-WSP-096 / Pin columns, visualization and gallery view: User actions. Stored records: not yet observed (`ch17c-features-workspace.md:268`)
  - `U-1029` F-WSP-133 / Activity stream filters and email tab: User actions. The role `workspace.activity_stream_restrict_create_filter_set` exists. Stored … (`ch17c-features-workspace.md:317`)
  - `U-1034` F-WSP-428 / Personalize form: The change applies to that user only. An administrator changes the view for all users in another way (see F-WSP-103). … (`ch17c-features-workspace.md:330`)
  - `U-1037` F-WSP-150 / Search scope choice: The record opens in the workspace or in the classic frame. Records: not yet observed (`ch17c-features-workspace.md:343`)
  - `U-1048` F-WSP-286 / Edit the All menu in place: One source calls this "Build Anywhere". Records: not yet observed (`ch17c-features-workspace.md:572`)
  - `U-1051` F-WSP-297 / Display preferences: Options: form sections and related lists as tabs, wrap list rows, compact spacing, help text, date and time format, … (`ch17c-features-workspace.md:583`)
  - `U-1052` F-WSP-298 / Landing page choice: `sys_properties` `glide.next_experience.user_selected_landing_page_enabled` (true). The preference that holds the … (`ch17c-features-workspace.md:584`)

### 76. UIBS-23: Editor and builder home behaviour

- **Class and effort:** B, M
- **What to do:** In UI Builder: use the recents and favourites, switch list and card view, switch dark mode, use undo after a save, clear the builder cache, open the developer menu links, set the stage width.
- **What to check:** Where each choice is stored (user preference, browser storage or none).
- **Settles 22 items (22 tags):**

  - `U-0786` F-HOME-003 / Recently opened cards: Where UI Builder stores the list: not yet observed (`ch17a-features-experience.md:310`)
  - `U-0787` F-HOME-004 / Recents tab: No record changes. The tab is the route `recents`, `order` 10. Storage of the recent items: not yet observed (`ch17a-features-experience.md:311`)
  - `U-0788` F-HOME-007 / List view or card view: Where UI Builder stores the choice: not yet observed (`ch17a-features-experience.md:314`)
  - `U-0789` F-HOME-008 / Which experiences the list shows: Whether the rule still holds today: not yet observed (`ch17a-features-experience.md:315`)
  - `U-0790` F-HOME-013 / More menu: The overflow of the tab bar depends on the window width. [PDI] In one capture the More menu held "UI interactions". [PDI] In … (`ch17a-features-experience.md:320`)
  - `U-0791` F-HOME-014 / Global search: No record changes. The table `sys_uib_search_facet` has one row, "Categories", with 14 items in … (`ch17a-features-experience.md:321`)
  - `U-0792` F-HOME-015 / Favourites: Where UI Builder stores a favourite: not yet observed (`ch17a-features-experience.md:322`)
  - `U-0795` F-HOME-022 / Update notice: No record changes seen. What **Update** opens: not yet observed (`ch17a-features-experience.md:329`)
  - `U-0796` F-HOME-025 / Light or dark builder: Where UI Builder stores the choice: not yet observed (`ch17a-features-experience.md:332`)
  - `U-0797` F-HOME-026 / Create an application from the home: A scoped application that stays selected in the picker. Records: not yet observed (`ch17a-features-experience.md:333`)
  - `U-0799` F-HOME-029 / Open UI Builder from a running page: No record change by the link itself. The builder has a route `redirect` with the optional … (`ch17a-features-experience.md:336`)
  - `U-0867` F-SAVE-008 / Does undo cross a save: Not checked by us (`ch17a-features-experience.md:920`)
  - `U-0868` F-SAVE-010 / Presence of other editors: No record known (`ch17a-features-experience.md:922`)
  - `U-0869` F-SAVE-014 / Clear the UI Builder cache: No record changes known (`ch17a-features-experience.md:926`)
  - `U-0870` F-SAVE-015 / Builder Assistant on save: No record changes known for the check itself (`ch17a-features-experience.md:927`)
  - `U-0873` F-EDT-010 / Stage width: Not yet observed (`ch17b-features-editor.md:105`)
  - `U-0876` F-EDT-016 / Show hidden components on the stage: No source names a separate "show hidden" switch. Not yet observed (`ch17b-features-editor.md:111`)
  - `U-0877` F-EDT-020 / Side panel toggles: No record changes. The function is read from the screenshot only (`ch17b-features-editor.md:115`)
  - `U-0878` F-EDT-029 / Developer menu: **Open page definition** opens the `sys_ux_macroponent` form. **Variant record** opens the `sys_ux_screen` form. **View … (`ch17b-features-editor.md:124`)
  - `U-0879` F-EDT-031 / Edit page from the runtime: No record changes. The editor opens that page or page collection. A second video says that a Chrome browser … (`ch17b-features-editor.md:126`)
  - `U-0948` F-EDT-269 / Usage tab of a data resource: No record changes. The content of the tab is not yet observed (`ch17b-features-editor.md:691`)
  - `U-1060` F-WSP-349 / UI Builder dark mode: The builder turns dark. It is an editor setting only. Records: not yet observed (`ch17c-features-workspace.md:664`)

### 77. UIBS-24: Two editors on one page

- **Class and effort:** B, S
- **What to do:** Open one page in UI Builder in two browser sessions as two users. Save in both.
- **What to check:** The dialog text and which save wins.
- **Settles 1 items (1 tags):**

  - `U-0721` The likely trigger is a save by a second user inside UI Builder, in a second browser session. We did not test this, and we did not capture the dialog. (`ch16-lifecycle.md:1763`)

### 78. UIBT-153: Fluent SDK: `Dashboard()`

- **Class and effort:** A, M
- **What to write:** Build a `Dashboard()` with a `list-simple` and an `indicator-scorecard` widget. Run `now-sdk transform` and build again.
- **What to check:** The `par_dashboard_widget.component` values and whether `component_props` is the same after the round trip.
- **Settles 4 items (4 tags):**

  - `U-0562` [TEST] Test UIBT-55 wrote the dashboard rows through the Table API for a workspace of the same shape. The home page then showed the dashboard. One … (`ch13-fluent-sdk.md:1117`)
  - `U-0566` - The value for `indicator-scorecard` has 33 characters and one upper-case `A` in the build code. It looks like a defect. (`ch13-fluent-sdk.md:1536`)
  - `U-0567` Neither is in the map. The text `list-simple` is not in the build code at all. With this build, the two names would go into … (`ch13-fluent-sdk.md:1537`)
  - `U-0568` The Fluent source from `transform` holds fewer keys than the row on the instance. The next build writes `component_props` from that smaller object. … (`ch13-fluent-sdk.md:1570`)

### 79. UIBT-154: Fluent SDK: `UiPage()`

- **Class and effort:** A, M
- **What to write:** Build one `UiPage()` with the React recipe of the guide and `class="-polaris"`. Open it from a workspace toolbar item.
- **What to check:** The `sys_ux_lib_asset` rows, the event detail shape, and the look with and without the class.
- **Settles 4 items (4 tags):**

  - `U-0577` - The guide gives no reason for `class="-polaris"`. We do not know its effect. (Context: Notes on the entry file. [SDK]) (`ch13-fluent-sdk.md:2346`)
  - `U-0578` The example code reads `e.detail.payload`. The example README reads `e.detail` directly. The two do not agree. [GH] (`ch13-fluent-sdk.md:2424`)
  - `U-0579` The sources hold no example of a UI Page inside a UI Builder page. They hold no example of a workspace that opens a UI Page. (`ch13-fluent-sdk.md:2529`)
  - `U-0582` Its fields are `name`, `category`, `checksum`, `content`, `content_meta`, `mime_type`, `es_module`, `is_attachment`, `device_type`, `config_option`, … (`ch13-fluent-sdk.md:2762`)

### 80. UIBT-155: Custom component CLI: manifest keys and deploy cases

- **Class and effort:** A, L
- **What to write:** Extend the project `tests/custom-component/uibm-hello`: add `slots`, `innerComponents`, `interfaceApiName`, `requiredSysProps`, `glideUserPreferences`, the lifecycle actions and an event. Deploy. Deploy a second project with the same tag from another scope. Run `generate-update-set` with and without `-fa`. Run `sync`.
- **What to check:** The rows and fields that each manifest key fills. The scope part of the page event key. What the second deploy overwrites. The toolbox flag on `sys_uib_toolbox_component`.
- **Settles 42 items (42 tags):**

  - `U-0288` They also include List, List - Simple, List - Related, List menu, Form, Presentational List, Accordion, Dashboard and Condition Builder. [PDI] The … (`ch07-components.md:571`)
  - `U-0293` A custom component property can name an interface. The `now-ui.json` property key is `interfaceApiName`. [NPM] No sample in our sources uses the key. (`ch07-components.md:736`)
  - `U-0487` `NOW_INPUT#INVALID_SET`: [VID ydtlrsFjwBA 33:11] (`ch12-custom-components.md:515`)
  - `U-0488` `NOW_DROPDOWN#SELECTED_ITEMS_SET`: [VID qVzkxmm22x0 41:13] (`ch12-custom-components.md:516`)
  - `U-0490` `COMPONENT_CONNECTED`: [VID CdFnaYehZPQ 35:55] (`ch12-custom-components.md:543`)
  - `U-0491` No source in this project shows `COMPONENT_RENDERED`, `COMPONENT_DISCONNECTED`, `COMPONENT_DOM_READY` or `COMPONENT_ERROR_THROWN`. (`ch12-custom-components.md:546`)
  - `U-0492` This book has no evidence for its options. (Context: One speaker said in 2020 that `createGraphQLEffect` was for internal use only. [VID 6MbgVMrB8vo … (`ch12-custom-components.md:589`)
  - `U-0493` Whether a slotted component can send an action to the component that holds the slot is not sure. [VID 6MbgVMrB8vo 57:42] (`ch12-custom-components.md:665`)
  - `U-0494` No manifest in the sources uses the key. So this book has no example of it. (Context: The manifest schema in the CLI package has the key `slots` for … (`ch12-custom-components.md:667`)
  - `U-0495` **Properties.** This example reads two properties and changes one. A digest writer rebuilt it from a video. [VID dPYGhL41I7s 5:24] (`ch12-custom-components.md:697`)
  - `U-0496` **Search with debounce.** A digest writer rebuilt this from a video. The action names are examples. [VID CdFnaYehZPQ 35:55] (`ch12-custom-components.md:786`)
  - `U-0497` What the list does at run time is not sure. (Context: The events demo has `[]` although it renders `now-button`. So the build does not enforce the … (`ch12-custom-components.md:901`)
  - `U-0505` `requiredSysProps`: [NPM] [PDI] (`ch12-custom-components.md:1225`)
  - `U-0506` `glideUserPreferences`: [NPM] [PDI] (`ch12-custom-components.md:1226`)
  - `U-0507` `requiredTranslationKeys`: [NPM] [PDI] (`ch12-custom-components.md:1227`)
  - `U-0508` `suspendOnViewChange`: [NPM] [PDI] (`ch12-custom-components.md:1228`)
  - `U-0509` No source pair proves the mapping. (Context: The fields are `internal_component`, `config_layout`, `external_configuration_sources` and … (`ch12-custom-components.md:1267`)
  - `U-0515` Whether `now-cli` 30.2.0 works with these options and without `snc` is not tested. (Context: The `develop` command builds its request header from … (`ch12-custom-components.md:1554`)
  - `U-0518` `sync`: [NPM] (`ch12-custom-components.md:1709`)
  - `U-0519` Whether `sync` works through `snc ui-component` is not sure. (Context: \| `sync` \| Internal. It syncs npm dependency versions from the instance. \| … (`ch12-custom-components.md:1711`)
  - `U-0520` Which component features make the CLI write them is not sure. (Context: The test deploy of a small component wrote no row in these three tables. … (`ch12-custom-components.md:1890`)
  - `U-0522` The package does not explain the option beyond its name. (Context: Its default is `false`. [NPM]) (`ch12-custom-components.md:1947`)
  - `U-0524` The lowest Node.js version that works with 30.2.0 is not known. (Context: So version 30.2.0 does not need Node 22 exactly. It also does not need npm … (`ch12-custom-components.md:2012`)
  - `U-0526` An administrator could move the component with that `Default` update set. The test did not try this. (Context: This differs from `now-sdk install`. … (`ch12-custom-components.md:2263`)
  - `U-0541` `innerComponents`: [GH] (`ch12-custom-components.md:3150`)
  - `U-0542` `properties[].required`: [SHARE] (`ch12-custom-components.md:3160`)
  - `U-0543` `slots[]`: [NPM] (`ch12-custom-components.md:3167`)
  - `U-0549` Whether they deliver these plans is not sure. (Context: They are `--type-check` and `--fetch-assets-from-instance` (section 12.7.7). [NPM]) (`ch12-custom-components.md:3745`)
  - `U-0551` - Write a page event mapping key as `<scope>.<event_name>`. Which scope goes there needs a test. [GH] (`ch12-custom-components.md:3793`)
  - `U-0552` The last point is a deduction from the rule. No test in this project proves it. (Context: - When the transpiler writes the wrapper records itself, … (`ch12-custom-components.md:3811`)
  - `U-0553` The file `example/element.js` holds one guess. (Context: \| DOM events use `on-<event name>` \| `on-click` \| 12.4.2 \|) (`ch12-custom-components.md:4068`)
  - `U-0554` B: Not sure that it works. Not run. (`ch12-custom-components.md:4080`)
  - `U-0604` The deploy computes each `sys_id` from the component tag (section 14.3.5). [NPM] Two projects with the same tag address the same rows, even from … (`ch14-scopes.md:611`)
  - `U-0636` - Whether two component projects with one tag in two scopes overwrite each other. (Context: A test deleted a decoy row of category `page`, and later … (`ch14-scopes.md:1294`)
  - `U-0688` `--fetch-assets-from-instance`: The package gives no more detail than the option name. (`ch16-lifecycle.md:395`)
  - `U-0689` The `Default` update set may be a third way to move the component. We did not test that move. (Context: This differs from `now-sdk install`, which … (`ch16-lifecycle.md:423`)
  - `U-0690` We did not test what UI Builder shows for such a variant. (Context: So a forced deploy can leave orphan `sys_ux_screen` rows on an instance. [TEST]) (`ch16-lifecycle.md:445`)
  - `U-0691` We did not test controllers, sub pages or the pages of a Fluent application. (Context: We did not test what UI Builder shows for such a variant.) (`ch16-lifecycle.md:446`)
  - `U-0758` Nobody in this project saw the first three items on an instance. (Context: \| A dismissed warning carries a user sys_id of the source instance. See … (`ch16-lifecycle.md:3090`)
  - `U-1064` F-WSP-438 / Validation and more keys of `now-ui.json`: Version 30.2.0 adds `entryPoint` and `suspendOnViewChange`. `slots` is a list of strings. It … (`ch17c-features-workspace.md:702`)
  - `U-1065` F-WSP-439 / Node.js version of the tool: Local set-up only. The 24.0.x README says it supports Node version 14. The project template of 30.2.0 has … (`ch17c-features-workspace.md:703`)
  - `U-1108` [TEST] The command that writes such a file is `generate-update-set` of the package `@servicenow/cli` (section 18.3.1). [NPM] We did not run that … (`ch18-transpiler.md:2197`)

### 81. UIBT-156: Custom component deploy as a non-admin user

- **Class and effort:** A, M
- **What to write:** Run a real `snc ui-component deploy` as a user with `sn_g_app_creator.app_creator`, as an app creator who is a delegated developer, and as a user with the two read rules on `sys_app`.
- **What to check:** Which deploy works for an existing scope and for a new scope, and the error text.
- **Settles 7 items (11 tags):**

  - `U-0516` - Round 4 used impersonation, not a real `snc` login. If a full deploy works for such a user is not known. (`ch12-custom-components.md:1583,4189`; `ch15-security.md:1503,1631`)
  - `U-0527` This is also likely for a deploy into a scope that exists. (Context: A real `snc ui-component deploy` as that user fails (section 12.7.18). [TEST]) (`ch12-custom-components.md:2476`)
  - `U-0528` We do not know if that user passes `isScopeAdmin` for the app. (Context: One case is not tested. The app creator makes the creator of an app a … (`ch12-custom-components.md:2514`)
  - `U-0529` A first try with `app_engine_admin` and the scope `x_906694_uibm_r4` returned 400 "Scope name invalid". The cause is not known. [TEST] (`ch12-custom-components.md:2582`)
  - `U-0530` - We did not test if the creator of an app passes as its scope administrator. A real login test must decide this. (`ch12-custom-components.md:2593`)
  - `U-0531` - So the body is not the cause. The difference is the session: the tool uses a Basic login, and the test used a browser session. The exact cause is … (`ch12-custom-components.md:2659`)
  - `U-0532` - Our best guess is about the current application. The app creator must set the current application and the update set of the session. That step may … (`ch12-custom-components.md:2666,3864`)

### 82. UIBT-157: Property shapes of complex components

- **Class and effort:** A, L
- **What to write:** Write a page with a Stepper, a Kanban board and Nested comments. Use the item shapes that the videos give.
- **What to check:** Which keys each component needs to render.
- **Settles 4 items (4 tags):**

  - `U-0299` Typical Stepper items, reconstructed from a video: `[{"id":"1","label":"New"},...]`. [VID wdnDuwHvdak 0:50] (`ch07-components.md:1089`)
  - `U-0301` - A Kanban lane object has `id`, `title`, `name`, `styles` and `options`. A card object has `id`, `title`, `order`, a lane ID and a `record`. The … (`ch07-components.md:1249`)
  - `U-0302` - Other card keys named in the videos are `options`, `labels`, `users`, `dueDate` and `dueDateDisplayValue`. Speakers disagree on how many keys a … (`ch07-components.md:1250`)
  - `U-0303` - Nested comments takes `comments` and `actions` as JSON arrays. A comment carries a sys_id, a date, a text, user details, a reaction flag and … (`ch07-components.md:1251`)

### 83. UIBT-158: Playbook component and card tables

- **Class and effort:** A, L
- **What to write:** Write a record page with the Playbook component by `sys_declarative_action_assignment` (`form_position` = `related_item`), in Table API and in Fluent. Write one custom activity card: a macroponent, a screen and a `sys_playbook_experience_activity_ui` row.
- **What to check:** Whether the playbook and the card show on a record with a running playbook.
- **Settles 3 items (10 tags):**

  - `U-0373` [PDI] The rows change a panel of the playbook designer. They do not change the workspace card. (Context: The default of `default_activity_ui` is … (`ch09-workspaces.md:1791`; `ch10-actions.md:1554,1558,2299,2336,2338`; `ch13-fluent-sdk.md:3077`; `ch17c-features-workspace.md:332`)
  - `U-0410` How the platform uses the two directions at run time was not tested. (Context: [PDI]) (`ch10-actions.md:1552`)
  - `U-0420` On the instance, a Form action with `form_position=related_item` does this (10.5.4). A writer makes that action with `Record()` on … (`ch10-actions.md:2299`)

### 84. UIBS-25: Other builders

- **Class and effort:** B, L
- **What to do:** Create one item in each builder that the UI Builder home lists: controller, preset, component built in UI Builder with an output property, App Engine Studio workspace and portal, Workspace Builder edit, a guided tour.
- **What to check:** The record set of each.
- **Settles 13 items (13 tags):**

  - `U-0294` The field `sys_ux_macroponent.output_prop_mapping` "maps internal binding values to external API". [PDI] The toolbox list has a part of UI Builder … (`ch07-components.md:759`)
  - `U-0345` We did not create any of these through the builder on the instance, except the experiences in chapter 3. The rows above come from reading shipped … (`ch08-templates-controllers.md:2079`)
  - `U-0793` F-HOME-017 / Create: Controller: Records: see Chapter 8. Not yet observed by our tests (`ch17a-features-experience.md:324`)
  - `U-0794` F-HOME-018 / Create: Preset: Records: see Chapter 8. Not yet observed (`ch17a-features-experience.md:325`)
  - `U-0806` F-EXP-027 / Workspace from App Engine Studio: A landing page, a list page and record pages. Records: see catalogue C. Not yet observed (`ch17a-features-experience.md:387`)
  - `U-0807` F-EXP-028 / Portal from App Engine Studio: About ten wired pages, as one video says. Records: not yet observed (`ch17a-features-experience.md:388`)
  - `U-0961` F-EDT-325 / Script for a preset: The choices of `sys_ux_client_script.target` are `macroponent`, `preset` and `controller_preset`. The choices of … (`ch17b-features-editor.md:790`)
  - `U-0985` F-EDT-399 / Custom controller: A `sys_ux_controller` row with `controller_macroponent`. The macroponent has `category` `controller` or … (`ch17b-features-editor.md:924`)
  - `U-0998` F-WSP-006 / Workspace from App Engine Studio or Workspace Builder: The documents name the default pages: Home, List, Record, Search and Analytics … (`ch17c-features-workspace.md:109`)
  - `U-0999` F-WSP-007 / Lists made by the wizard: The wizard makes several lists, such as Open with `active=true`. A table that does not extend `task` gets only … (`ch17c-features-workspace.md:110`)
  - `U-1000` F-WSP-008 / Edit a workspace in Workspace Builder: You edit the home page, the list pages and the record page contextual side panel in a preview … (`ch17c-features-workspace.md:111`)
  - `U-1010` F-WSP-045 / Guided tour on a workspace page: The tour binds to component IDs. It is not supported on the Portal app shell, on custom app shells or in … (`ch17c-features-workspace.md:197`)
  - `U-1020` F-WSP-064 / Service Operations Workspace Admin Center: One reviewer found that it mostly links to platform records. Records: not yet observed (`ch17c-features-workspace.md:226`)

### 85. UIBS-26: UI interaction builder

- **Class and effort:** B, M
- **What to do:** Open the UI interaction builder in a browser profile with no extensions. Create one interaction with two steps and save.
- **What to check:** Whether the canvas shows. The `steps` JSON of `sys_ui_interaction`. Then run the interaction.
- **Settles 4 items (6 tags):**

  - `U-0348` The old version is not the cause. [PDI] On 2026-11-27 we updated UI Builder to 30.1.12 and the toolkit apps to 30.1.3. Then we opened "Assign to me" … (`ch08-templates-controllers.md:2145`; `ch10-actions.md:470`)
  - `U-0349` - The Chrome profile of the tests has the browser extension "SN Utils". We did not test the builder in a browser without extensions. So an effect of … (`ch08-templates-controllers.md:2150`; `ch10-actions.md:475`)
  - `U-0398` How the platform runs the steps was not tested. (Context: [PDI] The choice lists also hold `toolbox_category=flow_action` and `step_type=flow`. No … (`ch10-actions.md:579`)
  - `U-0426` - How the platform runs the `steps` of a `sys_ui_interaction` row, and what the UI interaction builder writes on a save. (`ch10-actions.md:2332`)

### 86. UIBS-27: ATF steps for UI Builder pages

- **Class and effort:** B, M
- **What to do:** In the classic UI create an ATF test with a "Test Page" step and a workspace step for a UIBM page.
- **What to check:** The step tables and the `sys_ux_atf_action` reference.
- **Settles 3 items (3 tags):**

  - `U-0732` So a "Test Page" step picks one component and one `sys_ux_atf_action` function. This link is an inference from the names. (`ch16-lifecycle.md:2084`)
  - `U-0766` 13: Not tested. (`ch16-lifecycle.md:3148`)
  - `U-1069` F-WSP-406 / ATF steps for a configurable workspace: The step stores the workspace path without the instance name. Step tables: not yet observed (`ch17c-features-workspace.md:755`)

### 87. UIBS-28: Platform Analytics dashboards in a workspace

- **Class and effort:** B, L
- **What to do:** In the Platform Analytics experience create a technical dashboard, convert a dashboard to a page, and add the Platform Analytics pages to a test workspace.
- **What to check:** The routes, screens and `par_dashboard*` rows.
- **Settles 4 items (4 tags):**

  - `U-1016` F-WSP-056 / Technical dashboard: The dashboard is a page or a variant in the Platform Analytics experience. Sources say you must not create it … (`ch17c-features-workspace.md:218`)
  - `U-1017` F-WSP-057 / Convert a dashboard to a page: The dashboard becomes a UI Builder page. Records: not yet observed (`ch17c-features-workspace.md:219`)
  - `U-1018` F-WSP-060 / Platform Analytics pages in a workspace: Routes with the paths `ac-kpi-details`, `all-dashboards` and `dashboards`. The pages move to … (`ch17c-features-workspace.md:222`)
  - `U-1019` F-WSP-063 / Dashboard migration: Classic dashboards move to Platform Analytics. Some content runs in compatibility mode. Records: not yet observed (`ch17c-features-workspace.md:225`)

## Class C: testable only with something we do not have

Each group names what is missing.

### An instance with another company code, or one where an `x_snc_` or `x_sn_` scope can be made (a ServiceNow internal instance), or the instance that made the exported app.

5 items, 18 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0065` | - Why one route ACL has the number `447499`, which is not in its scope string. (Context: - Which route ACL prefix an `x_snc_` scope gets on a current release. The … | `ch02-architecture.md:127`; `ch14-scopes.md:495,1292` |
| `U-0081` | The user opens the record route for a new contact. This chapter infers the `/now/` prefix from the ACL name. | `ch02-architecture.md:1081` |
| `U-0086` | Why do some ACL names carry a number that is not in the scope name?: The note writer reads it as the code of the creating instance. | `ch02-architecture.md:1355` |
| `U-0126` | - An `x_sn_` or `x_snc_` scope may get a `now.` route ACL name (section 14.5.2). [PDI] (Context: - Custom components need a second scope. `deploy --force` can delete … | `ch03-experience-tables.md:2921`; `ch09-workspaces.md:132`; `ch14-scopes.md:495,1188,1233,1291`; `ch15-security.md:326,351,1560`; `ch16-lifecycle.md:959`; `ch17c-features-workspace.md:105` |
| `U-0594` | The Share notes list `/now/dev-base` and `/now/agent-scratchpad` for two `x_` applications. [SHARE] Our test contradicts that form for `x_` scopes. Nobody loaded those … | `ch14-scopes.md:409`; `ch17a-features-experience.md:376` |

### The Theme Builder application.

8 items, 8 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0456` | The row looks like saved state of a theme editor. No source confirms which tool writes it. (Context: ```) | `ch11-next-experience.md:1969` |
| `U-0466` | - One speaker gives logo limits: PNG or JPG, at most 400 by 50 pixels, less than 120 KB. We did not check them. [VID 1yGPjoN4_6o 0:47] | `ch11-next-experience.md:2527` |
| `U-0467` | The videos tie features to Theme Builder versions. We give them as the speakers state them. (Context: - An alternate palette changes colours only. It takes the logo, the … | `ch11-next-experience.md:2547` |
| `U-0468` | `sys_ux_theme_customization` rows, probably: [PDI] | `ch11-next-experience.md:2575` |
| `U-1056` | F-WSP-335 / Theme Builder: create a theme: A theme with Core styles, not published. Up to 10 custom font families. Theme Builder can edit only the themes that it made. … | `ch17c-features-workspace.md:650` |
| `U-1057` | F-WSP-337 / Theme Builder: component styles: Hook values in the theme's styles. The exact style row is not yet observed | `ch17c-features-workspace.md:652` |
| `U-1058` | F-WSP-338 / Theme Builder: Unified Navigation styling: Hook values for the header and menus. Records: not yet observed | `ch17c-features-workspace.md:653` |
| `U-1059` | F-WSP-343 / Theme customization record: `sys_ux_theme_customization` (`name`, `theme`, `customization`). 1 row on dev435256, with empty JSON. How Theme Builder uses it: … | `ch17c-features-workspace.md:658` |

### An application linked to a source control repository.

6 items, 8 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0696` | We did not see this form on the PDI. The cause is not known. (Context: All 31 records of that GitLab repository have this form, and each has a `sys_claim` sibling. … | `ch16-lifecycle.md:667` |
| `U-0709` | We did not test which setting gives a branch this name. (Context: So a reader of a source control repository should list all branches before a search for app files.) | `ch16-lifecycle.md:1244` |
| `U-0711` | The rule that puts a live file in this folder is not known. (Context: So the safe test for a tombstone is the `sys_metadata_delete` child, not the folder name. [GH]) | `ch16-lifecycle.md:1363` |
| `U-0714` | So the notes do not show which action writes a `sys_claim` row on an instance. (Context: The table has 0 rows on the PDI. [PDI]) | `ch16-lifecycle.md:1416,3160`; `ch17a-features-experience.md:943` |
| `U-0715` | The link between the two facts is not confirmed. (Context: The same records have `sys_package` = `global` and `sys_scope` = the app. Section 16.4.5 shows that form. [GH]) | `ch16-lifecycle.md:1419` |
| `U-0775` | 26: Not known. | `ch16-lifecycle.md:3161` |

### A second release to compare: older Share files, SDK 4.7.1, older rule scripts.

6 items, 7 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0482` | The videos name features that did not work in Next Experience at the time of each video. The list changed by release. Check each item on the target release. | `ch11-next-experience.md:3028` |
| `U-0538` | So this table does not exist on every release. No source states the release. (Context: The instance dev435256 has no table with this name. The Table API answers "Invalid … | `ch12-custom-components.md:2953` |
| `U-0607` | - Whether a Fluent install creates an update set. Our test and the owner's notes disagree. (Context: - Why `sys_app.source` is `global` in the Fluent application and a … | `ch14-scopes.md:762,1285` |
| `U-0698` | The shared files are older than the PDI release. So the label probably changed between releases. (Context: `sys_db_object.label` for this table is "UIB Test Values" on … | `ch16-lifecycle.md:809` |
| `U-1091` | [GH] 5 start with `x.snc.`, for example `x.snc.agent-scratchpad.*` in scope `x_snc_agentpad`. [SHARE] [GH] All 5 are from 2022. The script of rule 1 on our PDI gives … | `ch18-transpiler.md:1781` |
| `U-1107` | They are equal. [PDI] One differs. The label on our PDI for `sys_uib_screen_test_values` is "UIB Test Values". [TEST] The Share files say "UIB Screen Test Values". … | `ch18-transpiler.md:2163` |

### A scope whose vendor prefix is not `x_<company code>_` or `sn_`. A PDI cannot create one.

3 items, 6 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0064` | The rule for vendor prefixes other than `x_` and `sn_` is not confirmed. (Context: [VID Y8gfGxmj-zM 2:25] [VID 2gp_fgKEWcc 2:00] Those videos do not say which scope the … | `ch02-architecture.md:125`; `ch03-experience-tables.md:134`; `ch14-scopes.md:399,1290` |
| `U-0085` | What is the URL prefix for a vendor scope that is not `x_` or `sn_`?: Not tested. | `ch02-architecture.md:1354` |
| `U-0585` | Store applications with an `sn_` scope use `/now/`. Service Operations Workspace is an example: its scope is `sn_sow` and its URL is `/now/sow/`. [PDI] We do not know … | `ch13-fluent-sdk.md:3002` |

### A Now Assist licence (AI features of UI Builder).

4 items, 5 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0798` | F-WSP-011 / Experience from an AI prompt: A tabbed experience with a landing page, a filtered list and a simple record page. The pages carry an "AI" tag. Records: not … | `ch17a-features-experience.md:334`; `ch17c-features-workspace.md:114` |
| `U-0953` | F-EDT-294 / Now Assist skill: Not yet observed | `ch17b-features-editor.md:721` |
| `U-0962` | F-EDT-328 / AI summary of a client script: No record changes are known | `ch17b-features-editor.md:793` |
| `U-0965` | F-EDT-340 / AI event configuration: The same JSON as a manual handler | `ch17b-features-editor.md:831` |

### An instance with domain separation turned on.

4 items, 4 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0091` | A variant in another domain is read only. The action **Create Override** makes a deep copy of the page definition for the current domain. The copy does not take the … | `ch03-experience-tables.md:91` |
| `U-0731` | We did not test domain separation on the PDI. (Context: The two theme statements disagree. The dictionary shows `sys_domain` and `sys_overrides` on `sys_ux_theme` and … | `ch16-lifecycle.md:1988` |
| `U-0767` | 14: Not tested. | `ch16-lifecycle.md:3149` |
| `U-0855` | F-VAR-032 / Override in a domain: `sys_ux_screen.sys_overrides` and `.sys_domain` exist. `sys_overrides` is empty on all 1936 screens of the PDI. Not yet observed | `ch17a-features-experience.md:737` |

### An older release (legacy Agent Workspace tables, older component storage).

3 items, 3 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0120` | The field list comes from the XML files of that app and not from a dictionary. So it may not be complete. [GH] | `ch03-experience-tables.md:2316` |
| `U-0282` | [SHARE] The dictionary of our instance has 13 fields on this table and has neither field. [PDI] So the two sources disagree. The meaning of `specialized` is not known. | `ch07-components.md:121` |
| `U-0283` | Version 24.0.1 of `@servicenow/cli` builds `sys_ux_lib_component_slot` records. The `now-ui.json` schema has a component key `slots[]`, an array of strings. [NPM] So the … | `ch07-components.md:174` |

### A second instance as the target of a move.

3 items, 3 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0547` | An administrator could export that set and import it on another instance. This project did not test that move. | `ch12-custom-components.md:3689` |
| `U-0548` | Whether the platform checks the tag prefix is not sure. (Context: The tag `x-758728-tui` inside the bundle stays the same. [SHARE]) | `ch12-custom-components.md:3695` |
| `U-0708` | - One presenter thinks normal scoped-app migration moves custom components. He did not test it. (Context: - Third-party components arrive by update set with the usual … | `ch16-lifecycle.md:1134` |

### A store app or plugin that is not installed on dev435256 (and the rule: do not install).

3 items, 3 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0707` | The notes do not show the preview error for these cases. (Context: \| Forge IDE \| `sn_codesearch_table` rows, a REST path, privileges on `sn_aia_agent` \| Code Search … | `ch16-lifecycle.md:1108` |
| `U-0763` | 9: No source. | `ch16-lifecycle.md:3144` |
| `U-1002` | F-WSP-020 / Move Agent Workspace changes to Service Operations Workspace: The utility copies customizations and makes update sets. Records: not yet observed | `ch17c-features-workspace.md:123` |

## Class D: not testable by experiment

Each group names the kind of source that can settle its items.

### Official product documentation or field help that defines the field, key or feature.

122 items, 124 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0004` | No single record on the PDI states the release family name. (Context: All UIBT write tests ran on 30.1.12. [TEST]) | `ch01-names.md:19` |
| `U-0014` | `sys_app_module.karuna_route`: [PDI] | `ch01-names.md:545` |
| `U-0019` | The two pages disagree. The first sentence may be older text. (Context: Another page says new customers get Next Experience by default. [DOC]) | `ch01-names.md:613` |
| `U-0025` | Theme Builder: [DOC] [VID svsT5rco43Q 23:31] | `ch01-names.md:897` |
| `U-0029` | Portal App Shell: [DOC] | `ch01-names.md:1015` |
| `U-0062` | 14: Store versions are 30.x. No record states the family. | `ch01-names.md:1349` |
| `U-0105` | `sys_ux_screen_attrs.advanced_performance_settings`: Not seen with a value | `ch03-experience-tables.md:1100` |
| `U-0109` | [VID vAF0j2it14U 5:41] [VID YKHqQ7Rm-Wo 6:01] UI Builder left `suffix` empty in our test. [TEST] The Fluent `Workspace()` function sets `suffix` to the same text as … | `ch03-experience-tables.md:1427` |
| `U-0119` | [PDI] The default of `tree_root` and of `picker` is a script that starts `javascript:(new UxPageElementInvariants(`. Our notes cut the rest. [PDI] The meaning of … | `ch03-experience-tables.md:2229` |
| `U-0140` | `controllerElementId`: `null` in every example. [SHARE] | `ch04-macroponent.md:614,615` |
| `U-0143` | Its meaning is not stated in any source. (Context: It is `true` on eight nodes of the "Workspace App Shell" record: four viewport nodes and four `MACROPONENT` nodes. … | `ch04-macroponent.md:797` |
| `U-0144` | The meaning of the key is not stated in any source. (Context: Each one is the Record List Header node of the list bundle, for example `record_list_header_1`. [GH] [PDI]) | `ch04-macroponent.md:803` |
| `U-0150` | The name comes from the idea that the page overrides the empty content of the component. That reading is ours. | `ch04-macroponent.md:959` |
| `U-0155` | So the shape of an event object in that field is not known. (Context: No macroponent on the instance fills `keyboard_shortcuts`. A read-only query for a value other than … | `ch04-macroponent.md:1368` |
| `U-0158` | `sourceEventCorrelationId`: `null` everywhere [GH] [SHARE] | `ch04-macroponent.md:1459` |
| `U-0159` | `isConfiguration`: `false` everywhere in the files [GH] [SHARE]. `true` on 1 instance mapping [PDI] | `ch04-macroponent.md:1460` |
| `U-0160` | `offRowStorageId`: `null` everywhere [GH] [SHARE] | `ch04-macroponent.md:1461` |
| `U-0162` | `sysId`: Optional. A string on 40 instance targets in 21 rows. No file record has the key. [PDI] | `ch04-macroponent.md:1522` |
| `U-0163` | We did not study what an `INTERACTION` target does. A generator should not write it. (Context: ```) | `ch04-macroponent.md:1533` |
| `U-0166` | `requireExplicitEventMapping`: 83 entries in 45 instance rows, always `null`. No file record has it [PDI] | `ch04-macroponent.md:1735,1736` |
| `U-0169` | `children`: [GH] [SHARE] | `ch04-macroponent.md:2014` |
| `U-0170` | `root`: [GH] [SHARE] | `ch04-macroponent.md:2015` |
| `U-0171` | `isInline`: [GH] [SHARE] | `ch04-macroponent.md:2016` |
| `U-0173` | `selectable`: A boolean. `false` in every example. | `ch04-macroponent.md:2210` |
| `U-0174` | `shape`: `""` in every entry. | `ch04-macroponent.md:2297` |
| `U-0201` | - What `isHero`, `isNonDestructive`, `isConfiguration`, `offRowStorageId`, `sourceEventCorrelationId`, `shape`, `selectable`, `children`, `root` and `isInline` do. | `ch04-macroponent.md:3898` |
| `U-0205` | - What the fields `interfaces` and `interactions` hold. They are empty on all 3732 rows. [PDI] (Context: - How the platform joins `root_component_config` of the page, … | `ch04-macroponent.md:3906` |
| `U-0206` | - What the non-empty form of `keyboard_shortcuts` looks like. No row has one. Section 4.4.13 has the tables on the other side of that link. [PDI] | `ch04-macroponent.md:3907` |
| `U-0210` | `sys_ux_data_broker.batch_exclude`: No help text. `true` on 7 rows. | `ch05-data.md:224` |
| `U-0212` | `selectable`: Seen on one input of "Multi-table data". | `ch05-data.md:319` |
| `U-0213` | We do not know how the builder uses this table. (Context: The table has no rows on the test instance. No other source in our notes shows a row. [PDI]) | `ch05-data.md:436` |
| `U-0214` | We do not know what "early evaluation" does. (Context: \| `sys_ux_macroponent_data_element_attribute.active` \| boolean, default `true` \| Turns the row on or off. \| … | `ch05-data.md:479` |
| `U-0215` | We did not test that claim. The table `sys_ux_data_broker_rest_external` exists but has no rows. (Context: They use a transform for outside endpoints. [VID 3SgY8E6T7oA … | `ch05-data.md:879` |
| `U-0226` | `requireExplicitEventMapping`: `null` on all 62 entries that have the key. | `ch05-data.md:1851` |
| `U-0227` | `deferred`: Seen on 7 controller entries, always `false`. | `ch05-data.md:1852` |
| `U-0281` | `sys_ux_lib_component.suspend_on_view_change`: Not explained in the notes. | `ch07-components.md:107` |
| `U-0284` | `sys_ux_lib_asset.bundled_asset`: Not explained in the notes. | `ch07-components.md:213` |
| `U-0286` | `selectable`: Not explained in the notes. | `ch07-components.md:378` |
| `U-0295` | `isHero`: `false` in every sample. The meaning is not known. | `ch07-components.md:810` |
| `U-0296` | `isNonDestructive`: `false` on every page node in the repository and Share samples. `true` on eight nodes of the app shell "Workspace App Shell". The meaning is not … | `ch07-components.md:811` |
| `U-0298` | - A `manage<Name>` property sits next to a state property. Examples are `manageValue` with `value`, `manageChecked` with `checked` and `manageSelectedItems` with … | `ch07-components.md:925` |
| `U-0306` | The table allows more than one engine. No field on `sys_ux_app_config`, `sys_ux_screen` or `sys_ux_macroponent` has "reflow" in its name except `disable_auto_reflow`. … | `ch07-components.md:1686` |
| `U-0316` | `sys_ux_component_preset.allow_extended_component`: `false` in the samples. Not explained. | `ch07-components.md:2127` |
| `U-0329` | ServiceNow can change those records in an upgrade. Speakers say that controller changes reach every page that uses the controller. [VID QjHOqdHRybk 56:18] Presets are … | `ch08-templates-controllers.md:308` |
| `U-0342` | [PDI] The exact run-time effect is not documented. A fair reading is this. With the flag on, the page must map controller events by itself. Then two forms do not both … | `ch08-templates-controllers.md:1864` |
| `U-0343` | `sys_uib_bundle_extension.modifications`: The changes to the bundle. No sample exists. | `ch08-templates-controllers.md:1947` |
| `U-0344` | The table name and the field names suggest a way to change a shipped bundle without a copy. No source describes it. | `ch08-templates-controllers.md:1949` |
| `U-0354` | Both rows have `sys_ux_page_property.suffix` equal to `name`. The four rows that UI Builder wrote have an empty `suffix`. All six rows have the same `unique_name` … | `ch09-workspaces.md:201` |
| `U-0372` | The notes do not show which field on a client script or a UI policy turns it on for a workspace. (Context: It has the fields `api`, `public_api` and `component`. The PDI … | `ch09-workspaces.md:1686` |
| `U-0380` | The property descriptions name Agent Workspace. The notes do not show whether a configurable workspace reads the properties. | `ch09-workspaces.md:2537` |
| `U-0382` | The meaning column is a reading of the field names. The notes hold no hint text for this table. (Context: \| `active` \| boolean \| Whether the button is in use \|) | `ch09-workspaces.md:2594` |
| `U-0383` | - The suffix of `glide.uxf.doc.ext.scripted.supported_scopes.*` is a scope name. The PDI has one such row. The notes do not show what the property allows. | `ch09-workspaces.md:2641` |
| `U-0384` | - The two `glide.uxr.prefetch.limit.*` properties pair with the field `sys_ux_app_config.prefetch_limits`. This link is a reading of the names. | `ch09-workspaces.md:2642` |
| `U-0385` | - `glide.par.export.use_uxf_renderer` belongs to the package "WebKit HTML to PDF". The name suggests the export of Platform Analytics dashboards. [PDI] | `ch09-workspaces.md:2643` |
| `U-0390` | The hint of `button_position` names "the activity". An activity is a playbook card. So this field belongs to the Playbook Card model. [PDI] | `ch10-actions.md:229` |
| `U-0411` | The default of `action_handler` is `(function(data) { })(data);`. [PDI] A read of the rows through the Table API returned no row. So this chapter has no sample value. | `ch10-actions.md:1573` |
| `U-0412` | Which builder uses these rows is not known. | `ch10-actions.md:1573` |
| `U-0429` | - What `sys_ux_widget_action` rows hold and which builder uses them. (Context: - How the platform uses the three playbook status tables, and what `sys_pd_panel_override` … | `ch10-actions.md:2337` |
| `U-0430` | All row counts come from the instance dev435256 on 2026-11-26. [PDI] The scope `polaris_app_shell` had version 30.1.2 on that day. The scope `sn_themes` had version … | `ch11-next-experience.md:41` |
| `U-0431` | Two tables hold reflow rules: `sys_ux_auto_reflow_engine` and `sys_ux_auto_reflow_rule`. Appendix A lists their fields. No source links these rows to the header. [PDI] | `ch11-next-experience.md:90` |
| `U-0450` | `colorGenerationVersion`: [SHARE] | `ch11-next-experience.md:1487` |
| `U-0458` | Other parent apps have their own namespace. The hint on `sys_ux_app.user_preference_namespace` implies names such as `glide.ui.udc.theme.variant` for the Unified … | `ch11-next-experience.md:2036` |
| `U-0464` | **The scale algorithm.** The function is `generateColorScale` in `lib/generate-colors-s/index.js`. The site names it "Color Generator Algo V1". [GH] The Share style key … | `ch11-next-experience.md:2360` |
| `U-0469` | A "branding editor" by that name is not in the documents that we read. [DOC] (Context: It does not theme Service Portal. [VID LoPLYSLVquM 37:40] The local component … | `ch11-next-experience.md:2593` |
| `U-0470` | The names suggest that the shell loads the theme, and that each component package ships its own copy of the theme behaviour. No record states this. | `ch11-next-experience.md:2608` |
| `U-0471` | The label suggests that the table decides which classic pages get Polaris styles. No record describes the exact effect of `allow` and `deny`. | `ch11-next-experience.md:2678` |
| `U-0475` | All 19 shell shortcuts have an empty `type` and `active` = `true`. No record states how the platform reads an empty `type`. [PDI] | `ch11-next-experience.md:2789` |
| `U-0481` | The Follow button on a classic form also gives in-product notifications. [VID TFMVBPjsj_g 0:14] The property `glide.polaris.follow.table_denylist` = `vtb_board` probably … | `ch11-next-experience.md:3022` |
| `U-0484` | `events`: [GH] | `ch12-custom-components.md:336` |
| `U-0486` | `reflect`: [GH] | `ch12-custom-components.md:431` |
| `U-0500` | `selectable`: [GH] | `ch12-custom-components.md:1009` |
| `U-0512` | Whether the `ui-component` extension needs that application on the instance is not sure. (Context: The README also links a second Store application, "CLI Metadata app". … | `ch12-custom-components.md:1476` |
| `U-0536` | What `specialized` does is not sure. (Context: The dictionary dump of dev435256 does not list these two fields. [PDI]) | `ch12-custom-components.md:2785` |
| `U-0539` | The sources do not explain the difference. The `sys_ux_event` rows of that component are not in the sources. | `ch12-custom-components.md:2992` |
| `U-0546` | So the option is real. The rest of the setup has no ServiceNow source in this book. (Context: The CLI package of version 30.2.0 has the option on `develop`, `deploy` and … | `ch12-custom-components.md:3646` |
| `U-0557` | - One guide example passes `tables: ['alm_asset', 'cmdb_ci', 'user']`. `user` is not a platform table name. It may be an error in the document. | `ch13-fluent-sdk.md:552` |
| `U-0558` | Both forms of `suffix` exist on working experiences. We do not know what `suffix` does at run time. (Context: \| `view` and `wbApplicabilityConfigId` \| always written … | `ch13-fluent-sdk.md:742` |
| `U-0575` | - The list control guide describes classic lists. It does not say if workspace lists use `sys_ui_list_control`. | `ch13-fluent-sdk.md:2159` |
| `U-0614` | - `access` is empty on every table. Neither `public` nor `package_private` is stored. How the platform reads an empty value is not proven. | `ch14-scopes.md:1027` |
| `U-0626` | - How the platform reads an empty `sys_db_object.access`. (Context: - Whether a Global client script or broker script meets any cross-scope check when it touches scoped … | `ch14-scopes.md:1271` |
| `U-0648` | The repository is from October 2024, so the release may explain the difference. (Context: One value differs from our test. That ACL holds `local_or_existing` = `Local`, … | `ch15-security.md:238` |
| `U-0652` | So `ux_page` may be the ACL type of the older model. The notes do not prove this. (Context: A macroponent is the record that holds a page or a component … | `ch15-security.md:445` |
| `U-0662` | The notes do not settle the rule. (Context: - A SOW engineering speaker describes tier 1 as "`itil` + member of Service Desk group". That reading needs both to apply. … | `ch15-security.md:995` |
| `U-0663` | - The same speaker said: "the user criteria plugin must be enabled by support". [VID sOQzachwvCc 38:56] This is older than the property documents. The sources disagree. | `ch15-security.md:1003` |
| `U-0676` | - `sys_claim` is ownership data of the file. The notes show no use of it as an access control. (Context: [GH] It names the scope that owns the record, in … | `ch15-security.md:1494` |
| `U-0677` | One repository from late 2025 has it on all 31 records. [GH] It seems that the instance writes it when it saves an application to source control. No source states when. | `ch15-security.md:1494` |
| `U-0678` | 8. UI Builder wrote `local_or_existing` = `Existing` on its route ACLs. [TEST] A community repository from 2024 holds `Local` on the route ACL that UI Builder made. [GH] … | `ch15-security.md:1566` |
| `U-0681` | The meaning of `domain_master` is not confirmed. (Context: The payloads of `sys_ux_theme_asset` in the shared files carry `sys_attachment` children. Section 16.4.5 shows … | `ch16-lifecycle.md:121` |
| `U-0710` | `sys_metadata_delete.sys_scope_delete`: Filled in the sample. Its meaning is not confirmed. [PDI] | `ch16-lifecycle.md:1343` |
| `U-0723` | The notes do not show what changes these values. (Context: `sys_ux_unified_cache_version` extends `sys_metadata`, so it is an application file. [PDI]) | `ch16-lifecycle.md:1837` |
| `U-0724` | The notes do not show what the "minimum content client cache" holds. (Context: …t starts with `sn-tinymce-20.0.4` \| "Comma separated asset names to exclude from UXF … | `ch16-lifecycle.md:1850` |
| `U-0725` | `sys_ux_managed_service_worker.universal`: `false` on all 8 rows. Its meaning is not confirmed. | `ch16-lifecycle.md:1867` |
| `U-0726` | The names suggest what three workers do. (Context: - No shared file and no community repository holds a row of this table. [SHARE] [GH]) | `ch16-lifecycle.md:1895` |
| `U-0728` | The notes do not show the direction of `order`. (Context: We did not read the scripts, so these three points are not confirmed.) | `ch16-lifecycle.md:1901` |
| `U-0729` | For a transpiler, these rows may be a second reason for old content after a commit. (Context: The Next Experience Developer Tools have a tab for service workers. Section … | `ch16-lifecycle.md:1904` |
| `U-0737` | `sys_ux_diagnostic_rule_m2m_document` has the fields `diagnostic_rule`, `subscribed_table` and `subscribed_id`. It is empty on the PDI, so its use is not known. [PDI] | `ch16-lifecycle.md:2312` |
| `U-0739` | So this monograph cannot confirm any `sn_debug` tool for UX pages. (Context: The PDI has no `sys_properties` row whose name holds `uxf.debug` or `ux.debug`. [PDI]) | `ch16-lifecycle.md:2435` |
| `U-0742` | `sys_ux_macroponent_data_element_attribute.exclude_from_early_evaluation`: One row on the PDI sets it to `true` for a data element of the Workspace App Shell. What … | `ch16-lifecycle.md:2516` |
| `U-0743` | `sys_ux_app_config.prefetch_limits`: A JSON field. It is empty on Service Operations Workspace and in all shared files. Its schema is not known. | `ch16-lifecycle.md:2517` |
| `U-0744` | The meaning of that key is not confirmed. (Context: The key is `true` on eight nodes of the Workspace App Shell: four viewport nodes and four `MACROPONENT` nodes. [PDI]) | `ch16-lifecycle.md:2524` |
| `U-0745` | The notes do not give the unit of `15000`. (Context: The description of `glide.uxf.lib.performance.monitoring.interval` links that property to the table in 16.15.6. … | `ch16-lifecycle.md:2577` |
| `U-0746` | The name suggests that the client sends those brokers outside the batched request. This is not confirmed. | `ch16-lifecycle.md:2580` |
| `U-0747` | - The two `glide.uxr.prefetch.limit.*` properties probably pair with `sys_ux_app_config.prefetch_limits`. The names are the only evidence. | `ch16-lifecycle.md:2599` |
| `U-0748` | - The name `glide.uxf.doc.ext.scripted.supported_scopes.<scope>` suggests one property per scope. The PDI has one such row. Its use is not known. | `ch16-lifecycle.md:2601` |
| `U-0749` | - The use of `allow_compat_mode` and of `glide.par.export.use_uxf_renderer` is not known. (Context: - The name `glide.uxf.doc.ext.scripted.supported_scopes.<scope>` … | `ch16-lifecycle.md:2602` |
| `U-0750` | The notes do not explain "UC". It may relate to `sys_ux_unified_cache_version`. (Context: These fields give a test a direct count of data broker calls and client scripts … | `ch16-lifecycle.md:2686` |
| `U-0765` | 11: Not confirmed. | `ch16-lifecycle.md:3146` |
| `U-0769` | 16: No source. | `ch16-lifecycle.md:3151` |
| `U-0781` | 32: No source. | `ch16-lifecycle.md:3167` |
| `U-0782` | 33: Names and values only. | `ch16-lifecycle.md:3168` |
| `U-0822` | F-SET-031 / Suffix on a page property: All six have the same `unique_name` pattern, so the suffix did not change `unique_name`. Another repository has a builder row with … | `ch17a-features-experience.md:432` |
| `U-0823` | F-SET-037 / Diagnostic rule subscription: `sys_ux_diagnostic_rule_m2m_document`: `diagnostic_rule`, `subscribed_table`, `subscribed_id`. The label is "UX Diagnostic Rule … | `ch17a-features-experience.md:438` |
| `U-0856` | F-VAR-034 / Rollback screen: `sys_ux_screen.rollback_screen` exists. It is empty on all screens of the PDI. Its use: not yet observed | `ch17a-features-experience.md:739` |
| `U-0983` | F-EDT-384 / Required system properties: The field `sys_ux_macroponent.required_sys_props` exists. It is empty in the samples. Not yet observed | `ch17b-features-editor.md:904` |
| `U-0989` | F-EDT-410 / Keyboard shortcuts of a page: The field `sys_ux_macroponent.keyboard_shortcuts` is a JSON object. Its keys are shortcut sys_ids. Its values are arrays of … | `ch17b-features-editor.md:946` |
| `U-0990` | F-EDT-410 / Keyboard shortcuts of a page: The id is a `sys_ux_keyboard_shortcut_definition` row on the instance. Its `name` is "Go to Record Tab". Its `action_key` is … | `ch17b-features-editor.md:946` |
| `U-0995` | `sys_ux_macroponent.interactions`: Empty in the samples. UI interactions may use it | `ch17b-features-editor.md:976` |
| `U-1012` | F-WSP-422 / Suffix and unique name of a page property: Another export has `suffix=chrome_toolbar` on a builder-made row. So both forms are valid. … | `ch17c-features-workspace.md:203` |
| `U-1043` | F-WSP-179 / Model: Catalog variable: `model` = `80dd9c0577113110121e8f1a5b5a99f0`. Model fields: `additional_properties`, `displayValue`, `name`, `value`, `variables`. 0 … | `ch17c-features-workspace.md:393` |
| `U-1055` | F-WSP-308 / Pages that get the new style: `sys_page_theme` (`name`, `type` `page` or `plugin`, `action` `allow` or `deny`, `customer`). 27 rows. The exact effect is not … | `ch17c-features-workspace.md:595` |
| `U-1061` | F-WSP-350 / Legacy workspace branding: `sys_aw_master_config.primary_color`, `sys_aw_master_config.brand_color` and `sys_aw_master_config.workspace_logo`. The source … | `ch17c-features-workspace.md:665` |
| `U-1119` | The smallest builder-made node has neither `isHero` nor `isNonDestructive`. [GH] Test: B1-03. **PARTLY ANSWERED [TEST]** (section 18.2.1): A page node may leave out … | `ch18-transpiler.md:2389` |

### A ServiceNow statement on history, naming or intent (release notes, blog, vendor answer), or the author of the exported app.

63 items, 64 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0006` | The speaker says ServiceNow introduced the framework in 2017 to power Agent Workspace. [VID 4DcI7rAA3ls 0:05] | `ch01-names.md:121` |
| `U-0007` | No official announcement of the rename is in the sources. (Context: A ServiceNow speaker says both names mean the same thing. [VID svsT5rco43Q 6:30]) | `ch01-names.md:139` |
| `U-0008` | A ServiceNow speaker says the extension was first listed as "DEX Developer Tools". [VID LQ55UUudd24 4:10] | `ch01-names.md:194` |
| `U-0010` | No source spells out "UXR". (Context: "UXR" also shows in names such as "UXR Base Experience Shell". [PDI]) | `ch01-names.md:234` |
| `U-0011` | No ServiceNow document or speaker states this meaning in words. (Context: \| Rule for the sys_id of each record (version 24.0.1) \| `md5("tectonic-mvp:" + parts)` \| … | `ch01-names.md:253` |
| `U-0015` | The sources do not state when the documentation changed from "UI16" to "Core UI". (Context: Core UI loads a new page for each click, and Next Experience is a single-page … | `ch01-names.md:561` |
| `U-0016` | The sources do not give an official first release for UI16. (Context: The sources do not state when the documentation changed from "UI16" to "Core UI".) | `ch01-names.md:562` |
| `U-0017` | One speaker recalls that UI16 arrived with the Geneva release in 2015. [VID LIOyt2rbQHo 2:00] (Context: The sources do not give an official first release for UI16.) | `ch01-names.md:563` |
| `U-0018` | No source defines the word. (Context: Two properties start with `glide.ui.concourse.`. [PDI]) | `ch01-names.md:584` |
| `U-0020` | This chapter does not choose one release. (Context: \| "around London/Madrid" \| [VID 5fvAfQ3E8dg 7:26] \|) | `ch01-names.md:640` |
| `U-0021` | The notes hold no official documentation page with one end date for all Agent Workspace products. (Context: - A ServiceNow speaker says most Agent Workspace products end … | `ch01-names.md:665` |
| `U-0022` | The sources do not state the release of this rename. (Context: Compare the sys_id of the app shell, not its name. [GH] [PDI]) | `ch01-names.md:770` |
| `U-0023` | The notes read that name as "Landing Page Editor". (Context: The PDI still has a Store application `sn_lp_editor` with the name "sn-lp-editor". [PDI]) | `ch01-names.md:818` |
| `U-0024` | ServiceNow does not state this as a rule. (Context: \| 30.x \| Brazil \| "30.0.37 - September 2026 (Brazil)", "30.1.12 - November 2026 (Brazil)" [DOC] \|) | `ch01-names.md:849` |
| `U-0026` | - **App Engine Studio.** A community article says the Quebec release introduced it. [COMM] No official first-release statement is in the notes. | `ch01-names.md:906` |
| `U-0027` | No source states that these names became Horizon in one line of renames. (Context: The documentation sentence is: "Theming is the ability to customize the Next … | `ch01-names.md:952` |
| `U-0028` | The speakers may count different sets of components. (Context: The counts for 2023 are higher than the counts for Washington DC, which is a later release.) | `ch01-names.md:972` |
| `U-0030` | No other source defines "canvas" as a product name. (Context: Chapter 15 covers this ACL.) | `ch01-names.md:1062` |
| `U-0037` | No source says that Lux replaces the Next Experience UI Framework. (Context: The Lux pages in the notes do not mention UI Builder, Seismic, Polaris or Next Experience. … | `ch01-names.md:1163` |
| `U-0038` | So the tool may have had that name first. No source states the rename. (Context: A video also says "ServiceNow AI Experience Lab". [VID vCVSGu9SQ2E 0:01]) | `ch01-names.md:1168` |
| `U-0040` | No source states that the `sys_aix_*` tables are the record model of Lux in these words. (Context: An "AI Experience" row is a `sys_aix_experience` row. An experience … | `ch01-names.md:1209` |
| `U-0041` | No source states that these tables will replace the `sys_ux_*` tables. (Context: The link comes from the menu title "Lux Framework" and from the `/aiux/` prefix. [PDI] … | `ch01-names.md:1211` |
| `U-0042` | Madrid or New York: see 1.6.1 | `ch01-names.md:1228` |
| `U-0043` | - The notes hold no source for the first release of UI16. (Context: Notes on the timeline:) | `ch01-names.md:1247` |
| `U-0044` | - One speaker says workspaces have been "out since Rome". [VID sWBpJKOoWrs 3:04] Other sources date configurable workspaces to Quebec. | `ch01-names.md:1248` |
| `U-0045` | - A community index places configurable workspaces at San Diego. [COMM] Other sources say Quebec. The likely reading is: the first ones in Quebec, most product … | `ch01-names.md:1249` |
| `U-0046` | Legacy UI Builder: Store application `sn_lp_editor` "sn-lp-editor" [PDI] | `ch01-names.md:1285` |
| `U-0047` | 1: Madrid, New York and London are all named. | `ch01-names.md:1332` |
| `U-0048` | 2: Only per-product statements. | `ch01-names.md:1333` |
| `U-0049` | 3: Not found. | `ch01-names.md:1334` |
| `U-0050` | 4: Only community posts and videos. | `ch01-names.md:1335` |
| `U-0051` | 6: Not defined in any source. | `ch01-names.md:1337` |
| `U-0052` | 6a: The npm package points at the build tool. No ServiceNow text states it. | `ch01-names.md:1338` |
| `U-0054` | 6c: Exports from 2022 have the old name. An export from December 2025 has the new name. | `ch01-names.md:1340` |
| `U-0055` | 7: Quebec in most sources; San Diego in one. | `ch01-names.md:1341` |
| `U-0056` | 8: Zurich in the notes; older notes not checked. | `ch01-names.md:1342` |
| `U-0057` | 9: The documentation gives both answers. | `ch01-names.md:1343` |
| `U-0058` | 10: The two sets of notes disagree. The PDI has "Portal App Shell (Deprecated)". | `ch01-names.md:1344` |
| `U-0059` | 11: Not stated by a source. | `ch01-names.md:1345,1346` |
| `U-0060` | 12a: The menu "Lux Framework" and the SDK plugin `AiuxPlugin` point that way. No source states it. | `ch01-names.md:1347` |
| `U-0061` | 13: The PDI property links the first label to a URL with the second name. No source says so in words. | `ch01-names.md:1348` |
| `U-0101` | The two users are the demo users `abel.tuter` and `abraham.lincoln`. [PDI] No `sys_ux_app_route` row on the instance has the sys_id in `route`. [PDI] So the row points … | `ch03-experience-tables.md:760` |
| `U-0165` | Treat that as a fault in one record. (Context: One shipped record breaks the array rule. The `data` field of "WDF Unified Hub App Shell" holds an object that looks like … | `ch04-macroponent.md:1718` |
| `U-0190` | So the author of that app did not pick "Build responsive", or that release had no such choice. We cannot tell which. | `ch04-macroponent.md:3333` |
| `U-0218` | The first has `props` but no script. We do not know why these rows are in the base table. (Context: Two rows have the class `sys_ux_data_broker` itself. They are "SOW - … | `ch05-data.md:1225` |
| `U-0304` | One row has the label "My Component" and the tag `sn-window-manager`. [PDI] "My Component" is the default label of a new `now-ui.json`. [VID ydtlrsFjwBA 57:12] [NPM] So … | `ch07-components.md:1303` |
| `U-0338` | [PDI] The UI controller logic appears to have moved into the Form controller. The system property in 8.4.11 supports this reading: it maps "UI Controller Record Page" to … | `ch08-templates-controllers.md:1058` |
| `U-0355` | One GitHub repository holds a generated workspace with 16 page properties. The notes do not say which wizard generated it. [GH] | `ch09-workspaces.md:265` |
| `U-0427` | - Why 4 action rows point to `sys_ui_interaction` sys_ids that have no row on the instance. (Context: - The rule behind `sys_ux_form_action_layout.specificity`. One new … | `ch10-actions.md:2334` |
| `U-0433` | These three rows belong to the store apps `sn_upgrade_mgmt` and `sn_notif_dashboard`. They still have `page` = Unified Navigation App. The values look like builder … | `ch11-next-experience.md:391` |
| `U-0439` | The hint of `karuna_route` reads: "Path to this module's Karuna replacement experience, offered alongside the module's own link. Clients that render Karuna experiences … | `ch11-next-experience.md:800` |
| `U-0476` | [PDI] So the same keys start the same action in two components. Each component has its own definition row. The applicability row lets the second component reuse the keys … | `ch11-next-experience.md:2824` |
| `U-0489` | No handler for it is in the repository. What handles it is not sure. (Context: The customer 360 sample sends `PREVIEW_RECORD` with the payload `{table: 'sys_user',` … | `ch12-custom-components.md:533` |
| `U-0523` | One speaker names "now-cli 18" for the Paris release.: [VID ydtlrsFjwBA 6:06] | `ch12-custom-components.md:1957` |
| `U-0550` | The speaker guessed that authors would write components in the platform. That is a guess, not a fact. | `ch12-custom-components.md:3748` |
| `U-0586` | These tables are not `sys_ux_*` tables. So this is another framework. It is not UI Builder. We do not know which ServiceNow tool writes these tables on an instance. We … | `ch13-fluent-sdk.md:3090` |
| `U-0591` | The Fluent application has `source` = `global`. [TEST] The Share application and the GitLab application have `source` = their own `sys_id`. [SHARE] [GH] The cause is not … | `ch14-scopes.md:189` |
| `U-0592` | The `sys_app` row has `sys_created_on` = 2025-12-05. [GH] So the records are three days older than the application row. The author may have built the experience in … | `ch14-scopes.md:198` |
| `U-0593` | That reading would explain `sys_package` = `global`. | `ch14-scopes.md:198` |
| `U-0598` | One limit applies. The ACL row is from 2025-12-02, and the application row is from 2025-12-05. [GH] So UI Builder may have written the ACL while Global was selected. | `ch14-scopes.md:507` |
| `U-0624` | For case B, prefer `sys_package` = the application `sys_id`. The Fluent test and CodeNow use that value. [TEST] [SHARE] The `global` value comes from one repository … | `ch14-scopes.md:1260` |
| `U-0630` | - Why one case B repository has `sys_package` = `global` on every record. A move of the records from Global is one reading. | `ch14-scopes.md:1279` |
| `U-0634` | - Why `sys_app.source` is `global` in the Fluent application and a `sys_id` in the Share and GitLab applications. | `ch14-scopes.md:1284` |

### The video itself: watch it again, or ask the speaker. The claim is a spoken detail.

35 items, 35 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0009` | The speaker does not give the exact property name. (Context: One speaker says a search for "seismic email client" finds a property for the classic email client. [VID … | `ch01-names.md:201` |
| `U-0031` | "stage 3.0": [VID m0IgJA-F8ew 18:29] | `ch01-names.md:1106` |
| `U-0032` | "visual data binding": [VID m0IgJA-F8ew 18:29] | `ch01-names.md:1108` |
| `U-0033` | "L1": [VID OwlxigbrcMU 27:17] | `ch01-names.md:1109` |
| `U-0034` | "UXR blank app shell": [VID IWpuwOT2IMk 4:37] | `ch01-names.md:1112` |
| `U-0035` | The time stamps for these three rows are therefore not certain. (Context: The notes give three videos for "stage 3.0", "visual data binding" and "L1" as one group.) | `ch01-names.md:1115` |
| `U-0036` | "BYOUI Files": [GH] | `ch01-names.md:1140` |
| `U-0093` | One video types a third key for "forgot password"; the captions do not show the exact key. [VID i6YusOVasao 4:00] | `ch03-experience-tables.md:197` |
| `U-0230` | One speaker reports that the data is sometimes not ready in the success event. He gives no cause. (Context: A success handler runs each time the data resource runs, for … | `ch05-data.md:2106` |
| `U-0251` | - One speaker says the docs describe a synchronous way to set state. The speaker could not make it work. The notes do not name the API. [VID Pp3uUdTHtQ0 31:20] | `ch06-scripts-events.md:188` |
| `U-0320` | [VID Y8gfGxmj-zM 238:07] (Context: ```) | `ch07-components.md:2354` |
| `U-0325` | [VID 42ZmioVMfzA 41:00] (Context: ```) | `ch07-components.md:2553` |
| `U-0362` | The author adds a content record and chooses "Next Experience". The notification then shows under the bell in the header and links to the record. [VID jK1PO0mlar4 14:30] … | `ch09-workspaces.md:677` |
| `U-0371` | The legacy Agent Workspace stores side panel tabs as records. One video shows the fields Name, Implemented as, UI component, Icon, Table, Workspace, View and Component … | `ch09-workspaces.md:1639` |
| `U-0485` | A video also names a `transformState` key. The line as typed in that video is not sure. [VID kr-9imEmOpo 18:04] | `ch12-custom-components.md:338` |
| `U-0498` | One video says there are three type values for a manifest. The sources name only two. [VID YO-mKqtfmQA 7:24] | `ch12-custom-components.md:977` |
| `U-0502` | The sources do not show the key name. (Context: The speaker says to turn that on for every label and help text that users see. [VID ak2cGXClaJ0 23:44]) | `ch12-custom-components.md:1077` |
| `U-0503` | The component level has the key `requiredTranslationKeys`. Whether the speaker means that key is not sure. [NPM] | `ch12-custom-components.md:1079` |
| `U-0517` | One video uses `snc configure profile set --profile <name>` because the default profile failed. [VID QjUk1HnZwp4 0:58] | `ch12-custom-components.md:1668` |
| `U-0525` | Apple silicon: [VID QjUk1HnZwp4 0:58] | `ch12-custom-components.md:2108` |
| `U-0545` | The answer was that a developer can use them through a CLI component. The answer was not exact. (Context: One speaker got a question about the libraries Shoelace and … | `ch12-custom-components.md:3517` |
| `U-0649` | GRC roles heard as "corporate compliance manager" and "corporate compliance analyst": [VID MLkK8OM-DIA 3:58] | `ch15-security.md:261` |
| `U-0664` | - A video description lists these audience condition types: role, group, "User Criteria (if using Adaptive Experiences)" and custom conditions. No other source confirms … | `ch15-security.md:1008` |
| `U-0665` | - The SOW setting for the Overview tab works by user criteria. It did not work in one demo. [VID w-TPY5-C0uw 53:10] | `ch15-security.md:1009` |
| `U-0672` | A component can hide itself with a script on its hidden property. One video gives this example. The digest marks it as not seen on screen. [VID MM24xvPPTD8 2:30] | `ch15-security.md:1321` |
| `U-0718` | The spoken app id "sn-ui-builder" and the version numbers in the videos are not confirmed. (Context: \| The UI Builder landing page loads slowly after an upgrade. \| … | `ch16-lifecycle.md:1563` |
| `U-0719` | Two changes that look small also make a record customer-owned. These come from digest notes, not from spoken words. | `ch16-lifecycle.md:1586` |
| `U-0720` | Pasting shipped code into an override of the Service Operations Workspace "Utils" client script include hides later store updates. This is an inference by a note writer. | `ch16-lifecycle.md:1591` |
| `U-0730` | - Another speaker believes theming by domain is not officially supported. (Context: - The theme and style forms show a Domain field with the value `global`. [VID … | `ch16-lifecycle.md:1983` |
| `U-0751` | The direction of the subtraction is not confirmed. (Context: In the compare view "a positive number indicates degraded performance". [VID lEFDtAxnUQY 7:17]) | `ch16-lifecycle.md:2722` |
| `U-0752` | The browser reduces the precision of timestamps. A system property raises it, but the speaker does not name it. | `ch16-lifecycle.md:2723` |
| `U-0753` | The data arrives in batches, "maybe once or twice a day".: | `ch16-lifecycle.md:2751` |
| `U-0757` | One unverified report says the "List" component was not found on Zurich. (Context: \| The Quebec CLI did not create event records from `now-ui.json`. \| [VID fyBVjuAY1wo … | `ch16-lifecycle.md:3074` |
| `U-0880` | It also wrote `sys_ux_macroponent.required_translations` = `[ {"message": "Managers View", "comment": ""} ]`. The video does not say whether the author picked the tag … | `ch17b-features-editor.md:190` |
| `U-1062` | F-WSP-434 / Header logo for one experience by records (older path): The source shows no table names. By the labels, the rows are the same as in F-WSP-327 and F-WSP-329 | `ch17c-features-workspace.md:666` |

### ServiceNow internal code that is not readable on the instance. Needs a vendor answer.

31 items, 32 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0012` | The notes did not open the `snc` program, so the exact hand-over from `snc` to the Node.js code is not confirmed. | `ch01-names.md:316` |
| `U-0039` | The notes do not show how a developer writes these records. (Context: It is not an API that you call in a Fluent source file. [SDK]) | `ch01-names.md:1204` |
| `U-0053` | 6b: The notes did not open the `snc` program. | `ch01-names.md:1339` |
| `U-0112` | So the Fluent SDK stores an app configuration sys_id under a name that points to an audience. What the platform does with the value is not known. | `ch03-experience-tables.md:1599` |
| `U-0115` | So the platform does not enforce this schema on save. Treat the schema as a list of key names and types from 2020. Copy the real shape from a value that UI Builder … | `ch03-experience-tables.md:1756` |
| `U-0130` | 26: Test UIBT-63 saw it, and one stock experience shows the same. No record gives the reason. | `ch03-experience-tables.md:2984` |
| `U-0287` | The fields are `required_sys_props`, `required_translation_keys`, `required_user_prefs` and `suspend_on_view_change`. The notes did not trace the code that copies each … | `ch07-components.md:498` |
| `U-0297` | So they also have no `sys_uib_toolbox_component` row. A search of the 471 toolbox rows finds no entry named "Repeater", "Viewport" or "Conditional renderer". [PDI] UI … | `ch07-components.md:833` |
| `U-0351` | The List steps match List controller operations such as `LIST_CTRL#SET_QUERY` and `LIST_CTRL#GROUP_BY_COLUMN`. That explains why a Form interaction needs a form … | `ch08-templates-controllers.md:2265` |
| `U-0353` | - **A component deploy can also write presets.** Version 30.2.0 of the package names `sys_ux_component_preset` and `sys_ux_client_script` among its tables. [NPM] Which … | `ch08-templates-controllers.md:2326` |
| `U-0378` | The notes do not show how the Next Experience frame finds the "Unified Navigation" configuration row. | `ch09-workspaces.md:2330` |
| `U-0444` | Its scope is `polaris_app_shell`. Its fields are `status` (choices `ready_to_install`, `ready_to_update`) and `status_count`. It has 2 rows: "Ready to update" 175 and … | `ch11-next-experience.md:948` |
| `U-0473` | The `action_key` is a name inside the code of the component. So a record alone probably cannot add a new action to a component. It can start an action that the component … | `ch11-next-experience.md:2744` |
| `U-0474` | `TRIGGER_ACTION` is the generic action of the Action bar component. The payload key `actionName` names the action to run. The three values above look like names of … | `ch11-next-experience.md:2762` |
| `U-0480` | We found no page property that tells the shell to use the "Unified Navigation" config row. (Context: … second row has a `link_url` that starts … | `ch11-next-experience.md:2975` |
| `U-0521` | Its error text names the "Ux Development plugin". It looks like an internal path, not the public deploy. | `ch12-custom-components.md:1895` |
| `U-0580` | `scripts/polaris_theme_refresh_observer.js`: By its name, a script for theme changes. We do not know its behaviour. | `ch13-fluent-sdk.md:2586` |
| `U-0600` | [PDI] The other 68 have a prefix that names another scope. [PDI] For example, `global.Data Driven Tabs` sits in scope `now_uxf_tab_set`. [PDI] Three of 216 client script … | `ch14-scopes.md:545` |
| `U-0682` | App Immutables processor: Cached application data. The exact content is not confirmed. | `ch16-lifecycle.md:223` |
| `U-0683` | The topic column is our reading of the names. (Context: The `http_method` values in this table come from the rows on the PDI. [PDI]) | `ch16-lifecycle.md:229` |
| `U-0697` | - Why those 28 rows and the 6 shared rows hold `/` is not known. (Context: - On the instance, 419 `sys_ux_page_property` rows hold `global` and 28 hold `/`. [PDI]) | `ch16-lifecycle.md:733,1972` |
| `U-0702` | **The formula of `payload_hash`** is still not known. (Context: - The platform stored the cut text as it was. The runtime showed "No content available." The editor … | `ch16-lifecycle.md:880` |
| `U-0771` | 18: The dictionary default of this field is `global`. The default on `sys_ux_screen` is `/`. [PDI] Why some page property rows hold `/` is not known. | `ch16-lifecycle.md:3153` |
| `U-1054` | F-WSP-304 / Banner in the shell: `sys_ux_banner_announcement_config` row `36aefd8153223010f296ddeeff7b12e9`. `sys_ux_m2m_banner_announcement`. How the shell finds this … | `ch17c-features-workspace.md:591` |
| `U-1063` | F-WSP-351 / Set up the command-line tool: The documents list three sign-in methods for a profile: basic, OAuth, and OAuth with multi-factor authentication. The package … | `ch17c-features-workspace.md:680` |
| `U-1102` | The validator reported one of the four faults: the missing form factor. It stopped no save. [TEST] So a form save with no message does not prove that `composition` is … | `ch18-transpiler.md:1973` |
| `U-1109` | One more fact about `payload_hash` comes from our own generator. We computed the Java `String.hashCode` of a real payload from a Share file. The result was `601936097`. … | `ch18-transpiler.md:2199` |
| `U-1115` | It never stopped the save. `UxFrameworkScriptables` has no `sys_script_include` row, so nobody can read the checks on the instance. [PDI] The full list of checks is … | `ch18-transpiler.md:2370` |
| `U-1117` | Test: B1-04. **PARTLY ANSWERED [TEST]** (section 18.2.1): None of the three fields is needed. The platform accepts and keeps a wrong `payload_hash`. The formula is still … | `ch18-transpiler.md:2374` |
| `U-1122` | 48. Why does `admin` pass a role audience without the role? Test UIBT-07 saw it. Two older videos say the opposite (Chapter 15, section 15.6.4). | `ch18-transpiler.md:2441` |
| `U-1125` | 53. Why is a Workspace App Shell experience with an empty `parent_app` still served inside the Unified Navigation frame? Test UIBT-63 saw it. | `ch18-transpiler.md:2449` |

### Not a claim. The line explains the [UNSURE] tag or sums up other items.

17 items, 17 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0001` |  | `ch00-front.md:48` |
| `U-0002` | - Behaviour that needs a write test stays (Context: - Checkers verified a sample of claims in each chapter. They did not verify every sentence.) | `ch00-front.md:55` |
| `U-0005` |  | `ch01-names.md:38` |
| `U-0195` | Each rule names its evidence. A rule with (Context: ## 4.17 Rules a generator must follow) | `ch04-macroponent.md:3730` |
| `U-0280` | Open points, all (Context: - Platform event sys_ids are stable across the sources: the same ids appear on the instance, in the GitHub apps and in the Share files. [PDI] … | `ch06-scripts-events.md:2734` |
| `U-0386` | Counts marked [PDI] come from the instance dev435256. This chapter marks runtime behaviour (Context: The action bar is the row of buttons at the top of a workspace form. … | `ch10-actions.md:11` |
| `U-0510` | Two points stay open. (Context: In version 30.2.0, the commands `login` and `logout` only print a deprecation message (section 12.7.4). [NPM]) | `ch12-custom-components.md:1382` |
| `U-0540` | This table joins the two. Rows with (Context: The QuizNow repository has the manifest and the deployed records side by side. [GH]) | `ch12-custom-components.md:3144` |
| `U-0544` | The rule has limits in this book. (Context: The test proved the first result with two deploys (section 12.7.14). [TEST]) | `ch12-custom-components.md:3260` |
| `U-0784` | The text "not yet observed (Context: \| Evidence \| The source of the row. \|) | `ch17a-features-experience.md:20` |
| `U-0785` |  | `ch17a-features-experience.md:51` |
| `U-0872` | - **Records and JSON that result**: the table, the field and the JSON keys that change. A result that no source shows is written as "not yet observed | `ch17b-features-editor.md:32` |
| `U-0996` | When no source shows the records, the cell says "not yet observed (Context: \| Evidence \| The evidence tags. \|) | `ch17c-features-workspace.md:59` |
| `U-0997` |  | `ch17c-features-workspace.md:75` |
| `U-1072` | Other rows mix video evidence with instance or document evidence. In those rows, a cell that says "not yet observed | `ch17c-features-workspace.md:840` |
| `U-1073` | **What these tests did not cover.** Later tests closed the first and the third point. The other points are still | `ch18-transpiler.md:225` |
| `U-1126` | These parts did not run in the batch: the form save of B1-05 (test UIBT-00f made it later), the `scratchPad` part of B1-03, and the `display_value` and `type` parts of … | `ch18-transpiler.md:2610` |

### Release notes that name the release of a change.

14 items, 14 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0013` | The notes did not check older release notes for Coral, so the first release is not certain. (Context: A video also says the Coral theme is new in Zurich. [VID … | `ch01-names.md:393` |
| `U-0122` | [GH] Its fields are `claim_owner_scope`, `claim_timestamp`, `metadata_update_name`, `previous_claim_app_version`, `previous_claim_name` and `previous_claim_scope`. [GH] … | `ch03-experience-tables.md:2546` |
| `U-0238` | We do not know which release changed the pattern. (Context: `now_default` is the `queryId` of the default breakpoint. Both rows have `type` `transform`, `target` … | `ch05-data.md:2710` |
| `U-0285` | All rows in this table come from Share update sets and community repositories. [SHARE] [GH] No source states which release changed the storage. | `ch07-components.md:248` |
| `U-0533` | No source states which release made the change. (Context: The newer set keeps the code in `sys_ux_lib_asset.content`. [SHARE]) | `ch12-custom-components.md:2724` |
| `U-0534` | One repository has file names for both tables. Whether both can exist for one component is not sure. [GH] | `ch12-custom-components.md:2725` |
| `U-0535` | So the asset-only set exists by version 27.4.1 at the latest. The exact version is not known. (Context: - The test deploy with version 30.2.0 wrote assets only. It wrote … | `ch12-custom-components.md:2733` |
| `U-0609` | [GH] In that case B application, `previous_claim_scope` holds the application `sys_id`, not the text `global`. [GH] The Cafeteria Management files from 2024 have no … | `ch14-scopes.md:785` |
| `U-0646` | - Which release adds the `sys_claim` element to repository files. (Context: - Which code writes the route ACL at create time, and whether it uses the four steps of … | `ch14-scopes.md:1316` |
| `U-0666` | [TEST] The audience held only `uibm_t07_role`. The user `admin` does not have that role and still got the audience variant. So on this instance `admin` passes a role … | `ch15-security.md:1033` |
| `U-0713` | The release that adds these parts is not known. (Context: One `claim_timestamp` value is the hexadecimal text `19aeeff90a30000001`. [GH]) | `ch16-lifecycle.md:1385` |
| `U-0722` | One names Xanadu. [VID m8g-rq7ycQs 17:43] One names the fourth store release of 2024. [VID 0BHBzarHrT8 18:22] One names Yokohama. [VID nJF6zyjL0M0 39:25] A second list … | `ch16-lifecycle.md:1770` |
| `U-0770` | 17: Not known. | `ch16-lifecycle.md:3152` |
| `U-1088` | `sys_claim`: The platform writes it. All 31 records of one late-2025 app carry it. The release that added it is not stated. | `ch18-transpiler.md:1565` |

### A desk read of the npm package or SDK source files. No instance needed.

13 items, 13 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0479` | In the npm package `@servicenow/cli` version 30.2.0, the template of the file `now-ui.json` has a part named `shortcuts`. The generator leaves that part out when it runs … | `ch11-next-experience.md:2920` |
| `U-0483` | This project did not trace the full file list of a 30.2.0 `project` run. (Context: `example/element.js` is the same file in both templates. [NPM]) | `ch12-custom-components.md:180` |
| `U-0499` | This project did not read the list for version 30.2.0. (Context: The name `global.shared-page` is on dev435256 but not in the CLI list. [PDI] [NPM]) | `ch12-custom-components.md:985` |
| `U-0501` | No source gives a complete list of `fieldType` values. (Context: \| `table_name` \| Name of a table \| [GH] \|) | `ch12-custom-components.md:1026` |
| `U-0504` | A second rule set is in `@servicenow/component-schema-validation`. This project did not read it. (Context: Version 30.2.0 has the same shapes with slightly looser rules. … | `ch12-custom-components.md:1182` |
| `U-0511` | Which version made the change to one bundle is not known. (Context: They hold only build script tables and no templates. [NPM]) | `ch12-custom-components.md:1448` |
| `U-0513` | This project did not list what the download holds. (Context: The test installed `snc` 1.1.3 with the macOS installer from the official GitHub release. [TEST]) | `ch12-custom-components.md:1485` |
| `U-0514` | `now-cli login` is deprecated from this version, as read in the package. The exact first version is not known. [NPM] | `ch12-custom-components.md:1540` |
| `U-0572` | [SDK] We did not check this list for 4.14.3. (Context: ### 13.10.3 Typed and untyped tables) | `ch13-fluent-sdk.md:2113` |
| `U-0574` | - The 4.13.3 type files hold a table `sysrule_view_workspace`. The 4.14.3 documents do not name it. The text is not in the 4.14.3 build code. So the SDK gives no help … | `ch13-fluent-sdk.md:2158` |
| `U-0576` | `protectionPolicy`: The UI Page plugin does not list it. The mapping comes from the UI Macro plugin. | `ch13-fluent-sdk.md:2228` |
| `U-0581` | The package `@servicenow/isomorphic-rollup` was not in our sources. So we do not know how it rewrites `<script src="./main.tsx">` to its final URL. | `ch13-fluent-sdk.md:2717` |
| `U-0687` | The table describes version 24.0.1. We did not trace these cases in the 30.2.0 bundle. (Context: \| The row is only in the new build \| The deploy creates it. \| The … | `ch16-lifecycle.md:375` |

### A recount or compare of files in `sources/`. No instance needed.

7 items, 7 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0135` | The chapter writer counted the instance dump from the files in `sources/instance`. No note file holds these counts, and the checker did not count them again. | `ch04-macroponent.md:363` |
| `U-0234` | The left column pairs each text form with a stored type. The pairing follows from the meaning of each type in our notes. The `@` texts for `record.acl`, `bare`, … | `ch05-data.md:2332` |
| `U-0240` | In one ServiceNow Share application, `predicate_bundle` and `order` are empty on the view configs. We did not trace how those view configs reach their definition. [SHARE] | `ch05-data.md:2893` |
| `U-0537` | The values are likely the `sys_ux_lib_component` rows of those components. (Context: The QuizNow manifest lists 3 `innerComponents`. The counts match. [GH]) | `ch12-custom-components.md:2814` |
| `U-0559` | That page has the same 10 properties, the same 2 data resources, the same 8 top-level nodes and the same 46 nodes. [GH] So the SDK template is very likely a copy of that … | `ch13-fluent-sdk.md:922` |
| `U-0705` | No source in the notes shows a UI Builder page that points to a `pa_dashboards` row. (Context: One shared app holds `sys_scope_privilege` rows for `pa_dashboards`, … | `ch16-lifecycle.md:992` |
| `U-0890` | F-EDT-087 / Hide component with a fixed value: `isHidden` is a `JSON_LITERAL` with the value `true`. The sample count does not split the values | `ch17b-features-editor.md:267` |

## Class E: already settled, the tag is stale

Each group names the test and the notes file that settle its items. The tags at these places can be removed. Some lines hold a second, open tag: remove only the tag of the settled sentence.

### Settled by UIBT-34. notes/instance/uibt-results-C-editor2.md: a mapping in `internal_event_mappings` to `sn_canvas_core.NAV_ITEM_SELECTED` works with an empty `sys_ux_screen.event_mappings`.

2 items, 6 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0082` | How the relay events of that copy reach the app shell with no screen mapping is not known. (Context: The page still bridges one event itself. Its … | `ch02-architecture.md:1248,1364`; `ch04-macroponent.md:2541,3894`; `ch17b-features-editor.md:841` |
| `U-0104` | Its screen has an empty `event_mappings`. The page maps `sn_uib_base_aw.LIST#NAV_ITEM_SELECTED` to `sn_canvas_core.NAV_ITEM_SELECTED` in its own … | `ch03-experience-tables.md:1012` |

### Settled by UIBT-27. notes/instance/uibt-results-F-access.md: set D was imported as XML; the page binds the broker output; the `execute` ACL named by the broker sys_id is needed.

3 items, 3 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0243` | Then bind a property to its output. For the entry above, the stored address is `["get_instance_name_1","output"]`. [GH] | `ch05-data.md:3264` |
| `U-0245` | The payload below is a pattern. We built it from the rules above and the field list. It is not a copy of a real file, and we did not import it. | `ch05-data.md:3292` |
| `U-0571` | It is not an official document. It says a transform data broker needs an ACL of type `ux_data_broker` with the operation `execute`. The ACL name is the sys_id of the … | `ch13-fluent-sdk.md:1883` |

### Settled by B1-12 and UIBT-06. notes/instance/uibt-results-A-experience.md: the lowest `sys_ux_screen.order` wins; a matching condition ranks first.

2 items, 2 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0074` | One digest writer: The writer doubted "lower wins" and recalled a rule that the higher value wins. | `ch02-architecture.md:670` |
| `U-0857` | Two digest notes on the videos flag that other guidance states the opposite direction. They give no source for it. | `ch17a-features-experience.md:757` |

### Settled by UIBT-83. notes/instance/uibt-results-E-fluent.md: `now-sdk transform` ran; a new instance row becomes a file under `generated/other`.

2 items, 2 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0561` | A new page or a new page property is an example. The plugin reports these as `unhandledRecords`, and the result is `'partial'`. They do not become part of the … | `ch13-fluent-sdk.md:961` |
| `U-0716` | - We did not test `now-sdk transform` or a download of the app. (Context: - `Record()` accepted raw `sys_ux_data_broker_transform`, `sys_ux_client_script_include` and … | `ch16-lifecycle.md:1449` |

### Settled by UIBT-01 and UIBT-11. notes/instance/uibt-results-A-experience.md: experiences load with no category row; the row only adds the menu entry.

1 items, 1 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0067` | [PDI] Seven shipped experiences on dev435256 have a category row. [PDI] Two test workspaces from the Fluent SDK have one too. [TEST] The category does not take part in … | `ch02-architecture.md:196` |

### Settled by UIBT-25. notes/instance/uibt-results-B-editor1.md: the address array of a `DATA_OUTPUT_BINDING` works as written.

1 items, 1 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0235` | So `@data.lookup_record_1.result.number.displayValue` has the address `["lookup_record_1","result","number","displayValue"]`. This is our reading of the rule above. | `ch05-data.md:2336` |

### Settled by B1-05. monograph/ch18-transpiler.md section 18.2.1: a commit does not fill `api_name`.

1 items, 1 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0246` | We did not test whether the business rule fills `api_name` when an update set commits. Write the field yourself. | `ch05-data.md:3327` |

### Settled by UIBT-81. notes/instance/uibt-corrections-2026-11-27.md section 5: `Acl({dataBroker})` does not accept a `Record()` of the child table; only the sys_id string works.

1 items, 1 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0248` | We did not write a data broker ACL with Fluent. We do not know if `dataBroker` accepts a `Record()` of the child table `sys_ux_data_broker_transform`. | `ch05-data.md:3387` |

### Settled by UIBT-03. notes/instance/uibt-results-A-experience.md and section 14.8.1: UI Builder lists the named application as its own entry.

1 items, 1 tags.

| Item | Statement | Places |
|---|---|---|
| `U-0622` | Application picker entry: Its own entry expected | `ch14-scopes.md:1198` |

